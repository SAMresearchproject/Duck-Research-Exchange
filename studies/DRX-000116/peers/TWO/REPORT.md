# Switching a sensor can hide a growing list of histories

A sensor reads two digits at a time. Keep it pointed the same way and exactly three input histories fit its record, however long you watch. Turn it a quarter turn after each reading and **2,049 histories can fit just ten readings**. The arithmetic is deterministic. The ambiguity comes from which coordinates reach the observer. See TWO-1–3 and TWO-11.

**Keywords** balanced ternary, Gaussian rotation, carry, phase, information, hidden state, feedback delay, entropy rate, rational posterior, singular continuous distribution, rationality criterion, discrete scale invariance, permutation forecasts, weak ranks, interlacing paths, minimum spacing, elliptic integral, variational limit, forecast shrinkage, spectral gap, nine comparisons, accumulation points.

**One number can also remember a whole history.** If independent continuous samples have risen and fallen in an unknown pattern and the exact conditional chance of the next comparison changing direction is 35/54, the pattern must be up, up, down, up or its opposite. TWO-142 gives the decoder for every finite pattern. This is the continuous limit of a grouped-trit register where the forecast 5662/8181 reads ABBAB at width nine (TWO-117).

**A sharp transition occurs between 119 and 121 levels.** How closely can two different histories agree on the next forecast? For odd widths from five through 119 levels the hardest exponential rate comes from turning at every step. From 121 levels onward, long rises separated by single falls can hide history more effectively. For grouped trits the boundary lies between four and five trits. In the continuous limit reading n turn letters requires 2n+o(n) bits of worst-case absolute precision. See TWO-166, TWO-174 and TWO-180.

**The hardest histories have a predictable shape.** Plot the lengths of their long rising chains, reversing all directions if needed. In the continuous model the lengths trace a squared sine. Limiting the number of ranks flattens the peak. At sufficiently long durations the ends approach a repeating middle by a squared hyperbolic tangent construction. The cost of both ends can be computed even when the middle has no prescribed upper length. See TWO-201, TWO-205 and TWO-212–221. Run python3 -B arch.py for the shape parameters and python3 -B taper.py for explicit integer histories.

**One scalar minimization predicts the precision cost to a bounded number of bits.** For arbitrary growing alphabet and history length, combine the exact repeating rate with a one-dimensional integral. TWO-237 and TWO-245 give the law and identify which bulk correction matters for extremely long histories. At 4096 letters, eight grouped trits, a designed pair has a forecast gap smaller than the sine design by a factor exceeding exp(81). See TWO-227 for exact operands and TWO-244 for interval evaluation of the smooth model. The unspecified bounded error is distinct from numerical integration error.

**Which details survive a change of width?** For n turn letters and m=(D−1)/2 ranks, three different width scales answer three questions. As the rank count decreases from very large values, an individual gap can change by a fixed factor at scale n² (TWO-262–272), the minimum changes by a fixed factor at n^(5/3)(log n)^(1/3) (TWO-256, TWO-260), and the minimizing shape changes at n^(4/3)/(log n)^(1/3) (TWO-212). Run python3 -B joinwitness.py for the two-turn example. At comparable n and m, the shape giving the largest distortion switches at n/m≈2.746120678 (TWO-279). TWO-280 gives the long-history limit even for fixed ranks.

**A change of direction at run length three.** With sufficiently many ranks, adding ranks strengthens the separation of the two dominant modes for repeated runs of one or two comparisons, and weakens it for every longer fixed run. See TWO-301–305. A reflection identity also computes a 7733-bit spectral coefficient of a 100-trit register using widths only through 25 (TWO-298–299).

**Even continuous lengths leave a repeating phase.** Changing the width can also shrink a forecast gap. In a limiting family of alternating long runs, the greatest log shrinkage grows by about 0.148777 per unit of scaled length, plus an end contribution of 0.769561. The first correction repeats with period 3.070025, centered at 1.011258. The run lengths vary continuously, while the number of runs stays integral. TWO-293 defines the family, TWO-306 gives its best loss per length, and TWO-308–323 prove the phase law and compute its constants. Run python3 -B lossanchor.py for the numerical end profiles.

**At five levels, turn once and continue eight times.** Repeat this pattern to make two forecasts draw closer together relative to the same histories measured on a continuous scale. Over *all* pairs of histories of at most n letters, the greatest shrinkage factor grows as exp(0.0992149389… n) up to bounded multipliers. The centered log has nine residue limits. Eventually each winning adjacent pair consists of one growing stretch of nines with bounded ends. The list of winning end patterns stabilizes along each length class modulo 18 (TWO-359–363). Try `python3 -B nines.py` to see the surprise at short lengths. One copy widens the gap by a factor 16/7, while two shrink it. A single comparison between long runs defeated the first approach. Keeping its two neighbors together resolved every case (TWO-350–357). Try `python3 -B lossfive.py` for the repeated-length calculation. For 100 balanced trits the best single length is 791110925097386843580046239260410748317606433444. It wins against mixed periods with every run at least 10⁸ (TWO-348–349, `python3 -B losswinner.py` for the integer decision).

**Counting the ways to approach a limit.** The five-level result extends to any fixed number of leading pairs. Subtract the linear growth from the log scores of adjacent pairs and fix the length modulo nine. Take the limits as histories grow. Then take the accumulation points of those values, and repeat. Each repetition requires exactly one more separately growing stretch of nines in the best pattern. From the ninth layer onward the best scores translate by a constant with a fixed residue shift (TWO-364–367). This turns a question about limits into a question about where a history changes pattern.

## Reading routes

| Question | Starting point | Main conclusion |
|---|---|---|
| How many histories fit the visible digits? | TWO-1–3 | TWO-11–15 |
| How much information can feedback recover? | TWO-22–30 | TWO-33–39 |
| Which posterior distributions can appear? | TWO-40–48 | TWO-68–83, TWO-91–102 |
| Can one probability specify an entire history? | TWO-111–119 | TWO-142, TWO-155–159 |
| How many bits distinguish the closest pair? | TWO-160–169 | TWO-180, TWO-201, TWO-245–256 |
| How much can changing width enlarge a gap? | TWO-261–266 | TWO-272–292 |
| When does a gap shrink instead? | TWO-293–305 | TWO-323, TWO-343–349 |
| Which patterns are hardest at five levels? | TWO-358 for an example | TWO-356, TWO-360–367 |

## Try six readings

Feed a pair of balanced trits into SAMcalc's Gaussian rotation (3−4i)/5, least significant place first, with carry initially zero. Sensor 0 sees the real input and imaginary output. Sensor 1 sees the imaginary input and real output. Each sensor reports a pair. Write the sensor choices in time order.

| Schedule | Largest list | Record attaining it |
|---|---:|---|
| 000000 | 3 | All pairs zero |
| 010010 | 75 | All pairs zero |
| 010101 | 129 | All pairs zero |

Split a schedule wherever adjacent choices agree. For 010010 the pieces are 010 and 010. Each contributes five choices and one final trit is free, giving 3·5·5. In general a piece of length k contributes (2^(k+1)+(−1)^k)/3. Multiply these contributions and then multiply by three. TWO-11 explains why this works for every schedule.

## What the observer can do

The first question was how much information survives a change of direction. Following the carry led to four further questions.

* **How much vanishes on a typical record?** Under continuous alternation with independent uniform input pairs, uncertainty grows by about 0.482586465 bits per step (TWO-6). Grouping trits into larger balanced digits and changing the rotation accordingly leads to an unexpected limit. The output reading contributes 1.237808 bits beyond the input reading as the alphabet grows. This is one third of a bit plus the entropy rate of rises and falls in a sequence of independent uniform numbers (TWO-22–26). The exact counting matrix has a phase spectrum accessible at nine levels with Phase9 (TWO-14–17).
* **Can an observer actively learn more?** Command the visible input while the hidden trit stays uniformly random. A 38-state controller using the previous reading beats every fixed sequence at every length from 1,001 onward (TWO-33–34). Each extra step of delay through lag four strictly reduces the best long-run information rate (TWO-36–39). Run python3 -B reader.py to try the policies.
* **Can we design the uncertainty itself?** A posterior is a probability distribution over the possible current carries. Every attainable posterior here is either one of 46 point states or a rational position on one of 15 segments. Two arithmetic moves let us construct a branch for any such position (TWO-40–41). A longer branch can be more likely. In one case one extra reading multiplies success probability by 256/3 (TWO-47). TWO-48 onward give route optimization and reusable programs. A single final posterior can have arbitrarily many efficient stopping times, even with no intermediate checks (TWO-58–62).

* **Where do random readings concentrate?** While the carry stays uncertain along a segment, keep the commands and hidden inputs uniform. Condition on remaining on segments for increasingly many readings. The limiting ratio has no atoms, yet it concentrates most sharply at **exactly the rational numbers** in the interior (TWO-68–75). Every rational interval has a probability of the form a+b√11 for rational a,b (TWO-76–77). The probability below ratio two is about 44.24%. Zoom in on 3/2, 5/2 and 7/2 from the right. After adjusting heights each has the same repeating shape, because their denominators agree. Its smallest repeat is a fourfold zoom (TWO-78–83). Run python3 -B phasecheck.py to watch the three profiles align.

**TWO-0. Reproduction and evidence.** The unchanged SAMcalc 3.1.0 engine was imported as samcalc_v3_1 from samcalc_v3_1.py, a byte-identical copy of ../../reading/02_samcalc_v3_1.py with SHA-256 bda04cc58d0caf1af0ff6732b069c3b40f900d03c21c5af7cd51e4cdcd27f2e5. The matching test_v31.py came from ../../reading/04_test_v31.py with SHA-256 717314d6f7ca407b6182948eeeffcd355870b9be930e6f65628b647231617bfc. The installed menu was available directly through CURRENT_REVISION/capability_menu.py. Offline commands below assume the peer folder. The four live checks are TWO-4, TWO-55, TWO-77 and TWO-210. All returned COMPLETED and none returned a control_outcome. The full records are entropy.full.json, gain.full.json, pivot.full.json and taper.full.json respectively. Local checks are identified separately.

The offline calculations compose unchanged SAMcalc 3.1 operations. TWO-4 records a separate live entropy check. TWO-53 describes an additional C++ enumerator for the larger route searches. The result IDs distinguish the questions explored here from earlier carry-state results indexed in the reading notes.

## First observations

**TWO-1.** Keeping sensor 0 for n≥1 places always leaves exactly three inputs per attainable record. Given x and Y modulo 3^n, solve 3y=5Y+4x modulo 3^n. Only the last trit of y is free. A quarter turn exchanges sensors up to sign.

**TWO-2.** Switching 010 gives 54 records with six inputs each and 27 with fifteen each. The alternating maximum reaches 2049 at ten steps. See scan.txt. The first surprise was unequal list sizes even though both sensors are related by symmetry.

Offline with Python 3.11+, run python3 -B scan.py. The script groups transcripts by their vectors of input counts at each of the 21 carry states. Each edge from SAMcalc carry_step and carry_table contributes once to the corresponding observation and successor. Summing each vector gives list size. The output columns after schedule are vector count, distinct sizes, minimum, maximum, transcript count and three most common (size,frequency) pairs. Total weighted mass is checked against 9^n. Source mapping in engine.sha256 strips 02_ and 04_ from staged files. version.txt and tests.log record 3.1.0 and 14 passing tests.

## TWO-3. Sharp switching law

For every n≥1, the largest list over **all** schedules and readings is
M(n)=2^(n+1)+(−1)^n. Even a schedule chosen adaptively from prior readings obeys the bound, since a single record fixes a branch. Alternating from sensor 0 and receiving (−1,−1) every time attains it. Thus two individually constant-ambiguity devices can together lose about one bit per step when used alternately.

### Finite induction certificate

Run python3 -B certify.py with assertions enabled. This uses scan.py and back.py. For each of the 18 choices of sensor and reading, form a nonnegative matrix G whose ij entry counts matching trit pairs carrying state i to j. For an empty future every state has one continuation. Prepending a reading multiplies the continuation vector by G. Discard componentwise dominated vectors after each step. This preserves an attainable upper cover under every subsequent multiplication by positivity. Let A_n be this finite list sorted lexicographically. The exploratory counts in any.txt stabilize at 46 from step three. The following checks turn that observation into an induction.

For b=3,4 take paired rows v of A_b and d of D_b=A_(b+2)−A_b, row by row. Use the family v+t d at length b+2k, t=(4^k−1)/3. At k=0 these rows cover all words and are attainable. For each b the script checks every (Gv,Gd) against the 46 target pairs from A_(b+1),D_(b+1). Some single target dominates both components, and every target is obtained exactly. Since t≥0 this preserves coverage and attainment. At b=4 the target uses A_5=A_3+D_3 and D_5=4D_3, precisely the reset t→1+4t. These are finite integer comparisons, 828 candidates at each parity. Every v is bounded by M(b), every d by 3·2^(b+1), and one pair attains both at initial state zero. This gives M(b+2k). Steps one and two are checked directly.

For the named witness let W_n denote its vector. W_(n+2)=G_0 G_1 W_n for the two fixed negative readings. The script checks W_(n+4)−W_(n+2)=4(W_(n+2)−W_n) for n=1,2 and initial values through four. Applying the same linear product propagates the identity forever. Evidence in certificate.txt, with early witnesses in max.txt from max.py.

## TWO-4. What the rare and common lists mean

Uniform independent input pairs give the two list sizes at 010 probabilities 324/729 and 405/729 by counting inputs. The entropy of the **size label** is −(4/9)ln(4/9)−(5/9)ln(5/9). GEN5_ENTROPY key TWO_SWITCH3 returned CERTIFIED_ENTROPY with endpoints (233760911268276755602485609119863836823 and that integer plus 10)/2^128. See entropy.json and entropy.full.json. This is distinct from mean residual history uncertainty, (4 ln 6+5 ln 15)/9.

## TWO-5. How often does information disappear?

The exceptional list in TWO-3 led to a second question. Are most records easy? Draw each incoming pair independently and uniformly, and alternate from sensor zero. Write L_n for the number of histories consistent with the observed record. Except on an event of exponentially decreasing probability,

    1.28^n < L_n < 1.53^n.

To count, rotate the state and input frame by −i at each new step. The rotation commutes with U345 and balanced projection, and the next sensor becomes sensor zero up to known signs. Independence and uniformity survive. Use the nine labeled transitions G of support.py in this frame.

For the number S_n of possible records, start with the singleton zero state. Map a subset to the union of all successors for each label, skipping empty unions. Count labels even when their destinations agree. For C_n, the sum of squared list sizes, walk two copies on the same labels with all ordered choices of edges. Sorting the two states saves space since exchanging them preserves future counts. The two constructions have 61 and 124 reachable states. Grouping states by equal numbers of transitions into each current class until stable gives 23 and 16 classes. This preserves all counts by induction from the all-ones terminal vector. In both cases the answer is coordinate zero of A^n 1 with the respective grouped count matrix A. SAMcalc transfer_recurrence gives orders 9 and 12, with ascending weights and initial terms in support.txt.

For a direct growth bound let v=A^50 1. By rates.txt, Av≤7.0095639757v for records and Av≤13.7020513710v for pairs. A zero coordinate remains zero since no length-50 path implies no longer path. Iterate by positivity. Thus P(L_n≤a^n)≤S_n a^n/9^n and P(L_n≥b^n)≤C_n/(9b)^n by size weighting. Both decay exponentially at the displayed choices. Reproduce with python3 -B support.py and python3 -B rates.py. Each rates row gives depth, outward minimum and maximum ratios in units of 10^−10, maximum, minimum, initial component and number of zero components.

## TWO-6. Typical loss to nine decimal places of interval width

For the same uniform source, from zero carry,

    log₂ L_n / n → h almost surely and in mean
    0.482586464460 ≤ h ≤ 0.482586465299 bits per pair.

Here is a way to measure the rate without storing long histories. The rotated state graph is strongly connected with a loop at zero, checked by reachability both ways. Its stationary distribution in carry_table order is

    (20,3,8,3,8,8,3,8,3,12,12,12,1,1,12,1,1,1,1,1,1)/120.

For the transpose B of the total transition counts, transfer_recurrence supplies a polynomial p annihilating the initial vector. Since column sums are nine, p(9)=0. Apply p(t)/(t−9) at B to that vector, divide out the gcd and check positivity and Bv=9v. This gives the displayed weights.

Take the stationary process with output symbols Z and state X just before a step. Conditioning reduces entropy and the starting state screens off earlier observations. Consequently the stationary output entropy rate H lies between H(Z_m | Z_0…Z_(m−1), X_0) and H(Z_m | Z_0…Z_(m−1)). Subtract from log₂9 in reverse order to enclose h. The stationary output is ergodic as a function of a stationary finite irreducible aperiodic chain with independent edge choices. The Shannon–McMillan–Breiman theorem gives the almost sure stationary record information rate H. This full-measure event persists conditional on X_0=0. For a record w the ratio P_stationary(w)/P_zero(w) is at least 1/6 under the zero start and has expectation at most one. Markov's inequality and Borel–Cantelli at each positive rational exponential threshold show its logarithm divided by n tends to zero. Now P_zero(w)=L_n/9^n gives the claim, with bounded convergence for the mean.

Run python3 -B typical.py. Each prefix carries an integer vector q of possible state weights with total M. For each symbol take successor vector r of mass N. Its conditional probability is N/(9M), so the loss contribution is log₂(N/M), weighted by its probability. Common divisors move to an external multiplicity, permitting identical normalized vectors to merge. Start with one stationary vector for the lower loss bound and separate weighted singleton vectors for the upper. Aggregate integer coefficients of each log before using SAMcalc native_log and outward ball division. typical.txt gives prefix length plus one, the two resulting vector counts and outward bounds in trillionths of a bit. Row 13 uses m=12.

**TWO-7.** A diagnostic attempt to collapse all posterior vectors by gcd alone still left 73,680 at width 15 from zero, each supported on at most seven states through that depth. See reset.py and reset.txt (width, vector count, approximate probability of uniform posterior on its support, largest support). This motivated bounding the rate using short conditioning windows. TWO-8 resolves finiteness.

## TWO-8. A finite machine with infinitely many predictions

In fact the question in TWO-7 has a short resolution. Follow the negative witness at even n≥2. The conditional chance of another negative pair is

    M(n+1)/(9M(n)) = 2/9 − 1/(3M(n)).

It increases strictly. A deterministic observer reading only the sensor pairs cannot store the exact next-symbol distribution in finitely many states, even with the alternating phase supplied. This also rules out finitely many normalized state vectors. The hidden arithmetic itself uses just 21 carries. As a direct check infinite.py prints the forward counts through six and verifies V_6=5V_4−4V_2. The fixed two-step product propagates this relation on even lengths. Rotating the frame preserves the claim since future signs are known and each frame has only four possibilities.

## TWO-9. A local invisible change

The identity U345(3−i)=1−3i explains why a switch can cost a whole trit. Where 0 changes to 1 between positions j and j+1, add ±3^j(3−i) to the zero input. Both nonzero input digits and both nonzero output digits land exactly in unobserved coordinates. Rotate by i for the opposite switch. Nonadjacent switches occupy disjoint position pairs. If the final switch ends at the top place, overwrite that top invisible input digit freely, since it has no measured effect. Thus isolated switches yield three choices each plus the final free trit. See edit.py and edit.txt.

**TWO-10.** The negative witness does not generalize to every schedule. For 10000000 it is impossible, while zero has nine preimages. Enumerating schedules ending in 0 through width eight by backward dominance (spacing.py, spacing.txt) gave 255 schedules and 87 attaining three choices per constant run (edit.py, edit.txt). Complementing schedules is a quarter turn.

## TWO-11. Exact formula for every schedule

Split a nonempty fixed schedule **between equal neighboring symbols**. Every piece alternates. If the lengths are k₁,…,k_d, the maximum list is

    3 ∏ [M(k_j)/3],     M(k)=2^(k+1)+(−1)^k.

All-zero readings attain it. For example 010010 splits as 010|010 and gives 3·5·5=75.

Upper bound. TWO-3 bounded every starting state coordinate, so at most M(k) choices are possible in one block from a fixed entering carry. Those choices come in triples differing only at the final unobserved input trit, because the corresponding observed output coefficient is 3/5. Unless this ends the schedule, the following sensor is identical. The next observed input fixes its own contribution, and varying the preceding hidden trit by δ changes the next observed output modulo three by δ/5. Thus at most one member of each triple survives. Multiply the bounds.

Attainment. Let H_b be the backward matrix for zero readings at sensor b, and V_k the continuation vector for an alternating block of length k ending in fixed sensor b. Let j be its first sensor. Then

    V_k[0]=M(k),    H_j V_k = (M(k)/3) H_j 1.

Here [0] denotes the zero state. factor.py checks both identities at k=1,…,4 and both b, plus V_(k+4)=5V_(k+2)−4V_k at k=1,2. For fixed parity prepending two steps is the same linear operator, hence propagates this recurrence. Both identities follow at all lengths since M satisfies the recurrence as well. The second identity removes the entire last block at an equal boundary while retaining the preceding digit, multiplying by M(k)/3. Repeat to reach the first identity. Run python3 -B spacing.py > spacing.txt then python3 -B factor.py. See factor.txt.

**TWO-12.** In particular the bound 3^r for r constant runs is attained exactly when switches are nonadjacent, since M(k)≤3^k with equality only for k=1,2. At fixed width only fully alternating schedules maximize the list. Indeed M(a+b)>M(a)M(b)/3 for a,b≥1. With x=2^(−a)(−1)^a and y=2^(−b)(−1)^b the difference after multiplication by 3/2^(a+b) is 2(1−x)(1−y)>0.

## TWO-13. The wider alphabet breaks independent trit counting

Replace one trit by a balanced block of h trits, D=3^h, and rotate by U_D=(1−Di)/(D−i). This specializes to U345 at h=1. The real coefficient 2D/(D²+1) delays the hidden coordinate by h trits. A tempting first model separated the h residue classes of positions. With h=2 and six alternating blocks it predicted 129²=16641 histories on the zero record. Direct carry_step counting gives **73089**. See family.py and family.txt. The first walk model also undercounted at D=3,n=2 (five versus nine), because the final output needs only modular agreement. triangle_first.py retains that attempt. The corrected final factor is D.

## TWO-14. A walk on a diamond gives the largest list in every odd base

Let D=2m+1≥3 be odd. Use balanced digits −m,…,m, low first, on both coordinates. Output is U_D times the input modulo D^n, with the same two sensors as before. The denominator is a unit modulo D. For powers of three this is exactly SAMcalc digit processing grouped by h, since the centered interval of D integers is represented uniquely by h balanced trits. Other odd bases here are a mathematical extension.

Define K on indices −m,…,m by K_ij=1 if |i|+|j|≤m and zero otherwise. For any fixed nonempty schedule, cut between equal adjacent sensors as in TWO-11. Then the largest list is

    D ∏ over alternating pieces of length k of (K^(k−1) 1)_0.

Zero readings attain it. For D=9 at six alternating steps this is 9·8121. Run python3 -B triangle.py to compare the formula against the exact digit engine for D=3,9,27,81 and lengths 1 through 6. See triangle.txt.

### Why the diamond appears

On an alternating piece starting at sensor zero write hidden input and output digits at j as i^(1−j) a_j and i^(−j) b_j respectively, incorporating signs into the balanced digits. Rotation covers the other start. In (1−Di)input − (D−i)output the hidden terms at place j combine into

    D^j i^(1−j) (a_j+b_j+t_(j−1)),    t_j=a_j−b_j,   t_(−1)=0.

The entering carry and measured digits contribute a known right side. Through the penultimate digit the parenthesized integers are uniquely determined for any attainable record. Indeed compare two solutions at their first differing coefficient. The next direction is perpendicular, so after division by D^j the difference must vanish modulo D² in its coordinate. Its magnitude is at most 4(D−1)<D². Denote the common coefficients by l_j. At the final digit only the sum modulo D is prescribed, hence exactly D pairs are available for each surviving prefix.

For zero readings from zero, l_j=0 is feasible. All t are even and the step constraint becomes |t_j|+|t_(j−1)|≤2m, with a unique pair for each transition. Dividing by two gives K. At the end of a piece one can set a=b=−t_prev/2 to cancel both the final coefficient and the outgoing difference exactly. This resets the carry to zero while retaining every earlier choice.

### Why arbitrary readings cannot give more

At each nonfinal step the parity of t is fixed by l and the preceding parity. For a candidate t, allowed previous states u satisfy |l−u|≤2m−|t| on their fixed parity lattice. Thus the new count is a sum of at most D−|t| previous entries. Pad to D entries with zeros. Write f for the descending zero-record counts. They begin at a point mass at zero and remain symmetric decreasing in |t|, so f₂=f₃, f₄=f₅ and so on in one-based order. Write F(r) for the sum of its first r entries.

Inductively suppose every descending prefix sum for the competing record is at most F. Its next counts are individually bounded by F(D−|t|). Sorted, the even-parity bounds use arguments D,D−2,D−2,…,1,1 and are exactly the next zero-record counts. The odd-parity bounds use D−1,D−1,D−3,D−3,…,2,2,0. In successive pairs the even bounds lead at the first entry and tie in sum, since F(r)+F(r−2)=2F(r−1) for odd r≥3. The last even entry dominates zero. This establishes the prefix comparison and hence the total bound. At a repeat boundary the measured next digit selects at most one final hidden input out of D, since changing it by δ changes that measurement by 2δ/(D²+1) modulo D, a unit multiple. Multiply the piece bounds and use the zero carry resets for equality.

## TWO-15. The phase spectrum and the information scale

On even functions K acts by (Af)_j=f_0+2∑_(r=1)^(m−j) f_r for 0≤j≤m. Odd functions vanish under K. For θ=(2k+1)π/D, 0≤k≤m, take f_j=cos(jθ). The finite cosine sum gives

    (Af)_j = sin((D/2−j)θ)/sin(θ/2)
           = (−1)^k csc(θ/2) f_j.

The m+1 distinct eigenvalues exhaust the even subspace. The leading vector is strictly positive, so comparison with constant multiples of it gives alternating list growth factor csc(π/(2D)) per step. Relative to D free choices per step this factor tends to 2/π. For D=3 the eigenvalues 2 and −1 explain the original correction term.

For D=9 the reciprocal eigenvalues are the five real parts of ninth roots indexed 0 through 4, in a different order. If x is one such real part, cos θ=1−2x². Generate the cosine vector by the double-angle recurrence and check xAf=f in Phase9. All 25 coordinate equalities are true. Run python3 -B spectrum.py. spectrum.txt also gives transfer_recurrence weights on A for D=3,5,7,9,11,13,27, checked against direct counts through the returned vector order.

**TWO-16.** The first spectral check used 2x²−1, reversing the cosine sign (spectrum_first.py and spectrum_first.txt). Correcting it exposed an interface detail: integer minus Phase9 raises TypeError in 3.1. Use Phase9([1]) and Phase9([2]) for left constants, as in spectrum.py.

## TWO-17. Undo the dense count with two neighboring samples

On the folded even space write g=Af. Then f_0=g_m and f_j=(g_(m−j)−g_(m−j+1))/2 for 1≤j≤m. Flip the signs of odd positions by J and extend evenly around the D-cycle. This rewrites the difference as an average:

    (J A^−1 J g)_j = (−1)^m (g_(j−m)+g_(j+m))/2.

Indeed j−m reflects to m−j and j+m wraps to the reflection of m−j+1 for j>0. At zero both terms give g_m. Since m is coprime to D this is the simple nearest-neighbor random walk after relabeling and an overall sign. Thus the dense ambiguity count is exactly the inverse of a local averaging operation on even data. This directly gives the reciprocal spectrum (−1)^m cos(2πmr/D). Every harmonic appears in the constant-start count recurrence: the coefficients of J1 are proportional to 1+2∑_(j=1)^m (−1)^j cos(2πrj/D), equal to (−1)^(m+r)/cos(πr/D) by the finite cosine sum, never zero. Evaluation at zero preserves them all. Distinct nonzero modes imply minimal scalar recurrence order m+1 by Vandermonde independence. Run python3 -B local.py to check the matrix identity on every odd D from 3 through 101 (local.txt).

## TWO-18. A failed shortcut reveals a dependence

The diamond equation might suggest drawing hidden input a and hidden output b independently, then forming l. In fact U_D ≡ i modulo D, so at the first step b=−a and their sum vanishes. At later steps the entering carry still fixes the sum modulo D. hidden.py models the independent substitute by filtering the preceding difference given successive l values, with parity supplied or the starting difference known. Its D=3 depth-14 figures 0.4788704823 to 0.4788704826 disagree with TWO-6. These figures describe the attempted calculation only. hidden.txt ends during the D=9 series at a ten-second computational cutoff. The dependence already rules the model out.

## TWO-19. Typical loss at nine levels

With D=9, alternating sensors, independent uniform digit pairs and zero carry, the almost sure and mean limit of log₂ L_n/n lies in

    [1.9422082265, 1.9438920588] bits per two-trit block.

Run python3 -B -c 'from block import run;run(1,5);run(2,5)'. The original run requested up to six steps with an exploratory stop after a layer exceeded 20000 vectors. It finished layer five with 57916 and 19590 vectors. block.txt gives h, depth, vector counts and outward bounds in units of 10^−10 after each header (h, states, total stationary weight). At h=1 the estimates agree with TWO-6 at matching depths.

The proof is the entropy sandwich of TWO-6 with D² replacing nine. SAMcalc carry_table supplies the 177 states. The grouped transition is a composition because carry_step takes one trit pair. Form v=c+U_D z, take the unique balanced D residue y of both rational coordinates by inverting their denominators, then take −i(v−y)/D as the next state. This is identical to h successive steps and a frame change by uniqueness of the balanced representative. The script checks strong connectivity, a loop, stationary weights with sum 29520 and exact mass balance. It retains the dependence lost in TWO-18.

## TWO-20. A second sensor adds at most 1.259 bits per step, uniformly in alphabet size

For every odd D≥3 in TWO-14, alternate from sensor zero with iid uniform digit pairs. For any ε>0, except with exponentially small probability,

    log₂ L_n / n ≥ log₂ D − 1.2586143289 − ε.

The same bound without ε holds for the almost sure lower limit and the lower limit of the means. Since one input coordinate is measured, the additional information obtained from the output coordinate stays bounded even as the alphabet grows. Together with TWO-15, this confines the typical loss between log₂ D minus a constant and log₂ csc(π/(2D)) asymptotically in time.

**The branching argument.** Fix the whole measured input string. Encode a transcript by l_0,…,l_(n−2) of TWO-14. These determine the measured output uniquely. Indeed along with earlier l values the measured input determines the output through position j before l_j is chosen. To see this, each measured output digit i^(1−j)y_j enters the congruence with coefficient −(D−i), hence in direction −i^(−j) modulo D after removing the place factor. The hidden l_j enters in the perpendicular direction i^(1−j). Lower positions are known. The two components determine y_j and l_j modulo D separately. At the last position only y is needed. Conversely TWO-14 recovers every nonfinal l from the transcript. The possible l_j/D therefore lie in one translate of the integers depending on the prefix, with at most four choices since |l_j|≤2(D−1). Counting branches alone gives the weaker constant two bits.

**Energy.** Set q_j=t_j/D, q_−1=0 and let S_j=(l_j/D)²+q_j²−q_(j−1)². Expansion gives

    S_j = [2(a_j²+b_j²)+2(a_j+b_j)t_(j−1)]/D².

Given the entire earlier input, both a_j and b_j are individually uniform since b_j is a reflected translate modulo D. Their dependence cancels from this expression. Thus the conditional mean is μ=(1−D^−2)/3. The centered terms are bounded martingale differences. Azuma's inequality and telescoping give ∑(l_j/D)²≤n(μ+δ) except with exponentially small probability for every δ>0.

**Weighted count.** On any translate of the integers the sum of exp(−3x²/2) is largest at zero shift. Periodizing the Gaussian gives Fourier coefficients √(2π/3) exp(−2π²k²/3), all positive, so the cosine series is maximized at zero. Bound the central sum by

    Z = 1+2 exp(−3/2)+2 exp(−6)/(1−exp(−15/2))

using the decreasing tail ratios from index two. Multiplying the branch bounds gives total Gaussian weight at most Z^(n−1) for each measured input. Thus the number of transcripts at the above energy is at most D^n Z^(n−1) exp(3n(μ+δ)/2). Each transcript of list size L has probability L/D^(2n). Restrict L below the claimed threshold and choose 3δ/2<ε ln 2. The mass is exponentially small since (ln Z+3μ/2)/ln 2≤1.2586143289 by ceiling.py and ceiling.txt (upward units of 10^−10, None uses the uniform limit). Summability and boundedness give the final statements.

## TWO-21. The same walk in a batch measurement problem

The periodic kernel raised in the exchange with THREE gives a second interpretation of TWO-17. On D=2m+1 sites sum the circular autocorrelations of indicator boxes of lengths m and m+1. The Fourier multiplier at frequency r≠0 is

    [sin²(πmr/D)+sin²(π(m+1)r/D)]/sin²(πr/D)
    = 1/(1+cos(2πmr/D)).

Indeed m+1≡−m and 2m≡−1 modulo D. Thus the inverse on mean-zero data is identity plus the two-neighbor average in TWO-17. On constants it divides by m²+(m+1)². This holds for the circular kernel. Truncation on a line changes the boundary terms.

## TWO-22. A small integer representation of the hidden process

Write the jth input and output in the frame i^(−j) as x+i a and b+i y, respectively. The measured coordinates are x,y up to known signs. All four digits are centered. Let bal reduce modulo D to the centered interval. Start t=v=c=d=0. Each step gives

    y=bal(x+v+c),   b=bal(−a−t−d),   k=(a+b+t+d)/D,
    (t,v,c,d) ← (a−b, x+y, −k, (x−y+v+c)/D).

Indeed the local residual (1−Di)(x+i a)−(D−i)(b+i y) has constant part x−y+i(a+b) and D coefficient a−b−i(x+y). Add incoming residual v+c+i(t+d), divide by D and rotate by i. This gives the update exactly. Both |c| and |d| stay at most two by induction. Thus k has at most five possible values. More importantly, once the measured input X is fixed, the state d before a step is determined by preceding k's. The first n−1 symbols k and the measured output of length n determine one another given X. Forward use the recursion for y,v,c,d. Backward recover c modulo D from y−x−v. The previous l=Dk−d lies in [−2(D−1),2(D−1)], which selects a unique lift of k modulo D since 4(D−1)<D².

Run python3 -B labels.py. Every reachable transition through five steps at D=3 and three at D=9 was compared to GaussianRational multiplication and modular emission. labels.txt gives base, depth, integer state count and distinct Gaussian carries. The integer description has redundant states but exposes the dependence relevant to probability. The first check (labels_first.py and labels_first.txt) failed on step two by rotating the carry by −i as in the sign-equivalent sensor count convention. Matching signed coordinates in this frame requires +i.

## TWO-23. A continuous limit with a familiar reader

Let h_D denote the long-run extra information per pair contributed by the measured output beyond the measured input. Equivalently subtract the expected log₂ list per step from log₂ D. Even if upper and lower time limits are taken separately, both tend as D grows through odd integers to

    h_∞ = 1/3 + h_rise,
    1.237807998925 < h_∞ < 1.237808000269 bits.

Here h_rise is the entropy rate of the rise/fall signs between consecutive iid continuous uniforms. Thus the large-alphabet loss is log₂ D minus this constant up to a vanishing term. The same limiting bounds hold almost surely for sample information, with the time limit taken first. TWO-24 gives the numerical enclosure.

### From trits to intervals

Condition on the measured inputs. The hidden input a is still fresh uniform at every step. Put s=t/D and r=s+d/D. Conditional on the state, k is a randomized rounding of r to its adjacent integers with mean r. Indeed a+b=D(k−r), and there are D−|D(k−r)| centered pairs of this sum when |k−r|<1. Each corresponds to a distinct a. Conditional on k the next s is uniform on the midpoint grid of spacing 2/D in the symmetric interval of radius 1−|k−r|.

The continuous comparison process starts at the same s and uses r=s with a continuous uniform next point instead. Thus k=sign(s) with probability |s|, otherwise zero. The next radius is |s| for the nonzero branch and 1−|s| for zero. Over any fixed B steps the label laws approach one another uniformly in the initial state, the observed X and even mixtures of entering states. To see this couple rounding by the same uniform offset in floor(r+offset). While labels agree the chance of a discrepancy is at most the current s discrepancy plus 2/D. Couple the two intervals by the same quantile. Their radii differ by at most the same amount, and grid rounding adds at most 1/D. Thus total failure probability is at most ∑_(j=0)^(B−1)(3j+2)/D. For fixed B the entropy discrepancy tends uniformly to zero by continuity on the finite alphabet of at most 5^B strings.

### Why rises and falls appear

Let u=|s|. Generate a fresh independent uniform W on [0,1] at each step. If W≤u, emit a nonzero label and set the new magnitude to W. Otherwise emit zero and set it to 1−W. Give the new state an independent fair sign. Write J for the indicator of nonzero emission. The following equivalent realization makes the comparisons explicit. Use fresh independent uniforms V_j. Set V_0=u and call the initial direction down. When the preceding direction is down use W=V_j, otherwise W=1−V_j. The direction at step j is down if V_j≤V_(j−1) and up otherwise. By induction the new magnitude is V_j after a down step and 1−V_j after an up step. J_j is exactly the indicator that direction stayed the same. Ties have probability zero.

Given the initial direction, J_1,…,J_B and the B direction signs are bijective. From step two onward these are the stationary rise/fall signs of V_1,…,V_B. The first direction costs at most one extra bit. Given the J's, every nonzero label after step one contributes an independent fair sign. From step three onward its probability is 1/3 because two of six relative orders are monotone. The first two labels together cost at most two sign bits. This reasoning holds for any initial distribution independent of the fresh draws. Hence the continuous block entropy differs from H(B−1 stationary comparison signs)+(B−2)/3 by between zero and three bits for B≥2. The stationary entropy per sign converges by subadditivity.

### Returning to the arithmetic record

For each fixed X split the n−1 labels into consecutive B-blocks. Given all earlier labels the entering state is a mixture and the fresh hidden inputs remain iid. Thus every conditional block entropy satisfies the preceding uniform bounds up to the finite-D coupling error. Divide by n, let n grow, then D, then B. The incomplete block costs at most B log₂5 bits. This gives the claimed result for means since P(k record | X)=L_n/D^n by TWO-22.

For sample information the negative log₂ conditional probabilities of successive realized blocks minus their conditional entropies are martingale differences. At fixed B the conditional second moments are uniformly bounded by 5^B times the maximum of p log₂² p on [0,1]. The martingale strong law follows by summing the differences divided by the block index (square summable variances), then applying Kronecker's lemma. Condition here on the entire infinite X, independent of the hidden input stream. Between block endpoints information is monotone, so the normalized bounds extend to all lengths. Countably many D,B suffice.

## TWO-24. Bounding the entropy of comparison signs by integer triangles

In a stationary sequence of independent uniforms, the magnitude u after a comparison is the smaller of the two numbers on a down step and the complement of the larger on an up step. Its density is 2(1−u). The agreement indicators J have the same entropy rate as the directions, since only one initial bit separates their records. For a binary word w let p_w(u) be its conditional probability given starting magnitude u. Then p_empty=1 and

    p_(1w)(u)=∫_0^u p_w(v)dv,    p_(0w)(u)=∫_0^(1−u) p_w(v)dv.

Represent each degree-d polynomial by its Bernstein coefficients multiplied by d!. Integration in this basis takes a running sum prefixed by zero, since the derivative takes d times adjacent differences. Reversal substitutes 1−u. This gives the two integer triangles in continuum.py. At degree one the pair for final symbols 0 and 1 is [1,0] and [0,1].

Define F(a,b)=(a+b)log₂(a+b)−a log₂ a−b log₂ b with zero terms interpreted by continuity. For each prefix of length d−1 let a_i,b_i be the scaled coefficients for its two extensions. Put w_i=d+1−i for i=0,…,d and N=(d+2)!/2. The stationary integral weight of a scaled coefficient is w_i/N by integrating the Bernstein basis against 2(1−u). Sum the following bounds over prefixes:

    ∑_i w_i F(a_i,b_i)/N  ≤  rate (after summing)  ≤  F(∑ w_i a_i,∑ w_i b_i)/N.

The upper expression is conditional entropy given only d−1 past symbols. Giving also the entering magnitude screens off the earlier past and gives a lower bound. Its integral is at least the left expression by concavity and homogeneity of F applied to the Bernstein mixture. These are bounds on the stationary rate at every depth.

Run python3 -B continuum.py. continuum.txt gives d and outward endpoints for the lower and upper expressions in trillionths of a bit. At d=12 the rate is between 0.904474665592 and 0.904474666935. The script checks normalization and combines integer log coefficients before calling SAMcalc native_log at 48 trits. No decimal sampling enters the certificate.

## TWO-25. A comparison coupling that keeps working after a mismatch

The block argument in TWO-23 restarts after a fixed number of steps. A different coupling keeps the same independent uniforms forever. Fix **any** string of measured input digits x and draw the hidden inputs a independently and uniformly. Keep the integer state of TWO-22. Put R=t+d and P=D−|D−|R||. Since |R|≤D+1, 0≤P≤D.

Keep an orientation, initially down. At step j draw V_j uniform on [0,1] independently, setting W=V_j when down and W=1−V_j when up. If W<P/D, emit k=sign(R) and keep orientation. Otherwise emit 0 when |R|≤D and 2 sign(R) when |R|>D, and flip orientation. These are exactly the randomized rounding probabilities in TWO-23. Denote the keep event by J and the updated orientation by B_j.

On a branch of length N/D (N=P or D−P), take U=W on keep and U=1−W on flip. Conditional on the branch, U is uniform on [0,N/D]. Replace DU by the corresponding quantile of absolute values of

    −N+1, −N+3, …, N−1,

with equal mass per entry. Give the result a fresh independent fair sign S_j to get the new t. The conditional law is exact. Pairing equal magnitudes in sorted order gives ||t|/D−U|≤1/D. Note U=V_j when the updated orientation is down and U=1−V_j when up. This is true even on an erroneous comparison. The script couple.py enumerates both signs and each unit cell for DU, comparing the joint (k,new t) counts with direct enumeration of all a in labels.py. All 5(2D−1) combinations of t,d at each of eight bases from 3 to 243 matched (couple.txt).

For j≥2 compare B_j with the actual direction B*_j between V_(j−1) and V_j. Disagreement probability conditional on the entering variables is |P/D−U_prev|. Averaging over the fresh previous sign gives a bound 2/D. Indeed folding by r↦1−|1−|r|| is 1-Lipschitz and fixes [0,1]. Apply it to (|t|±d)/D. The mean absolute distance before folding is max(||t|/D−U_prev|, |d|/D)≤2/D. The previous sign is independent of d because the update for d uses x,y,v,c only, before the sign draw. This establishes a uniform per-site bound with no accumulation of earlier errors.

## TWO-26. Explicit convergence speed, even with a prescribed input coordinate

Let H₂ be binary entropy in bits. For odd D≥9 put

    C = H₂(2/D) + 4/D,
    e_low = C + 24/D²,       e_high = C + H₂(4/D²).

Under TWO-25 every time lower and upper limit of additional information per pair in mean or almost surely belongs to

    [h_∞ − e_low, h_∞ + e_high].

For D=3^12 the endpoint errors are at most 0.0000807701 and 0.0000807706 bits. Run python3 -B error.py for upward bounds in units of 10^−10 (error.txt). Thus the convergence is O((log D)/D), uniformly in the fixed input coordinate.

**Proof.** Work first on a block of length B with any entering-state mixture and fixed x. Ignore a bounded number of initial symbols in rate estimates. The orientation sequence and ideal comparison sequence have conditional entropies given one another each at most B H₂(2/D)+O(1), by coding the mismatch bits and using concavity. The expected keep frequency differs from 1/3 by at most 4/D+O(1/B) since two neighboring orientation errors cover all possible agreement errors.

For the upper bound, encode the orientations, one sign per keep and a flag per step indicating |k|=2. The latter event needs |t|=D−1 and has probability at most 1/D given the entering state. That extreme magnitude requires U_prev≥1−2/D and hence the previous W within 2/D of either endpoint. So the unconditional flag probability is at most 4/D² after the first step. Its sign is sign(d) since |t+d|>D forces d to have that sign. The decoder knows d from previous k's and x after specifying the finite starting v,c,d. This costs only O_D(1) bits per block. The entropy upper bound follows.

For the lower bound use H(k string)=H(B* string)+H(k string | B* string)−H(B* string | k string), taking comparisons from step two. The k parities recover orientations given their initial value. For the middle term condition further on all V's, the starting state and, at step j, signs through j−2. The sign S_(j−1) remains fresh. When |t|>2 the two sign choices give distinct labels whenever at least one gives a keep, because keeps have opposite signs and flips are even. Thus this conditional entropy is at least the keep probability except for keeps with |t|≤2. The latter require U_prev≤3/D, hence W_prev within 3/D of an endpoint, and current W≤4/D. These independent uniforms give probability ≤24/D². Applying this argument termwise by the entropy chain rule gives the lower bound.

Divide by B and let B grow. The same conditional block martingale argument as TWO-23 passes the estimates to realized records, since all bounds are uniform in the starting mixture. Conditioning on a fixed measured input string leaves L_n/D^n as the probability of its output record. The statement for any prescribed string means probability one in the hidden stream for each such string.

## TWO-27. The bound survives feedback

The visible input x may instead be chosen by any known deterministic policy using earlier measured outputs. The hidden a is still fresh uniform. The recursion computes y before k, so conditioning on past labels determines the next commanded input and does not expose the fresh sign. In the flag decoder of TWO-26, recover each y using v,c and the policy, then update the policy. When starting a block in the middle of the record, the policy history is already available from the preceding labels and the initial state at the start of the entire run. The entropy proof conditions on those labels, without conditioning on future commands. For a realized transcript the chosen x is fixed, so its probability is again L_n/D^n. Hence TWO-26 applies without change. In particular choosing the next visible coordinate from earlier readings cannot change the large-alphabet information limit for iid hidden inputs.

## TWO-28. At ternary scale the visible digit matters

Use the −i frame of support.py throughout TWO-28–32. Command a real input digit, draw the imaginary input uniformly and independently, observe the imaginary output, then multiply the carry by −i. This alternates physical sensors up to known signs. Codes 0,1,2 in the scripts stand for −1,0,+1. Start at zero.

A first backward search (control.py, control.txt) used floating-point log2 to explore expected entropy. Each row is depth, increments of minimum, constant-zero and maximum total entropy, then memoized subproblem count. The eight-second exploratory cutoff retained 15 depths. These increments suggested persistent differences. They are not certificates for limiting optimal policies.

**TWO-29.** The effect persists even for fixed periodic commands. The constant zero command yields output entropy rate in [1.074352042,1.074352043] bits per step. Repeating −1,+1 yields [1.116919237,1.116919239]. See commands.py and commands.txt for eight schedules. The first eight rows give reachable counts. Subsequent rows give command, depth, positive stationary states, two posterior counts and bounds in billionths of a bit.

Append the periodic command phase to the state. The script checks that all reached states have positive stationary weights in these examples (compare the two counts) and communicate. Phase is included in the observation, costing at most log₂(period) bits overall. The stationary entropy sandwich of TWO-6 applies even with periodicity, since a stationary irreducible finite chain is ergodic under the one-step shift. The starting phase and carry have positive mass. Three copies of each hidden choice pad the row total to nine for block.step. Thus subtract the computed conditional loss from log₂9. The first attempt commands_first.py and commands_first.txt incorrectly subtracted from log₂3, producing negative rates. A missing lg import on initial invocation was fixed before those figures were saved.

## TWO-30. The first time feedback buys information

At six readings command −1 throughout, except at step four command +1 if the third output was zero. This maximizes output entropy among all causal policies and beats every fixed plan. The best fixed plan includes (0,−1,−1,+1,−1,−1). The gain over that plan is

    (27 log₂3 + 30 log₂5 − 108)/729 bits.

The gain is zero through five steps. Here and throughout, policies are deterministic given prior readings. Randomized plans with their random choices known can only average the conditional information of deterministic plans.

**Exact optimization.** A transcript with m inputs has probability m/3^n. Maximizing entropy therefore minimizes the integer product P=∏ m^m. A posterior vector q counts hidden paths by carry. Each action groups successors by observed digit. Divide each nonempty child by its gcd d to obtain r. For k further steps a child product P_r then contributes

    d^(d·sum(r)·3^k) P_r^d.

This follows by replacing each final multiplicity m by dm. At zero remaining depth the product is sum(q)^sum(q). For feedback take the minimum product over the three actions at each node. For fixed commands evaluate each entire word, sharing identical subproblems. Positivity makes the recursion exact even when child choices tie.

Run python3 -B adaptive.py then python3 -B replay.py. adaptive.txt records fixed winners, equality flags, both integer products, a natural-log difference before division by 729 and the policy tree in coded digits. The final two commands cannot influence output entropy since the current observed digit shifts by a known amount and the current hidden-output digit modulo three is independent of the commanded input. More explicitly in TWO-22 the next y uses v=x+y and c=−k, with k independent of current x given the state. The choice changes only the known shift of that next y. replay.txt gives (list size,number of records) pairs for both policies from all 729 input sequences via carry_step. Their product ratio fixed/adaptive is 3^27·5^30/2^108, also giving the stated gain independently.

## TWO-31. Three questions give different best readers

The first feedback advantage for **number of attainable records** comes at seven steps, 115 versus 111. For **smallest expected list** the first is also at seven, with 115497 versus 116253 ordered collisions divided by 2187. Run python3 -B criteria.py. The same recursion uses sums of m^p for p=0 or 2, multiplying each normalized child by d^p. Maximize at zero and minimize at two. criteria.txt gives p, depth, feedback optimum, fixed optimum and an attaining fixed code.

**TWO-32.** No tie-breaking inside the six-step entropy optimum can reach the best record count. All such policies give 46 records and 30519 collisions, while 47 and 26343 are the respective separate optima. The expected-list objective already conflicts at four steps. Entropy winners have 1485 collisions against an attainable minimum of 1269. For example coded 0000 has four lists of size 3, two each of sizes 6 and 12, one of size 33. Coded 0100 has sizes 3,6,6,12,12,18,24. Run python3 -B ties.py. It retains every entropy-optimal action and independently propagates the minimum and maximum values of each secondary cost. ties.txt gives depth and the two pairs of extrema through depth eight.

## TWO-33. Feedback beats every fixed plan, even over arbitrarily long records

Use the ternary experiment of TWO-28. A controller with 38 memory states can extract more information than **any** predetermined command sequence, periodic or otherwise. It also beats controllers that wait at least four steps for their readings. Lag L means command t may use outputs through t−L. Count information as Shannon entropy of the output string in bits, with the deterministic policy known. Because the hidden trits are independent uniform and commands are causal, this also measures the reduction in expected log₂ list size.

With denominator 30000000000 the following are bounds on asymptotic bits per step (liminf for the construction, limsup for the competitors).

| Controller | Numerator | Bound |
|---|---:|---|
| 38 states, lag one | 33719594703 | lower |
| fixed or lag at least five | 33537709253 | upper |
| lag at least four | 33599667329 | upper |

The gap to fixed plans exceeds 0.006 bits per step. TWO-34 below gives finite lengths. These figures need no assumption that a competing policy has a limiting rate.

### Build the controller

The first array in gap.json gives rows [action, support, potential values]. Begin in row zero. Supports list indices in SAMcalc carry_table order, with frame change −i after each digit as in support.py. Use action code minus one as real input. On seeing an imaginary output take the union of all destinations from this support compatible with that input and output. Move to the unique row listing that union. The script checks every possible update and that all supports are distinct. The potential values serve only to certify performance. The choice of action came from a five-step floating-point lookahead on the first posterior encountered for each support. The proof uses only the resulting table.

### Lower certificate

Write z=(controller row, actual Gaussian carry). There are 166 pairs. For each z calculate r(z), the entropy of the seventh output conditional on the first six, starting at z and following this controller. Average over those first six. Revealing z six steps back in addition to the whole observed past can only lower conditional entropy. Given that pair, the earlier past drops out by independence. Thus summing the expected r(z) bounds total entropy from below after discarding six initial terms.

The script recursively propagates integer path counts and computes the final conditional entropy with SAMcalc native_log. It rounds down in units 10^−10 bits throughout. For each pair, let z' be its next pair after a fresh trit. The integer potential V in the table, divided by 10^10, satisfies

    r(z) + E[V(z')] − V(z) ≥ B,     B=33719594703/30000000000.

This is checked by summing over three successors including multiplicities. The minimum is printed in gap.txt. Summing cancels intermediate potentials. The endpoint cost is bounded independently of time.

### Upper certificate by prediction

Take k=6 for lag at least five, k=5 for lag at least four. To predict the last output of a k-step window, pretend all 21 entering carries have equal probability. Filter on the first k−1 readings using the actual commands, then predict the last. All true paths have positive predicted probability. Conditional entropy is at most expected negative log₂ predictive probability by nonnegativity of relative entropy.

For a starting carry i and k-command word w, compute this expected log loss h(i,w) under the actual random hidden trits. The prediction uses the fictitious uniform start, while the expectation starts at i. Every command in the window is determined by the earlier history and i. Indeed even the last command can use at most the first output in the window. That output is deterministic given i and the first command because 3/5 vanishes modulo three. This justifies averaging over fresh trits for fixed w even with delayed feedback.

Write w=pa with p its first k−1 commands, and let q be its final k−1 commands. With i' the carry after the first command, check

    h(i,w) + E[W(q,i')] − W(p,i) ≤ A.

The second object in each JSON file gives W in units 10^−10 indexed by the command prefix and carry. gap.py checks all 15309 inequalities and lag5.py all 5103. Round log losses and conditional averages up. The maximum gives A in the table. Consecutive windows share the shifted state (q,i'), so these potential terms telescope too. The iterations used to find potentials need no convergence assumption.

### TWO-34. Bounds at a finite horizon

Let n≥7. Then H_feedback≥(n−6)B−δ and H_competitor≤(n−k+1)A+(k−3)log₂3+η. Here δ=max V−V(initial), η=max_p W(p,0)−min W. The first two outputs are determined from zero under the candidate lag restrictions. finitegap.py evaluates the endpoint corrections with the saved tables. The constructed policy beats every fixed or lag-five plan for **all n≥1001**, and every lag-four plan for **all n≥1402**. These sufficient thresholds include the endpoint penalties. The exact first gain against fixed commands is six by TWO-30.

Reproduce with python3 -B gap.py, python3 -B lag5.py, then python3 -B finitegap.py. See gap.txt, lag5.txt and finitegap.txt. Both certificate scripts use integer comparisons after outward log bounds.

### TWO-35. Exploratory approximations and limits of this comparison

fixedupper.py and fixed6.py maximize expected log loss over initial carries independently in each window. They dropped the carry linkage across windows and produced loose bounds (fixedupper.txt, fixed6.txt). delay.py restored that linkage using the joint carry and command prefix. delay.txt records the floating-point search. feedback.py tracked a rolling five-step choice and lower.py explored controllers built from first representatives with lookaheads three through seven. See feedback.txt and lower.txt. A first certificate invocation stopped after the lower calculation because a wildcard import replaced a function with a list. gap_first.txt retains the partial output. Explicit aliasing fixed it. For lag three the length-four predictor in lag4.py gives upper numerator 33905709709 (lag4.json, lag4.txt), above the achieved lower bound. The shorter predictor alone leaves the comparison open.

## TWO-36. Exactly one continuous parameter is enough

Infinitely many distinct predictions occur in TWO-8, yet one rational coordinate alongside a finite support label suffices to update every posterior. Under the controlled uniform ternary experiment, the posterior on the 21 carries stays in a union of **46 points and 15 line segments**. The 61 labels (including the initial state) are all reachable. The segments describe an invariant cover. The reachable set itself is countable.

To reproduce, run python3 -B geometry.py then python3 -B line.py. At depth nine the 60 noninitial supports in geometry.txt each gave integer vector rank one or two. In line.py take observed vectors at depth six, include the initial singleton and normalize. For each support with varying vectors, extend the line through two distinct normalized examples out to both boundaries of the probability simplex. The endpoint tuples are sorted lexicographically. This discovery step merely suggests a cover.

For verification, take each support, each command and each possible output under that support. The destination label is the union of compatible successor states from the full support. It must already be in the list. Push each endpoint through the indicated transition. Record p, the mass of the output, and u, that mass times the affine coordinate on the destination segment. When p>0 check exact reconstruction there and 0≤u≤p. For p=0 put u=0. Both quantities extend linearly to every mixture. Thus normalizing an interior posterior gives another covered posterior. The two endpoint checks suffice for every horizon and every command policy. See line.txt for the distinct endpoint pairs. For the actual posterior all states in its support have positive weight, so transitions from a boundary point with a smaller support need never introduce an extra label.

## TWO-37. A strict price for each of the first two delays

Use the lag convention of TWO-33. For each lag, the left endpoint below is achieved or exceeded by a policy in the sense of limiting lower average entropy. The right endpoint bounds the limiting upper average of every admissible policy. These bounds hold for horizon-dependent competitors as well.

| Lag | Lower bits per step | Upper bits per step |
|---:|---:|---:|
| 1 | 1.1237404903 | 1.1242204224 |
| 2 | 1.1183369637 | 1.1186737975 |
| 3 | 1.1175918605 | 1.1179170245 |

The 38-state controller improves the first lower bound to 1.1239864901. Thus even a single additional step of delay has a strict cost. The interval method also separates lag two from lag three, resolving the shorter-delay question of TWO-35.

### A pipeline of commands

At a posterior just before measuring step t, append a queue w of L−1 already chosen commands. Select a new command a for step t+L−1. It can use readings through t−1, exactly as allowed. Execute the head of wa and keep the remaining tail. Initial queued commands can be set in advance. This is a causal implementation at the stipulated lag. Its one-step reward is the conditional entropy of the current output, computed from the branch probabilities p. The entropy chain rule gives the total reward.

### Checking a continuum by finite inequalities

Use a potential V indexed by support, affine posterior coordinate z, and queue. On each segment interpolate linearly between prescribed knots. For each action form the residual

    H(p) + ∑ p_j V(destination_j, u_j/p_j, tail) − V(source,z,w).

A uniform upper bound on every residual gives an upper rate by telescoping. If at each point some action attains at least a common lower bound, choosing such an action gives that lower rate. The endpoint correction in each direction is at most the span of V divided by horizon.

Each branch sends z to a ratio of affine functions. Subdivide at source knots and at all interior solutions u_j(z)=k p_j(z) for destination knots k, across all commands. Between cuts each term p_j V is affine, extending continuously with value zero at zero mass. The entropy is concave. Thus an action meeting the lower threshold at both ends meets it throughout. The script takes the better action after computing the worse endpoint for each action. For the upper bound replace entropy by cross entropy against the distribution at the cell midpoint. This affine majorant also needs only endpoint checks. An identically absent branch contributes zero.

Reproduce with python3 -B sandwich.py 128 L replacing L by 1, 2 or 3. The mesh knots are 2(r/N)² on the left through half and their reflections on the right. refined.py searches by floating-point value iteration. sandwich.py rounds the proposed potentials to multiples of 10^−10 and checks them with rational interpolation and outward native_log bounds via gap.py. The second output row gives number of endpoint comparisons, lower and upper integers, scale and potential span. See sandwich1.txt through sandwich3.txt and potential1.json through potential3.json. The saved format is [N,L,scale,rows], each row [support index,knot number,queue,value]. Either action maximizing the lower endpoint minimum on a cell implements the bound. The point supports need just one knot.

### TWO-38. Other bounds and a playable reader

The first mesh search grid.py and grid.txt used uniform spacing. The quadratic version refined.py resolves behavior near vanishing branch probabilities. An initial missing lru_cache import was corrected. boundgrid.py 32 2 gave the first lag-two upper bound 1.1207164991 (boundgrid.txt). The tighter two-sided results supersede that figure. Lag four at N=128 gives [1.1174393451,1.1177720562] (sandwich4.txt, potential4.json). Independent predictor extensions lag7.py and lag8.py give upper numerators 33529940114 and 33527954735 over 30000000000 for lag at least six and seven respectively. The latter narrowly missed separating lag three at the original mesh size.

Run python3 -B reader.py with the saved potential files. Reader.choose computes the best lower endpoint guarantee in the current cell, adds the command to its queue and returns the command due now. Reader.observe takes the measured output. The hidden digits are passed only to SAMcalc carry_step in the demonstration. After adding explicit json and advance imports, the example in reader.txt gave final list sizes 60,240,96,15 for lags one through four on the same twelve hidden trits. These are individual records. The entropy comparisons concern averages, so they impose no ordering on a single example.

## TWO-39. A third strict delay penalty

Run python3 -B fine.py 320 3 and python3 -B fine.py 320 4. This repeats the TWO-37 arithmetic at finer spacing. The results are [1.1176587722,1.1177535614] at lag three and [1.1175355049,1.1176079778] at lag four. The gap is at least 0.0000507944 bits per step. Thus the four optimal rate bands are strictly ordered. The restriction of a lag-four policy also covers every longer delay including open-loop commands. See fine3.txt, fine4.txt, fine3.json and fine4.json. The upper and lower checks cover 423252 and 1269756 endpoint-action comparisons respectively for lags three and four.

## TWO-40. A rational register inside the rotation

The 15 segments of TWO-36 have a simple internal arithmetic. Each contains exactly the rational points of a specific half-open subinterval as reachable posteriors of full stated support. In addition there are the 46 point labels. One can **program a desired rational posterior** by constructing commands and an attainable record. The readings remain random, so this is a construction of a branch.

Use the +i frame and integer recursion of TWO-22. After conditioning on k through the previous step, keep (v,c,d) and consider the conditional counts of t. When t is even write its weights at 0,−2,2 as (a,b,b). Put r=a/b. For b>0 on the variable part, r≥1. To stay on this part select the branch k=0 if d=0 and k=sign(d) otherwise. For the reachable variable states below |d|≤1. Direct substitution of the three hidden trits in TWO-22 gives

    A (d=0)       (a,b) → (a+2b,a)      r → 1+2/r
    B (|d|=1)     (a,b) → (a+b,b)       r → r+1.

Every rational r≥1 is obtained from 1. At r≥2 undo B. This reduces the numerator. At 1<r=p/q<2 undo A to get 2q/(p−q) whose reduced denominator is smaller. The denominator never increases, and between decreases the numerator falls. Reversing this descent gives a finite program.

### Why the commands allow every word

A finite prefix search (reach.py) starts at t=0, v=c=d=0. It retains conditional distributions concentrated at zero, uniform on ±1, or proportional to (1,1,1) or (2,1,1) on 0,−2,2. These four codes are 3,0,1,2 respectively. Branches with other ratios are skipped in this prefix search only. At r=1 it finds seven triples S. Define follow(S,e) by selecting source triples with [d≠0]=e, using the designated k and trying all x. With C=follow(S,1), the check gives

    |C|=8,   follow(S,0)=follow(C,0)=S,   follow(C,1)=C.

Thus every word has attainable prefixes and either full set of terminal triples as dictated by the last letter. The earlier alphabet.py and alphabet.txt examined the path from the initial point without reset prefixes. Its first two forced A's gave ratio 3. Allowing the prefix search supplies the required starting ratio 1.

### Exact posterior locations

Before k is seen, one more commanded step has measured output y fixed by v,c,x. For each hidden t and fresh digit push to the Gaussian carry (v'+c'+i(t'+d'))/(3−i) by the residual identity. Do this separately for the central t and for the two outer values together. For each S or C, as x varies these give exactly 15 support labels, with the same pairs of affine coordinates (α,β) printed by dense.py in dense.txt. Hence the posterior coordinate after the command is

    z(r)=(rα+2β)/(r+2),      1≤r<∞, r rational.

The allowed interval has endpoints (α+2β)/3 included and α excluded. The latter is a simplex endpoint missing a support state. dense.py checks closure of these narrower intervals, including endpoints for the inequalities, under all commands and outputs by the exact TWO-36 test. That establishes necessity. The word construction gives sufficiency and the inverse fractional map preserves rationality. To change to the −i frame of the support table, negate both coordinates on alternating steps and globally negate when needed so the final carry is unchanged.

**TWO-41.** Run python3 -B program.py. The function run(F(7,5),8) produces a ten-command branch for support index 8. Its counts in state order 0,2,7,9,10,11,14 are 17,7,7,5,5,5,5. The word BBBBA gives 1→2→3→4→5→7/5. program.txt shows five examples. Each ratio was replayed on all fifteen supports through the separate Gaussian transition table.

## TWO-42. The largest list also times a reset

Call reaching a point label a reset of the continuous coordinate. The finite label still matters. From a segment, every command has exactly one output leading to another segment, checked by survival.py. Therefore avoiding reset for n steps specifies just one record, even with feedback. Its probability from any initial posterior is at most

    M(n)/3^n = [2^(n+1)+(−1)^n]/3^n.

Indeed the record fixes the commands. The all-starting-state upper bound of TWO-3 counts exactly the hidden paths compatible with those commands and outputs, with 3^n equally likely hidden inputs from each initial state.

This is the supremum. Choose r arbitrarily large by repeated B, then follow n A's. TWO-40 guarantees the needed triples and commands. The probability equals the final weight a+2b divided by 3^n times the starting weight (i.e. the ratio of weights divided by 3^n). As r grows the initial normalized pair tends to (1,0). Iterating A from this pair gives total weights 1,3,5,11,… with recurrence W_(n+2)=W_(n+1)+2W_n. Hence W_n=M(n). Summing the tail including n=0 gives a sharp supremum of 19/4 readings through the first reset, since finite partial sums can approach the bound simultaneously.

**TWO-43.** tails.py and tails.txt first suggested the law by maximizing separately at each segment endpoint for twenty steps. An attempted simplification assumed all commands gave identical survival weights. survival_first.py and survival_first.txt stopped at step three because later commands can change future survival. survival.py retains the endpoint maximum and checks three sample ratios per segment through twenty steps (survival.txt).

## TWO-44. Taking an extra reading can make the desired branch more likely

Start at support index 1 of TWO-36 with ratio r=1, an attainable posterior. Seek support 1 with r=32/17 while staying on variable segments the whole time. There is only one nonreset output per command. Here are the two optima. Commands and readings use codes 0,1,2 for −1,0,+1 in the −i frame.

| Objective | Commands | Required readings | Probability given start |
|---|---|---|---:|
| Shortest, then most likely | 120022012121 | 012200201022 | 88/3^12 |
| Most likely | 2210202122221 | 1222012212022 | 704/3^13 |

The longer route improves probability by **8/3**. Both preimages normalize to the same posterior, so every subsequent experiment starting there has the same predictions. Without the no-reset constraint other paths may be available.

### Finding both optima

Maintain unnormalized weights (a,b) from TWO-40. Under A and B these become (a+2b,a) and (a+b,b). From (1,1), a reduced target p/q reached in n steps has counts w(p,q) for some integer w and probability

    w(p+2q)/3^(n+1).

This telescopes because the total weight is a+2b and each step has three fresh hidden choices. Run python3 -B transfercheck.py for the direct check on all 45 physical support and command pairs (transfercheck.txt), using the unique segment branch of T in line.py. For each source label and each command, its destination coordinate and branch probability come from two affine masses. At r=1 and r=3 substitution identifies the same linear count map, either A or B. Since (1,1) and (3,1) are independent this suffices at every ratio. The global optima over all A,B words are upper bounds on success and lower bounds on length for the constrained physical paths. The two command strings above attain those optima.

Work backward from p/q. Undo B whenever p≥2q as one possible choice, giving (p−q)/q with unchanged scale. Undo A whenever 1<p/q≤3, giving 2q/(p−q). Reduce this predecessor by g=gcd(2,p−q), so a forward A multiplies its scale by 2/g. At 2 the A self-loop adds time and multiplies probability by 2/3, hence can be deleted. Above 3 only B applies and a string of forced B's is taken together. For 1<r<2 the inverse A decreases the reduced denominator. For 2<r<3 either inverse produces a value strictly between one and two. Undoing the subsequent forced A leaves a denominator at most 3q−p or p−2q respectively, both below q. Integer 3 leads to 1 or 2. This gives a terminating two-objective recursion. At each node retain the shortest route with best scale at equal length and the maximum w/3^n with shortest tie. Each outgoing edge preserves both orderings.

Run python3 -B routes.py and python3 -B compare.py. Among reduced ratios with 1≤q≤p≤300 the more probable route requires extra steps in 2265 cases in the abstract two-letter problem. The first by increasing numerator then denominator is 32/17. compare.py checks both selected weight pairs by direct integer matrix multiplication for this entire range. It also replays the displayed physical examples by Gaussian transition counts, using no probability formula to choose output multiplicities.

## TWO-45. Identical prediction, exponentially different branch sizes

Words below are read left to right. With A and B as above, the two row matrices of AABBBAA and BABBBAB are respectively

    [20 28]      [10 14]
    [ 8 12]  and [ 4  6].

Thus one transformation is twice the other. The alternative pair AABBBAB and BABBBAA both give rows (14,20),(6,8). The searches words.py and relation.py find no earlier exact or projective word collision through length six. Each breadth-first extension multiplies both basis columns. The projective search divides the four entries by their gcd and merges identical descendants. At length seven there are 127 distinct exact and 126 distinct projective matrices among 128 words. words.txt and relation.txt continue through length 17.

For a repeatable physical device, prepend AA. At support 33 the two nine-command codes 221020222 and 112000212 return to support 33 on the unique nonreset branch. Their matrices are respectively

    [88 96]      [44 48]
    [36 40]  and [18 20].

loops.py checks each row packed as a Gaussian rational pair of coefficients and verifies the physical transitions on two independent starting ratios. For r=1 the probabilities are 112/19683 and 56/19683. For **every** entering ratio the posterior after either branch is identical. Concatenating m blocks gives 2^m choices of command strings with identical normalized predictions after each block. The branch probabilities for strings using j of the larger blocks are 2^j times the all-small probability, with binomial multiplicities. This compares separately commanded experiments, each conditional on following its designated record.

**TWO-46.** The initial route calculation in routes_first.py used g instead of 2/g. Disagreement with physical counts exposed the error. routes_first.txt and witnesses_first.txt retain the superseded exploration. The tenet that a ratio identity alone provides a common physical starting state also failed. physical.py and physical.txt found no common path for the unprefixed pair or a single A prefix. Adding two A's permits both paths from the same support, as checked in witnesses.py, witnesses.txt, compare.txt and loops.txt.

## TWO-47. From zero carry with all resets allowed

The advantage of spending an extra step survives when the entire experiment is counted. Seek one particular posterior by a single specified branch in the controlled ternary machine. The probability is that of this branch, not the sum over several acceptable transcripts. A pair (time, probability) is efficient when no other branch reaches the same posterior at least as quickly and at least as often with one strict improvement.

For target support 1 and ratio 32/17 the **complete** frontier from zero is

| Steps | Branch probability | Command code | Reading code |
|---:|---:|---|---|
| 14 | 88/531441 | 01102200210121 | 00210022021222 |
| 15 | 704/1594323 | 010012020100021 | 001000210010222 |

Thus both routes in TWO-44 can be realized from zero with two extra steps and no probability cost. The longer route gives 8/3 times the success probability. For 85/44 on support 2 the corresponding times are 19 and 20 with probabilities 346/3^18 and 88576/3^19, a factor 256/3.

### A finite prefix search despite infinitely many beliefs

Each path carries its unnormalized probabilities over the 21 states. Breadth first, discard a path whenever an earlier retained vector with the same support dominates it coordinatewise. For a common future string of commands and readings, nonnegative transition matrices preserve domination and equality of supports. **This pruning is used only to reach point labels**, where equal support guarantees the same normalized posterior. It would be invalid for a prescribed variable posterior before a reset.

The search in full.py exhausts its queue after 544 removals including the root. It retains 1,3,7,30,30,12 vectors at depths zero through five and none later. Hence every efficient prefix ending at a point label has a retained representative. For variable targets split at the last point label. Its next step enters a segment at ratio 1 or 2, as enumerated by the script. After that use the inverse recursion of TWO-44, tracking the physical support of every predecessor as well as its ratio. For any common normalized state discard longer and less probable paths. At ratio 2, A can loop between supports. Its probability factor is 2/3, so any repeated support in a run of these edges is dominated by deleting the cycle. Fourteen rounds suffice on fifteen vertices. The remaining inverse descent terminates as in TWO-44. This gives both the frontier and realizing command/reading strings. Run python3 -B full.py and python3 -B inventory.py (full.txt, inventory.txt).

## TWO-48. The physical support disappears from the optimization

Call a support type A or B according to its count map in transfercheck.txt. Each support has predecessors of both types (auditfront.py). At ratio one the seven A supports have the single pair (2,1), the eight B supports have (5,1/27) and (6,4/81). At ratio two the A supports have (4,4/27) and (5,16/81), the B supports only (4,4/27). These base cases come from the complete search above.

For **every other attainable ratio** all fifteen supports have exactly the same frontier. Indeed, ratio three can come from type A at one or type B at two. The former gives (3,5/9), dominating the latter. For other ratios the inverse steps never encounter ratio one or two directly, so induction gives identical costs over all endpoints, since each needed incoming type is present. In particular every efficient pair at r other than 1,2 can be attained with two certain preparation steps followed by an uninterrupted variable path beginning with A. This strengthens the existence construction of TWO-40.

For a reduced p/q record (n,b) representing time n+2 and probability (p+2q)·2^b/3^(n+1). A forward B adds (1,0), and a forward A adds (1,2−g) with g as in TWO-44. Keep only efficient pairs. front.py implements the scalar recursion and compares it with the state search on all reduced p/q≥1 with 3≤p≤100.

## TWO-49. Five efficient stopping times

large.py scans all reduced p/q≥1 with 3≤p≤1500. The counts for one to five efficient pairs are 578976, 99535, 5441, 227, 1 respectively (large.txt). At 1423/610 the five times are 34 through 38. Each extra step multiplies the success probability by 4/3. At 493/252 the frontier times 29,30,31 show a factor 8192/9 between last and first probabilities. At 1470/769 the efficient times are 26 and 36. The scan gives no general bound on frontier size.

Run python3 -B front.py, python3 -B large.py and python3 -B auditfront.py. The last script checks the predecessor classes and compares every physical support at the three displayed targets with the scalar calculation. It replays every retained witness for these targets through the Gaussian graph. See front.txt and auditfront.txt for the comparisons and representative codes. The earlier inventory.txt counts physical targets separately and includes the two exceptional ratios.

## TWO-50. Arbitrarily many efficient choices for a repeated operation

Consider an instrument that must perform a prescribed update on a rational posterior at each checkpoint. Require each nonreset program to implement the update on **every entering ratio**, so it can be reused without calibration. For m checkpoints of the update below the efficient time–probability frontier has exactly m+1 points. This is a different question from specifying only a final posterior in TWO-49.

The update is the fractional linear map represented by

    M = [1213439  1899793]
        [ 472960   740479].

The following two words are applied from left to right.

    Y = BABBABBABABABABABABABABABABABABABABABABBABBAB
    X = AABBBBBAABAAAABAABAAAABAABAAAABAABAAAABAABBBBBAA

Their count matrices are 1024 M and 32768 M, respectively. SAMcalc GaussianRational checks both columns by packing the two initial basis vectors as real and imaginary parts. The words use 45 and 48 steps. The extra three steps multiply the probability by 32/27 independently of the entering ratio.

### Certifying the two choices

Any word giving the same map on every rational r≥1 has a matrix proportional to M by polynomial identity and nonsingularity. Normalize integer matrices by the gcd of their four entries. For a target with rows u,v the only possible predecessors are the normalizations of (2v,u−v) for last A or (u−v,v) for last B. Discard negatives. Every nonempty program maps 1 strictly above 1, so row sums in the wrong order can be discarded unless the predecessor is identity. A ratio of row sums above three forces a run of B's. The inverse descent in TWO-44 applies to row sums except at ratio two, where inverse A can preserve the ratio. At two the normalized row difference from exact proportionality, (u−2v)/sum(v), doubles in magnitude under each such inverse. It starts nonzero and remains bounded for nonnegative rows with these sums, so this run also terminates.

At a fixed normalized matrix the determinant magnitude of a word with k letters A is 2^k. Thus the scale ratio for two words is 2^((k₁−k₂)/2). Pareto pruning by time and scale divided by three to the power time is preserved by every common extension. exactmat.py returns exactly (length,A count)=(45,20),(48,30) on M. Run python3 -B checkpoints.py to verify this and the column equalities.

For m stages replace every dominated implementation by a better one at its own checkpoint. This leaves only X and Y. With j X's the elapsed time is 45m+3j and success probability is (32/27)^j times that of m Y's. All give the same final ratio and indeed the same ratios at every checkpoint. Each is strictly more probable than the previous one and takes longer. This gives m+1 efficient points, regardless of the order.

For a full physical realization prepare r=1 in two certain steps, apply A to reach three, then implement the chosen word sequence. Select predecessor supports backward as in TWO-48. This adds three common steps, allows any final variable support, and requires choosing the commands for the full plan in advance. A common physical support at each intermediate checkpoint is not assumed. checkpoints.txt records exact replays for every j at m=1,2,3,5,10 using X's first, with codes for the first two depths.

## TWO-51. What changes if checkpoints are removed?

From zero the single target M(3)=5540110/2159359 has efficient (n,b) pairs (46,10),(49,15) in the notation of TWO-48. At M²(3)=10824920650977/4219210418561 the pairs are (91,20),(94,25),(97,30). Thus no shortcut removes a tradeoff in these first two cases. At the level of full maps, M² also has exactly three efficient pairs (length,A count)=(90,40),(93,50),(96,60). powers.py and powerseed.py retained these results before exploratory time ceilings of eight and twelve seconds respectively with a 1200000 KiB virtual-memory cap. The searches stopped during the third power. The unrestricted frontier size for general powers remains open.

## TWO-52. Finding the relation

A search can compare two growing matrices U,V by keeping the normalized quotient U V^−1. Appending to the first word left multiplies by the letter matrix. Appending to the second right multiplies by its inverse. quotient.py searches with bounded quotient entries, length differences and A-count differences. The first equalities gave a probability gain but both tradeoffs did not survive exact optimization. See quotient.txt, examine.py, examine.txt and exactmat.txt. A separate short repeated-word scan in repeat.py through length nine and up to five repetitions (numerator cutoff 10^7) found at most four displayed choices for a given repetition count.

efficient.py discards word prefixes already dominated for their own matrix and keeps short suffix information alongside the quotient. The first implementation of the backward search in exactmat_first.py exceeded Python recursion depth. Batching forced B strings in exactmat.py removed that failure. The search found X,Y at bound eight, and another pair at bound sixteen (efficient.txt). Both are examples, with no assertion of minimal relation length. seeds.py and seeds.txt illustrate why the entering ratio matters when only one output is requested. At r=4 the first map has only one efficient pair from zero despite its two reusable implementations.

## TWO-53. Pruning the inverse search without losing an efficient route

The third power limit in TWO-51 can be crossed by bounding what an unfinished route could still achieve. In the notation of TWO-48 put (n,b) for the length and binary scale exponent accumulated backward so far. The remaining pair (p,q) is primitive. For a prefix of length h reaching it at scale 2^e, start from (1,1). A doubles the sum and B never more than doubles it. Thus

    2^e(p+q) ≤ 2^(h+1),      h ≥ e + ℓ,      ℓ = ceil(log₂(p+q)) − 1.

Consequently every completion takes at least N=n+ℓ steps and its relative probability factor 2^(b+e)/3^(n+h) is at most 2^b/3^N. The omitted common factor is (p_final+2q_final)/3. If a known route (m,d) has m≤N and 2^d/3^m≥2^b/3^N, discard this branch. In particular for b>d it suffices to check 2(b−d)≤3(N−m) since 8<9. Another sufficient test follows from the unrounded inequality, using 2^(ℓ+1)/(p+q)≥1 as a multiplier on the upper bound. At a repeated primitive pair we may also drop a slower suffix with no higher probability. No suffix must remember its final support, by TWO-48.

The witnesses tested at target M^k(3) are

    (n,b)=(1+45k+3j, 10k+5j),   0≤j≤k.

They exist by TWO-50. The primitive scale is exact because det M=1. The same bounds certify the full projective map frontier for M^k. Any other word for that map would give a scalar competitor by applying it after A from ratio one, while the exhibited words already realize the maps.

Run python3 -B prune.py. For k=1 through 4 the revised Python search closes after retaining respectively 218, 3638, 70848, 1674663 distinct ratios. See prune.txt. The preliminary prune_first.py used an unproved long-gap shortcut at 300 and could introduce negative integer exponents in a comparison. Its counts in prune_first.txt are superseded. The revision uses integer inequalities and skips the dominated B predecessor at ratio three as justified in TWO-48.

### Larger cases

The installed engine has no bounded-memory enumerator of the two inverse branches with Pareto pruning. fast.cpp is an additional integer search instrument. It uses the same inverse edges with a direct-mapped cache of 2^22 records. Both operands must match exactly before a dominance comparison. Overwriting an entry cannot create an incorrect match. The sum p+q never increases under any inverse operation. limits.py checks that the six initial sums fit unsigned 128-bit arithmetic and builds the integer comparison table min j with 3^j≥2^i. For forced B runs reaching length 800, use b≤n from the scalar recursion and (2/3)^800 below the last witness probability factor at every tested k, checked in limits.py. The ceiling is thus a proved pruning threshold for these inputs. Assertions reject any uncovered base case.

Reproduce with GNU C++17 and Python 3.11+ in the peer folder. Keep assertions enabled.

```sh
python3 -B limits.py > limits.txt
g++ -O3 -std=c++17 fast.cpp -o fast
cat scale.txt limits.txt | ./fast
```

The rows in fast.txt give power, total calls, exact cache dominations and upper-bound cuts. The first four compare with the Python route. The counts can differ because the Python rule is slightly weaker and the cache policies differ.

## TWO-54. How many efficient times can a target have?

For the unrestricted zero-start problem of TWO-48 the frontier size at reduced ratio p/q is O((1+log q)²), independent of the numerator. The statement concerns the number of choices. Actually printing a long command sequence can still cost much more.

Define ℓ=ceil(log₂(p+q))−1 and the integer slack n−b−ℓ for an efficient pair in the notation of TWO-48. This is nonnegative by TWO-53. Between successive efficient pairs Δn>0 and 2^Δb>3^Δn, so Δb>Δn. Slack therefore falls strictly. The number of choices is at most one plus the first slack. Forcing the same suffix on all routes shifts every time and log probability equally and preserves the frontier size.

Strip forced inverses until the ratio is in (2,3]. Above three undo B in bulk. Between one and two undo A and reduce, which decreases the denominator. Treat 1 and 2 separately by TWO-48. At 3 the answer follows from one A. It suffices to construct a short A,B word from 1 through 3 for the remaining branching ratio. Below, letters describe the order of undoing steps.

Write r=2+δ with 0<δ<1. For δ≤1/2 undo AA to reach 2(1+δ)/(1−δ). Otherwise undo B then A to reach 2/δ. These formulas give numbers in (2,6]. Subtract ones by undoing B until back in (2,3]. A round costs at most five letters. Before reduction the new denominator is (1−δ)q or δq respectively, so never increases and drops to at most 9q/10 on [1/10,9/10].

If δ>9/10 the next displacement from two is 2(1−δ)/δ<2/9. If δ<1/10 the next displacement is 4δ/(1−δ), at least four times as large and below 4/9. Since the displacement starts at least 1/q, after at most 1+ceil(log₄ q) exceptional rounds the algorithm enters the contracting range or terminates. Thus the number of rounds is at most (2+ceil(log₄ q))ceil(log_(10/9) q) for q>1. Reverse the word after adding the initial A. An A-starting path can reach any desired variable support by TWO-48. This bounds the shortest time and hence the number of efficient pairs. For the exceptional targets 1,2 there are at most two choices.

Run python3 -B slack.py and python3 -B short.py. slack.txt checks the strict slack law on all reduced targets with 3≤p≤300. short.txt records the longest constructed words in the branching range through denominator 200 (38 steps at 557/188) and direct forward reconstruction at q=10^j+7 for j=4,10,30,100,300. At j=300 the two targets 2+1/q and 3−1/q use 3878 and 3977 letters respectively. These are construction lengths, with no minimality asserted.

## TWO-55. Independent exact logarithmic check of the feedback gain

The two six-step histograms in replay.txt contain ten list sizes each. gain.py translates all twenty terms into a weighted logarithmic sum, fixed minus adaptive, and subtracts 27 ln 3 + 30 ln 5 − 108 ln 2. Live GEN5_LOG_EXPRESSION task TWO_GAIN_ID returned COMPLETED, EXACT_LOG_EXPRESSION and exact_zero true. Thus the compressed gain in TWO-30 agrees exactly with the full histogram expression before division by 729 ln 2. See gain.json and gain.full.json. The native call checks the compression identity, while the optimization and path replay are offline.

**TWO-55D.** The runner displayed only 12000 characters of each full return. Both complete JSON files were copied from the indicated native return records. The top-level field for output is returned. The complete TWO_SWITCH3 record agrees with the displayed interval in TWO-4. Source metadata is retained separately from the public instructions.

**TWO-56.** The bounded-memory search gives the same complete frontiers at powers one through four and closes the fifth power after 128504825 calls. For k=5 the six efficient times from zero are 228,231,234,237,240,243. Each increase multiplies the probability by 32/27. These powers require no intermediate checkpoints.

**TWO-57.** The sixth power also closes, after 14939691113 calls, 664848638 cache dominations and 3273639824 bound cuts. Its seven efficient times from zero are 273,276,279,282,285,288,291. Thus all tested powers through six retain every checkpoint tradeoff even when only the final target matters. No uniform-in-k assertion follows from this finite enumeration. TWO-58–62 below settle unbounded growth for a separated family.

## TWO-58. No limit on the number of efficient stopping times

Even when only the **final** posterior is requested, a single target can have arbitrarily many efficient stopping times. This resolves the general size question in TWO-57. The trick is to separate copies of M with long stretches of A. A stretch drives the ratio near two. At the same time it leaves a signature in the counts that forces every efficient program to respect the intended update.

Use column vectors and ordinary matrix order in this section. Start with P₀=(3,1)ᵀ and set

    Pᵢ = M A^Lᵢ Pᵢ₋₁

with Lᵢ sufficiently large depending only on the preceding construction. Keep the raw vectors without cancelling factors. For **every** H≥0 the target ratio of A^H Pₘ has exactly m+1 efficient pairs. Relative to the raw target vector their lengths n after preparation and scales 2^b are

    n = 1 + H + Σ Lᵢ + 45m + 3j,     b = 10m + 5j,     0≤j≤m.

If the raw target is (u,v) the actual branch probability is (u+2v)2^b/3^(n+1), and actual time n+2. Any desired final segment is allowed. The construction gives the same frontier for a request specifying the entire composed map after the initial A, by restriction to its action at three as in TWO-53.

### Why long stretches enforce the update

Write S(x,y)=x+y and D(x,y)=x−2y. Then SA=2S and DA=−D. Use e=(2,1)ᵀ and f=(1,−1)ᵀ, so 3v=S(v)e+D(v)f. At m=0 the target is primitive since |D|=1. Repeated A achieves the maximum possible sum each step, so a route with b≥0 must take at least 1+H+b steps and the displayed pair dominates.

For the induction let P be fixed from the previous stage. D(P)≠0. Consider T=A^H M A^L P. As L grows, the exponent of two dividing D(T) is eventually constant, uniformly in H. Indeed

    3D(T) = (−1)^H [2^L S(P) D(Me) + (−1)^L D(P) D(Mf)],

where D(Me)=953873 and D(Mf)=−151316. No odd prime divides both coordinates since all matrices have determinants signed powers of two and P₀ is primitive.

By TWO-48 it suffices to consider efficient words from (1,1) beginning with A. Their final count vector is 2^b T for an integer b bounded below independently of H,L. Write n=H+L+t and N for the number of B letters. Since each B grows the sum by at most 3/2 and S(T)≥2^(H+L), we have

    b ≤ 1+t − N log₂(4/3).

One exhibited route has fixed adjusted length t₀ and scale exponent b₀ by induction and Y. For t>t₀ efficiency requires b>b₀+(t−t₀)log₂3. Hence t and N are bounded in terms of P alone.

Suppose there are competing efficient pairs outside the displayed list for arbitrarily large L, allowing H to vary. Strip at most H trailing A's, leaving h of the specified H unstripped. If h>0 the remaining word must end in B, since its target exceeds one. Then h is bounded. Indeed A^h M A^L P has ratio r approaching 2 uniformly as h grows. A last B requires r>2, and undoing it gives 1+(r−2). Undoing the then necessary A gives 2/(r−2), which forces arbitrarily many B's as r approaches two. This contradicts bounded N.

Pass to a subsequence with fixed h,b,t,N. The remaining word has length L+h+t. Split into A runs separated by B, passing to a further subsequence where each run length is constant or tends to infinity. Take the last diverging run A^R. Its fixed suffix W begins with B, since the limiting ratio A^h M(e) differs from two. Let V denote the count column immediately before that run. Then

    A^R V = 2^b C A^L P,        C = W⁻¹ A^h M.

The ratio on the left tends to two for every sequence of positive V. Consequently C preserves the line of e. Also S(A^R V) is divisible by 2^R. In

    3 S(A^R V) = 2^b [2^L S(P) S(Ce) + (−1)^L D(P) S(Cf)]

the first term is divisible by arbitrarily large powers of two as L grows, since C has fixed dyadic entries. The second must vanish. Thus C preserves the line of f too.

Both eigenvalues are signed powers of two because C and its inverse have dyadic entries and e,f have unit coordinates. They agree modulo three since e≡−f there. Their ratio is therefore (−2)^j for some integer j. Equivalently

    W = 2^d A^h M A^j

for an integer d, with positive scalar by the action on e. In particular the actual prefix before W implements the ratio of A^(L−j)P. The induction hypothesis applies for large L. The following finite calculation bounds the cost of W.

### TWO-59. Six small matrix problems suffice

Write u=length(W)−h−j. By determinants the A count is h+j+2d and the B count is u−2d. Compare (u,d) to (45,10) and (48,15). If dominated, replace the prefix by an efficient one for A^(L−j)P and implement its same induction choice for A^L P instead, followed by Y or X and h A's. This accounts even for negative j. Thus if u>48 then d>15+(u−48)log₂3. Also d≥−2 by applying D to Wf, since D(Mf)=−151316 is divisible by exactly four. Hence W contains at most 52 B's.

When h>0, W ends in B. On e the ratio after M is 4326671/1686399, above two. A reverses the sign of the departure from two, so h is even. For h=4 the forced predecessor 2/(r−2) exceeds 66, requiring at least 64 B's. This quantity grows with even h by the sum and difference laws. Therefore h=0 or 2.

Since W starts with B, W(−f) is nonnegative. In particular

    S(W(−f))/S(We) = (−2)^(−j) 953873/6013070

is positive and at most one. Thus j is even and at least −2. For a lower bound compare the two columns on −f and e as letters are applied. After B they are (0,1) and (3,1). After BB they are (1,1) and (4,1), giving a permanent componentwise ratio at least 1/4. After BA followed by k B's they are (2,0) and (5+3k,3). The next A gives (2,2) and (11+3k,5+3k). Whether the word ends before this A or continues, the sum ratio is at least 2/(11+3·52), ruling out j≥4. The single B case has sum ratio 1/4.

Run python3 -B barriers.py. For h=0,2 and j=−2,0,2 the normalized inverse enumeration of TWO-50 gives adjusted pairs (45,10),(48,15) for nonnegative j and only (48,15) for j=−2. The extra rows h=4 or j=4 in barriers.txt give the same pattern. Hence every competing pair is dominated or in the displayed list after combining with the induction hypothesis. All listed pairs exist and increase strictly in probability with time. This contradicts an unbounded sequence of exceptions and completes the induction.

**TWO-60. Diagnostic record.** A preliminary calculation of D(Mf) used the sum of the row differences instead of their difference. The corrected value above permits d down to −2. The finite range remains unchanged. A preliminary search for a pattern in the ordinary continued fractions of M^k(3) encountered repeating digits. They encode M directly and did not constrain the alternative A,B programs. The unseparated powers beyond six remain open.

## TWO-61. An explicit recipe with a size guarantee

At stage i=m of TWO-58 one sufficient spacing L is

    K=68m,    J=ceil(log₂(K+4)),    C₀=J+23,
    F=K+C₀+(K+C₀+1)C₀,    R=57m+F+C₀+2,
    L=F+R+C₀+J+4.

Any larger spacing works too. At these displayed spacings the reduced denominator q of Pₘ uses O(m² log(m+1)) bits. Thus the frontier reaches Ω(√(log q / log log q)) along this family. Run python3 -B stagespace.py. It constructs the first twelve targets by shifting S and changing the sign of D for odd stretches. It reports stage, spacing, earliest and latest times, and raw denominator and difference bit lengths. At m=12 the thirteen efficient times run from 388118 to 388154 by threes (stagespace.txt). The count of efficient choices follows from the argument below, without enumerating programs at those lengths.

### Effective argument

Use TWO-58 notation. Inductively the exponent of two in D(Pᵢ) is exactly 2i, by the formula there and Lᵢ>2i. Put E=H+Σ Lᵢ. Each column sum of M is between 2²⁰ and 2²². Hence 2^(E+20m+2) ≤ S(T) ≤ 2^(E+22m+2). For n=1+E+v the sum and divisibility bounds give

    −2m ≤ b ≤ v−20m−(2/5)N

since (4/3)^5>4. If v>45m then b>10m+(3/2)(v−45m) by comparison with all Y. Together these yield 18m≤v≤75m, b≤55m and N≤K (the strongest upper bound on N occurs at v=45m).

Strip trailing A as before. If h>0 then r>2 and (r+1)/(r−2)≥4·2^h since before those A's the ratio is between two and three. Thus 2/(r−2)≥2^h, and the forced B count gives h≤J.

Follow the remaining word backward on the **limiting** column U=A^h Me. Every first w≤F+R inverse steps on U give a positive vector with ratio strictly above one, as follows. Write W for the suffix so far. Multiply the actual target by three and apply the signed adjugate of W (sign chosen to give a positive multiple of its inverse). The result is

    2^L S(P) adj±(W) U + (−1)^L D(P) adj±(W) A^h Mf.

Each letter's adjugate has maximum absolute row sum at most two. The second term has each coordinate, and their difference, bounded in magnitude by S(P) 2^(w+C₀), using |D(P)|≤S(P) and the column sums above. The first coefficient is larger. The actual prefix is nonempty since at least L steps remained after stripping. Its second coordinate and coordinate difference are strictly positive, so those of the integer leading vector are nonnegative. The actual ratio never exceeds K+3 because A outputs at most three. Apply the same sign argument to (K+3)y−x. The additional factor K+4≤2^J is covered by the spacing even at w=F+R+1. Hence the limiting second coordinate cannot vanish, since the leading vector is nonzero. Equality of the two coordinates through w=F+R is impossible too, since one more inverse step would give either a zero second coordinate or a ratio below one.

The limiting path reaches two by F. To see this, reduce after every inverse step. The initial sum is below 2^C₀. Inverse B reduces the sum. Inverse A either halves the sum or preserves it while doubling |D|. Before two, |D| is a positive integer at most the sum. There are at most K B's, at most C₀ halvings, and at most C₀ successive doublings between them, giving the bound F (a full run of C₀ doublings already exceeds the available sum).

At the first hit let W be the suffix of length w≤F. Its first letter is B because A fixes two injectively. The next R inverse steps must be A since B would take two to one. With C as in TWO-58 the shear term 2^b D(P) S(Cf), if nonzero, has exponent of two at most

    55m + 2(m−1) + F + C₀ < R

by the adjugate bound, since dividing by the determinant can only decrease this exponent. The term containing 2^L in that same sum has exponent at least L−2m−F. To ensure this is at least R when m is large, one can instead compare **before** applying the scalar 2^b and clearing the determinant as follows. Multiply the sum identity by det W and divide by 2^b. The left has exponent at least R−b+w_A, where w_A counts A in W. The first right term has exponent at least L, and the second if nonzero at most 2(m−1)+F+C₀. Both R−b+w_A and L exceed the latter bound. Thus the shear vanishes.

The two eigenvalue exponents of C are between −w and h by denominators of C and its inverse. Hence |j|≤w+h<L, allowing induction as in TWO-58. The sum bounds plus cancellation of at most 2^(2m) and the bounded final ratio give the stated bit size and growth.

**TWO-61D.** A preliminary recipe omitted J from the final spacing. Its twelve-stage example gave times 388009 through 388045. The extra J absorbs the factor K+4 in the boundary comparison. Only the revised recipe is used in the guarantee here.

## TWO-62. Linear spacing and a square-root lower bound

Replace F in TWO-61 by

    F=K+C₀+(min(K,4C₀)+C₀+1)C₀.

The same conclusion holds. In the limiting descent up to the first hit of two, count maximal blocks of consecutive inverse B's. Each ends at ratio x≤3, since the next step is inverse A or we have reached two. The last subtraction alone drops the sum by a factor (x+2)/(x+1)≥5/4. More precisely, in bounding the steps **before** a hit, even an unfinished block contributes at most K B letters overall and no further A run yet. Since (5/4)^4>2 there are at most 4C₀ completed blocks. The runs of sum-preserving A steps are therefore interrupted at most min(K,4C₀)+C₀ times by B blocks and halvings together. This gives the revised F.

Now Lᵢ=O(i+log²(i+1))=O(i). Using these spacings gives Θ(m²) bits in the reduced denominator and m+1 efficient times. Thus the maximum frontier among targets with at most B denominator bits grows at least as √B, since one may take m proportional to √B. Run python3 -B linearspace.py for the revised twelve-stage instance with times 138598 through 138634 by threes (linearspace.txt).

## TWO-63. Small enough for an actual replay

For a target with thirteen efficient stopping times the spacing can be cut further. Run python3 -B limitdepth.py and python3 -B compact.py. The second command constructs and replays **all thirteen programs** through the SAMcalc carry graph, checking the target support, ratio and success probability. The times are 7454,7457,…,7490. See compact.txt for the time and exponent, compact_codes.txt for command and response on each line (subtract one from each digit to get a balanced trit). All reach support 1. Each additional three readings buys the same 32/27 probability multiplier. This is exact replay of specified branches. It does not require waiting for a random experiment to hit any of them.

### TWO-64. Counting the A steps on the limiting paths

For m≤60 we have J≤12 in TWO-61. The stripped parameter h is even, since M sends positive ratios above two and the remaining word when h>0 ends in B. Start at U=A^h Me and invert on ratios strictly above one until reaching one or two. limitdepth.py maximizes the number of A steps. From p/q use (2q,p−q) reduced for inverse A if p≤3q and (p−q,q) for inverse B if p≥2q. Above three take the forced B run at once. Descent terminates by the sum and difference argument of TWO-61. In order h=0,2,…,12 the maximum A counts are 38,49,51,53,55,57,59 (limitdepth.txt). The next columns give the separate maxima of B letters and B calls counting a forced bulk run above three as one call.

### TWO-65. Why the shorter spacing works

Use the following replacement in stages m=1,…,60 with J,C₀ as before.

    R=57m+2C₀+3,     L=R+59+2C₀+J+6.

Track a suffix W containing a letters A, for which the limiting inverse W⁻¹U has positive coordinates. Each is at least 2^(−a), by the determinant. Thus each row sum of W is at most 2^a times the largest coordinate of U, bounded above by 2^(a+C₀). This controls even very long runs of B letters. In the comparison in TWO-61 the adjugate now has maximum absolute row sum ≤2^(a+C₀+1), and appending one inverse letter raises this bound by at most a factor two. Therefore the error in each coordinate of the comparison for that next step is bounded by S(P) 2^(a+2C₀+2). The extra factor 2^J still leaves it strictly smaller than 2^L S(P) whenever a≤59+R.

Start with empty W and proceed by induction. The leading ratio after each next step lies in [1,K+3] by the same sign argument. It cannot be one if another inverse step is available (use one more comparison). If the actual word runs out first, its ratio is one. The leading ratio must then equal one by the strict error bound applied to the coordinate difference. This too is impossible, because an invertible map sends the two different input ratios of A^L P and e to different ratios. Consequently the path continues to the first limiting hit of two with at most 59 A letters and then R more inverse A steps. At most 59+R A letters are needed before any final boundary check.

For the suffix W up to the first hit, |S(Cf)|≤2^(2C₀+2) by the row sum estimate after division by |det W|. The exponent of two in a nonzero dyadic rational is bounded above by its base-two logarithm in absolute magnitude. Thus a nonzero shear term after multiplying by 2^b D(P) has exponent at most 55m+2(m−1)+2C₀+2, below R. As in TWO-61 the term involving 2^L has strictly larger exponent than this shear term, since L−a>2(m−1)+2C₀+2 before restoring the common 2^b. The sum must be divisible by 2^R, so the shear vanishes. Also |j|≤a+h<L. The rest follows from TWO-59.

The shorter recipe is an option for the first sixty stages of an arbitrary longer construction. Subsequent stages may use TWO-62, which requires only the established frontier for the previous stage and its sum and difference bounds.

## TWO-66. A random-command reader hides two predetermined moves

What happens when commands are fresh uniform trits, independent of the hidden stream? Follow the one nonreset reading for each chosen command, starting on a segment. There are two different experiments. One draws the commands and follows that edge in a simulation. The other watches actual readings and keeps only surviving records. Long surviving records turn out to have a **singular continuous distribution of posterior ratios in the limit**, even though every interval gets positive mass. The two experiments explain why.

First ignore survival probabilities. The current label forces the next **two** arithmetic letters regardless of commands. The first is A or B according to TWO-44. Every successor label has the same letter as every other successor of this source. Now count how many of the three possible commands make the third letter A. Call that count c. Its entire transition rule is

| c | second letter | next classes in some order |
|---|---|---|
| 1 | A | 2,2,3 |
| 2 | B | 1,2,3 |
| 3 | A | 1,1,3 |

Run python3 -B laggraph.py for the full fifteen-row table and python3 -B renew.py to check the rule on every row. The class of the successor depends only on the command just drawn and the current support. At uniform c, conditioning on second letter A leaves 1 and 3 equally likely. These two rows averaged give uniform next class, just as row 2 does. Hence starting with uniform class, the letters from the second onward are iid with probabilities 2/3 and 1/3. Even from a specified label, after the first B among these letters, the subsequent letters have this iid law in the simulated experiment. Here conditioning uses letter histories. The command history could reveal the individual classes.

**TWO-66D.** An initial partition refinement tried to preserve all point transitions too. lump.py groups equal sets of possible command distributions recursively, with a signature of affine outgoing masses for segments and exact seed ratios for point-to-segment transitions. This gave 32 labels including explicit zero entries. iid.py averages command distributions first and removes zero entries, giving 22 labels. These were intermediate reductions, with no minimality claim. Focusing on the unique nonreset edge gave the smaller rule above.

## TWO-67. Exact time to reset with uniform commands

For entering counts v=(x,y)ᵀ put L(v)=x+2y and take n≥1. After the forced first letter, store its resulting vector in slot c and zero in the other two slots. Each further step replaces slots (V₁,V₂,V₃) by

    (B V₂ + 2A V₃,   2A V₁ + B V₂,   A V₁ + B V₂ + A V₃).

Call the sum of L across the slots Wₙ. The probability of n nonreset steps is

    Wₙ / [3·9^(n−1) L(v)].

This follows by summing the telescoping branch probabilities in TWO-44 over the first n−1 commands. The last command does not affect the last letter. From n=2 onward V₂−V₃=−(V₁−V₃). Put Δ=V₁−V₃. Then Δ maps to −AΔ and V₃ maps to (2A+B)V₃+(A−B)Δ. This triangular system gives

    Wₙ₊₄ − 3Wₙ₊₃ − 13Wₙ₊₂ + Wₙ₊₁ + 14Wₙ = 0,     n≥2.

Its polynomial factors as (z²−4z−7)(z²+z−2). Thus the four possible multipliers for the actual tail are (2±√11)/9, −2/9 and 1/9. The positive leading multiplier occurs for every segment because one can force a class 2 within a bounded prefix with positive probability and then average iid letters. The latter gives powers of the positive matrix 2A+B, with positive leading coefficient.

Run python3 -B iidsurv.py and python3 -B renew.py. The first lists W for (1,1) and the residuals after removing the quadratic for 2A+B. Keeping only that quadratic misses two additional modes. The second checks the formula against direct unnormalized propagation through all nine command and output pairs on the Gaussian graph, at (1,1),(1,0),(7,5) on each support for n=1,…,13. It sums the recurrence at 1/9 for the mean waiting time including the reset step. Columns after the label and class give means at ratio one and at its infinite limit. All intermediate means interpolate linearly in x/(x+2y). Hence the infimum over segment starts is 94/57 at the limiting BB class and the supremum is 309/88 at the limiting AA class 3 (support 8). Compare 19/4 under designed commands in TWO-42.

## TWO-68. Every interval gets survivors, yet almost all ratios are missed

Start at any variable segment. Draw independent uniform commands and hidden trits. Condition on n readings without a reset. Set z=x/(x+y) for the final count pair. The conditional distribution converges weakly to a common law on [1/2,1]. It has **full support, no atoms, and gives probability one to a set of Hausdorff dimension at most 47/50**. Thus random survival selects a thin set of uncertainties. Finite records always have rational posteriors. In the limit the total mass of rational points is zero.

### From letters to a limiting measure

First work after the iid restart in TWO-66. For a word with chronological product W (last matrix at left) and a occurrences of A the conditional weight is proportional to

    2^a L(Wv).

This includes both command probability and survival. Let G=2A+B, λ=2+√11 and u a positive eigenvector for λ. The normalizer over words of length n is L(G^n v). A specified suffix W of length k has limiting probability

    π(W)=2^a L(Wu) / [λ^k L(u)]

by summing over prefixes and diagonalizing G. These probabilities are consistent under adding an earlier letter since Gu=λu. They also give a uniform limit over entering ratios because v can be normalized on a compact interval and the leading coefficient stays strictly positive.

Given the suffix, z belongs to I(W), the image of [1/2,1] under W. In this coordinate A acts by 1−z/2 and B by 1/(2−z). Thus A halves distances and B is nonexpanding. Many A's give small intervals. With boundedly many A's there is a long B run, and B^j maps the interval to one of length 1/(j+2). Hence maximum diameter tends to zero. The consistent probabilities on nested intervals define the desired weak limit μ in the iid case, by uniform approximation of continuous test functions. Every interval is visited since A and B images cover the entire original interval and every suffix has positive probability.

This also gives convergence from each original label. Before the first B among letters from the second onward the command probability of k successive A's is at most (2/3)^(k−1), by counting transitions staying within classes 1 and 3. Each such step grows the sum at most twofold. Thus the chance including survival of this prefix is O((4/9)^k). The remaining conditional survival for n−k steps is O((λ/9)^(n−k)) uniformly by TWO-67 and compactness. Dividing by the total survival gives an O((4/λ)^k) bound on delay of the restart even among surviving records. After any fixed restart time the iid argument applies with the new entering vector, since the earlier survival weight depends only on earlier letters. Taking k large gives the common limit.

### TWO-69. No point can hold mass

Weight μ by S/L evaluated on its ray, where S(x,y)=x+y. The resulting finite measure ν is equivalent to μ. The suffix rule gives an invariance equation for ν. Under A move each mass forward with multiplier 4/λ, and under B with multiplier (2−z)/λ, then add. Indeed the multipliers are the letter multiplicities times the change in S divided by λ. This follows first on finite atomic distributions given by words starting at u, then by continuity in the limit.

In ratio r=x/y, A has image [1,3], B has image [2,∞] including infinity. Divide out the common 1/λ for one step. At a point the sum of incoming multipliers is at most 4+3/2. For 2≤r<3 the B predecessor lies below two so it has only an A predecessor. Thus over two steps the sum is at most

    4·(11/2) + (3/2)·4 = 28 < λ².

At r=3 the A predecessor is one and the bound is 4·4+(3/2)(11/2). Outside the overlap there is just one immediate predecessor, giving at most 4·(11/2). Therefore the supremum of point masses is bounded by itself times 28/λ² and vanishes.

### TWO-70. A cover with shrinking total length

For W of length k write s(W)=S(Wu)/S(u). The suffix probabilities are within constant factors of 2^a s(W)/λ^k. With ρ=1771/1000<λ/3, the probability of s(W)<ρ^k is at most a constant times (3ρ/λ)^k because the multiplicities sum to 3^k. These probabilities are summable. Almost every nested path eventually has s(W)≥ρ^k at every depth.

Normalize the endpoints by S, using (1,0) and (1/2,1/2). Their sums after W differ by at most a polynomial factor. Indeed if (c,d)=S W as a row, its ratio d/c starts at one and right multiplication by B adds one while A sends it to 2/(1+d/c). Hence d/c≤k+2. Both endpoint sums are at least s(W)/(k+3). Taking determinants of the endpoint columns before and after normalization gives

    |I(W)| ≤ (k+3)² 2^a / [2 s(W)²].

At depth k sum the powers d=47/50 of these lengths over the large-growth words. The result is bounded by a polynomial times

    [(1+2^d)/ρ^(2d)]^k,

which tends to zero exponentially. Indeed 2^d<48/25 and (73/25)^50<ρ^94. Taking a countable union over possible starting depths of the eventual growth condition gives the claimed dimension bound. This is compatible with full support because the full-measure set can be dense.

Run python3 -B pressure.py for the four integer comparisons and finite iid-restart histograms from (1,1) at lengths 4,8,12,16,18. The ten entries are conditional masses in equal half-open bins of width 1/20 starting at 1/2. For example the bin [0.65,0.70) receives 0.540398 at depth eighteen rounded to six decimals (pressure.txt). The limiting conclusion uses the cover argument.

## TWO-71. A random reading law recognizes rational numbers

The thin distribution in TWO-68 has a precise arithmetic signature. Zoom in on any finite ratio r>1, using z=r/(r+1), and let h be the width on each side. Write

    α = log₂((2+√11)/4) = 0.410510654836… .

* Every interval of length h has mass O(h^α), uniformly.
* At **every rational** r>1, the mass on each side separately is Θ(h^α).
* At **every irrational** r>1, even the combined mass is o(h^α).

Thus the ratios a finite program can write are exactly the interior points where the limiting law reaches its sharp concentration scale. This statement uses asymptotic masses. It gives no finite-resolution decision rule for arbitrary real inputs.

### The weight that handles overlapping branches

Use ν from TWO-69 and λ=2+√11. On the interior define

    f(r) = 2^(2−r)                 for r≥2,
    f(r) = 2^(2−2/(r−1))         for 1<r<2.

The measure σ=ν/f is finite. Above three the only inverse letter is B and each unit of extra ratio costs at least a factor λ/(3/2)>2 in mass. This sums even after weighting by 1/f. Below two the only inverse is A and f agrees with its value at that predecessor. The endpoints have zero mass.

For σ, each incoming mass multiplier in TWO-69 gains the factor f(predecessor)/f(r). Multiply also by the inverse derivative in z raised to α. The inverse derivative is 2 for A and (1+1/r)² for B. Call the resulting two weights a and b, setting them to zero outside the corresponding image. Below or at two they are 1,0. At or above three they are 0,2c with

    c = (1+1/r)^(1+2α) / λ < 2/5      (r≥2).

Indeed 5.31<λ<16/3 and α<5/12. The integer comparisons are in holder.py. In the overlap put δ=r−2. Then

    a=2^(δ−4δ/(1−δ)),     b=c·2^(2+δ−2/δ).

Everywhere a+b≤1, strictly for r>2. For δ≥1/2 in the overlap, a≤1/8 and b≤4/5. For 0<δ≤1/2, a≤2^(−3δ)≤1/(1+2δ)≤1−δ, and 2^(2+δ−2/δ)≤δ. For the last inequality divide by δ. The quotient increases by logarithmic differentiation and is below one at 1/2. All coefficients extend continuously to the relevant endpoints and are Lipschitz in z, since the exponentials tending to zero at a finite boundary dominate their derivative factors. Run python3 -B holder.py for constants and sample weights (holder.txt).

### TWO-72. From point weights to a uniform interval bound

Fix an interval I of length h in [1/2,1]. An inverse image lies inside an interval of length d h, where d=2 for A and for B is the maximum inverse derivative on the part of I covered by B. For small h these enlarged intervals fit in the full domain and 1≤d≤9/4. Omit an empty inverse. Take the supremum of the incoming σ multiplier on each part and multiply by d^α, obtaining aₕ,bₕ. By the Lipschitz bounds just established (also for the multipliers without derivatives), for some constant C

    aₕ+bₕ ≤ 1+C h,      bₕ ≤ 4/5+C h.

Choose D sufficiently large. For all sufficiently small positive h,

    aₕ exp(−Dh) + bₕ < 1.

Indeed if aₕ<1/10 this is immediate for small h. Otherwise the loss is at least Dh/20 when Dh≤1, so take D>20C.

For any positive lower cutoff, maximize σ(I) exp(Dh)/h^α over all intervals of width at least that cutoff. The maximum exists by absence of atoms. If attained at small h the inverse intervals have widths at least h, so the same maximum bounds their normalized masses. The invariance equation would then bound the maximum by itself times the preceding strict factor, impossible. Thus a fixed positive width lower bound suffices for the maximizer independently of the cutoff. This gives the uniform estimate for σ, hence ν and μ. In particular every full-measure set has Hausdorff dimension at least α by the covering definition.

### TWO-73. Equality at all rationals

The point z=2/3 (r=2) is fixed by A. Its two sides interchange and widths halve. In ν the contribution of n successive A's has mass (4/λ)^n times the original mass. Each side starts with positive mass by full support. Taking the least n that shrinks a fixed side interval into the desired width gives the lower bound by a constant times h^α. The upper bound is TWO-72.

Every finite rational ratio above one can be reached from two. First B gives three, and TWO-48 reaches all nonexceptional rational ratios via three. A fixed finite word has nonzero derivative and positive continuous mass multipliers there. It transports the two lower bounds to the two sides of the new point, possibly interchanging them. The bounded positive change from ν back to μ preserves the result.

### TWO-74. Strict decay at every irrational

For each irrational ratio define H(r) as the upper limit of σ([z−h,z+h])/h^α as h decreases to zero. It is bounded uniformly. By continuity and the inverse derivatives,

    H(r) ≤ a(r) H(A⁻¹r) + b(r) H(B⁻¹r),

omitting unavailable terms. All predecessors are irrational. If H is positive anywhere, at each step choose a predecessor with greatest H. It has value at least the current value divided by a+b. The path is nondecreasing and bounded in H, so a+b must tend to one. At least every second point lies above two, since below two the sole inverse A lands above two. All points above two must then approach two by the strict gap on every closed region bounded away from two, including infinity.

Near two the B weight tends to zero. The A predecessor must carry almost the whole bound. To make the path choice rigorous, if B was selected arbitrarily late near two, its predecessor would approach one from above, followed necessarily by an inverse A taking it toward infinity. This contradicts the preceding conclusion for points above two. Therefore eventually only inverse A occurs. It doubles distance from 2/3 in z at every step and cannot continue indefinitely from an irrational point in the bounded interval. Hence H=0, as claimed.

### TWO-75. The endpoints

For ν the tail above R>3 satisfies ν([R,∞])≤(3/(2λ))^floor(R−3) ν(total) in ratio coordinates. Below 1+ε with ε<1 use the inverse A to obtain the tail above 2/ε times 4/λ. Thus both endpoint masses in z decay exponentially in reciprocal width, up to fixed factors, and the same bounds hold for μ. These endpoints are excluded from the interior rationality test.

## TWO-76. An exact calculator for the limiting law

Despite the thin support in measure and the dense set of sharp concentration points, **every interval with rational endpoints has an exact probability in Q(√11)**. For instance the probability that the ratio is at most two is

    72/175 + (18/1925)√11 = 0.442441166870855… .

Here is a short offline example after saving distribution.py with the staged calculator.

~~~python
from distribution import F, cdf, show
show(cdf(2))
show(cdf(F(7,3))-cdf(F(3,2)))
~~~

The first two output columns are the coefficients of 1 and √11. The next two give outward decimal bounds from SAMcalc TernaryBall. Use exact rationals as inputs. For the [0.65,0.70) bin of TWO-70 the limiting probability is between 0.540402362992125 and 0.540402362992126. Run python3 -B distribution.py for all ten bins (distribution.txt).

### Keep two integrals instead of one

Take ν=(S/L)μ exactly, without renormalizing. For cutoff r let V(r) be the integral of the column (z,1−z)ᵀ against ν up to ratio r. Then L(V(r)) is the desired probability. The mass multiplier in TWO-69 cancels the normalization in the projective action on this column. Put U=V(∞). It satisfies G U=λ U, L(U)=1. Thus U=(λ−1,2)ᵀ/(λ+3). For 1<r≤3, accounting for orientation,

    λ V(r) = 2A [U−V(2/(r−1))] + B V(r−1).

Set V=0 at and below one. Above three the A contribution is 2A U, so the upper tail satisfies U−V(r)=(B/λ)[U−V(r−1)]. A whole run of n inverse B steps can be taken at once since B^n has first row (1,n) and second row (0,1). At two,

    (λ I+2A) V(2)=2A U.

Its determinant λ²+2λ−8 is positive. Every other rational cutoff descends finitely by TWO-44, using both applicable branches to add probabilities here. This establishes the field claim. The staged engine has no direct operation for this vector recurrence in a real quadratic field. distribution.py packs coefficients in the two rational slots of GaussianRational. The multiplication rule for these particular slots adds 12 times the product of the second slots to the real part of the Gaussian product, replacing −1 by 11. Only the decimal display needs a square root. Very deep recursive calls can require an iterative stack and large exact coefficients can make fixed-precision display bounds wide.

### TWO-77. A live solve for the pivot

Represent multiplication by λ in the ordered basis 1,√11 by rows (2,11),(1,2). Then the pivot equation has rows

    (4,11,4,0)   (1,4,0,4)   (2,0,2,11)   (0,2,1,2)

and right side (2,0,−6/7,4/7)ᵀ. Live GEN3_COMPLEX_SOLVE at 192 bits, key TWO_PIVOT, returned COMPLETED with CERTIFIED_SOLVE. The returned four real intervals enclose −64/175, 334/1925, 68/175, −158/1925 in order and the imaginary intervals are zero. This checks the independently lifted linear solve. Run python3 -B pivotcheck.py against pivot.full.json to inspect the comparison. The derivation of the recurrence and its application to the carry process are separate from the live solve.

## TWO-78. Fourfold zoom reveals a repeating shape at every rational

At each interior rational, the sharp concentration has a further signature. Dividing adjacent mass by width to the power α **never settles to one constant**. A fourfold zoom keeps the same limiting profile. This holds on each side and for the two sides added, for either ν or μ. The profile itself is singular continuous and strictly increasing before division by width to the power α.

### The source of the profile

Set z₀=2/3, t=4/λ=2^(−α). Let F(h) be the ν mass to the right of z₀ within h, and H(h) the analogous mass on the left. For 0<h≤1/12,

    H(h)=t F(2h),      F(h)=t H(2h)+E(h)=t² F(4h)+E(h).

The first identity holds all the way to h=1/6. This is the S-weighted transfer from TWO-69. E is the B contribution from the very bottom end of the interval. It is a continuous increasing singular function of h since B is smooth with bounded derivative in z and ν is singular. Moreover E(h) is exponentially small in 1/h by TWO-75. For 0<h≤1/3 we get the limit

    G(h)=lim t^(−2n) F(h/4^n)
        =F(h)+Σ_{j≥1} t^(−2j) E(h/4^j).

The series converges uniformly by the endpoint estimate. This formula adds positive singular measures whose total masses sum finitely. A countable union of their null carriers remains null. Thus G is singular continuous, and strictly increasing by F. Extend to all positive widths by G(4h)=4^α G(h), which already holds where both arguments were defined. The left profile is t G(2h). These profiles describe all phases of the zoom because every sufficiently small width is 4^(−n) times a width in a single fixed compact band. On each such band convergence is uniform.

### Transport to other rationals

For any finite rational above one other than two, take the finite inverse tree of TWO-76, stopping at two and the endpoints. For each incoming branch, a one-sided interval of width h/4^n pulls back to a specified side of width (d h+o(1))/4^n for a fixed positive inverse derivative d in z. At an image boundary omit a branch on the uncovered side. The error in replacing a continuous mass multiplier by its value at the point vanishes after rescaling, by TWO-72. Monotonicity and continuity of the limiting profiles allow the small change in width by squeezing. The endpoint profiles are zero by TWO-75. Thus the limit on each side is a finite positive combination of scaled profiles at two. There is at least one such term by TWO-73. Changing to μ multiplies the limit by the local L/S. The sum of both sides also remains singular and increasing.

If the normalized mass had a limit it would be positive by TWO-73. The profile for every h would then equal that constant times h^α, an absolutely continuous function on every compact positive interval. This contradicts singularity and strict increase. In particular the oscillation here involves the leading term itself.

### TWO-79. A certified phase difference

Run python3 -B tangent.py. It uses the exact rational-cut calculator and bounds the uncomputed terms. For δ small the inverse B near z₀ followed by inverse A gives the tail above R=2/(9δ)−2/3 in ratio units. Hence for m=floor(R−3)≥2,

    E(δ) ≤ (1/4)(3/10)^m

by the two multipliers and TWO-75, since ν(total)≤1. Each further quartering at least quadruples m while t^(−2)<2. After j terms the omitted sum is at most 2^j (3/10)^m using δ=h/4^(j+1), by geometric summation. For j=3 and h=1/12,1/24,1/16,1/32 this is below 10^(−200). The TernaryBall bounds in tangent.txt therefore give

    0.0041710062792352 < G(1/12) − G(1/24)/t < 0.0041710062792355.

The two widths differ by a factor two. A constant times h^α would give zero.

### TWO-80. The two remote tails

For R≥3 write R=n+s with 2≤s<3. Then TWO-76 gives U−V(R)=λ^(−n) B^n [U−V(s)]. Both coordinates in brackets are uniformly positive by full support above three. Thus each of ν and μ has upper tail Θ(R λ^(−R)). At the opposite end the mass through 1+ε is Θ(ε^(−1) λ^(−2/ε)) as ε decreases to zero, since the sole inverse A gives exactly the ν upper tail at 2/ε multiplied by t. This sharpens the estimates in TWO-75.

## TWO-81. The smallest zoom factor is exactly four

The limiting right profile G of TWO-78 itself has the rationality signature of TWO-71. At a positive rational width h it has increments of order ε^α on both sides, and at an irrational width its increments are o(ε^α).

Here are details justifying passage through the series. By rescaling take h in (0,1/12). F has the signature directly since z₀ is rational. In every fixed E term the endpoint after inverse B depends by a rational fractional linear transformation on the width, so an irrational remains irrational. It is an interior point and all multipliers are continuous, so each such increment is o(ε^α) at an irrational. Furthermore, around h in a fixed compact subinterval of (0,1/12), the argument of f in the B predecessor is 1+O(4^(−j)) in term j. Thus f there is at most C exp(−c 4^j) for constants c,C>0. By TWO-72 applied to σ, the bounded B inverse derivative and 4^(−jα)=t^(2j), each rescaled increment is at most C' exp(−c 4^j) ε^α. The summable bound permits taking the limit. At rational widths the F term alone supplies the lower bound and the same estimates give the upper bound.

Consequently any positive zoom factor s with G(sh)=s^α G(h) for all h must be rational, since it carries the cusp at one to a cusp. The logarithms of all such factors form a closed additive subgroup containing log 4. They cannot be dense because the continuous normalized profile is nonconstant. Thus the subgroup has a least positive element (otherwise arbitrarily small steps give density), which divides log 4 by integer division. A rational k-th root of four for integer k≥1 is either four or two by prime exponents. TWO-79 excludes two. The least factor above one is four.

## TWO-82. Equal denominators keep the same phase

Choose any reduced rational p/q>1. Measure width now in the **raw ratio**, so the intervals are in r, not z. The exact right-hand profile is

    lim_{n→∞} t^(−2n) μ{ p/q < r ≤ p/q + h/4^n }
      = (p+2q)/3 · Z(p,q) · G(q²h/9).

On the left replace G(s) by t G(2s). All rational ratios with the same denominator therefore display **the same oscillation after one vertical adjustment**. The vertical factor is in Q(√11). The one-sided profiles have least zoom factor four. Their sum has least factor two, since G(s)+tG(2s) already has symmetry two and has the same rational cusp set, excluding further rational roots of two.

Compute Z by the finite inverse descent in TWO-76. Start with Z(2,1)=1 and Z(1,1)=0. Sum over available predecessors, multiplying by 1/λ for B, by 1 for inverse A with gcd(2,p−q)=1 and by 8/λ² for inverse A with gcd two.

### Why every path agrees in phase

Consider any complete inverse path to two, and let W be the forward word, with a A letters and b B letters. Then W(2,1)ᵀ=2^k(p,q)ᵀ. From the determinant its inverse derivative in z has magnitude

    ((p+q)/3)² 2^(2k−a).

The change from raw ratio width to z width multiplies by q²/(p+q)². The path reverses right and left exactly when a is odd. For a right interval the incoming profile is therefore G evaluated at 2^(2k−a) q² h/9 if a is even, and t times G at twice that argument if odd. By fourfold scaling both give t^(a−2k) G(q² h/9).

The ν multiplier along W is 2^a λ^(−a−b) 2^k(p+q)/3, by telescoping the sum changes. Returning to μ contributes (p+2q)/(p+q). Combining, the factor beyond (p+2q)/3 is

    (8/λ²)^(a−k) λ^(−b).

Exactly the A steps whose inverse gcd is one contributed the k factors of two in forward reduction. This yields Z above. Reversing the starting side gives the left formula by the same parity check. Each side is nonzero and has the stated least factor by TWO-81.

**TWO-83.** Run python3 -B resonance.py. For 32/17 the seven inverse paths reaching two give five distinct exponent pairs in Z. For 1423/610 there are 121 paths and 59 pairs (resonance.txt). These are all contributing paths after stopping at two, including routes that need not be efficient for TWO-48. Run python3 -B phasecheck.py. Take 3/2,5/2 and 7/2 with h=3/16. The common profile argument is 1/12. It evaluates the finite right masses by the separate vector CDF, rescales by t^(−2n) and divides by the respective vertical factors. At n=5 the results start 0.330924769, 0.329780960 and 0.329780176 (phasecheck.txt). The limiting value from TWO-79 starts 0.328556405. Finite widths retain visible differences.

## TWO-84. The two irrational exceptions

The rational-cut algorithm asks for earlier cutoffs. Which real cutoffs need only finitely many distinct arguments, allowing cycles to be solved as simultaneous equations? There is a complete classification for this recursion.

Every rational cutoff closes by TWO-76. For an irrational r>1 strip the forced inverse steps until the first s in (2,3). Below two take 2/(r−1), above three subtract ones. The graph closes **exactly** when

    s = x = (√33−1)/2      or      s = y = (x+5)/3.

The alternatives are approximately 2.37228 and 2.45743. Every such cutoff still gives a probability in Q(√11). Finite closure here concerns the inverse graph of TWO-76. An infinite graph does not determine which other methods might evaluate its probability.

### The two return routes

At an irrational s in (2,3) both inverses apply and either lands in (1,2), so the next inverse A is forced. Return to (2,3) by subtracting a nonnegative integer. Name the two children u,v by

    BA route     u+n=2/(s−2),
    AA route     v+k=2(s−1)/(3−s).

Here letters are in inverse time. Both x and y have u=v=x, with (n,k)=(3,2) for x and (2,3) for y.

### Why a finite irrational graph is quadratic

Following any infinite branch of a finite graph gives a cycle, hence a fixed point of a nonempty forward word. It contains A and acts contractively in z by TWO-68. Its integer matrix is therefore nonscalar and its irrational fixed point is quadratic. Inverting or applying the other fractional linear maps preserves the quadratic field. Write s* for the other root. After sufficiently many steps on every branch the conjugate is negative and remains negative. Indeed inverse B or inverse A applied to a negative number stays negative. Below one and positive the next inverse gives a negative value. If the conjugate could stay above one for arbitrarily many steps then s and s* would lie in the same arbitrarily narrow forward interval in z, impossible. Irrationality excludes boundary equality. Thus the negative-conjugate vertices in a finite graph form a nonempty closed set, and every path enters it after bounded time.

### The parity constraint

Use a primitive integer quadratic F(X)=aX²+bX+c with a>0 at each branching vertex. Inverse B shifts the polynomial. Inverse A replaces it before reduction by

    F(1) X² + (4a+2b)X + 4a.

The discriminant multiplies by four before division by the squared common divisor. No odd prime divides the transformed coefficients simultaneously, by invertibility of the substitution modulo odd primes. Whenever F(1) is odd the discriminant quadruples, leaving odd leading coefficient, even middle coefficient and even constant.

If b is even at a branching vertex, at least one of F(1), F(2) is odd by primitivity. Choose AA for odd F(1), or BA for odd F(2), since B shifts the argument by one. In the first case the next forced A also increases the discriminant by the parity just noted. Subsequent shifts keep b even. Repetition gives unbounded discriminants, impossible in a finite graph. Likewise with b odd neither F(1) nor F(2) may be odd, by the same first increase. This forces a odd and c even.

The first inverse A on either route now has common divisor exactly two since the middle coefficient is twice an odd integer. On BA the next branching leading coefficient has absolute value |F(2)|/2, so F(2)≡2 mod 4. On AA the intermediate polynomial evaluated at one is F(3)/2 up to sign. This must be even to prevent a discriminant increase at the second A. Hence F(3)≡0 mod 4 and F(1)≡2 mod 4 since F(3)−F(1)=8a+2b. Subtracting F(1) from F(2) yields b≡a mod 4, so c≡0 mod 4.

### Why only x survives with negative conjugate

On the finite closed set of negative-conjugate branching vertices, every child u has at most one incoming BA edge. Its conjugate satisfies −1<u*+n<0, fixing n and therefore its parent. Since every vertex sends one such edge, they form a permutation. No edge has n=0, since before the final shift the BA constant is ±2a, incompatible with the child's constant divisible by four. Thus every conjugate in this set is below −1.

For an incoming AA edge to the same vertex u the conjugate before the final shift is strictly between −2 and −1, using the AA formula at a parent conjugate below −1. Therefore k=n−1. Again this gives at most one incoming edge, hence a permutation. The two parents of u are related by

    p=2+2/(u+n),      q=3−4/(u+n+1)=8/p−1.

Thus p↦8/p−1 is a decreasing permutation of a finite ordered set. Its square is the identity. Substitution gives p²+p=8, whose only root here is x.

### Why just one extra branching value appears

Outside this set paths have bounded length until reaching x. Induct back from the last level. If both children belong to {x,y}, they satisfy

    (u+n−2)(v+k−2)=8.

When both are x this gives n+k=5 and nk=6, so the parent is x or y. When at least one is y, clearing denominators gives (x+C)(x+D)=24 or 72 for integers C,D. Since x²+x=8 this requires C+D=1 and CD≥16, impossible. This completes the classification.

### TWO-85. Exact value at the irrational fixed point

With notation from TWO-76 put P=4A²B²/λ⁴ and R=2BAB³/λ⁵ in matrix order. The branch through AA reverses twice and the branch through BA once. Substitution in the CDF recursion gives

    (I−P+R)[U−V(x)] = B U / λ.

The inverse exists by the explicit determinant calculation in irrational.py. The resulting limiting probability through x is

    (−1751524 + 225664706√11) / 982689659
      = 0.759846842173662… .

No √33 remains in the probability. The y case uses the same recurrence with its two children already known. Run python3 -B irrational.py. Besides substitution it compares the result against independently generated rational cutoffs bracketing x at one through four decimal places. At four places they enclose the result between 0.759845962343 and 0.759846907594 (irrational.txt).

### TWO-86. What changed the search

The initial rational-only conjecture overlooked x. quad.py scanned candidate primitive forms with negative conjugate but a parity error in the middle-coefficient loop skipped odd integer parts of √D, including D=33. quad.txt through 5000 is superseded. quad2.py corrected the loop and stopped at D=33. quad3.py through 1500 found only that cycle in its search and the greatest number of successive nonempty elimination rounds before exhaustion among the other scanned discriminants was three, first at 1441 (quad2.txt, quad3.txt). These scans suggested the classification. The argument above is independent of any discriminant cutoff.

**TWO-86D.** An intermediate attempt distinguished incoming AA and BA by their constant coefficients before the final shift. The AA constant after normalization is ±F(1), which can also be two modulo four. The repaired argument first uses the BA permutation and c≡0 mod 4 to exclude n=0. This restricts conjugates and forces k=n−1.

## TWO-87. The irrational exceptions have zero derivative and a fractional next scale

At **every irrational cutoff with finite inverse graph** from TWO-84, each adjacent interval of width h has mass asymptotic to C h^s. The two sides have the same positive constant C for a given point and coordinate. The common exponent satisfies

    1.433266706242180255889 < s < 1.433266706242180255917.

Thus the CDF has derivative zero there. The normalized mass converges to one value, whereas the rational cases oscillate under magnification. The result concerns derivatives at the points themselves.

### Two exact dilations

Use x from TWO-84, with conjugate x*=−1−x, and work near x. Introduce the coordinate and measure

    w=(r−x)/(r−x*),       dτ=(r−x*)/(r+1) dν.

The two return matrices in ordinary product order are

    A²B² = [3 8; 1 4],      BAB³ = [2 8; 1 3].

Both preserve the two lines of x and x*. In w they multiply by 1/D₁ and −1/D₂, where

    D₁=(x+4)²/4,         D₂=(x+3)²/2.

Indeed the row (1,−x*) is a left eigenvector with eigenvalues x+4 and x+3 respectively. The row (1,−x) has the conjugate eigenvalues. By TWO-69 the new mass multiplier for each return is constant because the reweighting replaces S by the left eigenvector. These multipliers are

    p=4(x+4)/λ⁴,         q=2(x+3)/λ⁵.

All intermediate cutoffs are strictly within their respective branch regions, so on a sufficiently small neighborhood these two returns account for the entire measure. For τ masses F₊ and F₋ on either side of zero in w coordinates,

    F±(h)=p F±(D₁ h)+q F∓(D₂ h).

The exponent s is the unique real solution of p D₁^s + q D₂^s = 1. Run python3 -B exponent.py for 65 bisections from [1,2] using SAMcalc TernaryBall.sqrt, native_log and native_exp at scale 140. The left endpoint has strictly negative residual and the right strictly positive (exponent.txt).

### TWO-88. No common zoom and a constant limit

The positive numbers a=log D₁ and b=log D₂ have irrational ratio. Otherwise D₁^m=D₂^n for positive integers m,n. In the relation after clearing denominators substitute an even root of X²+X−8 modulo a sufficiently high power of two. Such roots lift one bit at a time since the derivative is odd, and are zero modulo eight. Thus x+4 contributes exactly two factors of two and x+3 none. The sides (x+4)^(2m) 2^n and (x+3)^(2n) 4^m have different exponents 4m+n and 2m, impossible. This substitution is legitimate since the cleared integer polynomial is divisible by the monic minimal polynomial.

For completeness the convergence argument can be given directly. Set H±(t)=exp(st)F±(exp(−t)), P=p D₁^s and Q=q D₂^s. Above a fixed threshold,

    H±(t) = P H±(t−a) + Q H∓(t−b),     P+Q=1.

Both functions are continuous and bounded above and away from zero by propagating their extrema on an initial compact band covering both delays. They are uniformly continuous there and on the remaining half-line. Indeed for any sufficiently small shift, the two shifted differences obey the same averaging rule beyond a common threshold, so their supremum is bounded by that on a slightly enlarged initial band.

Translate both functions along a sequence of times tending to infinity where one approaches the joint upper limit M. Pass to a locally uniformly converging subsequence by boundedness and equicontinuity. The two resulting functions on the whole line are at most M and one attains M at zero. Positive averaging forces equality at every −i a−j b for integers i,j≥0, with side determined by the parity of j. For either prescribed parity these times become arbitrarily dense far to the left. Indeed nonnegative multiples of 2b modulo a are dense by irrationality (arbitrarily small rotation steps follow by pigeonholing), so a finite initial set already gives any requested mesh on that circle. Add b for the other parity and fill whole periods with nonnegative multiples of a. Uniform continuity now gives convergence of both functions to M at minus infinity. Averaging back arbitrarily many steps then makes both identically M.

The same argument applies to the joint lower limit. To see that these constants coincide, let H be the average of the original two functions. The quantity

    P ∫_{t−a}^t H(u) du + Q ∫_{t−b}^t H(u) du

has derivative zero by the recurrence. Along either sequence it tends to the corresponding constant times Pa+Qb. Thus both constants agree, giving the positive common limit. Smooth changes of coordinate and continuous positive changes of measure preserve the two equal side constants up to a common factor. At y both finite return branches lead to x. Their positive contributions add and the power law propagates through the remaining forced steps. This establishes TWO-87 throughout its stated domain.

## TWO-89. The irrational orbit explains both earliest collisions

Return to the two length-seven surprises of TWO-45. In ordinary matrix order write

    P=A²B²,     R=BAB³,     U=A²B³,     V=BAB².

Here the symbols are unscaled. P and R are precisely the first returns at x. U and V send x to y. The matrices satisfy

    P=R+I,      PR=RP,      UP=2VR.

Cancel the common right factor B² in the last two product identities. This gives the exact and proportional seven-letter pairs respectively, reading the factors in reverse order for chronological input. Run python3 -B returnwords.py. The script packs two columns as one Gaussian pair and checks both identities, the cancelled products and five word depths (returnwords.txt).

More generally **every word fixing x** is a concatenation of P and R. Read the word backward as an inverse path from x. Each choice leads back after the forced steps of TWO-84. At intermediate steps the ratio is outside (2,3), so one cannot stop there at x. This gives unique parsing. The matrices commute, and their projective products are distinct for distinct multiplicity pairs because their absolute derivatives at x are D₁⁻¹ and D₂⁻¹ with incommensurate logarithms (TWO-88). Thus the stabilizer as a matrix monoid is free commutative on two generators. Among n blocks the 2^n strings realize n+1 products with binomial multiplicities. For example 252 strings give the same central product at ten blocks.

**TWO-90.** Every word sending x to y is U or V followed in matrix order by such a product. Within each choice the only ambiguity is block order. Across choices, UP=2VR and the multiplicity result give precisely one possible shift. A product U P^a R^b agrees projectively with V P^c R^d iff a=c+1 and d=b+1. In that case the first matrix is twice the second and lengths agree. For any other irrational finite-graph target, strip its forced inverses until x or y. This supplies a common left factor and the same description. These irrational points serve as tests of transformations. They are approached as limits of rational posteriors in the physical register.

## TWO-91. How thin is the law at a typical surviving ratio?

The limiting law has a single almost-everywhere dimension d. More precisely, at μ-almost every z,

    lim_{h→0} log μ([z−h,z+h])/log h = d,
    0.8276687032 < d < 0.8387403254.

Thus typical points, rational points and the finite-graph irrational points have three distinct concentration scales. The typical exponent is also the Hausdorff dimension of the measure (infimum of dimensions of full-measure sets). The interval above comes from two different accounting methods for the information forgotten when the two letter images overlap.

### An experiment with the same null sets

Write v=(z,1−z)ᵀ. Use the positive left eigenvector ℓ=(2,λ−3) of G=2A+B. Reweight ν of TWO-69 to a probability m by multiplying by ℓv/(ℓU), U from TWO-76. All three measures have densities relative to each other bounded above and away from zero. From z choose letter D=A or B with probability

    p_D(z) = c_D ℓDv / (λ ℓv),     c_A=2, c_B=1,

then move to the normalized image. This leaves m stationary, by the ν invariance equation. Use its two-sided stationary process. The probability of a chronological word with product W and a occurrences of A is

    2^a ℓ W U / (λ^n ℓU).

Indeed the weights telescope before integration. The letter process is mixing since summing over a gap of k letters inserts G^k/λ^k, which tends to Uℓ/(ℓU). This gives factorization for separated finite cylinders and hence mixing by approximation. The state at any time is determined by the preceding letters through the shrinking intervals of TWO-68, so the joint process is ergodic too.

Use natural logarithms. Let h be expected negative log probability of the next letter given the current point, and H that of the previous letter given the current point. Write χ for mean negative log absolute derivative of the forward move in z. Then

    d=(h−H)/χ.

In particular let p be stationary A probability and g=E log S(Dv). By telescoping the ℓ density and using the determinant,

    h=log λ−p log 2−g,      χ=2g−p log 2.

### Justifying the information subtraction

Here is a direct derivation allowing the overlapping images. Use the point at time zero and the interval Iₙ obtained by applying its last n letters to the whole compact domain. At any time j, write Iₖ(j) for the corresponding past-k interval, and let D be the letter into j. Define m_D as the joint law of the new point and last letter D, a submeasure of m. Then

    m(Iₖ(j)) / m(Iₖ₋₁(j−1))
      = [average of p_D on Iₖ₋₁(j−1) under m]
        / [m_D(Iₖ(j))/m(Iₖ(j))].

Indeed D is injective. The denominator tends to the conditional incoming probability at the point by differentiation of measures on the line. This applies to arbitrary shrinking intervals containing the point. The numerator converges by continuity and stays bounded away from zero.

For clarity, the log denominator has an integrable uniform envelope. For a given D the set of points admitting an interval with m_D(I)<ε m(I) has m_D mass at most 2ε. For a compact subset take a finite open interval cover, using absence of atoms to expand slightly. A minimal subcover has multiplicity at most two since among three intervals meeting at a point one is covered by two others. Sum the inequalities and use inner regularity. This same estimate with a general finite numerator measure in the large-ratio version gives differentiation by approximation of the density by continuous functions in L¹(m). Concretely, intervals on which the average absolute approximation error exceeds ε cover a set of m mass at most twice the L¹ error divided by ε. For the log bound apply the displayed small-ratio estimate at ε=exp(−s) and sum over D.

Telescope the logarithms of these ratios with k from 1 to n and j=k−n. Dividing by n gives almost surely −h+H by the ergodic theorem. To see why the varying k causes no extra term, bound differences from the limiting observable for k≥K by the supremum of the absolute errors over those k. This envelope tends to zero in mean by dominated convergence, and its time average tends to that mean for fixed K. The first K terms divided by n vanish almost surely by summable tails of an integrable envelope at thresholds proportional to n.

The interval length has log divided by n tending to −χ. The derivative product along the actual path gives that value by ergodicity, and the ratio of largest to smallest derivative of the whole product is at most (n+3)² by the row estimate in TWO-70. Each distance of the time-zero point to an endpoint of Iₙ has the same exponential rate. Indeed at time −n its distance to either endpoint of the original domain exceeds exp(−εn) eventually almost surely for every ε>0 by TWO-75 and summability. Apply the derivative distortion bound. Since χ>0, intervals with n just above and below |log h₀|/χ by a fixed small relative fraction sandwich the ball mass at radius h₀ between their masses. Letting that fraction decrease gives the local dimension formula.

For the Hausdorff statement, restrict first to sets of points with uniform small-radius bounds between radius to powers d+ε and d−ε. Countably many such sets cover almost all the measure for each ε. On each, disjoint radius-r balls number at most r^(−d−ε), giving the upper bound by a maximal packing and doubled radii. The upper mass bound on a positive-measure subset gives the lower bound for any full-measure cover. Let ε decrease to zero.

## TWO-92. Measuring overlap from two sides

Run python3 -B dimension.py. The inputs are 64, 256 and 1024 equal bins on [1/2,1] and all 2^19 words of length nineteen. The base-three interval scale is 85. Results are in dimension.txt. The largest case gives the outward bounds below in natural log units.

| quantity | lower | upper |
|---|---:|---:|
| g | 0.59103319691057 | 0.59103367374774 |
| h | 0.55634044766590 | 0.55634092450307 |
| χ | 0.65860185112524 | 0.65860280479957 |
| H | 0.00394499358202 | 0.01123551828769 |

For g the A part is p log 2. Integrate the B part against ν. The integrand is

    (2+(λ−3)(1−z)) log(2−z) / (λ ℓU).

Its second derivative has absolute value below eight by differentiation on the compact interval (the reciprocal constant is below one). Replace it by its chord on each bin, which can be integrated exactly against the column integral of TWO-76 before rounding endpoint function values. The error is at most the squared bin width times ν(total)≤1. More explicitly, the absolute error is at most the squared bin width since ν(total)≤1.

For an **upper bound** on H, reveal only the bin of the current point. The probability of that bin and incoming A uses just the A term of the vector CDF formula, applied to both endpoints, and then ℓ/(ℓU). The total bin mass uses both terms. Sum the binary conditional entropies. Finer nested bins converge to H by differentiation and boundedness. The code uses SAMcalc native_log with TernaryBall. For a nonnegative mass whose enclosure touches zero it requires the upper endpoint at most 1000·3^(−85) and bounds −x log x by 3·85·1000·3^(−85) using monotonicity in that range.

For a **lower bound** reveal the entire normalized projective product of the last nineteen letters and the state just before those letters. Together these determine the current point. Words with product a scalar times W in one such class have relative probabilities proportional to that scalar times 2 to the number of A's, independent of the earlier state, by the telescoping rule. Accumulate separate integer weights i,j for the last letter A and B. For primitive W the entropy contribution is

    ℓ W U / (λ^19 ℓU) · [i log(1+j/i)+j log(1+i/j)],

with zero contribution if either count vanishes. This yields 415694 projective classes. To reduce the number of logs, divide positive pairs by their gcd and transfer that factor into the sum of W matrices with the same reduced pair. Only 68 distinct positive ratios remain. The number printed in the first line of dimension.txt by the helper is a floating diagnostic. The following interval uses the exact grouped matrices with native logs. Inserting the bounds in TWO-91 gives the stated dimension interval.

**TWO-93.** Exploratory midpoint quadrature in dimprobe.py and ordinary floating logarithms in collisionentropy.py helped choose the two bounds. The first partition script evaluated 2/(r−1) at the endpoint r=1. The corrected version returns zero there (dimprobe_first.py, dimprobe_first.txt, dimprobe.txt). The projective lower calculation first becomes positive at seven letters in collisionentropy.txt, as the identities of TWO-89–90 suggest. Whether the two computational bounds on H converge to one another is open here.

## TWO-94. How little mass can an interior interval hold?

On every compact subinterval of the interior there are constants c,C>0 such that every contained interval of small length h satisfies

    c h^(38/25) ≤ μ(interval) ≤ C h^α.

Use either r or z coordinates. Thus the inverse CDF restricted away from the endpoints is Hölder continuous with exponent 25/38. The optimal lower-mass power lies between the exponent 1.433266706… of TWO-87 and 1.52. The following certificate supplies the latter.

### The two expanding routes

Measure intervals in r using dω=dν/(r+1), which is uniformly comparable to μ on compact interior sets. Focus on 2≤r=2+δ≤3. For each center consider the two inverse paths of TWO-84. At integer boundaries choose the floor, so the children have displacements in [0,1). A term with a zero denominator below is omitted. If more than ten subtractions are needed, omit the route too. Every retained path maps an open neighborhood of the child inside the allowed domain at every step because all its intermediate ratios exceed one. It remains a valid contribution on both sides of the given center, even when the number of subtractions selected would change at a nearby center.

| Inverse route | j subtractions | Child displacement | ω multiplier at center | Inverse derivative magnitude |
|---|---|---|---|---|
| AA | floor(4δ/(1−δ)) | 4δ/(1−δ)−j | 16/(λ^(2+j)(1−δ)) | 4/(1−δ)² |
| BA | floor(2/δ−2) | 2/δ−2−j | 4/(λ^(2+j)δ) | 2/δ² |

These follow from the fractional linear maps and TWO-69 using the bottom coordinate instead of S. For β=38/25 multiply the fourth column by the fifth to the power β. The sum over paths after 47 such rounds, multiplying the factors along each path, is **uniformly greater than one**. Each round's selected routes begin with distinct inverse letters. Consequently their mass contributions add even where the sets of numeric predecessors overlap.

### Finite certificate

Run python3 -B lowerbound.py using subgrow.py for the integer bin ranges. Divide [0,1] into N=2048 cells. Use j₀=i for AA on cell i and j₀=N−1−i for BA. In the increasing variable u, respectively δ or 1−δ, the displacement before subtraction is g u/(1−u) with g=4 or 2. On [j₀/N,(j₀+1)/N] omit a route if the upper endpoint is one or the maximum floor exceeds ten. Otherwise enumerate each possible floor on the closed cell and all intersected child bins by integer division, assigning internal grid points to their right-hand bin. Lower-bound the factor on that floor using u=j₀/N since both the derivative and the multiplier with that floor fixed increase. SAMcalc native_log and native_exp at scale 30 give an outward bound.

Start every cell at the integer 3³⁰ representing one. For each route take the minimum prior value among its possible child cells for each floor, multiply by the factor's lower integer endpoint, divide by 3³⁰ rounding down, and minimize over floors. Add the two route results. Thus every cell bounds the sum for its centers from below. At round 47 the smallest integer is 206513755575695 at index 1150, above 3³⁰=205891132094649 (lowerbound.txt).

### From the certificate to all widths

The retained depth-47 paths form a finite collection. At a selected center all inverse derivatives grow by at least two per round, the intermediate ratios stay uniformly bounded and separated from one (the retained floors are bounded), and the maps and positive weights are smooth nearby. In particular each selected composite branch is valid on a uniformly small neighborhood of every center where selected. By uniform continuity choose the radius threshold so that both the central multiplier and the derivative lower bound on each branch lose at most a common small relative fraction. The certified sum still exceeds one. The inverse of a centered interval of radius h contains a centered interval at its child with radius at least h times this slightly reduced derivative, hence at least 2h.

Normalize ω masses of centered intervals by h^β. At every smaller width their normalized mass is bounded below by the minimum among the selected larger intervals, by the strict sum bound. Iterate until their radii reach the threshold. At that scale full support gives a positive uniform lower bound on compact center sets, and the overshoot is bounded by the finite maximum derivative. This gives the claim for centers in [2,3]. Any compact subset of r>1 maps into this band by a bounded number of forced inverse steps, with uniformly positive multipliers and inverse derivatives bounded above and away from zero. This extends the estimate as stated.

## TWO-95. A missed path of weight about one ten-millionth matters

Why is the exponent hard to reduce to 3/2? At δ=(√17−3)/2, let y=2δ−1. Substitution in the preceding table gives

| From | Route | Subtractions | To |
|---|---|---:|---|
| δ | BA | 1 | δ |
| δ | AA | 5 | y |
| y | AA | 0 | δ |
| y | BA | 14 | 2y |

Call the four weighted factors at power β in this order a,b,c,d. Truncating at any maximum from five to thirteen retains a closed two-state system on these centers. Its positive transfer matrix in the sense of a nonnegative irreducible matrix has rows (a,b),(c,0). The dominant eigenvalue crosses one exactly at a+bc=1. At β=3/2, a+bc−1 is between −0.0220113666227351 and −0.0220113666227350. Therefore no iterate of this truncated transfer can have both row sums greater than one at this exponent. Smaller cutoffs cannot help. The threshold is between 1.5089227375228855 and 1.5089227375228856. The discarded fourth weight at 3/2 is about 0.00000012086963. Run python3 -B trap.py for the interval calculations (trap.txt). This is an obstruction to the truncation method. The full system retains the fourth path.

**TWO-96.** The initial floating sweeps in lowerprobe.py sampled individual centers. subprobe.py iterated clipped weights and subgrow.py switched to unbounded row sums. subdeep.py and submore.py allowed more rounds, and finer.txt records a twenty-round sweep to 262144 cells. The submore.py run at 32768 cells and cutoff ten still had minimum about 0.00190 at round 300 for 1.5. With cutoff thirty addbranch.py still had a minimum below one at round 100 at each tested resolution (512,2048,8192,32768) and power (1.5,1.47,1.44). These finite experiments prompted the exact transfer and trap tests above. They leave the optimal interior exponent open.

## TWO-97. Recognizing the smallest local exponent from the letters alone

For z in the compact domain define bₙ(z) as the least number of B's in a length-n word whose closed image of [1/2,1] contains z. There is always such a word. This is a property of the arithmetic maps alone. Minimize separately at each n. In particular there is no requirement that the minimizing words be consistent prefixes.

For the lower local dimension (lower limit of log ball mass divided by log radius), take b=liminf bₙ/n. For the upper local dimension, take b=limsup bₙ/n. In either case write d for that dimension. Then with κ=21/20 and c=log₂(9/8),

    α + b log₂(κ)/(1+c b) ≤ d ≤ (α+2b)/(1−b),

with infinity allowed on the right at b=1. Thus the lower local dimension equals α **exactly when** bₙ/n has lower limit zero. The actual local dimension equals α exactly when bₙ/n tends to zero. These equivalences concern exponents. TWO-71 distinguishes the stronger property of attaining the corresponding mass scale with a positive constant.

### The upper bound

A containing cylinder using bₙ letters B has diameter at most 2^(−1−n+bₙ). By the ν transfer its mass is at least ν(total)·(4/λ)^n 4^(−bₙ). This gives the upper bound along a subsequence realizing the lower frequency. For the upper frequency, bₙ/n≤b+ε eventually. Take the least n such that 2^(−n(1−b−ε)) is below the desired radius, for b+ε<1. The same mass bound and ε decreasing to zero give the upper dimension assertion.

### TWO-98. Penalizing a B without losing the interval estimate

In TWO-71 the stronger inequality a+κ b'≤1 holds, writing b' for the B weight to distinguish it from the limiting frequency. Indeed the small-δ argument has slack δ against b'≤2δ/5. At larger δ use 1/8+κ·4/5<1. Thus the same exponential correction of TWO-72 works after multiplying every B branch by κ. More precisely let Φ(h)=h^α exp(−Dh) for a sufficiently large fixed D. For sufficiently small intervals I the sum of each supremum incoming σ multiplier times Φ(actual inverse width), including the extra κ on B, is at most Φ(|I|). This follows from TWO-72 since Φ is increasing for these widths and the enlarged widths there are upper bounds. Use actual intersections with the letter images before inversion.

Fix 0<η≤1 and ε>0. Take an interval centered at z with radius

    hₙ=2^(−n(1+c η+ε)).

Unroll the mass rule for n inverse steps or stop as soon as the number of B's reaches ceil(ηn). Each inverse width grows by at most two for A or 9/4 for B. Consequently throughout this procedure widths are O(2^(−εn)) and the penalized inequality applies. The terms stopped at the B budget have total σ mass O(hₙ^α κ^(−ηn)) by the uniform estimate of TWO-72 at their leaves and successive substitution. The same bound holds for their ν contribution since f≤1.

If bₙ(z)≥ηn, every remaining depth-n cylinder misses z. Its inverse image of the intersection with the centered interval abuts an endpoint of [1/2,1] because the image cylinder is an interval missing the center. Its width is O(2^(−εn)). By TWO-75 its ν mass is bounded by C exp(−C' 2^(εn)) with positive constants. Forward ν multipliers are below one and even 2^n such terms remain negligible. This is why exact containment, rather than proximity to a cylinder, works in the criterion.

Thus the lower bound follows whenever the frequency exceeds η, eventually for the lower limit or along a subsequence for the upper limit. In the eventual case the geometric radii have bounded consecutive ratios, enough for all radii by monotonicity. Let ε decrease to zero and η increase to b. At b=0 use TWO-72.

## TWO-99. Dense, yet of Hausdorff dimension zero

The set with lower dimension α is a dense countable intersection of open sets. Indeed for every positive integer m and every starting scale require some smaller radius h<1 with mass greater than h^(α+1/m). This defines an open set by continuity and includes every interior rational by TWO-73. The intersections give exactly the assertion using the uniform upper mass bound. Yet this set has Hausdorff dimension zero. For any small ε>0 cover its points infinitely often by length-n images with at most εn letters B, using TWO-97. Their number is at most 2^(n H₂(ε)) for binary entropy H₂ and ε<1/2, by summing the binomial weights with success probability ε. Diameters are at most 2^(−n(1−ε)). The sum of d-th powers over all n converges for d>H₂(ε)/(1−ε). Let ε decrease to zero.

Moreover a dense countable intersection of open sets has lower dimension α **and upper dimension at least one**. Intersect the previous requirements with arbitrarily small radii having mass below h^(1−1/m) for every m≥2. These latter conditions are open and dense since any open interval packs order 1/h disjoint radius-h balls and one has mass O(h). Use the Baire category theorem. This distinguishes category from the almost-sure behavior in TWO-91.

## TWO-100. Irrationals that attain the exponent without the amplitude

Read words now **outermost first**, so each additional letter refines a nested image. Take any binary sequence eᵢ and concatenate

    A^(2i+2eᵢ) B,      i=1,2,3,…

There are o(n) B letters in the first n positions, so each limiting point has local dimension α. Every complete block maps [2,3] into itself in ratio units. At the first different choice, after removing the common prefix, one tail starts B acting on [2,3] and so is at least three. The other starts A²B acting on [2,3] and lies strictly below three. Therefore these points are distinct. Every one is irrational since a rational inverse path descends to one or two by TWO-44, and an infinite continuation at two can only use A. Thus there are uncountably many points where the exponent is α but the mass divided by width to that power tends to zero.

Run python3 -B sparseaddress.py. With all eᵢ zero, ten blocks put z between 0.688241802868863528262698569 and 0.688241802868863528262698570. The script checks separation of the restricted cylinders through eight blocks (sparseaddress.txt).

**TWO-100D.** The first check on the entire unrestricted domain failed already at one block. In that test B could receive a ratio below two. The admissible tail after complete blocks belongs to [2,3], giving the separation above. See sparseaddress_first.py and sparseaddress_first.txt.

**TWO-101. Reproduction correction.** The first script for scheduling the separated programs in TWO-61 reused the names spacing.py and spacing.txt from TWO-10. That later pair is now stagespace.py and stagespace.txt. The original sweep source and table were overwritten. The retained spacing.py reconstructs the search by applying back.py to each suffix ending in zero and writes the schedule and maximum columns used by the dependent tests. Running it regenerated all 255 cases. Both edit_rebuilt.txt and factor_rebuilt.txt match the retained edit.txt and factor.txt byte for byte. The reconstructed script and table replace the earlier copies for reproduction.

## TWO-102. Sampling rare surviving records without waiting for them

The limiting posterior law can be sampled **one balanced trit at a time**, exactly, from independent uniform trits. The sampler spends asymptotically about 0.845 source trits per trit displayed. It exploits concentration in the output distribution. The long-run cost is within a factor 1.021 of the information lower bound. On one fixed demonstration, 8,674 source trits gave 10,000 output trits. The fastest tested implementation generated them in 0.304 CPU seconds.

Here is the offline example. The seed makes a deterministic demonstration. The exact probability statement assumes genuinely independent uniform input trits.

~~~python
from guarded import collect
from samplelaw import source
print(collect(10, source(116)))
~~~

Expect ('+000-++-++', 13, 18). The last numbers count trits consumed and letters processed. Input and output are most significant first. Read the output signs as balanced digits and add one to each digit to get the ordinary base-three fractional expansion of z. Equivalently the signed series represents z−1/2. The convention for ternary expansion endpoints is immaterial with probability one. The sampled object is the final ratio after long survival in compact coordinates, not a hidden history or the full command record.

### The probability intervals

Use the limiting suffix probabilities π from TWO-68 in outermost-first order. Start with an interval of length one and empty product W. At each step assign the left subinterval to WA and the right to WB. If W has n letters including a occurrences of A, and (u,v)=L W, the absolute length of the A subinterval is

    2^(a+1) [(3u−v)+(u+v)λ] / [λ^(n+1)(λ+3)].

This is just π(WA) with U=(λ−1,2)ᵀ/(λ+3). Read trits of one uniform point in the interval [0,1], retaining their entire known interval. Read more only as needed to choose a child. At each chosen W the image interval I(W) from TWO-68 contains the final point z. Once both endpoints have the same next ternary digit, emit it. Nesting and shrinkage give the required law by the suffix construction. The direct algorithm samplelaw.py uses integer coordinates in the basis 1,λ since λ²=4λ+7. To sign a+bλ compare a+2b with −b√11 by signs and squared magnitudes. It uses SAMcalc format_trits and parse_trits on the centered output integer.

**TWO-103.** Run python3 -B samplecheck.py. For each of 64 seeds at widths 1,4,10,20 it rebuilds suffix probabilities by the separate quadratic-field transformations from distribution.py. It checks source interval containment, that one fewer trit would fail containment in the terminal probability interval, and that both projective endpoints give the same output. See samplecheck.txt. Run python3 -B samplelaw.py for the longer seeded examples in samplelaw.txt.

### TWO-104. A streaming form

There is no installed streaming probability decoder for this field and pair of maps. residual.py and guarded.py are additional integer algorithms. The checks compare them with the SAMcalc representation above. To avoid the direct algorithm's repeated large products and divisions, retain the following rows for k output trits with ordinary prefix integer p, and j input trits with ordinary prefix integer i.

* S W and (3^k(1,0)−p S)W give the denominator and fractional remainder of the output coordinate. Evaluate them on (1,0) and (1,1). Three comparisons at each endpoint read the next common digit.
* 3^j 2^a L W allows the next probability split by fixed multiples of the two entries.
* Store D=λ^n(λ+3) and the two coefficients of D(i−3^j l), where l is the current probability interval's left boundary.

Multiply the last residual and D by λ and subtract the split numerator in the new units. Call the result E. If E≥0 choose B. If E+D≤0 choose A, restoring the subtracted numerator because the left boundary stays unchanged. Otherwise an incoming ordinary digit d updates E to 3E+dD. This is residual.py. The comparisons still square large integers.

The guarded version is exact with potentially a few more input trits. Set s to the positive part of the bit length of D's constant coefficient minus six. To sign a pair, shift both entries right by s with floor rounding even for negative entries. This gives a lower bound in scaled units. Adding seven to the constant slot gives an upper bound because 1+λ<7. Choose B if the lower bound for E is nonnegative, A if the upper bound for E+D is nonpositive. Otherwise take another trit. No ambiguous comparison issues a letter. Run python3 -B residual.py and python3 -B guarded.py for the matching checks in residual.txt and guarded.txt.

## TWO-105. Source cost and the information limit

For m output digits let Nₘ count the letters needed and Jₙ the source trits read through letter n. In the notation of TWO-91, almost surely and in mean,

    Nₘ/m → log(3)/χ,        J_(Nₘ)/m → h/χ.

For the first statement, the outermost-first letter law π is equivalent with bounded density ratios to the stationary past read backward in TWO-91. Indeed compare L W U to ℓ W U for nonnegative W. Thus the almost-sure length law −log |I(Wₙ)|/n→χ transfers. Also −log π(Wₙ)/n→h, by telescoping the transition probabilities of TWO-91 along a stationary path and using the ergodic theorem. Replacing the entering point by U in the word probability changes the log by O(log(n+3)) by the same endpoint distortion estimate as in TWO-70.

For a typical z the distance to the nearest grid point j·3^(−m) is at least exp(−m(log 3+ε)) eventually, for each ε>0. To see this, restrict to a set with uniform ball bounds r^(d+δ)≤μ(ball)≤r^(d−δ) at small radii as in TWO-91. At most a constant times 3^(m(d+δ)) grid points come within the proposed distance of this set. Indeed use a point of the set near each such grid point and disjoint balls of radius 3^(−m)/4. Each grid neighborhood then has mass on the set at most a constant times exp(−m(log 3+ε)(d−δ)). For sufficiently small δ these products are summable. Countably many uniform sets suffice. This distance bound and the length law give the limit for Nₘ.

For the mean and later cost estimates, Nₘ has an exponentially small tail beyond a fixed multiple of m. The conditional chance of B is at most (λ+1)/(λ(λ−1))<1/3 by the two coordinate ratios of B U to λU. Thus the chance of fewer than n/2 A letters is at most (2√2/3)^n by applying the exponential moment with base two to the B count. Otherwise the diameter is at most 2^(−n/2), and failure to emit m digits places z within this distance of one of at most 3^m+1 grid points. Apply TWO-72. This gives uniform integrability and all fixed moments of Nₘ of order at most the corresponding powers of m.

The input interval at depth n has to fit in the selected probability interval, so Jₙ≥−log₃ π(Wₙ). Conversely the guarded comparisons must all succeed through n once the uniform source point is at least three input cell widths from both ends of that probability interval. Every earlier split lies outside its interior and the guard error is at most one unit of D (including the initial step). Thus, conditional on Wₙ,

    Pr{ 3^Jₙ π(Wₙ) > t } ≤ min(1,18/t).

Use the largest j with 3^j π(Wₙ)≤t and the two boundary strips of width 3·3^(−j). This applies at Nₘ too since stopping depends on the letters only. It gives the source cost limit by summability and the mean bound by uniform integrability, using π(Wₙ)≥λ^(−n) from the positive matrices.

The entropy of the output cell in trits divided by m tends to d. Indeed the cell lies inside the radius 3^(−m) ball and eventually contains the smaller ball from the grid-distance argument. Apply TWO-91, then let ε decrease. The information divided by m is uniformly integrable since the probability of seeing any cell of mass below 3^(−mt) is at most 3^(m(1−t)). Any exact procedure stopping on independent uniform trits needs expected length at least this output entropy. Its stopped input prefixes form a prefix code of probabilities 3 to the negative length, and the output is determined by the prefix. Therefore the asymptotic ratio to the lower bound is

    h/(h−H) < 1.021

by TWO-92. No sampling of a rare survival event is needed.

## TWO-106. Quadratic expected bit cost

Count elementary binary operations, with schoolbook squaring and linear cost for addition, shift and comparison. The guarded stream uses O(m²) expected bit operations and O(m) expected peak bits. Here are details addressing the possibility of near cancellation in a quadratic-field comparison.

At depth n let Pᵢ=π(Wᵢ) along the sampled path and Rₙ=3^Jₙ Pₙ. A threshold being tested is a sum of at most one left subinterval per level. Under conjugation λ↦λ'=2−√11 the absolute value of each term at level i is at most a fixed constant times (λ/|λ'|)^i Pᵢ₋₁. This follows by positivity of the product matrix and bounded coordinate ratios of the conjugate entering vector to the positive one. At any comparison up through the decision at n, the residual E for this decision in the ordinary embedding is bounded in magnitude by D times O(1+Rₙ), since the actual point lies in the parent interval and Pₙ/Pₙ₋₁ is bounded below by a positive constant. For the conjugate embedding expand the threshold as just described and use the input numerator bounded by 3^Jₙ. Dividing the resulting bound by D, the two embeddings are jointly bounded by a constant times

    1 + Rₙ Tₙ,    Tₙ = Σ_{i=0}^n (|λ'|/λ)^(n−i) Pᵢ/Pₙ.

The same holds for E+D. Given the prefix at i, the mean of Pᵢ/Pₙ is the number of continuations, 2^(n−i). Therefore E[Tₙ] is bounded uniformly since 2|λ'|/λ<1. By the tail in TWO-105 and Markov's inequality the logarithm of 1+Rₙ Tₙ has an exponential tail uniformly in n, splitting a large product at its square root. Coefficients are fixed linear combinations of the two embeddings and D's constant coefficient is comparable to D. Thus after shifting, the maximum bit length to square at this decision has all moments bounded uniformly.

For n up to a fixed large multiple of m, even charging Jₙ+1 sign tests at depth n gives expected O(n+1) work for these squares by Cauchy–Schwarz and the moment bound on Jₙ. Beyond that multiple the event of needing the step has an exponential tail, so another application of Cauchy–Schwarz gives a summable remainder. The other work consists of O(Nₘ+J_(Nₘ)+m) row and digit updates of linear cost in the same bound on bit lengths, since updates use fixed small multipliers. The moment estimates give the stated costs.

**TWO-107.** Run python3 -B speedlaw.py. Each measurement is one process_time interval in seconds, with imported modules already loaded, deterministic seed 116 and exact full output strings. The order is guarded, residual, direct. At 10000 digits the times were 0.30407, 2.89153 and 12.70720 respectively, with identical strings, 8674 input trits and 16727 letters. At 30000 digits only guarded was measured, 2.38082 seconds, 25701 trits and 50131 letters. speedlaw.txt includes hashes and shorter runs. These are local measurements. The expected complexity claim uses the independent-trit model and argument above.

## TWO-108. At nine levels the carry probabilities store a whole binary word

Group trits in pairs. A Gaussian arithmetic experiment now has a self-delimiting binary register. Choose any finite string of A and B, including the empty string. A list of commanded inputs and required readings makes the posterior carry distribution encode that string. Every string ends on **the same set of possible carries** in the same rotating frame. Only their weights distinguish the strings. The length need not be sent to the decoder.

There are two versions. In the second, the exact probability of one further designated reading tells whether the word is empty, ends in A, or ends in B. The threshold is always **two thirds**. This is a statement about probabilities available from arithmetic, not the claim that one random outcome identifies a bit. Branch selection can be rare and distinguishing close probabilities can require high precision.

### A seven-step example

Use D=9 in the +i frame of TWO-22. Command the first entries and require the second entries in this list.

    (0,0) (−4,−4) (3,4) (1,−1) (0,1) (0,0) (0,0)

This leaves 25 possible carries. Continuing with command zero, let fⱼ be the probability of j consecutive zero readings, f₀=1. Then

    (9^j fⱼ) for j=0,…,4 is (7459,39979,235131,1343291,7755643) / 7459.

The decoder recovers **ABBA**. No individual hidden input is specified. Run python3 -B wideregister.py and python3 -B forecastmatrix.py. The first drives unmodified carry_step twice per block for every hidden digit and aggregates all matching transitions. The second decodes the forecasts. See wideregister.txt and forecastmatrix.txt.

### Why the ternary ambiguity disappears

The formulas below hold for odd D=2m+1≥5, including all groups of at least two trits with D a power of three. Use the integer state t,v,c,d and k from TWO-22. Put s=v+c. We first store symmetric weights xⱼ at t=±2j for j=0,…,m, counting zero once. At a commanded step condition on k=d. This becomes known at the following reading. In fact |d|≤1 and |k|≤1 from the bounds |s|≤D and |t|≤D−1. The measurement reveals the previous k by its residue as in TWO-22.

For d=0 call the action A. For d=±1 call it B. At a specified new difference t' the hidden digits have sum Dk−d−t and difference t'. Thus each feasible previous t contributes once, by parity and the diamond inequality. Substituting k=d gives

    (A x)ᵢ = x₀ + 2 Σ_{j=1}^{m−i} xⱼ,
    (B x)ᵢ = Σ_{j=i}^m xⱼ.

After two initial A steps from the unit point at zero the vector is (D,D−2,…,1). Both maps take positive inputs to strictly decreasing positive vectors. For output y, the first curvature y₀−2y₁+y₂ equals 2(xₘ−xₘ₋₁)<0 after A and x₀−x₁>0 after B. It vanishes at the seed. Thus read the last letter by sign, undo B by adjacent differences with final entry retained or A by TWO-17, and stop at zero curvature. Scaling the input vector by any positive factor preserves this decoding. At D=3 there is no third entry, and the actual collisions in TWO-45 explain why this change of alphabet matters.

### TWO-109. Putting letters on the physical instrument

Under the designated k, a command X with reading Y gives

    X+Y=s'+d,      Y−X=s−D d'.

Build backward from s'=d'=0. Use states with s even and |s|≤2m for d=0, and s odd and |s|≤2m−1 for |d|=1. Choose d=0 for A. For B choose a sign opposite s', using +1 at zero. When d'=0 take s=|d|. Otherwise take s=d'(2m−|d|). The sum and difference above have matching parity and their absolute values sum to at most 2m. So they yield centered integer digits. All predecessors stay in the specified states. Prepending the two initial A steps brings the backward construction to s=d=0 exactly. This gives an executable plan for every word with no search.

Finally command zero and require zero once more, revealing the last programmed k. Before this last command the selected t weights are x. After it the carry is (−k+i t')/(D−i), distinguishing k and t'. For k=0 the slice is A x on D even differences. For each k=±1 the slice contains D−1 odd differences since |Dk−t| can be as small as one. All weights are positive. This gives the same 3D−2 carries for every word. Invert A on the zero slice to recover x up to scale. If L x=x₀+2Σ_{j≥1}xⱼ then the entire command and response plan for n letters has D L x compatible hidden strings among D^(n+3). Further zeros each confirm another k=0 and preserve s=d=0 on the selected branch. Hence fⱼ=L A^j x/(D^j L x).

**TWO-110.** widegraph.py and widegraph.txt enumerate sets of reachable (s,d) under the designated branches at D=3,5,7,9, including the two-step preparation. wideregister.py checks the actual trit carries, physical support, decoded vector and continuation counts for all 511 words through length eight at D=9 and BAAAB at D=27. The displayed set sizes in wideregister.txt count distinct raw forecast vectors by length. The normalized result follows by inversion below.

## TWO-111. The second register has a one-probability reader

Use weights xᵢ at t=±(2i−1), 1≤i≤m. With the same choice k=d the two actions now give

    (A x)ᵢ=2 Σ_{j=1}^{m+1−i} xⱼ,      (B x)ᵢ=Σ_{j=i}^m xⱼ.

Prepare x=(m,m−1,…,1) using one ordinary A from zero and then d=0, k=±1. Indeed after the first step all even t have weight one, and the second step has m+1−i feasible previous even t for each odd output difference. This changes parity. Thereafter both matrices preserve the odd class. Extend the vector by a final zero for differences. On the first three entries including that zero if m=2, curvature again vanishes at the seed. It is negative after A and positive after B, by strict decrease of the entering vector. Undo A by reversing adjacent differences and halving. Undo B by ordinary differences.

### Physical preparation and fixed support

This time finish at s'=1,d'=0. Use s odd of magnitude ≤2m−1 at d=0 and s even of magnitude ≤2m−2 otherwise. Choose d by the same letter and sign rule as TWO-109. At d'=0 take s=1−|d| and otherwise take s=d'(2m−1−|d|). These choices give valid digits by the same parity and magnitude test. For the second preparation step choose k opposite the sign of its target s', using +1 at zero. Choose incoming s=2m d', d=0. Use X+Y=s'+k and Y−X=s−Dd'. The first step has X=Y=s/2. This construction requires m≥2.

Append the pair (0,1). Now the carry is (1−k+i t')/(D−i). Its k=0 slice is A x at D−1 odd differences. Each k=±1 slice has D−2 even differences, since the smallest |Dk−t| is two. This gives a fixed support of 3D−5. Use L x=2Σ xᵢ. As before the branch contains D L x hidden strings and j further (0,1) pairs have probability L A^j x/(D^j L x).

### Reading the top

For the next such pair the probability is the x-weighted mean of 2(m+1−i)/D. On the seed this is exactly 2/3 by summing squares. Compared with the seed, the relative weights after A are twice the averages of prefixes of the entering vector, with prefix lengths decreasing as i increases. Thus they strictly increase with i. After B they are averages of suffixes and strictly decrease. Weighting a strictly decreasing function by these ratios moves the mean strictly down for A and up for B (expand covariance into pairwise differences). The threshold reads the most recent letter at every width.

**TWO-112.** Run python3 -B oddregister.py. At D=9 the physical plan for ABBAB is (0,0),(3,3),(4,2),(2,−1),(−3,−3),(−1,1),(0,0),(0,1). Its first continuation probability is 45296/(9·7272)>2/3. The script checks all words through length seven at D=5,9 and BBAA at D=27. For D=5 it uses GaussianRational and explicit centered reduction modulo five because carry_step uses ternary. See oddregister.txt. oddgraph.py and oddgraph.txt retain the wider reachable sets starting at (1,0) before restricting to the convenient invariant subset. oddregister_first.py stopped at a missing Fraction import in the output comparison, corrected in oddregister.py.

**TWO-113.** At D=5 the odd register has just two weights. Their ratio starts at two. A sends r to 1+1/r and B to r+1. This realizes each rational above one exactly once. Above two undo B, below two undo A to 1/(r−1). Each undo strictly decreases the sum of reduced numerator and denominator, and the last letter is forced. Thus ordinary continued fraction steps appear in the same family as the overlapping ternary maps.

## TWO-114. Only a fixed number of predictions is needed

For a register of dimension N stack the rows L A^j for 0≤j<N into O. Then

| Register | N | Absolute determinant of O |
|---|---:|---:|
| even | m+1 | 2^(m(m+3)/2) |
| odd | m | 2^(m(m+1)/2) |

In both cases L is the first row of A. Right multiply O by A^(−N) and reverse the rows to obtain powers 0 through N−1 of A⁻¹ acting on the first coordinate row. For the even register each step applies the local differences of TWO-17. Starting at position zero the new nonzero positions are visited in order 0,m,1,m−1,2,m−2,… until exhausted. Each row of A⁻¹ has neighbors in this order (possibly itself at the end). Thus the first arrival coefficient is the product of the steps on this path, of magnitude one at the start and 2^(1−j) at step j≥1. In the odd register the order is 1,m,2,m−1,… and every step has magnitude 1/2, giving 2^(−j). The matrix is triangular in visit order. The A determinants have magnitude 2^m in both cases by taking adjacent differences of their rows. Multiplying back gives the table.

Consequently O is invertible even modulo every odd modulus for **integer count** forecasts. With real probabilities, use D^j fⱼ as input to O⁻¹ and recover x/(L x). This uses only N−1 nontrivial forecast probabilities, however long the word. It is minimal among linear observations to recover an arbitrary normalized vector from the full positive simplex by dimension. Fewer observations might suffice on the discrete subset of programmed vectors.

At D=9 this also connects to the phase spectrum of TWO-15. The even cosine modes all appear. The odd matrix has eigenvectors cos((j−1/2)θ) with θ=(2k+1)π/D for 0≤k<m. Summing the prefix cosine progression gives the same eigenvalue (−1)^k csc(θ/2), omitting just the final even-space mode. Each first entry is nonzero, giving a second explanation of observability.

Run python3 -B forecastmatrix.py. The script uses the staged engine's internal exact rational helpers _inverse and _matvec, and a separate elimination for determinants. It checks both registers at m=2,3,4,5,13 on all words through length eight with no length supplied to the decoder. In the seven-step example the normalized vector is (1087,1069,987,775,355)/7459. The second example decodes to ABBAB. See forecastmatrix.txt.

## TWO-115. Two probabilities read the top in the even register

Normalize to a distribution on j=0,…,m proportional to wⱼ xⱼ, where w₀=1 and wⱼ=2 otherwise. The first two predictions give the first two moments of j since

    D f₁ = D−2 E[j],
    D² f₂ = D²−2m(m+1)−2 E[j²].

The second identity sums the first likelihood over the allowed diamond. Form Q(j)=j²−a−bj orthogonal to both 1 and j with weights w. Its expected value under the normalized vector vanishes for the seed. It is negative for strictly concave vectors after A and positive for strictly convex vectors after B. Indeed Q has two sign changes on the grid by orthogonality (otherwise a linear function separates the signs). Subtract from x the line interpolating its polygonal graph at the two roots. For a convex graph the remainder has matching sign with Q. The weighted sum is strictly positive by strict convexity on successive triples and the positive, negative, positive sign pattern. Negate for concavity. Thus the sign follows directly from the two moments, without inverting O.

**TWO-116.** The first probability alone can coincide at opposite last letters. At D=5, BBBBBBABBBBBAB and BBBBBBBAA both give D f₁=789/233. The first opposite-ending tie by maximum length is fourteen in the exhaustive search tieprobe.py. Through length seventeen the 262143 words including the seed give 262133 distinct values at D=5, but all distinct at each of D=7,9 (tieprobe.txt). Whether one exact probability separates all programmed words at D=9 is open. A simple ordered threshold fails there. For a seed followed by n B's, then A and either A or B, the final A forecast first exceeds the B forecast at n=11. forecast.py records the analogous first crossings 5,8,11,14,40 at D=5,7,9,11,27 and checks the two-moment test through depth ten (forecast.txt). At n=0 the ordering goes the other way by direct evaluation of the same expressions.

## TWO-117. One prediction reads the entire odd word

TWO-111 can be iterated without making another measurement. One exact probability already determines an arbitrarily long word. For instance the single fraction 5662/8181 in the nine-level odd register reads **ABBAB**. The first two probabilities 39979/67131 and 78377/201393 in the even register read **ABBA** by the companion construction below.

Say that u is more concentrated toward the first coordinate than v if uᵢ/vᵢ is nonincreasing and nonconstant. For positive vectors B preserves this order because the output ratios are weighted averages on suffixes. A reverses it because its output ratios are weighted averages on prefixes in reverse order. Nonconstancy follows from invertibility. The odd one-step forecast is strictly larger for the more concentrated vector by the covariance argument of TWO-111. Moreover every B output is more concentrated than the seed and every A output less concentrated.

Suppose a suffix has been recovered, with matrix W acting on the unobserved earlier vector. Compute the hypothetical probability if that earlier vector were the seed. Compare the supplied probability with this pivot, reversing the comparison after an odd number of A's in W. A larger value means the next letter to peel off is B. A smaller value means A. Equality means the seed. Update W on the right and continue. Each step needs only two rows L W and L A W and no branching search.

## TWO-118. Two predictions read the entire even word

After peeling a suffix of matrix W retain three rows L W, L A W and L A² W. Their span contains a nonzero row h annihilating the columns 1 and j (indices 0 through m). It must change sign at least twice after zeros are removed, by the same linear separator argument as TWO-115. It changes sign at most twice because the corresponding combination before right multiplication by W is a positive weight times a quadratic. Right multiplication of a row by B takes prefix sums. Right multiplication by A takes prefix sums in reverse order with positive column weights. Neither increases sign changes. Indeed each alternating subsequence of nonzero prefix sums requires a subsequence of input entries of the same alternating signs, one in each successive difference interval.

Thus there are exactly two changes. Orient h to have h·j² positive. This inner product cannot vanish by separating with a quadratic whose two roots lie in the two gaps between sign groups. It also follows that h is unique up to scale, since a second independent row would allow a nonzero combination annihilating j² too. The signs are positive, negative, positive. Subtracting a line as in TWO-115 now separates the strictly convex, strictly concave and affine candidate vectors. The required value h·x up to a positive multiplier uses only the supplied (1,D f₁,D² f₂) and the three row-combination coefficients. Thus the decoder can repeat until the affine seed, even though W changes after every letter.

Try this offline using Python.

~~~python
from fractions import Fraction as F
from popword import decode
print(decode(9,True,[F(5662,8181)],limit=20))
print(decode(9,False,[F(39979,67131),F(78377,201393)],limit=20))
~~~

The flag selects odd when true. The optional limit prevents indefinite descent on inputs outside the programmed set. The implementation checks the decoded word by forward evaluation. Run python3 -B popword.py. The tests cover every word of length zero through nine for both registers at D=5,7,9,11,27 (10230 decodings). At D=9 the same 1600-letter input was decoded on both. The odd probability denominator took 2044 bits and the two even denominators took 2817 and 2822 bits (popword.txt). A fixed count of forecasts here still entails increasing numerical precision.

## TWO-119. The most recent odd bit needs much less precision

Among nonempty odd words of length at most n≥2, the closest probabilities on the two sides of 2/3 occur at

    B^(n−2) AA      and      B^(n−2) AB

in chronological order. Indeed the most concentrated profile through length k is B^k applied to the seed, by order preservation and the seed split. The least concentrated is A applied to the previous maximum. The two top gaps are therefore minimized by feeding that least concentrated profile to each final letter.

For fixed m, the gap below 2/3 is asymptotic to 4(m−1)²/[3D m(m+1)n], and the gap above to 2(m−1)²/[3D(m+1)n]. To see this, after b initial B letters the seed becomes binomial(m+1−i+b,b+1) at i=1,…,m by summing consecutive binomials. Relative to the first entry, the second is (m−1)/(m+b) and further entries are O(b^(−2)). Apply A and normalize by the new first entry. This gives all ones to first order except the last coordinate, which is deficient by (m−1)/n+O(n^(−2)). On all ones the two last maps both produce the seed up to a constant. Under A the deficiency subtracts only from the first seed position after removing the common factor two. Under B it subtracts from all seed positions. Inserting these perturbations into the weighted mean of TWO-111 gives the two constants.

**TWO-120.** Run python3 -B oddgap.py. It checks both closest-to-threshold predictions through length twelve for m=2,3,4,5,13. In the separate full-pair search excluding the empty word the closest pair at depths 4,8,12 was always A^(n−1) and A^n. At D=9 and n=12 the distance was 11650918/34912170199197. See oddgap.txt. The first estimate of the asymptotic A gap was twice too large. In oddgap_first.txt the scaled D=9 A gap at n=1000 is about 0.06662 with preliminary prediction 2/15. Removing the common factor two after applying A corrects the prediction to 1/15. This correction affects only the printed limiting constant.

## TWO-121. How precise does a forecast have to be?

Fix D in {5,7,9,11,27}. Among the odd-register words of length at most n including the seed, the minimum spacing of **all** first probabilities is

    Θ(ρ^n),     ρ=1/(1+2 cos(π/D)).

The D=9 ratio lies between 0.34729635533386 and 0.34729635533387. Thus for worst-case recovery with bounded absolute error of scale 3^(−k) the precision needed is n log₃(1+2 cos(π/D))+O(1) trits. At D=9 this is about 0.963 trits per stored bit. Reading only the top by comparison with the seed needs log₃ n+O(1) trits by TWO-119. These statements measure error tolerance, not a runtime comparison or a guarantee of successful random branch selection.

### A second coordinate for the same order

Divide odd A by two throughout this argument, since scale cancels. Write J for reversal on m entries. Now A=BJ. Set θ=π/D and fᵢ=cos((i−1/2)θ), 1≤i≤m. Define

    Z(x) = (Σ fᵢ³ xᵢ)/(Σ fᵢ xᵢ).

For any two distinct ordered profiles x,y from TWO-117, distances in Z and in their first probability are comparable above and below by positive constants depending only on m. Indeed, cross multiplication expands into a sum over i<j of xᵢ yⱼ−xⱼ yᵢ times a strictly positive coefficient, up to a common sign. All these minors have the same weak sign. For Z the coefficients are

    Hᵢⱼ=fᵢ fⱼ(fᵢ²−fⱼ²),

and for the first probability they are 2(j−i)/D. Denominators are comparable by strict positivity of f. For A the distance in Z contracts **exactly** by ρ. The matrix A is symmetric, f is its top mode and 4f³−3f the next cosine mode. The eigenvalue ratio in absolute value is sin(θ/2)/sin(3θ/2)=ρ by TWO-114. Thus the pair A^(n−1), A^n already supplies the required upper bound.

### TWO-122. A lower bound that holds under arbitrary switching

Use row action. For a product W define f(W)=f W and H(W) the absolute row of two-by-two minors of f W and f³ W. For one right extension B, the f row takes prefix sums and the H entry at i<j becomes

    Σ_{u≤i<v≤j} H_uv.

This follows by bilinearity since the common prefix cancels. Extension A adds reversal of the entries and corresponding reversal of the pair indices. It changes the common orientation of the minors but preserves positivity of their magnitudes. These recursions also justify using one row of absolute values at every stage.

Inspect a word W in matrix order, most recent letter first. For some split W=P T with P nonempty of length k, test

    min_{i<j} H(W)ᵢⱼ/H(T)ᵢⱼ
        > ρ^k · (max_i f(W)ᵢ/f(T)ᵢ)².

If this passes, the Z distance after W is at least ρ^k times that after T, for any pair of ordered positive entering vectors. This is the preceding cross multiplication with componentwise bounds. The test remains valid for every common continuation on the right since that continuation preserves or reverses order.

Run python3 -B blockcone.py. It starts with B, tries all possible k, and extends only failures by each possible next letter. A start needs no test because of its exact identity. The script uses 100-trit TernaryBall arithmetic for 2 cos θ from native_pi and native_cos, and for f scaled by 1/sin θ via the sine recurrence. Scaling f by a common positive factor leaves the comparisons unchanged. It stores integer endpoints with one common scale and propagates them by the positive sums above. It upper-bounds ρ using the lower endpoint of 1+2 cos θ. The remaining comparisons use integer cross products. blockcone.txt lists D's half-width m, the passing prefix and how many letters may be removed. The maximum depths until no prefix remains are

| D | 5 | 7 | 9 | 11 | 27 |
|---|---:|---:|---:|---:|---:|
| depth | 4 | 5 | 8 | 11 | 45 |

Thus repeatedly remove a certified left block or a single A, losing at most its indicated power of ρ. Any unresolved final fragment is shorter than the table bound. For these finitely many fragments, all f and H entries remain positive, giving a fixed positive lower comparison constant by the same argument. Therefore any common suffix of length l in chronological order retains at least a constant times ρ^l of the initial Z distance.

Take two different words and remove their longest common chronological suffix. The two remaining prefixes have length at most k=n−l. Either one is empty or their last letters differ. By TWO-119 the first probability distance is at least c/(k+1) for some fixed c>0. Restore the common suffix. The resulting distance is at least a constant times ρ^l/(k+1), hence at least a constant times ρ^n since (k+1)ρ^k is bounded. This completes TWO-121 without assuming which pair is closest.

### TWO-123. Why blocks were needed

An initial idea was that J always expands Z distance for programmed profiles. reversal.py produced floating ratios below one for m=13 and 40. The single-letter approach of revcone.py instead tested whether J expands after a shared word, using direct floating differences of minors. revfour.txt suggested depth 24 at m=4. spectralgap.py checks this with outward intervals at m=4 and depth five at m=3. It also checks the two eigenvectors and cubic coordinate identity in Phase9 at m=4. spectralgap_first.py had a vacuous extra assertion in place of the cubic check. The replacement explicitly verifies the triple-angle combination. See spectralgap_first.txt and spectralgap.txt.

multicone.py switched to positive minor sums and variable-length removal. monobound.py tried prefix sums to bound denominator ratios on decreasing inputs. Both left unresolved words at the initial depth ceilings for m=13 and 40. The longer float search for m=13 reached closure at 45 (multic13.txt), prompting the interval test. At m=40 the bounded interval run stopped with 308 prefixes awaiting inspection when its queue ceiling of 300 was exceeded (block40.txt). This is a computational cutoff. The universal odd-width claim remains open.

**TWO-124.** A certified failure of unrestricted reversal expansion uses the seed and BBBAA at D=27. Run python3 -B revcounter.py. The post-reversal distance divided by the original Z distance lies between 0.862845796619455 and 0.862845796619456 (revcounter.txt). This is why requiring a gain at every single B would lose a case covered by the block method.

## TWO-125. A continuous memory hidden behind a single forecast

Allow an indefinitely long past. For every odd-register half-width m≥2, every forecast in the entire closed interval [(m+1)/D,2m/D] now identifies exactly one limiting profile. The profile varies continuously, with an explicit stability bound. A physical example is the four-coordinate carry distribution for grouped trits at D=9. A one-dimensional readout suffices even in this limit.

Use decreasing (weakly), nonnegative vectors normalized to sum one. Work projectively, writing A=BJ with the irrelevant factor two dropped, B the upper triangle of ones and J reversal. Let e be the first coordinate vector, u uniform and s the normalized seed (m,...,1). The forecast is

    p(x) = 2 Σ (m+1−i)xᵢ / D.

The outer letters of a product W are the most recent. Its cylinder is the closed interval between p(Wu) and p(We), normalizing after multiplication. The endpoints are ordered by monotone likelihood ratio, meaning all pair minors have a common weak sign. Indeed u and e bound the decreasing cone, B preserves this order by nonnegative two-row minors and A reverses it. At each split Ae=u, Be=e and Au=Bu=s, so the children partition the parent at Ws. Points in separate children are ordered across the split by transitivity (supports are initial segments). Distinct ordered points have different forecasts. More precisely all cumulative mass differences have a common sign by summing cross minors across each cut. Summing absolute cumulative differences gives the absolute change in mean index. Taking consecutive differences yields

    ||x−y||₁ ≤ D |p(x)−p(y)|.

The split order on words of fixed length is a reflected binary Gray order, with the A half reversed and B half forward, reading most recent first. At consecutive positions only one letter changes, by induction with matching inner words at the splice.

### TWO-126. Uniform resolution and its sharp slow case

For B^k with k≥1, entry (i,j) on or above the diagonal is binomial(k+j−i−1,j−i). Hence the second component divided by the first after application is at most (m−1)/(m+k−2), by column ratios. The image lies within O_m(1/(k+1)) of e. This order is attained on u versus e, since the second-to-first ratio on u is (m−1)/(k+m−1).

On strictly positive inputs use the spread of log component ratios. B never increases spread since output ratios are weighted averages. A contracts spread by a factor at most r=1−1/m on decreasing inputs. Along geometric interpolation between the inputs, each derivative of log output is a weighted average of the original log ratios over a prefix. Each assigns at least 1/m to entry one. Remove that common weight, bound differences by r times the spread, and integrate.

For a run of k copies of B with j copies of A anywhere to its left, the final diameter in normalized ℓ¹ is at most C_m r^j/(k+1). For j=0 use concentration directly. Otherwise the first A after concentration forms prefix sums between the first component and the total. The resulting log spread between any two outputs is O_m(1/(k+1)), also for k=0 since the first component is at least 1/m. Apply the remaining contractions and use that spread d bounds normalized ℓ¹ by exp(d)−1. Absorb one factor 1/r into the constant. Counting also empty runs, Σ(k+1)=n+1 for a word of length n. Multiplying the diameter bounds by k+1 and summing over j gives uniform O_m(1/(n+1)).

Thus nested images of the closed decreasing cone shrink to one point and their forecast intervals cover without gaps. Shared endpoints give the same vector from both sides by the split identities. This establishes TWO-125, including the stability estimate by passage to limits.

### TWO-127. Where finite programs sit

Rational normalized vectors on this arc are exactly u, e and the finite programs Ws. For a rational point take a primitive integral representative. Undo the outer letter from any address. Both inverse matrices preserve integrality and leave a nonnegative representative on the arc by construction. Its sum is the previous first coordinate, strictly smaller than the previous sum unless at e. Hence descent terminates at e. A finite image of e either stays there, goes to u, or proceeds through s. Conversely all such images are rational. Only e has address all B and u has A followed by all B. Each interior finite point has two addresses by the first differing split and the unique endpoint addresses. These points are dense by TWO-126. Rationality here refers to the entire vector. The scalar forecast alone raises a separate arithmetic question.

## TWO-128. Dense corners with a precise location rule

For m≥3 the arc in probability coordinates has a corner at every interior finite program. At e all approaches eventually start with arbitrarily many B. Applying the same binomial ratio bound one row lower shows x₃/x₂ tends to zero. Thus the tangent line there comes from the plane spanned by the first two coordinate vectors before normalization. At u=Ae this becomes the span of the ones vector and the last coordinate vector e_m. At the shared seed, the two images under A and B give the planes

    span(s,e₁)    and    span(s,ones).

They are distinct for m≥3. Invertible products preserve distinctness, and forecast parametrization gives finite one-sided derivative vectors by the stability bound (the limiting secant line cannot have zero forecast component). For m=2 the arc is a straight segment.

### TWO-129. Every other interior point has a unique tangent

Here is the argument including addresses with unbounded runs. Pair minors of any ordered secant lie in one orthant after an overall sign choice. In absolute coordinates the induced action of a block B^(n−1)A is

    T_n = (∧² B^n) J₂,     J₂(a,b)=(m+1−b,m+1−a).

We show exponential contraction in the number of complete blocks, with constants depending only on m. Say a positive matrix is comparable to a product if its entries lie between c R_i S_j and C R_i S_j for positive row and column factors with fixed 0<c≤C. Such a matrix takes the nonzero nonnegative cone to log diameter at most 2 log(C/c) and contracts positive log spread by at most 1−c/C. Use the interpolation argument above with common weights proportional to S_j times the interpolated inputs, totaling c/C. Products between such matrices are nonexpanding since the factors are nonnegative with no zero rows.

Write indices as i<l and a<b. T₁ is symmetric with support i≤m+1−b<l≤m+1−a. Every pair (a,b) reaches (1,m+2−b) and then (1,m), which has a loop. Hence T₁⁴ is positive. For j=0 or j≥2, the (12,12) entry of T₁^j is positive by the route through (1,m), and bounds all other entries up to a fixed factor. For j≥8 sandwich the middle power by T₁⁴ on each side, and handle the rest as a finite set.

For n≥2, T_n has support i≤m+1−b and l≤m+1−a. On it the entry is comparable, within constants depending only on m, to

    n^(2m+2−i−l−a−b).

Indeed in columns h<k of B^n the lower-to-upper entry ratio strictly increases once the lower row starts, by the binomial formula. The leading determinant is also positive since replacing binomial entries by 1/(column−row)! above and on the diagonal retains this strict ratio increase. There are finitely many indices and each entry is polynomial in n.

Thus T_n T₁^j T_k for n,k≥2 and j=0 or j≥2 is comparable to a product. The term through (12,12) in the middle dominates up to a constant, since column 12 on the left and row 12 on the right have maximal exponents and full support. For the exceptional spacing j=1, T_n T₁ has support i<b and size comparable there to

    n^(m−1+b−i−l),

by taking the intermediate pair (1,m+2−b) of smallest sum. In (T_n T₁)(T_k T₁) the intermediate pair (u,v) must have i<v and u<b. For each v the term u=1 dominates up to a fixed factor. The result is comparable to

    [n^(m−1−i−l) Σ_{v=i+1}^m (n/k)^v] k^(m−2+b),

again a positive product. Every twelve consecutive blocks contain one of these contracting groups or four consecutive T₁. Indeed absent four consecutive ones there are at least three indices ≥2, and if all successive gaps have exactly one intervening one then the first two supply the exceptional group.

At an interior point without a finite program the address contains infinitely many A. Nearby pairs share arbitrarily many complete outer blocks as the neighborhood shrinks, since the point is interior to each cylinder. The nested normalized pair cones therefore shrink to one ray. To recover the derivative from that ray, fill out the skew matrix x yᵀ−y xᵀ. Its row sums are x−y. Divide them by their forecast change, whose absolute value is 2/D times the sum of absolute upper minors weighted by j−i. This is continuous on normalized rays. All nearby secants converge to the same derivative, even when neither endpoint is fixed. Together with TWO-128 this gives the exact corner set.

### TWO-130. A failed convexity shortcut

A trial using the signs of all adjacent triple determinants did not give a common orientation. Run python3 -B curveprobe.py for m=3,4,5,6,13 and depths 1,2,3,5,8. At m=3 and depth three there are four negative, two zero and one positive determinants (curveprobe.txt). The tangent argument uses pair signs instead.

To see the corner at D=9, run python3 -B arcslopes.py. The first probability coordinate has left and right slopes 27/10 and 27/20 with respect to p at the seed p=2/3. The two secants from A A B^10000 s and B A B^10000 s in matrix order give 2.6996402 and 1.3500900 (arcslopes.txt).

## TWO-131. At width seven a rational forecast always terminates

For D=7, any rational scalar p strictly between 4/7 and 6/7 comes from exactly one finite program. Here is a stronger statement. Any integer row (a,b,−d) with a,d>0 and t=a+b<d has a zero on the profile arc at a finite program. For the forecast take the arithmetic progression proportional to (3,2,1)−(7p/2)(1,1,1). The endpoints are already known.

Write c=d−t>0. The test at e is positive and at u negative. At the seed its sign is that of a+t−c. Stop on zero. Otherwise retain the subarc containing the change of sign by pulling the row back through its matrix, negating after A to restore orientation. This gives the integer recursion

    B if c>a+t      (a,t,−c)
    A if c<a+t      (c,−t,−a).

Both maintain the hypotheses. The integer H=2ad+b(b+a)=2ac+t(a+t) is positive (use the first form for t≤0). A B step preserves H. An A step decreases H by t(a+c), which can have either sign. For example (72,−82,−26) goes to (36,10,−72) and H increases from 4564 to 5644.

The key is to pair each negative payment with the immediately preceding A, ignoring intervening Bs. Between As the variable t increases by the fixed first coordinate a at each B. Immediately after the preceding A it was a−t_old. Thus if t=−x<0 at the next A, then t_old≥a+x, and the earlier payment exceeds a(a+x). The present increase x(a+c) is less than x(2a−x)≤a² since c<a−x. Each pair has positive net payment. An initial unpaired increase is harmless. A zero payment leaves the next t positive. Infinitely many As are therefore impossible, and Bs alone eventually cross the stopping threshold because t grows and c then decreases. This establishes termination by descent. For forecast rows uniqueness follows from TWO-125 and the split rule.

**TWO-132.** There is an O(H) bound on the number of letters for the initial row. For a negative payment x(a+c), the ratio to its paired positive payment is less than 2/3 since 3x(2a−x)≤2a(a+x). An initial negative payment at A has size at most a² and H≥2ad with d=c−x positive, while b(b+a)=x(a+x) already controls ax. In particular the initial increase is at most 2H. Thus the sum of positive payments is O(H), bounding both the number of As and the sum of positive t at A. A run of Bs starts with t at least minus the preceding positive part of t at A, or initially with |t|=O(H) by the two H formulas. It ends at an A or an equality test. At equality c=a+t so H=2a(a+t)+t(a+t) bounds positive t. Since each B increases t by at least one, summing over all runs gives the bound.

For general rows it is sharp. Starting at (1,t−1,−t−1) with integer t≥1, take A then 2t−2 copies of B. After A and k Bs the new t variable is 1−t+k and c is 1+(k+1)t−(k+1)(k+2)/2. Thus c stays positive through the stated run and returns to one, with parameter t−1. At parameter zero the test ties. Exactly t² letters were needed, with initial H=t²+t+2. These general rows need not be arithmetic progressions.

**TWO-133.** Run python3 -B rowwalk.py. Use target mean index minus one equal to j(m−1)/(2q) for 1≤j<q. At m=3 and q=20,100,250 the 2,000-step ceiling leaves 0,0,1 unresolved respectively. The last one, j=233, takes 3,734 letters by the extended check in rowlong.txt. Reproduce it with

    python3 -B -c 'from rowwalk import walk; print(walk(3,233,250,500000))'

At m=4 the same ceilings leave 11,87,235 unresolved (rowwalk.txt). Whether every interior rational scalar forecast terminates at D=9 remains open here. An exploratory repeated-row search with 2≤q<100 and at most 100 iterations per j for m=4 through 7 found no cycle. A cutoff alone cannot distinguish a long finite word from an infinite address.

## TWO-134. A whole family of cubic forecasts at width nine

One explanation of nontermination can be ruled out at D=9. No rational scalar forecast can have an infinite address that eventually uses only A. More precisely every such scalar has degree exactly three over the rationals, whatever finite prefix precedes the tail in matrix order.

Take h=(1,0,−1,−1)ᵀ. For the symmetric unscaled A=BJ we have Ah=−h and

    A³−3A²+I = −hhᵀ.

Run python3 -B cubicpast.py for the four columns (cubicpast.txt). The limiting A-only point v is an eigenvector with positive eigenvalue λ by arc contraction and normalization. Thus hᵀv=0 and λ³−3λ²+1=0. This cubic has neither 1 nor −1 as a root, hence is irreducible. On the three-dimensional orthogonal complement of h the characteristic polynomial must therefore equal the cubic. The normalized vector v can be computed by linear elimination over the cubic field. Its three conjugates are independent because they have distinct eigenvalues. Consequently the only rational rows annihilating v are multiples of hᵀ.

Assume a rational forecast for Wv. Start with the test row whose entries are 5−i−9p/2, i=1,...,4. Its first component is positive, last negative and sum negative. Pull it through W using B and −A as in TWO-131. Every remaining tail lies in the interior of the arc, so the signs at e and u stay strictly opposite in this orientation. Indeed the original test is strictly increasing in forecast and each A reverses orientation. The last component stays negative, being the old sum for B and minus the old first component for −A.

The final row must be a positive multiple of hᵀ. Its predecessor through B would end in zero, by differencing the final equal entries. Through −A it must equal itself. Iterating forces the starting row to be proportional to hᵀ, impossible for the arithmetic progression. This excludes rationality. Since W has integer entries the degree divides three, giving the claim. This also explains why a fixed integer test row can persist in the dual dynamics without being reachable from a scalar forecast. Other infinite tails remain to be understood.

## TWO-135. A trace test for infinite repeating memory at D=9

Write M for one mixed period in matrix order, with A=BJ unscaled and both letters present. Its determinant is one. Write the characteristic polynomial

    X⁴−a X³+b X²−c X+1.

Here a=tr M and c=tr M⁻¹. Then a>|c|. To see this, conjugate the inverse transpose of each letter by reversal and alternating diagonal signs. B becomes I+N, with N the first superdiagonal, and A becomes −(I+N)J. Inverse transpose preserves multiplication order. Up to sign the new product is entrywise bounded by M. Group cyclically into factors B^n J with n≥1, at least one n≥2. In each factor the (1,1) entry is binomial(n+2,3), compared with binomial(n,3) for the modified factor. The trace path staying at 1 gives strict inequality.

Consequently there is no factorization into two monic rational quadratics. Such factors would be integral by Gauss's lemma with equal constant terms ±1, forcing a=±c. A rational forecast after any finite prefix therefore requires a root 1 or −1 of the period polynomial. Indeed the periodic profile is an eigenvector with eigenvalue greater than one (the positive profile gains total mass under each letter). If the polynomial is irreducible its four conjugates give independent vectors and the pulled-back nonzero rational row cannot annihilate the profile. If reducible there is just one linear factor and an irreducible cubic. The rational annihilators then lie in a single left eigendirection for the linear root by the same conjugate argument.

### TWO-136. The exceptional period AAB

Here the polynomial is X⁴−20X³+28X²−10X+1. The rational annihilator line is spanned by (1,1,−1,−4), a left eigenrow at 1 by direct multiplication. Cyclic rotations can be absorbed into a longer prefix. A scalar test row starts positive, ends negative and has only one sign change ignoring zeros. These properties persist under the signed pullbacks of TWO-134 because cumulative sums first rise then fall. To search backwards, difference either the current row or its reversed negative with an initial zero prepended. Retain only the indicated sign pattern. Scale the target to the displayed representative.

Run python3 -B predecessors.py. The entire backward closure contains seven rows, listed in predecessors.txt. No row is an arithmetic progression. Thus even this reducible period cannot yield a rational forecast, regardless of prefix.

### TWO-137. A complete short-period census

Run python3 -B periodboth.py. For every mixed period of length at most 20, the only hits are rotations of powers of AAB. Thus every such periodic tail has irrational forecast under every finite prefix. The script scans cyclic representatives by extending a prefix of a repeating lexicographically least block of length p. Copy its next letter or raise A to B and reset p to the new length. Completeness is checked independently by python3 -B periodcount.py, verifying least rotations and distinct counts at every length (periodcount.txt). For an explicit count check the number of necklaces including the two constant words is the mean over shifts j of 2^gcd(n,j), by counting fixed words. At n=20 there are 52,486 mixed representatives. The code sums principal minors and tests 2+b=±(a+c). See periodboth.txt.

An initial diagnostic in periodscan.py used −|c| where −c was needed in the signed value at (−1) to the power of the A count. For AB the signed value changed from −3 to 1 (periodscan.txt, periodfix.py, periodfix.txt). The census directly tests both roots.

### TWO-138. Arbitrary period lengths with few switches of type A

Every mixed period with one, two or three occurrences of A gives an irrational forecast under every prefix. The following finite polynomial certificate covers arbitrarily long runs of B.

Use the cyclic blocks B^n J above. Put s=(−1)^k for k occurrences of A. The signed test at s is d=2s+|b|−a−c since the second minors of each block have nonpositive sign by reversal and the nonnegative minors of B. The other root candidate −s cannot be a root. For even k this follows from a>|c| and b≥0. For odd k we have |b|≥2, since the absolute second compound of every block dominates that of A and a mixed product dominates one with a single B²J block. More directly the pair (1,4) can loop in every block, and for n≥2 its diagonal minor magnitude is one while another pair (2,3) can also loop in every block. Thus 2+b−(−s)(a+c)<0 for odd k.

By the binomial entry formula and multiplication of minors, degree in each n is at most four. Indeed an r-row minor has degree bounded by the largest possible sum of column indices minus row indices before reversal, r(4−r). Split each n into either 1 or 2+z with z≥0. Compute the tensor of forward differences at zero on the grid 0 through 4 per free variable. These are the exact coefficients in products of binomial(z,j), hence their signs bound d over all integer runs.

Run python3 -B periodpoly.py. In periodpoly.txt the first number after each base tuple is the constant, followed by minimum and maximum coefficients. For k≤3 all constants are positive with nonnegative coefficients except (1,2), where the coefficients are 0,−1,−2,−1,0. Its only zero is the AAB case. This finishes the certificate. For k=4 and 5 the same argument works except for the cyclic patterns (1,2,1,2) and (1,2,1,2,2) where mixed signs leave the general question open.

### TWO-139. A cubic bracket closes the four-A exception

The width-nine irrationality result now covers **every mixed period with at most four As**, of arbitrary length and after any finite prefix. In the outstanding four-block case rotate to (1,x,1,y), 2≤x≤y. Let F(x,y)=36d from TWO-138. For example its two leading terms in y are

    3y⁴ − (x³+9x²+2x−24)y³.

Run python3 -B periodpower.py to obtain all coefficients by expanding the Newton basis into falling factorials. The first dictionary of periodpower.txt gives (power of x, power of y) and coefficient. The second dictionary is the analogous three-variable diagnostic for the five-block case, scaled by 432.

Run python3 -B bracket4.py. For x≥3 the coefficients of F(x,x+z) in ascending powers of z have signs −,−,−,−,+. This follows from the first five difference lists of bracket4.txt, taken at x=3 through order six, the total degree bound. At x=2 the coefficients are 0,−360,−111,0,3. Thus there is exactly one positive root in z, by dividing by z⁴ to get a strictly increasing function from negative infinity to 3. The zero at x=y=2 is just AAB repeated.

Now set

    g(x)=(x³+9x²+2x+3)/3.

This is integral by x³≡x modulo three. For x≥100 both g−1 and g exceed x. The two rows labeled −1 and 0 in bracket4.txt give forward differences at 100 of F(x,g−1) and F(x,g) through degree twelve, enough by substitution. Every nonzero difference in the first is negative, every nonzero difference in the second positive, with both constants nonzero. Hence the only root above x lies strictly between these consecutive integers. For 2≤x<100, the last 98 lines list x, the lower and upper consecutive brackets by integer bisection and the offset of the upper from g. None ties. This excludes every additional unit root.

The remaining k=5 family (1,x,1,y,z) is different. Its scaled polynomial in periodpower.txt has a negative term −2x³y³z³ and positive terms of degree eight. Along x=y=z tending to infinity the leading degree is nine, whereas fixing y,z≥2 and increasing x gives positive leading coefficient of x⁴. A sign change alone does not settle the integer zeros.

### TWO-141. A lower bound on any remaining five-block exception

In the notation of TWO-140 (the last paragraph of TWO-139), any unit root needs x≥60 and y,z≥10. Run python3 -B fivebound.py. For fixed x=2 through 22 the polynomial in y−2,z−2 has nonnegative coefficients with strictly positive constant. The same test with y fixed passes through 9, and symmetry covers z. The first failed coefficients are −60 at x=23 and −264 at y=10 (fivebound.txt).

For 23≤x≤59 instead hold yz fixed. The unshifted coefficients of distinct powers y^i z^j, i≠j, are nonnegative and symmetric, so each exchanged pair is minimized at y=z=√(yz) by arithmetic and geometric means. The diagonal polynomial stays positive for every real argument at least two. At each integer t=2 through 200 expand in powers of the displacement from t. The constant plus all negative coefficients is positive, sufficient through displacement one. At 200 every coefficient is nonnegative. This completes the bound. At x=60 the diagonal already reaches nonpositive values for integer arguments 67 through 83 in the scan from 2 through 200.

## TWO-142. One prediction remembers an entire permutation signature

Take independent samples from the same continuous distribution and keep only whether each new sample rises or falls. After at least one comparison, suppose someone tells you just the exact conditional probability that the next comparison will change direction. **You can recover the entire comparison history, including its length, up to interchanging up and down everywhere.** For example 35/54 means up, up, down, up or its opposite. This also applies to the initial comparisons in a uniformly random permutation long enough to include the next step.

This question emerged from asking how the width-nine register changes when more trits are grouped together. In the continuous limit the register becomes an ordinary comparison experiment. Replace the samples by independent uniforms since all finite ranks are equiprobable. After a fall take x to be the most recent sample, after a rise take x to be one minus that sample. After the first comparison the unnormalized density is f(x)=1−x. A new turn (A) or continuation (B) updates it by

    Af(x)=∫₀^(1−x) f(t) dt,     Bf(x)=∫ₓ¹ f(t) dt.

Indeed a fall followed by a rise to 1−x requires the preceding value to be at most 1−x. A second fall to x requires at least x. Reflection gives the other two cases. The next turn probability is the average of 1−x under f.

All these densities are positive and strictly decreasing on the open interval. Dividing Af by the seed gives a prefix average of f increasing strictly in x. Dividing Bf by the seed gives a suffix average decreasing strictly in x. Hence A gives probability below 2/3 and B above by the strict covariance inequality. More generally a monotone density ratio stays monotone under B and reverses under A, by weighted averaging on the same intervals. Strictness persists. Thus given an already decoded chronological suffix, compute the probability of this suffix alone on the seed. Equality ends the program. Above this pivot prepend B and below prepend A, exchanging the decisions after an odd number of turns in the suffix. This recovers any finite word without a prior length. A promised finite record suffices for termination.

Run python3 -B turnread.py. It enumerates every permutation of 3 through 9 items independently, tallies the conditional fractions by comparison prefix, and checks both encoding and decoding (turnread.txt). At 9 items the 128 histories give 64 distinct probabilities. The code uses a cap for arbitrary inputs.

## TWO-143. The first width correction by two integer lists

For a fixed chronological word and D=2m+1 tending to infinity write the odd-register forecast as

    p_D = p_∞ + C/D + O_word(D⁻²).

Here p_∞ is exactly TWO-142. Put x_i=(2i−1)/D, h=2/D and scale B and unscaled BJ by h, the seed by h as well. Seed samples are exactly 1−x_i. For a profile f+g/D with uniform O(D⁻²) remainder at grid points, use the integral operators above for the following recursions starting with g=0.

    A step     (Af, Ag)
    B step     (Bf, Bg+f)

Indeed the reversed prefix sum is midpoint quadrature through 1−x_i. The forward tail sum is midpoint quadrature from x_i−1/D to 1−1/D. The lower extra strip contributes f(x_i)/D while f(1)=0 eliminates the first-order upper strip. Polynomial smoothness gives the indicated uniform remainder for fixed length. The same endpoint cancellation in total mass and first moment gives

    C = ∫ (1−x−p_∞)g(x) dx / ∫ f(x) dx.

For exact arithmetic store the Bernstein coefficients of f of degree d multiplied by d!, and those of g at degree d−1 multiplied by (d−1)!. Starting lists are (1,0) and (0). Integrating a Bernstein polynomial in this scaling takes prefix or tail sums with a zero boundary entry, as follows by differencing neighboring coefficients upon differentiation. Reverse the prefix for A. For B add the old f list to the updated g list. The integral of f is its list sum divided by (d+1)!, and the mean of 1−x on the i-th basis function is (d+1−i)/(d+2) for zero-based i by elementary integration. This yields widthjet.py. In particular the first list sum counts the permutations matching the chosen initial direction and prescribed subsequent turns, by equal rank probabilities. No polynomial quadrature operation for this paired recursion is needed from the live service. The script compares against the finite SAMcalc matrix forecast in popword.py.

**TWO-144.** Width dependence can reverse even along powers of three. For BAA the exact limit is 35/54 and C=−11/486. The D=9,27,81 probabilities are approximately 0.649286, 0.647739, 0.647917. Increasing the width first lowers and then raises the probability. The all-A programs have C=0 by recursion. For every word of lengths 1 through 12 containing B, the sign of C was negative if the number of A letters after the last B was even, positive otherwise. See widthjet.txt from python3 -B widthjet.py. Whether this sign rule persists at arbitrary lengths remains open.

## TWO-145. The last continuation decides the correction sign

The sign pattern of TWO-144 holds at every length. For a chronological word containing B and ending with exactly j copies of A,

    sign(C) = (−1)^(j+1).

In particular a finite forecast approaches the continuous permutation probability from a side determined solely by that final run. Lengths here stay fixed as D grows.

Write r=g/f and use a prefix [0,t] of the continuous profile, with mass F, mean μ, and

    Δ = Cov(x,r) on that prefix under density f/F,
    b = (t−μ)f(t)/F.

Thus C=−Δ on the full interval. The induction claims that r is strictly increasing after B, reverses its monotonicity at A, and always satisfies

    Δ ≤ 1−b.

Before the first B it is zero. For a decreasing or constant r the bound follows from b<1 by strict decrease of f. We also keep the range of r at most two whenever it is increasing just after A.

A replaces r by its weighted prefix average through 1−x, reversing monotonicity. If the entering r increases, the resulting decreasing ratio has maximum at x=0 equal to the old full mean of r. Its new full mean is lower by Δ/(1−μ), by interchanging the prefix integrals. This difference is at most two since μ≤1/2. One more A gives a ratio ranging between these two values. Thus the required range bound follows, including runs of further As by averaging. For increasing r of range at most two we have Δ≤2μ. For this case we need Δ≤1−b as well. Indeed Δ≤2μ(t−μ)/t by maximizing covariance with x in [0,t] (bound the positive part of x−μ by x(t−μ)/t). So Δ≤t/2≤1/2. Also b≤1/2 because f(t)∫₀ᵗ F(s)ds≤∫₀ᵗ f(s)F(s)ds=F(t)²/2, with F(s) the running mass.

To see strict increase after B applied to an increasing or constant ratio, write the new ratio as the weighted tail average plus f/Bf. The latter increases strictly because f is log concave. Indeed the seed has this property, A gives a positive concave function by decrease of f, and B preserves log concavity since Bf/f integrates f(x+s)/f(x) over 0≤s≤1−x, with nonincreasing integrand in x and strictly shrinking domain. This gives increasing hazard and hence concavity of log Bf.

The remaining monotonicity case is B after A. For the profile **before that A**, write F,G for integrals of f,g from zero and put t=1−x. The ratio after AB in chronological order is

    [∫₀ᵗ G(s)ds + F(t)] / ∫₀ᵗ F(s)ds.

Its derivative in t has numerator F(t)²(Δ+b−1) by the quotient rule. The bound gives nonincrease, strict in x by analyticity and divergence as t tends to zero. An earlier argument missed the b term by omitting the derivative of F(t). The weaker bound Δ≤1 used there is insufficient for this step.

### TWO-146. The missing endpoint inequality

It remains to establish the bound after any final run of k≥1 copies of B. Let f₀,g₀ denote the profile before that run. Write H=B^k f₀, with B the tail integral. The resulting correction is B^k g₀−kH′ by iteration. The first term divided by H is decreasing, constant or has range at most two by the induction above, since the preceding letter if any was A. It therefore contributes at most 2μ to Δ. With F now the prefix mass of H, put a=μH(0)/F and b=(t−μ)H(t)/F. Integration by parts gives k(1−a−b) from the derivative term.

The key inequality is

    (k+2)a + (k+1)b ≥ k+1.

To verify it, normalize H(0)=1. Because f₀ decreases to zero, H is a positive mixture of (v−x)₊^k for 0<v≤1, by integrating −f₀′ and exchanging integrals. In particular H^(1/k) is convex by the triangle inequality for the k-norm of the mixture, and H(x)≤(1−x)^k after normalization. Choose a single power (1−x/v)₊^k of equal prefix mass, possible by continuity. The convex root of H minus the comparison line starts at zero and can change sign only from negative to positive before the cutoff. Beyond the cutoff H is nonnegative. Thus H has at least as large a prefix mean and endpoint value as the comparison profile. The left side increases in both quantities with fixed mass, since H(t)≤1.

For the single power the inequality is equality if t≥v. Otherwise rescale v to one and set z=1−t/v. Multiplying the difference between the two sides by F² in rescaled units and then by (k+1)(k+2) gives

    z^k [(k+1)² − (2k+1)(k+2)z + (k+1)(k+2)z² − z^(k+2)].

The bracket and its derivative vanish at one, and its second derivative is (k+1)(k+2)(2−z^k)>0. This establishes the inequality.

Finally H(0)/F≥k+1 by integrating the upper envelope. Consequently

    Δ ≤ k(1−a−b)+2μ ≤ k(1−a−b)+2a/(k+1) ≤ 1−b,

where the last inequality is the key inequality multiplied by (k−1)/(k+1) and rearranged. This closes the induction, so strict covariance on the full interval gives TWO-145.

**TWO-147.** The exploratory coefficient test in signprobe.py elevated g to the same Bernstein degree as f and inspected adjacent minors after B. No negative adjacent minor appeared among all words ending in B of lengths 1 through 14. Additional tests used B runs of 5,20,100,300 followed by AB, AAAB or AAB (signprobe.txt). This stronger coefficient observation is separate from the function argument above.

## TWO-148. A width-dependent secant and tangent series

What happens in the case left out by the last-continuation rule? A history that turns every time has no first-order error. Its full width dependence comes from one elementary generating function. For odd D=2m+1≥3 use A=BJ without the scalar two and define

    V₀=1,    Vₙ=(2/D)ⁿ 1ᵀ A^(n−1) 1    for n≥1.

Here n counts samples, so the register word is A^(n−2) for n≥2. Vₙ counts weakly alternating sample sequences on m levels with a scale factor. This follows by reflecting the endpoint rank at each turn as in TWO-142, admitting ties in each prescribed direction. The forecast is Vₙ₊₁/Vₙ. Put E(z)=sec z+tan z. Then

    Σ Vₙ zⁿ = √(1−z²/D²) E(D arcsin(z/D)) − z/D.

To derive it let t=2z/D, θ=2 arcsin(t/2) and solve v=1+tAv. The differences satisfy v_i−v_(i+1)=t v_(m+1−i) with v_(m+1)=1. Put α=Dθ/2 and C=(1+sin α)/cos α. The solution

    v_i=C cos((i−1/2)θ)−sin((i−1/2)θ)

satisfies the boundary value and differences by the addition formulas. Indeed C cos α−sin α=1 and C sin α+cos α=C. Now v₁=1+tΣv_i is the desired series.

For reproducibility set q=D⁻² and restore z/D to the series to get W with W₀=W₁=1. Differentiating with E′=(1+E²)/2 yields for n≥1

    2(n+1)Wₙ₊₁ = Σ_{i=0}^n W_i W_(n−i) + 2q(n−2)Wₙ₋₁ − q [n=2].

Only W₁ differs from V₁. Run python3 -B zigcount.py. It uses SAMcalc transfer_recurrence on the unscaled A with start ones and checks scaled totals against the scalar series for every n from 1 through 60 at D=3,5,7,9,11,27,81 (zigcount.txt). For instance at D=9 the forecast after a single A is 17/27. The scalar recurrence works without allocating a width-sized matrix.

### TWO-149. The second correction

Write eₙ=[zⁿ]E(z), the continuous probability of one specified alternating signature on n samples by the limit of the finite counts. For n≥2 expansion of the generating function gives

    Vₙ = eₙ + q (n−5)eₙ₋₂/6 + Oₙ(q²).
    Rₙ = (n−5)eₙ₋₂/(6eₙ).

The forecast coefficient of q is (eₙ₊₁/eₙ)(Rₙ₊₁−Rₙ). It is zero at n=2 (constant forecast 2/3), then 3/8, 32/125 and 25/96. It is strictly positive for all n≥3 and tends to π/12, as follows below. Compare zigcount.txt.

### TWO-150. Every all-turn forecast after the seed decreases strictly with width

This holds over the entire odd sequence D≥3. For 3≤n≤15 use the W recurrence in rational polynomials. Both Vₙ and VₙV′ₙ₊₁−Vₙ₊₁V′ₙ have strictly positive coefficients after substituting q=t/(9(1+t)) and multiplying by (1+t) to the stored degree, with primes here denoting q derivatives. This covers 0≤q≤1/9 including the endpoint by the highest coefficient. Run python3 -B zigmono.py for the two minima per n (zigmono.txt).

For n≥16 use another interpolation agreeing at every odd width. Set a_j=(2j+1)π/2, θ_j=a_j√q. At physical widths

    Vₙ = 2 Σ_{j=0}^{m−1} (−1)^{j(n−1)} cos² θ_j [√q / sin θ_j]^(n+1).

Indeed vectors with entries cos((2i−1)θ_j), 1≤i≤m, have eigenvalues (−1)^j/(2 sin θ_j) by summing the cosine progression. Their squared norms are D/4 and their sums are (−1)^j cot θ_j/2 (meaning one half of the cotangent with sign). The m distinct eigenvalues of this symmetric matrix yield the expansion.

For continuous 0<q≤1/9 include every j with θ_j<π/2 and zero out the others. The cutoff has zero first derivative because of the cosine square. Divide by the j=0 term and denote the result by 1+Lₙ. Each unsigned summand in Lₙ is

    (cos θ_j / cos θ₀)² (sin θ₀ / sin θ_j)^(n+1).

The sine ratio is at most π/[2(2j+1)]. The absolute derivative of the cosine ratio squared is at most 4a_j² by direct differentiation using cos² θ₀≥3/4 and sin x≤x. The log derivative of the sine ratio is at most a_j² in absolute value. Indeed for x=a√q the log derivative of √q/sin x equals

    (sin x−x cos x)/(2q sin x) = ∫₀ˣ t sin t dt / (2q sin x),

between a²/(3π) and πa²/12 by 2t/π≤sin t≤t. Both log derivatives being nonnegative also bounds their difference. Thus

    |Lₙ′| ≤ (n+5) (9π²/4) (π/6)^(n+1) [1+3/(2(n−2))] < 1/50.

The bracket bounds the odd-index tail by first term plus integral. The last bound follows at 16 using π<22/7 and decreases thereafter. The same majorant bounds |Lₙ|. The forecast has positive log derivative because the leading ratio √q/sin θ₀ contributes at least π/12 and the two residual logarithms together cost at most 2/49. This interpolant therefore orders all odd widths strictly.

The bounds are uniform down to q=0, and termwise first differentiation there is justified by summable derivative bounds. The interpolant and the polynomial ratio have equal values and derivatives at zero since they agree along odd widths tending to infinity. As n grows both residuals and derivatives vanish, leaving leading value 2/π and log derivative π²/24 by Taylor expansion. The resulting derivative π/12 is the asserted limiting correction in TWO-149.

## TWO-151. The minimizing trit width is the history length

Here is a width-selection rule with no fitted constants. Start the odd register at its seed, continue once and then turn j times. For **every even j≥2**, the smallest next-turn forecast among all grouped widths D=3^h occurs uniquely at **h=j+1**. For instance BAA selects 27, BAAAA selects 243. For odd j the forecast decreases strictly as width increases. This concerns the probability conditioned on that word. No cost or utility for manufacturing the word is assumed.

Use x=1/D in this section. With the V series of TWO-148 put

    F_j=(1+x)V_(j+2)−V_(j+3),     P_j=F_(j+1)/F_j.

This is the BA^j forecast. Indeed B²1+A²1=(m+1)A1 by triangular summation, so F_j=(2/D)^(j+3) 1ᵀ A^j B²1. Thus the calculator needs no arrays of size D to evaluate this family. Run python3 -B crosswidth.py. It compares to popword.py for j=0 through 14 and D=5,7,9,27. For even j from 2 through 30 it brackets a strict minimum on consecutive odd widths by exact bisection and checks the two neighbors (crosswidth.txt). At j=30 the minimizing odd width is 533439169055395. Column three divides this width by 3^j, column four gives −3^j times the first correction, and column five is the minimizing exponent minus j among the four sampled powers.

### TWO-152. Curvature certificate for short histories

We establish strictly positive curvature in x on [0,1/3] for even j≥2 and a strictly positive derivative for odd j≥1, using interpolations that agree on every physical width. For 1≤j≤60 use the polynomials of TWO-148 with q=x². With a=F_j, b=F_(j+1), H=ab′−ba′, check positivity of a and of H for odd j or aH′−2a′H for even j. Apply the TWO-150 coefficient test with x=t/(3(1+t)). Run python3 -B crossproof.py. The lines beginning with case in crossproof.txt give minima as decimals after exact rational sign tests. The extra opening lines come from importing zigmono.py. The j=0 diagnostic is outside the claim and P₀=3/4−x/4. The exploratory crosscert.py used integer zeros divided with Python / and thus introduced floats, visible as a spurious tiny negative curvature numerator for j=0 in crosscert.txt. The replacement checks the rational types explicitly.

For each even j through 60, crossgroup.py checks P_j at h=j,j+1,j+2 by exact rational arithmetic. Both differences from the middle are positive (crossgroup.txt scales them by 9^j). Strict convexity makes the middle the unique minimum over all powers of three. It also promotes any strict adjacent minimum among all odd widths to the unique global minimum on that grid.

### TWO-153. Uniform curvature for the unbounded part

Use the spectral interpolation of TWO-150 in x, and abbreviate

    a=π/2,   r(x)=x/sin(ax),   r₀=2/π,   n=j+2,
    U_j=1+x−r(x)+E_j,    E_j=(1+x)Lₙ−r(x)Lₙ₊₁.

Factoring the leading spectral term gives P_j=r U_(j+1)/U_j. All interpolations in this argument are continuously differentiable with piecewise second derivatives. The moving cosine-square cutoffs match to first order. Bounds below hold off the cutoffs and give derivative comparisons across them by continuity, first on intervals away from zero and then by passage to zero.

Here are explicit error bounds for j≥61. Use the sum of supremum bounds on value, absolute first derivative and half the absolute second derivative as norm, submultiplicative by the product rule. For each spectral tail mode write N=n+1, a_i=(2i+1)a with i≥1. On its active interval the ratio sin(ax)/sin(a_i x) is at most π/[2(2i+1)]. Its log derivatives of orders one and two are bounded by 2a_i and 4a_i². Indeed sinc(u)=∫₀¹ cos(tu)dt is at least 2/π there, with derivative magnitudes at most 1/2 and 1/3, and the ratio uses two such factors. The cosine-square quotient is at most one and its first two derivative magnitudes are at most 10a_i and 100a_i² by differentiation since cos(ax)≥√3/2. Thus the product with the Nth power of the sine ratio has norm bounded by

    100(N+1)² a_i² [π/(2(2i+1))]^N.

Summing as in TWO-150 gives a bound 100(N+1)²·24·(11/21)^N < 2·10⁻¹¹ for N≥64 (the first-term plus integral factor times 9π²/4 is below 24). This also gives uniform first derivative convergence at zero. In particular ||Lₙ|| is below this bound.

For clarity, r=1/(a sinc(ax)) has norm below 10 by the same derivative bounds and sinc(ax)≥cos(π/6). Thus ||E_j||<3·10⁻¹⁰. We have U_j>0.32 since r≤2/3, and ||U_j||<12. Differentiating the reciprocal gives ||1/U_j||<5000 using 1/0.32+24/0.32²+144/0.32³. Hence

    ||P_j−r|| = ||r (E_(j+1)−E_j)/U_j|| < 0.00003.

Writing S=sinc(ax), the second derivative of r is (2S′²/S³−S″/S²)/a. Here −S″≥a² cos(π/6)/3. Thus P_j″>0.4 everywhere between cutoffs, and P_j″<0.7 for x≤0.01 by |S′|≤a²x/3, −S″≤a²/3 and S≥cos(0.01a) there. This gives strict convexity. For odd j the derivative at zero is positive by TWO-145, so monotonicity follows. The derivative at zero agrees with the original finite-width expansion by agreement on the odd grid accumulating there.

### TWO-154. Why powers of three appear

Set e_n as in TWO-149. Differentiating the quotient at zero gives

    C_j=P_j′(0)=(e_n e_(n+2)−e_(n+1)²)/(e_n−e_(n+1))².

The first two spectral terms of e_n are 2r₀^(n+1)(1+u+ε) with u=(−1)^(n−1)/3^(n+1), |ε|≤2·5^(−n−1) for n≥63 by an integral tail bound. At the next two indices u becomes −u/3 and u/9. Therefore

    3^j C_j = (−1)^(j+1) K + o(1),    K=16r₀²/[243(1−r₀)²] ≈0.202093.

In particular for j≥61 the absolute scaled derivative is between 0.19 and 0.21. To see the margin, after removing the leading powers the numerator difference is 16u/9 with absolute error at most 20·5^(−n−1), and the denominator before squaring differs from 1−r₀ by at most 4·3^(−n−1). Substitution with 3.141<π<3.142 suffices.

For even j≥62 put t=3^(−j). The average slope on [t/3,t] is at least (−0.21+0.4·2/3)t>0 and on [t/9,t/3] at most (−0.19+0.7·2/9)t<0, by integrating the curvature bounds. This establishes the remaining cases of TWO-151.

Over all odd widths the minimizing width divided by 3^j tends to π/(6K) ≈2.59088 along even j. Indeed the curvature estimates converge uniformly to those of r, with r″(0)=π/6. Thus the continuous minimizing x is asymptotic to 6Kt/π by integrating the derivative. The neighboring odd widths bracket the discrete minimum by convexity and their relative separation tends to zero. The factor of three per added turn comes from the second spectral mode relative to the first.

## TWO-155. A word compiler independent of the digit alphabet size

The previous shortcut extends to every odd-register word. With x=1/D let h=2x, U=hBJ and T=hB in the unscaled notation. The key identity is

    TU=U(h11ᵀ+hI−T)

because J B J is the transpose of B and the two triangles overlap on the diagonal. Also T1=U1. Represent any current unnormalized profile by P(U)1, starting at P(t)=t. A multiplies P by t. B replaces each monomial t^k by

    Σ_{i=1}^k (−1)^(i−1) V_(k−i+1) t^i + [k odd] h t^k + (−1)^k t^(k+1).

Indeed push T past each U, using h1ᵀ U^l 1=V_(l+1), and collect the alternating diagonal contributions. This representation works for every odd width simultaneously with coefficients polynomial in x. If P has coefficients p_i, the forecast after j further turns is

    S_(j+1)/S_j,    S_j=Σ p_i V_(i+j+1).

Run python3 -B wordseries.py. The exact check against the ordinary matrix reader covers all 127 words through length six at each of D=5,7,9,27. See wordseries.txt. For a word of length L and j trailing turns the direct implementation takes O(L³+(L+j)²) rational operations and O(L+j) stored rationals at a specified width, with bit costs depending on width and history. This is a way around the dimension cost of the explicit carry register. The calculator supplies matrix replay. Polynomial propagation and the width-series recurrence are additional arithmetic.

## TWO-156. How much the earlier history moves the minimum

Fix **any** chronological prefix w ending in B. Append j turns. There is a positive number K(w) such that for even j tending to infinity the minimizing odd width is asymptotic to

    π·3^j / (6 K(w)).

The grouped optimum eventually has h=j+d where d minimizes

    (π/12)·3^(−2d) − K(w)·3^(−d)

over integers. Here h denotes the grouping exponent again. The prediction needs only the prefix polynomial, irrespective of j. Write r=2/π and use a subscript on P to indicate its dependence on x. Then

    K(w)=(4r/27) [d/dx ( P_x(−r/3)/P_x(r) )] at x=0.

**Derivation.** Apply TWO-150 to each term of S_j and extract the principal factor 2 cos²(πx/2) r(x)^(j+2), with r(x)=x/sin(πx/2). The remaining factor tends to P_x(r(x)) together with its first and piecewise second derivatives uniformly near zero by TWO-153, since the prefix polynomial is fixed. At zero P₀(r)>0 by projection onto the positive principal mode, detailed below. The forecast and its first two derivatives therefore converge there to those of r(x), with curvature at zero tending to π/6. The matched first derivative at zero comes from the second mode. Indeed each V_(i+j+1) after extracting its own leading factor has residual at zero

    (−1)^(i+j) / 3^(i+j+2) + O(5^(−j)),

with derivative zero there by the cosine and sine formulas. The normalized factor for S_j at zero and to first order is consequently P_x(r)+ (−1)^j 3^(−j−2) P_x(−r/3) plus errors O_w(5^(−j)) in value and first derivative. Taking the consecutive ratio gives first derivative (−1)^(j+1)3^(−j)K(w)+O_w(5^(−j)).

To see strict positivity let f,g be the TWO-143 profiles after w and c_i(t)=cos((2i+1)πt/2), i=0,1. By projection on the two discrete eigenvectors, then midpoint approximation,

    P_x((−1)^i r/(2i+1)) = ∫ c_i(f+xg) / ∫ c_i + O_w(x²).

The discrete eigenvalue differs from its limiting argument only by O(x²). Both numerator and denominator sums miss a strip of width x at the right endpoint but c_i vanishes there. This establishes the projection claim along physical widths and hence determines the polynomial value and derivative at zero. Since ∫c₁/∫c₀=−1/3, the derivative of the polynomial ratio equals −3 times the covariance of c₁/c₀=4c₀²−3 and g/f under density proportional to c₀ f. The first variable decreases and the second strictly increases by TWO-145. Thus K(w)>0.

For fixed odd D the forecast tends to r(1/D)>r by the positive principal mode. Outside any small neighborhood of x=0 only finitely many widths occur, so none can minimize for large j. Within that neighborhood strict convexity and the derivative asymptotic give the claimed odd-width equivalent exactly as in TWO-154. On the grouped grid, convexity restricts minimizers to the two powers bracketing the continuous minimum. Subtract the value at zero and multiply by 9^j. Taylor expansion yields the displayed integer objective at each of the finitely many candidate offsets.

Even ties in this limiting objective can be excluded using the classical transcendence of π. A tie would require K(w)=π·3^(−d)/9 for adjacent d,d+1. As a rational function of r the left side is regular at r=0 because the prefix polynomial has no constant term and the coefficient of t at x=0 is positive. For that coefficient, the last B replaces the previous profile with a tail integral, so its constant-mode expansion coefficient of t is the previous total mass by the monomial formula. The right side is a nonzero constant divided by r. Clearing denominators therefore gives a nonzero rational polynomial vanishing at 2/π, impossible. This invocation of transcendence is needed only for the no-tie statement.

### TWO-157. Unbounded shifts in the best grouping

Take w=B^(n−1)AB, n≥2. In the preceding formula K(w) is asymptotic to 16/(27n). Thus in the iterated limit (first large even j for a fixed prefix, then large n), the best exponent minus j is log₃ n+O(1). The last continuation alone determines the sign but cannot determine the best width.

To compute the constant, normalize at the end of the initial run to f=(n+1)(1−t)^n. The correction before centering is −(n−1)f′. Subtract (n²−1)f to center it, which leaves the quotient derivative unchanged. The A step gives 1−t^(n+1) and −(n²−1)t^n(1−t). The B step then gives

    f=1−t−(1−t^(n+2))/(n+2),
    g=3/(n+2)+t^(n+1)[(n−2)(1−t)−3t/(n+2)].

Under either cosine projection, the nonconstant term in g integrates to O(n⁻²) since each cosine vanishes linearly at one. The projections of f tend to r² and r²/9 by direct integration. Those of g are 3r/n and −r/n to leading order. Differentiating −3 times the projection quotient gives 4/(nr) to leading order, hence the formula.

For a finite comparison run python3 -B prefixwidth.py. At j=14 scan offsets −1 through 7. The minimizing offsets for n=2,3,6,10,20,40,100 are respectively 1,1,1,2,2,3,4 in that scan (prefixwidth.txt). The two middle columns show the scaled finite-j correction and n times that value. The last rows of wordseries.txt independently list extrema of the scaled correction for j=18 among all prefixes ending in B of each length through eight.

## TWO-158. A faster exact reader by cutting the comparison record

There is a second width-free route. It also decodes, and works unchanged for the continuous experiment after replacing one integer weight. In the discrete register the unscaled matrices count sequences on m levels with prescribed weak inequalities between neighbors. Use either inequality for the initial comparison. Each A switches direction and B keeps it. On a fall the endpoint index is the sample, and on a rise reflect it by i↦m+1−i. This gives exactly the suffix sum B and reversed prefix sum BJ. Ties count once under a specified inequality. The complementary probabilities of a random tie-breaking rule are not needed.

For n samples let C_n count assignments, C₀=1. Use weak up as default. At each prescribed weak down expand its indicator as 1 minus the indicator of strict up. Choosing 1 cuts the sequence and otherwise contributes a minus sign. For every possible last cut just after sample i (also i=0 for no cut), write k=n−i and let s count designated down comparisons **strictly inside** that last block. Then add to C_n

    (−1)^s C_i binomial(m+k−1−s,k).

Indeed subtract the number of preceding strict steps from each rank inside this block. The result is a weakly increasing list on m−s levels. For s≥m the weight vanishes. In the continuous uniform permutation experiment replace the binomial by binomial(n,k), since the last sorted block takes any k ranks and has unique order. C_n then counts permutations.

As a block extends left by one, multiply the discrete weight without sign by (m+k−s)/(k+1) at a weak step or (m−1−s)/(k+1) at a strict step, and in the permutation case by (n−k)/(k+1). The resulting integers need no rational rounding. Run two counters, one including the prospective turn and one omitting it. The pivot is 2 C_(n+1)/(D C_n) for the odd register and C_(n+1)/((n+1) C_n) for permutations. Reverse the order of the comparison list so decoding a preceding letter appends to the counters. This reversal preserves counts by reversing sample order and complementing every rank. Fix the most recent direction, prepend its opposite in the longer reversed list, and flip the appended direction exactly when an A is decoded. The reader uses the same order test as TWO-117.

This takes O(n²) integer operations and O(n) stored integers including all pivots for decoding. The additional instrument is a signed comparison counter. SAMcalc has no dedicated weak-inequality history decoder in the current menu. Run python3 -B cuts.py. Against the SAMcalc matrix reader or the continuous Bernstein reader and with inverse replay, all words through length nine passed at D=5,7,9,27,81 and in the permutation case (cuts.txt). The 120-letter example at D=3^100 decoded using an 18,331-bit denominator. The permutation denominator had 529 bits. The alphabet would require more than 10^47 explicit vector coordinates at that discrete width.

### TWO-159. Only the rarer comparison needs cut locations

For each polarity keep the positions of its potential cuts, including zero. By reflection either polarity can serve as down. Let d be the smaller number of occurrences of either direction in the comparison list, counting signs of comparisons rather than turn letters. To obtain the current count, choose the shorter list. Only prefixes ending immediately before these cuts need their own stored counts. Fill any missing ones in increasing order. For adjacent candidate cuts the number s changes by one, so only the last m candidates need contributions. Precompute factorials and rising and falling products up to the current length. Then each discrete weight takes constant many integer operations by

    binomial(m+k−1−s,k) = (m rising k−s)(m−1 falling s) / k!.

In the continuous case precompute factorials for binomial(n,k). With m treated as infinite there, encoding costs O(n+(d+1)min(m,d+1)) integer operations. Decoding costs O(n min(m,d+1)). Indeed the minority count is nondecreasing as the lists grow, the future comparison changes it by at most one, and each polarity fills its cache only as far as the current minority count when selected. Both caches together therefore add only O((d+1)min(m,d+1)) beyond current-count work. The storage is O(n) integers, each using O(n log(n+m)) bits in the finite case or O(n log(n+1)) for permutations, by factorial and product bounds.

Run python3 -B sparsecuts.py. Against cuts.py the 5,115 words across five settings agree through length nine with inverse replay. The following counts from sparsecuts.txt are **summands evaluated** for encoding and decoding, including both lists and their cache fills. They exclude preprocessing, comparison and integer bit costs.

| 200 letters | D=9 | D=531441 | permutation |
|---|---:|---:|---:|
| B repeated | 4 / 604 | 4 / 604 | 4 / 604 |
| 99 B, AA, 99 B | 9 / 809 | 9 / 809 | 9 / 809 |
| A repeated | 800 / 2779 | 10404 / 35954 | 10404 / 35954 |

The speed choice depends on the actual representation. Small explicit alphabets can use direct positive sums. The signed formula trades those for products and exact division while eliminating the need to enumerate the alphabet. TWO-155 is still useful when the desired answer is a symbolic width expansion.

## TWO-160. A linear precision budget independent of alphabet size

The 18,331-bit denominator in TWO-158 is a feature of exact fractions. How many **measured** digits are actually needed to read a history? For the continuous permutation forecast, the minimum gap between distinct words of length at most n is at least

    16^(−n)/1000.

For every odd register D≥5 the simultaneous bound 49^(−n)/1000 holds, and 16 can replace 49 whenever 4 divides m=(D−1)/2. Thus one can decode with O(n) trits of absolute precision even when the alphabet is arbitrarily large. Use the exact pivots with tolerance equal to the known error bound, less than half the guaranteed gap. Each pivot corresponds to a word of length at most n. Stop within tolerance and otherwise compare as usual. Linear order is necessary by pigeonholing the 2^n words in a unit interval. TWO-121 gives sharper rates at its listed widths.

### TWO-161. A small rectangle carries enough separation

Use unscaled sums in finite width and integrals in the continuous model. Compare two words by stripping their common chronological suffix, of length l. What remains is the seed versus a final A or B, or opposite final letters. In the latter case the seed lies between them, also after restoring the suffix by order preservation or reversal. It suffices to compare the seed with a branch ending C, followed by that same suffix. The entering profile before C has length at most r=n−l−1. The least concentrated possibility is the seed if r=0, otherwise B^(r−1) then A by the extremal argument of TWO-119. Replacing the input by that profile can only reduce the final distance since the seed is C applied to uniform and every subsequent map preserves or reverses order.

Write N=r+1. Thus compare uniform 1 and the following profile f before applying exactly l+1 common letters starting with C.

    continuous       f(t)=1−t^N
    finite           f(i)=1−binomial(N+i−2,N)/binomial(N+m−1,N).

These formulas are A applied to B^(N−1) on uniform, scaled to a convenient height, by repeated integration or summation. Both inputs are bounded by one.

For profiles u,v write W(s,t)=|u(s)v(t)−u(t)v(s)| for s<t. Under a common kernel K the new W at x<y is the integral or sum over s<t of W times the absolute two-row minor of K. This follows by expanding products and pairing (s,t) with (t,s). All terms agree in sign since the inputs are ordered and each block preserves or reverses the sign of every minor by composition.

In the continuous case monitor W on the rectangle

    x in [0,1/4],    y in [1/2,3/4].

Initially W≥(1/4)(1/2)^(N−1) there by the difference of powers. Partition the common letters in chronological order into an optional initial run of B and then blocks consisting of A followed by k−1 copies of B. The latter kernel is (1−x−s)₊^(k−1)/(k−1)! on its support x+s≤1. At k=1 use the support indicator. Divide each block by its maximum row mass 1/k!, so both profiles stay bounded by one without changing forecasts. For incoming and outgoing pairs in the rectangle the large-large entry vanishes almost everywhere. Each off-diagonal factor integrates over its source interval to at least (1/4)^k after scaling, by taking the worst allowed output endpoint. Thus any lower bound for W propagates with factor at least 16^(−k).

For an initial run of k copies of B the kernel is (s−x)₊^(k−1)/(k−1)! on s≥x. Use source intervals [1/4,1/2] and [3/4,1] instead. The same initial W bound holds there. Now the entry from the small source to the large output vanishes almost everywhere and the two diagonal integrals give the same estimate. Finally, the forecast difference is the integral of W weighted by y−x over ordered pairs divided by the product of masses. The masses are at most one and the rectangle has area 1/16 with y−x≥1/4. This gives the asserted continuous bound since N−1+l+1=n.

### TWO-162. Discrete rectangle, including tiny widths

For m≥4 set q=floor(m/4), η=q/m≥1/7. Use output indices 1 through q and ceil(m/2)+1 through ceil(m/2)+q. Use the same for both sides of every block beginning with A. For an initial B-only run take source intervals q+1 through 2q and m−q+1 through m. In either source rectangle t−s≥m/4 and t−1≥m/2. The finite expression subtracted from one in f is a product of N factors (i−1+j)/(m+j), 0≤j<N. Subtracting at s from t and keeping just the change of the first factor gives W≥(1/4)(1/2)^(N−1).

The k-letter kernels are B^k J and B^k respectively. Divide by maximum row mass binomial(m+k−1,k). The same zero entries occur, since two large indices sum to more than m+1 in the first rectangle, and a small source lies below the large output in the initial B-only case. Each surviving factor sums across its source interval to at least binomial(q+k−1,k) before division. This follows from the binomial kernel of TWO-126 and the nearest possible q entries on its support. The quotient is at least η^k. Thus W retains at least η^(2k) per block. For m=2,3 simply use indices 1 and m on input and output throughout, with q=1. The same estimates apply. Finally the forecast weights differ by at least 1/5 on these rectangles, the masses are at most m, and q² pairs contribute. The constant η²/20 is at least 1/980. This yields TWO-160.

### TWO-163. A possible sharp rate

Run python3 -B permgap.py. Among all permutation words through each depth 1 to 16 the closest pair is always the two longest pure A words. The last gap times 3^16 is approximately 0.12575667 (permgap.txt). For that pair alone the scaled limit is 32/(81π) by the first two terms of TWO-150 at zero. Indeed e_(n+3)/e_(n+2) differs from 2/π to first order by (2/π)(−4/3)(−1)^(n+1)3^(−n−3), and the previous error has opposite sign and triple size. TWO-166 below resolves this question by a different family.

## TWO-164. Two independent copies sharpen the precision guarantee

The preceding rectangle can be expanded to two whole halves. This improves TWO-160. With n the maximum word length, the continuous permutation forecasts have minimum gap at least

    4^(−n)/32.

For finite m≥2 let q=floor(m/2). A uniform lower bound on the odd-register gap is

    β^(−n)/90,     β=4 for even m,   β=min(9,4·4^(1/q)) for odd m.

In particular a **single linear precision rule of 2n+O(1) trits** suffices at every width. For even m or continuous comparisons, n log₃ 4+O(1) trits suffice.

Keep the seed comparison of TWO-161. There are L=l+1 common letters and input pair 1 and f, with N−1+L=n. In the exterior-square integral keep only ordered pairs in the low and high halves at every sample, including both endpoints. For B the small input cannot feed the large output. For A the large input cannot feed the large output, up to a null boundary. Thus the absolute minors are exactly products of two entries, paired straight for B and crossed for A. Change variables by mapping each half to [0,1] in increasing order. For B the two retained inequalities become ordinary B comparisons. For A the crossed sums bounded by one likewise become ordinary A comparisons. Following the two strands through the deterministic swaps, the integral is now over **two independent copies of the very same comparison history**. This change of variables costs 4^(−L−1).

More explicitly, let C be the unconstrained endpoint mass from starting at the uniform profile and applying the L letters. Before the half restriction the product of masses in the forecast denominator is at most C² since f≤1. After rescaling, the retained integral with the initial and terminal gap factors removed has mass C² times the change-of-variables factor. This cancels the potentially very small history likelihood.

If u,v are the rescaled starting coordinates and x,y the rescaled terminal coordinates in low-high order, the initial minor is

    2^(−N)[(1+v)^N−u^N] ≥ 2^(−N)(1+v−u),

and the terminal forecast difference weight is (1+y−x)/2. In each pair the two coordinates are independent and identically distributed. The chronological swaps may correlate the two differences, but each has mean zero and variance at most 1/2 since a [0,1] variable has variance at most 1/4. Cauchy–Schwarz gives expected product of the two parenthesized factors at least 1/2. The gap is at least 4^(−L−1)2^(−N−2) ≥4^(−n)/32.

### TWO-165. Finite halves and the price of a leftover level

Use indices 1 through q and m−q+1 through m. At odd m discard the middle point. A crosses and B preserves the two halves exactly as before, with the crossed comparison i+j≤m+1 reducing to the q-level inequality i′+j′≤q+1. Write C_m,C_q for the two uniform-start total counts. The retained mass ratio is now (C_q/C_m)².

For initial indices s<t the product argument of TWO-162 gives initial minor at least 2^(1−N)(t−s)/m since t−1≥m/2. The final weight is 2m/(2m+1) times the final normalized index gap. The initial and terminal normalized gaps both have mean (m−q)/m≥1/2 under the two independent copies and each variance is at most 2(q−1)²/(4m²)≤1/8. Thus their expected product is at least 1/8. Including the forecast factor gives gap at least

    (1/10) 2^(1−N) (C_q/C_m)².

To compare counts, unfold the signs into ordinary weak up and down inequalities by reflecting ranks when needed. Any nondecreasing merge of ranks respects all these comparisons. For m=2q merging consecutive pairs gives at most 2^(L+1) preimages per history, and for m=2q+1 use one triple and pairs, giving at most 3^(L+1).

A better estimate when q is large uses one adjacent merge on m=2q+1. For a given adjacent pair weight each m-level path by 2^(−k), where k counts its visits to either rank of the pair. The total weight is at most C_(2q), since each merged path has at most 2^k preimages and all have that k. Average over all 2q adjacent pairs. For any path the mean visit count is at most (L+1)/q, since each visit contributes to at most two pairs. By convexity its average weight is at least 2^(−(L+1)/q). Hence C_m≤2^((L+1)/q)C_(2q). Combining these estimates gives the stated finite bound, using β≤9 and N−1+L=n.

## TWO-166. Sharp forecast precision and a reversal at 64 letters

The sharp continuous base is **four**. The pair that looked extremal through sixteen letters loses at sixty-four. For the uniform permutation experiment let δ_n be the smallest distance between two turn forecasts from distinct words of length at most n. Then

    δ_n = 4^(−n+o(n)).

Equivalently the required worst-case absolute precision is n log₃ 4+o(n) balanced trits, or 2n+o(n) bits. This resolves the rate question of TWO-163. The same phenomenon rules out extrapolating the small finite alphabet rate of TWO-121 to all grouped widths.

Take j≥2 successive rising chains of k≥2 samples each, separated by one fall. Starting immediately after a fall, the common chronological word is

    W = (A B^(k−2) A)^(j−1) A B^(k−2).

Compare W with AW. The longer word has length jk. Unfold the rank reflections throughout to work with ordinary up and down comparisons. At the entrance the two densities are 1−x and (1−x²)/2 without normalization. Both are bounded by one and at least 1/4 on the lower half. At exit either reflection gives the same absolute distance.

Each denominator mass is at least one quarter times

    [(1−2^(1−k))/k!]^j.

Indeed require each sorted chain to visit both halves. Then all connecting falls are automatic. Each ordering costs a factor 1/k!, and visiting both halves removes just the two monochromatic assignments of half labels.

For the numerator use the entire pair integral of TWO-161. In unfolded coordinates a nonzero minor forces both low and high paths to follow the required inequalities and to interlace. In particular at a fall the low value **before** it must be below the high value **after** it. Consequently the entire low chain number i is below the entire high chain number i+1. These j−1 conditions involve disjoint pairs of chains. Dropping all other constraints except within-chain sorting leaves j−1 sorted blocks of size 2k and two sorted blocks of size k. Both endpoint weights are bounded by one. This bounds the numerator by

    (k!)^(−2) ((2k)!)^(1−j).

Thus the forecast gap is at most

    16 binomial(2k,k)^(1−j) (1−2^(1−k))^(−2j).

Take k=j=floor(√n). Since 4^k/(2k+1)≤binomial(2k,k)≤4^k this upper bound has log −n log 4+O(√n log n). TWO-164 supplies the matching lower rate.

**TWO-167.** Run python3 -B chainpair.py. Among these equal-chain constructions ordered by jk, the first continuous example beating the pure A pair of the same maximum length occurs at j=k=8. Its gap divided by the pure A gap is 0.9259183341. At j=k=20 the gap is smaller by more than 77 binary places. The comparisons to one use exact fractions. Printed log ratios for j=k=8,12,16,20 are descriptive (chainpair.txt). The same tested chain pairs at D=9,27,81 all lost to the pure A comparison. The first crossing over arbitrary programs remains open.

### TWO-168. A fixed grouped alphabet that breaks the small-width law

Put m=(D−1)/2, b=floor(m/2), and define

    T = binomial(m+k−1,k),
    C = T−binomial(b+k−1,k)−binomial(m−b+k−1,k),
    H = binomial(m+2k−1,2k).

The same pair of programs has gap at most 16 T² H^(j−1)/C^(2j). Count weakly increasing chains instead of integrating. A chain visiting both halves accounts for C possibilities. The two entrance profiles can be scaled to the seed divided by m and A applied to that seed divided by a further m. Both lie in [0,1] and are at least 1/4 on the lower half by summing at least the first half of the seed. The nonzero two-row minor at a connecting fall requires the low endpoint before the fall to be strictly below the high endpoint after it. Relax this to weak order to count at most H assignments to each paired block.

At **D=243** (five grouped trits) take m=121 and k=12. Then C²>3^k H. In fact (C²/H)^(1/k)≈3.13731492. Consequently along n=12j the minimum gap is exponentially smaller than 3^(−n), whereas the proposed extension of TWO-121 would give Θ(ρ^n) with ρ>1/3. The finite certificates of TWO-121 stand at their stated widths. This identifies a mathematical obstruction to a universal extension, separate from the earlier m=40 computation ceiling.

Run python3 -B chainwidth.py. Among m from 2 upwards with 2≤k<150 the first C²>3^k H occurs at m=78, k=11. This is the first in this sufficient test. The table also reports the k=12 value and largest floating base through k=199 at seven widths (chainwidth.txt). The precise transition width for the optimal program remains open.

**TWO-169.** Along any joint limit n,m→∞ the finite minimum spacing also has base four. In the bound above choose k tending to infinity with k=o(n) and k²=o(m), for example the integer part of min(√n,m^(1/3)), and j=floor(n/k). Factoring out m^k/k! from T leaves a product between 1 and exp(k²/m), and similarly for H with 2k. The removed half-chain fractions are bounded by 2((ceil(m/2)+k)/m)^k=o(1). Hence C/T→1 and H/T² is (1+o(1))/binomial(2k,k). Writing the upper bound as 16(T/C)²(H/C²)^(j−1) gives 4^(−n+o(n)), and β in TWO-165 tends to four. This includes arbitrarily slow growth of the grouped alphabet.

**TWO-170.** An exploratory alternative tried widening the two halves and estimating overlapping order constraints by positive association. The need to control a short edge linking two long runs exposed the opposite effect. That edge can force two entire chains to be sorted together. The deterministic counting proof above bypasses the proposed probabilistic estimate.

## TWO-171. Every odd width from 121 onward escapes the all-turn law

The failure in TWO-168 extends to all odd D≥121. The first argument below applies to m≥61. The next handles m=60 by an exact matrix inequality. Widths below this sufficient threshold include unresolved cases such as D=81.

Take k=10 and set

    T=binomial(m+k−1,k),    H=binomial(m+2k−2,2k).

This H has one less available rank than in TWO-168 because the connecting inequality between a low chain and the next high chain in the minor calculation is strict. In particular H also counts pairs of weakly increasing k-chains that **fail** the required weak fall between them. Removing the strict step by a unit shift on the second chain gives the formula.

Let S_j denote the weighted history count of j chains for either of the two entrance profiles of TWO-168. Set S₀=1. Then S₁≥T/4 for m≥61 since chains wholly above the lower half are at most (1−floor(m/2)/(m+k−1))^k of T and the entrance profiles have positive lower bounds there on the complementary event. More explicitly, at initial index i≤floor(m/2), the normalized seed is at least 1/2 and the normalized second profile sums at least the first half of the seed divided by m, giving at least 1/3 for m≥61. The excluded fraction is below 1/4. For j≥2,

    S_j ≥ T S_(j−1) − H S_(j−2).

Indeed append a free chain and bound the bad extensions by forgetting the link to the preceding pair. For j=2 use entrance weights ≤1. Write z=H/T². For z<1/100 the consecutive ratios divided by T are therefore at least 1/4, then at least 1−4z, then at least 1−(3/2)z and stay above this last bound. The two masses thus grow at least as fast as a constant times [T(1−3z/2)]^j. With the sharper H in the numerator, the inverse gap has per-chain growth base at least

    (1−3z/2)²/z > T²/H − 3.

At m=61 the rightmost expression exceeds 3^10 by integer comparison (chainbound.py, chainbound.txt). It increases for m≥61. Indeed T²/H is binomial(2k,k) times

    [(m+k−1)/(m−1)] ∏_{i=0}^{k−1} (m+i)/(m+k−1+i).

The log derivative is at least k/(m+k−1) times [(k−1)/(m+2k−2)−1/(m−1)], positive here. This also ensures z<1/100.

### TWO-172. The boundary at m=60

In unfolded ranks, a full k-step cycle with one comparison in one direction followed by k−1 in the other has matrix M=B^(k−1)Bᵀ (allowing a global reflection). Its second minor matrix N has nonnegative entries by composition of triangular sums. Start a at ones and b at (m,...,1), and apply M to both ten times. Write c=Ma, d=Mb and use

    L=min_i c_i/a_i,
    U=max_{i<j} (d_i c_j−d_j c_i)/(b_i a_j−b_j a_i).

The denominator minors are strictly positive by invertibility and strict ratio order under cumulative sums. The resulting inequalities Ma≥La and N(b∧a)≤U(b∧a) iterate by positivity. Any positive entrance profile dominates a positive multiple of a, and the absolute pair minors are bounded above by a multiple of b∧a. Hence the gap after j full cycles from the two distinct initial profiles is O((U/L²)^j). To synchronize these cycles start with a rise before a cycle beginning with a fall (or reflect all comparisons). Each additional comparison translates to one chronological letter by asking whether it reverses the current sign.

For m=60, k=9 the exact comparison L²>3^k U passes. Thus the inverse gap grows faster than 3 per letter in the exponential rate, also at this width. Run python3 -B chainbound.py for the exact Boolean results and approximate bases. The k=10 test also passes for m=60. At m=59 none of k=8,9,10 passes this particular test.

**TWO-173.** The initial search in chainrate.py used only the first and last coordinates for a minor ratio and a total-mass quotient after twelve iterations. It reports the largest estimated inverse-gap base among k=3 through 20 for sixteen m values (chainrate.txt). At m=40 the estimate was 2.90044 versus the all-turn base 2.99850. At m=60 it reached 3.00299. This guided the exact test. The first line of chainbound.txt also records the first m through 199 passing T²/H>3^k+3 for each k from 6 through 14. These searches do not classify all possible switching patterns.

## TWO-174. Four trits versus five

For grouped trits the change of spacing law now has an exact location. At D=9,27,81 (two, three and four trits) the minimum forecast gap through n letters is Θ(ρ^n), with

    ρ = 1/(1+2 cos(π/D)).

At D=243 and **every larger power of three**, TWO-171 gives families with exponentially smaller gaps. Indeed the upper bound there applies through every depth by rounding the number of cycles down and allowing a fixed initial or final letter. Thus the inverse-gap growth rate in the sense of a lower limit of nth roots is strictly greater than three. At D=3 the one-coordinate odd register is degenerate. TWO-180 below resolves the remaining odd widths.

The missing piece was D=81. The earlier search of TWO-123 stopped after exceeding its active queue cap. The new argument gives a finite certificate with 23,190 states. It uses a comparison with **any** previously retained word. This replaces the restriction to a suffix of the current word in TWO-122.

### TWO-175. Finite-state comparison of normalized distances

Keep the modal coordinate Z, positive row f and pair row H of TWO-121–122. For matrix word W write a_W=f W and G_W=ρ^(−|W|) H |∧² W|, with entrywise absolute values on the induced matrix of minors. Consistent minor signs make this update multiplicative under concatenation. For any distinct ordered pair of positive profiles u,v,

    ρ^(−|W|) |Z(Wu)−Z(Wv)| = G_W |u∧v| / [(a_W u)(a_W v)].

Multiplying a_W by a positive constant and G_W by its square preserves this formula. Whenever for two words W,V the stored rows satisfy

    G_W > [max_i (a_W)_i/(a_V)_i]² G_V

componentwise, the normalized distance at W dominates the one at V on every such pair. This comparison survives any common extension on the right since that extension preserves or reverses the order. In particular the two representative word lengths may differ.

Start at the empty word. For each state and each new letter on the right, either retain the extended word or redirect to a state with the displayed inequality. At the root the A edge is an exact equality back to the root by the eigenvalue identity. Every path of length l now lower-bounds its true normalized distance by that of the representative reached, by induction substituting the remaining product into the compared pair. Since the state set is finite and all f and H rows remain strictly positive, there is a common strictly positive lower factor relative to the empty state. Consequently unnormalized distances retain at least a constant times ρ^l, exactly the estimate used to complete TWO-122. Its proof using the latest differing letter and the top gaps now applies unchanged at D=81. The all-A upper bound is unchanged as well.

### TWO-176. Replay of every redirect

Run the following in the peer folder, using Python 3 and NumPy (tested with 1.26.4) on binary64 with gradual underflow and round-to-nearest.

    python3 -B replay81.py

The input edges.txt holds 46,379 integers. State numbers start at zero in breadth-first order. Visit B then A for each state, omitting the root A. A −1 creates the next state. Every other entry names an earlier state. The verifier checks numbering and that every created state has exactly its required transitions. No floating search decisions need to be trusted. The output in replay81.txt is depth 114, 23,190 nodes and 23,190 verified strict redirects, in addition to the exact root loop. The smallest reported relative comparison slack is approximately 0.00000200729. That decimal is diagnostic. The sign tests use the enclosure endpoints.

For the initial f values use the sine recurrence of blockcone.py starting at 1 and 2 cos(π/81), reversing the list. This scales f by a common factor and H by its fourth power, changing the normalization of the distance equally for every state. SAMcalc native_pi, native_cos and TernaryBall give 100-trit bounds on the starting rows and 1/ρ. Exact rational comparisons check their containment in the initial binary intervals. Positive row updates use cumulative sums, with the pair update summing over u≤i<v≤j as in TWO-122. A also reverses the coordinates and the pair order. Every elementary sum, ratio and product involved in the bounds is rounded outward by one adjacent binary64 number, with a zero lower floor for nonnegative quantities. The common scale divisor is checked to be a bounded power of two, so its square is exact. The two triangular regions removed before the second sweep simply exclude terms outside the indicated sums. The comparison takes upper bounds on the proposed row ratios, their square and the target pair entries, and lower bounds on the proposed pair entries. A failure halts the run. Use Python without optimization flags so assertions execute.

The optional candidate generation uses C++17. Floating screening is separate from the interval verification. Reproduce the discovery count and generate an alternative edge file as follows.

    g++ -std=c++17 -O3 antichain.cpp -o antichain
    ./antichain
    g++ -std=c++17 -O3 edgegen.cpp -o edgegen
    ./edgegen > candidate.txt
    python3 -B -c "from replay81 import verify; verify(path='candidate.txt')"

The retained run used g++ -O3 with the default language mode. antichain.txt lists depth, number added, total retained, cumulative candidate comparisons and last word. The screen used 318,960,824 comparisons. The certificate checks only the successful redirects. Different floating screens may select other candidates. The live menu has no corresponding search over dual minor-row domination, so the search and binary interval replay are additional instruments.

## TWO-177. Linear storage per certificate state

A pair table with m(m−1)/2 entries can be replaced by m−1 numbers, with positive updates throughout. This matters because closure close to the transition requires many more states. Use a row a and the adjacent slopes

    d_i=G_(i,i+1)/(a_i a_(i+1)).

Then G_ij=a_i a_j Σ_{i≤t<j}d_t. Indeed the pair row comes from minors of two rows, the modal denominator and numerator transported together. The normalized numerator-to-denominator ratio is monotone at each step so differences telescope after taking magnitudes. Common positive scaling and the factor ρ^(−length) do not change this identity.

For B let S_i be the prefix sum of a through i. The new a equals S, and

    d′_i = ρ⁻¹ a_(i+1) [Σ_{t≤i} S_t d_t] / (S_i S_(i+1)).

This follows by averaging the old ratio over two neighboring prefixes and expanding the difference into successive increments. A applies the same rule and reverses both lists. Rescaling a alone leaves the represented normalized distance unchanged because G is reconstructed with two factors of a. This reduces state generation to linear arithmetic and storage per state. Checking one proposed redirect still uses up to quadratic arithmetic.

There is another saving. The entering profiles are decreasing even after any common continuation. Thus in TWO-175 one can bound the denominator ratio by the maximum **prefix sum ratio** of the two a rows. Every decreasing nonnegative vector is a nonnegative combination of initial-segment indicators. Keep the full minor comparison unchanged.

**TWO-178.** The preliminary search preedge.cpp used the prefix bound with full tables. At m=40 its candidate tree used 16,276 states (pre40.txt). At m=59 it hit the 50,000 state cutoff at depth 79 with an incomplete graph (pre59.txt). These are exploratory screens. The compressed generator slim.cpp also filters possible targets by checking necessary inequalities on the three corner pairs with denominator ratios at the first and last prefixes. It used 1,187,728 calls to the full comparison at m=59 (slim59.log), reaching closure at depth 215 with 169,985 nodes. Only a verified graph supplies the certificate.

### TWO-179. Independent outward replay of the compressed representation

The Python checker slimverify.py imports the SAMcalc initialization and adjacent binary rounding helpers from replay81.py. Starting values are the same f and adjacent differences of f². The 100-trit bounds on 1/ρ are computed before stepping. All binary interval operations have the same assumptions as TWO-176. A prefix sum of up to 60 positive numbers between 10^(−270) and 10^270 uses a common outward relative margin 2^(−45) followed by adjacent rounding. Even 60 successive errors of size 2^(−52) per addition give a compounded relative error below this margin. Intermediate sums are normal and bounded. All other arithmetic that affects enclosure uses explicit adjacent rounding after each operation or exact binary scaling. For every candidate redirect, the verifier reconstructs each row of the minor triangle using fresh positive prefix sums of the corresponding slope suffix, avoiding subtraction. The proof uses no property of the floating candidate screen beyond the retained transition integers.

Run python3 -B slimverify.py 59 slim59.txt. Expected output in slimcheck59.txt is 59 215 169985 verified. To regenerate that candidate use g++ -O3 -DWIDTH=59 slim.cpp -o slim59 followed by ./slim59 > candidate59.txt 2> candidate59.log. Use the same verifier on candidate59.txt. Retain assertion checks.

## TWO-180. Exact transition for every odd width

The gap question now has a sharp dividing line, including the odd alphabets between powers of three. Let δ_n(D) be the least absolute distance between forecasts of different odd-register words of lengths at most n, seed included. For each fixed odd D≥5,

* **5≤D≤119.** δ_n(D)=Θ_D((1+2cos(π/D))^(−n)). The all-turn pair gives the right exponential rate.
* **D≥121.** There exists b_D>3 such that δ_n(D)=O_D(b_D^(−n)). All turns give a strictly slower decay.

The second part is TWO-171–172. For the first use the argument in TWO-175 with the compressed certificates in TWO-177–179. These cover m=2 through 59 without gaps, totaling 1,311,038 states and as many strict redirects. The initial A loop at each width is exact. Combining the finite lower comparison factors with TWO-119 and the modal argument of TWO-121 completes the first part.

The 58 retained results are in low.txt (m=2..51), mid.txt (52..55), high.txt (56..58) and slimcheck59.txt. Each row gives half-width, maximum transition depth, number of states and verification status. At m≤58 the file widths/m40.edges illustrates the naming convention, with 40 replaced by the desired half-width. Its companions are widths/m40.log and widths/m40.result. For example run

    python3 -B slimverify.py 40 widths/m40.edges

For a full replay of the existing graphs run

    for m in $(seq 2 58); do python3 -B slimverify.py "$m" "widths/m$m.edges" || exit 1; done
    python3 -B slimverify.py 59 slim59.txt

For fresh candidate generation in a working copy, widths.sh takes a first and last half-width and a binary name suffix. The run used bash widths.sh 2 51 low, bash widths.sh 52 55 mid and bash widths.sh 56 58 high, each with standard output saved in its corresponding text file. The script regenerates the named graph and result files. The m=59 generation is described in TWO-179.

## TWO-181. Every fixed width has a single computable precision rate

For each m≥2 and D=2m+1 there is a number β_m such that

    δ_n(D)=Θ_m(β_m^(−n)).

Consequently the worst-case absolute precision needed is n log₃ β_m+O_m(1) trits. TWO-180 gives β_m=1+2cos(π/D) up to m=59 and β_m>3 thereafter. The numbers β_m tend to 4. Indeed TWO-165 gives limsup at most 4, while TWO-168 at each fixed k gives liminf at least [binomial(2k,k)(1−2^(1−k))²]^(1/k) by letting m grow. Let k grow last.

Here is an algorithm that brackets β_m even above the transition. Its direct implementation is exponential in the requested block length. It also explains why periodic experiments are sufficient to approximate this rate arbitrarily closely.

For a product W of unscaled A=BJ and B, let G(W) be its absolute second minor matrix. Write s₊,s₋ for the largest and smallest column sums of a nonnegative matrix. Define

    U(W)=s₊(W)²/s₋(G(W)),      L(W)=s₋(W)²/s₊(G(W)).

Let U_n and L_n be the separate maxima over n-letter words. Both denominators are positive by invertibility. Since G respects multiplication and column sums of a product lie between products of the corresponding extrema, U_n is submultiplicative and L_n supermultiplicative. We will obtain

    L_n^(1/n) ≤ β_m ≤ U_n^(1/n),      U_n/L_n ≤ m^(16K)

with explicit K depending only on m. Taking logs of the first two sequences before dividing by n gives a common limit by the elementary subadditive and superadditive lemmas. For example partition any long word length into multiples of a fixed length plus bounded remainder to see the upper limit for log U_n/n is at most every log U_k/k. The ratio bound then forces agreement. In particular both sequences are within fixed factors of β_m^n.

### TWO-182. Why long continuation runs can be excluded

Choose K to be the first integer k≥3m satisfying

    2^(k+5) > D⁶ binomial(k+m−2,m−1)².

It exists by exponential growth and the inequality persists since the binomial increases by a factor (k+m−1)/k<4/3. No word maximizing U_n contains K consecutive Bs. To see this, replace a run B^k with one B. The scalar matrix decreases entrywise by at most the factor binomial(k+m−2,m−1), by the power formula. The minor matrix also decreases weakly entrywise since G(B)≥I. Thus the possible loss in U is at most the square of that binomial.

Restore length by multiplying on the left by A^(k−1). For any positive length t and product V,

    U(A^t V) ≥ (2/D)^6 · 2^t U(V).

Indeed, take the left eigenrows f,H of TWO-121 with f_i=cos((i−1/2)π/D). Each f_i lies in [2/D,1] since the minimum is sin(π/D). Each H_ij lies in [(2/D)^4,1] since f_i²−f_j²=sin((i+j−1)π/D)sin((j−i)π/D). The positive eigenvalues on these rows for A and G(A) are λ and ρλ² respectively by the two modes. Weighting the scalar column with maximal sum gives at least (2/D) λ^t times its old sum. Weighting the minor column with minimal sum gives an upper bound (D/2)^4 (ρλ²)^t times its old sum on its new unweighted total. Finally 1/ρ>2. The resulting gain strictly exceeds the possible loss for k≥K, a contradiction.

Every segment of length 4K of a maximizing product therefore contains at least four As. The segment matrix and its absolute minor matrix are both strictly positive, since B and G(B) dominate identity and A⁴ and G(A)⁴ are positive by TWO-129 (for m=2 the minor matrix is scalar). Each entry is at least one. Column sums of length 4K products are at most m^(4K) on the original space and m^(8K) on the minor space by one-step bounds. Consider the rightmost such segment. Its columns are componentwise comparable within the respective factors, and all further multiplication on the left preserves those comparisons. For shorter products directly use positivity of each integer column sum. Hence for a maximizer W,

    U_n/L_n ≤ U(W)/L(W) ≤ m^(16K).

The cutoff is deliberately coarse. It supplies a convergence guarantee even if small computations have wide brackets.

### TWO-183. Returning from matrix bounds to forecasts

For ordered positive profiles define d(u,v) as the sum of absolute pair minors divided by the product of the two masses. The forecast gap lies between (2/D)d and (2(m−1)/D)d by the integer index weights. Column sums give

    d(u,v)/U(W) ≤ d(Wu,Wv) ≤ d(u,v)/L(W).

Take the seed and the one-letter A profile, then apply a word attaining L_(n−1). This gives the required upper bound for δ_n. For the lower bound remove the common chronological suffix of length l. The remaining two prefixes have a gap at least c_m/(n−l+1) by TWO-119, including the seed as a possible prefix. Use U_l to restore the suffix. Since β_m>1 by the all-turn construction, β_m^(n−l)/(n−l+1) has a positive lower bound. This gives the other half of TWO-181.

Repeating any length-n maximizer of L_n gives inverse-gap growth at least L_n^(1/n) per letter along complete cycles by the same inequality. Thus periodic schedules approach β_m arbitrarily closely. Whether some finite cycle attains β_m for every m above 59 is an open question here.

Run python3 -B colrate.py. It uses SAMcalc _matvec on the two transposed transfer spaces with a reversal permutation, starting at all ones. It maximizes exact rational bounds independently and displays the two words in matrix order and approximate nth roots at depths 4,8,12,16 for m=2,3,4,5 (colrate.txt). For m=2 at 16 the bounds before roots are 2550409 and 6677056. The printed cutoff K is 407 at m=40, 592 at m=59 and 602 at m=60.

### TWO-184. Eventual closure of the comparison search above the true rate

Try any scaling b>β_m in place of 1/ρ for the normalized pair rows of TWO-175. Allow a strict comparison even at the initial A (or use the weaker equality bound). For all sufficiently long words the empty state by itself is a valid redirect target. Indeed the smallest coordinate of b^n H G(W) is at least b^n min(H) s₋(G(W)), and the largest ratio of scalar row entries to the starting row is at most s₊(W) max(f)/min(f). The comparison follows from b^n/U_n tending to infinity. Thus a search which always considers the empty target closes in finite depth for any strict upper trial, using sufficiently accurate comparisons. This is an exact-arithmetic existence statement. Fixed precision or a fixed queue cap need not suffice. For b below β_m such closure is impossible by TWO-181. At the boundary, closure of the specific comparisons is a separate matter.

## TWO-185. The first width above the transition has an exact periodic optimizer

At D=121 the precise inverse-gap base is between 3.002985635104570 and 3.002985635104572. The maximizing periodic word is **seven Bs followed by two As**, up to cyclic shift and repetition. This is a claim against every binary program of arbitrary length. The lower comparison of TWO-172 alone did not decide optimality.

Use k=9 and P=B^(k−2) A²=B^(k−1) Bᵀ. Let λ be the leading eigenvalue of P and μ that of G(P)=|∧²P|. The exact answer is

    β₆₀ = (λ²/μ)^(1/k).

P is positive, and G(P)² is positive since G(P) dominates G(A)². Take positive left Perron rows a and H on these two spaces. The row H is a limit of scaled minors of two rows including the first row used to obtain a, as made explicit below. The distance functional on ordered pairs is

    H |u∧v| / [(a u)(a v)].

It differs from forecast distance by factors bounded above and below uniformly for fixed m since all row entries and all upper-pair forecast weights are positive. Under P this functional scales **exactly** by μ/λ². Consequently this cycle attains the indicated rate. Matrix-order reversal merely rotates the repeating two-run pattern.

For the upper certificate use the TWO-175 graph with this new root and minor multiplier (λ²/μ)^(1/k) at each letter. The root loop now follows the k letters of P. Its last transition is an exact return because of the two eigenrow equations and the cancellation of their scales. Every other redirect satisfies strict comparison, using the decreasing-input prefix version of TWO-177. Hence arbitrary products respect the same lower gap bound as the cycle, up to a fixed multiplicative factor. As before, to compare two programs strip the common suffix and use TWO-119 on the two remaining prefixes.

### TWO-186. How the cycle row is certified without a floating eigensolver

Run python3 -B cycleroot.py. Starting from a=ones and b=(1,2,...,m), multiply each row on the right by P repeatedly using exact cumulative sums. The row h of ordered minors a_i b_j−a_j b_i propagates by G(P) because each cycle has an even number of reversals. The normalized limits are the two Perron rows by positivity of the squares. Their adjacency representation is the limit of the telescoping identity of TWO-177. No subtraction of nearly equal floating coordinates is needed.

The stopping test compares one more full period to the present rows. Write ε=10^(−25)m^(−4k). For the scalar row all ratios of new entry to old, divided by the first such ratio R, must differ from one by at most ε. Impose the same test on adjacent minors relative to their first ratio S. These are integer cross comparisons. For all minors the ratios relative to S then lie within 10ε of one. Indeed each ratio of adjacent slopes changes by S/R² times a factor between (1−ε)/(1+ε)² and (1+ε)/(1−ε)². Add positive slopes and multiply by the endpoint scalar factors to obtain the assertion. By positive eigenvector comparison λ/R and μ/S have those same respective bounds.

Here is a direct row error bound. For either matrix M=P or G(P), entries of M² are between 1 and m^(4k). The two-step ratios of the current positive row v are within relative 30ε of the squared reference ratio by positive summation. Normalize the true positive eigenrow w so max w_i/v_i=1. Each ratio (w M²)_j/(v M²)_j is an average of w_i/v_i with common weights of at least m^(−4k) v_i/Σv. Consequently the spread (maximum minus minimum) of these averages is at most (1−m^(−4k)) times the old spread. They differ from the old ratios by at most 100ε because the eigenvalue squared and the two-step ratios are within relative 30ε of the same reference. Therefore the old spread is at most 200ε m^(4k)=2·10^(−23).

This leaves room for a multiplicative enclosure factor 1+10^(−18) in both directions for the normalized scalar row, the adjacent slopes normalized at their first entry and the quantity λ²/μ about R²/S. The code checks each final binary endpoint against the rational bounds, including raising candidate root endpoints to the kth power. See cycleroot.txt. The root procedure uses Python arbitrary integers because the iteration requires exact rows and adjacent residuals of two different compound matrices.

### TWO-187. Cycle graph replay

Run python3 -B cycleverify.py 60 9 cyc60.edges. It checks 33,691 states at maximum depth 175 (cyc60.result). This time both letters are stored for every state, B first. The verifier tracks the specified root path and requires newly created nodes along it and the exact return to state zero. The remaining 33,691 redirects have strict interval comparisons. All input checks of TWO-179 apply with the prefix margin increased to 2^(−44) for up to 128 summands. The generated candidates in cycle.cpp use floating row iteration only to propose this finite graph. Generate a fresh candidate separately with

    g++ -O3 -DWIDTH=60 cycle.cpp -o cycle60
    ./cycle60 9 > alternate60.edges 2> alternate60.log

The candidate generator was adapted from slim.cpp with periodgen.py. cyc60.log gives the search counts. The arithmetic replay is independent of the generation order except for the explicit graph format.

## TWO-188. The actual five-trit optimum

For D=243, the first grouped width to escape the all-turn regime, the optimal repeating word has **twelve continuations and two turns**. The inverse-gap base is

    β₁₂₁=(λ²/μ)^(1/14) ∈ (3.194382814526233, 3.194382814526236)

for the same eigenvalue construction with m=121, k=14. Run python3 -B cycleverify.py 121 14 cyc121.edges. The interval replay covers 237,979 states, depth 332 (cyc121.result). The initial enclosures again require 60 period iterations. The proof is exactly the cycle comparison of TWO-185–187. Generate an alternative candidate by replacing the compile width with 121 and the period argument with 14, using a separate output name. The retained screen is cyc121.log. Grouping five trits therefore changes both the rate and the shape of the histories attaining it.

## TWO-189. What an optimal long history must look like

For each odd 5≤D≤119 take the one-letter pattern A. At D=121 take B⁷AA and at D=243 take B¹²AA. Let k denote its primitive length and call a length-(k+1) window bad if it never appears in infinite repetition of the pattern. For any growing sequence of products W of lengths n, the inverse contraction of forecast distance of ordered distinct positive profiles has nth root tending to β_m **if and only if** the number of bad windows is o(n). Here the profiles may vary with n. In particular the only optimizing periodic schedules are rotations and repetitions of the indicated pattern. The statement concerns common products applied to two profiles. Program letters are counted in matrix order, which gives the same bad-window count as chronological order for these particular cycles since reversal is a rotation.

To see necessity, each strict redirect gains a factor at least 1+η for some η>0 by the finitely many strict componentwise comparisons. After q strict redirects the normalized output distance divided by the input distance is bounded below by a positive constant times (1+η)^q. Thus q=o(n) is necessary. Between strict redirects, the graph is a finite rooted tree with one exact return along the root cycle. Every such segment consists of at most two pieces of bounded length and complete copies of the cycle. Therefore bad windows occur only within bounded distance of a redirect or an endpoint.

Conversely the k rotations are distinct, so any segment with no bad windows follows one phase of the cycle, except for segments shorter than k where no restriction is needed. Cut at each bad window start, setting its first letter aside. This leaves at most one more clean segment than the number of bad windows. Each clean segment is a string of complete aligned cycles with fewer than 2k extra letters. Each extra letter costs at most a fixed factor in either direction by positive column-sum comparisons, and each cycle has the exact normalized distance identity. Thus o(n) bad windows give only exp(o(n)) distortion beyond β_m^(−n). A periodic word outside the cycle necessarily has positive bad-window density. This establishes the uniqueness assertion without searching over possible periods.

## TWO-190. A binomial spectrum for the new optimizer family

The next question after finding periods 9 and 14 is how the period should scale. For a fixed half-width m consider **constant chain periods** of k samples, k≥2, giving P=B^(k−2)A²=B^(k−1)Bᵀ. Every characteristic coefficient has a simple count. Put

    T_r = binomial(m+(k−1)r,kr),     0≤r≤m.
    det(XI−P) = Σ_{r=0}^m (−1)^r T_r X^(m−r).

In particular the two counts T,H of TWO-171 appear as T₁,T₂. To derive it let S be the upper shift so B=(I−S)⁻¹. From Bᵀ=11ᵀ+I−B obtain

    P=u1ᵀ−N,      u=B^(k−1)1,      N=B^k S.

N is strictly upper triangular. Expand the determinant of the rank-one update to XI+N as X^m times 1−1ᵀ(XI+N)⁻¹u. Its finite inverse series gives coefficient magnitude 1ᵀB^(kr−1) S^(r−1)1, which sums to T_r by the binomial power formula. This also counts r ascending chains with every intervening link strictly ascending, by removing those r−1 strict steps.

Run python3 -B chainpoly.py. Starting at the first basis vector, SAMcalc transfer_recurrence returned full order m for every m=2..20, k=2..10. All 171 weight lists matched the binomial formula (chainpoly.txt). The general determinant derivation does not require the starting-vector check.

### TWO-191. An exponentially accurate two-coefficient estimate

Write b(m,k)=(λ²/μ)^(1/k) as in TWO-185 for the inverse contraction base of this repeated cycle. Put T=T₁, H=T₂, z=H/T², g=T T₃/H² (T₃=0 if m=2). Whenever z<1/100 and g<1/4,

    T²/H − 3 ≤ b(m,k)^k ≤ (T²/H)/(1−2g).

For the lower bound use the two-chain counting proof of TWO-171. For m≥3 and all k≥2 one may use entrance weight one instead of a seed and count all chains. Starting at S₁=T, the scalar counts satisfy the same recurrence and give λ≥T(1−3z/2), because the counts are total masses of repeated cycles up to fixed positive endpoint factors. Likewise the pair count with unit weights at both ends is at most T² H^(j−1) by the forced strict links, giving μ≤H. To see the endpoint correspondence explicitly, the j-chain product in unfolded coordinates is P^(j−1) B^(k−1) up to reflection. The fixed end factor and its absolute compound have positive row sums, so total growth gives the two Perron rates. The same reasoning applies at m=2.

For the upper estimate first note T_(r+1)/T_r decreases with r, by the product

    [(m−r)/(kr+k)] ∏_{i=1}^{k−1} [m+(k−1)r+i]/[kr+i].

Each factor decreases. At X=(1−2g)H/T, divide the characteristic polynomial by H X^(m−2). The terms starting at T₂ form an alternating series of decreasing magnitudes since the first ratio is g/(1−2g)<1. The value is at least

    X²/H + 2g − g/(1−2g) > 0.

At X=T/2 the polynomial divided by X^m is at most −1+4z<0 by the same alternating bound. Hence it has one positive root above T/2 and another between the two test points. Also λ≤T by ignoring the links between sorted chains. The spectral radius μ of the second compound is at least λ times the second positive root since P is positive and the wedge of two independent eigenvectors carries their product eigenvalue. This gives the upper bound.

The final four rows in chainpoly.txt give z, g and the looser diagnostic brackets using 2 in place of 1/(1−2g) before the kth root. In particular at m=1093, k=49 the two small parameters are about 2.95·10^(−28) and 5.87·10^(−11).

### TWO-192. The preferred length grows like a square root times a logarithmic factor

As m grows, let k_m be any best constant chain period. With natural logarithms,

    k_m ∼ (1/2)√(m log m),
    log max_k b(m,k) = log 4 − (1+o(1))√(log m/m).

This gives a quantitative lower bound on β_m for arbitrary switching. Attainment by this family at m=60,121 follows from the independent certificates. The asymptotic maximization here is within the stated family.

Here are details that control the maximizing range. At fixed m the estimate λ≤T and μ≥1 (the absolute compound has determinant of magnitude one) give b≤T^(2/k)→1 as k→∞. Thus the maximum exists. For k→∞ with k=O(m), z and g go to zero exponentially in k. Indeed each is a quotient of successive ratios T_(r+1)/T_r with r=1 or 2 against r−1. For i in the upper half of the product indices, the ith factor divided by its predecessor is

    1−(km+i)/[(kr+i)(m+(k−1)(r−1)+i)],

bounded away from one whenever m≥c k for a fixed c>0. All other such quotients are at most one. Thus TWO-191 applies and the log base differs from log(T²/H)/k by O((z+g)/k).

For k→∞, k=o(m), the product of TWO-171 and Stirling's formula give

    log 4 − log b(m,k)
      = log(π k)/(2k) + k/m + O(1/k² + 1/m + k²/m²).

Indeed the log of the product excluding the central binomial factor is −k(k−1)/m+O(k/m+k³/m²), by expansion of the k logarithms and the outer factor. Taking k near √(m log m)/2 gives a base tending to four.

No bounded k can attain that limit. For k=2 the cycle is all A, with base tending to three. For fixed k≥3, z→1/binomial(2k,k)≤1/20 and g→binomial(2k,k)/binomial(3k,k)<1/4. For the latter use 20/84 at three and the product bound (2/3)^k from four on. The **upper** argument in TWO-191 uses only z<1/4 and g<1/4. Hence the limiting upper bound for the kth power is at most twice binomial(2k,k), strictly below 4^k. If k/m→∞, the binomial bound T≤[e(m+k−1)/(m−1)]^(m−1) gives b→1. If k/m stays bounded above and away from zero, the product in TWO-171 contains k factors bounded strictly below one uniformly, and its outer factor stays bounded. Thus a maximizing sequence must have k→∞ and k=o(m).

Finally the expansion on that range is asymptotic to the sum of its two positive main terms. The trial bound forces k=O(√(m log m)) from the second term and k=Ω(√(m log m)) from the first (log k/k eventually decreases). On setting k=t√(m log m), the normalized loss tends uniformly on compact positive t ranges to t+1/(4t), uniquely minimized at t=1/2. This gives both claims.

## TWO-193. Changing long chain lengths costs precision

Can one outperform the best constant period by switching between two nearby lengths? **There are absolute thresholds K₀ and m₀ such that, for m≥m₀, any nonconstant periodic list of rising chain lengths k_i≥K₀ separated by one fall each has strictly smaller inverse contraction base than the best constant chain.** There is no restriction on the period of the list or the relative size of its entries. This is an asymptotic result. The proof does not specify a practical K₀.

These are products of P_k=B^(k−1)Bᵀ with one turn at each end of a rising chain. All lengths refer to samples as in TWO-166. The argument first proves a stronger comparison for K₀≤k_i≤40m. Write λ_mix, μ_mix for the leading eigenvalues of one period product and its absolute compound. Then for a nonconstant list in this range,

    λ_mix²/μ_mix < ∏ b(m,k_i)^(k_i).

Thus even a very low density of switches has a strict cost per period. The issue is to compare at the switches only. An approximation with a small error on every chain could miss a single switch between long constant stretches.

### TWO-194. Cyclic counts and a local probability estimate

Repeat the list R times around a circle. The scalar trace counts weakly increasing chains followed by the indicated weak falls including the closing one, by multiplying the comparison matrices with the first and last index identified. For the compound trace, at each sample keep two ordered ranks called low and high. The exterior minors are indicators. At a rise from sample s to t they impose

    low_s ≤ low_t < high_s ≤ high_t,

and at a fall the same with s,t exchanged. All traces used below have exponential growth given by their Perron eigenvalues as R→∞ because the scalar factors are positive and products of two compound factors are positive by TWO-129. The same is true for a single chain period upon taking its powers.

The scalar count is ∏ T(k_i) times the probability of accepting all falls for independent uniform sorted chains, T(a)=binomial(m+a−1,a). For the pair count take independent variables Z_i, each a sorted list composed of the low chain i followed by the high chain i+1, with a strict step at the join. For lengths a,b the number of choices is

    H(a+b)=binomial(m+a+b−2,a+b).

We will sometimes restrict Z_i further. The leftover conditions are nearest-neighbor events. Between Z_(i−1) and Z_i impose the rise interlacings of chain i, the low fall into chain i, and the high fall out of chain i. The central strict inequalities at the falls already hold inside Z_i. This describes the full count when no further restrictions are used, and a lower bound otherwise.

Here are two elementary estimates for these independent variables.

* A uniform weak sorted list of length l on M levels, with l≤C M for fixed C, stays within any fixed positive tolerance of the linear rank profile j/l after dividing its entries by M, except with probability O(exp(−c l)). Add j−1 to entry j to get a uniform subset of l places among M+l−1. At a fixed fraction of the places its count has an exponential deviation bound at scale l. Indeed for a sample without replacement from any zero-one population of mean p, expand the product of 1+(exp(t)−1)X_j for t>0. The expectation of each product of d indicators is at most p^d by successive drawing. Hence the moment bound is at most (1−p+p exp(t))^l. Exponential Markov with sufficiently small fixed t gives the upper deviation estimate, and complementing gives the lower. A fixed fine mesh of fractions and monotonicity yield uniform empirical and hence ordered-position error. Undoing the shift multiplies the tolerance by at most 1+C, up to rounding. A single forced strict step works the same way by first removing it and then adding one above the split.
* Suppose a cycle of independent variables has one failure event per neighboring pair, each with probability p_i≤1/10. Conditional on avoiding **any subset** of the other failures, failure i has probability at most 2p_i. Induct on subset size. Remove at most two incident events from the conditioning. The rest are independent of failure i. Reinstating the removed events costs a factor at most (1−2/10)^(−2)<2 by induction. The base case is immediate. Thus imposing any group of previously omitted acceptance tests costs at most 4Σp_i in negative log probability over that group. We use circles with enough repetitions that distinct neighbors are well defined.

### TWO-195. The gain at each unequal join

For a≤2b and b≤2a keep the entire H(a+b) choices. Write J(a,b) for the number retained. Relative to the constant-length comparison, log J(a,b) gains at least

    c (a−b)²/(a+b)

over [log H(2a)+log H(2b)]/2, with an absolute c>0 for large m and a,b≤40m. Indeed the successive log increments of H(s) are log((m+s−1)/(s+1)). The negative derivative of this increment as a function of s is (m−2)/[(m+s−1)(s+1)], bounded below by a positive constant divided by a+b over the interval between 2a and 2b. Summing differences on the two equal-length halves gives the claim.

For a>2b require the entire low chain to be in the first floor(0.55m) levels and the high chain above them. For b>2a use the reflected allocation giving the longer chain the larger level set. Even with this restriction the gain is at least c′(a+b) for all large minimum lengths. To see this, let T_l(M)=binomial(M+l−1,l), h=ceil(m/2). Then H(2l)≤(2l+1)T_l(h)² by splitting a weak list on 2h levels into its two halves and using log concavity in the length to bound each summand. Compared with T_a(h)T_b(h), a half split on m levels loses a factor at most 1+3·40 from the single missing level. Moving one level at a time toward the 55 percent allocation multiplies the count by

    (1+a/u)/(1+b/(m−u−1))

when the low side had u levels. For the indicated u the log ratio is at least a positive constant times a/m because the difference between the two added fractions is bounded below by a constant times a/m since b<a/2, and both fractions are bounded. There are order m transfers. This pays the O(log(a+b)) loss from the factors 2l+1. The reflected case is identical.

In particular every unequal join gains at least c″/min(a,b) in log count, and equal joins gain zero. Also, in every retained paired variable the low and high profiles are exponentially likely to follow two linear ramps on [0,τ] and [τ,1], respectively, after scaling by m, with τ between 1/3 and 2/3 up to rounding. In the comparable case τ=a/(a+b) by the sorted-subset estimate. In the other case this follows from the forced allocation and independent lists on the two ranges. For any fixed small tolerance the exceptional probability is O(exp(−c min(a,b))). Constants here and below may decrease between estimates.

### TWO-196. Why the gain survives all other constraints

When two neighboring variables follow their ramps within, say, 1/40, all the remaining tests between them pass for large minimum length. In a given chain the high ramp is above the low one by at least 1/3 at **every** common fractional index by linear interpolation of the endpoint gaps. Advancing one index costs at most 1/k_i. The low endpoint of the preceding chain reaches at least 1/3 while the new low chain starts near zero. The high chain ends near one while the following high starts at or below 2/3, up to the stated tolerance and rounding. Scalar chains similarly follow full ramps. Thus every failure between neighboring variables costs at most C exp(−c l) in probability, where l is the smallest of the involved lengths. Increase K₀ so this is below 1/10.

Compare with independent constant-length circles containing the same total multiplicity of each length. In the scalar count drop all tests at unequal joins. Regroup the remaining constant stretches by length, closing into one large circle per length. One can preserve the original links inside each stretch. The new tests added have log cost bounded by the local probability estimate, so the mixed scalar log count exceeds the sum of pure log counts by at most a sum of exponentially small errors per switch.

For the pair count omit every test incident to an unequal Z_i. The remaining edges see only pure variables. Replace each isolated unequal Z_i by a pure variable of lengths k_i,k_i and regroup the stretches into constant circles as above. The acceptance probability before adding the missing tests is at least the pure acceptance probability, since the omitted tests are the only ones involving the replaced variables or crossing a stretch boundary. Restoring the mixed tests costs at most the local error bound on the omitted edges. Each such error involves the minimum of at most three consecutive lengths around a switch. This minimum occurs at one of the incident unequal joins, possibly by following one equality to the next position. Each join is charged a bounded number of times.

Consequently, with l_i=min(k_i,k_(i+1)), the mixed log inverse contraction for the period differs from the pure benchmark by **at most**

    Σ_{unequal joins i} [C exp(−c l_i) − c″/l_i].

Here one divides the cyclic trace estimates by R and takes R→∞. Choose K₀ sufficiently large. Every summand is strictly negative, establishing the bounded-length part of TWO-193.

Finally if any k>40m, shorten it to 20m. Keep the other lengths, making this change at each excessively long chain. The scalar matrix before shortening is entrywise at most binomial(k+m−2,m−1) times the shortened matrix by comparing B powers before the common A². The absolute compound before shortening dominates the new compound. Thus the log inverse contraction before shortening is at most the shortened value plus twice the log binomial per shortened chain. This penalty is strictly below (k−20m)log 2 for m large. At k=40m use binomial(41m−2,m−1)≤[e(41m−2)/(m−1)]^(m−1), and for larger k the successive squared ratio is below two. Since the best pure base exceeds two, the deleted length more than pays this penalty. Apply the bounded-length conclusion to the shortened list, allowing equality if it is constant. This completes TWO-193.

### TWO-197. Finite mixed examples

Run python3 -B mixcheck.py. For m=60,121,200 it tests seven mixed periods each. It bounds the per-period ratio of mixed inverse contraction to the product of pure inverse contractions. Starting with ones and the index vector, iterate the pattern nine times and compare one further full period. If scalar growth ratios lie in [r,t] and adjacent minor ratios in [s,u], all minor ratios lie in [s r²/t²,u t²/r²] by the telescope of TWO-177. Positive matrix comparison gives the reported bounds. All 21 upper bounds lie below one by exact rational arithmetic. For m=121, (14,15) has ratio about 0.973484 while (5,20) gives about 0.0005963 (mixcheck.txt). These examples are individual measurements independent of the unspecified asymptotic thresholds.

## TWO-198. Short signatures gain a uniform margin over halves

This estimate handles a block with no long monotone run, even when the block itself is arbitrarily long. Work first on an open path of n samples and any specified directions with each monotone run of at most K edges. Denote by V the volume of continuous single paths on [0,1] satisfying the comparisons. Use weak inequalities in finite width. For all large K and m sufficiently large depending on K, the finite pair count divided by the square of the single count is at least

    4^(−n) exp(c n/K)

for an absolute c>0. Here the pair count requires ordered low and high ranks at every vertex and the interlacings of TWO-194. The same estimate applies around a circle having both directions and bounded runs. The following proof includes open endpoints for later use.

Start with two independent uniform points X,Y in the single-path order region. Three elementary properties are useful.

1. The coordinates summed over vertices have uniform expected histogram, since the order event selects permutations of the ranks without changing the sorted values. Thus Σ_i Pr(X_i>1−t)=nt.
2. For any vertex i the probability X_i>1−t is at most (2K+1)t. Shrink every coordinate below i in the order, including i itself, by factor 1−t. This injects the whole region into X_i≤1−t with volume factor at least (1−t)^(2K+1), since predecessors are reached along at most two monotone runs. Reversing the argument gives the lower-tail bound.
3. Events decreasing in all X and increasing in all Y are positively associated. Here is a justification for this application. Reflect the X coordinates. Approximate the two order regions on a finite grid with positive weight exp(−M Σ(u−v)₊) over directed inequalities u≤v. The log weight is supermodular since raising v makes any increment in u less costly. For positive log-supermodular weights, induction on the number of coordinates gives association. Conditional measures fixing the last coordinate inherit the property. As that coordinate increases the likelihood ratio on the remaining coordinates is increasing, so conditional expectations of increasing functions increase by the induction covariance inequality. Decomposing covariance into conditional covariance and covariance of conditional means establishes the step, starting from the one-variable inequality by independent copies. Let M tend to infinity and then refine the grid. The polyhedral boundaries here have volume zero. The same reasoning applies to finitely many events by multiplying their indicators successively.

Let ε=K^(−3), σ=c₀/K for a sufficiently small absolute c₀>0. Send X to the interval [4ε,1/2+σ] by increasing affine scaling, and Y to [1/2−σ,1−4ε]. Write a=1/2+σ−4ε. For each inequality i≤j in the signature impose the extra requirement that low j plus 2/m be below high i. Also impose the diagonal requirements i=j for all vertices. These events guarantee ordering and the required strict steps even after rounding ranks upward to multiples of 1/m. Failure of a test requires X_j>1−t and Y_i<t with t=(2σ+2/m)/a. By independence, the sum of failure probabilities is at most 3(2K+1)nt² by properties 1 and 2, since each coordinate appears as upper endpoint at most three times including its diagonal. No individual probability exceeds (2K+1)²t². For large K and m large enough, t≤6σ. Take for example c₀=10^(−4). By association the probability of all tests passing is at least the product of their probabilities, hence at least exp(−6(2K+1)nt²).

After rounding, each discrete pair has preimage volume at most m^(−2n) in the scaled coordinates. This gives at least

    m^(2n) V² a^(2n) exp(−6(2K+1)nt²)

pairs. Conversely the single discrete count is at most (m+K)^n V. Add to each rank the length of the longest directed path ending there, then jitter independently in an interval of length one immediately below that integer. This produces disjoint unit boxes satisfying all comparisons. Combining the estimates gives TWO-198 since 2 log(2a)=4σ+o(1/K), the probability loss is at most 648 K σ², and m may be arbitrarily large compared with K. The argument covers a single isolated vertex as well.

### TWO-199. Fitting an open short path to exterior peaks and valleys

At an adjoining peak reserve a pair of ranks in intervals of normalized width ε just above 1/2+δ and just below 1. More precisely use

    [1/2+δ,1/2+δ+ε] and [1−2ε,1−ε].

At a valley reflect and swap the two ranks (finite reflection i↦m+1−i). Use σ+3ε≤δ≤1/20, independently at the two ends. The number of choices for each tip is at least (εm/2)² for large m. A short path next to a peak must have its high neighbor above the low tip and at most the high tip, and its low neighbor at most the low tip. The only extra restriction with a substantial cost in the previous construction is the lower bound on the high neighbor. Raise the bottom of its interval from 1/2−σ to 1/2+δ+3ε. Apply the same affine contraction toward the upper endpoint to every successor of the neighbor within the short path, including itself. This keeps the order and only helps strict interlacings. For a valley lower the low neighbor and its predecessors by the reflected operation. Allowing a displacement of one rank in the reflection is harmless because 1/m<ε/10. When two requirements affect the same coordinate use the stronger contraction. The contraction parameter on the high side is then nondecreasing along the order, and on the low side nonincreasing. The transformations are fixed per coordinate and injective before rounding.

If l vertices are affected at one end, the additional loss in log pair count at that end is at most

    [2δ + O(δ²+σ+ε)] l.

Indeed this bounds −l log(1−(δ+σ+3ε)/a), and summing over endpoints also covers overlaps. These are absolute uniform constants. At a peak l is one if the first edge away from the peak continues downward inside the short segment. If the direction changes immediately, l is at most one plus the length of the next ascending run. The reflected rule holds at a valley. No factor is needed for an absent short segment. The construction uses only interior vertices of the short segment. The tip counts themselves are charged separately.

### TWO-200. An open cluster of long runs has an endpoint allowance

Take an open chain of rising runs linked by single falls, starting just after an exterior valley tip and ending just before a peak tip. The tips are excluded from its sample count. The lengths L_i now count the remaining samples in each rising run, including interior endpoints of single falls. Assume K/2−1≤L_i≤41m. A descending cluster is the rank reflection of this one. Let B_* = max_k b(m,k). For the open cluster the log of the pair count minus twice the log of the single count, plus (Σ L_i)log B_*, is at least

    −O(1) + Σ_ends [ (2δ−Cδ²) min(L,2K) − C log K ],

where L is that end's run length. Here δ is the corresponding tip parameter, K sufficiently large, m sufficiently large depending on K, and K^(−1)≤δ≤1/20 with δ tending to zero as K grows. Only small such δ will be used. The pair count enforces attachment to the specified tips, whereas the single count can ignore them.

To see this, use the same independent paired blocks as in TWO-194–196 for every internal join. At an open end one lane is free. The first high chain has no preceding low partner and the last low chain has no following high partner. At the peak end restrict the free low list to ranks from 1 through floor((1/2+δ−3ε)m). At the valley end use the reflected list. Cut off the top 4ε fraction of the high lane reaching the peak and the bottom 4ε fraction of the low lane reaching the valley, rounding inward. These additional cuts involve only the paired blocks adjoining the ends or, for a single run, the free lists themselves. For a comparable join one may shrink its entire available alphabet by these strips. For an unbalanced join shrink just the specified lanes. The log count loss is at most O(ε) times the affected lengths, since shortening any level range of size at least m/4 by O(εm) changes each rising product factor by relative O(ε). At a comparable join the affected sum is at most three times the end length. At an unbalanced join the linear join gain can also absorb the strip costs.

The independent-list concentration proof remains valid. The two free ramps start or end within O(ε) of the outermost ranks and use between 1/3 and 2/3 of the level range. With the same tolerance as TWO-196 the low first index is below the high valley tip and the high last index is above the low peak tip. The deterministic strips and free-list caps enforce all remaining inequalities at the tips. Reflecting shifts a normalized rank by at most 1/m beyond continuous reflection, within the strips. Thus the boundary failures are local with exponentially small probability. The local conditional argument also applies on paths: enumerate the free lists as the first and last independent variables. Each interior test uses two consecutive variables. Include each tip's extra ramp tests in its end event, combining both when there is one run.

For clarity the comparison with pure periods can be made by taking R independent copies of the whole open cluster. Delete tests incident to changed joins or either open end. In the pair count also delete the tests incident to the at most two strip-modified blocks. Leave every other pure test in place. The surviving path pieces occur in the corresponding constant circles with multiplicities R times the length histogram, since equal joins link neighboring occurrences of exactly the same length. For a precise indexing, variable i represents low chain i and high chain i+1. Replace the last free low variable by a pure block and discard the first free high variable after omitting their incident tests. Each remaining pure edge connects occurrence i−1 to i of the same length. Retain those adjacencies when joining the pieces into circles. The log cost estimate of TWO-196 then applies with O(1) additional affected tests per copy. Divide by R and pass to the limit. This accounts for the pure eigenvalue terms without a constant loss per interior run. Equal joins give no loss, and the strict gains on unequal joins pay the local errors as in TWO-196. The two free lists have to replace exactly half of log H(2L) each in this comparison.

For a free list of length L compare T_L(floor((1/2+δ−3ε)m)) with √H(2L). By the splitting inequality in TWO-195 the baseline T_L(ceil(m/2)) falls short in log by at most log(2L+1)/2. Each extra level u→u+1 earns log(1+L/u). For L≤2K these increments total at least (2δ−O(δ²+ε+K/m)) L by the elementary log bound. For L≥2K the total increases at slope at least c δ in L by differentiating these logarithms, since L≤41m. The strip loss O(εL) has much smaller slope. To cover the logarithmic term uniformly when δ≥1/K, use

    sup_{L≥2K} [log(2L+1)/2 − c δ (L−2K)/2] = O(log K).

This gives the asserted endpoint allowance after increasing the absolute constant. For a single run the two half costs together replace its full H(2L). All bounds apply with the same interpretation when the lower limit K/2−1 is rounded to integers.

## TWO-201. The large-width optimum is realized by a single chain length

For all sufficiently large m,

    β_m = max_{k≥2} b(m,k).

Every optimizing periodic comparison pattern consists of monotone chains of one best length joined by single opposite steps, up to a rotation or reflection. In particular TWO-192 gives the unrestricted precision law

    log β_m = log 4 − (1+o(1))√(log m/m).

This resolves the large-width part of TWO-192a. The argument is asymptotic and does not specify where the final regime starts. It does not decide whether neighboring integer lengths ever tie for best pure rate.

**Reduction to cycles.** By TWO-183 it suffices for the upper bound to treat periodic words. Repeat a period twice if the direction would reverse on going around it. This gives a cyclic comparison signature with the same per-letter inverse rate, since repeating a period squares both leading growth factors. Rank reflection at the vertices identifies the scalar and pair traces with the unfolded comparisons of TWO-194. A monotone circle alone gives base one by triangularity. Otherwise both period matrices have positive powers by the presence of A and the positivity of G(A)⁴. Trace growth thus computes their rates. We may cap any monotone runs with more than 40m edges at 20m edges as in TWO-196, since a run of r comparisons has r−1 consecutive Bs and the identical binomial bound with k=r applies. Shortening preserves its direction and the number of turns. The deleted length gives strict slack relative to B_*>2.

Fix a sufficiently large integer K and then m sufficiently large depending on K. Use K so large that the long-run arguments apply down to length K/2−1. We partition the remaining circle as follows, counting maximal runs in **edges** until tips have been removed.

1. Mark runs of length at least K/2. Connect two marked runs if the only intervening run is one opposite edge. Each connected chain of marks is oriented the same way. Keep only components containing a core run of length at least K. If the connected marks form a cycle, all runs in one direction are marked with single reverse links. When this cycle contains a core use TWO-193 directly. With no core anywhere use TWO-198 on the entire circle.
2. In each retained path keep the portion between its first and last cores inclusive. On each outer fringe begin at the outermost core and walk outward over single links. Stop before passing from a retained length r to length s of the same orientation if r−s≥K^(3/4). This is an abrupt boundary. Also stop if the next opposite run has at least two edges. This is a multiple-step boundary, including when it itself belongs to the next retained cluster. If the intervening opposite run has one edge and the drop is smaller, include the next run if it is marked. If that next run is unmarked, **roll back** this entire fringe to the outermost core. The unmarked run itself stays outside. This walk never needs to cross another core, by the definition of the fringe. Opposite fringes use disjoint marked runs, including when a component has just one core.
3. At each open cluster end separate out the extremum vertex as a tip. Adjacent clusters of opposite orientations can share one tip. Otherwise the path between consecutive tips outside the clusters has at least two edges, since a single opposite link between two retained marks would have joined them. Its internal vertices constitute the short segment. All its monotone runs have at most K edges because every core was kept. Two tips bounding a segment need not be different types. For a cluster with just one run, removing the two tips leaves r−1 samples. For a cluster of several runs its outer runs retain r samples and interior runs r+1. This partitions the samples of the circle without double counting.

**Boundary balance.** Use the following choices in TWO-199–200. A multiple-step boundary has l≤1 if a short segment adjoins it and costs nothing for attachment when shared. Choose δ a small positive constant times K^(−1/4). Its long-side allowance is of order at least K^(3/4), with errors of order at most K^(1/2)+log K. At a shared peak or valley both incident clusters use this same choice. At an abrupt boundary the short-side affected count l is at most s+1, since the first link reverses and the next run has length s. Here s<K since it is outside the retained cluster. Hence min(L,2K)−l≥K^(3/4)−2. With δ=c₁ K^(−1/4) the net gain before tip costs is at least

    2c₁ K^(−1/4)(K^(3/4)−2) − O(c₁² K^(1/2)+1+log K).

Choose the absolute c₁ small enough and then K large. This pays more than the O(log K) cost per tip, including the ε bands in TWO-199, since the scalar tip has at most m choices and the pair tip has at least (εm/2)² choices.

A rolled-back boundary has L≥K−1 and l≤K, so use δ=1/K. Its deficit is at worst O(log K) including the tip. Before rollback the walk had descended from at least K to below K/2 without any drop reaching K^(3/4). This requires at least K^(1/4)/2 steps, each intermediate marked run of length at least K/2. Thus the rolled-back short segment includes Ω(K^(5/4)) vertices. The distinct rolled-back fringes can charge disjoint interiors of these runs. TWO-198 supplies Ω(K^(1/4)) log gain there, exceeding the deficit. At either kind of attachment the small O(1/m) rounding errors have already been included via ε.

**Putting the regions together.** For the scalar count ignore the joining inequalities at the tips. For the pair count choose the tip ranks in the indicated bands and impose the independent regional restrictions, which suffice for every allowed choice of tip ranks. Therefore the log of the pair count minus twice the log of the scalar count plus log B_* per sample is bounded below by the sum of the regional allowances. In the short regions this uses c/K−(log 4−log B_*)≥c/(2K) by TWO-192 after fixing K. At a tip the extra log B_* is positive and may be discarded. The boundary balances give strict positive total whenever there is a boundary. Repeat the same partition on every copy of the circle before taking trace growth, so the strict margin is per copy. A short-only circle also has strict slack. The only remaining possibility is the long cyclic component handled by TWO-193, where any nonconstant length list has strict slack. A best constant length actually attains B_* by construction. This completes the argument.

## TWO-202. The best period advances one step at a time

For all sufficiently large m the best chain length never decreases or skips an integer. At each large length k there is a consecutive interval of optimal half-widths. At most one integer half-width at a transition can tie, and only the two neighboring lengths can tie. If M_k denotes the first large half-width where k+1 matches or beats k at the transition, then

    M_k = 2k² / (log(π k) − 1 + o(1)),
    M_(k+1) − M_k ∼ 4k/log k.

These statements apply to the unrestricted optimum by TWO-201, with the same asymptotic qualification about onset. They allow a tie at an endpoint.

For details set F_m(k)=log(T²/H) with T,H of TWO-191 and let Δ denote forward difference in k. Compare consecutive **actual** log bases by the sign of

    D_m(k)=k(k+1)[log b(m,k+1)−log b(m,k)].

Uniformly for k within fixed positive constant factors of √(m log m), TWO-191–192 give D_m(k)=kΔF_m(k)−F_m(k)+O(exp(−c k)). The error remains exponentially small under either unit difference. The exact ratios for the main term are

    ΔF_m(k)=log[(4−2/(k+1))(m+k)²/((m+2k−1)(m+2k))],
    F_(m+1)(k)−F_m(k)=2 log(1+k/m)−log(1+2k/(m−1)).

Consequently throughout this band

    D_m(k)=½(log(π k)−1)−k²/m+o(1),
    ΔD_m(k) ∼ −2k/m,
    D_(m+1)(k)−D_m(k) ∼ k²/m².

For the first line use the central binomial expansion in TWO-192 with error O(1/k+k/m+k³/m²) after multiplication by k. For the second, the derivative of the first log ratio in continuous k is −2/m+O(1/k²+k/m²), and ΔD uses (k+1)Δ²F. For the third, the second log ratio is (k²−2k)/m²+O(k/m³+k³/m³) with derivative in k equal to (2k−2)/m²+O((1+k²)/m³). Apply kΔ minus identity.

All optimizers are eventually in the interior of this band by TWO-192, choosing for instance the factors 1/4 and 1. Thus the signs in k change once, allowing a single zero. For a fixed large k take m between k²/log k and 4k²/log k. Throughout this interval one may use a slightly enlarged band. The sign at the ends changes from negative to positive and the third line gives strict increase. This locates M_k by the first line (the final integer overshoot is O(k²/m²)). At M_k the next comparison is still negative by asymptotically 2k/M_k, much larger than one width step. The two consecutive transition locations are asymptotic to each other by the first formula, so summing the third line between them recovers the separation 2M_k/k up to relative o(1). This also ensures every sufficiently large k wins strictly somewhere.

### TWO-203. Exact finite period selection, including the infinite tail

Run python3 -B stairs.py 1000. For **each** m=60 through 1000 it certifies the best pure length against all k≥2. The answer is unique in this scan and visits every length from 9 to 47. In stairs.txt columns are m, length, first length removed with the entire tail, and number of finalists. For instance m=108..121 selects 14 and m=122..136 selects 15. At m=364 (six grouped trits) the best pure length is 27. Use the following for the transition table.

    awk '$2!=a{print $1,$2;a=$2}' stairs.txt

The algorithm uses only a few coefficients for most candidates. It uses the upper bound of TWO-191 whenever z,g<1/4 and its lower bound when z<1/100. The initial benchmark 3 excludes k=2 once a strict winner above 3 is established. Floating logs propose an updated rational benchmark. A direct integer power comparison is required before adopting it. At a tail cutoff k≥7 insist that 2T²/H be below the benchmark to power k and that

    4(m+k)²/[(m+2k−1)(m+2k)]

be below the benchmark. This upper bound on the successive ratio of T²/H decreases thereafter. The coefficient product in TWO-192 gives z,g≤exp(−(k−1)m/[3(m+2k)])<1/4 for all m≥60,k≥7, since each of k−1 factors loses at least m/[3(m+2k)]. Thus the tail cannot recover.

To refine a remaining interval, all eigenvalues of P are positive real and distinct. Indeed every compound of B has nonnegative entries by the staircase minors of an upper triangle of ones (successive row differences on selected rows have disjoint ordered support). Every compound of P dominates the product of that compound of B and its transpose. This latter product has positive diagonal and connects rank subsets differing by a unit move of one index, by the same minors. Hence each compound is primitive. Successive simplicity and positivity of their Perron roots implies strict ordering of eigenvalue magnitudes and positivity of each eigenvalue by taking ratios of leading products.

The program brackets λ₁ in [T−2H/T,T] and λ₂ in [(1−2g)H/T,2H/T], checking endpoint signs before bisection. The long characteristic polynomial can be stopped at a signed odd or even partial sum as soon as the alternating remainder has the right sign and its magnitudes start decreasing. This is valid by the decreasing coefficient ratios. The two refined intervals must contain the leading roots since the sum of the first lower bound and twice the second lower bound exceeds T, the sum of **all** roots. In these cases the first interval lies above the second. All comparisons between rival root ratios use exact cross powers. The finite scan selects pure periods only. It does not substitute for a graph certificate against arbitrary switching at an individual width.

**TWO-204.** In stairs_first.py the initial largest-root interval started at T/2. With only 28 binary refinements its remaining width could exceed the scale of λ₂. The root-identification assertion stopped at m=167 after m=166 (stairs_first.txt). The corrected program starts at T−2H/T, putting the uncertainty on the second-root scale. This is a numerical enclosure issue. The revised run completed through 1000.

## TWO-205. The finite-history correction is a sine wave in square roots

For the continuous comparison forecast, how quickly does the precision approach two bits per letter? There is a second term. Write T=n^(1/3)(log n)^(2/3) with natural logs and let δ_n again be the closest gap among words through n letters. Then

    log(4^n δ_n) ∼ ½(6π²)^(1/3) T.

A history attaining the sharp constant has ascending chains separated by single falls. Their lengths increase toward the middle and then decrease. More precisely, take J near (6π² n/log n)^(1/3) and use the integer rounding of

    k_i = [2n/(J+1)] sin²(π i/(J+1)),       1≤i≤J.

This makes the last few digits of worst-case precision a problem about the lowest frequency of a vibrating string with fixed ends. The string here is a mathematical description of the chain profile.

### TWO-206. Constructing a close pair

Take the W,AW pair from TWO-166 with unequal chain lengths summing to n. Write

    D(a,b)=(a+b)log 2 − log binomial(a+b,a).

Use k₀=k_(J+1)=0. The same forced interlacings give

    log(4^n gap) ≤ log 16 + Σ_{i=0}^J D(k_i,k_(i+1))
                         − 2 Σ_{i=1}^J log(1−2^(1−k_i)).

Indeed the numerator volume is at most 1 divided by k₁! k_J! times the product of the (k_i+k_(i+1))! in the denominator for internal edges. The two denominator masses include the full sorting costs and the restriction to chains visiting both halves.

By Stirling bounds for positive a,b,

    D(a,b) ≤ (√a−√b)² + ½ log(a+b) + O(1).

For the leading inequality put t=|a−b|/(a+b). The entropy deficit per sample is [(1+t)log(1+t)+(1−t)log(1−t)]/2. It is at most 1−√(1−t²) since its derivative arctanh t is at most t/√(1−t²) by another differentiation. At a zero endpoint use D(a,0)=a log 2≤a. Round the proposed lengths down and distribute the missing units among distinct entries. The sum before rounding is n by the finite sine-square sum. The smallest ideal length is asymptotic to (log n)/3, so eventually all rounded lengths are at least two. The largest is O(n/J).

The ideal square roots have discrete energy (sum of squared consecutive differences with zero ends) exactly 4 sin²(π/(2J+2)) n by the sine addition formula. The rounding perturbation alone has energy O(J) since each square root changes by at most one. Hence rounding changes total energy by o(T) by Cauchy–Schwarz. The last log sum is O(J). The upper bound is therefore

    π² n/J² + ½ J log(n/J) + o(T)
      = π² n/J² + (1/3)J log n + o(T).

The stated J minimizes the two leading terms. This gives the required upper constant.

### TWO-207. Lower bound from open paths

Here are details of the lower estimate, in particular why an arbitrary signature cannot remove the penalty from the endpoints. Strip the common suffix and use the extremal input comparison of TWO-161. There are L common letters with input profiles 1 and 1−x^N, N−1+L=n. Unfold the L comparisons on L+1 samples. The denominator is bounded above by the square of the ordinary path volume V. The two endpoint weights of the pair integral are t^N−s^N at the start and the gap at the finish, reflecting coordinates as appropriate. We may assume log(4^n gap)=O(T) for the original pair by the construction above when looking for a minimum.

Fix once and for all a sufficiently large K in TWO-198–201. Use their **open-path** decomposition. In the continuous case no upper cap on lengths is needed. We give the relevant adaptations explicitly.

* Mark monotone runs as in TWO-201 with the same cores, fringes and rollback rule. Stop any walk reaching a path endpoint there and treat a cluster that reaches the endpoint as having its own tip at that sample, with the multiple-step allowance and no exterior cost. An outside short path may have just one free sample. If there are no cores the whole path is short.
* In short regions use the continuous construction of TWO-198–199, omitting the rounding step and 2/m margin. The single count is exactly the order volume. At a free path endpoint additionally force low below 1/5 and high above 4/5 by contracting the low predecessors and high successors of that vertex as in TWO-199. This costs at most O(K) log volume at each of the two endpoints of the whole path. These changes only help the required inequalities to neighboring tips, since low and high are still kept between 4ε and 1−4ε. At a tip the chosen bands already ensure gap at least 1/4 and high at least 2/5 even after rank reflection. The same is true at the specially contracted short endpoints.
* With continuous ranks T_l(1) in the sense of a full sorted-list volume is 1/l!, and H(a+b)=1/(a+b)!. The ramp concentration estimate follows directly by counting independent uniform samples below a finite mesh of fixed cutoffs, using the same exponential moment argument. The unbalanced split of TWO-195 uses lengths 0.55 and 0.45, giving an exponential gain over two halves whenever one chain exceeds twice its neighbor. The long-cluster restrictions, endpoint bands and local probability estimates apply with these volumes. Removing a strip of width O(ε) costs O(εl) for a list of length l. A free lane with width 1/2+δ−O(ε) gains [2δ−O(δ²+ε)]l in log volume relative to its own half interval. In particular **the linear gain continues beyond 2K**. For a strip on a comparable neighboring list charge the cost to the end length as in TWO-200. For an unbalanced join absorb it into the linear join gain.

Let W be the restricted pair volume without endpoint weights and write

    Q = log(W/V²) + (L+1)log 4.

Account for each internal join a,b relative to the two corresponding half intervals of independent sorted lists. At comparable lengths the exact gain before local acceptance tests is D(a,b). At unbalanced lengths the restricted gain is at least c(a+b). Indeed if a>2b it is a log(1.1)+b log(0.9), and the other case is reflected. A free lane contributes the endpoint gain above. The scalar single volume upper bound simply drops all conditions between lists or regions. No comparison to periodic traces is needed in this argument.

More explicitly, all interlacing tests inside a long cluster cost at most O(1) per run in log volume by the second estimate of TWO-194, including the tests at the exterior tips. Strip costs have already been charged to unbalanced joins or free lanes. At comparable joins D(a,b)≥½ log(a+b)−O(1) by the central binomial bound. Hence for large K these tests can be paid while retaining D(a,b)−C at each comparable join and a positive constant per run. Here C is an absolute constant, and D−C is nonnegative. At unbalanced joins one retains a positive multiple of a+b. A cluster with one run pays its bounded testing cost at its two ends.

Short segments contribute c/K per interior sample before the tip costs. The balance calculation of TWO-201 pays each tip and all attachment costs, leaving a positive fraction of the short gain by choosing K large. It also leaves at least c_K l for each end length l, with c_K>0 allowed to depend on the **fixed** K. Indeed for l≤2K each boundary has a positive surplus after the charges, including the allocated rolled-back short interiors. Beyond 2K its gain continues linearly and the attachment cost is bounded in terms of K. One may reserve a sufficiently small fixed fraction of the short gain before paying any rollback costs. Shared tips need to be paid only once.

It follows that for a pair with log(4^n gap)=O(T), all the following quantities are O_K(T).

1. N, the number of short samples, the number of long runs and the number of tips (each counted separately).
2. The sum of end lengths of the long clusters and of the lengths incident to unbalanced joins.
3. The sum of D(a,b) over comparable internal joins.

Indeed the weighted pair numerator on the restricted domain is at least a constant times (2/5)^N W. Relative to 4^(−n) this leaves the positive charge N log(8/5) up to an absolute additive constant, since n=L+N−1. The endpoint contractions cost O(K) only once. In the same accounting we can retain the sharper inequality

    log(4^n gap) ≥ Σ_selected [D(a,b)−C] − O(K)

for **any** subset of comparable internal joins, dropping the other nonnegative gains.

### TWO-208. The discrete string lower bound

Within each long cluster of sample lengths l_i set

    y_i = max(0, √l_i − n^(1/3)/log n).

Call an index active if y_i>0 and let J be the total number of active indices. The discarded squared norm is o(n) in the sense that Σ y_i²=n−o(n). Indeed the vector of length changes in square-root coordinates has squared norm at most O_K(T)n^(2/3)/(log n)²=o(n), and the omitted samples total O_K(T). No cluster endpoint or unbalanced join can be active because n^(2/3)/(log n)² grows faster than T. All edges touching an active index are therefore comparable interior joins.

On comparable joins D(a,b)≥c(√a−√b)² by the entropy deficit bound below (use the derivative arctanh t≥t and binomial(a+b,a) at most exp of the binary entropy times a+b). Thus on the selected edges touching active indices the ratio a/b tends to one uniformly, by the O_K(T) total bound. Stirling's formula and the expansion at t=0 now give

    D(a,b)−C ≥ (1−o(1))(√a−√b)² + (1/3−o(1))log n.

The logarithmic term uses a+b≥n^(2/3)/(log n)². The squared difference can only decrease under the truncation defining y. There are at least J selected edges. Each consecutive positive stretch of y has zero neighbors at both ends. The least energy per squared norm on a stretch of j sites is 4 sin²(π/(2j+2)), by the sine eigenvectors of the tridiagonal matrix with diagonal 2 and neighboring entries −1. As j≤J, summing gives a lower bound with J in place of j. In particular J must diverge, since the available energy is O_K(T). We obtain

    log(4^n gap) ≥ (1−o(1))π² n/J² + (1/3−o(1)) J log n − O(K).

Minimizing gives the same constant as TWO-206. This establishes TWO-205 for all histories, without presuming the number, signs or comparable sizes of the long runs.

### TWO-209. Reproducible tapered examples

Run python3 -B taper.py. The design uses ordinary floating sine values to choose an integer list only. The lists and certified upper bounds are in taper.txt. For n=4096 the 31 lengths begin 2,10,22,37 and reach 256 at the center. SAMcalc native_log at 72 trits gives the log upper bound in TWO-206 between 127.769317711012 and 127.769317711013. This measures the cost of a specified construction relative to 4^(−4096). It is an upper bound, not an evaluation of the exact minimum.

**TWO-210.** Live key TWO_TAPER4096, operation GEN5_LOG_EXPRESSION at 192 bits, returned COMPLETED with output status EXACT_LOG_EXPRESSION, exact_zero false, 77 distinct log atoms, 432 gcd splits and zero expanded integer powers. The native engine retained a formal expression. The decimal interval above comes from the offline engine. See taper.json, taper.submitted.json and taper.full.json. The native operation takes the integer binomials and the half-crossing factors as log operands.

**TWO-211.** Logging correction. A tee wrote the admission text over the beginning of the local expanded submission copy. The original authored input remained intact. taper_recover.py rebuilds the expanded submission using the runner's field insertion order, asserts exact payload equality with the returned native_payload and checks the undamaged tail from character 500 on. The mixed local file is taper.overlap.txt. The full display also stopped at 12,000 characters (taper.cut.txt), so taper.full.json is the byte copy of the complete return identified by the display. The submitted task and actual native return were unchanged.

## TWO-212. When the alphabet and the history grow together

The closest forecasts follow a shape law. With many available ranks the best lengths trace a squared sine. With fewer ranks a long stay in one direction costs more, so the middle flattens. Here is the transition, with no adjustable coefficient.

Let δ_n(m) denote the minimum spacing for lengths through n with D=2m+1. Use natural logs and set

    L=(n/log n)^(1/3),   q=n/L,   T=L log n,   θ_n=q²/(m log n).

For n→∞ and θ_n→θ finite, including zero,

    log(4^n δ_n(m))/T → I(θ),
    I(θ)=min ∫₀ᵗ [(u′)²+θu⁴+1/3] dx.

Minimize over t>0 and absolutely continuous nonnegative u vanishing at both ends, with square integrable derivative and ∫u²=1. The same limit at θ=0 holds in the permutation model. Each unit of horizontal distance represents L successive chains. A height u represents a chain length of about q u². For grouped ternary use m=(3^h−1)/2, retaining θ_n as given to account for integer grouping.

### TWO-213. Solving the shape law

At maximum height M define

    λ=θM²+1/(3M²),   p(v)=θv⁴−λv²+1/3=(1−v²/M²)(1/3−θM²v²).

For M below or equal to M*=(3θ)^(−1/4), infinite when θ=0, p is nonnegative up to M. Completing the square in |u′| gives energy at least

    F(M)=λ+4∫₀ᴹ √p(v) dv.

Indeed ∫2|u′|√p(u) pays for one ascent and one descent. Below M* differentiation gives

    F′(M)=λ′(M) [1−2∫₀ᴹ v²/√p(v) dv].

The endpoint term vanishes and the differentiated integrand has only an integrable inverse square-root singularity locally uniformly after scaling to the unit interval. Substituting v=M sin φ shows the subtracted mass increases strictly from zero to infinity (log divergence at finite M*). As λ′<0, F has a unique minimum at mass one. If M≥M* finite use λ at M* instead. Then p is a perfect square on the whole real line and the bound is at least F(M*).

For the minimizing M, follow u′=√p(u) from zero up to M and reflect. Time is finite and the mass condition holds by construction. This attains F(M). Equality requires one monotone passage each way, with |u′|=√p(u) almost everywhere. The two passages already consume all available mass, leaving no plateau at the peak. This gives a unique profile and duration. At zero θ it is the normalized sine on t=(6π²)^(1/3), giving I(0)=t/2. As θ tends to infinity, I(θ)∼2√(θ/3). The lower estimate follows from θu⁴+1/3≥2√(θ/3)u². For the upper estimate F(M*) differs from this by only O(M*).

### TWO-214. Finite alphabet cost and matching construction

For a sorted weak chain of a samples write S(a)=binomial(m+a−1,a). Pairing a low list and a high list of lengths a,b with a strict separator gives H(a+b)=binomial(m+a+b−2,a+b), by subtracting one on the high side. The gain over independent half lengths in log accounting is

    D_m(a,b)=(a+b)log 2 + log H(a+b) − log S(a) − log S(b)
            =D(a,b)+ab/m+O((a+b)/m+(a+b)³/m²).

Expand the rising products for a+b=o(m). The first-order term before the error is actually (ab−a−b)/m. The positive ab/m is the source of the fourth power in TWO-212.

Take J nearest tL and form lengths proportional to u(it/(J+1))² for 1≤i≤J with sum n, rounded as in TWO-206. The arch has nonzero endpoint slopes, so the smallest lengths and both ends have order log n. The maximum is O(q). Use the unequal W,AW construction. With the initial profiles scaled by m and m² respectively in the discrete lists, both are at most one and bounded below by a positive constant in the bottom half (the second counts a triangular sum starting with the largest entries). A chain misses a half with probability at most 2(0.6)^a for all large n, by taking the product of the ratios of available levels in the rising products. The numerator uses H on internal edges and S on the two unpaired lists, by the forced strict interlacings of TWO-206. Thus

    log(4^n gap) ≤ Σ_internal D_m(a,b) + (k₁+k_J)log 2 + O(J+1).

Here the initial first comparison is oriented upwards as in TWO-166. The normalized finite forecast has weight range below one. The total expansion error is O(n/m+nq²/m²)=o(T). In the upper estimate of TWO-206 the root difference energy divided by T tends to ∫(u′)² by Riemann sums, since q/L=T, with rounding energy O(J)=o(T). The logarithmic terms contribute at most t/3+o(1) after division, since log q∼(2/3)log n. Finally Σ ab/(mT) tends to θ∫u⁴. This gives the required upper estimate.

### TWO-215. Why arbitrary histories have to pay this cost

For bounded θ_n, n=o(m). Apply TWO-207 on the finite alphabet, with the following changes. Use the short constructions of TWO-198–199 including their rounding. Impose the same low and high endpoint restrictions by contracting the bounded predecessor and successor sets before rounding with fixed margins. A final single exterior edge ending at a free sample uses the multiple-step allowance with at most one affected sample. The extra contractions toward the outside help the tip inequalities and cost O(K) for fixed K. At either endpoint the normalized gap is at least 1/4, and after any reflection the larger rank minus one is at least m/3 for large m. Thus TWO-162 gives initial weight at least (1/4)3^(1−N) uniformly in N. The final weight is bounded below by an absolute constant. This leaves a positive N charge, now log(4/3) per unit up to a bounded error.

Use finite long lists as in TWO-200, measuring gains against the actual scalar S and the factor 4 per sample. At unbalanced joins and free lanes the change from continuous log gains, after level scaling, is O(l(l+1)/m) for total involved length l by the rising products on fixed positive fractions of the alphabet. This is uniformly o(l), absorbed by the linear surpluses for fixed K. At comparable joins retain D_m−C before additional strip costs, which are charged to end lengths as in TWO-207. The local tests use the same bounded log loss per run. On comparable joins the expansion in TWO-214 gives at least D+(1−o(1))ab/m−o(1). Thus all three O_K(T) conclusions in TWO-207 hold, and the selected-edge lower bound now retains the finite term as well.

Truncate to y_i as in TWO-208. Retain exactly the edges touching positive sites. Their total contribution bounds the log excess below by

    (1−o(1)) Σ [(Δy)² + (log n)/3 + y_i² y_(i+1)²/m] − O(K).

Here the number of selected edges is O(L). Replace the product by the average of the two fourth powers at a total loss at most (2n/m)Σ(Δy)²=o(T). Concatenate the positive stretches in order, identifying adjacent bounding zeros. Linearly interpolate y/√q with time step 1/L per retained edge. Its duration is bounded. Its squared integral tends to one by the trapezoid rule with exact correction Σ(Δy)²/(6n). The derivative energy is Σ(Δy)²/T. Convexity bounds the fourth-power integral by the trapezoid sum, and θ_n/(Lq²)=1/(mT). The duration contributes exactly its third after dividing the time charge by T.

These interpolants are uniformly bounded by Cauchy–Schwarz from an endpoint. Hence replacement of θ_n by θ and normalization to unit mass change the functional by o(1). This gives the matching lower bound and establishes TWO-212.

### TWO-216. Stability of the recovered shape

For any sequence of pairs attaining the limiting cost to o(T), the preceding interpolants converge uniformly and in derivative L² to the arch in TWO-213, after extension by zero to a common bounded interval. Durations converge to its duration. Indeed pass to a subsequence with convergent duration and weakly convergent derivatives. The common square-root modulus of continuity gives uniform subsequential convergence, preserving mass. Lower semicontinuity on the limiting interval forces equality by minimality. Uniqueness fixes both the limit and duration. The derivative norms then converge, giving strong convergence. This argument applies to every subsequence, also in the continuous case using TWO-207. On each compact interior interval the limit is strictly positive. Hence one positive stretch contains n−o(n) samples, by exhausting the arch from within and using the mass estimate. This conclusion concerns the common comparison history after stripping, in the chain coordinates specified above.

### TWO-217. A certified curve from binomial coefficients

Neither calculator nor menu supplies this free-duration variational problem. Its solution can be evaluated with SAMcalc intervals. Let z=3θM⁴. Write c_j=binomial(2j,j)/4^j. Expand (1−z sin²φ)^(−1/2) on 0≤φ≤π/2 and integrate after multiplying by sin^(2i)φ. The even sine integral by parts gives

    J_i=(π/2) Σ_{j≥0} c_j c_(j+i) z^j,   i=0,1,2.

The first unused i=0 term divided by 1−z bounds all three tails since c_j decreases. Substitution in TWO-213 gives

    M³=1/(2√3 J₁),   θ=z/(3M⁴),   t=2√3 M J₀,
    I=(1+z)/(3M²)+(4M/√3)[J₀−(1+z)J₁+z J₂].

Increasing z from 0 toward 1 covers all finite nonnegative θ once since J₁ increases to infinity. Run python3 -B arch.py. Columns in arch.txt are z, terms, θ, M, t, I. At z=1/2 the 88 terms enclose θ between 0.881581794942 and 0.881581794943 and I between 2.265584626814 and 2.265584626815. At z=0 both t and 2I overlap the separate interval for (6π²)^(1/3). The 80-trit implementation uses TernaryBall, sqrt, native_pi, native_log and native_exp. Near z=1 convergence slows, with 6037 terms at 99/100.

## TWO-218. Two end costs survive an arbitrarily long middle

Suppose m→∞ and θ_n→∞. Put

    k₀=√(m log m)/2,    R=√(k₀/log m),    U=R log m.

Equivalently n/(k₀R)→∞ (at n=k₀R the two logarithms are comparable and θ_n tends to a positive constant, with the defining function eventually increasing). Then

    log(β_m^n δ_n(m)) = (4/3+o(1)) U.

Here β_m is the **exact** fixed-width base from TWO-201. In particular log(4^n δ_n(m))∼n√(log m/m). The refined formula subtracts the entire repeating cost before examining the ends. An approximation to the base need not supply this precision when n is very large.

### TWO-219. Bookkeeping after subtracting the repeating cost

Write

    V(k)=k log(β_m/b(m,k)),
    G(a,b)=log H(a+b)−[log H(2a)+log H(2b)]/2,

with H as in TWO-214. The first quantity is nonnegative. For k/k₀ in compact positive ranges, TWO-192 and TWO-201 give uniformly

    V(k)/log m = (1−k/k₀)²/4 + o(1).

Moreover for fixed d<1 and K sufficiently large there is c_d>0 with V(k)≥c_d k log m/k₀ for K/2−1≤k≤d k₀. To check the remaining range k/k₀→0, bounded lengths have strictly smaller limiting base by TWO-192. For diverging lengths the term log(πk)/(2k) dominates log m/k₀ by monotonicity and comparison at every fixed small positive multiple of k₀.

On comparable lengths a,b tending to infinity with a/b→1 and a+b=o(m),

    G(a,b)=(1+o(1))(√a−√b)².

Indeed the negative derivative of the log increment in TWO-195 is uniformly (1+o(1))/(a+b) on [2 min(a,b),2 max(a,b)]. The discrete midpoint difference gives (a−b)²/[2(a+b)] times 1+o(1). On the full comparable range through 41m the same argument gives a fixed positive multiple as a lower bound.

Here is the open-path accounting more precisely. Strip as in TWO-215. Shorten any monotone run with r>40m comparisons to 20m. Its scalar B power or transpose is bounded entrywise by binomial(r+m−2,m−1) times its replacement. Its pair power dominates the shortened one by nonnegativity and unit diagonal. These comparisons apply inside weighted paths as well. Thus the normalized log gap after adding n log β_m has a positive charge at least (r−20m)log(β_m/2) by TWO-196. All initial and terminal weights are preserved in this argument.

Apply TWO-198–201 on the shortened path, with the two free endpoints treated as in TWO-215. With fixed sufficiently large K, the normalized log gap is bounded below, up to a subtraction O_K(1), by the sum of the following charges.

* A positive fixed multiple of the deleted comparisons, N, short samples, tips and end lengths. For N use β_m>3 eventually and the factor 3^(1−N). For the end lengths beyond 2K keep a small fraction of the positive slope in TWO-200. Up to 2K the strict surplus for each boundary in TWO-201 suffices after retaining a small fraction of the short gain. The charge per length can depend on K.
* V(k) for every remaining cluster list, including end lists. Indeed the pure comparison in TWO-200 gives the individual pure rates before bounding them by the best rate.
* At unbalanced joins a positive multiple of a+b. At comparable joins G(a,b) less at most C exp(−c min(a,b)) when a≠b, with zero retained when equal. These charges can be taken nonnegative with at least half the comparable gain, by TWO-195–196. End-strip costs are paid out of end allowances at comparable joins, and out of a fraction of the linear gain at unbalanced joins. A bounded number of extra tests per cluster at the two ends is paid from the strict boundary surplus. The cap 41m in place of 40m changes only absolute constants in the increment and ramp bounds.

The scalar and pair normalizations count samples, so replacing the shortened common length by its sample count changes the log by at most log 4. Together with N−1 this explains the bounded endpoint adjustment. In particular there is no length-dependent error on an unchanged optimal plateau.

### TWO-220. Two necessary passages

It suffices to consider normalized log cost O(U), by the construction below. Since U=o(k₀), no end length or unbalanced length can be a fixed positive fraction of k₀. Some list must reach d k₀ for every fixed 0<d<1 and sufficiently large m. Otherwise the mass bound in TWO-219 gives n=O_d(U k₀/log m)+O_K(U)=O_d(k₀R), a contradiction.

In a cluster reaching that height put v_i=√(k_i/k₀). Take 0<α<γ<1. Use a passage from below α to at least γ on each side of a site reaching γ, traversing inward. Use the first crossing of γ from each end and the last preceding site at or below α. Every edge crossing or lying in this band has endpoints within o(1) of the band. Indeed an unbalanced crossing would cost order k₀, and any comparable jump has |Δv|=O(√(U/k₀))=o(1). For this argument take d>γ² to ensure the high site. The two edge sets are disjoint.

On each such edge use the join gain and half of each incident V. The errors in the join are relatively o(1) even on unequal adjacent integers by the exponential bound. Since 1−γ²>0, the potential estimate is relatively accurate throughout. After division by U these charges are at least

    (1−o(1)) [ R(Δv)² + (1−v_i²)²/(4R) ]
      ≥ (1−o(1)) |Δv|(1−v_i²).

The last sum covers the integral of 1−v² from α to γ on each side, allowing arbitrary backtracking, since the integrand varies by relative o(1) on each edge. Let α decrease to zero and γ increase to one. This gives twice 2/3.

### TWO-221. Building the ends without accumulating errors in the middle

Choose a fixed piecewise smooth increasing trial ramp v on [0,A] from zero to one, positive inside with positive initial slope and bounded derivative. Its cost is

    ∫₀ᴬ [(v′)²+(1−v²)²/4] dx.

It can approach 2/3 by following tanh(x/2) to A−1 and then joining linearly to one. On the first piece v′=(1−v²)/2 so the cost there is ∫(1−v²)dv. The last unit costs o(1) as A grows.

Let k be an exact best length, k∼k₀. Use J nearest AR and lengths rounding k v(iA/J)² for i=1,…,J at each end, reflected at the far end. Fill the middle with whole copies of k. Distribute the remaining fewer than k samples as evenly as possible among the last half of the first ramp. There are arbitrarily many middle copies since n/(k₀R)→∞. The adjustment on that half is O(k₀/R) per site, tends to zero in scaled length and can be made with differences at most one inside the half. The first and last jumps of the adjustment cost O(k₀/R²)=O(log m)=o(U) in squared root differences. Within the half the adjustment multiplies the old root differences by 1+O(1/R) up to O(1/√k₀) per edge, by rationalizing the difference. Rounding alone costs O(R) in squared changes. Thus the root energy divided by U tends to twice ∫(v′)².

Use W,AW as in TWO-214. The normalized log gap is at most

    Σ V(k_i) + Σ_internal G(k_i,k_(i+1)) + O_A(R + log m).

For detail, drop all pair tests except those between consecutive unchanged pure middle blocks. Each paired variable has H choices, each free end S choices. The log difference log S(a)−½ log H(2a) at each end is O(a)=O_A(log m) by the expansion of TWO-214. For scalar lists impose the full-ramp tests on the outside lists and the two bordering middle lists, requiring the first rank low and last rank high. This enforces the links and ensures the two entrance weights are bounded below. Keep ordinary scalar tests in the middle. The local conditional estimate of TWO-194 applies also to these one-variable tests (or group each with an incident edge, increasing the bounded degree). Their failures are exponentially small in the list length, since even the shortest list grows as a positive multiple of log m. Comparing to constant circles as in TWO-200 costs O(1) per changed or removed test in either direction. In particular the pure middle is charged only at its ends. More explicitly, make many copies and preserve all internal middle edges when regrouping into one pure circle per length. Only O_A(R+1) tests per copy are different or missing. Tests on the pure portions common to both have identical probabilities under the independent list measure. Adding back each set changes log acceptance by O_A(R+1) per copy. Divide by the copy count and pass to trace growth. This gives exactly the V terms and the displayed midpoint differences, with no error proportional to the middle length.

On any compact ramp subinterval away from zero the scaled sums now tend to the stated integrals by TWO-219 and Riemann sums. On the omitted initial interval of length η, V=O_A(log m) by TWO-192 and nonnegativity. Also G=O_A((Δ√k_i)²) by the increment estimate because adjacent ratios stay bounded, even at the first two positive sites by the positive slope. Thus this part costs O_A(η U)+o(U). Let η tend to zero, then take the trial costs down to 2/3. This completes TWO-218.

## TWO-222. Faster evaluation and inversion of the shape law

Use w=−log(1−z)/2. Write K=J₀, J=J₁, D=K−J within this section. For r=(1−exp(−w))/(1+exp(−w)) and z=4r/(1+r)² the Landen change of variable gives

    K(z)=(1+r)K(r²),
    D(z)=(1+r)[(1−r)K(r²)+rD(r²)]/2.

For a direct derivation set sin φ=(1+r)sin x/(1+r sin²x). Then dφ/√(1−z sin²φ)=(1+r) dx/√(1−r² sin²x). For J the extra factor sin²φ can be replaced under the transformed integral by (1+r sin²x)/2. In fact writing h=sin²x, the difference of these factors divided by √(1−r²h) equals minus half the derivative of sin x cos x √(1−r²h)/(1+rh), which vanishes upon integration. This gives both identities. Also integrate the derivative of sin φ cos φ √(1−z sin²φ) to obtain K−2(1+z)J+3zJ₂=0. Thus the last bracket in TWO-217 equals [2D+(1−z)J]/3.

The new w is w/2+log((1+exp(−w))/2)≤w/2. Stop at z≤1/16 and sum only K and J. The number of reductions is O(1+log(1+w)) in exact arithmetic. Saving w avoids forming the logarithm of a rounded zero complement. When w≥2p for p working trits, [0,3^(−p)] already encloses exp(−w). The original z need only be enclosed, even if its upper bound rounds to one.

Run python3 -B landen.py. The first six lines of landen.txt compare enclosures with arch.py. All four outputs overlap in every case. At z=99/100 the direct 6037 terms become three reductions and eleven terms at 80 trits, with the fast series stopping at an upper tail of 27 ternary units before multiplication by π/2. At w=10^6 the 96-trit evaluation takes 21 reductions and 13 terms. These are counts of series terms and reductions, excluding interval elementary operation costs.

### TWO-223. Starting with the requested number of letters and ranks

By monotonicity in TWO-217, bracket the target θ by doubling the upper endpoint of w from one and bisect. Compare **intervals**. If they overlap, only remove quarters whose images lie strictly outside the target interval. Report insufficient precision on a stalled cut. Re-evaluate on the whole final w bracket. For example

    from landen import plan
    for x in plan(4096,29524):
        print(x.to_decimal_bounds(9))

The output gives θ_n, w, M, t, I, tL, M²q and IT. Here D=59049 is ten trits. At 4096 letters the model gives 34.08 chains, peak length 217.25 and log excess 153.46. At nine trits (m=9841) these estimates change to 40.22, 158.13 and 194.55. See landen.txt for interval endpoints and two more inputs. The intervals enclose evaluations of the limiting formula at finite parameters. They describe a design, with finite word costs still to be assessed separately.

### TWO-224. Matching the two scales to exponential accuracy in the shape parameter

The two end costs of TWO-218 appear inside the critical curve itself. As θ→∞, write M*=(3θ)^(−1/4). For some c>0,

    I(θ)=2√(θ/3)+8M*/(3√3)+O(M* exp(−c θ^(3/4))),
    t=1/M*²+2√3 M*+O(M* exp(−c θ^(3/4))).

Indeed with s=exp(−w) and x=cos φ, J is the integral on [0,1] of √(1−x²)/√(x²+s²(1−x²)). On [0,1/2] comparison with 1/√(x²+s²) gives J of order w, and the other part is bounded. Thus θ^(3/4) has order w. The integral for D has integrand x²/[√(1−x²)√(x²+s²(1−x²))]. Its limit integrates to one. Its deficit is O(s²(1+w)) by splitting at x=s and using 1−1/√(1+y)≤y/2 on the upper part. Now M=M* z^(1/4) and

    t=1/M²+2√3 M D,
    I−2√(θ/3)=(1−√z)²/(3M²)+4M[2D+(1−z)J]/(3√3).

This gives the expansions after absorbing polynomial factors into the exponential. The w rows in landen.txt show the normalized cost difference divided by M approaching 1.539600717839…, consistent with 8/(3√3).

To compare scales, first take the limit with θ_n→θ>0 fixed. Then log m/log n→4/3 and T(3θ_n)^(−1/4)/U→√3/2. Furthermore n log(4/β_m)/T→2√(θ/3) by TWO-201. Consequently taking θ→∞ **after** this limit gives the normalized excess relative to β_m equal in the limit to (√3/2)·8/(3√3)=4/3, precisely the simultaneous limit of TWO-218.

## TWO-225. Turning the arch into actual letters

Run python3 -B archdesign.py. The numerical planner in TWO-223 chooses a chain count by rounding the midpoint of the tL interval. To sample the arch at index i among j positive sites use the fraction f=2 min(i,j+1−i)/(j+1) of a half passage. Then u/M=sin φ where the incomplete K integral to φ is f times K. The substitution in TWO-222 preserves this fraction. Descend until the remaining parameter Q has upper endpoint at most 3^(−48) for 96 working trits. At the bottom, the angle lies between fπ√(1−Q)/2 and fπ/(2√(1−Q)) by bounding the integrand. Use the wider factors 1±Q for Q≤1/2. Apply native_sin and ascend with y→(1+r)y/(1+r y²). Use interval midpoints of the squared outputs for designing a list. Normalize the total to n, take floors with minimum two, and adjust by largest deficits or surpluses. Integer lists in archdesign.txt are the exact operands for the next test, independent of design precision.

### TWO-226. A best order for the bound

Given any list k₁,…,k_j of integers at least two, set A(a)=S(a)−S_low(a)−S_high(a), using the two halves of m ranks, split after floor(m/2). In continuous comparisons use A(a)=(1−2^(1−a))/a!, S(a)=1/a! and H(l)=1/l!. For the W,AW pair the argument of TWO-214 gives

    gap ≤ 16 S(k₁)S(k_j) ∏_internal H(k_i+k_(i+1)) / ∏ A(k_i)².

The finite first-half initial weights are at least 1/4 since the triangular sum of the largest ceil(m/2) entries of (m,…,1) is at least m²/4. Both initial heights and the final weight range are at most one.

At fixed multiset of lengths, a best ordering **for this bound** starts with the largest entry, then places the remaining entries in decreasing order on alternating ends, beginning on the left. Indeed let C(l)=log H(l) with C(0)=0. Its increments decrease, for finite m≥2 and in the continuous case. The edge saving C(a)+C(b)−C(a+b) equals the sum over 1≤r≤a, 1≤s≤b of

    2C(r+s−1)−C(r+s)−C(r+s−2) ≥ 0.

The coefficients are symmetric. For thresholds r≤s the sets of qualifying vertices are nested with sizes P≥Q. If Q>0 there are at most min(2Q,P+Q−2) directed path edges from the smaller set to the larger. For P=Q the induced forest gives 2Q−2. For P=Q+1 all 2Q neighbors would require both the position before the first and the position after the last qualifying vertex in addition to the smaller set. For P≥Q+2 use the degree bound. Alternating placement attains all these counts simultaneously, since the largest Q entries occupy an interval and each two further entries extend it at both ends. Thus every symmetric threshold contribution is maximized. The remaining endpoint terms are log(S(a)/H(a)), zero in the continuous case and log((m+a−1)/(m−1)) in the finite case. The two smallest lengths occupy these positions for j≥2. A single list admits no choice.

### TWO-227. Finite costs at 4096 letters

Compute actual gaps by sparsecuts.encode on the two words. Multiply the exact rational gap by 4^4096 before enclosing its log at 84 trits. This avoids losing a small difference by separately rounding the two forecasts. Here are log excesses rounded to three decimals. The two actual columns refer to explicit pairs, each an upper bound on the minimum.

| Ranks m | Sine actual | Arch actual | Arch bound | Arch chains | Signed summands for both arch forecasts |
|---:|---:|---:|---:|---:|---:|
| 29524 | 144.994 | 142.750 | 150.490 | 34 | 2592 |
| 9841 | 195.916 | 181.338 | 189.090 | 40 | 3528 |
| 3280 | 340.581 | 259.553 | 267.849 | 55 | 6498 |

See archdesign.txt for all nine-decimal intervals and lists. The continuous sine pair itself has actual log excess between 118.987497754 and 118.987497755, below its bound 127.769317712. The same sine list uses 2178 signed summands in each model. At eight trits the change in design removes more than 81 natural log units of gap.

### TWO-228. An ordering control

Run python3 -B ordercheck.py and python3 -B strictorder.py. For j=2,…,5 and entries 2,…,5 there are 121 multisets and 1360 ordered lists. All bounds and the ordering inequality passed exact comparisons for continuous ranks and m=2,4,13,60. In that order, 10,81,15,10,10 multisets have a strictly better actual pair than both alternating orders. With ties allowed among all bound minimizers, 0,81,6,0,0 multisets still have a strictly better actual order. For m=2 the bound chooses (2,3,2) giving 2/19355, while (3,2,2) gives 1/9875. The bound itself rises from 36 to 48. At m=4 a strict reversal occurs already with the multiset (2,3,3,4) and both bounds below one. Exact witnesses are in ordercheck.txt and strictorder.txt. Thus the efficient sorting rule has a precise scope.

### TWO-229. Wider searches for a strict reversal in continuous ranks

Run python3 -B ordersearch.py and python3 -B orderdefect.py. The former exhausts entries 2 through b for (j,b)=(3,14),(4,9),(5,7),(6,5),(7,4). The latter places the exceptional lengths (3,3), (3,4), (3,5), (4,4), (3,3,4), (3,4,5), (3,4,4), (4,4,5), (3,4,8,9) in every way among otherwise length-two lists with j=8,10,14,17. No actual minimum escaped the set of bound minimizers in these tests. For the last pattern with j=17 the best actual value is about 0.91258 of the specific alternating placement. Both minimize the bound. See ordersearch.txt and orderdefect.txt. Whether there is a strict continuous reversal remains open.

## TWO-230. Two more terms of the spacing law

The arch determines more than the leading cost. For bounded θ_n as in TWO-212, including the permutation case θ_n=0, evaluate the minimizing duration t and arch u at **θ_n itself**. Then

    log(4^n δ_n) = T I(θ_n) + L [ (t/6) log log n + ∫₀ᵗ log(π u²)/2 ] + o(L).

The endpoints of the integral have integrable logarithmic singularities. In particular the permutation answer with t₀=(6π²)^(1/3) is

    t₀ T/2 + t₀ L [ (log log n)/6 + log(π/(2t₀))/2 ] + o(L).

For the latter use u=√(2/t₀) sin(πx/t₀) and the mean of log sin on [0,π], equal to −log 2 by reflection and the sine double-angle formula. The new terms arise because the number of ways to split a sorted list has a square-root prefactor. Its cost varies across the arch.

### TWO-231. Varying the cost per site

Replace 1/3 in the integrand of TWO-212 by c near 1/3. Call the new minimum I_c(θ). With x rescaled by a=(3c)^(−1/3) and heights multiplied by a^(−1/2), the functional becomes a^(−2) times the original one at aθ. Hence the minimizer and duration depend smoothly on c and θ on compact parameter sets here. In detail the parameter map of TWO-217 has strictly positive derivative, including at zero, and is analytic for z<1 by the power series. The ascending and descending arcs are one smooth solution of u″=2θu³−λu with initial derivative √c. Their heights and derivatives through any fixed order are bounded uniformly on those compact sets, and heights are comparable to distance to the nearer endpoint.

The derivative of I_c in c is the optimal duration by using each optimal trial at the other cost to squeeze the difference quotient. For

    c_n=1/3+(log log n)/(6 log n),

this gives T I_(c_n)(θ_n)=T I(θ_n)+L t log log n/6+o(L) uniformly for bounded θ_n.

### TWO-232. Product estimate through order L

For a,b→∞ with a/b→1, Stirling gives

    D(a,b)=(√a−√b)² [1+O(((a−b)/(a+b))²)]
           + ½ log(2πab/(a+b)) + O(1/min(a,b)).

For an upper bound the bracket may be replaced by one for all a,b≥1 as in TWO-206, using the same Stirling remainder. Use the rounded arch of TWO-214 at θ_n. The root energy differs from T∫(u′)² by o(L). The unrounded Riemann sums have relative scale error O(1/L) by the uniform derivative bounds. The perturbation in squared differences alone is O(1/log n) since each rounded root changes by O(1/(√(log n) min(i,J+1−i))) using the endpoint slopes. Cauchy–Schwarz gives the assertion. The finite ab/m sum differs from θ_n T∫u⁴ by O(T/L+n/m)=o(L), using bounded derivatives and rounding. The end costs are O(log n). The loss from requiring both halves in each list is o(L) since the smallest length tends to infinity. This refines the O(J) in TWO-214.

On each internal edge the log term is

    c_n log n + ½ log(π h_i/q),     h_i=2ab/(a+b).

Indeed log q=(2/3)log n+(1/3)log log n. The normalized h_i/q converge on compact interiors to the sampled squared profile, with errors tending uniformly to zero. Near an end they are comparable to the square of the number of steps to that end divided by L², by the endpoint slopes. Thus the last log sum divided by L tends to the indicated integral, meaning the difference tends to zero also for varying θ_n. For instance the first ηL indices have total absolute contribution after division at most O(η(1+|log η|))+o(1), by summing log(L/i). This establishes the upper estimate.

### TWO-233. Recovering the full log prefactor from arbitrary histories

Use the lower argument of TWO-215 with threshold now

    h=√q/(log n)³,       y_i=(√k_i−h)_+.

All O_K(T) conclusions still apply. The squared mass lost divided by n is O_K(√T h/√n+T/n)=o(1/log n), by Cauchy–Schwarz. A selected edge touching a positive site has both lengths at least h²/2 and relative difference O_K(√T/h) by comparability and the energy bound. There are O(L) selected edges. They are internal and incident to no end or unbalanced list. Their immediate neighboring lengths are also at least h²/4, since an unbalanced neighbor or endpoint of that size contradicts the O_K(T) budget.

On these edges one can retain D_m with loss o(1) per edge in place of the fixed C of TWO-207. To see this use the independent-block construction with scalar links dropped. No selected block suffers a strip modification, since those meet end lists. Every acceptance test incident to a selected block uses lengths at least h²/4 and costs O(exp(−c′h²)) in log probability by the local conditional estimate of TWO-194–196. All remaining tests cost a bounded amount each, assignable to their unselected neighboring blocks or to the two free ends of a cluster. Those costs are covered as in TWO-207 with K sufficiently large. This also covers the continuous version, with the same mesh estimate from TWO-207.

The relative error in the squared-difference term is O_K(T/h²)=o(1/log n), and the finite-product expansion error sums to O(n/m+(n/m)T)=o(L) on comparable selected edges by Σ ab/m=O_K(T). Replacing y_i² y_(i+1)² by the average fourth powers costs o(L) by the same n/m factor. With f the concatenated interpolant of TWO-215 renormalized to unit mass and E_c its functional at θ_n, we obtain

    log(4^n gap) ≥ T E_(c_n)(f) + ½ Σ_selected log(π h_i/q) − o(L).

Here h_i is the harmonic mean of the two original lengths as in TWO-232. The normalization error is o(L) by the mass estimate and the bounded energy. A crude lower bound on each remaining log is −O(log log n), so the upper estimate forces

    E_(c_n)(f)−I_(c_n)(θ_n) = O(log log n/log n).

### TWO-234. Controlling the small heights

It remains to justify replacing the residual logarithms in this lower estimate by the integral despite possible extra stretches near zero. Work along any subsequence on which θ_n converges. The compactness argument of TWO-216 gives uniform convergence to the corresponding arch and convergence of durations. Let M be the maximum of f. For large n this is strictly below the double-root threshold for θ_n,c_n, by a uniform margin (with the threshold diverging if θ_n→0). Form p at this M as in TWO-213 with 1/3 replaced by c_n, and put e=E_(c_n)(f)−I_(c_n)(θ_n). The square completion bounds both

    ∫ (|f′|−√p(f))² ≤ e,
    ∫ |f′|√p(f) − 2∫₀ᴹ √p ≤ e/2.

Each height band is traversed at least twice in weighted variation, by splitting at a maximum and taking a primitive on that band. Thus for small b>0, ∫_{f≤b} |f′|√p(f)≤C b+e/2. Since p is bounded above and bounded below away from zero at these heights, the inequality p≤(|f′|−√p)²+2|f′|√p gives

    length{f≤b} ≤ C′(b+e).

If √(h_i/q)≤b then both endpoint heights of f on that step are O(b) by comparability. Hence the number of such steps divided by L is at most C″(b+e). Also √(h_i/q)≥1/(√2 (log n)³). Integrating the counting bound against db/b up to η, the contribution of heights below η to the absolute log sum divided by L is at most

    O(η(1+|log η|) + e log log n)

for fixed small η and large n. The second term tends to zero. Away from zero the piecewise constant values √(h_i/q) differ uniformly from f by o(1) by the truncation level, normalization and adjacent differences. Truncating the logarithm, then letting η decrease to zero, now gives the desired integral along every convergent subsequence. Together with TWO-231–233 this establishes TWO-230.

### TWO-235. The logarithmic integral telescopes

Write K for J₀ at the shape parameter z. Then the integral in TWO-230 is exactly

    ∫₀ᵗ log(π u²)/2 = (t/2) log(M²K/2) = (t/2) log(Mt/(4√3)).

Indeed let B(z) be the mean of log sin φ with respect to the normalized K measure. Under the change of variable in TWO-222,

    B(z)=log(1+r)+B(r²)−mean log(1+r y²),

with y=sin x for the reduced measure. That measure is invariant under y→√((1−y²)/(1−r² y²)), by differentiating and taking the absolute Jacobian in dy/√((1−y²)(1−r² y²)). The two corresponding factors 1+r y² multiply to 1+r. Thus B(z)−B(r²)=½ log(1+r). Since K(z)/K(r²)=1+r, iterate to zero where K=π/2 and B=−log 2. Continuity at zero follows by domination by a constant times |log sin φ|. The mean log height on either half is now log M+B(z), giving the displayed formula. No numerical quadrature is required.

### TWO-236. What the correction measures

Run python3 -B refinement.py. Each row of refinement.txt gives n, m (None for permutations), leading term, correction and sum using TernaryBall and native_log. The permutation correction changes sign exactly at log n=(2t₀/π)³=48/π, by TWO-230. At n=4096 the leading estimate is 128.010 and the corrected one 124.891, compared with the explicit pair's 118.987 in TWO-227. At n=16384 the corresponding values are 225.197, 221.686 and 214.648. The latter pair uses 4608 signed summands, with its exact log excess enclosed between 214.647742085 and 214.647742086. At n=10^9 the correction is about +72.084. These are interval evaluations of asymptotic terms and of specified pairs where stated. The omitted o(L) is not a finite error certificate.

## TWO-237. A bounded-error precision law

There is a way to retain **all** the terms needed up to a bounded additive error in log spacing. It uses one scalar minimization and no search over signatures. The bounded error in logs means a bounded multiplicative uncertainty in the minimum spacing, or a bounded number of bits of precision.

For n→∞ and θ_n bounded, again including continuous ranks by setting 1/m=0, use the physical height y=√k. Define

    P(y)=log(√π y)+y⁴/m,
    λ=P(H)/H²,     p(y)=P(y)−λ y²,
    F_n(H)=nλ+4∫₂ᴴ √p(y) dy.

Let M be the peak of TWO-213 at θ_n. Minimize over H/√q in a small fixed neighborhood of M. One may take [M−d,M+d] with any fixed d>0 small enough that this interval stays uniformly positive and uniformly below the double-root threshold for the bounded parameter range. Then

    log(4^n δ_n) = min_H F_n(H) + O(1).

The constant can depend on the bound on θ_n. The statement does not give an explicit numerical error radius for a given n. Replacing the lower endpoint 2 by any larger fixed number changes the answer by O(1).

### TWO-238. A stationary trial arch at the physical scale

On that height interval λ decreases strictly with H for large n. Indeed qλ/log n and its derivative in H/√q approach the function θ_n v²+1/(3v²) and its derivative uniformly there. The function P(y)/y² has derivative with sign given by 1−2log(√π y)+2y⁴/m, negative from 2 through H for large n. To see the latter, the expression first decreases and then increases, with both endpoint values negative. Thus p is positive below H down to 2, with a simple zero at H.

After dividing F_n by T we recover uniformly the function F of TWO-213 at v=H/√q and θ_n. This follows by scaling y by √q, bounding the scaled integrand uniformly and first excluding an arbitrarily short interval near zero. The limiting minimum is strictly interior and unique for each parameter. Hence every minimizing H is interior for large n and H/√q−M tends to zero, by subsequences and compactness. Differentiating the action at an interior minimum gives

    n=2∫₂ᴴ y²/√p(y) dy.

Follow y′=√p(y) from 2 to H and reflect across the maximum. The duration B=2∫₂ᴴ dy/√p(y) has order L. The curve has mass n and

    ∫₀ᴮ [(y′)²+P(y)] dx = F_n(H),     2y″=P′(y)−2λy.

Here and below the estimates are uniform on the given compact parameter range. For a small fixed b>0, p(y) is comparable to log y on [2,b√q], since λ=O(log n/q) and y²/log y increases there. From b√q to H it is comparable to (log n)(H−y)/√q, by the scaled limit with simple root and uniform derivative near that root. These estimates give the duration assertion, show y grows at least linearly with distance to the nearer end up to an additive constant (H has order √q), and yield

    |y′|≤C√(log y),   |y″|≤C(1/y+y log n/q),
    ∫ y^(−2) dx=O(1),    ∫ |(y²)″| dx=O(T).

In the last inequality use the differential equation and bounded scaled peak. Also ∫ |(P(y))″| dx=O(1), with derivatives here taken in time. Indeed |P′(y)|≤C(1/y+y log n/q), |P″(y)|≤C(1/y²+log n/q), and ∫ (y′)²/y² dx≤2∫₂^∞ C√(log y)/y² dy. Terms involving (log n/q)²∫ y² are O(T²/n)=o(1).

### TWO-239. Integer sampling costs only a bounded amount

Round B to its nearest integer J and let r=J/B. On [0,J] take Y(x)=r^(−1/2)y(x/r). Its mass remains n. Its energy differs from F_n(H) by O(1). In detail its energy as a function of r is

    r^(−2)∫(y′)² + r∫log(√π y) − (rB/2) log r + r^(−1)∫y⁴/m.

The second derivative is O(T) near one. The first derivative at one is bounded, since by (y′)²=p(y) it equals ∫[−(y′)²−y y″] = −[y y′]₀ᴮ. The endpoint slopes are bounded. Hence the change is O(1/L+T/L²).

Sample Y at the J unit-cell centers. The sum of squared samples differs from n by O(T) by the midpoint error bound using ∫|(Y²)″|. The analogous potential sum differs from its integral by O(1). Both derivative integral estimates of TWO-238 persist under this small rescaling. Multiply all samples by the same factor to restore squared sum n. The factor is 1+O(T/n), so the energy cost is O(T²/n) using the explicit potential and the bound ∫(Y′)²=O(T). Before that multiplication the sum of squared differences between consecutive samples is at most ∫(Y′)² by Cauchy–Schwarz.

Round the squared samples down and distribute missing units among distinct sites. Their minimum stays at least two eventually. In root coordinates each error is O(1/Y_i), with Σ 1/Y_i²=O(1) by linear growth from the ends. The potential changes by O(1) using the bound on P′. The energy of the errors alone is O(1). For the cross term sum by parts. The two outer first differences are O(1). Each interior second difference is bounded by the integral of |Y″| over the two incident unit intervals. On those intervals Y is comparable to the central sample by the first derivative estimate, so summing the products with 1/Y_i costs O(∫ [1/Y²+log n/q])=O(1). This last step avoids the growing error from a global Cauchy–Schwarz estimate on the cross term.

For the resulting integers apply TWO-226. The two ends have bounded size and the losses for visiting both halves sum to O(1), since the lengths grow at least quadratically with distance to an end and m≫q. For internal edges use the upper estimate of TWO-232. The harmonic mean does not exceed the geometric mean, so its log term is paid by averaging the two log potentials. Likewise ab/m≤(a²+b²)/(2m). The Stirling errors sum to O(1) by the reciprocal bound. The finite rising-product errors are O(n/m+nq²/m²)=o(1). This establishes the bounded-error upper estimate.

### TWO-240. A local passage inequality for the lower bound

Take a minimum pair. By TWO-216 and its uniform-convergence argument on convergent parameter subsequences the largest root length H among long cluster lists satisfies H/√q−M→0. The discarded height threshold in that argument is o(√q), and at least one retained list is active. Hence this H is allowed in TWO-237. Fix λ,p using this actual H.

We detail the charge for a comparable edge of lengths a,b, now writing x=√a, y=√b, x≤y and Δ=y−x. With H(l) denoting the sorted pair count of TWO-214 only within this identity,

    D_m(a,b)=G(a,b)+[D_m(a,a)+D_m(b,b)]/2,
    G(a,b)=log H(a+b)−[log H(2a)+log H(2b)]/2.

The identity includes the continuous convention. At each k the diagonal D_m(k,k) is at least

    P(√k)+c/k−C(k/m+k³/m²)

for all sufficiently large k by Stirling with the 1/(8k) central-binomial correction and TWO-214. The finite remainders over all lists total o(1) since k=O(q) and their sum is at most n+1. The positive c/k pays the exponentially small log costs of incident local tests from TWO-194–196. More explicitly each such test is charged to a participating shortest list, with bounded multiplicity. A test meeting an unbalanced join can instead use a fraction of its linear allowance, and tests at either free end use the end surplus. Strip losses at comparable joins use the end allowance as before. Take fixed K large enough for these comparisons. Thus after subtracting λ(a+b)/2 we retain at least

    G(a,b)+[p(x)+p(y)]/2

apart from the summable finite remainders. This is nonnegative. The unbalanced gains and end surpluses still retain a fixed positive multiple of their lengths after the analogous subtraction since λ=o(1). All short samples, omitted inputs and tips together number O_K(T), hence subtracting λ for each costs o(1). The half weights at joins and ends count each retained list exactly once.

We claim that for a fixed sufficiently large C₀ and B₀, the last display dominates

    2∫ₓʸ √p(v) w(v) dv,    w(v)=max(0,1−C₀ log(v)/v²) for v≥B₀,

with w zero below B₀. To check this, G≥cΔ² by the discrete midpoint bound in TWO-219. Also p(v)≤C log v throughout the interval. Thus Δ≥C₁√(log x) suffices directly with C₁ large. Otherwise, for large x,

    G ≥ Δ² [1−C₂ log(x)/x²].

Indeed the negative derivative of the log increment of H at s is 1/(s+1)−1/(m+s−1), omitting the second term for permutations. Across the two halves of [2a,2b] its weighted average has symmetric weights about the midpoint shifted by −1/2 (sum the b−a successive increment differences at distance b−a). Jensen for the reciprocal gives the bound

    G ≥ (b−a)² [1/(a+b+1)−1/(m−1)]/2.

For the last estimate with Δ small use (x+y)²=2(a+b)−Δ² and x⁴/m=O(log x), uniformly since x≤H. The continuous case drops the last reciprocal.

The average of p along [x,y] differs from the endpoint average by at most C Δ² log x/x² using |p″(v)|≤C log x/x² there. Thus the retained expression is at least (1−C₃ log x/x²)Δ² plus the integral average of p. Apply the arithmetic-geometric mean inequality and then concavity of the square root. This gives the claimed discounted integral by comparability, enlarging C₀ if needed. At Δ=0 the claim is immediate. B₀ can be taken large enough that all comparable edges meeting its support satisfy these estimates.

### TWO-241. Only two passages need to be charged

An unbalanced edge can pay the same discounted integral between its root heights by its linear allowance, because ∫₂ʸ √p(v)dv≤C y√(log y)=o(y²). Each cluster end can pay the integral down to 2 in the same way. Increase B₀ depending on the fixed K to ensure these statements, leaving shorter edges below the cutoff free. Follow the cluster containing H from its first end through its maximum and back to its last end. The absolute passage costs cover every height above B₀ twice. Other clusters retain nonnegative charges up to the already summed errors. The total missing part of these two passages is bounded independently of n by a constant plus

    C∫_{B₀}^∞ (log v)^(3/2) v^(−2) dv < ∞.

Adding back nλ now gives the lower bound F_n(H)−O(1), hence at least the minimum minus O(1). This completes TWO-237. The discount was applied to the height integral before taking the two passages, so repeated small oscillations do not multiply the error.

## TWO-242. No initial peak estimate is necessary

The minimization in TWO-237 can be performed on the whole decreasing branch of λ. It has exactly one stationary point, a global minimum there. The following assertion about the scalar model holds for every real n>0 and m≥64 or m infinite. The spacing theorem still uses n→∞ and bounded θ_n.

Write h=H⁴/m and C=log(√π H). Start at H=2 and continue until h=C−1/2, or to infinity for continuous ranks. The endpoint exists uniquely in the finite case by the sign and derivative of h−C+1/2. Set v=√(1−y²/H²), b=√(1−4/H²) and

    E(v)=C+log(1−v²)/(2v²)−h(1−v²),

using the limit E(0)=C−1/2−h. Then p=v²E, and

    mass(H)=2H³∫₀ᵇ √(1−v²)/√E dv,
    B(H)=2H∫₀ᵇ 1/√((1−v²)E) dv,
    F_n(H)=nλ+4H∫₀ᵇ v²√E/√(1−v²) dv.

The mass is strictly increasing. At fixed v its integrand including H³ has logarithmic derivative in H equal to

    3−[1−4h(1−v²)]/(2E).

If the numerator in brackets is positive, put s=√(1−v²). Then E=log(√π y)+s² log(s)/(1−s²)−h s²≥log(2√π)−1/2−1/4>1/2, using −log r≤1/r−1 at r=s². Otherwise the derivative is at least three. The integration interval also grows. The mass starts at zero and diverges at the far endpoint. In finite width this follows from E(v)≤E(0)+h v² near zero with E(0) decreasing to zero at the endpoint. In continuous ranks use E≤C on a fixed interior interval. Since F_n′=λ′(n−mass), the unique crossing is the desired global minimum. The interior optimizer of TWO-238 is therefore this crossing.

### TWO-243. Enclosing the action with SAMcalc

Run python3 -B action.py. The engine's integrate accepts a supplied fourth-derivative bound for Simpson quadrature. The following additional composition uses a high-order rule with a complex-disk bound, since the required adaptive rule is absent from the menu. The height bracket is proposed by floating Simpson integration only. Every endpoint test and reported integral enclosure uses 60-trit TernaryBall arithmetic, native_pi, native_log, sqrt, balanced_sum and balanced_series.

Set d=1−2/H and substitute y=H(1−x), x=d t², 0≤t≤1. Then p=x W(x), where

    W(x)=(2−x)[C−h(1−x)²] + log(1−x)/x.

Take the removable ratio at zero to be −1. Integrate the three functions (1−x)²/√W, 1/√W and t²√W. Multiply by 4H³√d, 4H√d and 8H d^(3/2) respectively and add nλ to the last. These give mass, duration and action. W is concave on the interval, since (2−x)(1−x)² is convex and −log(1−x)/x is the integral of 1/(1−s x) for s from zero to one. Therefore the lower bound l from both endpoints of a panel [a,b] in t holds throughout it.

Use disks of radius R=2(b−a) about each real point in the panel. Write x_a=d a² and x_b=d b². The complex change in x is at most D=R(2b+R). Bisect until D<(1−x_b)/2 and

    D[C+8h(1−x_a)] + D/(1−x_b−D) ≤ l/2.

This bounds the change in W. For the cubic factor use |1−x_complex|≤1.5(1−x_real) and expand the change of the two factors. For the integral representation of the log ratio the change is at most D/(1−x_b−D), by integrating 1/(1−s x_real)² and bounding the relative denominator change. Thus W stays in the right half-plane, has modulus at least l/2 and at most 3C. On each disk the three functions have moduli at most 3√(2/l), √(2/l), 4√(3C).

On each panel integrate the interpolation polynomial through k=24 equidistant nodes including endpoints. Rational weights integrate all monomials of degrees 0…23 by exact checks. For any one of the functions with disk bound A, Cauchy's derivative estimate and the real interpolation remainder give pointwise error at most

    A k! / [2(k−1)]^k.

Indeed the nodal distance product is at most k! times the mesh to the kth power, by bounding distances on each side by successive mesh multiples. Multiplying by panel length encloses the integrated remainder. The code applies this absolute tail inside balanced_series. Its printed evaluation count is the number of distinct real nodes in the cached panel traversal.

### TWO-244. What 4096 letters cost in the scalar model

The endpoint masses straddle n for all four inputs in action.txt. At H₋ and H₊ in that order, write λ₋,λ₊ and mass₋ for the corresponding quantities. Since F_n′=λ′(n−mass), the minimum lies between

    F_n(H₋)−(λ₋−λ₊)(n−mass₋)     and     min(F_n(H₋),F_n(H₊)).

| Ranks | Enclosed minimum of F_n | Nodes per endpoint | Measured log excess for the TWO-227 design |
|---|---|---:|---:|
| Continuous | [117.054007906,117.054007907] | 484 | 118.987498 |
| 29524 | [142.041919037,142.041919038] | 852 | 142.750146 |
| 9841 | [181.704789194,181.704789195] | 1519 | 181.338491 |
| 3280 | [262.603841765,262.603841766] | 3589 | 259.552524 |

The last column uses actual integer histories from archdesign.txt. It crosses from above to below the modeled action. The enclosures concern the scalar action only. TWO-237 identifies the asymptotic precision of that model.

## TWO-245. One precision law for every growing alphabet

The bounded-error estimate can be made uniform even when the histories last arbitrarily long. For finite m let Y>2 minimize P(y)/y² over y≥2 and write g=P(Y)/Y². Let g_m=log(4/β_m), using the exact optimal period rate. Define

    A_m(n)=min_H F_n(H) − ng

on the branch in TWO-242. Then for n,m→∞ without a restriction on their relative growth,

    log(β_m^n δ_n(m)) = A_m(n)+O(1).

Equivalently add n(g_m−g) to the action in TWO-237 when estimating log(4^n δ_n). For permutations take g_m=g=0 and β=4. At extreme lengths this subtraction matters. Only the middle needs the exact periodic rate. The ends can be treated by the same smooth scalar calculation throughout. The following argument also shows when the action can be replaced by its infinite-duration value.

### TWO-246. Bulk accuracy and saturation of the smooth model

Use l=log m, R₀=Y/√l and N=Y²R₀ l² for this proof. The defining relation is

    Y⁴/m=log(√π Y)−1/2,     Y²∼√(m log m)/2.

It follows by taking logs, since the positive root above 2 diverges and its logarithm is asymptotic to l/4. For lists with k≤2Y² and sufficiently large fixed lower cutoff, the diagonal expansion and the exponentially small pure-test loss of TWO-191–192 give

    k log(4/b(m,k)) ≥ P(√k)−C k l²/Y⁴.

Indeed the positive Stirling correction absorbs the exponential loss and the remaining error is O(k/m+k³/m²). Near Y² this estimate also holds in the reverse direction with an error O(l²/Y²). Since every best k is asymptotic to Y² by TWO-201, comparing it to the nearest integer to Y² yields

    |g_m−g|=O(l²/Y⁴),    |k_best−Y²|=O(√l).

For the length estimate, the second derivative of log(√(π k))/k+k/m in k is bounded above and below by positive constants times l/Y⁶ near Y², by differentiation. Note N l²/Y⁴=o(1). Thus TWO-237 already gives TWO-245 along sequences with bounded θ_n.

Consider now n/(Y²R₀)→∞, equivalent to θ_n→∞. Write H for the stationary height of TWO-242 and d=1−H/Y. For y between Y/2 and H one has

    p(y) ≍ l [(1−y/Y)²−d²].

Here ≍ means bounded above and below by fixed positive multiples. Indeed the negative derivative of P(y)/y² equals 2[log(√π y)−1/2−y⁴/m]/y³. The bracket is comparable to l(1−y/Y) on this interval by its derivative. Multiply its integrated estimate by y². In the present regime H/Y tends to one. To check that claim first use the same comparison at the test height H=(1−ε)Y for fixed 0<ε<1/4. Below Y/2 at these heights p(y)≍log y by comparison first up to a small fixed fraction of Y, then by the scaled formula on the remaining compact range, where p/l tends to a strictly positive function. Thus the mass at the test height is O_ε(Y²R₀). Monotonicity gives the claim and the same low-height bounds hold uniformly as H/Y approaches one.

The high part of the mass integral now has order Y²R₀ log(1/d) by integrating 1/√(s²−d²) in s=1−y/Y. The low part is O(Y²R₀), splitting at √Y if needed. The duration B has order n/Y². In particular d≤C exp(−c n/(Y²R₀)). The subtracted minimum increases with n since every slope λ−g is nonnegative. It satisfies

    0 ≤ S_m−A_m(n) ≤ C Y√l d²(1+log(1/d)),
    S_m=4∫₂^Y √(P(y)−g y²) dy.

For the first inequality take H tending to Y in the minimization. For the second, drop the nonnegative (λ−g)n, integrate the missing last segment using the double-root estimate, and on [2,H] bound the difference of square roots by (λ−g)y²/√p(y). Here λ−g=O(l d²/Y²). Consequently A_m(n)=S_m+o(1) uniformly for n≥N/3. The leading S_m is consistent with TWO-218 since scaling by Y gives limiting integrand (1−s²)/2 after division by √l, 0<s<1.

### TWO-247. A lower estimate independent of middle length

Assume θ_n→∞. Use the pure-rate bookkeeping of TWO-219 on a minimizing pair. Its cost is O(Y√l) by TWO-218. Deleted letters, short samples, tips and the input adjustment together have total size O_K(Y√l). The highest list root Z is at least (1−o(1))Y by TWO-220 and TWO-246. Choose

    H₀=min(Z,Y),    D=C l²/Y⁴,   Λ=max(0,P(H₀)/H₀²−g−D)

with C large enough for the diagonal lower bound in TWO-246 after subtraction of g_m. Choose H₁≤H₀ on the decreasing branch by P(H₁)/H₁²=g+D+Λ. Thus H₁/Y→1. Define p₁(y)=P(y)−(g+D+Λ)y² up to H₁, and zero above. For every retained list,

    V(k) ≥ Λ k + p₁(√k).

Below H₁ this is the diagonal estimate. Above it, if Λ>0 then all roots are ≤Z=H₁, so there is nothing to check. If Λ=0 use V≥0. For the other samples Λ=o(1), so the positive charges of TWO-219 cover their Λ cost, retaining positive fractions of the end and unbalanced allowances.

Apply the passage calculation of TWO-240–241 with p₁. Comparable edges meeting [2,H₁] have larger height at most √2 Y, so the same increment bounds apply with y⁴/m=O(log y). On the rest there is no required passage. The truncation of p₁ to zero makes an upward jump of its derivative at H₁. This preserves the required one-sided trapezoid estimate since adding a quadratic of sufficiently large curvature makes the function convex on the edge. The comparable unequal-join error of TWO-219 is exponentially small in the lesser length, absorbed by the discounted squared difference since Δ²≥c/x² on unequal integers at comparable height x. Equal joins have zero error. End, unbalanced and cutoff arguments are unchanged. Thus with n′=min(n,N),

    log(β_m^n δ_n) ≥ n′Λ + 4∫₂^H₁ √p₁(y) dy − O(1)
                    ≥ A_m(n′)−n′D−O(1).

Indeed the sum of all linear charges pays nΛ up to a bounded endpoint adjustment, and the integral is the action at a permissible trial height after subtracting the linear part. Since n′D=o(1) and saturation applies when n>N, this gives the desired uniform lower bound. In particular no small per-site approximation error was multiplied by an unbounded duration.

### TWO-248. Sampling through the onset of the plateau

For θ_n→∞ with n≤N use the upper construction of TWO-239. Here are uniform bounds where the previous compactness estimates need adjustment. Duration B is between order R₀ and O(R₀ l²). On the part below Y/2, p≍log y, so the earlier linear growth and integrability estimates apply from each end. On the rest y≥Y/2 and |y′|≤C√l. Hence ∫ dx/y²=O(1), ∫ |(y²)″| dx=O(B l) and ∫ |(P(y))″| dx=O(1). For the last estimate use |y″|≤C(1/y+y l/Y²), ∫(y′)²/y²=O(1) as before, and B l²/Y²=o(1). The same reciprocal bounds hold at midpoint samples.

The time adjustment costs O(1/B+l/B). The mass scaling factor is 1+O(B l/n)=1+O(l/Y²), so its energy cost is O(B l²/Y²)=o(1). The summation by parts and potential rounding estimates require only O(1+B l/Y²)=O(1). The rising-product errors total O(n/m+n Y⁴/m²)=o(1). Finally n|g_m−g|=o(1). Thus the constructed pair achieves normalized cost at most A_m(n)+O(1) throughout this range.

### TWO-249. Inserting any number of exact periods

If n>N choose an integer n₀ between N/2 and N/2+k_best+1 congruent to n modulo k_best. Construct the preceding trial at n₀. The two center lists straddling a nearest internal join both have lengths Y²+O(l+Y²/B). Indeed d is exponentially small in l², the curvature near the top is O(l/Y), the two samples lie within bounded time of the top, and the mass and time rescalings change their squared heights by O(l+Y²/B). Here Y²/B=O(Y/l^(3/2)), so the error is o(Y), sufficient for insertion. The stronger O(l) accuracy requires a change to the rounding argument, given separately below.

Insert (n−n₀)/k_best copies of k_best at that join. In the bound for the pair numerator keep the internal tests between pure middle variables, dropping all others as in TWO-221. In the scalar denominator keep the links in the middle, requiring both halves at its two outer lists and on all outside lists. The unchanged outside estimates are exactly those already used for the n₀ construction. Regrouping just the inserted pure middle into constant circles changes log acceptance by O(1), since only boundedly many boundary tests are changed per copy. Concretely for p inserted lists there are p scalar variables and p−1 internal paired variables. Compare with p pure paired variables by adding a dummy independent variable with no tests, then restore its two incident tests and the closing scalar link, dropping the two scalar endpoint restrictions. TWO-194 bounds these log costs uniformly. The resulting pure factors give exactly −p k_best log β_m in log gap after passing to repeated copies.

In base counts the extra boundary ratio is H(a+k_best)H(k_best+b)/[H(a+b)H(2k_best)], with a,b the adjacent center lengths and H the strict sorted count. Its log is G(a,k_best)+G(k_best,b)−G(a,b)=O((l+Y²/B)²/Y²)=o(1) by the increment bound. Thus the inserted portion costs O(1) after normalization regardless of its length. By saturation A_m(n₀) and A_m(n) differ by o(1). This completes the upper estimate and TWO-245. An unbounded error sequence could be selected with errors tending to infinity, then restricted either to bounded θ_n or to θ_n tending to infinity, contradicting the corresponding estimate.

### TWO-250. Optional center accuracy

Global time rescaling in TWO-249 costs O(Y²/B) in center length. To obtain O(l) accuracy instead use a local deformation.

Leave the middle unchanged. Stretch only an interval of length R₀ at the first end, adjusting its duration by at most 1/2 to put the total on the integer grid. Use the mass-preserving map x→x+ε f(x/R₀), where ε is the signed duration change, f rises smoothly from zero to one with first three derivatives bounded and zero at both ends, then stays one. Divide the height by the square root of the time Jacobian. For example integrate a positive multiple of s³(1−s)³ on [0,1] normalized to integral one. This preserves mass exactly and changes no height beyond that first interval. The first variation of the energy is bounded by the endpoint terms because the original curve satisfies the stationary equation and the mass is constant. More explicitly for a displacement b=f(x/R₀) the variation at fixed time is −b y′−b′ y/2. Integrating by parts in the action with integrand (y′)²+P(y)−λy² leaves the boundary term [2y′(−b y′−b′ y/2)+b((y′)²+p)] at the two ends, zero by the first integral and b′=0 there. The second derivative of energy in ε is O(l/R₀) by changing variables back to x. The kinetic integrand becomes (y′−y J′/(2J))²/J² for J=1+ε b′. The potential becomes J log(√π y)−J log J/2+y⁴/(m J). Use |b^(i)|=O(R₀^(−i)), y=O(Y), |y′|=O(√l) on the affected interval. These bounds also preserve the derivative estimates for sampling since the extra curvature is O(√l/R₀²+Y/R₀³). Thus this version of TWO-248 gives the asserted O(l) center-length accuracy after restoring the midpoint mass and rounding.


## TWO-251. The central pattern extends to within a bounded distance of both ends

Take pairs whose gap is at most a fixed factor times the minimum. Use the stripped comparison of TWO-161. As n,m→∞, including permutations, all but O(1) of its samples form **one** sequence of long monotone lists joined by single opposite steps, after a possible reflection of ranks. The adjoining lengths inside this sequence are comparable within a factor of two. The initial N and both exterior sample counts are bounded. Constants can depend on the allowed factor. In particular the original two words have a common chronological suffix of length n−O(1).

We give the details because keeping the bounded parts of the calculation will matter below. The comparison can be taken to be an actual pair of histories. For N=1 the entering f is the seed. For N≥2 it is obtained from the seed by N−2 letters B followed by A, up to scale. Applying C to uniform gives the seed. The two original competitors hence give a pair from this construction with gap no larger, and every constructed pair of the specified total length is available for the minimum. The extremal common comparison path has n−N+2 samples. Any prescribed up/down comparison directions can be used: with the output rank orientation fixed at one end, the other orientations at successive vertices are fixed by the desired directions, and each A toggles orientation while B preserves it. More precisely the output orientation of each comparison sets its direction and the input orientation of the first sets the initial reflection. A global reflection of the entire unfolded path is harmless when accompanied by the corresponding change of initial reflection, since the final absolute rank gap is invariant.

Use convergent parameter subsequences as in TWO-245. In the bounded regime the cost is within O(1) of the minimum action. All height and length bounds in TWO-215–216 and TWO-240 still hold, since the scaled excess has the same limit. In the other regime TWO-219–220 and TWO-247 apply unchanged. In either case the passage lower bound has **at most O(1) slack**, including the integral lost to the discount. The following charges may all be retained simultaneously.

1. Positive fixed multiples of N, the number of short samples, the number of tips, the deleted comparisons, the sum of end lengths and the sum of lengths incident to unbalanced joins. This follows by retaining a small fraction of each linear allowance before choosing the high cutoff B₀. The strict tip balances of TWO-201 permit this, including rolled-back tips by their disjoint short gains. For the bounded regime use the positive log(4/3) input charge of TWO-215. The subtracted linear price per sample tends to zero in either regime.
2. All passage beyond two required traversals of the discounted height interval. In the bounded case the upper endpoint is the actual maximum, in the other case H₁ from TWO-247. Count cluster ends as steps from or to height 2. All traversals above the required upper endpoint can be ignored.
3. On any fixed bounded height interval above the list cutoff the local charges before passage subtraction have a positive lower bound per list as n,m grow. More quantitatively the number of lists with root length ≤A is O(1+A√(log A)) for each sufficiently large fixed A and all sufficiently large n,m depending on A. To see this, retain passage only above 2A, forfeiting O(1+A√(log A)) in total required passage. Each comparable edge touching such a list then has both heights below 2A, and pays at least a positive constant by the log potential, since the linear price tends to zero. The slack bound and item 1 account for all other such lists.

These bounds are simultaneous in the sense that items 1 and 2 use a fixed cutoff, and item 3 follows by discarding part of item 2 below 2A. Constants in the displayed order estimate are independent of A. The bounds can be used along any fixed convergent parameter subsequence.

There must be a cluster reaching the required upper endpoint, which diverges. Any other cluster reaching an arbitrarily high fixed level would force extra passage with unbounded cost. The highest cluster cannot return below a fixed level A after reaching 2A and then reach 2A again for arbitrarily large fixed A, by the same extra passage charge. Unbalanced joins have bounded incident lengths by item 1. Choose A large enough to exceed their heights and to preclude a return through [A,2A]. Between the first and last hits of 2A all joins are comparable, and all omitted samples total O(1) by item 3. Deleted lengths are eventually zero since each deletion would cost at least 20m comparisons. This gives the asserted structure.

### TWO-252. Cutting at a high but fixed list

Here and below limits with a cutoff A are taken first along growing n,m and then as A→∞. On each side of the highest point take the first list reaching root length A from the outer end of the dominant cluster. Call the two list indices i,j. The crossing heights lie in [A,√2 A] and their immediate outward neighbors have heights at least A/√2. Indeed all such joins are comparable by TWO-251. No list between the cuts can drop below A/2, since two passages through [A/2,A] in addition to the required ones would exceed the bounded slack. The outside of these cuts has bounded size for fixed A, with O(1+A√(log A)) lists. Their total sample count is O(1+A³√(log A)) for the same reason. By increasing A these cuts can be chosen with an arbitrarily large fixed number of long lists before them at each end. Their distance apart tends to infinity since the maximum diverges and joins are comparable.

Use ranks increasing along the dominant cluster. Denote by a,b the sample lengths of the two cut lists. For clarity use normalized counts, dividing by m per scalar rank and m² per pair of ranks. Use the integral convention for permutations. Write S and H with the same normalizations in this argument. They cancel in all ratios D_m,G. Define B=β_m including B=4 for permutations and

    D_B(k,l)=(k+l)log B/2 + log H(k+l) − log S(k) − log S(l).

For each scalar path drop the fall entering i and the fall leaving j. For the pair path use the variables Z from TWO-194. Drop the two tests at chains i and j, namely those between Z_(i−1),Z_i and between Z_(j−1),Z_j. This leaves a central count with ordinary sorted scalar lists i through j and all internal scalar links, and paired variables Z_i through Z_(j−1) with all intervening tests. Define its central log contribution by

    C_mid = Σ_{r=i}^{j−1} D_B(k_r,k_(r+1))
             + log Pr(internal pair tests) − 2 log Pr(internal scalar links).

For the exterior numerator keep both ranks before i and after j, the high list at i and the low list at j. Retain all their tests, including the strict splits of the two outer paired variables, and the initial and final weights in TWO-161–162 with the actual forecast factor at the finish. Let W_out be this product of exterior integrals. Write V_out,1 and V_out,2 for the scalar exterior integrals on the samples strictly before i and after j with the respective initial weights. Put s equal to the total of those exterior scalar sample counts. The exterior contribution is

    C_out = [s+N−2+(a+b)/2]log B + log W_out
            − log(V_out,1 V_out,2) − log(S(a)S(b)).

Direct multiplication gives C_out+C_mid for the normalized log gap after deleting just those four test locations. In particular each cut list has half its mass charge outside, and the two missing scalar factors S(a),S(b) occur in C_out. This formula makes no approximation to the exterior tests or endpoint weights.

### TWO-253. Restoring the cut tests

For these exteriors the difference between the actual normalized log gap and C_out+C_mid tends to zero as A grows, uniformly in sufficiently large n,m for fixed A. This remains true if the interior is replaced by any comparable-list path with the same two cut lengths and all heights ≥A/2. To justify the assertion one must control the effect of conditioning on an entire exterior or an arbitrarily long interior.

Inside, use the independent scalar or paired lists. Their local failures have exponentially small probabilities by TWO-194–196. Conditional on all the internal tests, a given end variable departs from its prescribed ramp with probability at most twice the original exponential bound. Indeed one may delete the incident tests in the conditioning, leaving independent events, and restore them by the conditional estimate in TWO-194. The relevant length is at least A²/4.

Outside, take as reference measures the independent uniform scalar sorted lists or the paired sorted blocks Z on the outer parts of the dominant cluster, with their one free lane at each outer extremity. For the other samples use independent uniform ranks (two ordered ranks for the pair). Only boundedly many samples lie outside this cluster by TWO-251, independently of A. The exterior acceptance probability with its weights is bounded below by

    exp(−C(1+A√(log A))).

Here are details of this weaker bound which suffices at a cut. For pairs restrict any unbalanced joins as in TWO-195 and the two outer ends as in TWO-200 with their prescribed tips. The costs of changing their base measures are bounded independently of A, since all incident lengths and end lengths there are bounded by TWO-251, and comparable neighbors also have bounded length. On the bounded external samples the short and tip construction in TWO-207 and TWO-215 gives positive measure with a lower bound independent of width, including the weights since N is bounded. If another bounded cluster occurs there, use its own restrictions as well. All remaining paired variables can be required to follow their ramps in the permitted tolerances independently at a cost bounded per list by TWO-194. They meet all the remaining tests, including at the outer end. This argument uses the prescribed splits also at the last exterior Z variable adjoining the cut. Its two lengths are comparable. For scalar paths one may simply use the low lane of these same admissible exterior pairs up to the last complete exterior list, on each side, after unfolding. In doing so one must account for its distribution. An alternative giving a direct bound is to force each independent sorted list in the rising cluster to span from below 1/5 to above 4/5, with its outermost sample separated from its exterior tip. Assign the entering valley tip in (0,1/20), the exiting peak tip in (19/20,1), and restrict the first and last cluster lists to (1/20,19/20) as needed. Those lists have bounded lengths. The bounded remaining exterior paths can be assigned distinct ranks in fixed open subintervals respecting their comparisons, placing valleys below and peaks above all neighboring interior ranks. This is possible by ordering a finite path with no directed cycles, with the two specified extremal tips placed first or last as applicable. The initial scalar weight remains positive with a uniform lower bound by keeping the chosen intervals inside (0,1). Each intervening large list spans the two required bands with probability bounded below, by the same concentration estimate. This gives the stated lower bound independently for each scalar path.

Consequently a departure from the ramp on a variable immediately outside a cut has conditional probability at most

    C exp(−c A² + C(1+A√(log A))).

The weight functions are bounded by one. For all the cut data the exterior reference variables next to the cuts have their full unmodified distributions. With all adjacent ramps present, the missing tests pass automatically by TWO-196. A union bound and taking logarithms gives the claimed vanishing error, denoted ε(A). For fixed exterior data all the integrals in C_out have continuous limits as m→∞ by finite-dimensional Riemann sums. Equality boundaries have zero volume, the input formulas of TWO-161 converge uniformly at bounded N, and positivity follows from the acceptance bounds.

### TWO-254. Interior cost between two prescribed high lists

Write

    J(z)=2∫₂ᶻ √log(√π v) dv,     D_end=J(√a)+J(√b).

For the near-minimal paths in TWO-252,

    C_mid ≥ A_m(n)−D_end−ε₁(A)−o(1),

where ε₁(A) tends to zero, o(1) is with fixed A, and for permutations A_m(n) means min F_n. Indeed the normalized mass counted by C_mid is n−O_A(1). In the bounded regime use TWO-240 with the central maximum. The missing linear mass subtraction is o(1) since the price tends to zero. Only comparable edges occur. Their internal pair-test costs are absorbed by the diagonal correction, with each interval endpoint receiving half a diagonal. Scalar links can be dropped for the lower bound. Apply the discounted passage from each cut to the maximum. The lost integrals up to the two cut heights tend to D_end for fixed A. The remaining discount costs at most a constant times ∫_{A/2}^∞ (log v)^(3/2)/v² dv.

In the long regime the same reasoning uses TWO-247. The pure comparison for this central path deserves one adjustment. Normalize the acceptance probabilities first. To regroup into constant circles, at an unequal join change the corresponding paired variable to a pure one after omitting its incident tests. At the two cut lists there is a missing boundary test or variable. Make an even number of copies and use half multiplicity for each endpoint list, exactly as in the sum of the D_B terms. For specificity, order each alternate copy in reverse, reflecting ranks and exchanging low and high. Concatenate at shared equal endpoint lists, so the cyclic list has exactly the desired multiplicities. All paired variables are then present, with only the tests at the identified endpoints to restore. For the scalar probabilities the end variables of consecutive copies were originally separate. Omit the two links touching each pair of end variables before identifying them, then restore those links. The cost of the changes in log acceptance is O(exp(−c A²)) per copy by TWO-194. Pass to many copies and use TWO-196. Unequal joins pay the exponentially small comparison costs by the same discount as in TWO-247. The half V charges at the two endpoints give the required linear price and trapezoid terms. The upper height H₁ tends to infinity, and the low part of p₁ converges to log(√π v) on each fixed interval, so the same D_end is lost. This establishes the inequality in both regimes.

### TWO-255. Replacing the entire interior

Conversely, given the two cut lists from TWO-252 and the fixed exterior data, for **any** new sequence of growing widths and lengths, including permutations, there are interiors with

    C_mid ≤ A_m(n)−D_end+ε₂(A)+o(1),

where ε₂(A)→0. The exterior data specify the integer sum n−s−N+2 of the central list lengths including both cut lists. They do not constrain the number of internal comparisons beyond this sum. We give the sampling argument to the vanishing accuracy needed here.

Take the stationary arch for n and remove the initial and final pieces from height 2 up to the two prescribed heights. For fixed A the durations and masses removed are bounded in n,m. The energy removed converges to D_end since along either passage the energy integrand is 2p+λy² and λ→0. Apply this first with bounded θ_n or with θ_n→∞ and n≤N_bulk, where N_bulk=Y³(log m)^(3/2) is the threshold of TWO-246. Use integer time **between** cut lists, choosing the nearest integer to the remaining duration. Keep the two endpoint values exactly. A mass-preserving local deformation as in TWO-250, with zero derivative of the displacement at the ends, changes the energy by o(1). Use an interval of length R₀ at the first end in the long regime, or a fixed small fraction of L in the bounded regime. The same estimates apply with Y, l replaced by √q, log n in the latter case. The first variation still vanishes, since (y′)²=p at both cut heights.

Sample at the integer vertices including both endpoints. Kinetic energy is bounded above by the integral. The sum of potential values with half weights at the ends differs from its integral by ε₂(A)+o(1) by the trapezoid bound. More explicitly the derivative estimates of TWO-238–239 and TWO-248 now use

    ∫ dx/y² + Σ 1/y_i² ≤ C/A + o(1),
    ∫ (y′)²/y² dx ≤ C∫_{A/2}^∞ √(log v)/v² dv + o(1).

These follow by the monotone passage estimates on the unmodified curve, with the high region contributing o(1) to the first inequality, and by the bounded Jacobian and vanishing derivative of the time adjustment. For the second inequality the extra term from the derivative of that Jacobian has squared integral O(R₀^(−3)) or O(L^(−3)). The integral of |(P(y))″| is thus bounded by a quantity tending to zero in the two limits. The same applies to the sum of Stirling remainders.

The full sampled squared sum differs from the desired integer by O_A(1)+O(B l) in the long case, or O_A(1)+O(T) in the bounded case. This uses the trapezoid mass bound and the two fixed endpoint half weights. Scale only the interior samples by the common factor needed to attain that sum. As in TWO-239 and TWO-248 the energy cost tends to zero, including the two boundary differences where the neighboring values stay bounded for fixed A. Round the squared interior values to integers with sum preserved. In the summation by parts the two endpoint errors vanish exactly, so the kinetic cross term is bounded by C Σ 1/y_i² plus o(1) by the second derivative estimates. The same bound holds for the potential change and the rounding energy. Adjacent lengths remain comparable for large A, since |y′|≤C√(log y) along the arch and the scaling and rounding change relative heights by o(1)+O(1/A²).

Use the internal-edge Stirling upper bound with the half endpoint convention. The log cost of imposing all scalar links is at most CΣ (0.6)^(k_i) by imposing visits to both halves. This tends to zero in the stated order by the reciprocal-sum bound. Pair tests can be dropped. The finite rising-product errors and the bulk replacement n(g_m−g) are o(1) in the stated regimes. The central mass differs from n by a bounded amount for fixed A, so this normalization gives the displayed estimate.

For n>N_bulk apply the construction at n₀ of TWO-249 with the same exterior. Insert exact periods at the central join to supply the remaining samples. The log change from the middle acceptance adjustments in TWO-249 is actually O(exp(−c Y²)), since every changed boundary test involves only near-optimal lengths. The base-count ratio tends to one and saturation holds at both durations. This gives the same estimate for arbitrary new lengths.

## TWO-256. A single limiting constant for all growth rates

In fact there is a real constant C_* independent of the way the alphabet and length grow, including the continuous case, such that

    log(β_m^n δ_n(m)) = A_m(n) + C_* + o(1).

Thus the entire spacing, including its multiplicative prefactor, reduces asymptotically to one universal number, the periodic base and a scalar integral. The convention for the lower endpoint of that integral is fixed at 2 here. The value of C_* remains to be evaluated.

Take a sequence realizing the joint lower limit of the difference on the two sides before adding C_*. It is finite by TWO-245. Choose actual minimizing comparisons by TWO-251. Pass to a subsequence with convergent θ_n in the extended interval including infinity. Fix A sufficiently large in TWO-252 and pass to a further subsequence with the two cut lists, both exterior comparison patterns, initial reflection and N fixed, possible by the size bounds. Write E_A for the limiting value of C_out for these data. This value is independent of the subsequent growth sequence by TWO-253. From TWO-253–254 the joint lower limit is at least

    E_A − D_end − ε(A) − ε₁(A).

On any other sequence, keep exactly these exterior data and use TWO-255. The two original histories can be formed by TWO-251, since the new interior has the required comparison length and orientation. The minimum gap is at most this pair's gap. By TWO-253 its normalized log excess above A_m(n) has upper limit at most

    E_A − D_end + ε(A) + ε₂(A).

It suffices to apply this argument on a sequence realizing the joint upper limit and a convergent parameter subsequence thereof. Sending A to infinity gives equality of the two limits. No stabilization assumption on the discrete endpoint patterns is required. In particular **ratios between growing designs** can use the difference of the actions without knowing C_* when comparing the optimal spacings at two sets of parameters. The relative error in that ratio tends to zero after including the exact bulk factors.

## TWO-257. The ends can be read as covariances

There is a short route to the cut data in TWO-256. Work in the limiting continuous exterior measure. Let X,Y be the first and last sample of the left exterior of r samples, conditional on that exterior's prescribed comparisons and with no initial tilt. Write Z=X or 1−X as selected by the initial reflection. Put h(Y)=(1−Y)^a for the cut list length a. Then the contribution from this end to E_A−D_end is

    log [ 4^(r+N−1) 2^a |Cov(Z^N,h(Y))| / (1−E Z^N) ] − J(√a).

For the right end reverse time and reflect ranks, use its r and a and take

    log [ 4^(r−1) 2^a |Cov(X,h(Y))| ] − J(√a).

Here J is the integral of TWO-254. Indeed for last exterior ordered ranks s<t the extra high list of length a must begin above s and at most t, giving volume [h(s)−h(t)]/a!. This cancels S(a) in TWO-252. The initial determinant is the difference of Z^N. Propagating by the common comparisons and integrating against the final difference gives the absolute two-by-two moment determinant by TWO-161, hence the covariance after dividing out the unweighted mass squared. The tilted scalar mass supplies 1−E Z^N at the left. At the reversed right the gap weight is simply the determinant of 1 and X, and both scalar paths are unweighted. The two powers of four together supply exactly s+N−2 in TWO-252.

Run python3 -B ends.py. The code J(a) takes an integer **squared** height a. It uses 4/√π times the difference of the series Σ x^(j+3/2)/(j!(2j+3)) at x=log(√π y), by termwise integration of the exponential. Once the term ratio is below 1/2 and decreasing, twice the first unused numerator bounds the tail. The four moments are ordinary comparison volumes. Prepend N rises or falls and multiply by N! to supply Z^N, append a rises and multiply by a! to supply h. The absolute covariance uses exact rational subtraction. For left and reversed-right exterior lists (3,10,22) at a=37 and N=1, Z=X, the sum lies in [0.38435485,0.38435486]. Such finite costs depend on the chosen lists.

### TWO-258. Short exterior screens

Run python3 -B endsearch.py. At each cut a=6,10,14,18,22 the search considers exterior sizes r=2,…,12 with the last comparison upwards and N=1,2,3 at the left. Both reflections are tried except for N=1 starting upwards, when X is stochastically below uniform (the conditional weight is decreasing in X), so choosing Z=X maximizes the denominator with identical absolute covariance. Right values use N=1 only. The 11258 trials per cut give the rational minima in the tested family with the log readouts in endsearch.txt. At a=10 both ends select four rising samples. At a=18 the left selects lengths 4,8 and the right 3,8.

Run python3 -B endbeam.py for a wider heuristic retaining one prefix per side per cut. For each a=2,…,120 include single rising lists of sizes 2 through a and extend retained prefixes at max(2,floor(a/3))≤k<a by a list of size k after one fall. Take N=1, Z=X. At a=120 the left candidate uses (5,11,22,38,59,86), the right (4,10,21,37,58,86), with log contributions about 0.72956 and −0.85748. See endbeam.txt. The retained prefix need not minimize after extension. These screens select trial endpoints and do not evaluate the universal constant.

### TWO-259. Designing for both ends

The screens suggest starting at five samples and finishing at four. This changes the word construction. Use a rising chain list summing to n+1 with single falls. Read the n−1 turn letters W by joining B^(k−2) for each list length k with AA. Compare W to AW, so the additional first comparison is a fall. This realizes N=1 and f=1−X. To sample the physical arch in TWO-238, take the first position 0.22 time units into the arch to approximate a squared height of five (initial height two with slope near 1.12), and the last position exactly at the endpoint of height two. Use equally spaced samples with interval count nearest duration minus 0.22. Normalize the sum of squares to n+1, take floors, then distribute the remaining units by decreasing fractional parts.

Run python3 -B enddesign.py. Floating trapezoids on 8192 subintervals of the transformed half passage in TWO-243 propose the lists only. For each integer list in enddesign.txt, sparsecuts.encode computes the two exact probabilities and SAMcalc bounds the log of their scaled difference. The control starts at time zero. The results below are rounded log excesses.

| Letters | Ranks | Offset 0.22 | Offset zero | Minimum scalar action |
|---:|---:|---:|---:|---:|
| 1024 | Continuous | 61.684440 | 61.698394 | 61.784957 |
| 4096 | Continuous | 116.893606 | 116.911595 | 117.054008 |
| 16384 | Continuous | 212.574711 | 212.633423 | 212.774337 |
| 4096 | 29524 | 141.381721 | 141.449830 | 142.041919 |
| 4096 | 9841 | 179.932689 | 180.008994 | 181.704789 |
| 4096 | 3280 | 257.570570 | 257.564900 | 262.603842 |

For the extra action intervals in endmodel.txt run

    python3 -B -c 'from action import bracket; bracket(1024,None); bracket(16384,None)'

At all four 4096-letter inputs both designs improve on the corresponding actual pairs in TWO-227. At 3280 ranks the offset loses narrowly to zero. The finite-rank column of model values shows min F_n without the bulk adjustment, and none of the measured pairs is presumed globally minimal.

## TWO-260. A second, finer alphabet transition

How many ranks are needed to reproduce the continuous minimum spacing to relative accuracy? There are two different scales. A recognizable change of shape starts near m=q²/log n. A fixed **multiplicative** change of spacing can arise much earlier as one comes down from infinite width, at m of order

    n q = n^(5/3) (log n)^(1/3).

Let c_n=n q/m. For n,m→∞ with c_n→c finite,

    δ_n(m)/δ_n(∞) → exp(3c/(2t₀)),    t₀=(6π²)^(1/3).

If c_n→∞, the ratio diverges. In particular convergence to one is equivalent to m/(n q)→∞.

More generally let two sequences have bounded θ_n tending to the same θ and inverse widths differing by (c+o(1))/(n q), with the first inverse width minus the second in this convention. Either width may be infinite. Then the ratio of the first minimum spacing to the second tends to

    exp(c ∫₀ᵗ u_θ⁴ dx).

Indeed the exact bulk adjustment n(g_m−g) tends to zero in this range by TWO-246 (O(n log m/m)). By TWO-256 the remaining unknown constant cancels. Regard the scalar minimum action as a function of w=1/m. It is differentiable in this interval. At its stationary H the derivative equals

    2∫₂ᴴ y⁴/√p(y) dy.

To see this differentiate at fixed H, cancelling the derivative of λ by the mass identity. The derivative in H vanishes. The strictly positive mass derivative in TWO-242 and its smooth integrand after removing the endpoint singularity justify differentiation of the minimizing branch, including one-sided differentiation at w=0. By TWO-238 the last display divided by n q tends to ∫u_θ⁴. Explicitly set y=√q v, use p/log n on the scaled interval and q^(3/2)=n√log n. The high end is controlled by the uniform inverse square-root bound there. Below y=b√q the contribution after scaling tends to zero with b by the low-height log bound, first splitting at q^(1/4). The intermediate widths have the same limiting θ. Apply the mean value theorem. At θ=0 the normalized sine gives ∫u⁴=3/(2t₀).

For divergent c_n with θ_n→0 the same derivative argument gives log ratio asymptotic to 3c_n/(2t₀). For a positive finite limiting θ the leading-order difference is T[I(θ)−I(0)] with a strictly positive bracket, by testing the θ-minimizer at zero. For θ_n→∞, n√(log m/m) dominates T by TWO-218. Indeed write n as Y²R₀ times a diverging factor and compare (n/T)√(log m/m), using the definitions of TWO-246. The numerator's extra power of that factor dominates the extra logarithm. Taking subsequences handles all divergent c_n.

### TWO-261. Finite probe of the finer transition

Run python3 -B finewidth.py. This holds a specific pair fixed at each n, the permutation offset design of TWO-259, and changes only the width. The predictions in finewidth.txt instead retain the exact independent sorted-block ratio from TWO-214. They use the product over internal edges of

    binomial(m+a+b−2,a+b) binomial(a+b,a)
        / [binomial(m+a−1,a) binomial(m+b−1,b)].

This product omits changes to acceptance and endpoint weights. At n=16384 and m=22543312 (target c=1), the measured log ratio is in [0.381540581,0.381540582] and the product estimate in [0.381540780,0.381540781]. The limiting coefficient 3/(2t₀) is in [0.384834731559,0.384834731560]. For m=5635828 (target c=4) the log ratio is in [1.526042493,1.526042494]. Each pair uses 4705 signed summands in each model. The script also records n=256,1024,4096. TWO-260 concerns the minima. This probe measures the response of specified words.

## TWO-262. Preserving every gap takes still more ranks

Let R_m be the ratio of the finite to the continuous forecast gap for the **same** two different words, of lengths at most n. As n,m→∞,

    sup_pairs |log R_m| → 0    if and only if    n²/m → 0.

This concerns uniform distortion of the entire set of distances. It distinguishes three scales of observation. The shape of the closest pairs can change at q²/log n, their spacing changes by a fixed factor already at n q, and certain individual pairs respond to finite width even at n² ranks.

### TWO-263. A positive-volume bound for every pair

For d=2n+4 and m≥2d one has

    |log R_m| ≤ 3d²/m + 1/(2m).

Split opposite last-letter branches at the seed as in TWO-161, restoring the common suffix. Both parts have the same orientation of the forecast difference by the profile order. It suffices to compare each positive part separately, since a ratio of positive sums lies between the component ratios. Keep the actual entering profile f in that argument instead of replacing it by an extremal one. Thus the inputs are uniform and a decreasing profile made by one or more A,B steps on uniform, with a common comparison path of length L beginning with C. If the profile has N steps then N+L≤n+1. Scalar masses are comparison volumes. The pair numerator by exterior minors is also a comparison volume times the factor 2m/(2m+1), equal to one in the continuous model. In detail f(s)−f(t) at s<t is the integral of the preceding profile between s and t after B, or between their reversed ranks after A, with the appropriate half-open convention. This introduces N scalar variables. The final normalized difference (t−s)/m introduces one additional rank in a half-open interval. The internal pair variables use the inequalities in TWO-194. On unfolding by orientation, all constraints are strict or weak order comparisons. The number of ranks is 2(L+1)+N+1≤2n+4 since N≥1. Scalar counts have even fewer variables. The continuous volumes are positive since the words are distinct and the split components strictly ordered.

For any such order constraints on j variables let V be the continuous volume. Its product with j! counts compatible strict total orders. A lower bound on the finite count uses distinct ranks, and an upper bound sorts ties in every compatible order, possibly counting the same tuple many times. Every admitted tuple has a compatible tie ordering, since positive continuous volume excludes a directed cycle. Hence the normalized finite count divided by V lies between

    ∏_{i=0}^{j−1}(1−i/m)    and    ∏_{i=0}^{j−1}(1+i/m).

Both logs have absolute value at most j²/m when m≥2j. Apply this to the numerator and two masses and include the forecast factor. This supplies the sufficient direction.

### TWO-264. Exact response for a fixed number of macroscopic chains

Use the N=1 design of TWO-259, with j≥4 fixed and lengths k₁,…,k_j summing to n+1, k_i/n→α_i>0. Suppose n²/m→c finite. Then

    log R_m → c Σ_{i=1}^{j−1} α_i α_(i+1).

Here is a direct count which includes the outer acceptance probabilities even though the free outer ramps can meet at an endpoint. Use S,H as unnormalized sorted counts and the continuous factorial conventions. In the scalar counts, independent sorted lists satisfy all connecting falls except on an exponentially small event. The additional initial weight f=1−(X−1)/m at the first sample has mean 1−(m−1)/(m(k₁+1)), tending to one. In continuous ranks it has mean 1−1/(k₁+1).

For the pair numerator use the independent blocks Z of TWO-194 and the two free sorted lists. Retain just the tests at the first and last chain for the moment. These involve disjoint variables. At the first chain of length a with next length b, the expected initial gap weight times the first acceptance indicator is exactly

    e_m(a,b)=(m−1)/(m(a+1)) − (m−2)/(m(a+b+1)).

Indeed begin with two copies of the first scalar list, keep the ordered interlacings and the next high list as in TWO-257. In ranks, the h function there is S_b(m−Y)/S_b(m) where S_b(M)=binomial(M+b−1,b). Its mean is H(a+b)/(S(a)S(b)) by joining with a strict separator after the first list. Conditional on the join the mean of (X−1)/m drops from (m−1)/(m(a+1)) to (m−2)/(m(a+b+1)). This follows from the uniform composition of unused levels into the initial gap, successive gaps and final gap of a weak sorted list, after removing the strict step. The covariance is the mean of h times this drop. Dividing by the mean of h changes the base measure from two original scalar lists and a free extra list to the paired Z and the one free list, yielding e_m. The same calculation by time reversal and reflection gives e_m(k_j,k_(j−1)) at the far end, also multiplying by 2m/(2m+1) once. The continuous e is 1/(a+1)−1/(a+b+1).

All omitted interior tests fail with exponentially small probability under the independent-block measure. The ramp argument of TWO-196 works with a fixed positive tolerance depending on the limiting proportions, since each split is strictly between zero and one. This is a negligible **relative** loss even after the two end tests, whose weighted product has order n^(−2). Thus in the ratio between alphabets the endpoint factors and scalar acceptance terms contribute 1+o(1). The two free S factors and the internal H factors divided by scalar products leave exactly the edge product of TWO-261. Its log is Σ k_i k_(i+1)/m+o(1) by TWO-214. This establishes the formula.

In particular proportions ε, 1/2−ε, 1/2−ε, ε give log ratio tending to c(1/4−ε²). The sum of adjacent products is at most 1/4 by multiplying the odd and even totals. Thus the limiting coefficient 1/4 is sharp within the union of these fixed-chain families. For the necessary direction of TWO-262, along any subsequence with n²/m bounded below by a positive constant choose a sublength n′≤n with n′²/m tending to a fixed positive constant and take four equal chains up to rounding. This also permits arbitrarily large fixed distortions if n²/m diverges. The optimal uniform coefficient over arbitrary words is a further question.

### TWO-265. Finite multi-chain checks

Run python3 -B fourchains.py and python3 -B sixchains.py. At n=255,1023,4095 both compare exact sparse gaps on the same lists in continuous ranks and at m=(n+1)²/w for w=1,4. In fourchains.txt the first and last lengths are (n+1)/(2d) for d=2,4,8,16. In sixchains.txt the two outer lengths on each side are (n+1)/(2d) for d=4,8,16,32. Divide the rest equally between two central chains. The last column is the prediction in TWO-264. The two preceding intervals enclose the log ratio and its difference from the exact log product in TWO-261. For n=4095, w=4, d=16 in the four-chain design, the measured log ratio lies in [0.993771151,0.993771152] versus the limiting 255/256. The product error lies in [−0.000000566,−0.000000565]. Both widths used 61 signed summands each. The corresponding six-chain count was 113.

## TWO-266. The sharp distortion of the whole forecast set

For n,m→∞ with n²/m bounded, the largest finite-to-continuous gap ratio over all distinct words through length n satisfies

    max log R_m = n²/(4m) + o(1),       min log R_m = o(1).

The errors can in fact be written o(n²/m) in this range. Thus the four-chain construction gave the sharp upper coefficient even against arbitrary pairs. A mechanism behind this result is that only very long monotone runs contribute at leading order. At the initial split the observation direction can supply one more join.

### TWO-267. A descent variable for lattice effects

Here is a general useful comparison. Take a directed acyclic graph on d≤3n+4 variables whose arrows impose order. Label its vertices by distinct integers so that every weak arrow increases the label and every strict arrow decreases it. For each linear extension (ordering of the vertices consistent with all arrows) let D be its number of label descents, and set

    Z=d((d−1)/2−D).

For uniform independent ranks on 1,…,m the probability of the inequalities divided by the corresponding continuous probability is exactly

    E ∏_{i=0}^{d−1} [1+(i−D)/m],

where the expectation uses a uniform linear extension. Sort ranks with ties in label order. Each extension allows weakly sorted ranks with a forced strict step at every descent. This suffices for all arrows because a drop between nonconsecutive labels forces at least one descent in between. Subtracting the cumulative forced steps gives binomial(m+d−1−D,d) choices. This gives the formula by dividing by the continuous extension volume 1/d!. Reversing all labels negates Z.

Use the following consequence. Delete constraints to obtain independent chains of lengths d_i and a remaining poset of height h (maximum vertices in a directed chain). Arrows imposed transitively by the original graph can be retained in a chain, using the inherited labels. Suppose each chain has at most one label descent and there are p chains. Suppose a uniform continuous assignment conditioned on these weakened orders satisfies the full orders with probability ≥exp(−η n). Write S=Σ d_i²/2. For each fixed small ε>0, if h/n and η are sufficiently small depending on ε, and p is fixed as n grows, then

    Pr_full(|Z−S|>ε n²) ≤ 2 exp(−c_ε n).

To check the assertion use an auxiliary rank count at M=ceil(n/t) for small fixed t>0. The log of the product inside the expectation differs from Z/M by O(n t²) uniformly, by Taylor's bound. For the weakened orders the ratio factors. The chains have log ratio S/M+O(n t²+n/M) since each loses at most one descent. For reversed labels the sign of the main term reverses. For the remaining poset of d₀ vertices the ratio is at most (1+h/M)^d₀. Indeed from each valid rank tuple take its unit cube and shift coordinate i upward by the height of vertex i (the length of a longest chain ending there). All shifted cubes respect the continuous orders and are disjoint up to boundaries inside a box of side M+h. This argument also works for the reversed labels. Thus for the weakened uniform extension law

    log E exp(±(Z−S)/M) ≤ C(n t²+t+h t).

Apply exponential Markov, choosing t a sufficiently small multiple of ε. Restricting to the original continuous event multiplies the tail estimate by at most exp(η n), since the full extensions are precisely the compatible subset of the weakened extensions. This gives the assertion.

If we can make h/n and η arbitrarily small by choosing sufficiently many but finitely many chains, and S differs from a prescribed S_n by arbitrarily little on the n² scale, then

    log(finite volume / continuous volume) = S_n/m + o(n²/m)

for n²/m bounded. Indeed Z/n² is bounded and converges in mean to S_n/n² in the sense of vanishing mean absolute difference. Use the product expansion with remainder O(n³/m²), and the Lipschitz bound for the exponential on a bounded interval. This reasoning also treats n²/m tending to zero.

### TWO-268. The run rule at a split

Use a single positive component from TWO-263. Write its L common comparison edges in unfolded order. The pair graph has a low and high copy of this path. Each directed scalar edge u→v appears on both lanes, with one extra strict arrow

    low(v) → high(u).

At the initial sample 0 the extra N vertices correspond to f(s)−f(t). They form a comparison path with end z between low(0) and high(0), with one adjoining inequality strict and the other weak. Reflect the auxiliary ranks if necessary to use exactly this orientation. The other end of the common path has a single extra vertex between the lanes from the final gap. All these descriptions follow by subtracting two prefix or tail sums in TWO-161. The scalar denominator paths consist of the common path alone and the common path with that same auxiliary path attached to sample 0 by one weak arrow, either 0→z or z→0.

Compatible labels exist. Give all high vertices smaller labels than all low vertices, placing labels in increasing order along arrows within each lane. At an extra vertex between the lanes with weak incoming arrow place it above the low labels, and with weak outgoing arrow below the high labels. The auxiliary path can be labeled in increasing arrow order with z at its specified rank relative to the lanes, since the other auxiliary vertices have no other connections. Scalar paths need only increasing labels. In continuous measures strictness does not matter, but these labels specify the discrete counts.

Break the common path into maximal directed runs of consecutive comparisons of the same sign, recording their lengths in **edges**. Let

    W = Σ r_i r_(i+2),

summing over triples of consecutive runs with middle length exactly one. For the initial join let r be the first common run length and t the length in edges of the auxiliary run abutting z (zero if N=1). Use an extra term U=r t in either of the following cases, and zero otherwise.

* The initial common run points away from 0, the auxiliary run points into z, and the scalar attachment is 0→z.
* The initial common run points into 0, the auxiliary run points away from z, and the scalar attachment is z→0.

Then for this positive component,

    log R_m = (W+U)/m + o(n²/m).

The following two steps justify why the other possible weak and strict contacts do not add to this coefficient.

### TWO-269. Independent long lists at subexponential cost

Consider the common and auxiliary paths separately before their attachment. Mark a fixed number p of their longest runs in total. Along a subsequence one may assume all ordered lengths divided by n converge, by diagonal extraction. Use only marked runs of positive limiting fraction. If there are finitely many positive limiting fractions take them all. Otherwise increase p through finite values. Write h₀ for the largest unmarked length or one if none. Its limsup divided by n tends to zero, and so does the limsup of p h₀/n as p increases, since the decreasing limiting fractions have finite sum.

Take the interior of each marked run by omitting its first and last three vertices in directed order. These lists are disjoint. Use both copies for a common pair run. Form the weakened graph as follows.

* In either scalar graph keep the interior lists, merging two whenever the first feeds the second along a directed path through omitted vertices. Such a merger is possible only across the initial scalar attachment, when aligned.
* In the pair graph merge the low interior of a marked common run with the high interior of the next marked run of the same direction when the intervening opposite run consists of one edge. For a descending orientation the order of the two runs in this directed merger is reversed in time. Also merge an auxiliary interior directed into z with the first common high interior directed out of 0, or the first common low interior directed into 0 with the auxiliary interior directed out of z, if both runs touch the attachment and are marked. Each list participates in at most one merger. Keep the total order in each merged chain.
* Keep all original arrows among the remaining vertices, called the remainder, independently of these chains. The remainder has height O(h₀+1). Indeed one can follow one directed run per lane and use at most one low-to-high transition. At the auxiliary attachment one more run is possible. Removed interiors cannot be traversed within the remainder, and their collars have bounded length.

All retained chain orders are forced. For example the low end of a rising run precedes the high start of the next rising run across a single fall. The labels in each sorted list increase and there is at most one possible descent per merged chain. The probability price of restoring the other arrows is at most

    −log Pr(restore) ≤ C δ n + C p(h₀+1) log(1/δ) + O_p(1)

for each sufficiently small fixed δ>0, as n grows on the chosen subsequence. Here C is absolute. We give details to handle the cases of contacts at the same extremum and unequal limiting lengths.

Give each independent chain independent sorted uniforms on [0,1]. In a merged chain the two list portions have reference ramps on [0,τ] and [τ,1], where τ is the fraction of entries in the first portion. A single list has its full ramp. With probability tending to one all lists are uniformly within δ/10 of these ramps, by the sorted-list estimate of TWO-194 or its continuous version. Reference ramps for paired low and high in a given run are weakly ordered at every common fractional index, since a merged low is a first portion and a merged high a second. To ensure strict margins, replace each sampled value x in a list by

    (1−10δ)x + jδ.

Use j=2 for common low lists, j=8 for common high lists, j=5 for auxiliary lists. For scalar lists use j=5 unless merged, then 2 for the first and 8 for the second. These maps preserve all chain orders and cost at most Cδn in log volume. They leave a margin of at least 2δ across each merger, and ensure the adjacent diagonal requirements within every common interior, because one-step ramp increments tend to zero. They keep all values between 2δ and 1−2δ. Perturbations near the first and last index of a list are included in these margins.

To attach the remainder, inspect the arrows between list interiors and omitted vertices. Apart from comparabilities within a list, every directed passage from an interior through omitted vertices to another interior requires one of the following comparisons of boundary values.

1. Last to first across a merger.
2. First low to first high or last low to last high of the same common run.

For detail, on a single lane travel must stay in the directed run, so a path leaving a last vertex cannot reach another interior without a change of lane or the auxiliary attachment. On changing lane the path can take one edge against the arrows of the scalar path, going from low(v) to high(u). Inside a run this can only return through the same collar to the high endpoint. If the edge is at a turn and does not just return to the same run, continuing in the high lane to a different interior requires that this single edge span the entire opposite run. The collars exclude reaching into a neighboring run merely by stepping one position across a common tip. A low first vertex can also leave directly by the diagonal to the preceding high collar vertex, whose only continuation into an interior is the high first vertex. A high last vertex has no outgoing diagonal. At z, paths into the auxiliary list can only start in the low lane, and paths from it end in the high lane. They require directed travel from or to 0 with no intervening reversal. Traversing both arrows through z or the final extra vertex simply changes lane at that endpoint. These observations give the stated list, also when some long runs meet without a short link.

There are at most C p(h₀+1) remainder vertices having an interior ancestor or descendant by paths otherwise in the remainder. Indeed from each endpoint all such paths stay within distance O(h₀+1) in the comparison path or the extra arm, by the same one-crossing description. Starting with a uniform assignment on the ordered remainder, replace the values of just these affected vertices as follows. An ancestor of interiors only is placed in [0,δ], a descendant only in [1−δ,1], by increasing affine rescaling. For a vertex with both types of constraint use an interval of length δ starting at its largest preceding interior value. The margins just verified make this admissible. The left endpoints of these intervals are nondecreasing along arrows between vertices having both constraints. No untouched vertex can follow an interior descendant or precede an interior ancestor in the remainder. To preserve middle values when a one-sided vertex meets an untouched one, first shrink **all** remainder coordinates into [δ,1−δ] for the untouched assignment, using the original coordinates in the affected intervals. This triangular injection respects the arrows, costs at most Cδn plus the stated logarithmic cost, and leaves internal list values unchanged. This establishes the probability estimate. Taking δ small and then p sufficiently large makes the price in TWO-267 arbitrarily small per sample.

### TWO-270. Cancellation and sharpness

Apply TWO-267 to the three volumes. A list of r edges contributes r²/2 to S_n per copy, with the bounded changes from collars negligible on the n² scale for fixed p. Each merger of lengths r,t adds r t. Omitting all unmarked squares and products involving an unmarked run changes the sum by O(n h₀), since each run occurs in a bounded number of terms. Thus the estimates hold along the extracted subsequence to arbitrary accuracy by increasing p. This also proves uniformity over all histories by applying the extraction to any hypothetical violating sequence.

The two copies of each common run in the pair numerator cancel the two scalar copies, and the single auxiliary copies cancel as well. Each one-edge reverse link contributes exactly the product in W. At the initial junction an aligned scalar continuation also appears as a pair merger and cancels. A pair merger without a scalar one gives exactly U. The extra forecast factor has log O(1/m), negligible here. This establishes TWO-268.

All surviving products are nonnegative. Their graph on the run lengths has edges between indices two apart plus possibly one edge from an auxiliary run to the first common run. It is a union of paths. Two-color it and bound the sum of edge products by the product of the two color totals. The sum of the lengths is at most L+N−1≤n, so W+U≤n²/4. A ratio of positive sums remains between the component ratios. Finally take the four-chain family of TWO-264 and let ε tend to zero after n grows. For this family the run rule gives the sharp lower example even on the n²/m scale when that scale tends to zero. A fixed pair has log ratio O(1/m), giving the other extremum. This completes TWO-266.

### TWO-271. Two turns already suffice

Let a,b≥2, n=a+b−2. Compare B^(a−2) AA B^(b−2) with B^(b−2). Their exact gap is

    2η/[(2m+1)(1−η)] · [(m−1)/(b+1) − (m−2)/(a+b+1)],
    η=binomial(m+a+b−2,a+b) / [S(a)S(b)].

For permutations the gap is a/[(b+1)(a+b+1)(binomial(a+b,a)−1)]. This realizes the initial term U without any W. Indeed the two inputs are uniform and f of TWO-161 with N=a. The common comparisons start with A followed by b−2 copies of B, yielding one sorted list of b samples after unfolding. The term subtracted in f joins a samples below its first rank with one strict separator. The removed fraction is η. Its terminal mean exceeds the unweighted terminal mean by the bracketed expression, by the uniform-gap argument of TWO-264 at the last rank. Subtracting and renormalizing gives the formula. Taking a,b as equal as possible attains the coefficient 1/4.

Run python3 -B joinwitness.py. All 484 pairs 2≤a,b≤23 match sparse signed counts at each of permutation ranks and m=2,3,4,13,40,121. At n=16384, a=b=8193 and m=n² the measured log ratio is between 0.249992364 and 0.249992365. See joinwitness.txt.

### TWO-272. Extension up to sublinear history length in the number of ranks

The expansion of TWO-268 and both extreme estimates of TWO-266 with errors o(n²/m) hold whenever n=o(m). Indeed if n²/m tends to infinity it is still o(n), so the exponential tail in TWO-267 remains negligible after weighting by exp(O(n²/m)). On the good event the log product differs from S_n/m by at most an arbitrarily small multiple of n²/m plus O(n³/m²), while the bad event has probability exponentially small in n. This gives the same log estimate by first fixing the tolerance and then taking the limit. Bounded subsequences were already covered.

## TWO-273. Distortion when the ranks and letters are comparable in number

Let n/m→s with 0<s<∞. Define

    F(x)=(1+x)log(1+x)−x,
    f(x,y)=F(x+y)−F(x)−F(y),
    V(s)=sup Σ f(x_i,x_(i+1))

over finite paths of nonnegative entries with sum s. For the entire set of forecasts through n,

    max log R_m = m V(s)+o(m),     min log R_m=o(m).

Within a positive component as in TWO-268 replace each product r t contributing to W+U by m f(r/m,t/m) to get its log ratio up to o(m). The coefficient in the sublinear limit is consistent since f(x,y) is the integral of 1/(1+u+v) over 0≤u≤x, 0≤v≤y.

### TWO-274. Restoring constraints directly in the lattice

The extraction and merged chains of TWO-269 apply as before. Now restore the contacts in the finite rank counts as well. For fixed sufficiently small δ take p large enough that the remainder height h is less than δm/10 eventually. In the scalar or paired lists restrict each sorted portion of a chain to the interval which is the affine image specified in TWO-269 of its original ramp range. Round the allowed levels inward and impose the same ramp tolerances, decreased by a fixed factor if necessary. This has log cost O(δn)+o(n). To verify this, a sorted list of k entries on M levels contributes binomial(M+k−1,k). When splitting the whole range proportionally between two portions the leading Stirling log is unchanged by homogeneity in M,k. Shrinking both proportional ranges by the factor 1−10δ costs O(δ) per entry by the rising products. Translation does not affect the count, and all proportions have positive limits at fixed p. The weak or single-descent convention on the original merged list changes the log by O(1) since k=O(m). The chosen subintervals are strictly ordered at the split. Within each portion the concentration estimate in TWO-194 applies, since the number of entries per available level stays bounded. The restored interior inequalities thus cost o(n) more in logs.

For the remainder start with the compressed continuous assignments of TWO-269 for the given list values. Leave its interior-attachment margins at least δ by the choices there. Multiply coordinates by m−h, round upward to ranks, then add each vertex's height within the remainder. This makes all its order inequalities strict and preserves the margins up to (h+1)/m. Each rank tuple receives volume at most (m−h)^(−d₀). By the height bound in TWO-267 the full independent remainder count is at most (m+h)^d₀ times the unrestricted continuous remainder volume. Thus restoration in ranks costs at most the previous log-volume price plus O(n h/m). This is arbitrarily small per n in the same successive limits. The same two height estimates without compression bound the log lattice distortion of the remainder itself by O(n h/m).

For a chain of length k with at most one descent, the log of the normalized finite count divided by continuous volume is m F(k/m)+o(m) by the rising product or Riemann summation. The bounded collars and one possible descent do not affect the coefficient. As before the single-list terms cancel, leaving m f for exactly the same mergers. Unmarked terms cost O(n h₀/m) by f(x,y)≤xy. This establishes the nonlinear component formula.

### TWO-275. Reduction to paths

The same forest bound now gives at most V(n/m) per m. Concatenate the component paths since joining adds a nonnegative term, and increase a length if needed to use all mass. The function V is continuous on bounded ranges, since each partial derivative of the path objective is at most twice log(1+s) on a mass ball of radius s. Rescaling the path changes its coordinates by total absolute difference equal to the mass change. The upper bound therefore includes ratios of positive sums. All leading contributions are nonnegative, and fixed words give zero on this scale.

Conversely take a fixed finite list of positive entries summing to s. Use TWO-259 with lengths proportional to the list, rounding to sum n+1. The only macroscopic runs are the rising lists, and every consecutive pair has one reverse edge between. The initial auxiliary length is zero. Thus this single positive component realizes the path objective in the limit. Zero entries can be removed without decreasing the objective. This gives the lower bound on the supremum.

## TWO-276. A finite support bound for the distortion problem

For s>0 the supremum V(s) is attained, with a maximizing positive path of length at most 2s²/f(s/2,s/2). For the proof first bound the available number of sites arbitrarily and take a maximizer in the compact simplex, with at least two sites available. Delete zeros and concatenate. At a positive maximum all partial derivatives equal λ, by transferring mass between two entries. With x₀=x_(p+1)=0 at length p these derivatives are

    λ=log(1+x_(i−1)/(1+x_i)) + log(1+x_(i+1)/(1+x_i)).

Summing gives pλ≤2s. Moreover sλ is the scaling derivative of the objective at scale one and is at least the objective itself, since t²/(1+t(u+v)) grows at least linearly in t in the integral representation of TWO-273. The objective is at least f(s/2,s/2)>0. This gives the uniform bound and hence attainment.

A maximizing list may be put into the descending alternating order of TWO-226. Indeed the integral for f has a positive symmetric kernel, and the same simultaneous adjacency maxima apply at every pair of positive thresholds, integrating the inequality. In particular the largest entries are central. A two-site optimum is impossible: it would have to be symmetric by strict convexity of F, and moving a little mass from the first entry to a new third site increases the objective since log(1+x₂)>log(1+x₂/(1+x₁)) there.

### TWO-277. Excluding long paths through the first transition

Suppose an alternating ordered maximizer has at least five entries, write its first three as a,b,c and put t=exp(λ)−1. The other second-from-end entry is at least t by the endpoint equation, as is b. The fourth entry is also at least t since it is either that entry or more central. The first two equations give

    b=t(1+a),      c=(1+b)(t−1+t/b).

The third equation gives 1+t≥(1+t/(1+c))², so c≥√(1+t). If t≥1 this already forces s>2.83. Otherwise the expression for c decreases with b, giving c≤t(1+t). Thus t²(1+t)≥1. With t₀ the positive root of t₀²(1+t₀)=1, we obtain s≥2t₀+√(1+t₀)>2.83 (substitute 0.754 for a strict lower bound on t₀). This excludes all such paths for s≤2.83.

### TWO-278. The two surviving branches

For three entries the outer two must be equal by strict concavity in the two outside variables at fixed middle b. Write a=(s−b)/2. The optimal middle is given by

    (1+a+b)(1+a)=(1+b)².

Indeed the derivative in b has the sign of the difference of the two sides, which decreases strictly from positive to negative as b ranges from zero to s (the left side is (1+s/2)²−b²/4). The value is V₃=2f(a,b).

For four positive entries a,b,c,d the outer equations give b/(1+a)=c/(1+d)=t. Fix b+c and let b vary while maintaining this optimal outer allocation, valid locally by positivity of a,d. The derivative with respect to b is

    log [ b(1+c)² / (c(1+b)²) ],

with sign (b−c)(1−bc). Unequal stationary middle entries therefore give a local minimum along this variation, since the product decreases as their separation increases. Equal entries below or at one also fail to maximize. Hence b=c>1 and a=d. The next stationarity equation gives

    a=b²/(1+2b),    b=[s−1+√((s−1)²+6s)]/6.

This requires s>8/3. The four-site candidate value is V₄=2f(a,b)+f(b,b).

### TWO-279. First change of the maximizing shape

There is a unique switch s_* between 8/3 and 2.83, with

    2.7461206778088 < s_* < 2.7461206778089.

For 0<s<s_* the optimum is V₃, and for s_*<s≤2.83 it is V₄. At equality both are attained. Each derivative equals log(1+t), t=b/(1+a) on its branch. Both t values increase strictly. For four entries this follows by differentiating b(1+2b)/(1+b)². For three, put u=√(1+t)−1. Then a=u(1+b), b=t(1+a), giving a=u(1+t)/(1−ut), b=t(1+u)/(1−ut), increasing up to the pole. Thus branch slopes can be compared by interval endpoints.

Run python3 -B firstswitch.py. The checks in firstswitch.txt use rational bisection for the three-site root, SAMcalc sqrt for four sites and native_log at 84 trits. On [8/3,2.8] the three-site t is at most 0.749951, below the four-site minimum 0.75. On [2.8,2.83] the corresponding upper and lower bounds are 0.754242 and 0.772658. Thus the difference V₄−V₃ increases strictly. The signs at 8/3 and 2.83 are negative and positive. Fifty interval-sign bisections give the displayed bracket. At the crossing the three-site shape is approximately (0.730811,1.284498,0.730811), and the four-site shape (0.345576,1.027484,1.027484,0.345576). Their distinct derivatives give a corner of V. The finite words implementing these alternatives use two or three isolated reverse comparisons, respectively, with run sizes rounded after multiplying by m.

## TWO-280. Histories much longer than the rank alphabet

For n/m→∞, including **any fixed m≥2**, put

    h=m+1/2,    s=n/h,    L=(s/log s)^(1/3),    q=n/L,    T=h L log s=n/L².

These scales are local to this section. Then

    n log 4 − max_pairs log R_m ∼ (3π²)^(1/3) T.

The very same family of tapered rises and single falls controls the other end of the distortion problem. The extra half in h matters at small fixed alphabets. It comes from the continuous square-root prefactor, while the integer m counts a finite-rank loss on each sorted join. This completes the leading maximum distortion law in the three relative regimes of n and m.

### TWO-281. Building a highly distorted pair

Use the chain design of TWO-259 with J nearest tL, t=(3π²)^(1/3), and lengths rounded from

    2(n+1)/(J+1) · sin²(π i/(J+1)),     1≤i≤J,

to sum n+1. They range from order h log s to O(q). In particular every length divided by m tends to infinity uniformly. Write G_∞ and G_m for the two actual gaps. As before,

    n log 4 − log R_m = log(4^n G_∞) − log G_m.

In continuous ranks the full n comparisons act on 1 and 1−x. The forced interlacings and visits to both halves give the upper estimate of TWO-206 with n+1 samples, up to a bounded additive constant. The squared-root energy is at most π² n/J²+o(T), since each rounded root changes by at most one and J=o(T). The continuous log term contributes at most ½ J log q+O(J).

For finite ranks split into a lower alphabet of size r=floor(m/2) and the upper of size m−r. In every chain of length k require the low list to stay in the lower alphabet and the high list in the upper. Require both to start at the minimum and end at the maximum of their own alphabets. All interlacings and all joining falls now hold. Both endpoint gaps are bounded below by absolute constants, including the forecast multiplier. Each sorted list on M levels retains the fraction

    S_(k−2)(M)/S_k(M)=k(k−1)/[(M+k−1)(M+k−2)]

by fixing its two ends. This is bounded below uniformly, even for M=1, as k/m→∞. Scalar masses are at most products of S_k(m). Consequently

    −log G_m ≤ Σ [2 log S_k(m)−log S_k(r)−log S_k(m−r)+O(1)]
              ≤ m J log(q/m)+O(m J).

For k≥m, log S_k(M)=(M−1)log(k/M)+O(M) uniformly over 1≤M≤m by the product of M−1 numerator factors divided by (M−1)!. This gives the coefficient m exactly. Since log(q/h)=(2/3)log s+(1/3)log log s and h/m stays bounded,

    ½ log q + m log(q/m) = (2/3+o(1)) h log s.

Thus the construction costs at most [π²/t²+2t/3+o(1)]T=(t+o(1))T.

### TWO-282. Multiplicative attenuation on arbitrary segments

For a nonnegative transfer matrix P define its attenuation coefficient as the maximum, over distinct input and output pairs, of the absolute two-by-two determinant divided by the corresponding permanent. Take 0/0 as zero. This coefficient is at most one and submultiplicative under composition. Indeed Cauchy–Binet expands determinants over distinct intermediate pairs. The corresponding sum of products of permanents is bounded by the permanent of the product, since it only omits the repeated intermediate index terms. Thus any selected disjoint edge segments give a product upper bound on the finite output gap. To see the last step, expand the final normalized forecast difference by input and output pairs. Bound the two input products by their sum, the final forecast weight difference by one, and the transfer determinant by the stated coefficient times its permanent. The remaining sum is bounded above by the product of total output masses. This applies to arbitrary initial profiles, including the actual unsimplified branch in TWO-263.

Consider a segment consisting of two rising lists of comparable sample sizes a,b, linked by a single fall, with a fall just before and just after them included in the segment. The outside ranks x,y on these two extra edges are arbitrary. Then its coefficient is bounded above by

    C H(a+b)/[S(a)S(b)] ≤ C′ exp(−c min(a,m))

for absolute positive constants when the lists are sufficiently long. Here S(a)=binomial(m+a−1,a), H(l)=binomial(m+l−2,l). To verify the endpoint dependence put U(x)=min(1,a x/m), V(y)=min(1,b(m−y+1)/m). The scalar count is at least c S(a)S(b) U(x)V(y). Indeed require the first list to start at or below min(x,floor(m/2)) and end in the upper half. The probability of the first event on a weak sorted list is at least a constant times U(x), by subtracting S_a(m−min(x,floor(m/2)))/S_a(m) from one. For detail the ratio is at most exp(−a min(x,floor(m/2))/(m+a)). Given the first event, the second fails with bounded probability strictly below one: if the first value is fixed, the remaining sorted list is uniform on the levels from there to m. Even one remaining draw has probability at least 1/2 of reaching the upper half. Apply the reflected construction to the other list. The intervening fall is automatic.

For the pair count keep only the sorted free high list of size a, the strict paired list of size a+b and the free low list of size b. Each lane must meet the corresponding outer endpoint constraints. A free list has probability at most C U(x) or C V(y) of doing so, by deleting its first or last entry and summing over at most x or m−y+1 choices. On the paired list remove the strict step to work on m−1 levels. Its first and last entries must meet the other two constraints. Deleting either or both entries gives at most C U(x′)V(y′) times its unrestricted count, using comparability and S_(k−1)(M)/S_k(M)=k/(M+k−1). More explicitly take the least of the unrestricted, two single-deletion and double-deletion bounds. The two endpoint factors per side therefore cancel against those in the scalar permanent. Finally H(a+b)/[S(a)S(b)] is the probability that the first independent sorted list lies strictly below the other. Either the first lies wholly in the lower half or the second wholly in the upper. Each probability is at most exp(−c min(a,m)) by the product bound and comparability. Reflection covers decreasing lists.

### TWO-283. Discarding short lists without losing mass

For the upper bound on log distortion take a positive component of a split as in TWO-263. The largest ratio can only increase in making this choice. By TWO-281 it suffices to consider cost log(4^n G_∞)−log G_m=O(T). The continuous gap is at least a constant times 4^(−n) by TWO-164, and G_m≤1. Thus log(4^n G_∞)≤O(T) and −log G_m≤O(T). Use the continuous extremal replacement and TWO-207 at this budget. Its estimates depend only on the budget, with the actual common comparison path unchanged. In particular the number of lists, short samples, omitted inputs, total end lengths and total lengths at unbalanced joins are O_K(T), and the comparable D sum is O_K(T).

On this same common path apply TWO-282. To avoid overlap take comparable internal joins between lists away from the two cluster ends, in each of three residue classes of the join index separately. Segments from indices three apart use disjoint edges and different clusters do not conflict. The omitted joins next to an end contribute only O_K(T) total lesser length since the ends do. Therefore summing the three coefficient bounds and using the list-count budget yields

    Σ_lists min(k_i,m)=O_K(T).

Every list unaccounted for by comparable interior joins is an end, adjacent to an end by a comparable join or incident to an unbalanced join, already covered in the continuous budget.

Set u=√q/(log s)² and y_i=(√k_i−u)_+. Then Σ y_i²=n−o(n). Indeed the squared mass on lengths ≤m is O_K(T)=o(n). On longer lists there are O_K(T/m) terms, so the squared norm of the removed root heights is at most O_K(T q/(m(log s)^4))=o(n). Use Cauchy–Schwarz for the cross term. Further u²/T→∞. Thus edges touching a positive y_i are comparable, their adjacent lengths tend uniformly to ratio one by the continuous D bound, and no cluster end is active. They lie arbitrarily many fixed list steps from a cluster end or an unbalanced join, since those lengths are O_K(T) and comparability propagates over fixed distances.

### TWO-284. The full price per active join

Group the selected edges touching positive y into stretches of consecutive edges in each cluster. If two stretches are separated by just one missing edge, include it as well. This permits bounding each resulting segment by including both surrounding single falls, with no overlap of edges between segments. Every list in a segment has length at least u²/2 and all adjacent ratios are bounded. In particular k/m→∞ there. Each segment's scalar count at arbitrary outside ranks is bounded below by ∏ S(k) times a constant per list by forcing first rank 1 and last rank m on each list. The absolute pair minor is bounded above by the product of H(a+b) on internal edges and the two free S factors at the ends. Thus submultiplicativity gives

    −log G_m ≥ Σ_selected [log S(a)+log S(b)−log H(a+b)−C].

The constant pays the bounded per-list costs, since each segment has at least one selected edge and the added edges have nonnegative join loss. Using the M−1 product estimate in TWO-281 with M=m−1 for H, the bracket is

    m log(a/m)+O(m) ≥ (2/3−o(1))m log s.

The same conclusion holds at m=2 where H has one choice. The continuous contribution on each selected edge is at least

    (1−o(1))(Δy)² + (1/3−o(1))log s

by TWO-208 and log(u²)≥(2/3)log s−O(log log s). The two prices combine to (2/3−o(1))h log s per edge besides the root energy. If J sites are positive there are at least J selected edges. The discrete sine inequality of TWO-208 gives total cost at least

    (1−o(1))π² n/J² + (2/3−o(1))h J log s − O_K(1).

Here J diverges since T=o(n) and the retained mass is asymptotic to n. Minimization yields the constant of TWO-281. This establishes TWO-280.

### TWO-285. Finite probes of the distortion laws

Run python3 -B distortdemo.py. The linear tests round the three- and four-site stationary branches at s=2.7 and 2.8 to lists of total size n+1 using largest fractional parts, then compare the TWO-259 pairs in both models. Each line in distortdemo.txt gives the integer list, measured log ratio divided by m, limiting prediction and signed summand counts. At s=2.7 the three-list example wins for m=100,400,1600. At s=2.8 it still wins at 100,400. At 1600 the four-list value 1.011785 exceeds the three-list 1.011493. Thus using the asymptotic switch directly at finite width can give the wrong design.

The long tests in the same file measure the deficit in TWO-280 for n=1024,4096 and m=2,4,13,40 on rounded sine lists. The next column divides by the predicted leading deficit. At two ranks these ratios are 0.940462 and 0.961592. At forty ranks they are 0.683602 and 0.753838. These are finite trials of the construction.

### TWO-286. Why a finite switch moves

For fixed j≥3 and all list lengths proportional to m as in the first part of TWO-285, the formula of TWO-264 also applies to the independent block factors with log error O(1/m). Indeed the two outer tests involve distinct Z variables even at j=3, and n/m stays in a compact positive range. The same ramp estimates give exponentially small omitted probabilities. The e factors have finite-to-continuous ratio 1+O(1/m). Write x_i=k_i/m. Euler summation of the log rising product gives

    log [S(k) k! /m^k] = m F(x) − ½ log(1+x)+O(1/m).

The strict list count uses the additional factor (m−1)/(m+k−1). Thus the correction to the objective m Σ f(x_i,x_(i+1)) is

    C(x)=−½ Σ_edges [3log(1+x_i+x_(i+1))−log(1+x_i)−log(1+x_(i+1))]

up to O(1/m). When rounding a stationary profile of total s=n/m with bounded errors in integer lengths to sum n+d, the change to the leading objective is dλ+O(1/m) by stationarity. Hence the log ratio on branch j is

    m V_j(n/m) + dλ_j + C_j + O(1/m),

where the latter terms refer to the unrounded profile. For TWO-285, d=1. Let λ₃,λ₄,C₃,C₄ be evaluated at s_* of TWO-279. For n−m s_* bounded, the difference of the two rounded values (four minus three) is

    (λ₄−λ₃) [n−m s_*−D_d] + O(1/m),
    D_d=(C₃−C₄)/(λ₄−λ₃)−d.

Run python3 -B shift.py. Interval propagation over the s_* bracket gives 49.703111383<D₁<49.703111384 (shift.txt). The two slopes lie in [0.555112186349,0.555112186350] and [0.567358194760,0.567358194761]. The three nearby n at each m=100,400,1600 compare actual and corrected differences. At m=1600 the measured difference changes sign between n=4443 and 4444. At m=100 and 400 all three tested differences are already positive. This correction is asymptotic at bounded offset.

## TWO-287. An extra sample from the initial branch

There is a better way to encode the long lists. For positive integer lengths k₁,…,k_j≥2 summing to n+2, use the two programs

    B^(k₁−2) AA B^(k₂−2) AA ⋯ AA B^(k_j−2)
                B^(k₂−2) AA ⋯ AA B^(k_j−2).

Their lengths are n and n−k₁. The initial auxiliary path has k₁ vertices, the common path uses the other j−1 lists. The removed term in the initial f of TWO-161 is the fraction of a weak list of size k₁ lying strictly below the common starting rank. Thus the pair numerator joins this auxiliary list strictly to the **high** first common list. It also requires that the last auxiliary rank be at least the first low common rank. The latter test passes with exponentially small failure when j≥3 is fixed and all k_i/m stay in compact positive ranges, by the split ramps. The scalar tilted mass relative to the ordinary mass is one up to exponentially small error, since the independent auxiliary list has to lie entirely below the first common list for any loss. At the far end only the right e factor in TWO-264 is required. Therefore TWO-286 holds with d=2. In particular

    48.703111383 < D₂ < 48.703111384.

Run python3 -B augmented.py. In augmented.txt the first two lists in each row are the new three- and four-site designs. The next two intervals are the measured difference of log distortions and the corrected prediction. The final two compare each actual ratio with its independent product including the last e factor. At m=1600 the actual difference is between −0.001646279 and −0.001646278 at 4442 letters, and between 0.010971406 and 0.010971407 at 4443. At m=100 and 400 all three nearby differences tested are positive.

## TWO-288. Eventual exact form near the first switch

For any sequence n,m→∞ with n/m tending to a number in (0,2.83], the **maximum over all pairs** is eventually attained by the two programs of TWO-287 with j=3 or 4. One need only consider lengths within O(1) of m times the corresponding stationary profile evaluated at n/m. The radius and onset are not specified. At a limit strictly on either side of s_* only the winning branch is needed. At the switch the additive shift D₂ therefore concerns the unrestricted maximum in the following precise sense. In a bounded offset window the sign selecting the branch is that of n−m s_*−D₂ whenever its magnitude exceeds a sufficiently large constant times 1/m. This statement allows ties and very close integer decisions.

### TWO-289. Why the dominant runs have no gaps between them

It suffices to optimize a positive split component, since it is itself an available pair after removing the competing branch, and the ratio for a sum is a weighted mean. Extract the limiting ordered run lengths divided by m as in TWO-269. Keep also the incidences and directions of every fixed finite set of marked runs by diagonal extraction. The proof of TWO-274 shows that the limiting objective equals the sum over the resulting finite or countable forest of products replaced by f. The total vertex mass is at most s, and terms involving the tail are bounded by twice the largest tail length times s. A maximizing sequence must give V(s).

Such a forest uses all mass and has only finitely many vertices of positive mass. Indeed any countable forest of paths is bounded by V on its mass by truncating and concatenating. Leftover mass could increase the value strictly at an incident vertex. At optimality all positive vertices have the same derivative by finite mass transfers, and this derivative is positive because at least one edge contributes. The sum of the derivatives is bounded by 2s, hence only finitely many vertices are possible. Two components could be joined to give a strict increase. Thus the positive vertices constitute one path. Its length and values are exactly those determined by TWO-277–279. In particular the common macroscopic runs are consecutive lists linked by **one** reverse edge at each join, since otherwise the corresponding merger is absent. They can all be oriented upwards by reflection. The only possible macroscopic auxiliary run is the first member of the path, immediately attached by U. The total of all outside samples, auxiliary vertices outside the path and unused length is o(m).

One strict inequality will rule out these remainders. At either endpoint x of each limiting maximizing path,

    log(1+x) < λ.

For three sites this is a<t in TWO-279. With u=√(1+t)−1 and a=u(1+t)/(1−ut), the inequality is equivalent to t²(1+t)<1, which holds through s_* by the interval bounds in TWO-279. For four sites use a=b²/(1+2b), t=b(1+2b)/(1+b)² and 1<b<1.1 through s=2.83. This strict margin is needed only at the limiting winners.

### TWO-290. The price of attaching a short tail

Here are details of the estimate needed to turn the preceding limiting result into an exact statement about the programs. Count the full vertices in each macroscopic list, including both its endpoints. They are disjoint since the links are single reverse edges. Write k for the total of their sizes, counting the macroscopic auxiliary list too if present. Put d=n+2−k. Then d≥0, d=o(m), since the common vertices and all auxiliary vertices together number at most n+2. Write x_i=k_i/m for the macroscopic sizes in path order. Let λ_e be the larger of the two limiting values log(1+x) at the path ends. For the split component we claim

    log R_m ≤ m Σ f(x_i,x_(i+1)) + C(x) + d λ_e + o(1+d).

The o term applies along the extracted sequence. In particular it tends to zero for bounded d.

Use the independent sorted lists and strict paired blocks of TWO-264 and TWO-287. Their base counts give the first two terms of the bound by TWO-286. The only unpaired lists left are the last low list and, if the auxiliary list is not macroscopic, the first high list. An unpaired list contributes S just as in TWO-264. All interior links and ramp tests away from the tails can be omitted at exponentially small relative cost. For scalar paths this follows from independent full ramps, and for pairs from the strict separation and moment estimates below. We detail the tail integrals to make explicit why an exponentially small unconditional failure remains negligible and how many extra factors a tail can supply.

**An ordinary tail.** Consider the start of the first common rising list, of size b with b/m→x>0, in the absence of a macroscopic auxiliary list. Let r be the number of common samples before that list. At the other end the identical analysis applies after reflection and time reversal, with r equal to the number of samples following the last list. Write l,h for its first low and high ranks. The high list is free. The low list starts a strict paired block of total length b+b′, where the next size has b′/m→y>0. When r>0 the immediate preceding edge is a fall. If v,w are the last low and high tail ranks, the connections are

    l ≤ v < h ≤ w.

The predecessors of v including itself in the exterior form a single ordered chain of length p≤r, entirely in the low lane. This is because all cross arrows go from low to high, and the scalar path into its last vertex can use only the last directed run. When r=0 on the initial side, instead there is the last auxiliary vertex v=z, with p≤N predecessors including itself in its directed auxiliary path. The conditions are either l≤v<h or l<v≤h. In the latter case the corresponding tilted scalar comparison has v≤the first rank. At the final side when r=0 the terminal gap is treated directly as in TWO-264, with finite-to-continuous ratio 1+o(1). With r>0 at the final side the one extra variable representing the terminal gap belongs to the exterior, between the lanes. It cannot be an ancestor of v.

Set aside the p predecessors and call the other exterior variables U, of number u=O(1+d). No arrow can lead from U into the predecessors. The exterior may be retained internally on U and on the ordered predecessor chain while omitting arrows between these groups. The extra price of restoring them is controlled as follows. Put all U above h, which also ensures h≤w when present. In continuous ranks, conditional on l,v,h and their required comparisons, this retains a fraction (1−h)^u of the U volume. Before the condition on l, the chain of p predecessors followed by the b high entries is an ordinary sorted list in continuous ranks. Thus E h=(p+1)/(p+b+1). The condition on l has probability bounded below by a fixed positive constant: the independent first of b+b′ ranks is below the p-th of p+b with probability at least the probability it is below their first, namely (b+b′)/(2b+b′+p). By Markov's inequality or the same estimate on conditional means, h≤C(p+1)/m on a fixed positive fraction even with this test. Consequently the negative log price of imposing the remaining arrows is O(1+(1+d)²/m) when d grows, and o(1) for bounded d by the mean estimate. These are o(1+d). On the finite side an upper bound on the pair numerator can simply omit these arrows. The lattice-to-continuous ratio of the U volume costs O((1+d)²/m) in logs by TWO-263. Empty groups cause no cost.

For scalar denominators we need the reverse estimates. When r>0 the connecting fall only asks that the first sorted rank lie below the previous scalar value. For a lower bound in ranks force every exterior scalar value to lie above the first rank. In the case r=0 with v≤the first scalar rank keep its ordered predecessor chain adjoined to the first list, all weak, and force the other exterior values above the first list entry. For the opposite attachment at r=0 put all exterior scalar values above that entry. With no predecessor chain the first entry has mean rank O(1) and with a chain its mean rank is O(1+p), by the uniform composition estimate. In both cases restricting the other values to the levels above that entry costs o(1+d) in log relative to their continuous volume. Indeed the height or distinct-rank bound in TWO-263 on the remaining alphabet costs O((1+d)²/m) when the entry is ≤m/2. If d grows use the event that the entry is ≤C(1+d), of probability bounded below. For bounded d take the cutoff √m so that the probability tends to one. In continuous scalar upper bounds drop those exterior arrows. The sorted scalar predecessor chain when present contributes the exact normalized factor from extending a list of b by p weak entries. Scalar links between the long lists hold except on exponentially small events.

**The one contact that matters at bounded d.** For the strict comparison v<h the joint sorted p+b list has one strict separator. Relative to the free b list and its continuous counterpart its normalized factor is

    [S_(p+b)(m−1)/S_b(m)] · [(p+b)!/b!] · m^(−p).

Its log is (p−1)log(1+b/m)+O((1+p)²/m). With a weak comparison v≤h use m instead of m−1, giving p log(1+b/m) with the same order error. In the weak case the scalar factor just described cancels it. For unbounded d, dropping the test on l in ranks and retaining it in continuous volume costs only O(1), as shown above. This gives an upper log contribution at most p log(1+x)+o(1+d) in the strict case, o(1+d) in the weak case.

When d is bounded the test on l must be included more accurately. Pass to fixed p. In continuous ranks the failure probability tends to ρ^p where ρ=x/(2x+y), by ordering the first p entries of the joint list before the first of the independent block. In ranks, writing v for the p-th entry, v−1 tends in law to the sum of p independent nonnegative geometric counts with probability generating function x/(1+x−z) each. Indeed the unused levels of a uniform sorted list are uniformly composed among its gaps. Prescribing the first p gaps with fixed total g has limiting probability (x/(1+x))^p(1/(1+x))^g by the binomial ratio. These limits sum to one. Removing the strict separator does not change v. The independent l−1 similarly has generating function (x+y)/(1+x+y−z). The strict paired block starts below its own separator. Thus the limiting failure probabilities are

    σ^p/(1+x+y) for l≤v,      σ^p for l<v,
    σ=x(1+x+y)/[(1+x)(1+x+y)−1] ≥ ρ.

In the weak-join case the acceptance ratio is at most one. In the strict-join case it is at most 1+x, since

    ρ^p [1+x−1/(1+x+y)] ≤ x

by ρ^p≤ρ and 1+x−1/(1+x+y)≤2x+y. This pays at most the single missing log factor and establishes the same upper bound even at bounded d.

**A macroscopic auxiliary list.** If present, it enters z and then joins the first common high list strictly, by the definition of U after reflection. All but the macroscopic part of the auxiliary path precede its first rank via an opposite comparison, if any such remainder exists. This requires the preceding rank to be above the first. Its restoration costs o(1+d) as in the scalar argument: the first of the long strict paired block has mean O(1) in ranks and O(1/m) in continuous units. The other contact, that the low first rank be below the end of the long auxiliary list, fails with exponentially small probability by separated ramps. In the scalar denominator the auxiliary and common lists meet peak to valley, so the constraint passes by the same estimate. This end therefore contributes only o(1+d).

For completeness, every restored test called exponentially accurate above concerns a fixed positive ramp margin. Removing all outer tests has normalization price at most exp(o(m)) in the directions where restoration is needed. Apart from the costs already bounded, the independent sorted predecessor extension in continuous volume has acceptance 1/binomial(b+p,p) relative to independent predecessor and b lists, with log loss O(p log(e(b+p)/p))=o(m). Finite weak scalar extensions have the same order bound. The far terminal e factor when used costs O(log m) in log. One can normalize the remaining exterior posets independently before applying these estimates, so their possibly small absolute volumes never enter this comparison. The two exterior tests use disjoint variables: with three or more ordinary common lists the first and last paired blocks are different. With only two common lists there is a macroscopic auxiliary list, and its contact to the first low list with a positive ramp margin can be dropped at that same exponentially small cost. This verifies the relative estimates in all cases.

Finally the p charged on an ordinary left side is ≤r if r>0, or ≤N when r=0. On the right it is ≤r when present. Together these are at most d. This gives TWO-290.

### TWO-291. Removing wasted samples and bounding the integer search

Suppose d≥1 on an infinite subsequence of maximizing components. Add these d samples to one macroscopic list, retaining all the others, and realize the new sizes using TWO-287. The new objective m Σ f increases by d(λ+o(1)) by continuity of the derivative at the limiting optimum, since d=o(m). The correction C changes by o(1). The full design has the expansion of TWO-287 even for these nonstationary lists when written at their own normalized sizes, by the same product argument. It therefore strictly improves the bound of TWO-290 since λ>λ_e, a contradiction. With d=0 all common samples and the auxiliary path must be in the macroscopic lists. In particular the auxiliary path is present because N≥1. Its last scalar comparison is opposite to its continuation in the paired graph, by the U rule. The two changes of direction there give AA and all the other isolated reverse links also give AA. The two words are exactly the pair of TWO-287, up to the unobserved global orientation.

To obtain the stated radius, the stationary objectives have negative definite second derivative on their mass hyperplanes at the winning points. For three entries use the strict outer concavity and the strictly decreasing numerator in TWO-278 at its root. For four first optimize the outer split, with strictly negative second derivative. At fixed middle mass the reduced second derivative in the middle split is strictly negative by the sign formula and b>1. By symmetry that split has zero mixed derivative with the middle total at equality. In the remaining symmetric variation the derivative in b is

    2 log[(1+a)(1+2b)/(1+b)²],    a=s/2−b,

with strictly negative derivative. Successive elimination of these strictly concave coordinates gives the assertion by completing squares. Thus a normalized distance e from the corresponding smooth stationary point at total (n+2)/m costs at least c m e² locally. The correction C varies by O(e). The remaining error is O(1/m) uniformly in a compact neighborhood by the sorted counts. Comparing with the nearest sum-preserving rounding gives c m e²≤O(e+1/m), hence e=O(1/m). Taylor expansion back to total n/m gives the branch comparison of TWO-288 with D₂. This completes the result.

### TWO-292. A finite all-pairs control using ordered neighbors

Run python3 -B distortenumerate.py. Each word through n receives a Bernstein forecast and a finite SAMcalc _matvec forecast. The order is identical by the branch and reversal rule. The ratio on any interval is therefore the average of the adjacent ratios weighted by the continuous gaps. Both extrema over all pairs occur among neighbors. The script sorts and verifies the strict order before scanning adjacent ratios with exact integers. It uses n=6,10,14,16 at m=2,4,6,13,40. At n=16 it covers 131071 words per width. At m=2 the largest distortion is attained by BBAABBBBBBAABBBB versus BBBBBBAABBBB. The log ratio is in [6.239237623,6.239237624]. The four other widths at n=16 select the balanced two-turn witness in TWO-271. The minimum at m=2 has log ratio in [−2.960146702,−2.960146701]. All selected pairs and interval bounds are in distortenumerate.txt. These short-word observations are independent of the unspecified onset in TWO-288.

## TWO-293. Width can also shrink a gap

The leading laws above for the **largest** distortion leave room for a different effect in the opposite direction. The negative rows of TWO-292 suggest trying long monotone runs alternating direction without the single reverse links. Use sizes N≥2, k₁,…,k_j≥1 and compare

    B^(N−2) A B W     versus     W,
    W=B^(k₁−1) A B^(k₂−1) A ⋯ A B^(k_j−1).

Let x₀=N/m, x_i=k_i/m lie in a fixed compact subinterval of (0,∞), m→∞. Write H(x,y)=xy/(x+y) in this section. The finite-to-continuous gap ratio satisfies

    log R_m = −log(1+H(x₀,x₁))
             + Σ_{i=1}^{j−1} [log(1+x_(i+1))−2log(1+H(x_i,x_(i+1)))]
             + o(j).

The error divided by j goes to zero uniformly in the number of runs, so for a fixed list this gives the limiting ratio itself.

### TWO-294. Two corner kernels

Use the input 1 versus f of TWO-161 with N as above. Reverse the initial coordinate so that rank i=0 means the largest rank, and use opposite corners for successive ends of runs. Each block is B^k times the reversal in these coordinates. The discrete kernel at i,l≥0 with zero-based ranks is proportional to

    c_(i+l)=binomial(m+k−2−i−l,k−1) / binomial(m+k−2,k−1),

zero for i+l≥m. In continuous ranks rescale distances from the corners by m. Up to a common scalar the kernel is (1−(i+l)/m)_+^(k−1), now with real i,l from 0 to m. Normalizing constants cancel between pair transfer and two scalar masses.

For x=k/m write (r,b)=(1/(1+x),x/(1+x)) in ranks and (exp(−x),x) in the continuous model. To leading order use the following separable scalar and absolute minor kernels, the latter for i<i′, l<l′:

    r^(i+l),
    (b/m)(i′−i)(l′−l) r^(i+i′+l+l′).

Here is a uniform error justification. In the discrete model the consecutive ratio at index z is (m−1−z)/(m+k−2−z). It decreases, and is r times 1+O((z+1)/m) for z≤m/2. Its negative log increment is b/m times 1+O((z+1)/m) there, by taking the difference of the logs of consecutive ratios. In continuous coordinates the negative second derivative of the log kernel is (k−1)/(m−z)², with the corresponding estimate. In either case the absolute minor is the crossed product times 1−exp(−D), where D is the summed or integrated log curvature over the rectangle with sides i′−i and l′−l. This gives both displayed approximations with relative errors o(1) uniformly on the box of indices at most log m.

For an upper bound on the whole domain replace r by r exp(C/√m) and allow an extra factor 1+O(1/√m) per kernel. Indeed the scalar kernel is bounded by the initial geometric or exponential slope. For total index sum Z≤m/2 use 1−exp(−D)≤D and the curvature bound with relative inflation exp(O((1+Z)/m)). Beyond m/2 the discrete determinant is bounded by the crossed product and the integer differences are at least one, so exp(C Z/√m) absorbs the factor m. For continuous indices that last argument needs a change because the differences can be arbitrarily small. On the rectangle expand the determinant by integrating its mixed derivative in i′ and l′ from i,l. Bounding this on a large rectangle alone could lose the exponential at the far corner. Instead use the crossed product times the curvature bound when i′+l′≤m−1, paying at most O(m²) inflation. If i′+l′>m−1 and both differences are ≥1, the crossed-product bound suffices. If both are <1, use the mixed derivative on this small rectangle. The kernel and its first two derivatives are bounded by C exp(−(x−3/m)z) for large m by direct differentiation. The total distance lost in this integration is at most two. If only one difference is <1, integrate the corresponding single derivative and keep the other difference bounded below by one. These derivative arguments also cover rectangles meeting the support boundary since k tends to infinity. All polynomial inflations are absorbed by the indicated exponential for Z>m/2.

For a lower bound restrict every variable to the log m box. In the resulting separable expressions each sum or integral over a vertex uses geometric or exponential decay with exponent bounded away from zero. Restriction loses a factor 1−o(1) per vertex, and the enlarged r in the upper estimate changes each full factor by 1+o(1) uniformly. The initial correction profile on the reversed coordinates tends to

    1−(1+x₀)^(−i−1)    or    1−exp(−x₀ i)

respectively, by the product formula of TWO-162. The actual profiles and differences stay bounded by one, so uniform convergence on fixed boxes and the same tail estimate suffice here. The limiting scalar and pair integrals are strictly positive uniformly on compact parameter sets. At the finish the normalized gap is the index difference times 2/(2m+1) or 1/m. This explains the total o(j) error in log units without imposing any upper bound on j.

### TWO-295. Multiplying the vertex factors

At an interior vertex with adjacent sizes x,y the scalar law has weights proportional to (r_x r_y)^i. The ordered pair contributes the variance of this law after division by the two scalar masses, because its two neighboring differences give (i′−i)². The ratio of the geometric variance to the exponential variance is

    (1+x)(1+y)/(1+H(x,y))².

At the last vertex the variance ratio with just one incident run is 1+x_j. At the start the ordered pair contributes Cov(i,f)/E f under the one-run weights. In ranks with q=1/(1+x₁), r=1/(1+x₀), it is qr/(1−qr). This follows by summing the geometric series against 1−r^(i+1). In the continuous model integration gives 1/(x₀+x₁). Their ratio is 1/(1+H(x₀,x₁)). Each kernel carries in addition the ratio 1/(1+x_i) from b. Cancellation gives TWO-293.

Run python3 -B shrink.py. Five proportion lists at m=8,32,128 are in shrink.txt, including the exact limiting rational predictions. For (1,2,1) the predicted ratio is 54/125, with log about −0.839330. At 128 ranks the actual log ratio is between −0.852782529 and −0.852782528. For (2,2,2,2,2) the limiting ratio is 27/128 and the measured log at 128 ranks is about −1.573068. Signed summand counts refer to the finite and continuous evaluations in that order.

### TWO-296. Which alternating run lengths lose the most precision?

Within TWO-293, with j→∞ as well as m→∞ and the longest word of length n=N−1+Σ k_i, the largest limiting value of −(m/n)log R_m over families whose scaled lengths stay in some compact positive interval is

    max_{x>0} ψ(x)/x,      ψ(x)=2log(1+x/2)−log(1+x).

Indeed log(1+H(x,y))≤[log(1+x/2)+log(1+y/2)]/2 by convexity of z→log(1+1/(2z)) applied to 1/x and 1/y. Thus the total loss is at most Σψ(x_i)+O(1)+o(j), and equality in the limit is attainable by equal optimal lengths rounded to integral ranks. The optimum is the unique positive root of

    x²/[(1+x)(2+x)] = ψ(x).

The left side minus the right is xψ′−ψ. Its derivative has the sign of 2−x² since ψ″=1/(1+x)²−2/(2+x)². It starts at zero and eventually becomes negative. Run python3 -B shrinkbest.py. Eighty SAMcalc sign bisections give 3.07002495558494<x<3.07002495558495 and 0.14877663668964<ψ(x)/x<0.14877663668965 (shrinkbest.txt). Whether arbitrary chronological words can shrink faster on this scale remains open.

## TWO-297. When the runs are fixed, the first perturbation disappears

Run python3 -B shrinkjet.py. For a word w form the coefficient of 1/m in the log ratio of the gap of w and Aw to its continuous value, using the two integer lists of TWO-143. The script differences this coefficient at 2l and l copies of a short word and divides by the extra l copies' letter count. For the single-run blocks A B^(k−1), 1≤k≤20, it takes l=floor(120/(2k)). The largest absolute displayed difference per letter is below 0.0000024. For cyclic representatives of lengths 2 through 9 containing A it takes l=floor(96/(2 length)). For AAB the difference is about 0.630630, whereas AB gives about 1.5·10^(−13). See shrinkjet.txt. The sizes in this test are held fixed while computing the width derivative. The observation suggested a symmetry of the repeating operator.

## TWO-298. Reflecting rank width around a negative half integer

Let B be the m by m upper triangular matrix with ones on and above the diagonal. For positive integer k define

    C_k(m)=B^k (Bᵀ)^k,
    det(I−t C_k(m))=Σ (−t)^p E_(k,p)(m).

C_k is the two-run period operator, since (B^k J)²=C_k with J reversal. The following holds for each fixed k,p≥1.

* E_(k,p) is a polynomial in m of degree 2kp and is **even in m+k/2**.
* It vanishes at integer m from 1−p−k to p−1 inclusive.
* More generally the trace of the p-th exterior power of C_k(m)^r has degree 2kpr and the same reflection symmetry for every positive integer r.

Here negative widths mean polynomial continuation. The reflection is exact.

Use the ordered p-lane trace count on a cycle of 2kr comparison edges in runs of k rises and k falls. The order constraints follow directly by taking minors of the step matrix: subtract consecutive columns of a staircase of zeroes and ones. A minor is one precisely for

    x_(1,u) ≤ x_(1,v) < x_(2,u) ≤ x_(2,v) < ⋯ < x_(p,u) ≤ x_(p,v)

on a directed edge u→v, and zero otherwise. This already forces the within-vertex strict ordering. Matrix multiplication of the minors sums over all intermediate p-subsets by Cauchy–Binet. For r=1 the trace is the elementary characteristic coefficient by expanding the determinant on principal minors.

Label each lane increasingly along its directed edges (the alternating orientation is acyclic), giving the next lane smaller labels than the preceding one. By TWO-267 the unnormalized count is a sum of binomial(m+d−1−D,d) over linear extensions, d=2kpr. This has full degree d since at least one extension exists. Evaluating at −m replaces D by d−1−D with factor (−1)^d=1. That is the count with all label orders reversed, interchanging weak and strict arrows.

Give each vertex height from 0 at a valley to k at a peak, increasing by one on every directed edge. Adding the height to every rank at that vertex converts the original interlacing on m−k levels into the interlacing with strict and weak signs exchanged on m levels. Conversely each rank in a reversed assignment lies above its height and at most m−k plus its height, by the strict directed segments to the two extrema. Subtraction is the inverse. Thus the polynomial P satisfies P(−m)=P(m−k), equivalently P(m)=P(−m−k). The original count is zero below p, and the reversed count vanishes for m≤k since a strict run has k steps. This gives every asserted zero.

### TWO-299. Compute at 100 trits from registers no wider than 25

Run python3 -B runparity.py. Since X=(m+k/2)² suffices, one needs only kp+1 samples m=0,…,kp for E_(k,p). The first p are already zero. At the other widths the script constructs B^k J by the binomial kernel and squares it. SAMcalc transfer_recurrence started on the first basis vector returns order m on every positive width used here, verified before reading the characteristic coefficients. An order smaller than m would require a different determinant computation. Interpolate exactly in X using rational weights.

For all k,p=1,…,5 two further widths kp+1 and kp+3 agree with fresh recurrences and their reflected arguments (runparity.txt). The negative central zeros were checked as well. With D=3^100 and m=(D−1)/2, E_(5,5) has 7733 bits and final twelve decimal digits 127142736975. Its evaluation uses widths through 25, excluding the independent larger-width checks. For k=1 the interlacing for r=1 is a single weakly sorted list of length 2p with p−1 strict separators, giving binomial(m+p,2p). At k=2,p=2 the coefficient of (m+1)^6 in the degree-eight polynomial is zero. At k=2,p=3 the first two terms are [(m+1)^12+11(m+1)^10]/14968800. Thus parity of powers does not fix the signs of the surviving terms.

## TWO-300. A convergent spectral expansion

For every fixed k and every fixed singular-value index, the singular value of B^k divided by (m+k/2)^k agrees for sufficiently large integer m with a convergent even power series in 1/(m+k/2). Consequently any fixed ratio of these singular values has zero first correction in 1/m. In particular this applies to the first two singular values whose quotient gives the inverse contraction over a repeating monotone run. It concerns the spectral rate. Individual finite words can have nonzero first corrections at their endpoints.

Here are details ensuring that coefficient symmetry survives the infinite-width limit. Let z=1/(m+k/2), and write Q_p(z)=z^(2kp) E_(k,p)(1/z−k/2), an even polynomial. For a constant A depending on k alone,

    |Q_p(z)| ≤ A^p (|z|+1/p)^(2kp).

Indeed the 2kp+1 integer nodes m=0,…,2kp have counts at most binomial(2kp,p)^(2k)≤A₀^p, by choosing the ordered lane sets independently. In Lagrange interpolation each factor after multiplication by z is bounded by 1+(2kp+k/2)|z|. The reciprocal node denominator products sum to 2^(2kp)/(2kp)!. The factorial bound gives the estimate. Thus

    D(t,z)=1+Σ_{p≥1} (−t)^p Q_p(z)

is analytic near z=0 with t in any prescribed bounded disk, by locally uniform geometric domination of the tail. At the physical points it is precisely the normalized finite determinant since the coefficients above rank m vanish.

For clarity the limiting zeros are simple. Divide B^k J by (m+k/2)^k and represent it on unit-interval step functions with m equal cells. Its kernels converge in squared integral to (1−x−y)_+^(k−1)/(k−1)! on x+y<1 and zero elsewhere, by the product formula, bounded convergence and the indicator convention for k=1. Thus the squared operators converge in trace norm by the Hilbert–Schmidt product inequality. Equivalently the individual eigenvalues converge by the variational principle, and their sums converge by squared kernel norms, giving uniform control of the eigenvalue tails. Their product determinants converge on bounded t disks by the product bound ∏(1+|t|λ_i)≤exp(|t|Σλ_i). Hence D(t,0) has precisely the reciprocal eigenvalues of the limiting squared operator as its zeros, with multiplicities.

That positive semidefinite operator has infinite rank and trivial kernel by differentiating the k-fold integral. Its p-th exterior power acting on the ordered open simplex has nonnegative kernel by the same interlacing integral as above. It has a strictly positive kernel near every diagonal point in the simplex. At equal starting and ending ordered lists, move all ranks a sufficiently small amount up in k positive steps and then down in k steps. All required inequalities are strict with room for perturbations of the intermediate and endpoint ranks. Any two interior lists can be joined by finitely many such neighborhoods along a compact line segment. For completeness, the top eigenfunction of this compact positive semidefinite exterior operator may be taken nonnegative by the Rayleigh quotient. It is positive almost everywhere by propagation through the neighborhoods. A second independent top eigenfunction orthogonal to it would have both signs. For some positive power the kernel is positive between positive-measure portions of these two signs by the same connectivity argument. Taking absolute values would then strictly raise its Rayleigh quotient for that power, impossible. The largest eigenvalue of each exterior power is therefore simple. Products of the first p eigenvalues give these top eigenvalues by the orthonormal eigenbasis, so no tie is possible between the p-th and (p+1)-st.

The analytic implicit function theorem now applies at each limiting zero. Uniqueness makes the continued zero even in z. Reciprocal and positive square root give the claimed singular values. This supplies a reason for the small slopes in TWO-297 without interchanging a long-word limit and a width derivative.

### TWO-301. Relative second-order perturbation of each mode

For fixed k≥2 let T denote the limiting symmetric kernel operator of TWO-300 multiplied by k!, with kernel K(x,y)=k(1−x−y)_+^(k−1). Use a real eigenfunction f of unit squared mass and signed eigenvalue λ≠0. With h=1/(m+k/2) the corresponding discrete eigenvalue of k! h^k B^k J is

    λ [1+c(f)h²+O(h⁴)],
    24 c(f) = k∫₀¹ (f′)² + (k+2)f(0)f′(0).

The formula concerns individual normalized modes, so subtraction gives the h² coefficient for a log singular-value ratio. Here is a derivation. The integral equation gives smoothness by repeated differentiation. Use midpoint ranks x_i=(i+1/2)h, i=0,…,m−1. The discrete entries where i+j≤m−1 are

    k h ∏_r (1−x_i−x_j+r h),

where r goes in unit steps from −(k−2)/2 to (k−2)/2. The other entries are zero. The first correction to hK is −k h³ K_xx/24 by symmetry and Σ r²=k(k−1)(k−2)/12. For k≥3 this expression uses ordinary derivatives on the open triangle. Missing positive grid points adjacent to the hypotenuse have kernel size O(h^(k−1)) at only O_k(1) sites per row and so cost O(h^k) after multiplication by h. Higher polynomial terms contribute O(h⁴) after summing a row. Replacing the correction sum by its integral costs O(h³) by bounded piecewise derivatives.

For the leading term apply midpoint quadrature in y up to 1−x_i. For k≥3 the integrand and its first derivative vanish at the upper limit. Extending or shortening the interval by O_k(h) to the nearest full cell boundary costs O(h^k), and the derivative at that adjusted end is O(h^(k−2)). The lower boundary contributes h² times ∂_y[K(x_i,y) f(y)] at y=0 divided by 24. This follows by Taylor expansion on each cell, integrating its second derivative term. For k=2 the last positive grid sample is one step below the zero of the linear factor. Integrating through its cell leaves a half-cell tail. Its missing integral is 2 f(1−x_i)h²/8+O(h³), while the endpoint derivative term gives back 2 f(1−x_i)h²/24+O(h³). Together these yield −k h²(Tf)″/24 also at k=2 since (Tf)″=2 f(1−x). These estimates are uniform in i.

Thus applying the discrete operator to the sampled vector gives λ times that vector plus h² times samples of

    [−k(Tf)″ + K_y(·,0) f(0) + K(·,0) f′(0)] / 24

with uniform o(h²) remainder. The sampled norm in weight h tends to one. By the isolated simple limit eigenvalue and the O(h²) residual, the Rayleigh quotient differs from the nearby eigenvalue by O(h⁴) (project off the nearby eigenvector using the fixed gap). Taking the inner product with f gives relative correction [−k∫ f f″+2f(0)f′(0)]/24. Integration by parts with f(1)=0 yields the stated expression. Even analyticity in TWO-300 gives the O(h⁴) remainder after identifying this coefficient, since the signed branch cannot switch sign near a nonzero limit.

### TWO-302. A direction change between two and three

Let c_k be the h² coefficient of the log ratio of the first singular value to the second. Run python3 -B mode2.py. The sign changes from negative at k=2 to positive at k=3. The enclosures include

    −0.04461978 < c₂ < −0.04461977,
     1.24235782 < c₃ <  1.24235783,
    34.15851318 < c₁₂ < 34.15851319.

The intervening tested k=4,…,11 are positive too. This distinguishes the inverse contraction of two-step monotone runs from that of longer examples. The exact eigenvalue formula at k=1 gives a negative correction as well by expanding the cosine of TWO-180.

Details of the certification in mode2.txt follow. Iterate T exactly on 1 and x using T x^i=(1−x)^(i+k)/binomial(i+k,k). Orthogonalize the second resulting polynomial against the first. For a normalized trial v obtain the rational Rayleigh quotient r and squared residual ρ² from integrated polynomial products. The small products use SAMcalc packed_product, and longer ones use a common-denominator Hilbert matrix. The first two trial intervals r±ρ have opposite signs. Subtract their minimum squared magnitudes from the squared Hilbert–Schmidt norm k/[2(2k−1)]. The remaining square root bounds every other eigenvalue in magnitude and is strictly smaller than both interval distances from zero. Denote this cap by b. The corresponding normalized eigenfunction with suitable sign is within e=2ρ/(|r|−b) of its trial, by the spectral decomposition; the other isolated eigenvalue has opposite sign.

Write q=⟨v,(Tv)″⟩ and w=(Tv)(0)(Tv)′(0). In moving to the eigenfunction each differs by at most twice e times its operator norm bound. Use 2 for the second derivative operator at k=2 (reflection times two), otherwise k(k−1)(k−2)/√[(2k−4)(2k−5)] by integrating the squared derivative kernel. For w use k²(k−1)/√[(2k−1)(2k−3)] by the two boundary kernel norms. The interval calculation encloses (−kq/λ+2w/λ²)/24 using these enlarged quantities. Working precision is 96 trits. These are sign checks on the limiting coefficients, independent of a finite grid fit.

### TWO-303. The coefficient grows quadratically

For the first two singular values,

    c_k = k²/4 + O(k)     as k→∞.

In particular the sign is eventually positive. This also identifies the same quadratic term obtained by expanding the alternating loss ψ(x) of TWO-296 near zero. The order of limits differs.

Rescale the operator T to [0,k] by s=kx, preserving the squared norm of its eigenfunctions, and extend by zero. Its kernel in s,t is (1−z/k)_+^(k−1), z=s+t. With ε=1/k it has expansion

    e^(−z)[1+ε A(z)+ε² B(z)]+O(ε³),
    A=z−z²/2,    B=z²−5z³/6+z⁴/8.

The remainder holds in Hilbert–Schmidt norm also after one derivative in s, and in the two row norms at s=0. For example below z=k^(1/8) expand the logarithm and exponential with a bound by ε³ times a fixed polynomial times exp(−z/2), using the same expansion on the differentiated kernel. Above that cutoff the true kernel and derivative are bounded by a constant times exp(−z/2) for large k, and the polynomial-exponential tails are smaller than any power of ε.

Write functions as √2 exp(−s) times a polynomial, with inner product moments j!/2^j. The first two modes in that notation are

    u=1,       u₁=(s−s²)/2,
    v=1−2s,    v₁=s/2−5s²/2+s³,

meaning u+εu₁+O(ε²) and v+εv₁+O(ε²). To justify them let K₀,K₁,K₂ be the three displayed kernel coefficients. K₀ is one half the projection onto u. With Q projecting off u, Q K₁ Q is −1/8 times the projection onto v by expansion of A(s+t). Thus the two eigenvalues are 1/2+O(ε) and −ε/8+O(ε²), with all others O(ε²): eliminate the first coordinate by its separated equation, or rotate the first eigenvector to u and compress to its orthogonal complement. For detail the first vector differs from u by O(ε) by the fixed spectral gap, so this rotation differs from identity by O(ε) and the projected K₀ term after rotation is O(ε²).

Projection of the first eigenvector equation now gives u₁=2Q K₁u. For the second, its component along u at first order is a=−⟨u₁,v⟩=−1/4 by orthogonality. Projection off both u and v gives the other first-order component as −8 times the projection of K₂v+a K₁u, because K₁ maps the subspace perpendicular to u into span(u,v). Normalization fixes the parallel terms. These projections give O(ε²) vector remainders after division by the respective gaps. The same estimates hold in derivative norm and for the endpoint value and derivative. For the first vector this follows directly by applying the differentiated eigen-equation. For the second, K₀ has output proportional to u and the remaining kernels after dividing by the second eigenvalue have bounded derivative and endpoint operators. Projecting off u removes the large K₀ term and the missing u component is already determined to O(ε²) by orthogonality.

Run python3 -B moderamp.py for the exact rational polynomial projection and integration (moderamp.txt). In rescaled variables 24c(f)/k³ is ∫(g′)²+(1+2ε)g(0)g′(0), g the rescaled normalized eigenfunction. The first vector gives −1−3ε+O(ε²) and the second −1−9ε+O(ε²). Subtraction yields the claim. The exact last exceptional k, if there are exceptions above 12, is still to be determined.

## TWO-304. One certificate for infinitely many run lengths

The question left by TWO-303 admits a uniform bound. For every integer k≥64,

    24 c_k/k² > 5.82.

Here is a reproducible proof. It uses exact rational Taylor arithmetic in Python for a variable-order kernel with a moving support boundary, a missing operation in the menu, and SAMcalc TernaryBall at 96 trits for the final spectral enclosures. Run

    python3 -B modeuniform.py 64 9

The last line in modeuniform9.txt encloses a **lower bound**. The earlier attempt at rank six (TWO-304a, modeuniform64.txt, same command with 6) failed the sign assertion because the error allowed in the second mode exceeded the separation of the two slopes. No control_outcome returned for this local check.

### Separated expansion with a one-term error

Set z=1/k, H=1/64. In the scaled variable s of TWO-303 write T for the operator with kernel (1−z(s+t))_+^(k−1). Put

    b_j(s)=s^j (1−zs)^(k−1−j) on [0,k], zero elsewhere,
    G_n=⟨b_i,b_j⟩=n! / ∏_{l=1}^{n+1}(2−lz),   n=i+j,
    D_j=∏_{l=1}^j (1−lz)/j!.

The integral is a beta integral. Use the first R=9 terms of

    T ≈ Σ_{j<R} (−z)^j D_j b_j ⊗ b_j.

Factor (1−zs)(1−zt) out of 1−z(s+t) to see the remaining power is (1−w)_+^(k−1) with w=z²st/[(1−zs)(1−zt)]. Its Rth derivative in w is bounded on the whole positive half-line by the falling factorial at zero. Thus the absolute pointwise error is bounded by the absolute next term even across the cutoff. The operator norm error is at most z^R G_{2R}/R!. In particular, the third singular value is at most z²G₄/2 by using rank two.

Write U for the operator with kernel differentiated twice in s. Its expansion replaces b_j by b_j+2z b_{j+1}+z² b_{j+2} and D_j by (j+1)(j+2)D_{j+2}. The same Taylor argument bounds the error by z^R τ where τ=Σ_{i=0}^4 binom(4,i) z^i G_{2R+i}/R!. Let F be the product of the two linear forms with rows b₀ and −(1−z)(b₀+zb₁), the kernel and its first derivative at s=0. Both row norms are ≤1 by integration and ‖U‖≤1 by the Hilbert–Schmidt integral (before the prefactor its square is 1/[(2−5z)(2−4z)]). For a unit eigenvector g with eigenvalue λ, integration by parts gives

    q=24 c(f)/k³=−⟨g,Ug⟩/λ+2z F(g)/λ².

### What the finite verifier checks

For mode t=0,1 in order of decreasing absolute eigenvalue, construct a trial v=Σ v_j b_j and trial eigenvalue r=z^t L. The coefficients and L are polynomials of degree <R. For reproducibility start with (1,−2t,0,…) and perform 2R+2 sweeps, truncating modulo z^R. Let a_i=Σ_j G_{i+j}v_j. Set L=(−1)^t D_t a_t/v_t. For t=1 update v₀=−Σ_{j≥1}G_j v_j/(G₀−zL). Update all j>t simultaneously by v_j=(−1)^j z^(j−t) D_j a_j/L using the updated v₀. This only supplies candidates. The proof checks the residual directly.

Arithmetic stores exact coefficients through R−1 plus an absolute remainder bound times z^R, using the geometric series for each denominator of G. For products bound dropped terms by absolute coefficients times powers of H, and include all products involving remainders. Formal division is used only to select candidates. The bound(l) operation checks the first l coefficients vanish and encloses the result divided by z^l on 0<z≤H.

With N=⟨v,v⟩ the scaled residual ρ bounds ‖(T−r)v‖/(z^R√N) by summing G_{2R}/R! and

    Σ_{j<R} |(−z)^j D_j a_j−r v_j| √(G_{2j}/N) / z^R.

Each trial gives an eigenvalue within z^Rρ of r. The two intervals have opposite sign and both clear the rank-two cap zC where C=HG₄/2 using the upper enclosure of G₄. This also fixes their order by the printed bounds on |L|. With sign aligned, the unit eigenvector differs from v/√N by at most z^(R−t)δ where δ=2ρ/(|L|−C H^(1−t)). This follows by projecting the residual onto all other modes, including the opposite-sign mode.

Finally let M=|L|−H^(R−t)ρ. Compute the trial slope (q+1)/z using r and the truncated U_R, as

    [−L⟨v,U_R v⟩+2z^(1−t) F(v)+z^t L²N] / [z^(1+t) L²N].

Using the two unit-vector errors in each quadratic form and factoring the differences of reciprocal powers gives the absolute slope error bound

    H^(R−2t−1) [(2δ+τH^t)/M+ρ/(|L|M)]
    +2 H^(R−3t) [2δ+ρ(1/|L|+1/M)]/M².

The two trial slope intervals are inside (−3.001,−2.960) and (−9.055,−8.858) respectively. The sum of their error bounds is below 0.036. Subtracting the two slopes cancels the added one and proves the claim.

### TWO-305. Exactly two exceptions

Run python3 -B modemid.py. Seven polynomial steps in the TWO-302 procedure give strictly positive lower endpoints for all 51 cases k=13,…,63, from 40.2887744 at 13 to 984.0837669 at 63 (modemid.txt). Together with TWO-302 and TWO-304 this exhausts every positive integer. In particular, for each fixed run length k and all sufficiently large m, increasing m **increases** the ratio of the first two singular values of B^k for k=1,2 and **decreases** it for every k≥3. Indeed the analytic series of TWO-300 permits differentiation, and the first nonconstant coefficient has the sign just determined. This is an eventual statement at fixed k. How soon it takes effect may depend on k.

## TWO-306. Shrinkage favors a geometric tail

How much can distortion in the opposite direction cost **per unit length**, allowing even very short fixed lists of long runs? In the limiting problem TWO-293 with finite j≥1 and arbitrary positive x₀,…,x_j, put

    a(x,y)=log(1+xy/(x+y)),  b(y)=log(1+y),
    L=a(x₀,x₁)+Σ_{i=1}^{j−1} [2a(x_i,x_(i+1))−b(x_(i+1))],
    S=Σ_{i=0}^j x_i.

The supremum of L/S is exactly **3(5−2√6)=0.3030615433…**. This exceeds twice the many-run interior rate of TWO-296. It occurs as a limit of histories whose first few runs account for almost the entire length. A single link alone gives at most 1/4 by the arithmetic-geometric mean inequality. Here L is the limiting negative log ratio at fixed positive scaled lengths. The supremum takes place after this limit. The result also supplies a lower bound on achievable loss over unrestricted words by diagonal selection.

Put u=5−2√6 and λ=3u. The needed link bounds are

    a(x,y) ≤ λx+2uy,
    2a(x,y)−b(y) ≤ ux+2uy.

The first follows from a≤xy/(x+y) and the tangent line in x/y at √6/3. For the second maximize 2a(x,y)−ux over x at each y>0. Its derivative decreases strictly from 2−u to −u. At the unique maximum r=x/y satisfies

    (1+r)²+r(1+r)y=2/u,

so 0<r<1+√6. Write A=2/u−1=9+4√6. The derivative in y of the maximized expression minus b(y)+2uy (subtracting both terms) is

    u r²−r(1+r)/(A−r)−2u
    =u(1+√6−r)[r²−(3+√6)r−(6+2√6)]/(A−r)<0.

The maximum after subtraction tends to zero at y=0. This proves the second inequality. Adding leaves even the terminal credit u x_j, giving L≤λS−u x_j.

For sharpness choose x₀/x₁=√6/3 and x_i/x_(i+1)=1+√6 thereafter. As S tends to zero at fixed j, each logarithm equals its linear term plus O(S²). Both link inequalities become equalities at first order. Thus the limiting quotient is λ−u x_j/S and tends to λ as j grows. These nested limits are important since the uniform compact interval of TWO-296 would exclude such tails.

### TWO-307. Numerical route

Run python3 -B lossprice.py for the limiting model with 1,2,4,8,16 links and S=1,10⁻²,10⁻⁴,10⁻⁶. SAMcalc sqrt and native_log enclose L/S at 96 trits. The 16-link design at S=10⁻⁶ gives (0.30306152062,0.30306152063) in lossprice.txt. The last runs in this example require large widths to realize as long integer runs. These intervals measure the limiting functional.

## TWO-308. A fixed budget always wants infinitely many runs

Fix **any** S>0 in TWO-306. Let V(S) be the supremum of L over finite positive lists of that total. There is no finite maximizer. There is a maximizing infinite summable sequence with all entries positive. Every such sequence is unimodal from x₁ onward and has a geometric tail in the ratio sense. More precisely, for

    p=∂₁a(x₀,x₁)∈(0,1),
    x_(i+1)/x_i → (1−√p)/(1+√p).

These are statements about the limiting optimization. An infinite sequence here specifies finite constructions by truncation and rescaling.

**Proof.** Extend a by zero if either argument vanishes. All sums converge absolutely on nonnegative summable sequences by 2a(x,y)≤(x+y)/2 and b(y)≤y. In fact a is 1-Lipschitz in each argument, so truncation and redistribution of residual mass to x₀ preserve the limiting value. A finite positive list gains from transferring an infinitesimal amount from x₀ to a new last entry, since its marginal reward there is 2−1=1 while ∂₁a(x₀,x₁)<1.

For ordering, append a terminal zero. The mixed derivative of a on positive arguments is positive, since ∂₁a=y²/[(x+y)(x+y+xy)] is increasing in y. Suppose x_i>x_(i+1) for i≥1 and some later entry exceeds x_(i+1). Take the last such entry x_j. Reversing the piece i+1,…,j strictly improves L by pairing x_i with x_j and x_(i+1) with x_(j+1). Here x_i>x_(j+1), x_j>x_(i+1), and all one-variable terms are unchanged. Thus a best permutation of the entries from x₂ on, keeping x₁ fixed, has no such inversion. In particular after its first strict decrease it never increases again. The argument works also for an infinite positive summable optimizer. Zero entries between positive entries can simply be deleted for a strict gain.

Take a maximizing sequence of finite lists so ordered. Pad with zeros. The peak among x₁,x₂,… stays bounded away from zero, since

    L ≤ 3x₁/2 + (1/2) Σ_{i≥2} x_i²

by 2a≤(x+y)/2 and b(y)≥y−y²/2, and V(S)>0. We next show a first peak cannot escape to infinity. If its index tends to infinity, extract a coordinatewise convergent subsequence centered at that peak. The limiting entries w_j for j≤0 are nondecreasing, with w₀>0 and total ≤S. Also x₁→0. Sums of squares on the left converge because the entry d places before the peak is ≤S/(d+1).

Cut at an entry y=x_r corresponding to a fixed positive w_j, j≤0. Make y the new x₁ and move all discarded mass to x₀. The part removed through the link into y is bounded above by

    3x₁/2 + (1/2) Σ_{i=2}^{r−1} x_i² + y/2 − b(y).

If there is a first positive w_j, choose it. In this case use the sharper last-link bound 2a(x_(r−1),y)≤2x_(r−1)→0 and the earlier sum bound up to r−1. The removed part has limsup ≤−b(w_j)<0. Otherwise take j far enough left that w_j<1/4 and Σ_{l<j} w_l<1/4. Then Σ_{l<j}w_l²≤w_j/4 and the displayed bound has strictly negative limit. The replacement initial link is nonnegative. Either choice gives a fixed improvement, a contradiction.

With bounded peak index, pass to a coordinatewise limit without centering. All tails beyond the peak are decreasing. The limsup of the omitted reward after position r is at most x_r/2 plus half the omitted sum of squares, uniformly tending to zero by the same summability estimate. Hence the limiting list earns at least V(S). The peak survives. Remove any leading zeros among x₁,x₂,…, which saves the penalty b on the first positive entry if there were zeros. Place any missing mass at x₀. This strictly improves the value if any mass was lost. Approximation by finite lists would then contradict the supremum. Finally if x₀=0, increasing it has marginal reward 1. Proportional reduction of all other entries costs strictly less per unit, because the radial derivative of 2a is ≤(x+y)/2 and the penalties have positive radial derivatives. Thus x₀>0 at the optimum. The finite-list argument forces an infinite positive tail.

For t_i=x_(i+1)/x_i, eventually in (0,1], transfer mass between x₀ and x_i. Equality of marginal rewards gives

    p=2/(1+t_(i−1))² + 2t_i²/(1+t_i)² − 1 + o(1).

The errors vanish as the entries tend to zero. Taking subsequences approaching limsup t_i also forces the preceding ratios to approach that same limsup, since the equation expresses the preceding ratio as a continuous increasing function of the current one up to vanishing error on the limit set. Equivalently the two increasing functions 1−2/(1+t)² and 2t²/(1+t)²−p have equal limsups and equal liminfs. Both extreme ratios therefore solve p=(1−t)²/(1+t)² on [0,1]. The unique root gives the claim.

## TWO-309. A convergent loss curve near zero

For sufficiently small S>0 the maximizing infinite profile of TWO-308 is unique and V(S) is analytic at zero from the right. Specifically,

    V(S) = λS − (K/D²) S² + O(S³),
    λ=3(5−2√6),   t=(1−√λ)/(1+√λ),
    D=1+3(1−√λ)/(2√λ),
    K=(1−√λ)²/2 + t²[(1+t)^(−2)−1/2]/(1−t²).

The curvature coefficient K/D² is between 0.022282967550738 and 0.022282967550739. The first two shares tend to 0.3670068381… and 0.4494897428…, followed by a geometric tail with ratio t. Run python3 -B losscurve.py for these interval evaluations (losscurve.txt).

### Local recursion and proof

Put a price p near λ on each unit of mass. Starting at x, let x W(x,p) denote the optimal extra reward of all later links, with the price charged on later nodes. We need it only for nodes lying in a fixed small neighborhood of zero. The recursion, with y=xv, is

    W(x,p)=max_v [ (2a(x,xv)−b(xv))/x − p v + v W(xv,p) ].

At x=0 the candidate W(0,p)=μ(p)=(1−√p)²/2 gives the strictly concave objective 2v/(1+v)−(1+p−μ)v with unique maximizer t(p)=(1−√p)/(1+√p). Its value is μ. At p=λ these equal the interior price u and reciprocal ratio of TWO-306.

Here are details ensuring a convergent analytic solution. Use bounded holomorphic functions on a small disk |x|<ε with supremum norm, near the constant μ(λ). Allow complex p near λ. In a small fixed disk about t(λ) inside |v|<1/2 take the critical point of the displayed expression, continuing the simple one at x=0 and constant W. The division by x is removable there. This choice works uniformly in |x|<ε, since v derivatives of W(xv,p) through second order differ from those of the constant by at most a fixed multiple of the ball radius by the Cauchy estimates in v. The elementary log terms and their derivatives approach their x=0 limits uniformly. Thus the derivative has exactly one simple zero in that disk by the boundary perturbation inequality on a circle around the simple zero. It depends holomorphically on x and on any analytic variation of the data.

Evaluation at this critical point contracts the function ball by at most 1/2. Interpolate linearly between any two inputs. The derivative of the chosen v drops out by stationarity and the remaining change is v times the input change at xv. Choose the ball small first and then ε and the p neighborhood sufficiently small so the constant center moves less than half the radius. Iteration now converges uniformly to a jointly analytic W, real on real inputs.

For real small nodes this local solution really maximizes over every feasible v≥0 with xv<ε. On bounded v intervals the objective is uniformly close to the original strictly concave function, and in the chosen disk the second derivative remains negative. For large v use 2a(x,xv)/x≤2, b(xv)/x≥v(1−ε/2) and the uniform upper bound on W. This excludes every v above a fixed constant independent of x. Hence the maximizing v is unique, below 1/2 and positive. The recursion gives an upper bound on all tails by telescoping (the terminal value is positive for a finite tail and tends to zero for an infinite one). Iterating its maximizer attains the bound with a summable tail.

For x=x₁ also optimize the initial node x₀. The strict maximum of a(x₀,x)−p x₀ has x₀/x=1/√p−1+O(x), analytic in x,p by its first derivative equation. Its value is (1−√p)² x−(1−√p)² x²/2+O(x³). Differentiating the interior recursion in x at zero eliminates the derivative of v and gives

    W_x(0,p)=t(p)² [1/2−(1+t(p))^(−2)]/(1−t(p)²).

Consequently the entire priced reward, adding x W(x,p)−p x, is

    [3μ(p)−p] x − [K+O(p−λ)] x² + O(x³).

The first coefficient vanishes at λ with derivative −D, and K>0. For p just below λ strict concavity on a small fixed interval gives a unique maximizer x=D(λ−p)/(2K)+O((λ−p)²), analytic at λ. Its total mass is S=Dx+O(x²), either by summing the geometric leading shares (the ratios are uniformly below 1/2 thereafter) or by differentiating the priced maximum with respect to p. The sum is analytic by uniform geometric convergence also for nearby complex parameters. Invert this local mass relation and add pS back to the maximum to obtain the stated curve. Every competitor with that small total is inside the verified node domain. Uniqueness follows from strictness at each step.

## TWO-310. A sharp affine envelope at every budget

Continue with the limiting loss V(S) of TWO-308. Use q=3.07002495558… and ρ=0.14877663669… from TWO-296 as the bulk length and rate. There is a constant C with

    V(S)<ρS+C for every S>0,     V(S)=ρS+C+O(1/S) as S→∞.

The end correction C is positive. It can be found from two independent paths with nonnegative costs. Write

    g(x)=log(1+x/2),        U(x)=ρx−2g(x)+b(x),
    d(x,y)=g(x)+g(y)−2a(x,y),
    B(y)=b(y)−g(y)+max_{z≥0} [a(z,y)−ρz].

Here d≥0 by TWO-296 and U≥0 with zeros only at 0 and q. A path pays U at every node and d on every link. Endpoints q and 0 have zero node cost. Define

* P as the supremum of B(y) minus path cost over finite decreasing paths from y≥q to q, allowing y=q.
* T as the infimum of cost over finite decreasing paths from q to zero.

Then **C=P−T**. In particular the endpoints require only one-dimensional optimization at each step. The initial mass z earning B is outside these paths. Its maximizing ratio z/y for y>0 is the positive root r of (1+r)(1+r+ry)=1/ρ.

To prove this, append zero after the last node and expand. L−ρS is B(x₁) minus total path cost, with an additional nonpositive adjustment if x₀ did not maximize the initial term. This identity also holds for summable lists by passage to the limit. The mixed derivative argument of TWO-308 gives

    d(x,z)≥d(x,y)+d(y,z) for x≥y≥z,

strict for two strict inequalities, since d(y,y)=0. The cost d increases with distance on either side of a fixed endpoint, by the same argument. Thus a path from above q can be split there without increasing cost. Excursions can be removed by omitting interior local extrema, paying at most the larger of the two discarded edge costs on the shortcut. This gives the monotone path formulas. Infinite paths to zero are handled by truncation.

For 0≤y<q the needed boundary inequality is

    B(y)+d(q,y)<B(q).

Indeed on 2≤y≤q the derivative of the left side is positive. Even dropping the derivative of the maximized term, it is bounded below by 1/(1+y)−2q²/[(q+y)(q+y+qy)]. The numerator after clearing denominators is (1+q)y²+(2q−q²)y−q², increasing here and positive at 2. The interval [0,2] is covered by the explicit finite verification TWO-311 below. Thus if x₁<q, prepending q improves the priced objective strictly. Otherwise the path must cross q. A strict crossing permits a strict gain by splitting. If it lands on q exactly, the edge from the last q to a lesser node can be improved by inserting q−ε. The changed edge saves a positive first-order amount because ∂₁d(q,y)>0 for y<q, whereas U(q−ε) and d(q,q−ε) are quadratic. This proves strictness for the attained infinite maximizer.

For the asymptotic reverse inequality take paths within 1/S of the two optima. Their total cost is bounded since B≤log 2−log ρ−1+ρ, obtained by replacing a(z,y) by log(1+z). The left starting node stays bounded by U(y)→∞ and its maximizing z stays bounded too. Outside a fixed small neighborhood of q, total node mass is bounded independently of S since U(x)/x is bounded below there, including at zero by continuity. Inside that neighborhood U(x)≥c(x−q)² for some c>0 by ψ″(q)<0.

Keep at most N=⌊S/(10q)⌋ near-q nodes on each path excluding the endpoint q, retaining those farthest from q. If any are deleted, the last retained distance from q is O(1/√N) by the cost bound. Linking directly to q costs O(1/N) by the quadratic zero of d there. With the neighborhood inside [q/2,2q], at least half the budget remains for a plateau at large S. Keep q at both joins and fill the remaining mass by the nearest integer number of q-sized nodes, adjusting their common length by O(1/S) for exact mass. The total extra node and edge cost is O(1/S). This proves sharpness.

### TWO-311. Boundary verification and trial paths

Run python3 -B lossends.py. It imports the 80-trit interval for q from shrinkbest.py. On each of 200 subintervals of length 1/100 from zero to two, evaluate B at the upper endpoint (increasing by inspection) and d(q,·) at the lower (decreasing). The largest sum is below 0.938917 compared with B(q)>0.971018. The script checks the derivative numerator at 2 as well. The trial paths

    5,4,7/2,q       and       q,2,5/4,2/3,3/10,1/8,1/20,0

give P>1.0923819529 and T<0.3674289100, with C>0.7249530430 by direct interval subtraction before display rounding. The elementary upper bound gives C<1.7472329977. See lossends.txt.

### TWO-312. Turn the infinite path bounds into an ordered sweep

Both end problems can be solved on knots in O(n log n) comparisons for n knots. This count is for the envelope search, excluding the separate cost of forming weights and the precision of arithmetic. The following uses SAMcalc native_exp, sqrt and native_log for weights and outward rounding, and integer comparisons in Python for the changing upper envelope of rational functions. The installed transfer recurrence works with a fixed matrix. The search here creates each candidate from previous maxima.

Work outwards from q on either side, reversing the left path. At a node x keep

    Z(x)=exp(−minimum accumulated cost/2)/√(1+x/2).

Initially Z(q)=1/√(1+q/2). To advance to y, maximize over previous x

    Z(x) [1+xy/(x+y)]

then multiply by exp(−U(y)/2)/(1+y/2). For the terminal zero on the right simply maximize Z over all positive predecessors. For the left starting bonus maximize Z(y)√(1+y/2) exp(B(y)/2), including q. Twice the log of these two maxima gives −T and P on the knots. There is no need for left starts above 5q, since U is increasing there and U(5q) exceeds the elementary upper bound on B minus one, whereas P>1.

Each new candidate divided by an older one is increasing in search order. Indeed, take logs and use the positive mixed derivative of a, with both arguments ordered the same way. Maintain the future winners in a queue with the first knot won by each. Remove expired front intervals. When inserting a candidate, pop from the back while its first remaining knot is beaten, then binary search for the first win against the surviving last candidate, if any. Each candidate is removed at most once. This rule holds also for rounded positive Z. With knots jh use either the lower or the upper fixed-point bound on h for **all** comparisons in one sweep. The multiplier becomes 1+hij/(i+j). It is increasing in h and preserves the ordering argument. Thus rounded sweeps enclose the answer without relying on floating-point branch decisions.

### TWO-313. A cell bound without limiting the number of runs

Run python3 -B lossgrid.py 256 and python3 -B lossgrid.py 65536. The False rows are feasible lower enclosures using knots jq/N. The True rows are upper enclosures. These second rows treat each cell as allowing free travel inside it. Multiple nodes of a monotone path inside one cell can pay just one minimum U there. That minimum is at an endpoint because the only interior critical point of U away from q is a maximum. The cost d between distinct cells is bounded below at the closest endpoints. Thus use the near endpoint y for arrival and the far endpoint w for departure. Normalize Z by √(1+w/2), use the previous departure point in the envelope, and multiply the winning value by

    exp(−min_cell U/2)/√[(1+y/2)(1+w/2)].

For left starts B is increasing, so use the departure endpoint. Right termination uses the same maximum of Z as before, including a final cell with departure zero if needed. This relaxation covers arbitrarily long paths. At N=256 it gives 0.76715674481<C<0.80056602431 (lossgrid256.txt).

At N=65536 the two rows give 0.76955151180<C<0.76982899304 (lossgrid65536.txt). The right path's last positive recorded knot is already the smallest available. This suggested a finer grid near zero.

### TWO-314. Quadratic grid accuracy from removing redundant runs

Use uniform knots jq/N on [q,5q] and square knots q(j/N)² on [0,q], N=65536. The following gives a separate upper bound from exact knot optimization, dispensing with free travel. The total price of discretization is at most **26000/N²**.

Start with arbitrary finite paths arbitrarily close to P and T. Remove redundant nodes while removal does not increase cost, keeping the starting bonus node and fixed endpoints. For an internal node y between x and z, x>y>z, we now have

    U(y) ≤ d(x,z)−d(x,y)−d(y,z)
         = 2∫_y^x ∫_z^y ∂₁₂a(u,v) dv du.

The integrand including the factor two is bounded by 1/(u+v), since ∂₁₂a=uv(2u+2v+uv)/[(u+v)²(u+v+uv)²]. On [1,5q],

    U(y) ≥ 0.003(y−q)².

Indeed U′(x)=ρ(x−2/q)(x−q)/[(1+x)(2+x)], and the coefficient of (x−q) exceeds 0.006 by checking the endpoints of this interval after clearing the positive denominator (a concave quadratic inequality). On [0,1], U(y)≥0.03y since ψ(y)/y≤ψ(1)=log(9/8) by TWO-296.

In a dyadic bin of distances [l,2l) from q on one side above rank 1, any node with both neighbors in that bin therefore needs a product of adjacent distances ≥0.006 l². Each such pair has sum ≥2√0.006 l and the total of those sums is ≤2l. Thus there are at most 14 nodes including the two extremes of the bin. In a dyadic bin of values [l,2l) below 1 the product bound is 0.06 l² by u+v≥2l. This gives at most six nodes.

Collapse nodes at distance <1/N² from q to q, and nodes below q/N² to zero. Changing the outermost affected link at each cut costs at most 2.5 times the threshold by differentiation of d. Other discarded costs are nonnegative. If the initial bonus node is affected, B has Lipschitz constant at most 2. The total change adverse to the objective is below 32/N². Above 1 this leaves at most 36 distance bins on the left and 34 on the right, starting at 1/N² and doubling. Below 1 on the right at most 31 bins suffice starting at q/N². Hence at most 504 left and 662 right free nodes remain.

Independently round each node to the bounding knots with probabilities preserving its mean. A reversal in the rounded path can be removed by the local-extremum argument of TWO-310, and adjacent duplicates can be deleted. This means it suffices to bound the expected cost increase before repairing order. Vary one node at a time. On a cell with positive lower endpoint l we have U″≤1/2 and ∂₁₁d≤4/l because −∂₁₁a≤2/l by the first derivative formula. For the starting node hold the optimizing initial z fixed when evaluating the bonus, giving an upper bound for the new cost with second derivative contribution ≤1+2/l from the negative bonus. The cost curvature per left node is thus at most 4.5, using l≥q and only one incident edge at the bonus node. Its expected increase is ≤4.5(q/N)²/8<6/N² by the variance bound for a two-point variable.

On the right the second derivative is at most 1/2+8/l. For l=q(j/N)² with j≥1 the squared mesh width is ≤9q l/N². Thus each expected increase is at most (1/2+8/l)9q l/(8N²)<34/N². At least one rounding realizes no more than the sum of these bounds, (32+504·6+662·34)/N²<26000/N². Taking the limit over starting paths proves the claim.

### TWO-315. End correction within seven millionths

Run python3 -B lossknots.py 65536. The True row now uses exact knots rounded **up** on both sides. The False row recomputes only the right side rounded down, with zero in the unused left field. The progression of the exponential weight on the right uses the first differences of j², themselves changing by two each step. The left lower bound is already available in the False row of lossgrid65536.txt. Adding those two lower endpoints and using the True row of lossknots65536.txt with TWO-314 gives

    0.76956091347 < C < 0.769566968.

The upper and lower choices can include different numbers of right nodes. The final zero can be reached explicitly or by the equivalent final factor on its predecessor. The lower paths are printed in units q/N on the left and q/N² on the right, beginning at the outer ends. Together with TWO-310 this gives a calibrated asymptotic ceiling on loss in the long alternating-run model, independent of the number of runs. The scale at which the remaining O(1/S) term falls below the displayed numerical uncertainty has not been estimated.

## TWO-316. What the two ends look like

The two optimizations in TWO-310 attain their values on infinite lists.

* On the left there is a unique decreasing sequence y₁>y₂>…>q with limit q and B(y₁) minus total cost P. The initial y₀ is the unique maximizing z in B(y₁).
* On the right there are strictly decreasing lists (w_i) indexed by all integers, tending to q on the left and 0 on the right, of total cost T. For now fix the index by w₀≥q/2≥w₁. Either indexing at equality is harmless.

For existence take monotone approximants, padding by constant q or 0 as appropriate. They stay bounded by TWO-312. On the right shift to the indicated crossing. Pass to coordinatewise limits. Nonnegative costs give lower semicontinuity by taking finite partial sums. Finite cost forces the limiting tails to tend to zeros of U, hence to the specified endpoints by monotonicity and the crossing. Conversely truncate and attach the endpoints directly, with vanishing added cost. This proves attainment and compactness of the normalized optimal lists. The left start exceeds q by TWO-311.

Interior repetitions at positive U can be dropped. A last exact q adjacent to a smaller node is impossible by the insertion argument of TWO-310, which also works with an adjacent larger node. A first exact zero after a positive node x is impossible because inserting ε saves 2a(x,ε)−2g(ε)−U(ε)=(1−ρ)ε+O(ε²). All free nodes therefore satisfy the stationary equations. They are also optimal against replacements temporarily violating order, since such finite detours can be removed.

**Left uniqueness.** Use logarithms of the nodes as variables and minimize cost minus B. Each stationarity equation is strictly decreasing in either neighbor because d has negative mixed derivative. At a monotone list, increasing the node and both neighbors together by the same log increment strictly increases that equation. To see this, one incident edge to v contributes to this simultaneous derivative at x

    2x/(2+x)² − (2/x)[H/(1+H)]²,    H=xv/(x+v).

This is nonnegative for v≤x and at least 2x/(2+x)²−2x/(1+x)² for any v. Adding the log-coordinate second derivative of U gives the lower bound

    x[ρ−2/(2+x)²−1/(1+x)²]>0   for x≥q.

At the initial node, U−B=ρx−g(x)−max_z[a(z,x)−ρz]. The maximized term has log derivative ρx r² with r=z/x<1 for x≥q by its equation in TWO-310. Its second log derivative is ≤ρx r²/(1+x), since implicit differentiation gives −r′/r=(1+r)/(2+x+2(1+x)r)≥1/[2(1+x)]. Thus the initial simultaneous derivative is positive too, using ρ−2/(2+x)²−ρ/(1+x)>0. If two optimal profiles differ, one has a strictly positive maximum log excess over the other at a finite index because the excess tends to zero. Shift the lower profile up by this maximum. Its equation there becomes positive. Reducing neighbors to match the first profile can only increase it, contradicting stationarity.

### TWO-317. There are lengths the right end cannot visit

In a continuous model one might expect to slide the entire right end smoothly from one indexing to the next. This fails. **No optimal right list contains the number 10⁻³⁰**, even though every optimal list passes from above it to below it. The proof also excludes ten other positive nodes.

Write y for a current node and t for the ratio of the next node to y. Let u be the ratio of y to the preceding node. The stationarity equation is

    1/[(1+u)(1+u+y)] = A,
    A=(ρ+1/(1+y))/2 − t²/[(1+t)(1+t+yt)].

This follows by differentiating U and both incident d terms. Thus the preceding pair of state variables is (y/u,u), where

    u=F(y,t)=[√(y²+4/A)−y−2]/2.

For 0≤y≤10⁻⁶ and 0≤t≤1, A>0.324. On this box |F_t|<0.81 and |F_y|<6. Indeed the derivative in t of the subtracted term in A is ≤2t/(1+t)³≤8/27 by writing it as [t/(1+t)]² divided by 1+yt/(1+t). Also |A_y|≤3/2. The absolute derivative of F in A is ≤1/(2A^(3/2)). At y=0 the fixed point is t₀=(1−√ρ)/(1+√ρ). Iterating the Lipschitz bounds from far down the decreasing list gives

    |t−t₀| ≤ 6y/(1−0.81) < 40y

at each such node, since all later nodes are smaller.

Run python3 -B lossorbitfine.py. It uses 320-trit intervals with 360 bisections for q (lossrate.py). Starting at y=10⁻³⁰ with the whole ratio interval above, after 104 backward updates the next computed u is inside (1.00001220781290,1.00001223034361), contradicting strict decrease. At 10⁻⁴⁵ after 147 updates y instead exceeds 3.07006390027230, above q. The entire set of tested exponents 30,35,…,80 is excluded, with the two distinct modes of contradiction in lossorbitfine.txt.

**TWO-317a.** An earlier attempt using 80 trits, 80 bisections and exponents 7 through 25 returned only wide intervals straddling 1 (lossorbit.py, lossorbit.txt). No control_outcome returned for this local diagnostic. Increasing precision and moving farther down the tail work together here. The starting error bound itself decreases with the selected node.

### TWO-318. Only finitely many optimal right ends exist, up to index shift

The exclusion of a single point in TWO-317 suffices. The mechanism is analytic continuation, for which the behavior near **both** limiting states needs justification.

First consider a small positive right node y. Its entire remaining tail is uniquely determined by y, using the local recursion of TWO-309 with p=ρ. Indeed the part of the cost after this node, excluding its U, is g(y) minus the total of later rewards 2a−b−ρ times the new node length in the price term (that is, 2a(x,v)−b(v)−ρv on x→v). The proof of the local fixed point still applies since (1−√ρ)/(1+√ρ)<1/2. All nodes of an optimal continuation are smaller than y. Thus the next node is an analytic function of y near zero, with derivative between 0 and 1 there. Its iterates decay uniformly geometrically for sufficiently small complex arguments.

At the other end take a node x near q and use the stationary equations to solve toward the q limit. Here are details of this second local assertion. Let h_i be deviations from q starting at h₀=x−q and proceeding into this end. Each interior equation is

    U′(q+h_i)+∂₁d(q+h_i,q+h_(i−1))+∂₁d(q+h_i,q+h_(i+1))=0.

At equal q the linearization has diagonal U″(q)+2c and off-diagonals −c, where c=−∂₁₂d(q,q)>0 by d(x,x)=0 and symmetry. Solving for h_i gives an analytic function of its neighbors with both partials c/(U″(q)+2c)<1/2 at zero. In a small complex neighborhood both absolute partials are bounded by some α<1/2. Simultaneous replacement contracts in the supremum norm on a small sequence ball for fixed small h₀. It also contracts with norm sup β^i|h_i| for β>1 close enough to one that α(β+1/β)<1. Iteration from zero gives the same unique solution, analytic in the input and exponentially decaying. This proves the local assertion for either side of q. For real h₀<0 all entries are strictly negative and increase toward zero. Indeed the partials are positive, and a negative interior minimum, even on a tail with its boundary fixed, is impossible by the bound 2α<1. The signs reverse for h₀>0.

Between these neighborhoods the map taking one adjacent pair to the next is analytic and locally invertible along an optimal path. The derivative with respect to either neighbor in the stationary equation is nonzero by the strict mixed derivative. Consequently any one optimal path can be tested for continuation as follows. Fix a small tail node y in the zero neighborhood and vary its value slightly. Generate the next node by the analytic rule there, solve backward over the fixed finite segment into the q neighborhood, and compare the preceding node predicted by this procedure with the analytic q-side rule. This is one scalar real analytic difference. Every nearby optimal list in these coordinates gives a zero.

If distinct optimal lists converge coordinatewise to this list, the difference has accumulating zeros. Indeed a common y fixes the entire list by the tail rule and backward recurrence. Thus the difference vanishes identically locally. All nearby matched paths then have the same total cost. To see this, the tail series of costs and their differentiated series converge locally uniformly by the geometric bounds above (near zero use the analytic ratio to evaluate a(x,xv)). Differentiate the sum and collect each node's two incident terms and U. The stationary equations give zero, with no endpoint terms since the limiting states are fixed. Hence a whole local family is optimal. Monotonicity persists in the finite middle by strict inequalities, and at the two ends by the local rules.

Let E⊂(0,q) consist of values visited by some optimal right path. It is relatively closed. For values converging to an interior point their indices relative to the q/2 crossing remain bounded, since U has positive minimum between that crossing and any compact neighborhood of the point inside (0,q). Use the compactness in TWO-316. At any accumulation point of E the preceding matching argument supplies a local family whose coordinate at that index varies analytically. To ensure an **open** neighborhood of that coordinate, use ordering. Two optimal paths with a common indexing cannot cross. Pointwise minimum and maximum still have the same limits and the sum of their costs cannot increase by the mixed derivative inequality. A strict crossing on any edge would strictly reduce the sum below 2T. A contact without equality everywhere is also impossible, since both sorted lists must be optimal, and the stationary equation at a common node is strictly decreasing in both neighbors. The neighbors must therefore coincide, and equality propagates. Thus distinct members of the family are strictly ordered at every coordinate by their values at y. Continuity gives the open neighborhood.

It follows that the set of accumulation points of E is both relatively open and relatively closed in (0,q). It cannot be the whole interval by TWO-317. It is empty. Infinitely many distinct normalized lists would have a convergent subsequence by TWO-316, with distinct values at index zero by the contact argument and an interior limiting value. This contradicts the absence of accumulation. The number of optimal shapes modulo shifts is therefore finite. Its exact value is still open at this stage.

## TWO-319. A periodic correction with continuous lengths

The number of runs is integral even when each length is real. It leaves a detectable phase in the best attainable loss. For the left and right solutions of TWO-316 form the finite, nonempty set of offsets modulo q

    A = { y₀ + Σ_{i≥1}(y_i−q)
             + Σ_{i≤0}(w_i−q) + Σ_{i≥1}w_i  mod q }.

All series converge absolutely by the local decay in TWO-318. Shifting the right indexing changes a representative by a multiple of q. Then

    V(S)=ρS+C − [q U″(q)/(2S)] dist(S,A+qℤ)² + o(1/S).

In particular S[ρS+C−V(S)] approaches a **nonconstant periodic function**. The correction vanishes to this order at the matching offsets and has strictly positive maxima between them. The finite shape conclusion is essential for this last assertion.

**Construction.** Select the nearest offset. Retain the first ⌈log² S⌉ left nodes and the right list from index −⌈log² S⌉ onward. Join by a block of q nodes, meaning nodes of length q, choosing the integer count so the mass discrepancy is the signed nearest offset error up to o(1). The count is S/q+O(log² S). The omitted tails at q have errors smaller than any inverse power by geometric decay. Adjust the common length of the block to correct the discrepancy. Only the two joins now pay edge cost, O(1/S²) in addition to the original end costs. The new node cost by Taylor expansion is the displayed correction up to o(1/S). Truncation of the remaining infinite right side is allowed by TWO-308.

**Converse.** Use the attained optimizer at S, and let S tend to infinity. Its total excess cost over the two independent end optima is O(1/S) by TWO-310. In detail, x₁ must exceed q eventually. Otherwise the bound with B(q) in place of P would lose at least P−B(q)>0. By unimodality there is a single descent through q. Insert a q node there, allowing exact ties. This changes the mass by q, immaterial modulo q, and can only decrease cost. For the resulting two paths the left and right deficits from P and T, the loss in choosing x₀ instead of its maximizer and the saving from splitting are all nonnegative with sum O(1/S). Keep the split node as the shared endpoint. All entries stay bounded and total path cost is bounded by the bounded bonus. The initial node x₀ stays bounded too, since log(1+x₀)−ρx₀ tends to minus infinity.

Take a subsequence with coordinatewise convergence from the left and around the right q/2 crossing, padding by q as needed. These limits are optimal profiles by lower semicontinuity and truncation exactly as in TWO-316. For the left, a possible initial rise before the descent does not obstruct this argument. An infinite list of finite cost in [q,∞) tends to q. Any genuine initial rise would force an interior maximum or a repeated node above q, removable for a strict improvement. A start at q would lose the same fixed bonus margin as above. Thus the left limit is the unique one. The right limit is one of the normalized optimal lists. On the side tending to zero, convergence of total mass also holds. Indeed costs outside growing fixed windows are uniformly small in the limit because the partial sums converge and the full limiting cost equals T. Near zero U(x)≥0.03x, so no positive mass can escape there.

Here are details of the cuts needed for the 1/S coefficient. Approach q from each outer end. Count the right nodes in this direction starting at w₀, that is, the last node ≥q/2 on that path. All left nodes are in a fixed interval [q,M] and all these right nodes in [q/2,q]. Thus U(x)≥c₁(x−q)² and d(x,q)≤c₂(x−q)² on either interval, with constants independent of S. If R_i is the remaining cost starting at node i toward q, including its node cost, then

    R_i ≥ c₁(x_i−q)² + R_(i+1),
    R_(i+1) ≤ c₂(x_i−q)² + O(1/S).

The second follows by shortcutting the remainder directly to q, since possible savings are bounded by that end's deficit. This remains valid on the left if the prefix needs reordering by removing local extrema. Hence R_i=O(θ^i+1/S) for some fixed θ<1, padding by q for the estimate.

Set m=⌈log² S⌉. On each side make a cut at a node between positions m and 2m whose squared deviation is O(1/(m S)), using the bound on R_m and averaging the node costs. If the side ends sooner use the split q itself. Joining the retained pieces directly to q would cost only o(1/S) per cut. The sum of deviations of retained nodes from q on each of these two sides converges to the corresponding infinite sum in A. Indeed the bound on R_i controls the absolute sum beyond a fixed index J through 2m by O(θ^(J/2)+m/√S). The remaining right small-node mass has already been handled.

The middle nodes between cuts now have total U cost at most the original excess ρS+C−V(S) plus o(1/S), since the retained pieces with their short joins cannot beat P and T. Their deviations from q are uniformly o(1) by the same R_i estimate. There are S/q+o(S) of them by mass conservation, and their total signed deviation has absolute value at least dist(S,A+qℤ)−o(1) by the retained mass calculation. Taylor's formula and the quadratic mean inequality give the required lower bound on cost. The argument applies on a further subsequence of every sequence tending to infinity, which proves the stated unrestricted asymptotic within the limiting problem.

## TWO-320. Enclosing a continuous band of entering nodes

The finite set in TWO-318 can be counted. Use backward indexing in this section. Let y₀=y be a chosen tiny node, y₁ its larger predecessor, y₂ the next larger, and so forth. Write t_i=y_(i−1)/y_i, so t_(i+1)=F(y_i,t_i), y_(i+1)=y_i/t_(i+1) with F from TWO-317. Every optimum has a node in

    [1.30,2.95] × 10⁻³⁸,

because the first node below the upper endpoint has ratio to its predecessor greater than 0.443 by TWO-317 applied at the predecessor. More explicitly, the predecessor of a node below the upper endpoint has size at most three times that node by the formula for F on 0≤t≤1 at tiny y (F>0.31 suffices with factor four). Thus TWO-317 applies there, and 2.95·0.443>1.30.

**Analytic starting uncertainty.** For complex |y|≤4·10⁻³⁸, t at the chosen node is analytic and within 40|y| of t₀ of TWO-317 (here t₀ in that earlier notation means the constant limiting ratio). To see this, number ratios toward zero temporarily by j≥0. For an entire sequence r_j close to the limiting ratio, replace it by

    r_j(new)=F(y r₀⋯r_j, r_(j+1)).

In a closed supremum ball of radius 10⁻⁶ around the constant sequence the two partial derivatives in y and t are bounded by 4 and 0.7 below. The product map has Lipschitz bound (j+1)·0.46^j≤2. Thus this replacement contracts, preserves that ball and has an analytic limit by iteration. Comparing with the constant fixed point at zero proves the stated bound. Every actual optimal small tail lies in the ball by TWO-317 and hence uses this analytic function. The nodes toward zero and their derivatives decay geometrically on interior disks.

**Disk bounds.** The two regions used below are

    early    |y|≤0.01,       Re t≥0.43, |t|≤0.46,
    late     |y−3|≤0.10,     |t−1|≤0.05.

Run python3 -B lossderiv2.py. In both regions |F_y|<4, and |F_t|<0.7 early and <5 late. To reproduce the exact inequalities let Y be the real y center, R its radius, L the lower real bound for t and H its absolute upper bound. Bound |1+y| below by 1+Y−R and |1+t+yt| below by 1+(1+Y)L−RH. Bound Re A below by l using the real center of 1/(1+y) minus its disk error R/[(1+Y)(1+Y−R)], subtracting the absolute bound of the t term. Bound |A| above by h by triangle inequality. In both regions Re A>0 and Re(y²+4/A)>0, the latter by Y²−2YR−R²+4l/h². The bounds for |A_t| and |A_y| follow from

    A_t=−t[2+(2+y)t]/[(1+t)²(1+t+yt)²],
    A_y=−1/[2(1+y)²]+t³/[(1+t)(1+t+yt)²].

For |∂F/∂A| at fixed y use the inverse square root of a lower bound on 4|A|³−(Y+R)²|A|⁴. Early use l³[4−(Y+R)²h]. Late use the smaller endpoint value since the polynomial has no internal minimum for positive arguments. The explicit y derivative at fixed A has magnitude at most (1+|y|/|√(y²+4/A)|)/2. See lossderiv2.txt for the interval bounds.

**TWO-320a.** The first attempt lossderiv.py used independent factors even late, and the upper bound for |F_y| reached 4.46088987 (lossderiv.txt, lossderiv.log). This failed the local assertion. Keeping the common |A| in the polynomial and using the real part for the late square root lowered that bound to 2.54671996. No control_outcome returned.

### TWO-321. Verifier for an interval of starting values

Run python3 -B lossfixed.py. It uses SAMcalc for the source intervals in lossrate.py, then a separate integer Taylor calculation since the menu lacks complex disk remainders for this recurrence. For each band [l,h] in units of 10⁻³⁸ substitute (l+h)/2+(h−l)z in those units. Real |z|≤1/2 covers the band, while |z|≤1 stays in the starting disk. Each variable is a polynomial of degree at most 18 plus an analytic remainder bounded by e on the unit disk. Units are 3⁻²⁵⁰. The initial ratio error allowance is 160·10⁻³⁸ plus source rounding.

The verifier multiplies polynomials by convolution, paying the sum of absolute dropped coefficients, propagated input errors and one last place per rounded coefficient. For division form a candidate polynomial, bound the residual after multiplying back and divide by the lower real bound on the divisor. For a square root use the residual after squaring and the lower bound √(Re argument) for the real part of the principal root, checking that the polynomial candidate itself has positive real part. These are residual identities. In the two regions of TWO-320 omit the two input remainders just while computing F and add their derivative payments afterward by convexity of the regions. Cauchy's estimate bounds each remainder derivative by 2e on the real half-radius. All branch decisions use intervals. The table in lossfixed.txt consists of 55 consecutive bands of width 0.03.

**TWO-321a.** The initial disk implementation lossdisk.py had only wide results on 16 pilot intervals around steps 115–116. The diagnostic lossdiag.py tracked remainder amplification even for nearly constant tiny-node ratios. Separating derivative payments in lossdisk2.py resolved these pilot bands, but their derivative tests used varying indices. The complete cover in lossfixed.py uses a common index for uniqueness. See lossdisk.txt, lossdisk.log, lossdiag.txt, lossdisk2.txt and lossdisk2.log. No control_outcome returned for these local checks.

## TWO-322. Exactly one optimal right end

Here is how the interval signs decide the count. In lossfixed.txt, "turn" means u>1, and "over" means y>q. Both are impossible on an optimum. The remaining two tests use derivatives along the analytic entering family, taken in the direction of increasing y₀.

**Instability test.** If any v_i=dy_i/dy₀ becomes negative, that path cannot minimize cost. The stationary equations hold along the analytic continuation from the small tail up to the preceding index. Their derivatives give a tridiagonal linear equation for v, with strictly negative off-diagonals. Toward the zero end v is positive sufficiently far out by the local analytic rule in TWO-318, whose derivative at zero is positive. Let k be the first index from that end with v_k≤0. Test the second variation with v through index k−1 and zero thereafter. The quadratic form on this vector equals

    −v_(k−1) ∂₁₂d(y_(k−1),y_k) v_k ≤ 0.

This boundary formula follows by substituting the differentiated equations. It is valid by truncation since toward zero v_i=O(y_i) (the derivatives of the local rule divided by its value-to-input ratio are 1+O(y_i), with summable errors), and the cost second derivatives there are O(1/y_i) at comparable neighbors. The boundary term at the far small end therefore vanishes. If equality holds, varying the zero component at k slightly upward makes the form negative by the nonzero mixed term with k−1. In either case a finite truncation has strictly negative second variation, impossible at a minimum with strict inequalities. This justifies every "unstable" row.

**Uniqueness test.** All remaining rows form exactly the contiguous interval [1.87,1.96] in the same units. Throughout it, y₁₂₇>3 and increases strictly, while u=y₁₂₇/y₁₂₈ decreases strictly. These are the "unique" tests. Adjacent analytic calculations agree by the positive square-root recurrence and the common initial function. Suppose there were two optimal paths in this interval. The larger parameter gives positive log excess at 127 and strictly larger excess at 128. That excess tends to zero as i tends to infinity toward q. It attains a positive maximum at an interior node i≥128. At those nodes both paths lie above 3. The interior simultaneous derivative inequality of TWO-316 holds already for x≥3 since 2/25+1/16<ρ. Shifting the lower path up by the maximum log excess gives the same contradiction as there. Hence at most one entering parameter is possible. Existence follows from TWO-316 and the band coverage. A given parameter determines the whole list by TWO-320 and the recurrence.

Thus there is **one** optimal right shape modulo shift. In TWO-319 the periodic function is a single repeated quadratic arc with its peaks halfway between consecutive matching offsets, and its fundamental period is q. The earlier analytic argument TWO-318 gives a separate finiteness proof requiring only a point exclusion.

## TWO-323. Locating the phase

In TWO-319 the constants are now computable without a fine grid. The following displayed values are within 10⁻¹⁶ of their targets.

    P            1.09916226594809326
    T            0.32960135095148375
    C            0.76956091499660952
    A mod q      1.01125772995073664
    q U″(q)/2    0.02676684247906583

These are constants of the limiting problem. In particular the distance in the periodic correction is measured from **1.01125772995073664…**, not from zero.

Run python3 -B lossseed2.py, python3 -B losslope.py and python3 -B lossanchor.py. Python Decimal at 130 digits supplies candidate lists by forward recurrence from the outside on each end and 350 steps of shooting bisection. Only the following checks matter for certification. See lossseed2.txt, losslope.txt and lossanchor.txt. The longer decimals in the last file enclose calculations on the candidates, before the profile error payment.

**TWO-323a.** The preliminary lossseed.py interchanged the ratio and reciprocal in the initial left boundary, giving only two entries and a first size over 245 (lossseed.txt, lossseed.log). The corrected positive root in TWO-310 gives an initial size about 2.89239644 and a following size about 5.53603384 (lossseed2.py). No control_outcome returned.

**Residual payment.** Use log coordinates as in TWO-316. The simultaneous derivative in an interior equation at a monotone triple above 3 is >0.015 by the displayed lower bound there, including the case of monotonicity in the opposite direction. The same bound holds in the optimized initial left equation. One neighbor's derivative in absolute value is 2xy∂₁₂a(x,y)≤xy/(x+y). For coordinates below 4 this is <4. Compare two lists at a maximum positive log excess as in TWO-316. If both adjacent excesses are at most the present one, a log-coordinate residual difference ≤ε bounds this excess by ε/0.015. If one adjacent excess is larger by at most η and the relevant coordinates are below 4, the bound becomes (ε+4η)/0.015. This comparison uses the lower profile scaled up by the present excess, then adjusts its neighbors. In the latter use below the scaling stays below 4 locally, since the profiles there lie between 3 and q<3.071.

Extend both candidate lists by q forever at the bulk end. The 320-trit checks include the first such constant node. The left 203 entries have optimized boundary and interior residuals below 10⁻⁵². The actual initial z at the candidate first node is checked to within 10⁻⁶⁰. The maximum comparison works in both directions, giving log errors <10⁻⁴⁹ apart from the initial z which follows by its formula (its log derivative is between zero and one).

On the right use backward numbering as in TWO-320. There are 326 candidate entries. The starting node is inside the surviving band at about 1.90794834514·10⁻³⁸. Two distinct comparisons are needed.

1. At this same trial starting node the analytic entering path through index 128 differs from the candidate by less than 3·10⁻³¹ per node. The orbit function starts with the full 40y ratio uncertainty and propagates real intervals by the mean-value theorem, evaluating the two partials on the full rectangle at each step. This avoids any assumption about the Decimal initial ratio. The three surviving bands in losslope.txt give dy₁₂₇/dz>0.00002 and |dy_i/dz|<1 through 127 with z the equal-scale interval parameter of TWO-321.
2. From 128 onward the candidate is monotone to q and all its log-coordinate residuals are below 10⁻⁵². Compare the true optimum with the candidate from 127 onward. At 127 the direction corresponding to the larger starting parameter has log excess at 128 at least that at 127 minus 6·10⁻³¹, by the two derivative signs of TWO-322 and the trial discrepancy in step 1. The opposite direction has excess at 127 at most 3·10⁻³¹. Thus a positive maximum at 127 either is already small or can be bounded by applying the residual comparison at 128 with η=6·10⁻³¹. Any later maximum uses η=0. Both directions give absolute log errors below 10⁻²⁷ from 127 onward.

Consequently the two analytic entering paths (true and trial) differ at 127 by <5·10⁻²⁷ in ordinary coordinates. Integrating the derivative bounds of step 1 over the three contiguous bands bounds their earlier differences by 5·10⁻²⁷/0.00002 per entry. Add the trial discrepancy. The omitted tiny tail below the starting node has mass <10⁻³⁷ by TWO-317.

For clarity, summed errors at the constant extensions are finite too. Beyond the last candidate node the true monotone profile lies between that node's true value and q. Write h_i for its absolute log distance from q, indexing toward q. Compare its stationary equation to the all-equal triple at its middle value. The outer neighbor toward q works against the displacement caused by the other neighbor, so 0.015 h_i≤4(h_(i−1)−h_i) by the same derivative bounds. Thus the sum starting at the first padded node is at most 268 times its h there. Converting back to ordinary units costs a factor below four. In total the absolute node errors sum to less than 10⁻¹⁸. The finite candidate masses give the offset on subtracting 421q. Errors in the two end values are bounded by ten times the summed node errors by the first derivatives of the cost terms (one node cost and two incident links, or the explicit initial bonus). These estimates suffice for the displayed precision.

## TWO-324. A positive identity for two-row propagation

How much of the limiting phase survives when length and width grow together? A useful exact simplification of TWO-294 is to **reduce every two-row minor to weighted one-row entries with run length one shorter**.

Write c_k(z) for the normalized discrete kernel of TWO-294, extended by zero at z≥m, k≥2. With integer z≥0, sides a,b≥1, put A=z+h and B=z+a+b−h. Then

    c_k(z+a)c_k(z+b) − c_k(z)c_k(z+a+b)
    = (k−1)/(m+k−2)² Σ_{0≤h<min(a,b)} (B−A−1)c_(k−1)(A)c_(k−1)(B−1).

Telescope c_k(A)c_k(B) as h increases by one. Its change is c_k(A)c_k(B−1) times the difference of consecutive-step ratios evaluated at A and B−1. Subtracting the fractions in TWO-294 proves the identity, including B=m by the zero ratio. If B>m both products are zero. The weights sum to ab. For continuous z,a,b with c_k(z)=(1−z/m)_+^(k−1), differentiate the same product and integrate. The prefactor is (k−1)/m² and the integral uses weight B−A and product c_(k−1)(A)c_(k−1)(B), again of weight ab. At k=2 use the indicator for the exponent-zero kernel.

The input difference has a related simplification. In reversed coordinates f(i) in TWO-294 has increments

    f(i)−f(i−1)=N/(m+N−1) c_N(i),    f(−1)=0,

directly by the binomial difference rule. The continuous derivative is (N/m)c_N(i). Thus the pair transfer can start by adding a single index between the initial two ranks. The constant prefactor of the increment cancels against the scalar profile mass.

## TWO-325. An error bound uniform in the number and imbalance of runs

Keep the pair and list of TWO-293. Write k₀=N, x_i=k_i/m, ε_i=1/k_i+1/m. As m and the **minimum** k_i tend to infinity there is no need to keep the x_i in a compact positive interval. For j≥1,

    −log R_m = L + O(Σ_{i=0}^j ε_i).

Here and below the constants are uniform in j and in the positive x_i under these growth assumptions. A finer version in TWO-326 will keep the first correction. We supply details of the error analysis since the smallest x_i can tend to zero in the phase calculation.

**Single-entry expansion.** Put x=k/m and take r from TWO-294. For d=0,1 expand c_(k−d)(z)/r^z as 1+P_d(z)/m with

    discrete      P_d(z)=[(1+d−x/2)z−xz²/2]/(1+x),
    continuous    P_d(z)=(1+d)z−xz²/2.

The remainder is at most C ε²(1+w)^4, ε=1/k+1/m, w=min(x,1)z in ranks and w=xz in the continuum. The first correction has magnitude ≤C ε(1+w)². For the discrete expansion sum the logs of

    [1−(1+l)/m]/[1−(2+d+l)/(m+k)],   0≤l<z.

On z≤m/2, the second-order remainder in each log **difference** is bounded by C(1+l)[1+min(x,1)l]/m², using the derivative of log(1−u)+u on the intervening interval. Summing gives the stated order. For the continuous expansion use (k−1−d)log(1−z/m)+xz. The normalized kernels are globally bounded by exp(Cε). Indeed in ranks the displayed ratio exceeds one only for x(1+l)<1+d and the positive part of its log there is O(1/m) per term. In continuous coordinates maximize the concave logarithm at z=(1+d)/x. Exponentiating gives the remainder bound for z≤m/2 by Taylor when ε(1+w)² is small and by boundedness otherwise. For z>m/2 the latter argument applies directly.

For the minor divide by the leading expression in TWO-294. The positive identity averages the expansions at d=1, with scalar prefactor ratio (1−1/k)(1−2/(m+k))^(−2) in ranks and 1−1/k in the continuum. In ranks the missing power r at B−1 has been included. With Z=2z+a+b, w now formed using Z, the same bounds apply. The normalized minor is globally ≤exp(Cε), so large polynomial bounds need only be used where ε(1+w)² is small, or to bound the first term and remainder separately.

**Why these pointwise bounds can be multiplied.** In each of the two scalar masses and the pair numerator use the leading separable expressions of TWO-294, including an additional initial index for f or its difference from TWO-324. Extend the leading laws to the whole nonnegative half-line or lattice. Actual kernels impose their own support. The normalized leading variables are independent between vertices. All fixed moments of the incident scaled indices w are bounded uniformly. At an ordinary vertex this follows from exponential or geometric weights with incident parameters, and for ordered pairs the extra squared gap. In ranks one can use the lower coordinate and positive gap as independent geometric variables with the latter tilted by its square. Their moments on scale min(1,x) are bounded for either incident x. The last vertex has the same description with just one incident edge.

For the special first vertex, the scalar with f uses 0≤l≤i with weights r₀^l r₁^i, so use l and i−l. The pair uses i<l≤i′ and weights (i′−i)r₀^l r₁^(i+i′). In the independent coordinates i,l−i,i′−l the tilt is a sum of the last two coordinates, giving a mixture of two product laws. The continuous argument uses the corresponding exponential laws. These facts also bound the l moments for the parameter x₀. The other scalar uses the ordinary single-coordinate law. At leading order the initial sums are precisely the geometric and exponential series of TWO-295. The final forecast factor 2m/(2m+1) contributes O(1/m) in the logarithm.

For an explicit accumulation argument, the normalized edge kernel relative to these independent probability laws is 1+E_i with ‖E_i‖₂=O(ε_i) and its remainder after the first term of L² norm O(ε_i²). Regard the extra initial factor as an edge from a one-point space. Propagate a density normalized to integral one at every step. The constant kernel maps it to one. The E_i term maps it to a function of norm ≤‖E_i‖₂ times its norm by Cauchy–Schwarz. By induction for sufficiently small maximum ε_i the incoming density has norm ≤2 and differs from one by O(ε_(i−1)). Hence the log of the normalizing factor is the independent mean of the first correction plus O(ε_i²+ε_i ε_(i−1)), with no predecessor contribution at the start. Summing proves the bound and shows the total second-order error is O(Σ ε_i²).

### TWO-326. The first bulk correction changes sign at equal length and width

Write g=1/(x+y+xy), h=1/(x+z+xz) for the discrete vertex means on the two sides of a run x, with neighbors y,z and z=0 at the terminal vertex. Let g₀=1/(x+y), h₀=1/(x+z) be the continuous means. Define G=g+h, H=g²+h²+gh and G₀,H₀ similarly. For these three arguments put

    D(y,x,z) = (x−6)/(1+x) + 6[G₀−(1−x)G/(1+x)] + 6x[H/(1+x)−H₀].

Then with x_(j+1)=0,

    −log R_m = L + (1/m) Σ_{i=2}^j D(x_(i−1),x_i,x_(i+1))
                  + O(ε₀+ε₁+Σ_{i=2}^j ε_i²).

D is uniformly bounded. Indeed 0≤g₀−g≤xy/(x+y)²≤1/4, and xg₀≤1, with the same facts on the other side. They bound the differences of G and xH, and the additional factors x/(1+x) control all remaining terms.

For the derivation, the first coefficient of a normalized minor (in units 1/m) from TWO-324 is

    discrete      −1/x + [2+x/2+2Z−x(Z²+a²+b²)/4]/(1+x),
    continuous    −1/x + 2Z−x(Z²+a²+b²)/4.

For example, the weighted mean of A²+(B−1)² is (Z²−2Z+a²+b²)/2 in ranks. With d=B−A−1, telescope (d+1)⁴−(d−1)⁴=8d³+8d to see that Σd³/(ab)=a²+b²−1. The continuous mean of A²+B² is (Z²+a²+b²)/2 by integration.

At each ordinary discrete vertex the pair weight on i<i′ is proportional to (i′−i)²r^(i+i′) where r=g/(1+g). Its sum is r/(1−r)⁴ by geometric summation. Differentiating in log r gives mean 1+4g and variance 4g(1+g) for i+i′. Summing fourth versus second powers of the gap gives E(i′−i)²=1+12g+12g². The continuous versions are 4g₀, 4g₀² and 12g₀² respectively by elementary exponential integration. Scalar weights are geometric or exponential with means g,g₀. Left and right vertices are independent in the leading law. Consequently E(Z²+a²+b²) in ranks is 6+32G+32H, and in continuous coordinates 32H₀. Subtracting the mean minor coefficient from twice the mean scalar coefficient gives 1/x+[x−6−6(1−x)G+6xH]/(1+x) in ranks and 1/x−6G₀+6xH₀ in the continuum. Their difference gives D. The initial vertex affects only the first run and the input increment. Use TWO-325 for their errors and the final forecast normalization.

At equal neighboring lengths the formula collapses to

    σ(x)=D(x,x,x)=x(x−1)(2x+1)/[2(1+x)(2+x)²].

Thus the sign of the first finite correction to the limiting **loss per bulk run** is negative below x=1 and positive above. This is a correction to ψ(x), which is itself positive. It concerns k/m at fixed positive scale, separately from the fixed-k result TWO-305.

## TWO-327. A phase law for actual finite registers

We can now take the two limits together. In the pair construction of TWO-293, take total length n+1=N+Σ k_i, including the initial block. Set S=(n+1)/m. Maximize the exact negative log gap ratio over **all** such integer lists with every length, including N, at least K. Call the result V_m(n,K). Suppose

    S→∞,    m≥c S² for a fixed c>0,
    K/m^(1/3)→∞,     KS/m→0.

For example K=⌈m^(2/5)⌉ works throughout this range. Then

    V_m(n,K) = ρS+C + σ(q) S/(q m)
               − [q U″(q)/(2S)] dist(S,A+qℤ)² + o(1/S).

The first finite correction can match the phase term in size at m proportional to S². If m grows faster than S² the periodic correction survives alone at this order. All constants were determined above, with A a single offset by TWO-322. These are actual finite forecast ratios within the specified family. The lower cutoff is a sufficient regime for this proof.

**Controlling even numerous small nodes.** For any competing list set Δ=ρS+C−L≥0. By the cost identity in TWO-310, Σ_{i≥1}U(x_i)=O(1+Δ) including paths that do not start above q, since B is bounded. In particular the total scaled mass with x_i≤1 is O(1+Δ). The error on these nodes in TWO-326 is initially at most

    O((1/K + m/K³)(1+Δ)),

by bounding 1/m and 1/k_i² in terms of x_i. The larger nodes number at most S, so their total correction is O(S/m); the first two errors are O(1/K). A competitor within o(1) of ρS+C in actual loss therefore has Δ=o(1). Such competitors exist by the construction below. This forces x₁>q by the strict bonus margin of TWO-310. Both x₀ and x₁ are in compact positive intervals, since U is coercive at infinity and the optimized initial bonus must be approached. Specifically x₁ is bounded and at least q, the optimal x₀ varies continuously and stays positive there, and the cost of a nonoptimal x₀ is at most Δ by the same path bound. Hence ε₀+ε₁=O(1/m).

For any 0<d≤1 delete **all** nodes of size at most d, retaining the terminal zero. On an internal deleted segment, directly connecting its two larger neighbors costs no more than the former link from the larger neighbor to the segment by monotonicity of d(x,y) in the distance to the other side. For a deleted final segment the new link to zero costs at most the entry link plus 2.5d. Applying the affine upper bound at the new mass shows

    Σ_{i≥1, x_i≤d} x_i = O(d+Δ),

using U(x)≥0.03x there. Bin sizes dyadically starting at K/m. Bins [d,2d) up to one have O(1+Δ/d) entries (use threshold one at the top). Summing yields

    Σ_{x_i≤1} (1/m+1/k_i²)
        = O(log(m)/m + 1/K² + Δ[1/K + m/K³])
        = o(1/S) + o(Δ).

A candidate within O(1/S) of ρS+C in actual loss must thus have Δ=O(1/S). For any such candidate the total edge correction from small nodes is negligible to order 1/S. Among nodes of size above one all but O_η(1) have distance less than any fixed η>0 from q, by the U bound. Their count is S/q+o(S), since the total mass of the exceptions is bounded for fixed η (U grows linearly at infinity). Small nodes can interrupt these runs at most o(S) times. Indeed an excursion from above two to below one must either pay an edge cost bounded away from zero or contain a node in [1,2] with U bounded away from zero. The total edge and node cost is bounded. Hence continuity and boundedness of D in TWO-326 give precisely σ(q) S/(qm)+o(1/S) as the aggregate correction. The limiting upper bound follows from TWO-319.

**Integer construction.** Use the matching-offset construction there. Truncate the right tail at the first node below 2K/m, omitting it and all subsequent nodes. This costs O(K/m)=o(1/S) in both mass and end value by geometric decay. The number of retained nodes in that tiny tail need only be O(log S) even if m is very large. To ensure this, use threshold max(2K/m,S⁻²) instead. Round every retained end length in rank units to the nearest integer. This costs O(log²(S)/m)=o(1/S) by the Lipschitz bounds. Fill the remaining integral rank budget with the same number of middle nodes as in TWO-319, rounding the equal allocation to its two nearest integers with the required multiplicities. Changes of individual lengths from the equal allocation are ≤1/m and sum to zero. Taylor's formula bounds their extra U cost by O(S/m²), with the same order for the formerly zero internal edge costs by the quadratic diagonal zero. Changes at the two joins are O(1/m). Thus Δ has the value in TWO-319 to o(1/S). The small-node estimate and bulk average apply directly to this design, proving attainability and completing the argument.

## TWO-328. Pair the rank and continuous calculations

The growing lower cutoff in TWO-327 can be replaced by a sufficiently large fixed integer. The key is a **per-run error of order 1/m** even for runs much shorter than the rank width. The comparison is between normalized kernels after removing the leading vertex factors. Each of the two kernels by itself can have errors of order 1/k. Here are the details.

### A common set of independent variables

At an ordinary vertex let the incident parameters add to v. The continuum scalar coordinate is E/v for a unit exponential E. The rank coordinate is floor(E/w), where w is the sum of log(1+x) over incident x. Since v/(1+v)≤w≤v, the displacement is bounded by 1+E. The ordered-pair lower index has the same construction at twice the rates. The continuous gap is the sum of three fresh independent unit exponentials divided by v. The discrete gap is the sum of the three corresponding floored variables plus either 1 or 2, with respective probabilities 1/(1+r) and r/(1+r), r=exp(−w). This follows by expanding r(1+r)/(1−r)³=Σ d² r^d. Thus every coordinate displacement has all fixed moments bounded absolutely, and the scaled sizes needed in TWO-325 have the same property. Couple each ordinary vertex independently.

For the minor the continuous weight B−A on 0≤h≤min(a,b) has quantile at u∈[0,1]

    h=(a+b−√((a+b)²−4uab))/2.

It is 1-Lipschitz in each side length separately. For example ∂h/∂a=(ub−h)/(a+b−2h) lies in [0,1] by h(a+b−h)=uab and h≤min(a,b), with boundary cases by continuity. The discrete weights B−A−1 are exactly the integrals over unit cells for integer side lengths. Hence apply the same quantile and floor it for the discrete sides. All resulting argument differences have bounded moments, including the shift by one in B−1.

### Comparing the normalized kernels

For k≥K₀ sufficiently large the normalized scalar factors in TWO-325 differ in L² by O(1/m) under this coupling. For x≥1 this already follows from the individual estimates. For x≤1 put h=k−1−d, d=0,1, and at a common integer index z≤m interpolate the two normalized factors by

    exp(z ∫₀ᵏ du/(m+t u)) ∏_{j=0}^{h−1} [1−z/(m+t j)],    0≤t≤1.

At zero this is the continuous factor and at one the rank factor by the binomial formula. For z≤m/2 the logarithmic derivative in t is

    z [Σ_{j<h} j/((m+t j)(m+t j−z)) − ∫₀ᵏ u du/(m+t u)²].

Replacing the second denominator of each summand by m+t j costs O(z²k²/m³) after the outer multiplier. Comparing the remaining sum to the integral costs O(zk/m²) by monotonicity and the bounded number of missing terms. Thus the derivative is O((xz+(xz)²)/m). The interpolant is uniformly bounded since log(1−v)≤−v and the sum of reciprocal denominators differs from the integral by O(1/m).

For m/2≤z≤m each product argument z/(m+t j) is ≥1/4. The quadratic term in log(1−v)≤−v−v²/2 shows that even after dropping one factor the product with its exponential prefactor is O(exp(−c k)) for some c>0. Differentiate directly, obtaining O(k² exp(−ck)/m)=O(1/m), including z=m. Beyond m both factors are zero. Finally the continuous normalized factor has absolute z derivative O((1+xz)/m) by differentiating the expression at t=0 (on the far half use the same one-factor deletion). This handles the coordinate displacement and proves the claim, also in every fixed finite moment norm. For the minors apply the positive average in TWO-324 and the same argument, since the two remaining prefactors differ by O(1/m). This proves the coupled estimate.

### Mixed expansion for arbitrary lists

For any set I⊂{2,…,j} of marked runs, the following refinement of TWO-326 holds whenever m and all k_i exceed a sufficiently large absolute constant:

    −log R_m = L + Σ_{i∈I} D_i/m
        + O(ε₀+ε₁ + (j−1−|I|)/m + Σ_{i∈I} ε_i²).

Here D_i=D(x_(i−1),x_i,x_(i+1)). First omit the normalized input and first-run factors (replace by one) in both calculations at cost O(ε₀+ε₁). Then replace each unmarked discrete normalized kernel with its coupled continuous version at cost O(1/m) per change. This cost estimate follows by propagating densities from both sides of a changed edge by TWO-325. Their normalized norms are ≤2, so the integral against the kernel changes by at most four times its L² change. Each relevant integral is 1+O(max ε_i), uniformly bounded away from zero.

For the remaining marked replacements use the independent means plus error from the two neighboring densities. More explicitly a replacement at i contributes the mean difference plus O(ε_i²+ε_i(ε_(i−1)+ε_(i+1))) when using individual error bounds. If a neighbor is unmarked, its cross term here could be too large. Use instead the coupled O(1/m) bound for the **difference** of kernels in the density error, so this cross term costs O(ε_neighbor/m) and can be charged to the unmarked neighbor at most twice. For marked neighbors use the original quadratic estimate. At the omitted first edge the incoming density is constant. This proves the mixed expansion, including the O(1/m) forecast normalization. The special first vertex therefore requires no coupling assumption.

## TWO-329. Fixed minimum length and a wider phase regime

The conclusion of TWO-327 holds whenever

    S→∞,   m/(S log S)→∞,   K≥K₀,   KS/m→0,

for some absolute constant K₀. In particular one can use a sufficiently large fixed minimum run length. Here the bulk correction can be much larger than the oscillation of interest. It must be subtracted accurately. We give the estimates for that subtraction.

Write Δ=ρS+C−L as before. Mark all runs from index two with x_i≥1. The terms D_i are bounded, and the number of marked runs is at most S. The small-node mass is O(1+Δ) by the cost identity. The mixed expansion thus bounds the total correction by O(S/m+(1+Δ)/K). For a candidate with actual loss at least ρS+C−o(1), choose the absolute lower bound on K large enough that Δ is below half the fixed bonus margin P−B(q). The construction in TWO-327 supplies such a candidate as will also follow from the estimates below. Thus x₁>q and x₀,x₁ stay in compact positive intervals. For x₀ this follows from the positive uniform gap at zero on that compact x₁ range, choosing K₀ still larger if required. The initial error is O(1/m).

Two shortcut estimates now apply to the limiting functional, with no ordering requirement on the candidate.

* The nodes up to size d≤1 have total mass O(d+Δ) by TWO-327. Hence there are O(log m+mΔ/K) small nodes altogether.
* For 0<d≤1 the nodes within distance d of q have total squared deviation O(d²+Δ). Keep the first and last such nodes and shortcut between them, deleting the intervening nodes. The new edge costs O(d²). Compare with the unrestricted priced bound C at the new mass. Since U is at least a constant times squared distance here, this proves the claim, also when fewer than two nodes qualify.

The sum of absolute deviations among nodes within distance one of q is O(1+SΔ). Indeed split into dyadic bins of distances [d,2d] down to order 1/S. Each contributes O(d+Δ/d) by the second estimate, and the remaining O(S) nodes cost O(1) in total deviation. Nodes above one outside this neighborhood have bounded total mass by U. Thus the count near q is S/q+O(1+SΔ). The number of interruptions by small nodes is bounded by the argument in TWO-327. Using bounded first derivatives of D near the bulk triple now gives

    −log R_m = ρS+C−Δ + σ(q) S/(qm)
        + O(log m/m + S/m² + (S/m+1/K)Δ).

The first two errors are o(1/S) because m/(S log S)→∞. For the integer construction of TWO-327 retain only O(log S) nodes at each q end instead of log² S, with a sufficiently large constant by the proved geometric tail bounds. Then all end rounding errors are o(1/S). The equal middle rounding costs O(S/m²). The construction has only O(log S) unmarked nodes, so the 1/K term multiplying Δ in the last display can be omitted for this construction. This proves the claimed lower bound and the coarse attainability used above. Comparing with the optimum and choosing K₀ large gives Δ=O(1/S) there.

Finally set H=√(m/S) and remove all nodes of size ≤H/m, of total mass a=O(1/S) at the optimum. In the mixed expansion the unmarked nodes larger than this threshold cost O(log m/m+Δ/H)=o(1/S) by the first shortcut estimate. Those removed cost at most C₁ a/K in the error bound, for an absolute C₁. The change in the limiting **unpriced** reward on removing them satisfies

    L ≤ V(S−a)+O(H/m),

since internal shortcuts never increase edge cost, the terminal increase is O(H/m), and the removed U terms are nonnegative in the priced identity L−ρS=B−cost with the initial adjustment. For this last inequality one must also restore the price ρa. The exact removal gives the slightly more explicit bound

    L ≤ V(S−a) + Σ_removed [ρx_i−U(x_i)] + O(H/m)
      = V(S−a) + O(a H/m + H/m),

using ψ(x)=O(x²) near zero. This is the preceding unpriced inequality. By TWO-319, V(S−a)=V(S)−ρa+o(1/S) since the squared periodic distance is Lipschitz. Choose K₀ with C₁/K₀<ρ. The negative term pays the full remaining error. This proves the upper bound to o(1/S) and completes the extension.

### TWO-330. Compare the remainders as well

There is a stronger expansion behind TWO-328. For the same sufficiently large absolute cutoff and m, uniformly in j,

    −log R_m=L+Σ_{i=2}^j D_i/m +
           O(ε₀+ε₁ + (1/m) Σ_{i=2}^j ε_i).

The difference from TWO-326 is that the second-order payment is now O(1/(m k_i)+1/m²) instead of O(1/k_i²+1/m²). This matters when there are many scales present. Here is a derivation.

Use the coupled inputs of TWO-328. For x≥1 the bound already follows locally from TWO-325. For x≤1, z≤m/2, use the derivative of the interpolated logarithm in TWO-328. Its more precise form is

    −(d+3/2)zk/(m+tk)² + z² k²/[2m(m+tk)²]
      + O(z/m² + z²k/m³ + z³k²/m⁴).

Indeed for f(u)=u/(m+tu)² the difference between the left sum through j=k−1 and the integral is −f(k)/2+O(k/m³), by trapezoids and f(0)=0. The additional 1+d missing terms each remove f(k)+O(1/m²). For the quadratic term use the integral of u/(m+tu)³, with sum error O(k/m³). The rest follows by geometric expansion in z/(m+tj)≤1/2. Integrating in t gives exactly (P_d(discrete)−P_d(continuous))/m to error O((1+xz)³/(mk)). Both log magnitudes are O((1+xz)²/k) and bounded above by a constant, while their difference is O((1+xz)²/m). Thus exponentiation preserves the displayed first difference up to O((1+xz)^4/(mk)) by the mean-value theorem. For z≥m/2 the earlier O(1/m) difference and the explicit polynomial difference satisfy that last bound directly, since xz≥k/2.

Moving the continuous argument to the coupled position costs the same order in every fixed finite moment norm for the **remainder**. To see this, for z≤m/2 differentiate the continuous log explicitly. Its derivative is [(1+d)−xz]/(m−z). Subtract P′_d/m after exponentiating and use the scalar correction bound of TWO-325 to get O((1+xz)³/(mk)). Farther out use the derivative bound of TWO-328 and xz≥k/2. Integrate between positions and use the bounded moments of the displacement and scaled positions.

The product statement for the two normalized factors in a minor follows by expansion. Each deviation from one has fixed moment norms O(1/k), its change between coupled models has norms O(1/m), and the difference of the deviations after removing their first terms costs O(1/(mk)). Thus products of deviations change by O(1/(mk)) by Hölder's inequality. The same bounds hold for the explicit prefactors by direct expansion. Average by the common quantile, yielding the minor version with its own first coefficient from TWO-326.

Finally telescope the replacements by changing one edge at a time. At edge i the difference of normalized kernels costs O(1/m) in L² and has independent mean equal to the difference of first coefficients divided by m plus O(ε_i/m). Using the two neighboring propagated densities instead of the independent mean costs O((ε_(i−1)+ε_(i+1))/m), because the density deviations from one have those L² sizes. Taking the log difference costs a further O(ε_i/m) since both integrals are 1+O(ε_i). Omit the special input and first factors as in TWO-328. Summation gives the claim.

### TWO-331. Short-run corrections telescope with a signed remainder

For a triple y,x,z from TWO-326 let a=y/(y+x), b=x/(x+z), e=b−a, and define

    F(t)=t−5t²/2+5t³/3.

For x≤1, **uniformly in the two neighbors**, including z=0,

    D(y,x,z)=6[F(b)−F(a)] − 3e²+2e³ + O(x).

In particular the nontelescoping leading term is at most −e². For verification put A=1−a and B=b. Then xg=A/(1+xa), xh=B/(1+x(1−b)), xg₀=A, xh₀=B. Substitute into D. The constant term divided by six is

    (A+B−1)[2(A+B)²−2(A+B)+1−5AB],

which expands to the displayed formula. The Taylor remainder is uniform since a,b∈[0,1] and denominators are at least one. Consecutive triples share the outgoing ratio of one as the incoming ratio of the next. Thus an arbitrarily long string of small runs can contribute at most a bounded amount plus a constant times its total scaled mass. A geometric string has e=0 throughout its interior.

## TWO-332. The full regime S=o(m) with sufficiently long runs

For the exact pair optimization TWO-327, the phase formula holds throughout

    S→∞,    S/m→0,    K≥K₀,    KS/m→0.

This includes every growing budget S=o(m) for any sufficiently large fixed minimum run length. We now prove the extension beyond TWO-329.

**Upper bound.** The initial coarse argument of TWO-329 only needs S/m→0. Again focus on Δ bounded by a sufficiently small constant, so x₀,x₁ are bounded above and away from zero. On nodes with x_i≥1 the previous D sum argument gives σ(q)S/q+O(1+SΔ), prior to division by m. On nodes below one apply TWO-331 separately to each contiguous string. There are only O(1) such strings: an interruption by a node in [1,2] costs a fixed U, and every direct transition from below one to above two costs a fixed d. The total scaled mass below one is bounded as well. Hence the upper contribution of all such strings to the D sum is O(1).

For the remainder in TWO-330, a dyadic bin [d,2d) below one contributes at most O((1+Δ/d)/(m²d)). Summing from K/m costs O(1/(m K)+Δ/K²). Larger nodes cost O(S/m²). Both 1/m and S/m² are o(1/S). The integer construction below now implies Δ=O(1/S) at an optimum after absorbing the fixed small coefficient of Δ, just as in TWO-329. Finally separate nodes below H/m, H=√(m/S), in the remainder bound. Above that size the bound is o(1/S). Below that size with total mass a it is O(a/K²) since 1/(mk_i)=x_i/k_i². The last deletion argument of TWO-329 pays this cost and gives the upper bound.

**Rounding without losing one unit of precision per end node.** Use O(log S) near-q end nodes with sufficiently large logarithmic multiplier. Retain the tiny right tail only down to max(2K/m,S⁻²) as before. To bound end rounding, first consider these changes in the exact infinite optimal profiles, keeping all other nodes unchanged. Round to multiples of 1/m, including the initial node. The priced cost has zero first derivative at every changed coordinate. Along this interpolation its second derivative in the rounding direction is bounded by a constant times

    m⁻² Σ_changed (1+1/x_i).

Indeed the one-variable terms have bounded second derivatives, and the edge log a has pure second derivatives bounded by twice the reciprocal of the corresponding coordinate and mixed derivative ≤1/[2(x+y)]. The rounded coordinates stay comparable to the originals. At the small end successive original ratios are bounded away from one by TWO-318, so the reciprocal sum there is O(m/K). Thus this rounding costs O(log(S)/m²+1/(mK))=o(1/S). Now cut the tails. The zero-end cut and change of its single join cost O(K/m+S⁻²+1/m)=o(1/S). The two q-end joins remain within O(1/m) plus an arbitrarily small inverse power of S of q before adjusting the middle. The retained mass changes by O(log(S)/m)=o(1), enough for the nearest-offset construction of TWO-319. Allocate the integral middle exactly as in TWO-327.

On this design the small-run D sum is bounded also from below. On the tail the successive length ratios converge geometrically to their limit by the analytic zero-side rule, so the squared ratio changes in TWO-331 are summable. Rounding adds errors O(1/(m x_i)) in the normalized ratios there, with bounded sum by the same geometric estimate. The very last ratio involving zero adds one bounded term. Therefore the small-run sum is O(1) in absolute value. The remainder of TWO-330 is o(1/S) by the reciprocal sum. This gives the required lower construction. In particular the logarithmic restriction of TWO-329 is removable.

## TWO-333. Reading the bulk term directly from the first two modes

Define G(k,m) as the log of the first-to-second singular ratio of B^k divided by that of its continuous counterpart (the logarithm acts on the whole quotient). Then for k,m both large,

    G(k,m)=ψ(x)+σ(x)/m+O((1/k+1/m)²),    x=k/m.

For clarity, at fixed k,m it is the limiting loss per run on repeating that run indefinitely. Indeed the scalar growth is by the largest eigenvalue in magnitude of B^k J, and the absolute two-row transfer has growth equal to the product of the first two singular values. The scalar and pair weights at both ends have positive projection on the respective nonnegative top modes. The leading normalized kernels of TWO-325 are constant one under the interior vertex probability measures. After splitting the separable factors symmetrically between adjacent edges, their perturbations are symmetric Hilbert–Schmidt kernels of norm O(1/k+1/m). Thus for sufficiently large k,m both top modes are simple with strict absolute gap, and the endpoint projections do give the growth rates. In more detail each measure is proportional to the square of the separable row factor, including the pair difference when applicable. Conjugation by multiplication by that factor turns normalized transfer into the original kernel up to a constant. Zero extensions outside the actual register simply add zero modes. The unnormalized end factors in the actual transfer have the required inner products by positivity and finite support. Taking j→∞ in TWO-326 gives the formula. This argument also gives the error O(1/(mk)+1/m²) by TWO-330.

### TWO-334. Second bulk coefficient by exact low-degree quadrature

For x in any compact subinterval of (0,∞),

    G(k,m)=ψ(x)+σ(x)/m+τ(x)/m²+O(m⁻³),
    τ(x)=[8x⁶+80x⁵−21x⁴−274x³−317x²−216x−72]/[16(1+x)²(2+x)⁴].

Here are details of the computation. For a normalized edge write its expansion as 1+P/m+Q/m²+… under the leading vertex probability measure. Let μ=E P. The log of the top eigenvalue of this normalized edge has second coefficient

    E Q + E[(E[P|first vertex])²] − 3μ²/2.

Indeed project the first-order eigenfunction equation off constants. Its mean-zero solution is E[P|first vertex]−μ. Inserting this in the second-order equation gives E Q plus its variance before taking the log. The error is uniform by the Hilbert–Schmidt expansion below and the unit gap at the leading projection. Use twice this log for the scalar transfer minus once for the absolute minor transfer, then discrete minus continuous.

For scalar c_k(z)/r^z the log coefficient at order a is

    lattice      Σ_{j=0}^{z−1} [(2+j)^a/(1+x)^a−(1+j)^a]/a,
    continuous   z^a/a−xz^(a+1)/(a+1).

Use the exponential coefficients through order three. For a minor take the difference of the two product expansions, dividing by the leading factor b times the two gap lengths and removing one power of 1/m. The order-three numerator has degree at most six and vanishes separately when either gap is zero. Thus Q for a minor is polynomial of total degree at most four, and P has degree at most two. This calculation is also justified by the positive formula TWO-324, which avoids division by small gaps in remainder bounds.

Run python3 -B losssecond2.py. SAMcalc packed_product builds the Lagrange basis on five integer nodes for each coordinate, using nodes 1 through 5 for a pair gap. The script integrates that basis by exact moments, checking the first five powers. These quadrature weights need not be positive. The lower coordinate and gap of an ordered pair are independent. In ranks the lower coordinate has geometric parameter r² with r=(1+x)^(−2), and gap moments are geometric moments at r shifted by two orders and divided by the second moment. The continuous versions use exponential rates 4x and 2x. Conditional squaring requires only degree four as well. The resulting values include τ(1/2)=−187/900, τ(1)=−203/1296, τ(2)=−307/9216 and τ(3)=63/800.

To verify the formula for all x, run python3 -B losstau.py. The common denominator

    (1+x)² [x(x+2)(x²+2x+2)]⁴

suffices. To see this without introducing spurious factors, use the positive minor expansion with the scalar kernels c_(k−1). Their first and second coefficients have denominators at most (1+x) and (1+x)² and bounded coefficients as x→∞. Averaging polynomials in the telescoping index introduces no x dependence. The resulting expressions are polynomial in the four endpoint coordinates by the difference calculation above. Equivalently interpolate the at-most-fourth-degree coefficients on the fixed integer nodes: each value there uses a finite sum in TWO-324 with the same denominator bound. A rank lower-coordinate moment of order l has denominator dividing [x(x+2)(x²+2x+2)]^l by the geometric series. A positive-order gap moment of order l has denominator dividing [x(x+2)]^l(x²+2x+2) by differentiating the geometric sum and dividing by its second moment. All stay bounded as x→∞. Continuous moments and log coefficients introduce at most four inverse powers of x overall, and after the moments the terms remain bounded at infinity (each power of x from the continuous log accompanies at least as many powers of the indices). Total degree four therefore gives a numerator of degree at most 18 over the displayed denominator. The 19 rational evaluations in losstau.py and exact polynomial divisions leave the coefficients in losstau.txt, in increasing degree.

**TWO-334a.** The first version losssecond.py accidentally divided an empty Python sum at z=0 by an integer, introducing floating zero. The exact leading-minor assertion failed (losssecond.log, empty losssecond.txt). Starting the sum at Fraction(0) in losssecond2.py restored exact arithmetic. No control_outcome returned for this local error.

## TWO-335. Reflection gives a uniform expansion all the way to zero

For 0<x=k/m≤2 and k→∞,

    G(k,m) = ψ(x)+σ(x)/m+τ(x)/m² + O(x²/k³).

The factor x² in the error is important. It makes the formula useful even if m grows faster than every power of k. We give the proof since it connects the polynomial reflection to the corner expansion.

**Outer estimate to any fixed order.** Use z=k/(m+k/2), so x=z/(1−z/2). At all physical points in this range,

    G(k,m) = Σ_{l=0}^{N−1} k^(−l) f_l(z) + O_N(k^(−N))

for each fixed N. The functions f_l are analytic near the closed real segment 0≤z≤1, with f₀=ψ(x), f₁=xσ(x), f₂=x²τ(x). Here and below expansion at z=0 means continuation in the width variable, keeping k fixed when taking the limit.

For details use the scalar log expansion of TWO-334 also with 2+j replaced by 2+d+j and with z there denoting the integer coordinate, here called n. In the continuous expression replace n^a/a by (1+d)n^a/a. On multiplying order a by x^a to use 1/k, each coefficient is a polynomial in w=xn with coefficients analytic at x=0. Indeed the sum of a-th powers is a polynomial of degree a+1 by finite differences, and its top coefficient in the difference is divisible by x. The remainder after terms through order N−1 for n≤m/2 is bounded by C_N(1+w)^(N+1)/k^N. This follows by the same log difference as in TWO-325: the derivative of the order N log remainder is O_N(u^(N−1)) at argument u≤3/4, and the difference of its two arguments is O((1+xj)/m). The continuous case follows by direct expansion. Exponentiating gives a polynomially weighted O_N(k^(−N)) remainder by Taylor on the region (1+w)²≤k and global boundedness outside. This last argument includes n>m/2. Polynomial weights of any fixed degree have uniformly bounded moments in the leading laws.

Apply TWO-324 to the minor coefficients. The averaging uses nonnegative weights of total one after division by the product of gaps, so the same type of remainder holds at every order. At each order the averaged coefficients are polynomials in the scaled coordinates with coefficients analytic at x=0. One way to see polynomiality is to take one additional order in the unaveraged product difference as in TWO-334 and divide out the two gap variables. The coefficients are rational functions of x. Potential poles at zero are removable because the positive average bounds each polynomial uniformly on bounded scaled coordinates of the lattice. A nonzero leading pole polynomial would be nonzero on some open set of valid scaled coordinates, approached by lattice points as x→0. This contradicts the bound. The prefactor ratio in TWO-325 has analytic coefficients in 1/k at x=0 as well.

Conjugate as in TWO-333. The leading operator is a projection onto constants and the perturbation has Hilbert–Schmidt norm O(1/k) uniformly. Solve the simple eigen-equation order by order, normalizing each trial eigenfunction to mean one. At an order beyond zero the mean of the known right side gives the new eigenvalue coefficient, and its mean-zero part gives the new eigenfunction coefficient after moving all lower-order products to the right. All coefficients require only polynomial moments. The scaled geometric moments are analytic at x=0 by the formulas of TWO-334 (the apparent poles are removed by scaling), and the continuous scaled moments are constant. The residual of any fixed truncation is O_N(k^(−N)) in norm, and the spectral gap to all other modes is bounded below. This proves the claimed outer estimate for both operators and their logs.

**Trace approximants.** Write H=k! (z/k)^k B^k J. Let T_r(z) be the trace of H^(2r), and U_r(z) the trace of its second exterior power. Both are even polynomials in z of degrees at most 2kr and 4kr by TWO-298. Define

    R_r(z) = [T_r(z)/T_r(0)]² U_r(0)/U_r(z),
    G_r(z) = log R_r(z)/(2r).

For p=1,2 the normalized single-run transfer above has one eigenvalue within O(1/k) of one and the remaining eigenvalues have sum of squares O(k⁻²), by the rank-one approximation. The sign change in the second exterior is irrelevant to even powers. Since trace ratios within each spectrum cancel common normalization, for physical points, including the continuous limit,

    |G_r−G| ≤ (C/k)^(2r).

For 0≤z≤(kr)^(-4) at physical points, each of T_r(z)/T_r(0) and U_r(z)/U_r(0) lies between C^(−r) and C^r for an absolute C. To verify the scales, the normalized leading corner entry of H is

    x ∏_{j=0}^{k−2}(1+j/m)/(1+x/2)^k,

comparable with x in this interval since kx is bounded. The one-vertex sum of squared geometric factors is comparable with 1/x. The pair sum with squared gap is comparable with x^(−4) and the minor prefactor b/m with x²/k. Thus the two top magnitudes are comparable with 1 and 1/k respectively. The estimates extend to zero by continuity. These facts justify the stated exponential-in-r bounds without any requirement that r remain fixed.

**Recovering the missing x².** We include the polynomial estimate used here. On [0,h] a degree d polynomial has first and second derivative suprema at most C d³/h and C d⁶/h² times its supremum. Map to [−1,1] and expand in cos(j arccos t). The cosine coefficients are bounded by twice the supremum by orthogonality and the derivative of each basis polynomial is bounded by j² using |sin(jθ)|≤j|sin θ|. Apply the first bound twice. The physical mesh z=k/(m+k/2) in [0,h], including zero, has maximum distance to the nearest point O(h²/k), by adjacent subtraction. Hence when h=(kr)^(-4) and d=O(kr), the supremum is at most twice the mesh supremum for large k. This follows by the first derivative bound, including the gap to the last unsampled endpoint.

First fix N=60 and r=60. Let W be the outer sum through order N−1. On [0,h] replace exp(2rW) by its degree-20 Taylor polynomial E at zero with error O(h²¹), uniformly since W is a fixed finite analytic sum with bounded coefficients. Write R_r=A/B with A,B the normalized trace polynomials in the displayed ratio. The polynomial A−EB is O(k⁻⁶⁰) on the mesh and hence on the interval. Its first two derivatives are O(k^(−60+14)) or smaller by the derivative bounds. In particular, by parity of A and B, E′(0)=O(k⁻⁴⁶) and E(0)=1+O(k⁻⁶⁰). Thus W(0) and W′(0) are O(k⁻⁴⁶). They are polynomials in 1/k, so every coefficient through degree 45 vanishes. Replace W by the sum through degree 39, again calling it W. This new W has an exact double zero. Repeat the mesh estimate with error O(k⁻⁴⁰). Now A−EB has a double zero, so at physical points ≤h the error in G_r−W is O(z² k⁻²⁶) by the second derivative bound, Taylor remainder and bounded denominator. For z≥h the direct outer error O(k⁻⁴⁰) already suffices.

It remains to replace this fixed trace by the exact ratio for arbitrarily small z. Double r successively starting at 60. On [0,(kr)^(-4)] write R_(2r)−R_r² over its polynomial denominator. The numerator is an even polynomial vanishing at zero, of degree O(kr), with mesh bound C^r(C/k)^(2r) by the trace comparison and scale bounds (enlarge C to absorb factors of r). The second derivative argument and the lower bounds on the mesh denominator and positive ratios give

    |G_(2r)−G_r| ≤ z² (kr)^14 C₁^r k^(−2r).

Outside the interval this follows already by the direct trace bound. Summing over doublings gives O(z² k⁻²⁶) or better. Finally all retained f_l, l≤39, vanish to second order at zero and are bounded on the full interval. Discarding orders three and above proves TWO-335.

## TWO-336. The exact integer at which the correction changes sign

For **all sufficiently large m, simultaneously for every integer k≥1**,

    G(k,m) < ψ(k/m)    for 1≤k≤m+1,
    G(k,m) > ψ(k/m)    for k≥m+2.

The upward crossover is displaced by nearly two full comparisons. For each fixed integer h,

    m² [G(m+h,m)−ψ(1+h/m)] → (108h−203)/1296.

Indeed σ′(1)=1/12 and τ(1)=−203/1296. For k→∞ and x≤1/2 the negative first correction dominates uniformly since σ(x)/x is bounded away from zero and TWO-335 has the x² factor. For x≥2 use TWO-333 and the positive lower bound of σ there. On the remaining compact interval the only possible competition is within bounded k−m by the simple zero at one. This proves the moving-k assertion.

For fixed k one needs c_k<k²/4. At k=1 the sine ratio gives c₁=−π²/12. For k=2,…,63 use mode2.txt and modemid.txt. For k≥64 run python3 -B modecompare.py 64 12. It uses exactly the proof of TWO-304, now subtracting the constant slopes −3 and −9 from the two trial slopes and dividing by z=1/k once more. All error terms there are sums of bounds times positive powers of z, so decreasing each exponent by one divides the computed error payment by H. With rank twelve the resulting lower bound on k(6−24c_k/k²) exceeds 2.855 (modecompare.txt). This proves the fixed-k cases and, by subsequences, the uniform assertion.

**TWO-337.** Taking m→∞ first in TWO-335 gives the sharper fixed-run coefficient law

    c_k = k²/4 − k/8 − 9/32 + O(1/k).

Here σ(x)/x→−1/8 and τ(x)→−9/32. This also explains the approach to the quadratic law in TWO-303.

### TWO-338. Exact finite checks without spectral fitting

For a quick example run python3 -B lossrows.py, then python3 -B lossshift.py. For the same integer k throughout each list including N, compare j=3 and j=4 by subtracting their losses and then subtract ψ(k/m). These are concrete finite-word gaps. Up to second order their difference isolates the bulk coefficients. To justify this, for fixed j expand the product of normalized edge kernels through second order under the independent vertex law. The log has first-order sum of means and second-order sum of individual E Q−(E P)²/2 plus covariances of adjacent P terms. Nonadjacent terms are independent. The initial increment is an additional edge. Its special law also has a regular expansion near any fixed positive x by TWO-324–325. The first and last run corrections cancel between the two lists, as do the covariances at both ends. The extra run contributes one ordinary edge and one ordinary adjacent covariance, exactly the log eigenvalue coefficients in TWO-334. Thus the fixed-shift prediction of TWO-336 applies to this finite probe too.

In lossshift.txt all six widths m=16,32,64,128,256,512 give opposite signs at h=1,2. At 512 the scaled results are −0.073723782… and 0.010075596…, tending respectively to −95/1296 and 13/1296. For fixed ratios x=1/2,1,2,3 run python3 -B losssigma.py (the sparse signed-sum route can be slow here). At m=256 the values after multiplication by m are about −0.0274901, −0.00061755, 0.1040344, 0.2103076. Compare the predictions −2/75, 0, 5/48, 21/100. See losssigma.txt.

**TWO-339.** The alternative lossrows.py simply accumulates integers, leaving trailing zeros implicit in the continuous Bernstein rows. For B take reversed suffix accumulation in the sense of computing prefix sums on the reversed input and reversing the result. For A take ordinary prefix sums and reverse, extending the total over implicit zeros before reversal. In continuous ranks B adds a trailing zero, A leaves exactly one. In discrete ranks the size stays m. Finish by SAMcalc _matvec on the two moment rows, then native_log on the exact ratio enclosed at 96 trits. The five selected rows in lossrows.txt agree with losssigma.txt through all nine displayed decimals, including k=768,m=256. The two routes use different integer representations.

## TWO-340. The order of all run lengths

For all sufficiently large m the loss G(k,m) increases strictly in k over all positive integers. At the same widths it decreases strictly when m increases by one for every k≥3, and increases for k=1,2. In particular exactly the first two repeated runs give a negative loss.

**Increasing k.** It suffices to rule out a sequence of exceptions as m tends to infinity. For fixed k the coefficients c_k increase strictly. Through 63 read the disjoint intervals of TWO-302 and modemid.txt. Beyond this, the error formula of modecompare.py bounds k(6−24c_k/k²) between 2.855 and 3.26. Indeed the two displayed shifted slopes differ by at most 5.7169065−2.4805071 before adding error <0.021 at rank twelve (the printed trial errors precede multiplication by 64). These bounds give strict separation immediately by comparing consecutive quadratic bounds. At the join the bound for 64 exceeds the upper endpoint at 63.

When k→∞ and x=k/m stays bounded, the leading difference ψ(x+1/m)−ψ(x) is bounded below by a constant times x/m since ψ′(x)=x/[(1+x)(2+x)]. The next terms in TWO-335 change by O(1/m²) and the uniform error is O(1/(km²)). On compact intervals away from zero use TWO-334 with the same conclusion. Thus the sign is positive.

For x→∞ let t=m/k. Near t=0 normalize the leading corner entry to one. Discrete entries c_k(n) become

    ∏_{j=0}^{n−1} t[1−(1+j)/m] / [1+t(1−(2+j)/m)]

for n<m. They are analytic on a fixed small complex disk and bounded by (2|t|)^n. The absolute-minor operator, continued with its positive sign convention, divided by t²/m is also uniformly analytic and bounded in Hilbert–Schmidt norm. Indeed in TWO-324 the prefactor after division is (1−t/m)/[t(1+t(1−2/m))²], and the entry sum is bounded by ab(2|t|)^(2z+a+b−1) using the corresponding product for k−1 on a small disk. At zero the scalar kernel has one entry one, and the divided minor has only the (0,1) pair diagonal entry 1−1/m. Both top eigenvalues therefore have logs with uniformly bounded derivative on a smaller disk. For example, the uniformly small Hilbert–Schmidt perturbation permits the convergent resolvent series on a circle of radius 1/8 around each unperturbed top value, separating it from zero. The log finite singular ratio consequently changes by 2log(1+1/k)+O(t/k) when k increases by one. In the continuous model it changes by log(1+1/k)+O(1/k²), by the same normalized kernel expansion as TWO-335 at zero lattice spacing. Explicitly with s=ki in unit coordinates the leading scalar integral is 1/2 and the ordered-pair integral with squared gap is 1/16 before the minor factor 1/k, so the continuous log ratio is log(4k)+constant/k+O(k⁻²). Subtraction proves strict increase here too.

**Increasing m.** For bounded k use TWO-305. For k→∞ with x≥1, the leading decrease in ψ(k/m) is bounded below by a positive constant times 1/m by integration, while bounded σ and bounded xσ′ give O(1/m²) change of its correction. TWO-333 suffices. For x≤1 and k large we need a difference estimate at tiny x, where the two arguments may be very close. We detail the mesh step to avoid differentiating a pointwise remainder.

Use the degree-39 outer sum W and trace estimates of TWO-335. Its first term has derivative in z bounded below by a positive constant times z, and the derivative of the remaining terms is O(z/k) by the double zeros. For consecutive physical points z>z′ the difference is therefore ≥c z(z−z′), where z−z′=zz′/k and z′≥z/2. The trace errors are negligible on this scale. In detail put h=(kr)^(-4). For z≥h the raw fixed-r error O(k⁻⁴⁰) and the dyadic trace differences O(C^r k^(−2r)) may be divided by z(z−z′) at cost ≤2k/h³ (use each r's h separately). Below h let P be the polynomial numerator with double zero used for the given error. If its mesh bound is ε then

    |P(z)| ≤ C ε (kr)^14 z²,
    |P(z)−P(z′)| ≤ C ε (kr)^14 z(z−z′).

These follow by the same second derivative estimate. The denominator has mesh values between C^(−r) and C^r and first difference ≤C^r (kr)^7(z−z′) by the first derivative estimate. Consequently division costs at most an additional C^r(kr)^7 in the scaled difference bound. Taking logs of ratios close to one preserves the bound. For the fixed-r error use the ratio A/(BE) with polynomial numerator A−BE after subtracting one. The Taylor error between log E and 2rW has derivative O(z²⁰). For the trace doublings use R_(2r)/R_r² in the same way. Thus the fixed scaled error tends to zero and the dyadic ones sum to o(1). This proves the asserted monotonicity without restricting the relative growth of m and k.

## TWO-341. Mixing long runs cannot beat the best repeating length

Consider a fixed, sufficiently large rank count m. For the forecast pair in TWO-293 let S=(N+Σ k_i)/m and require all lengths including N at least a sufficiently large absolute K₀. Define

    p_m = max_{k≥1} m G(k,m)/k.

Then the supremal long-history loss per unit S is **exactly p_m**, attainable by repeating a single optimal run length. More quantitatively there exist absolute c,C>0 such that

    −log R_m ≤ p_m S + C
       − c Σ_{bad i} x_i
       − c Σ_{good consecutive i,i+1} (x_i−x_(i+1))².

Here classify i≥1 as good for 2≤x_i≤4 and bad otherwise. The initial x₀ is paid separately through the bounded end term. In particular among periodic patterns of these runs **only constant patterns** maximize, even if two equal single-run efficiencies were to occur. No asymptotic restriction on the number of runs relative to width is needed.

First p_m→ρ and the maximizing k satisfy k/m→q. On compact positive intervals this follows from TWO-334 and the strict maximum in TWO-296. For x→0 use TWO-335 or the fixed-k law, giving G/x→0. For x→∞ use TWO-333 and ψ(x)/x→0. At each fixed large m the maximum exists because G grows only logarithmically at infinity by the large-x argument of TWO-340. In particular, for bad x,

    p_m x−ψ(x) ≥ c₀ x

with fixed c₀>0 for large m. The limit p_m is positive, and the limit maximizer lies strictly inside the good interval.

### Exact local comparison on a good string

On a contiguous good string use its normalized edge kernels as in TWO-325. At each ordinary vertex take the leading probability measure for its incident parameters. Work separately with each of the scalar and pair transfers, in ranks and in the continuum. All kernels are 1+E with ‖E‖₂≤C/m. On densities within distance one of the constant one in L² the normalized update has Lipschitz constant C′/m. In fact the constant parts of two unit integrals cancel upon subtraction, and the two unnormalized outputs have means 1+O(1/m). Normalizing changes the Lipschitz bound by only an absolute factor. The log of the individual normalization has the same Lipschitz bound.

Replace the incoming density for step i by the result of applying the previous two normalized steps to one. This changes the log payment by O(m⁻⁴), since the starting deviation three steps back is O(1/m). More importantly one need pay no error proportional to the length of constant stretches. Subtract the exact homogeneous payment for x_i (the fixed density payment exists by contraction). The payment from two steps of memory agrees with its own homogeneous analogue whenever the stencil x_(i−3),…,x_(i+1) is constant. Deep in a constant stretch the **exact** deviation from the homogeneous payment is bounded geometrically by contraction from the last change. In detail if the last l edges including the current one have that same triple of incident parameters, the deviation is ≤(C′′/m)^(l+1) for some fixed C′′. Summing from l≥3 over each stretch costs O(m⁻⁴). At indices with a nonconstant stencil there are at most four affected positions per change. End stencils cost O(1/m) per string.

The two-step payment has a uniform expansion to second order, with smooth coefficients on the compact parameter box. Indeed expansion of the few integrals defining this payment only uses finite products of the polynomials from TWO-334 and moments of the leading measures with incident rates or geometric parameters. These moments are rational in the parameters there. Errors in replacing an edge by its quadratic expansion are O(m⁻³) in Hilbert–Schmidt norm, hence also in these integrals by consecutive application. The second coefficient differs from the homogeneous coefficient by at most a constant times the sum of absolute neighboring changes in its stencil. The remainder costs O(m⁻³) per change by the preceding paragraph.

For the combined loss the first coefficient is D(y,x,z) of TWO-326. Its two outer partial derivatives agree at the equal triple by symmetry. Calling their common value f(x), the first-order deviation is

    f(x)[(y−x)+(z−x)] + O((y−x)²+(z−x)²).

Summing combines each internal difference with its reverse and therefore costs O(Σ changes²) by bounded f′, apart from bounded end terms. Thus after subtracting the exact homogeneous payments G(k_i,m)−ψ(x_i), the summed normalized log correction on good strings differs by at most

    O( Σ δ²/m + Σ |δ|/m² + #changes/m³ + #strings/m ),

where δ runs over internal differences on those strings. Each nonzero δ has |δ|≥1/m. All three change terms are therefore O(Σ δ²/m), even for adjacent integer lengths differing by just one.

### Joining the strings

To justify splitting, omit the two normalized input factors as in TWO-328, paying O(1) once. Couple the remaining vertices. Replace bad rank edges with their continuous counterparts one by one at cost O(1/m) each as in TWO-328. Now set good edges incident to bad edges equal to one in both models, paying O(1/m) for each by their size. Constant edges separate the integrations. Every remaining component consisting of bad edges cancels exactly, and the good components have the local comparison above. Restoring the omitted good homogeneous payments at these boundaries also costs O(1/m) each. This argument concerns the normalized correction only. All leading vertex costs are still present.

For the leading functional write

    L=Σ_{i=1}^j ψ(x_i) − Σ_{i<j} d(x_i,x_(i+1))
      + a(x₀,x₁)+b(x₁)−g(x₁)−g(x_j),

where the edge sum starts at one. The last four terms are ≤p_m x₀+C by the same bound as in TWO-310. On the good square, d(x,y)≥c₁(x−y)² by the strict mixed derivative bound on a compact set. Thus the residual changes are absorbed by the leading edge costs for large m. The O(1/m) per bad edge and per good string is absorbed by c₀x_i on the bad indices, choosing K₀ sufficiently large and allowing one extra boundary. Each remaining good contribution G(k_i,m) is at most p_m x_i by definition. This proves the inequality. Repeated optimal runs with fixed admissible N approach equality in rate by TWO-333. Any nonconstant periodic pattern has a strictly positive penalty per period.

### TWO-342. A second, distinct phase in the best rate

The period of the finite-budget correction in TWO-319 is q in S. Now the **best rate itself** has a rounding term depending on m. Put

    f(x)=ψ(x)/x,  h(x)=σ(x)/x,  j(x)=τ(x)/x,
    b=−h′(q)/f″(q),   a=j(q)−h′(q)²/(2f″(q)).

Then

    p_m = ρ + h(q)/m + [ a + f″(q) dist(qm+b,ℤ)²/2 ]/m² + O(m⁻³).

The maximizing length is the nearest integer to qm+b unless the fractional part is within O(1/m) of 1/2, in which case only those two neighbors can compete. To prove it, localization to x→q is already established. Compare f+h/m+j/m² with its value at a nearest grid point to q. The strictly negative second derivative of f near q and Lipschitz h show |x−q|=O(1/m) at a maximum. Now Taylor expand and complete the square. The O(m⁻³) error is uniform by TWO-334. The gap between the two nearest squared distances is twice the distance from the half-integer, giving the decision rule.

Run python3 -B losspeak.py. In losspeak.txt the interval evaluations include

    h(q)       0.0706365642410553…     b          1.5299202535445095…
    a          0.0345441913556323…    −f″(q)/2    0.0028399672481201….

For instance at 100 trits the rounded estimate for k is 791110925097386843580046239260410748317606433444. This is an interval-certified rounding of the estimate. The threshold beyond which it certifies a finite optimum away from ties has not been computed.

## TWO-343. Arbitrarily long histories at finite width

Use the optimization of TWO-327 with S→∞, m→∞ and a minimum length K between a sufficiently large absolute constant and o(m). There is **no upper growth restriction on S**. Then

    p_m S+C − O(1/S+K/m) ≤ V_m(n,K) ≤ p_m S+C+O(1/m).

Here p_m is the exact repeating rate in TWO-341. Inserting only a finite expansion for this rate would generally accumulate error on very long histories. For fixed sufficiently large K the bound is within O(1/m) on either side once S≥m. The value of C is unchanged.

### Comparing arbitrary competitors

It suffices to consider candidates with −log R_m≥p_m S (the lower construction below exceeds that threshold eventually). The proof of TWO-341, retaining the bound log(1+x₀)−p_m x₀ on the initial term and a small fixed fraction of the edge costs, gives

    x₀=O(1),    Σ_bad x_i=O(1),     Σ d(x_i,x_(i+1))=O(1).

In particular the list tends from its bounded start to zero at the appended terminal, with only O(1) separate strings of nodes below one or outside the good interval, counted as follows. Strings below one must be separated either by an intermediate node in [1,2) or a jump across [1,2]. Other bad nodes all have size at least one. This also bounds the number of separate good strings. All nodes have bounded size.

We first explain the priced comparison including the small nodes. On the good strings use TWO-341 with a total correction error O(1/m), since the squared changes are controlled by the edge sum. For this use **cut** at every good-bad transition by omitting the neighboring good normalized edge, at cost O(1/m). Do not replace any bad edges yet. The bad strings now integrate independently. Apply the proof of TWO-330 on them: both endpoint vertices have the ordinary weights for their actual neighbors after the cut, so their first coefficients are unchanged. The special initial increment and first edge can be omitted as there with error O(ε₀+ε₁). If one belongs to the first good string its homogeneous correction costs only O(1/m). With the ordinary last endpoint use the zero-neighbor convention. Consequently by TWO-331 the total correction on the bad strings is bounded above by

    O(1/m) + C₁ Σ_{x_i<1} 1/(m²x_i),

apart from the special initial error. This uses bounded small-node mass and the bounded number of strings, including the fact that D is bounded at isolated jumps.

Subtract p_m S. For every good node keep cost p_m x_i−G(k_i,m)≥0, which by TWO-334 and TWO-342 is at least

    U(x_i)−C₂(|x_i−q|/m+1/m²).

For the other nodes use U, since p_m≥ρ for large m, except for the small-node payment above. Thus an upper bound on the priced reward is the old initial bonus (with its nonoptimal adjustment if present) minus the old path costs with U replaced by

    W(x)=U(x)−C₁/(m²x)                       at 0<x<1,
         max(0,U(x)−C₂(|x−q|/m+1/m²))       at x≥1,
         0                                    at zero.

Take C₂ positive and sufficiently large. Evaluate small nodes only at x≥K/m. For K large enough W≥U/2 there. All errors outside this formula are O(1/m+ε₀+ε₁). The argument only uses the formula for this bound, not continuity of W at one.

### Stability of the two endpoint costs

With this W, the left and right optimizations of TWO-310 can improve by only O(1/m) in total. Here allow the additional endpoint q, with zero cost as before. Use the same monotone simplification, since all node costs are nonnegative and the edges have not changed. Starts can be confined to a fixed bounded interval by coercivity or by the candidate bound above. Choose a constant b sufficiently large that W≥U/2 at |x−q|≥b/m for x≥1. Delete every free node closer than b/m to q, paying O(1/m) on the single changed edge per side by Lipschitz continuity, including a possible bonus change. Next remove redundant interior nodes for W as in TWO-314. The mixed derivative argument there still bounds the number in each dyadic bin by an absolute constant: away from the omitted interval the lower cost is at least half the previous bound, with adjusted constants for any larger compact interval. On the resulting paths the sum of U−W below one is O(1/(mK)) by geometric summation. Above one it is O(1/m) by summing distances from q over the bins, with O(log m/m²) from the constant term. Restoring U therefore proves the stability claim. The same argument applies to the right path alone.

If x₁≤q, prepending q as in TWO-310 leaves at most B(q)−T+O(1/m), before the input error. This is separated from C by a fixed margin. If x₁≥q but x₀ is too small, the unoptimized initial term loses a fixed amount on the compact range of x₁. Since the input error is O(1/K) either possibility is excluded for competitors within o(1) of C by choosing K sufficiently large. For all remaining competitors it is O(1/m), proving the upper bound.

### Constructing the long middle

For S≤m the construction in TWO-332 gives the required lower bound directly with the following adjustments. The tiny-tail cutoff max(2K/m,S⁻²) costs O(K/m+1/S²) even when KS/m fails to vanish. The rounding and joining arguments still give O(1/S+K/m) overall. In the D sum the end deviations from q are summable and internal length adjustments have total absolute size O(1+S/m), so the first correction differs from σ(q)S/(qm) by O(1/m). TWO-342 pays O(S/m²) to replace the first two rate terms by p_m.

For S>m keep O(log m) nodes at the q ends out to distances ≤1/m² before rounding. Truncate the small tail below 2K/m. As before, rounding these ends costs O(1/m) in the priced limiting problem by stationarity, and truncation costs O(K/m). In the good parts of these retained ends, replacing U by the true priced cost p_m x−G changes the sum by O(1/m) because the total absolute deviations from q stay bounded. On the bad parts use TWO-330 and TWO-331 as above, now two-sided since the right geometric ratios have bounded total squared change even after rounding. The small-tail reciprocal sum is O(m/K). The difference p_m−ρ on the bounded bad mass and initial mass costs O(1/m).

Choose an optimal integer length k* of TWO-342. In rank units divide the remaining budget by k*, rounding the node count to the nearest integer. Distribute the signed residual of magnitude ≤k*/2 by changing a consecutive group of nodes in the needed direction. Use changes of at most a bounded number of ranks per affected node and at most O(m) affected nodes. This is possible since there are at least a constant times m middle nodes. Use at most two consecutive sizes among the changed nodes. All these sizes divided by m are within O(1/m) of q, so each affected node costs O(1/m²) and the others cost exactly zero in the true priced comparison. The finitely many joins cost O(1/m²). The good-string comparison makes only O(1/m) error independently of the length of the unaltered middle. This proves the advertised lower bound.

### TWO-344. Fixed-width residues stabilize exponentially

Fix sufficiently large m and a fixed admissible minimum K≥K₀ with K no greater than the smallest maximizing run. Let d be the least common multiple of the maximizing lengths for p_m (one or two lengths by TWO-342). There are d constants C_r and γ>0, all allowed to depend on m,K, such that

    V_m(n,K) = p_m (n+1)/m + C_((n+1) mod d) + O(exp(−γn)).

No claim that d is the least period is needed. For K fixed as m→∞ the constants are within O(K/m) of C uniformly in the residues by TWO-343.

For the proof, any residue can use a bounded initial N followed by copies of one maximizing length, adjusting N upwards by whole copies to meet K. This gives a bounded priced deficit by the simple top modes in TWO-333, with constants depending on m,K. In the proof of TWO-341 retain all nonnegative good-node deficits p_m x_i−G(k_i,m) instead of dropping them. The remaining change penalty and bad-node penalty are unchanged. Thus for an optimal list the initial size is bounded (use log(1+x₀)−p_m x₀), bad sizes have bounded sum, and all but a bounded number of good nodes are maximizing. The latter follows because there are only finitely many good sizes at fixed m. Also there are only a bounded number of actual changes within good strings by the 1/m lattice separation. Hence a constant stretch of some maximizing k has at least c n copies for some fixed c>0 at all large n.

Insert or remove d/k copies in the middle of this stretch. The leading vertex terms change by exactly ±(d/k)ψ(k/m). For the normalized transfers the density entering the splice has approached the homogeneous fixed density to exponential accuracy by TWO-341. The added or removed individual normalizations therefore make the remaining homogeneous contribution up to exponentially small error. The ensuing change in the transmitted density decays geometrically at all subsequent steps by the same contraction argument with O(max ε_i) bound below one for large K₀. The sum of the ensuing log changes stays exponentially small even if the subsequent string is long. The resulting total change is ±p_m d/m+O(exp(−γn)). Apply insertion at the smaller budget and removal at the larger. The centered optima differ by at most this exponential error along a residue class. Summability proves the claim.

## TWO-345. Can we certify a winner for 100 trits?

The estimate in TWO-342 can be made into an exact finite decision for the single-run optimization. We give explicit error bounds so the decision does not depend on an unspecified asymptotic threshold. Throughout TWO-345–348 take

    m=(3^100−1)/2=257688760366005665518230564882810636351053761000.

The objective here is G(k,m)/x over every positive integer k, x=k/m. The bounds also illustrate how to handle an extremely large **width** without constructing a width-sized matrix.

### Short candidates, 1≤k≤10⁷

The objective is <0.05 on this range. At k=1 it is negative by the sine ratio. For k≥2 write h=1/(m+k/2), and project the continuous operator T of TWO-301 onto the m cells of length h from zero, using cell averages and zero outside. Denote the projection by P. Its error satisfies ‖(I−P)T‖≤2k²h by the kernel derivative bound k² and the omitted tail height k(kh/2)^(k−1). Thus corresponding squared singular values of T and PTP differ by at most 8k⁴h². Indeed passing first to PT costs at most ‖T(I−P)T‖=‖(I−P)T‖² in the Gram operator, and passing to PTP costs at most the same using the opposite Gram operator.

Both top singular values of T exceed 1/(50000k). Compress to the normalized indicators of [0,l] and [2l,3l] with l=1/(6k). The kernel on these rectangles is ≥k/e, since (1−1/k)^(k−1)≥exp(−1). Every determinant between the two intervals on each axis has absolute value at least (k²/8)/(144k). The crossed product is ≥k²/8 and the curvature integral is at least (k−1)l²≥1/(72k), so the attenuation factor is ≥1/(144k). These minors agree in sign. The absolute compressed determinant is at least l² times that bound, which exceeds 1/(50000k). The operator norm is at most one by its row and column integrals, proving the claim.

In normalized cell coordinates PTP differs from k! h^k B^k J by norm at most 5k⁵h². For k≥3 the midpoint cell average error is ≤k³h² in kernel value by the Lipschitz first derivative, including across the cutoff. On the supported entries the shifted product in TWO-301 has zero linear term in the shifts. The sum of all higher absolute terms before the factor k is ≤(k²h)² by the exponential series. Beyond that support, any positive midpoint kernel has size ≤k(kh)^(k−1). Multiplying entries by h and summing a row proves the bound. For k=2 the shifted product is linear. The only nonzero cell-average discrepancy is on the cutoff diagonal and is ≤2h² after including cell width.

These bounds and |log(1+u)|≤2|u| for |u|≤1/2 give

    |G(k,m)| ≤ 5·10¹⁰ k⁶/m².

In fact the projection step costs ≤2·8·50000² k⁶h² in the log ratio using squared singular values (the log has factor one half). The projected values still exceed 1/(100000k), so the matrix step costs ≤2·2·5·100000 k⁶h². Divide by x and use m>2·10⁴⁷.

## TWO-346. Intermediate candidates, k≥10⁷ and x≤1/2

The objective is below 0.12 here. We spell out constants for the coupling of TWO-328. After removing the leading factors the two normalized scalar operators, and likewise the two normalized pair operators, differ on the common probability space by Hilbert–Schmidt norm ≤50000/m. Their continuous versions differ from the constant-one projection by ≤50000/k. Pulling back a kernel along a random variable preserves the nonzero spectrum, since functions conditional-mean-zero on its fibers are killed and the pullback is an isometry. Thus the two top log eigenvalues differ by at most 60000/m for each comparison, by the norm bound and the mean-value theorem. Consequently |G−ψ(x)|≤180000/m. Use ψ(x)/x≤ψ(1/2)/(1/2)<0.09, as also evaluated in losswinner.txt.

Here are details verifying the numerical constants. For the interpolant in TWO-328, write w=xz for a single argument. It is ≤2: for z≤m/2 the positive log contribution from the missing terms is ≤2z/m, and the log quadratic term is at most −(k−2)(z/m)²/[2(1+x)²], so even the maximum is <log 2. The same upper bound works on the far half by the quadratic estimate. On z≤m/2 the log derivative in the interpolation variable has absolute value ≤(3w+2w²)/m by the left-sum error and the one changed denominator in TWO-328. For z≥m/2 the product after deleting one factor together with its exponential is ≤exp(3−(k−3)/18). Differentiating directly costs at most 2k²/m times this bound, below 1/m. These show that at the same integer argument the normalized scalar factors differ by at most 10(1+w)²/m. In continuous coordinates the absolute derivative of the normalized factor is ≤4(1+w)/m, from the explicit formula in TWO-330 on the first half and direct differentiation of the power on the far half.

In the homogeneous coupling let E be the sum of eight independent unit exponentials, adding unused ones for the scalar case. Each endpoint pair uses one for the lower coordinate and three for the gap. The scaled sum of all coordinates is ≤3+E in both representations. Indeed x/log(1+x)≤1+x, and each gap has shift at most two in ranks. Displacements of the two lower coordinates are each bounded by 1 plus their respective exponential divided by four. Each gap displacement is bounded by 2 plus half its three exponentials' sum. Thus each minor argument displacement is ≤12+2E by the quantile formula including the unit shifts. The scalar factors at coupled arguments differ by at most 22(4+E)²/m by the preceding bounds. For the normalized minor, both prefactors are at most two and differ by at most 5/m. Taking products of factors ≤2 and averaging now gives an absolute difference at most 200(4+E)²/m. The L² norm of (4+E)² is below 200 by the moments 8·9⋯(7+j) of order j. This proves the first claimed operator bound.

For the continuous comparison with one, the absolute scalar deviation is at most 10(1+w)²/k. On the first half use |(k−1−d)log(1−w/k)+w|≤(2w+w²)/k and the global factor bound two, and on the far half use boundedness. Products and the factor 1−1/k give the second claimed norm estimate by the same moment bound.

## TWO-347. An explicit remainder at every x≥1/2

For the same m,

    |G(k,m)−ψ(x)−σ(x)/m−τ(x)/m²| ≤ 10³²/m³.

Here is a direct bound using the moment calculation of TWO-334. For a scalar edge use W=z in ranks and W=xz in continuous coordinates; for a minor substitute the total Z of all four coordinates for z. Regard each normalized kernel as a function of t=1/m with x fixed. In ranks at a fixed nonnegative integer argument n it is built from factors

    ∏_{j<n} [1−(1+j)t]/[1−(2+d+j)t/(1+x)],    d=0,1.

In continuous coordinates the corresponding factor is exp(xn)(1−nt)^(x/t−1−d). On |t|≤R=1/[100(1+W)²] each is analytic, with the singularity at zero removable, and has modulus ≤2. For the product use |log(1−v)|≤2|v| for |v|≤1/2, summing over n≤W. For the continuous expression cancel the linear term and use n≤2W, xn≤W, bounding the remaining log by 2xn²|t|+4n|t|. The minor is an average of products by TWO-324 multiplied by (1−t/x)/(1−2t/(1+x))² in ranks and 1−t/x in the continuum. Thus on the disk the modulus is ≤10. On the actual positive axis outside that disk the physical kernels also have absolute bound 10. For a rank product only j with x(1+j)<1+d can increase it, hence at most four factors with increase bounded by 10/m each, or the kernel is zero beyond the support. The continuous maximum follows by log differentiation as in TWO-325.

Cauchy estimates give coefficient bounds 10/R and 10/R². The remainder through degree two is ≤1000(t/R)³: use the geometric sum inside half the radius, and the actual bound plus the first three coefficient bounds otherwise. The probability measures of TWO-334 satisfy E exp(W/10)≤10. In ranks each pair has generating function exp(0.1)[(1−r)/(1−r exp(0.1))]⁴ at r=(1+x)^(−2)≤4/9, and the two endpoints are independent. In the continuous case the corresponding bound is (2/1.9)⁸. Scalar vertices give smaller moments. Hence E(1+W)^j≤12 j!10^j. The L² bounds on the two coefficients are therefore ≤10⁸, 10¹³ respectively, and the remainder norm is ≤10²¹/m³.

For a last error check put Π for the constant-one projection, K=Π+E and δ=‖E‖≤2·10⁸/m. The top eigenvalue λ lies within δ of one. Eliminating the orthogonal component gives

    λ = 1 + ⟨1,E1⟩ + ‖(I−Π)E1‖² + error,

where the absolute error is ≤4δ³: the inverse of λI−(I−Π)E(I−Π) on the complement differs from identity by ≤2δ/(1−2δ). Replacing E in the quadratic term by the linear coefficient divided by m costs ≤10²³/m³. Expanding the log using |λ−1|≤δ thus gives error below 10²⁹/m³ per operator. Combining twice the scalar logs minus the two minor logs gives the stated safe bound. No matrix of order m enters this estimate.

## TWO-348. An exact 48-digit winning length

Among **all positive integer run lengths** at 100 trits the unique largest G(k,m)/(k/m) occurs at

    k = 791110925097386843580046239260410748317606433444.

This is an exact finite decision for repeated runs. The separate mixed-period assertion of TWO-341 uses an eventual width threshold which was not needed here.

Run python3 -B losswinner.py. Use f,h,j of TWO-342. The signs in TWO-296 and the interval checks at 3 and 3.2 show f≤ρ−10⁻⁵ outside [3,3.2]. For x≥1/2 both |h| and |j| are below 10⁴ by their rational formulas (bound each monomial by the corresponding power of 1+x and use 1/x≤2). TWO-347 bounds the objective error after j/m² by 2·10³²/m³. A nearest grid point to q therefore beats everything outside this interval, including the shorter candidates of TWO-345–346.

Inside [3,3.2] the 200 interval cells in losswinner.py verify f″<−0.001, and |f″|, |f‴|, |h′|, |h″|, |j|, |j′| all below one. Put u=k−qm. A candidate with |u|≥10000 loses to the nearest grid point to q: compared with ρ+h(q)/m its scaled score after multiplying the difference by m² is at most −0.0005u²+|u|+2, whereas that grid point scores at least −3. For |u|≤10000 use Taylor's formula. The scaled score is

    a + f″(q)(u−b)²/2

within (10¹²+2·10³²)/m<10⁻¹⁴. The exact nearest-integer calculation for qm+b gives the displayed k with residual between 0.362586227942304101 and 0.362586227942304102. The advantage over the next closest candidate in scaled units is greater than 0.000780501224 before the two error payments. See losswinner.txt. This closes the 100-trit rounding question left at TWO-342.

## TWO-349. A finite mixed-pattern certificate at 100 trits

We now make the mixed-period statement explicit at the same width. **Every nonconstant periodic pattern whose runs all have at least 10⁸ comparisons is strictly worse in rate than the winner of TWO-348.** The cutoff here is sufficient, with no assertion of minimality. It is about 39 orders of magnitude below the winning length. We give details of the constants in the transfer argument to specify the finite scope.

We can work with long repetitions of the proposed period, disregarding a bounded error at the two outer ends. The independent vertex normalization of TWO-325 is exact before Taylor expansion. We need just ordinary vertices since the starting edge and the input affect only a bounded number of log payments. Equivalently start directly with the interior vertex measures at a point of the cycle, and take the limit per copy. To justify boundary independence, at fixed m and fixed finite period the end functions are nonnegative square integrable in the leading laws and have positive overlap with the dominant product modes. One can also choose the actual seed in TWO-293 with N=k₁. In the input representation of TWO-325, the extra index and width then have the same rates as the first edge. The norm estimates below apply to that end with a larger harmless constant, or integrate that single end before normalizing. A direct product-mode justification is given below.

### Uniform norm payments

Use good lengths 2≤x≤4. At ordinary vertices allow either neighbor to be arbitrarily small or large.

* When x≥1/2 the estimates of TWO-347 give L² bounds 10⁴, 10¹³, 10²¹ on the first coefficient, second coefficient and m³ times the remainder. Indeed for a rank pair at one end r≤1/(1+x)≤2/3, so the exponential moment there is at most exp(0.1)[(1−r)/(1−r exp(0.1))]⁴<3. The two ends together still give less than 10, also in the continuum since (1/0.9)⁸<10. For the first coefficient use the explicit formulas in TWO-325–326, bounded by 5(1+W)². Thus the deviation has norm ≤11000/m.
* For x≤1/2 and k≥10⁸ the displacement proof in TWO-346 still works with 3+1.5E as the scaled-size bound, since the vertex receives at least the incident rate. Inverse rates differ by at most one as in TWO-328. For the two lower coordinates combined, the error is bounded by 2 plus half their exponentials' sum. For each gap it is bounded by two plus its three exponentials' sum. Including a unit quantile flooring and the shift by one gives ≤12+2E for each argument. The single-factor difference is ≤40(4+E)²/m by the derivative and point bounds of TWO-346. Thus the normalized edge difference has norm ≤10⁵/m (use 400(4+E)²/m for the product with prefactor). Each deviation from one has norm ≤10⁵/k plus 10⁵/m, using the continuous pointwise bound there with scaled sizes bounded by E in the continuum.

Consequently all normalized kernels here have deviation from one of norm ≤0.002. For incoming probability densities of norm at most 2, their normalization lies between 0.996 and 1.004, and their outgoing density has norm below 2. The Lipschitz constants of the normalized update and log normalization in the incoming L² norm are ≤4 times the deviation bound, by subtracting the two constant parts first. For replacement of one kernel the full log cost is ≤5 times the difference norm by integration against the left and right normalized densities. These statements hold for finite strings started with density one.

For completeness the periodic product has a strictly dominant mode on these vertices. The normalized update contracts on the closed set of nonnegative densities with integral one and norm ≤2, so the period and reverse period have fixed densities, each within 0.01 of one. They give right and left eigenvectors with the same eigenvalue by positive pairing. On the subspace perpendicular to the appropriate reverse density, the constant component of any input is ≤0.01 times its norm. The output norm on that subspace is therefore ≤0.012 times the input norm, and it is perpendicular to the reverse density at the next vertex. This compares with forward growth at least 0.996 per edge. In the original coordinates the constant factors at vertices conjugate the periodic transfer by splitting the two incident exponential or geometric factors. More directly, the absolute pair and scalar kernels are supported on bounded registers and positive on ordered rectangles sufficiently near the corner, including the first pair in ranks. The fixed densities have positive mass there: their L² closeness to one gives positive mass on the interior support of an incident edge, and from any positive-measure set of reachable inputs the kernel propagates to sufficiently small ordered outputs by the positive minor formula. In ranks any contributing pair with indices i<i′ can feed the first pair 0,1 since i≤m−2 and i′≤m−1. In continuous coordinates take a subset bounded away from the support edge and diagonal before propagating. Thus actual end weights of TWO-293 have positive projection as well. On a fixed compact support the change to the vertex measure only divides out positive exponential factors and, on pairs, a gap factor already present in the input difference or terminal weight. This proves the same periodic rate for the actual pair problem.

### Local constants on good strings

After replacing the bad kernels as in TWO-341, set good kernels incident to a bad one equal to one. At most two such cuts are charged to each bad index. Across the two scalar logs and one pair log, the bad replacements cost at most 3·5·10⁵/m per bad index. The cuts on the two models cost at most 2·6·5·11000/m per bad index. Allow an additional two payments at each end of each remaining good component for comparing to homogeneous corrections (including cut good edges). Each such payment in either calculation costs at most 6·3·11000/m for the combined logs, since the individual normalizing log has magnitude at most three times the kernel deviation. Allowing both actual and homogeneous payments, the combined boundary and replacement allowance is below 5·10⁶/m per bad index. On a pure good period only bounded outer-end errors occur.

Here are bounds on the corrections **inside** a good component. In either model denote consecutive first coefficients by P_i, second coefficients by Q_i and independent means by μ_i=E P_i. The second coefficient of a log payment is

    B_i = E Q_i − μ_i²/2 + E(P_(i−1) P_i) − μ_(i−1) μ_i.

Indeed the incoming density is one plus the centered conditional mean of the previous first coefficient divided by m, with L² error ≤10¹⁵/m² once two good steps are available. To see the bound, the preceding density is within 50000/m of one after a good step. Multiplication by the next perturbation in the operator gives an error ≤11000·50000/m². The discarded coefficients cost ≤2(10¹³+10²¹/m)/m² and centering and dividing by the normalization cost at most a factor four plus 10¹⁰/m². Inserting into the following normalization and using |log(1+u)−u+u²/2|≤2|u|³ for |u|≤1/2 gives a remainder <10²³/m³ per log. For this estimate the leading norm deviation is 11000/m, the product of the incoming error with it is ≤1.1·10¹⁹/m³, and the second coefficient multiplies a density deviation ≤50000/m.

Only stencils of four successive lengths with a change need pay this remainder. For constant stencils extending the last two identical triples, the exact homogeneous difference is already ≤(50000/m)³ times an absolute factor 4 by the two Lipschitz bounds, since the incoming discrepancy after a good step is ≤100000/m. Deeper repeats decay by 50000/m each. End positions can be charged to the boundary allowance. Thus the remainder summed over all six signed payments costs <10²⁶/m³ per change.

For clarity, first derivatives of B_i with respect to its four parameters are bounded by 10²⁹ on the good box. Here is an analytic bound. Allow complex parameter disks of radius 0.1 about [2,4]. The leading vertex density continued analytically has total absolute mass integrated against exp(0.1 times the sum of the vertex coordinates) below 100. For ranks use |r|≤1/2.9² and sum the geometric or pair series with absolute values, including the normalizing factor (1−r)⁴/r on pairs. For continuous pairs use |β|⁴/(Re β−0.1)⁴ with β the sum of incident parameters, Re β≥3.8 and |β|≤8.2. Thus for at most three vertices the absolute moments through degree four are bounded by 10⁶ j!10^j. For the kernel coefficients repeat the disk estimate of TWO-347 with radius 1/[1000(1+Z)²] in 1/m, where Z now uses unscaled coordinates for either model. Since 1.9≤|x|≤4.1 and |1+x|≥2.9, the log estimates there give bounds 10⁴(1+Z)² and 10⁷(1+Z)⁴. Hence |μ_i|≤2·10¹² and |B_i|≤10²⁶. The derivative bound follows by Cauchy's estimate, with room. Likewise D from TWO-326 has second partials below 10⁶ by the same parameter disks (its explicit formula has modulus below 1000 there, using the product denominator (1+x)(1+y)−1).

Combining as in TWO-341, with δ an adjacent difference, the first correction after homogeneous subtraction costs at most 10⁸ Σδ²/m, the second at most 10³² Σ|δ|/m², and the remaining error at most 10²⁶ per change divided by m³. For the second bound each of at most three adjacent differences in a stencil enters with multiplicity at most four per coordinate and there are six payments. The first bound uses the common outer derivative and its derivative along the diagonal. At ends the unmatched linear terms are covered by the boundary allowance (or by comparing interior triples in pairs and using |∂D|<100 on the real good box by direct differentiation). Nonzero differences have magnitude at least 1/m. On [2,4]² the edge cost is at least 0.001δ² by integrating the mixed derivative of a over the square with those endpoints. Thus the change costs are strictly absorbed at the specified m.

Finally for bad x≤1/2 the available slack is at least 0.05x≥5·10⁶/m, since p_m>0.14 and ψ(x)/x<0.09. For other bad x the slack exceeds 0.0001x by f(2)=log(4/3)/2, f(4)=log(9/5)/4, the single maximum of f and p_m>0.1487 from TWO-348. This more than pays every remaining replacement. A nonconstant period therefore loses strictly per copy. The only maximizing constant is TWO-348.

## TWO-350. Five levels have a nine-comparison optimum

The smallest nontrivial width m=2 (D=5) permits a very short exact search. Its unique best repeated run length for the same rate criterion is **nine**. At that length the negative log gap ratio per comparison approaches 0.0992149389…, or twice that per scaled unit.

Run python3 -B lossfive.py. In ranks B^k J is the matrix with rows (k,1) and (1,0), so its singular ratio is θ_k² where θ_k=(k+√(k²+4))/2. For k through 39 the continuous ratio uses the residual proof of TWO-302 (and the exact ratio three at k=1). The rank-two tail estimate below bounds all later cases. In lossfive.txt the scaled rates at 8,9,10 are respectively inside

    (0.19723463,0.19723464), (0.19842987,0.19842988), (0.19755962,0.19755963).

For k≥3 the continuous ratio is at least 2k−4. Indeed the unit-square kernel k(1−x−y)_+^(k−1) differs from k(1−x)^(k−1)(1−y)^(k−1) by at most k(k−1)xy(1−x)^(k−2)(1−y)^(k−2), by factoring and using the linear power bound as in TWO-304. The difference norm is ≤k/[(2k−1)(2k−3)] by beta integration. The rank-one norm is k/(2k−1), proving the claim by subtraction. Thus for k≥40 the scaled rate is bounded by

    (2/k) log((k+1)²/(2k−4)),

decreasing there by differentiation and below 0.155. This is an independent exact integer optimization at a small width.

### TWO-351. A local angle test for mixed five-level runs

Here is a method useful even for short runs where the large-k comparison has no explicit small error. Let r_i be the second-to-first continuous singular ratio at length i and let s_i bound the third-to-second ratio. Write u_i for the positive normalized top mode, v_i for the second normalized mode, and w_i=u_i∧v_i with the sign giving a nonnegative function on ordered pairs. Existence of this sign follows from the continuous ordered-pair argument of TWO-300. In the finite two-dimensional operator the top unit vector is proportional to (θ_i,1).

For adjacent lengths j then i define

    M(c,r,t) = [b+√(b²−4rt)]/2,   b=c²(1−r)(1−t)+r+t.

If two norm-one selfadjoint operators have simple top modes of overlap c in absolute value, and remaining absolute eigenvalues ≤r,t, the squared norm of the product of their absolute square roots is at most M. Indeed replace the two absolute operators by rI+(1−r)P and tI+(1−t)Q with the corresponding top projections. This increases the norm by positive order applied successively on either side. On the plane of the two modes the trace and determinant of the squared singular problem are b,rt, and the orthogonal complement gives rt. Coincident modes give bound one. Splitting every operator into its two absolute square roots with an intervening sign contraction therefore gives one such norm per join, allowing the endpoint factors to be dropped in a norm upper bound.

For the scalar continuous transfer a lower bound is needed. Let h_a(x)=(1−x)^a on [0,1]. After applying the j-th kernel to any decreasing positive input, the output f is between h_(j−1) and h_j in likelihood ratio order: f/h_(j−1) is decreasing and f/h_j increasing. The first follows by dividing the integrand by (1−x)^(j−1), the second by scaling the integration interval to unit length. This holds for u_j as well. Hence for i>j, u_i/u_j is decreasing, giving

    ⟨u_i,f⟩ / ⟨u_j,f⟩ ≥ A(i,j)=⟨u_i,h_(j−1)⟩ / ⟨u_j,h_(j−1)⟩.

This is the nonnegative covariance of the two decreasing quotients under density proportional to u_j h_(j−1). For i<j use h_j instead and increasing quotients. For equality of lengths take A=1. Applying the i-th kernel multiplies its projection by its top eigenvalue. Thus these bounds multiply under arbitrary concatenation, starting from a constant input.

For i>j both directed A² admit the common simpler lower bound

    (2i+1)(2j−1)/(i+j)².

For example, the denominator after normalizing h_(j−1) is at most one, and the numerator overlap is bounded below by that of the normalized outer powers h_i and h_(j−1). In general for positive unit vectors ordered by likelihood ratios, the overlap of the extremes is at most the product of their overlaps with a middle vector: take covariance of the opposite quotients under the squared middle density. For the reverse direction the outer powers are again h_i and h_(j−1), giving the same bound.

Consequently set

    c_F=(θ_i θ_j+1)/√[(1+θ_i²)(1+θ_j²)],
    c_E=|⟨w_i,w_j⟩|,
    U=M(c_F,θ_i^(−2),θ_j^(−2)) √M(c_E,s_i,s_j),
    g=log(θ₉² r₉)/9.

The log payment at a directed transition for loss in excess of g per comparison is at most

    [log(θ_i² r_i)+log(θ_j² r_j)−g(i+j)]/2 + log U − 2log A(i,j).

Indeed the determinant of the finite transfer has modulus one, so its log inverse contraction is twice the scalar log growth. The continuous absolute minor contributes with positive sign, the continuous scalar with coefficient minus two. Splitting the top contributions equally at both ends of a run gives the expression. For a repeated period these are rigorous asymptotic bounds. Positive end weights see the dominant scalar and pair growth: each kernel and its ordered-pair kernel, with signs removed, is positive on suitable open rectangles, and a repeated product has a positive leading mode in the interior. More explicitly, scalar kernels connect arbitrary interior points by two steps through sufficiently small points. For the pair kernels one may refine each run into first-order steps in opposite-corner coordinates. Any even alternating sequence of two such first-order steps allows local motion near each ordered pair by strict interlacing, while runs of more steps have larger minor support. Taking an even power of the period gives local connectivity and propagation as in TWO-300. Alternatively, the scalar lower bound applies directly to the positive decreasing initial density; for the pair only a norm upper bound is needed.

### TWO-352. A stronger bound using both directions and one more moment

For a path between arbitrary endpoints one may average the log lower bounds on scalar growth in both directions when the two scalar end weights are constant one. The reason is that the reversed product is the transpose, with the same total mass. Thus use the payment of TWO-351 with −log[A(i,j)A(j,i)] in place of −2log A(i,j). A finite open chain also includes half of each endpoint's single-run excess and the two endpoint projection costs discussed below. All subsequent transition bounds use this symmetric version unless both directions were verified separately.

For i>j≥3 the earlier angle test suffices. Run python3 -B fivewide.py. It checks all pairs up to i=90. This script first tests the simpler power bound with U≤1. It needs the full angular calculation for only 243 pairs. In fivewide.txt the last column lists failures, empty on every row. The computation uses the polynomial trials of TWO-302. For signed unit trial vectors at distance ≤e_i from the true vectors after choice of signs, each inner product error is at most the sum of the two distance bounds. A pair overlap is a two-by-two determinant of such inner products. The positive-mode sign can be fixed by positivity of the trial. The second-mode sign is immaterial in the squared overlap.

For j=2, denote by E_j the continuous absolute-minor operator divided by its top eigenvalue, and write |E_j| for its **spectral** absolute value, as distinct from the absolute sign on the original minors. With

    C=⟨w_i,w_j⟩²,   B=‖E_j w_i‖²,
    a=C+√[(B−C)(1−C)],

the squared norm of the exterior half-product is at most the top eigenvalue of

    [ a                     √(s_i(B−C²)) ]
    [ √(s_i(B−C²))          s_i          ].

Indeed decompose at w_i. The upper-left entry of |E_j| in this decomposition lies between C and a by projecting off w_j and applying Cauchy–Schwarz. Its off-diagonal norm is therefore at most √(B−C²). Now sandwich by |E_i|^(1/2), which on the complement costs at most √s_i on each side. This gives the claimed bound by the two-component Rayleigh inequality.

Run python3 -B fivecert.py. For each i=3,…,90 either the simpler power test suffices or the script replaces M for the exterior part by this new bound. All upper endpoints in fivecert.txt are negative. To evaluate B, apply the scalar j kernel separately to both polynomial trial modes of i, take the determinant of their Gram matrix, and divide its square root by their original norms and the product of the two leading singular values of j. This computes the norm on the trial wedge. Add the two mode errors before squaring, since E_j has norm one. The trial modes are orthogonal by construction.

For i≥91 and j≥2 no further modes are required. Put l_i=log(θ_i² r_i)−gi. By TWO-350,

    l_i ≤ 2 log(i+1)−log(2i−4)−gi.

For j≥3 bound l_j by zero and use the simpler squared power bound with j=3 (it increases with j up to i). For j=2 retain l₂ and bound the finite M by its trace using r=1/i², t=1/θ₂², c²=(θ₂+1/i)²/(1+θ₂²). The trace is increasing in each of these three variables on [0,1]. The resulting exponential upper payments are below 0.730 and 0.920 at 91 respectively. Both decrease from there: the log derivative of the bound ignoring the decreasing trace is at most 3/i−g/2<0. See fivetail.py and fivetail.txt. Equal lengths have payment l_i, negative except at nine.

### TWO-353. A sequence of single comparisons between two longer runs

The remaining length-one case requires preserving the actual sign operator in the middle of the exterior product. Define, for i≥2,

    L_i=(l_i+l₁)/2 + log M(c_F,θ_i^(−2),θ₁^(−2)) − log[A(i,1)A(1,i)],
    b_i=‖E₁ w_i‖².

For i followed by t consecutive length-one runs then j≥2, the total exponential payment after extracting the scalar and finite factors is at most

    exp(L_i+L_j+(t−1)l₁) ‖ |E_i|^(1/2) E₁^t |E_j|^(1/2) ‖.

This follows by factoring only at the two outer runs. The remaining outer half factors can still be used on the next joins as in TWO-351.

For t≥2 use one E₁ on each side and norm at most one for the rest. Each side then pays at most

    exp(L_i+l₁/2) √[s_i+(1−s_i)b_i].

Indeed |E_i|≤s_i I+(1−s_i)w_i w_iᵀ. For t=1 let d=|⟨w_i,E₁ w_j⟩|. Resolving the source and target into their top wedge vectors and complements gives a norm bound by that of the ordinary two-by-two matrix

    [ d                  √(s_j (b_i−d²)) ]
    [ √(s_i (b_j−d²))    √(s_i s_j)      ].

Multiply by exp(L_i+L_j). The two off-diagonal bounds follow by removing the component already counted at the top. This use of the signed middle is important since the spectral absolute value would erase a cancellation.

For i≥161 the same simple-power and finite trace bound used in TWO-352 gives exp L_i<0.186 (fivetail.txt, j=1), decreasing thereafter. Since all other exp L_j are below exp(1.56), even the trivial operator norm one suffices for a bridge involving such an i.

### TWO-354. How to reproduce the bridge certificate

Run the following in this order, retaining the indicated files. The two gate calculations may take several minutes.

    python3 -B fivegate.py > fivegate.txt
    python3 -B fivegate2.py > fivegate2.txt
    python3 -B fivesand3.py

Columns in the first two files are i, upper bounds for L_i, b_i, s_i, and the log of the t≥2 side payment. The second file takes precedence where the ranges overlap (i through 109). The first uses the residual-subtracted spectral cap of TWO-302. For i=1 all scripts here use 0.13 as cap from the known third singular value 2/(5π). In the second file the cap is sharper: subtract the **squared signed trial Rayleigh values** directly from the squared Hilbert–Schmidt norm before taking the square root. This is valid since the largest positive and most negative eigenvalues bound the two trial values in magnitude in their respective signs. The separate residual tests still isolate the modes and bound the eigenfunctions. See also TWO-355 below.

The final verifier checks the coverage, the t≥2 payments and the bound on exp L_i. For singleton bridges it first tries the trivial bound, then the matrix with d≤√min(b_i,b_j) and no off-diagonal subtractions. If needed it computes d by applying the j=1 kernel to one pair of trial polynomials and taking the determinant of the four cross inner products with the other pair, allowing all four mode errors. In fivesand2.py the cached row for a polynomial is the vector of its moments **after** this kernel. The mixed norm uses the largest singular value of the nonnegative two-by-two bound. Rounding upwards in each nonnegative entry preserves that upper bound.

The full run in fivesand3.txt gives 5,739 trivial bounds, 6,295 bounds using just the second moments and 686 requiring the cross computation. All 12,720 unordered pairs with repetitions from 2 through 160 pass. The largest upper endpoint lies in (0.9992974868,0.9992974869) at (137,31). This is the largest **bound used** in a staged test. It need not locate the largest true contraction.

### TWO-355. What broke on the way to the certificate

These were local diagnostics. No control_outcome was returned for any. The NumPy pilots below are independent exploratory approximations, reproducible with OPENBLAS_NUM_THREADS=1 python3 -B followed by the script name. They help explain the choice of inequalities.

* **TWO-355a.** fiveband.py stopped on mode isolation at length one. The cap of about 0.22 exceeded the second singular value. fiveband2.py uses 0.13 instead and tests directed payments through 20. Even so, at (3,1) one payment bound exceeds 0.1693 and at (6,2) one exceeds 0.0021. The bound permits growth.
* **TWO-355b.** fiveprobe.py used 512 midpoint cells with a truncated mode expansion. Even more accurate estimates of the individual half-products still gave positive payments at length one, including both directions at (4,1).
* **TWO-355c.** fivearrow.py, fivearrow2.py and fivearrow3.py tried the absolute spectral moment, its Cauchy bound and then the off-diagonal relaxation used in TWO-352 for length two. For i=3 the estimated payments changed from −0.202217 to −0.202106 to −0.190774. This gave room for the rigorous computation.
* **TWO-355d.** fivebridge.py explored equal neighbors. Using s_i+b_i in place of s_i+(1−s_i)b_i left positive bounds at 5 through 8 for the longer string test, including 0.0167 at six. fivecheck.py used its rounded output to try zero, geometric-mean and maximal cross terms. The maximal choice gave a factor over 1.84 for (6,6). This motivated computing the actual cross terms.
* **TWO-355e.** The first rigorous side bounds in fivegate.txt left positive values around 40–51. The sharper cap in fivegate2.txt resolves these. Preserve both files because the first continues farther.
* **TWO-355f.** fivesand.py used the wrong polynomial in a moment calculation, integrating the monomial against 1−x^(l+1) where the required power was (1−x)^(l+1). Discard its partial output through 111 including the eleven flagged rows. fivesand2.py applied the exact kernel before taking moments and passed through 118 in the pilot. fivesand3.py imports this correction and requires the full range.

## TWO-356. Nine wins over every history at five levels

Let H(n) be the maximum of the natural log of the continuous forecast separation divided by the five-level separation, for any two distinct words of lengths at most n. Then

    H(n) = g n + O(1),    g = log(θ₉² r₉)/9 = 0.0992149389… .

Here r is second singular value divided by first as in TWO-351, the reciprocal of the ratio convention in TWO-350. No minimum length or periodicity is required. In any adjacent pair within a fixed additive amount of this maximum, all but a bounded total length consists of runs of nine in the common transfer described below.

**From two histories to a path.** The strict order agrees at both widths. For any two forecasts the ratio of gaps is an average of the intervening adjacent ratios weighted by five-level gaps. Take an adjacent pair and strip its common chronological suffix W. If opposite letters remain at the ends, the seed followed by W separates the two. Hence one remaining word is the seed. The other ends in C and must have the extremal entering profile of TWO-161, since any closer choice would intervene. Put N=n−|W|. Before applying C followed by W, the two inputs are 1 and 1−t^N in the continuum, and (1,1) and (1,1−1/(N+1)) at five levels. The C on uniform represents the seed. Split this common transfer as in TWO-161 into lengths k₁,…,k_d summing to n+1−N. An initial B-only run means reversing the two input profiles before the first symmetric kernel.

**End costs.** The absolute determinant at five levels stays 1/(N+1) with the unscaled matrices of TWO-350. The forecast gap is this times the fixed difference of the two readout weights divided by the product of the two final masses. Each mass is at most twice the matrix product norm. In the continuum the ordered-pair numerator is bounded by the exterior product norm since the initial difference and final weight are bounded by one. Each scaled kernel has norm ≤1 by its row and column integrals.

Drop the first block in both norm upper bounds, paying at most (k₁+1)² for the squared matrix norm. For a scalar lower bound the first output is at least (1−x)^(k₁+1)/(k₁+1). Indeed the reversed second input dominates t, and the unreversed one dominates 1−t, which integrates at least as well against the decreasing kernel. The transpose of the remaining product applied to one is decreasing. Positive correlation of decreasing functions therefore gives each final mass at least

    ⟨1,K_{k_d}⋯K_{k₂}1⟩ / [(k₁+1)(k₁+2)].

For d≥2 bound the displayed numerator from below by the product of the leading singular values and the forward A factors of TWO-351 divided by √[(2k₂+1)(2k_d+1)]. Indeed u_i(x)≥u_i(0)(1−x)^i implies sup u_i≤√(2i+1), and its integral is at least the reciprocal of its supremum by unit normalization. Project successively onto each leading mode, applying the A bounds on each change. Reversing the product gives a second bound with the reversed factors. Use their geometric mean. For d=1 the empty product has mass one.

**Accounting for every join.** Subtract g per letter. For the subchain starting at k₂ split l_i equally to either side of every run. Two neighbors of lengths at least two now cost at most the symmetric payment of TWO-352. This is strictly negative except at (9,9). Across a maximal internal string of t ones use TWO-353–354 instead, including the t−1 internal l₁ payments. For t≥2 the two side estimates leave (t−2)l₁. A boundary string uses only L_i at its single join to a longer run, with norm one for the exterior factor, and its other ones pay l₁. A chain of ones alone pays its length times l₁. Every exposed end also retains its half l_i.

All nonexceptional zero payments are thus between nines. The strict negative bounds on internal joins and bridges dominate a positive constant times the sum of the lengths there other than nines. Indeed the finite tables have strict margins, l₁<0, and the large-index log bounds decay at least linearly in the largest length by TWO-352–353. At the at most two boundary strings L_i is bounded above and decreases at least linearly for large i. Exposed end halves absorb their logarithmic projection costs by the same argument. The omitted N and first block contribute at most O(1+log(N+1)+log(k₁+1))−g(N+k₁) including the one-letter offset. Thus for absolute C₀,c>0 every adjacent pair satisfies

    −log R₂ ≤ gn+C₀−c [N+k₁+Σ_{a≥2, k_a≠9} k_a].

For the reverse bound choose j=floor(n/9), N=n+1−9j and CW=(A B^8)^j for j≥1. Use the seed and the corresponding branch as above. The scalar and absolute exterior powers have simple leading modes with positive overlap at both ends by TWO-300. At five levels the scalar matrix has a simple positive leading mode and its absolute determinant is one. Since there are only nine possible N, taking logs gives 9jg+O(1) uniformly. This proves both claims.

### TWO-357. Nine residue limits with exponential approach

For each residue a modulo nine there exists a real C_a such that

    H(n)=gn+C_a+O(exp(−δ n))   for n≡a mod 9

for some δ>0. The constants are not asserted distinct. Indeed an adjacent maximizer has bounded N, first run and total exceptional length by TWO-356. It contains a stretch of consecutive nines of length at least a fixed positive fraction of n, avoiding the first block. Insert one nine there or remove one. The resulting pair is admissible at the changed length even if adjacency is lost.

To justify the error uniformly, normalize each stretch of nines separately by the appropriate leading eigenvalue to its power in the finite scalar, continuous scalar and absolute pair products. All three sequences converge in operator norm exponentially to rank-one projections. Products with boundedly many such stretches and bounded exceptional lengths range in compact sets after adjoining those limits. The evaluated end masses and pair numerator stay strictly positive even in these limits. The finite matrices preserve strict positivity, and each continuous kernel sends a positive almost everywhere input to a positive almost everywhere output. For ordered pairs the two off-diagonal entries can be made positive and the large-large entry zero on an open set of sources at each interior output. The limiting projections preserve positivity by TWO-300. Hence the normalized quantities are uniformly separated from zero. Changing the chosen stretch alters their logs by exponentially little, leaving the explicit change ±9g. Inserting at n and removing at n+9 sandwich the centered increment by exponentially small errors. Summing along each residue proves the formula.

### TWO-358. Try nine comparisons and see the sign reverse

Run `python3 -B nines.py`. The pair ABBBBBBBB and BBBBBBBB gives forecasts 16/21 and 42/55 at five levels, 109/120 and 10/11 in the continuum. Dividing the latter gap by the former gives **7/16**. One copy actually widens the gap. With two copies of A followed by eight B's in the longer word, again dropping just the initial A in the shorter one, the log ratio per comparison is already between 0.010667153576 and 0.010667153577. The increment per additional comparison from 20 to 40 copies is between 0.099214938999 and 0.099214939000. The full mean over 40 copies is still only 0.094763428155… because it includes the cost of the ends.

**TWO-358b.** The same script independently sorts all words through each length 1 to 13, checks the strict common order and compares exact adjacent gaps. At n=9 the maximum factor is 585/67, attained on BBABBBBBA and BBBBA. At n=13 the 16,383 words give a maximum 1796500/126753 on BBBABBBBBBBAB and BBBBBAB. See nines.txt for all rows including ties. The scorer uses the SAMcalc matrix readout of lossrows.py with integer accumulation and rational division. Only the log displays require intervals.

## TWO-359. Why two distant departures from nine can interact

In fact the exceptional lengths in TWO-356 eventually belong only near the two ends of any maximizing adjacent pair. The key is that a small correction alternates in sign when one more nine is inserted. Two indefinitely growing stretches would let us choose the favorable parity of one at negligible cost to the other.

Write the first three eigenvalues of the symmetric continuous K₉ in decreasing absolute order as a, −b, c and bound all remaining magnitudes by d. Put X=c/b, Y=b/a and Z=θ₉^(−2). Run `python3 -B ninemodes.py`. The output gives

    0.0624634383 < X < 0.0624634414
    0.0294294040 < Y < 0.0294294041
    0.0120499421 < Z < 0.0120499422
    d/b < 0.0062816705.

The trial polynomials are K₉ to the eighth power applied to 1,t,t² followed by exact orthogonalization up to positive scales. For each unit trial the spectrum meets the closed interval centered at its signed Rayleigh quotient with radius equal to its residual norm, by the spectral theorem. These intervals are disjoint and avoid zero. Subtract the squares of the three enclosed magnitudes from the squared Hilbert–Schmidt norm 9/34. The remaining square root is bounded above by 0.000095071356, below the third magnitude. Thus exactly one eigenvalue lies in each interval and all others satisfy the claimed cap. The script uses the polynomial moments of mode2.py and 96-trit SAMcalc intervals.

For t consecutive nines normalized by their leading growth factors, the continuous scalar operator is

    P₁ + (−Y)^t P₂ + O((c/a)^t),

where P_i is orthogonal projection onto eigenline i. The finite scalar error is O(Z^t). The positive pair transfer is the negative exterior square in ordered coordinates. Its normalized power is

    P₁₂ + (−X)^t P₁₃ + O(max(d/b,c/a)^t),

where P_ij projects onto the wedge of modes i,j. This follows by multiplying each two eigenvalues and changing the sign. In particular every displayed error is o(Y^t).

### TWO-360. One growing stretch only

In every maximizing adjacent pair, the total length outside a **single contiguous stretch of nines** is bounded independently of n. The same holds if the additive distance in log score from H(n) tends to zero.

Suppose otherwise. By TWO-356 take a subsequence fixing N, C, the first block and the bounded list of exceptions. Each intervening stretch of nines can be taken fixed or tending to infinity, including those at the ends. At least two must tend to infinity. Normalize each power as in TWO-357. In the limit all these long stretches become projections. Vary only the **last** of them, replacing its projection by t normalized steps. Transfer the saved length to the preceding divergent stretch. For each fixed t this gives admissible histories of the same total length along the subsequence. Their centered scores converge by compactness to the modified limiting score. Thus no finite t can improve on the limiting score with all projections.

Consider the continuous scalar products on the two sides of that last stretch. The preceding divergent stretch has already projected both inputs onto u₉, the positive unit eigenfunction of K₉. The two incoming scalar functions F are therefore identical up to positive scale. They result from applying an intervening fixed list ending in a length different from nine. The backward scalar function G at the other side is the same for both masses. It is either one or the result of a reversed list ending in a length different from nine. In particular F,G are decreasing in the weak sense.

Both have nonzero projection on mode two. To see this, for H equal to F or G, the ratio H/u₉ is monotone and nonconstant. For a last length i≠9 this follows from the two power bounds in TWO-351, including adjacent lengths. More explicitly, for strictly decreasing input the quotient of the output by h_i is strictly increasing by the scaling integral. The same strict assertion holds for u₉ divided by h₉. For the upper envelope, dividing an output by h_(i−1) strictly decreases it on the interior since the integration domain shrinks. These strict inequalities also handle the constant initial input. If H=1 use strict decrease of u₉. The second eigenfunction divided by u₉ is strictly monotone up to null sets by the positive ordered wedge in TWO-300. Its mean under u₉² is zero. The covariance with H/u₉ is strictly of one sign by integrating the product of the two differences over independent points. This proves the nonvanishing.

Subtract the limiting log score from the modified one. The normalized exterior numerator contributes its signed mode correction. The two continuous scalar masses in the denominator contribute the same relative correction. Finite scalar terms are o(Y^t), and the finite determinant is unchanged in magnitude. Consequently the difference is

    D (−X)^t − 2 E (−Y)^t + o(Y^t),
    E = ⟨G,P₂ F⟩ / ⟨G,P₁ F⟩ ≠ 0.

Here D is the analogous pair quotient for P₁₃ versus P₁₂. The logarithmic expansion is valid since X²<Y and the leading masses are positive. If D≠0 choose the favorable parity for the first term. If D=0 choose it for the second. In either case some sufficiently large fixed t strictly improves the limiting score, a contradiction. This argument needs no test for a zero pair coefficient.

### TWO-361. Eventually a finite list of word patterns suffices

Along each residue of n modulo **18**, all sufficiently large n have the same maximizing adjacent templates, with the number of nines in the single long stretch adjusted to fill the length. In particular the total number of maximizing pairs, even allowing nonadjacent endpoints, is bounded independently of n.

Indeed the bounded end lists, N and C of TWO-360 give finitely many templates. Use a maximal stretch, leaving the first block separate. For each fixed residue and template the stretch length in copies is 2h plus a fixed integer as n grows by 18h from a sufficiently large base. All such valid templates give admissible pairs by the seed and branch construction. Adjacency is also intrinsic to that construction by the strict order and extremal choice in TWO-161. Any competing prefix with the given suffix must either lie outside the intervening interval or coincide with an endpoint, and the fixed-suffix set is an order interval by repeated last-letter separation.

Compare two templates by cross multiplication of their positive gap ratios. Each length-dependent scalar mass and pair numerator has an absolutely convergent spectral expansion with coefficients given by two endpoint overlaps, summable by Cauchy–Schwarz. Use normalized powers, absorbing the different fixed lengths and positive leading growth factors into constants after canceling the common exponential. Each comparison is therefore a sum of real multiples of λ^h with λ in [0,1]. Only finitely many rates exceed any positive threshold since there are finitely many factors and compact spectra. After combining equal rates either every positive-rate coefficient vanishes or the largest surviving rate decides the sign eventually, by absolute summability. Hence every comparison stabilizes. Any nonadjacent maximum must consist solely of adjacent maximizing gaps by the weighted average argument, so the number of all maxima is also bounded. This proves eventual selection, leaving the actual end lists, onset and least period to determine.

### TWO-362. A fixed isolation margin even for nonadjacent pairs

There exist ε>0 and a finite list of pairs of end patterns, such that for all large n **every pair** within ε of H(n) in log score is a union of consecutive adjacent gaps from that list. The number of such pairs is uniformly bounded. The list may be chosen so that every listed adjacent gap has centered score tending to the optimal residue constant.

First consider adjacent gaps. TWO-360 gives a uniform bound on the length outside the longest stretch for all pairs within some positive margin. Otherwise one could choose losses tending to zero with unbounded exceptions. For the resulting finite list, discard those templates whose limiting centered scores are strictly smaller than C_a, shrinking the margin if necessary. Call the remaining gaps good. Every other adjacent log score is now at least ε₀ below H(n) for some ε₀>0.

The five-level mass d(w) is the sum of entries obtained by applying the unscaled word matrices to (2,1). At every adjacent gap the absolute determinant of its two integer columns is one. Indeed in TWO-356 multiply the fractional second input by N+1 to recover the actual integer profile (N+1,N), also when N=1. Thus the finite gap is exactly

    2 / [5 d(w) d(v)].

At endpoints of good gaps the masses are comparable to θ₉^(n/9) by the bounded ends and positive scalar mode. Both endpoint word lengths are n−O(1). Every immediate neighbor has mass at most a fixed multiple of this scale. Indeed adjacent words are related by adding a prefix to one of them. Adding a prefix can only increase componentwise mass coordinates because both letter maps preserve the cone p≥q≥1 and all nonempty prefixes on (2,1) have p≥2. If the neighbor extends the endpoint it adds only boundedly many letters and the same comparison gives a bounded factor above.

The total finite length of all good gaps is therefore at most a constant times θ₉^(−2n/9), while any neighboring bad gap has length at least a positive constant times that quantity. An interval containing both types includes one such neighboring bad gap. Its finite weight fraction on bad gaps is bounded below. Averaging the unlogged ratios loses a fixed fraction there by the bound exp(−ε₀), proving the claim. Conversely any nonempty union of consecutive good gaps approaches the optimal score by the same averaging.

### TWO-363. Two decay scales and the parity choice

For n=9h+a with 0≤a<9, let T_a be the finite set of good adjacent templates in TWO-362, extended to every sufficiently large h. For each template there are real constants D_i,E_i such that its log score is

    gn+C_a+D_i(−X)^h+E_i(−Y)^h+o(Y^h).

This is the expansion of TWO-359 with a fixed offset between h and the number of copies in the long stretch absorbed into the coefficients. The two incoming scalar masses can now differ, so E_i is the negative sum of their two relative second-mode terms with the offset included. In particular H(n)−gn−C_a=O(X^h). For even h the coefficients of the maximum are the lexicographically largest pair (D_i,E_i), and for odd h the smallest. This follows by finiteness and X>Y. The limits of (H(n)−gn−C_a)/X^h on the even and odd subsequences sum to max D_i−min D_i≥0. Identifying which residues have distinct limiting end patterns remains open.

## TWO-364. Every fixed number of leading pairs stabilizes

For any fixed positive integer K, keep every pair with **fewer than K strictly better pairs**, including all ties at the cutoff. The ordered list of these pairs eventually has fixed end patterns along each residue of n modulo 18. Only a single stretch of nines grows in each history. This statement holds both for adjacent pairs alone and for all pairs.

**Adjacent ranks.** Supply K distinct candidates by using the construction of TWO-356 with the number of copies reduced by 0,1,…,K−1 and N increased accordingly. Each is adjacent by the seed extremality and suffix order. Their scores are gn+O_K(1). Hence the bound of TWO-356 applies to every selected adjacent pair with bounded exceptional total. In the proof of TWO-360 the favorable parity gives **arbitrarily many** different large fixed t, each strictly improving the limiting score. Take K of them. The resulting adjacent pairs are distinct since an intervening non-nine run separates the two variable stretches. All K beat the original along the subsequence for large n. This proves the one-stretch conclusion for the entire selected list. The spectral comparison of TWO-361 orders the resulting finite family including ties.

**Length of a nonadjacent interval.** Now take a selected pair among all pairs. It contains at least one selected adjacent gap, since some constituent ratio is at least the weighted mean. At any interior cut of the interval, either both subinterval ratios equal that mean or exactly one exceeds it. Distinct cuts give different strictly better subintervals in the latter case, so there are at most K−1 such cuts. Mark these cuts. Between any two consecutive unmarked cuts, including the endpoints as unmarked, a single intervening edge has ratio equal to the mean if the cuts are neighboring vertices. This follows by subtracting the two prefix sums of continuous gap minus mean times finite gap. Every edge without a marked endpoint is therefore itself a selected adjacent gap. There are at most 2(K−1) other edges. The number of adjacent gaps spanned is bounded independently of n.

**Nearby words.** Each selected adjacent endpoint has length n−O_K(1) and consists of a fixed prefix, a long (AB⁸) stretch, and a fixed suffix. Moving any bounded number of places in sorted order preserves this description. To check one move, choose a fixed suffix starting inside the stretch just beyond its bounded prefix and at least two full periods into the stretch. All words with this suffix form an interval. In the shorter tree of prefixes the given prefix lies strictly inside the order range because it contains at least two A's. Indeed the maximum at positive depth r is B^r and the minimum B^(r−1)A by the last-letter ordering. Thus neither immediate neighbor leaves this suffix interval. Inside it only boundedly many letters are free. For each parity class even the orientation of the interval is fixed, since each nine-block reverses order. The same reasoning can be iterated a fixed number of times, discarding a bounded number of further periods. Missing neighbors at the global extremes need no treatment.

Consequently a selected pair among all pairs also comes from finitely many fixed ends and a common long stretch. Strip its shared suffix up to that stretch. The two remaining input profiles are fixed and strictly ordered, with nonzero wedge. The final scalar and pair products admit the same spectral comparison as in TWO-361. All candidate orderings stabilize along the given residue. Duplicate candidates can be removed permanently there since equality of words with fixed ends and a shared growing period stabilizes by matching their bounded ends and the phase of the middle.

### TWO-365. The first accumulation value of adjacent scores

Fix a residue a modulo nine. For the kth largest **adjacent** log score counting multiplicity, subtract gn and let n tend to infinity along this residue. Write the result as c_k. It exists by TWO-364. In fact the two parity subsequences give the same limit since each candidate template from either parity extends to the other, with identical limiting score. Using the union of their two finite candidate sets proves this also at ties.

Call a split limit the centered score obtained by taking at least two different maximal stretches of nines to infinity, separated by at least one different length, with all other data fixed and n≡a mod 9. The limit exists by the normalized products of TWO-357. Then

    lim_{k→∞} c_k = max{split limits} < c_j    for every finite j.

In particular there are infinitely many distinct leading levels, each of finite multiplicity. This characterizes the first accumulation value without requiring a numerical decision about the end patterns.

For a proof, split limits exist, for example using two stretches separated by an eight with N chosen for the residue. For any such limit L and any k, choose k distinct favorable fixed final lengths as in TWO-364. The earlier long stretches may still tend to infinity, with their combined count adjusted to meet every sufficiently large budget. Each of these k limiting scores strictly exceeds L. Thus c_k>L. The decreasing sequence c_k has a finite limit C*.

Conversely choose budgets tending to infinity and ranks tending to infinity with centered scores approaching C*. To avoid a bounded collection of templates, at stage j exclude all adjacent pairs having length outside a single stretch ≤j. There are at most a fixed number M_j of those at each budget by the bounded end description. Choose a rank k_j tending to infinity, then use the consecutive ranks k_j through k_j+M_j at a sufficiently large budget where all their centered scores are within 1/j of their respective limits. At least one remains after exclusion. Its score tends to C*. The uniform bound of TWO-356 confines all exceptional lengths to a bounded total. A subsequence now has fixed end and exceptional data with each stretch fixed or diverging. At least two diverge by the exclusion. Thus C* itself is a split limit. Applying the previous strict inequality to this limit proves the formula.

## TWO-366. Every accumulation level has a word interpretation

Fix n≡a modulo nine. Let S₁(a) be the set of all finite subsequential limits of the adjacent log scores minus gn as n tends to infinity. For q≥1 let S_q(a) denote the limits from fixed data with **at least q** maximal stretches of nines tending to infinity. Here keep the first block separate, allow fixed stretches between exceptional runs and separate divergent stretches by non-nine lengths. These definitions agree at q=1 by the uniform bound of TWO-356 and subsequence extraction. Write S′ for the set of finite accumulation points of distinct elements of S. Then

    S_q(a)′ = S_{q+1}(a)    for every q≥1.

Indeed for a converging sequence of distinct values in S_q, the bounded scores give a common bound on N, first length and the total of all non-nine lengths, by applying TWO-356 before passing to each limit. Extract a fixed list of these data and fixed positions of the divergent stretches. The remaining integer stretch lengths can be taken fixed or tending to infinity. At least one more must tend to infinity since the scores were distinct. Norm convergence of the normalized powers proves inclusion in S_{q+1}. Conversely take a representation with at least q+1 divergent stretches and replace the last one by favorable finite lengths t tending to infinity as in TWO-360. This leaves at least q divergent stretches. The new limits strictly exceed the old one and converge to it, so infinitely many are distinct.

Each set is countable by its description, closed by this identity and nesting, bounded above, and nonempty by repetitions separated by eights. Its maximum C_q(a) is attained and uses exactly q divergent stretches since replacing the last of any larger number strictly improves it. The maxima strictly decrease with q and go to minus infinity by TWO-356, because q stretches require at least q−1 exceptional runs. Thus on every bounded score interval only finitely many successive operations of taking accumulation points can leave a nonempty set.

### TWO-367. An exact translation law after nine stretches

There is a fixed J<0 and a residue r modulo nine, independent of a and q, such that

    C_{q+1}(a+r) = C_q(a)+J      for every q≥9.

Here the shift a+r is read modulo nine. In particular C_{q+9}(a)=C_q(a)+9J for q≥9. The numerical values of J and a winning residue r remain to be determined.

To see the mechanism, in every normalized product each divergent stretch becomes a rank-one projection. Cutting at these projections factors the positive limiting mass or pair numerator into a left endpoint, a right endpoint and one scalar per intervening list. In the log score minus gn the contributions add. An intervening list D is any finite nonempty run list beginning and ending with a non-nine. It has residue |D| modulo nine, with |D| the total number of letters. Its contribution is

    j(D)=2 log⟨p,F_D p⟩ + log⟨w,E_D w⟩ − 2 log⟨u,K_D u⟩ − g|D|.

Here p,u,w are the unit leading finite scalar, continuous scalar and ordered-pair modes at nine. F_D is the unscaled finite matrix product, K_D the row-scaled continuous product of TWO-161 and E_D its absolute ordered-minor transfer with the same underlying scaling, without division by leading eigenvalues. The determinant factor at five levels is one. The remaining N and one-letter budget offset belong to the ends. All such intervening lists can be replaced independently, retaining admissible adjacent pairs and adjusting total residue by their length differences.

Let J be the supremum of these contributions. Repeating any one list arbitrarily many times between divergent stretches and using TWO-356 gives j(D)≤−c times the total non-nine length of D, so J<0. In this argument use fixed ends and the same constant c from TWO-356 for every residue. The supremum is attained. Indeed take fixed ends, one intervening list and a sequence approaching J, passing to a fixed residue. The same compactness as in TWO-366 gives bounded exceptional data. If an internal stretch of the list diverges, it splits the contribution into at least two terms each ≤J, impossible since 2J<J. Otherwise the list can be taken fixed. Choose one maximizing list D* and call its residue r.

In a representation attaining C_q(a), subtract r from the residue of each of the q−1 intervening lists. Among any nine adjusted residues a nonempty consecutive group sums to zero modulo nine, by comparing ten prefix sums. Replace this group by as many copies of D*. This preserves the total residue and cannot reduce the score. Remove the group from consideration and repeat on the remaining ordered list of adjustments. Thus all but at most eight intervening lists may be taken equal to D*. Adding a copy and a divergent stretch gives the lower bound in the formula. Conversely a maximizing representation for C_{q+1}(a+r) has q≥9 intervening lists, hence can be chosen with at least one D*. Delete that copy, merging its two neighboring divergent stretches into one. This gives the upper bound. No endpoint enumeration is needed.

**TWO-368, scope and next calculation.** For each residue the first level is the optimal centered forecast loss, the next is the first accumulation value of the leading ranks, and subsequent levels measure the loss when more separated departures from nine are forced. The same calculation applies to grouped trits if one can establish the unrestricted join inequalities and a sign-changing interaction there. The five-level proof uses a two-dimensional determinant identity, so the higher-width version is open. At five levels a useful next finite computation would bound the endpoint and interior lists attaining C₁ through C₉ and J by explicit isolation margins. The decay test in TWO-359 supplies the relevant signed ratios.

## Reproduction notes for the combined edition

All result IDs above are local to Run 116 peer TWO. The numerical claims concern the indicated experiments. The mathematical statements use the hypotheses at the corresponding numbered sections. The IDs record discoveries and checks in this run without assigning historical priority. The two principal ratios point in opposite directions. R_m is finite separation divided by continuous separation. Shrinkage is its reciprocal. A turn letter A reverses the direction of the preceding comparison and B continues it. The number of comparisons in a run counts the first comparison as well. The two ranks in the five-level calculation refer to m=(D−1)/2, not a grouping of a whole number of trits.

The following locators connect subsidiary index entries to the main arguments. Each is a local calculation, proof step or open question. None of these local checks returned a control_outcome. The four live calculations are identified separately in TWO-0.

| ID | Where it matters |
|---|---|
| TWO-22C | The rotated carry frame in TWO-22 requires +i to advance local coordinates. The original D=3 check failed at step two. |
| TWO-29C | The padding in TWO-29 changes the normalization to nine. The first rates used three. |
| TWO-35C | The first check in TWO-35 had an import name collision on edges. The replacement uses an alias. |
| TWO-38P | The longer predictors in TWO-38 give upper bounds for lag at least six and seven. They left the lag-three comparison unresolved at the coarse mesh. |
| TWO-51D | The resource ceilings on the third power in TWO-51 were surpassed by pruning in TWO-53. |
| TWO-52C | Batching forced B steps fixed the earlier Python recursion limit in TWO-52. |
| TWO-53C | Use the proved integer comparisons in TWO-53 in place of the exploratory gap shortcut. |
| TWO-60C | The continued fraction examples in TWO-60 repeat a 14-digit block for the first four powers. A general bound by that route remains open. |
| TWO-67D | At support 2 with weights (1,1) the scalar recurrence in TWO-67 gives residuals −16,24,−48,… before accounting for the classes. |
| TWO-86C | In the bounded primitive negative-conjugate sweep in TWO-86 only discriminant 33 retained a closed set. |
| TWO-93D | Floating overlap estimates in TWO-93 first show positive overlap entropy at seven. The certified bounds use separate arguments. |
| TWO-112D | The first odd-register sweep stopped at a missing Fraction import. The corrected sweep is in TWO-112. |
| TWO-123D | A redundant identity in the first phase check was replaced by the cubic combination of two Phase9 modes in TWO-123. |
| TWO-131a | The row (72,−82,−26) in TWO-131 increases H from 4564 to 5644 after A. |
| TWO-137a | At −1 the signed AB polynomial in TWO-137 gives 1. The preliminary absolute trace gave −3. |
| TWO-138a | The two mixed-sign Newton families in TWO-138 motivated the separate arguments of TWO-139–141. |
| TWO-141a | Shifting by two gave negative coefficients at x=23 and y=10. See the fixed-product reduction in TWO-141. |
| TWO-144a | The sign scan in TWO-144 through length 12 is resolved for all lengths in TWO-145–146. |
| TWO-145a | The AB derivative needs Δ≤1−b, supplied by TWO-146. |
| TWO-152a | A float introduced by division gave spurious negative curvature at zero. TWO-152 uses exact rational types. |
| TWO-164a | The corrected constant 1/32 in TWO-164 includes the extra sample pair omitted in the preliminary 1/8. |
| TWO-183a | Periodic attainment is settled for m=60,121 and sufficiently large m by TWO-185,188,201. A complete intermediate table remains open. |
| TWO-201a | The effective onset and possible ties in TWO-201 remain open. |
| TWO-256a | The universal prefactor in TWO-256 still needs evaluation and a quantitative convergence estimate. |
| TWO-264a | TWO-266 and TWO-272 resolve the provisional upper-bound question of TWO-264. |
| TWO-296a | The unrestricted joint limit as m and n/m diverge is open. The m=2 result and 100-trit mixed-period bound have their own domains. |
| TWO-363D | TWO-361–363 prove eventual selection and the approach to the limits, leaving the actual templates and least period to identify. |
