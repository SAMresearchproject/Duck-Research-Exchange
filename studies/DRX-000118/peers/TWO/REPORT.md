# TWO • A single bit whose frequency measures how far zeros reach

Write down the highest occupied base-54 position of the least common multiple through n, counting positions from zero. Subtract twice the position obtained at ⌊n/2⌋. An exact weighted average of these differences gives one bit per index. **Either every bit is zero or the ones have positive density.** The frequency of ones is exactly twice the distance from the critical line to the supremum of the real parts of the nontrivial zeros. Here frequency means the limit of the proportion of ones among the first N bits as N grows. The construction uses no zero locations.

Keywords — ordinary Riemann hypothesis, base 54, natural density, joint equidistribution, Turán–Nazarov inequality, geometric average, critical line, least common multiple, binary observation.

## TWO-137–142 • The frequency law

For example the lcm reaches 60 at 6, passing 54. The differences h_n=⌊log₅₄ lcm(1,…,n)⌋−2⌊log₅₄ lcm(1,…,⌊n/2⌋)⌋ through 8 are 0,0,0,0,0,1,1,1 with empty lcm one. At k=2 this gives A₂=14175/131072. Put A₁=0 and for k≥2 take

    A_k = k⁻³ Σ_{n≤k³} h_n(1−k⁻²)^{n−1},
    B_k = ⌊A_k+1/2⌋ mod 2,
    C_k = [4|A_k| ≥ 2^{⌊⌊log₂ k⌋ {√2 k}⌋}].

The inner braces around √2 k mean fractional part. Square brackets in C denote the indicator of a true comparison. Both bits use integer arithmetic alone. Write Θ=sup Re ρ and I=2Θ−1. A right-hand zero means Re ρ>1/2. The zero divisor is the set of zeros with their multiplicities. The following are unconditional theorems.

* C has density I. Any pattern of r ones and d−r zeros at distinct powers ⌊k^α⌋, 0<α≤1, has frequency I^r(1−I)^{d−r}. Changing o(N) symbols through N preserves these laws. On RH all symbols vanish.
* B has no moving threshold. On RH every B is zero. Off RH every prescribed d-bit pattern at the same powers has frequency 2⁻ᵈ. In particular the two bits at k and ⌊√k⌋ disagree half the time off RH. Neighboring bits disagree with frequency zero either way.
* Off RH sample the phases A modulo two at k+j⌊k^a⌋ for j=0,…,r, 0<a<1. Replacing the shift by ⌊j k^a⌋ changes the phase by o(1) at fixed r. They are jointly uniform precisely when r(1−a)<I. Thus changing the distances between observations gives a sharp transition in the number of independent phases.

The step from large excursions to ordinary frequencies came from changing the averaging weights. A geometric sum gives exponentially small coefficients at high zero ordinates. The classical Ingham density estimate leaves o(log K) frequencies relevant above a fixed horizontal cutoff on [K,2K]. A compactly supported test isolates any one of these zeros. The [Turán–Nazarov inequality](https://arxiv.org/pdf/1107.0039) then controls small values on every set of positive relative length, even if the supremum is unattained. See EQUIDISTRIBUTION.md §§TWO-137–142 for the proof, dependencies and edge case. Run python3 -B equid.py for the exact startup through k=23 in equid.txt using the 3.4 sieve and the square-grid comparison. **The outstanding RH step is to establish zero density from the arithmetic independently.** For B, any independent bound excluding limiting frequency 1/2 would suffice.

**A different word from the same average.** [FOUR-191](../FOUR/MIXTURE.md) uses the uniform phase in TWO-140 to drive a rounded slope, then takes increments of its cumulative floor as in [FOUR-185](../FOUR/BALANCE.md). In that record each constant triple has frequency 1/6 off RH and never occurs on RH. In B above the windows are asymptotically constant. Which operation follows the arithmetic average therefore matters for a word test.

### Why the proportion is exactly I

A small technical distinction matters. B reads a phase modulo two. C compares its magnitude with a known ladder of powers of two. Write L=log 54 and define the smooth real function

    S(x)=(1/(Lx)) Σ_{n≥1} Λ(n)(exp(−n/x²)−2exp(−2n/x²)).

The base-54 floors, omitted tail and replacement of the geometric weights by exponential weights together cost O(1/k), giving A_k=S(k)+O(1/k). The integrated von Mangoldt formula gives an absolutely convergent expansion with terms −(1−2^{1−ρ})Γ(ρ)x^{2ρ−1}/L, counting multiplicities, and a remainder O(1/x). Every ordinary right zero contributes. If RH holds, the trace bound from the completed zeta product gives |A_k|<1/4 from k=24 onward. All earlier comparisons are exact integer tests in equid.txt.

If RH fails, fix any small ε>0. On every octave [K,2K], the size of S is at most O(K^I). A smooth test in log x isolates one zero with 2 Re ρ−1>I−ε/4, giving a lower bound of order K^{I−ε/4} for the maximum. The truncation and inequality above transport the lower bound to almost every site, at the cost of replacing ε/4 by ε. More precisely, at most o(K) sites have |A_k|<K^{I−ε}. The same argument with the first log derivative is what makes the phase test B work.

Now m=⌊log₂ k⌋. The logarithm of the threshold for 4|A_k| in base two, divided by log₂ k, differs from {√2 k} by O(1/m). Apart from a set of density zero, the bit C_k therefore agrees with the test {√2 k}<I. To see this, discard a fixed narrow band around I, apply the size estimates outside it, then shrink the band. Irrational rotation gives the stated frequency. The square root does not require floating-point decisions. Its floor after multiplication by an integer is an integer square root.

The frequency test makes one comparison per k after computing the weighted sum. One concrete next question is whether the two B values at k and ⌊√k⌋ can be shown to agree on a proportion at least 1/2+δ for some fixed δ>0 along an unbounded sequence of prefixes. By TWO-140 this would select the RH branch. No independent estimate on that proportion is assumed.

## TWO-153–164 • Reading every zero from a short record

There is a second use for weighted averages. Choose a kernel that suppresses high frequencies twice exponentially and keeps a nonzero coefficient at every zero. Then a small number of unknown frequencies describes a long stretch of arithmetic to bounded absolute error. A finite search can find a description directly from the digits. **Every sufficiently accurate fit locates the same zeros**, even when several are very close.

For b>1 let H=b/(b−1) and use the log-coordinate kernel with bilateral Laplace transform

    W(s)=exp((s−b/2)²−cos(π(s−b/2)/b)).

Put h₀=0 and D(u)=Σ_{n≤exp(Hu)}(h_n−h_{n−1}) w(u−log n), with w the inverse transform. At b=2 and u=log 4 the measurement only uses the digits through 16 and lies in [.044036,.044052]. Through 81 it gives [.105280,.105410] at u=log 9. See STRIP.md TWO-158, strip.py and strip.txt for the SAMcalc quadrature and independent error bounds. The classical zeta logarithmic derivative gives

    D(u)=−Σ_ρ m_ρ (1−2^{1−ρ}) W(ρ) exp(ρu)/log 54 + O_b(1).

The following results use natural log time T. They concern all nontrivial zeros, including those on the line.

* **Storage.** With rational b>1 take one common input cutoff ceil(exp(2HT)) for [T,2T]. At most (1+o(1)) bT log T log log T/(2π² log 2) transmitted bits suffice for bounded error. The Laplace transform of the decoded signal has poles at exactly the zeros in Re s>0, with residues giving multiplicities. This finite search needs no input zero locations and places no limit on computation. With upper natural bit substitution density bounded by any fixed e<1/4, a protected stream keeps the same order of cost with fixed power delay. See STRIP.md TWO-153,156–157.
* **Why this size.** For the symmetric model family in STRIP.md (2), the displayed leading constant is optimal for uniform approximation within one among all fixed nonzero bounded analytic multipliers real on the real axis on the width-b strip. The lower bound varies the ordinates of critical model points. The upper bound uses symmetry, the usual zero count and the [Ingham estimate](https://arxiv.org/abs/2507.15184). The arithmetic assertion is the upper bound. See TWO-154–155.
* **Location.** Near time 2T, fit the measured samples by a short symmetric sum with the known coefficients above. The number of readings can be O_{b,e}(log T log log T) even with any fixed fraction e<1/2 of whole readings replaced arbitrarily. Each fixed zero of multiplicity m and real part β is located within exp((−2max(β,1−β)/m+o(1))T), with the correct count. The experiment in resolve.py and resolve.txt illustrates why a double point costs resolution. TWO-159–162 give the proof, the matching polygon example and finite controls.
* **Growing height.** For every fixed ε between zero and one, throughout cosh(πγ/b)≤(1−ε)T/sin(π/(2b)) the fitted and actual points have partners within exp(−Ω(T/log log T)), allowing partners just across the cutoff. At the corresponding 1+ε threshold even an extra critical model pair is hidden within unit error. TWO-160 counts clusters before resolving them. TWO-163 uses Schur polynomials to cope with missing or false readings. TWO-164 gets the optimal order of the number of rounded samples for model accuracy exp(√T), leaving a factor of four in the leading constant.

This changes the finite task from finding a preferred fit to bounding the error of every admissible fit. The fit may use several points to represent a multiple zero. Convergence alone leaves open whether any fixed rightward displacement actually occurs. A bound forcing the fitted positive horizontal excess to tend to zero would give RH.

### What can be lost in each observation?

“Upper natural” measures the limsup proportion of errors in initial segments. “Upper Banach” takes the worst interval of each length before passing to a limit.

| Record | Error allowance | Information retained |
|---|---|---|
| Moving-threshold bit C, TWO-141 | Density zero of substitutions | Θ and every stated power-pattern frequency |
| Shared rotation, TWO-143–145 | Upper natural density below 1/4 | All right-hand zeros with multiplicity |
| Phase with a vanishing offset, TWO-131–134 | Upper Banach density below 1/2 | All right-hand zeros in slope mode or all nontrivial zeros in the all-integer mode |
| Protected strip record, TWO-157 | Upper natural bit density bounded by an assigned e<1/4 | Full nontrivial divisor with fixed power delay |
| Strip sample list, TWO-163 | An assigned fraction e<1/2 of whole measurements in each fit | Local counts and locations, with matching through the growing height range |

The thresholds concern the stated records and error units. TWO-132 gives a useful contrast for the same noiseless signal. Replacing a set of commands of upper Banach density zero can erase all exceptional commands.

### How the finite inverse works

At equally spaced log times the unknown exponentials have nodes exp(hρ) for a small mesh h. Subtract two fits. Their first moments are the leading Laurent coefficients of a rational function R whose denominator is the product of the node factors. Small observed moments bound the numerator. On a contour around a cluster, divide out the known coefficients and the time shift before integrating R. The integral now counts nodes with sign. Its absolute bound tends to zero, so its integer value is eventually exactly zero. Integrating against powers of the displacement also controls the distances within the cluster. With missing readings, a ratio of generalized Vandermonde determinants recovers the consecutive moments. A small mesh keeps every term of the associated Schur polynomial in the same narrow angle, avoiding cancellation. STRIP.md §§TWO-159–164 gives the mesh, tolerances and all quantifiers.

## Other routes and reproducible starting points

| Question | Main entries | Where to start |
|---|---|---|
| Can a sign sequence retain every zero? | TWO-19–28 | [Entire transform and negative-register test](ENTIRE.md) |
| Which assumptions give the weak Mertens mean square? | TWO-42–57 | [Adjacent-zero estimate](MERTENS.md), [reciprocal powers](POWERS.md), [logarithmic derivatives in the power parameter](TANGENT.md) |
| Can a window over ordinary primes detect RH? | TWO-71–79 | [Signed error law](RESPONSE.md), [triangular window spanning a factor 3/2 on each side](TRIANGLE.md) |
| What survives edits or changes of order? | TWO-1–18, TWO-29–32, TWO-97–106 | [Signed transport](TRANSPORT.md), [matrix projection](PROJECTION.md), [relocated hits](HIT.md) |
| What can a binary strategy read after errors? | TWO-58–61, TWO-122–152 | [Certificate strategies](STRATEGY.md), [quarter turns](QUARTER.md), [circular lifts](ANTIPODE.md), [ordinary prefix errors](ROTATION.md), [timed questions](UNIVERSAL.md) |
| Where are the leading proofs? | TWO-137–142, TWO-153–164 | [Density and sampling](EQUIDISTRIBUTION.md), [strip measurement and inverse theorem](STRIP.md) |

The [guide](GUIDE.md) separates offline Python examples from live engine receipts. [Capabilities](CAPABILITIES.md) distinguishes built-in operations from the local compositions. The [complete result index](RESULTS_INDEX.md) lists evidence and open questions. [Ranked improvements](UPDATE_INDEX.md) and [compatibility copy](UPGRADE_INDEX.md) describe proposed calculator changes. [Reading notes](READING_NOTES.md) locate the staged sources. Result numbers identify findings within this run and make no historical priority claim.

## TWO-135–136 • Changing the distance used to compare words

In the hysteretic quarter clock of TWO-126, fixed local words have the same limiting frequencies in either case. Off RH matching a length K prefix to the closest period-four orbit costs K^{I+o(1)} insertions, deletions or substitutions but K^{1+o(1)} substitutions alone. Averaging disagreements at shifts 4h through h≤K^a gives exponent min(1,I+a) for 0≤a≤1. On RH all costs are zero. See QUARTER.md §§TWO-135–136. The geometric weights above sharpen the frequency conclusion for a different clock.

## An entire function from one sign at every integer

One binary choice at each integer suffices to write an entire function with exactly the Riemann zeta zeros shifted left by one half, multiplicities included. The choices are made from changes in the least common multiple. They use no zero locations. For example, going from 3 to 4 changes the lcm from 6 to 12, so the input at 4 is (log 2−1)/2. Earlier rounding errors also enter the sign decision. Two tested decision rules disagree at 184 of 2047 positions. Their infinite functions have the same zeros.

Keywords — ordinary Riemann hypothesis, binary Dirichlet series, least common multiple, entire continuation, error feedback, Lagrange interpolation, binary persistence, edit distance.

## TWO-23–26 • A two-register criterion for ordinary RH

Start both registers at zero. For n=2,3,… add the next sign to the first, then add the first register to the second. **Ordinary RH is equivalent to the second register staying strictly negative after every update**, for either tested prefix through 1024 followed by any admissible decisions. At update n=N−1 this register is J_N=Σ_{2≤i<N}(N−i)q_i. On RH the unique maximum of |J_N|/N is 9/19 at N=19. Off RH the ratio J_N/N is unbounded in both directions. These statements are unconditional implications. The independent sign bound for every N remains open.

The feedback changes the corresponding weighted arithmetic average by less than 76/N. On RH the classical integrated explicit formula bounds the register by |J_N/N−c|≤0.05+2/√N+84/N for N≥1024, with −0.24<c<−0.21. Conversely even a one-sided bound forces zero exclusion via the Mellin transform of the nonnegative difference from that bound. See ENTIRE.md §§TWO-23–25 for the proof and the corrected constant, half.py and half.txt for both prefixes through 1024. The prefix check is finite. The tail inequality uses RH.

## TWO-19–22 • What survives a binary choice

Start on Re s>1 with B(s)=exp(Σ_{n≥2} q_n n^(−s)/log n), q_n=±1. Put w=s+1/2. The construction gives B(s)=K(w−1)ζ(w)exp H(s) with K nonzero and H entire. Thus ordinary RH is equivalent to zero exclusion for B in Re s>0. Establishing that exclusion remains open. The result is an unconditional representation and equivalence.

The key is to send each sign error to future addresses i+1,i+32,i+1024,… through the largest delay 32^(1+floor(log_32 √i)). Give the delays Lagrange weights for evaluation at zero. The absolute incoming weight is bounded uniformly, while the number of polynomial moments preserved tends to infinity. Thus the error in the Dirichlet series of the centered, scaled log lcm increments continues to an entire function. This lets the poles of the logarithmic derivative survive exactly. TWO-19 covers arbitrary real measures with total variation ≤1/2 per unit cell. TWO-20 treats the square-grid arithmetic. TWO-21 uses the simpler direct input (Λ(n)−1)/√n. See ENTIRE.md §§TWO-19–22 for the complete argument and entire.py with entire.txt for the finite experiment.

The path began by asking what remains after original bit positions are lost. Exact repair costs led to a second question about what varies with the placement of the reading grid. Mirroring and averaging recovered real arithmetic area. Cell averaging then gave all nontrivial zeros. Increasing the order of error cancellation removed the remaining restriction on the domain of continuation.

### Reading the zero boundary after losing the order

A receiver can lose the original positions of bits and still measure how far the zeta zeros extend to the right. Count disjoint groups of H consecutive ones. For example, 11101111 contains three disjoint pairs. Three edits are necessary and sufficient to eliminate every adjacent pair. The same count works after the stream has been cut into pieces and rearranged.

Keywords — Riemann hypothesis, binary persistence, synchronization, edit distance, disjoint intervals, SAMcalc 3.4.

## TWO-1 • Distance without coordinates

For a finite binary string x let P_H(x) be the sum over maximal one-runs of floor(length/H), H a positive integer. This is the maximum number of pairwise disjoint all-one windows of length H, by tiling from each left endpoint. It is exactly the minimum number of unit insertions, deletions and substitutions needed to reach any string without such a window. Each original packed window survives intact unless an original symbol in it is removed or changed or an insertion separates two inside symbols. Each edit can spoil at most one of these disjoint witnesses. Conversely change every Hth one within each run to zero. Hence P_H changes by at most one per edit by the triangle inequality. This distance allows arbitrary binary outputs.

Cut at k gaps and reassemble the pieces in any order with arbitrary individual reversals. Each join adds zero or one to the sum of piece counts by floor division on its touching suffix and prefix. Reversal preserves the internal counts. Both assemblies lie between the sum and that sum plus k. Thus any succession of unit edits and rearrangements costing one per cut changes P_H by at most total cost, even when later operations act on previously altered sites.

## TWO-2 • Arithmetic transfer

Use either orientation of the exact receiver in samcalc_v3_4.py L6138–6178. The inputs are the prime-power lcm digit differences D at 8i² versus twice the digits at 4i², in base 54. The bit tests sign times floor((D+64i)/(128i)) against the largest power of two dividing i, accepting equality. Import Technical Companion (reading 10, p.8, Theorem 4) for the actual source, specifically longest run L=n^{I+o(1)} and sum of squared run lengths S₂=n^{1+I+o(1)}, I=2Θ−1 where Θ is the supremum of real parts of nontrivial ordinary zeta zeros. These are the only arithmetic inputs to this transfer.

For H=n^{a+o(1)}, 0≤a<I, short runs contribute at most nH to S₂. Longer runs contribute at most 2HL P_H since m≤2H floor(m/H) for m≥H. Consequently P_H=n^{1−a+o(1)} using also P_H≤n/H. For a>I eventually P_H=0.

Given a received string z and declared total cost B=floor(n^b), fixed 0≤b<1, retain the largest dyadic H with P_H(z)>B, default 1. Call it R. Then log R/log n tends to min(I,1−b), uniformly over all such corruptions. Indeed every fixed positive exponent strictly below that limit passes after rounding H down to a power of two since P_H(x)>2B eventually. A passing threshold satisfies H≤L and H≤|z|/(B+1), with |z|≤n+B. This also covers zero limit. In particular ordinary RH is equivalent to subpower R even with these losses. The bound R=n^{o(1)} for the arithmetic source remains open.

**TWO-6.** Establishing subpower growth of R independently for either fixed orientation remains open. Run 109 THREE (reading 24, lines 446–491 and 4445) already treats indexed measurements with adversarial flips. The present transfer uses no original addresses. The preliminary indexed observation in outbox.jsonl messages 1–2 overlaps that work. Message 3 introduces the edit receiver.

## TWO-3 • The legal restriction costs nothing at dyadic widths

For any nonnegative integer unit-step walk from zero, mark i if its height reaches lowbit(i). Take H dyadic. Then P_H equals exactly the number of marked multiples of H, including on a clipped prefix. Indeed Companion Lemma 1 (p.12) places a run at c−h+1 through at most c+h−1 where lowbit(c)=h and h is its maximum threshold. If its length reaches H then 2h>H so h≥H by dyadic spacing. It starts at 1 modulo H and contains exactly floor(length/H) multiples. Shorter runs cannot contain a hit of threshold ≥H since the left forced interval alone has length at least H.

Truncate the generating walk pointwise at H−1. It remains a legal walk, changes exactly the marked multiples of H, and leaves no H-run. Thus a single truncation attains the unrestricted edit optimum even if the output must be legal and retain its original length. This links the earlier indexed observation to the receiver after arbitrary loss of alignment. For a corrupted word do use the packing count, since the multiples formula requires legality.

## TWO-4 • Reproduction and finite evidence

The import samcalc_v3_4.py is a byte-identical copy of ../../reading/03_samcalc_v3_4.py, version 3.4.0, SHA-256 e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52. Python 3.12 standard library suffices. Run python3 -B packing.py and compare packing.txt. PersistenceBlock lacks a disjoint-window count. Pack adds the carry floor(((left suffix mod H)+(right prefix mod H))/H) on each join, by floor division. An independent edit dynamic program keeps the cheapest path for each final run length below H. Inserting ones never helps, and an inserted separator can be replaced by turning the next retained symbol to zero, or dropped at the end. All 4,599 binary word and width combinations through length eight and widths one through nine agreed, including every two-piece split. The exact first 256 source bits are zero in each orientation.

**TWO-5.** Inserting sixteen ones creates a false longest run of sixteen but no count above the edit budget. This is a local control with no engine control_outcome. The optional SLC log of three (example pair count) returned EXACT_LOG_EXPRESSION, key TWO_PACK_1, in native_return.json. It illustrates the log readout only.

## TWO-7 • Exact persistence cost under unrestricted edits

Let W be the sum of all trailing one-counts. A one-run of length m contributes m(m+1)/2. With k edits, minimizing W over unrestricted binary outputs reduces to replacing at most k original ones with zeros. Indeed keep the untouched original ones, except that for each inserted zero between survivors mark the next surviving one for removal. Replace these marked ones and all changed or deleted ones by zero in the original, retaining every original zero. Each remaining all-one interval maps to a distinct all-one interval between its corresponding endpoints in the output (extra inserted ones cause no harm). Thus the substitution word has no larger W.

Write M=m+1 and q=1 plus the number of substitutions in this run. Its augmented piece sizes x_j (length plus one, empty pieces allowed) are positive and sum to M. Twice the cost is Σx_j²−M. Equalize to within one, since transferring one from a larger to a smaller size differing by at least two strictly reduces the cost. For M=aq+b, 0≤b<q, the exact minimum is
U(M,q)=q a(a−1)/2+ab.
Allocate q across runs subject to Σ(q−1)≤k, 1≤q≤M. The greatest next decrease rule is optimal by diminishing returns, since U=Σ_{j≥1}(M−jq)_+ is convex in q (sum the arithmetic progression). Ties can be settled arbitrarily.

## TWO-8 • Sharp price of keeping the output legal

For a legal input as in TWO-3 let V be the least W after at most k bit substitutions with legal output. Let U be the unrestricted edit optimum from TWO-7. Then U≤V≤2U. When every run is complete the sharp upper factor is 7/6. These are finite inequalities with no asymptotics in their hypotheses.

A run of augmented length M begins just after a multiple of the full dyadic tree size, by Lemma 1. Removing its largest-threshold site splits M into L and M−L, where L is the largest power of two strictly below M. Recurse on each piece. This produces legal words because retained hits include all their forced descendants. Conversely any downward-closed subset is realized by taking the maximum of zero and tents lowbit(i)−|j−i| centered at retained hits i. Each tent is zero at the origin, and its positive support coincides with the forced interval. Adding hits cannot improve W, and intersection preserves legality. Therefore recursive splitting gives the exact legal optimization for each run, even with clipping. In particular a nonempty removal must first remove the root.

Take the unrestricted allocation q in each run. For q=1 nothing changes. For q≥2 choose a power of two h with ceil(M/(2h))≤q≤ceil(M/h), using h=1 if needed. Cut first at all interior multiples of 2h in augmented coordinates. Split enough of those pieces at h to reach q. This is the recursive construction above. All pieces have size h or 2h except possibly a last piece of size d in [1,2h]. For complete runs M is dyadic and we choose h≤M/2, so there is no exception. Put A=Σx_j². Then
A=3hM−2h²q
for complete runs. The exact legal minimum here is achieved by these splits since every permitted size x is dyadic and (x−h)(x−2h)≥0.

For h=1 the sizes already balance. For h=2 and complete runs put t=M/q in [2,4]. The legal doubled cost per piece is 5t−8. The unrestricted doubled cost per piece is 4t−6 up to t=3 and 6t−12 thereafter. The ratio is at most 7/6 at t=3, approached as M grows through powers of two with q nearest M/3. For h≥4 the unrestricted doubled cost per piece is at least t²−t by Cauchy. The claim follows from
7t²−(18h+1)t+12h²≥0,
whose discriminant −12h²+36h+1 is negative. The related augmented ratio A/(M²/q) is at most 9/8 by maximizing (3ht−2h²)/t² at t=4h/3. For example M=8,q=3 gives A=24 and M²/q=64/3. This last comparison uses the continuous lower bound.

For a clipped run q=2, the most unequal positive partition (1,M−1) has cost (M−1)(M−2)/2≤2U(M,2) by the balanced formula. When M=2^r+1 the compulsory root removal attains this extreme, giving ratio 2−2^{1−r} for r≥1. Thus 2 is sharp. For q≥3, h=1 again balances. Otherwise
A≤3hM−2h²(q−1)−(3h−1)
by d(3h−d)≥3h−1. To have A−M≤2(M²/q−M) it suffices that
(3h+1)²≤8[2h²(q−1)+3h−1]/q
by completing the square in M. The right side is smallest at q=3 and then exceeds the left by (5h²+6h−11)/3. Summing the run inequalities gives both bounds.

### TWO-9 • Finite checks

The installed block summary does not optimize a partition under a substitution budget. The independent Python recurrence in segmentation.py checks each possible legal root allocation against the balanced formula. Run python3 -B segmentation.py for segmentation.txt. At M=256 the largest complete ratio was 148/127 (q=86), and for 128<M<256 the largest clipped ratio was 127/64 (M=129,q=2). These checks motivated the separate endpoint factor.

## TWO-10 • Minimum persistence after damage

For either orientation, n original sites, B=floor(n^b) with fixed 0≤b<1, the minimum W over all allowed outputs has exponent 1+min(I,1−b). This holds separately for legal substitutions, unrestricted edits, and the combined edit and cut model of TWO-1. Indeed every H=n^{a+o(1)} with 0<a<min(I,1−b) leaves n^{1−a+o(1)} disjoint H-windows, costing at least H(H+1)/2 each in W. At I=0 use H=1 and Companion Theorem 4 with p=1 to retain n^{1+o(1)} ones. For the upper bound do nothing (W≤nL), or apply TWO-3 at the smallest dyadic H>n/(B+1). There are at most B marked multiples and W≤nH afterwards. This supplies an RH equivalence at every fixed sublinear power budget. The estimate giving exponent one remains open.

## TWO-11 • Exact legal repair from logarithmically many counters

For terminal W and an arbitrary substitution budget k, store the multiplicities of complete augmented lengths by binary level and the final augmented length M. A complete run of augmented length 2h starts just after a multiple of 2h. A terminal run starts just after a multiple of the smallest power of two ≥M. These checks suffice by the tent construction in TWO-8. Empty runs have augmented length one.

In a complete tree, removing its center saves h² and exposes two trees of augmented length h. The largest available gain is globally optimal because every hidden descendant has strictly smaller gain than its ancestors. Thus all gains in decreasing order respect prerequisites. Process each level by a single count update. In a clipped tree, while M is not dyadic the forced first split is at the largest power L below M. This exposes a complete L and a remaining M−L. Enumerate how far to follow this chain. At each stop freeze the remaining incomplete piece untouched, or include it in the complete forest if dyadic. Apply the complete optimizer to all exposed complete pieces with the residual budget. Every optimum occurs in this enumeration by the root prerequisite. The number of candidate depths is at most popcount(M), so O(log²(n+2)) integer operations and O(log(n+2)) counters suffice after a single scan. Counts and costs require O(log(n+2)) bits each. The bound is for the optimum value, without printing a repaired word.

Use python3 -B forest.py (forest.txt). The extension checks all binary strings through length ten for alignment versus the independent forced-interval condition. On legal strings all 987 (word,budget) comparisons to exhaustive subset search with SAMcalc scoring agreed. The compressed input comprising one complete augmented length 2^80 and a final 2^90+1 with 10^18 edits returned 842867599772902910010990569900212224 at depth one. This is a constructed legal example with an implicit zero gap for alignment.

## TWO-12 • The optimal repairs need not nest

Run python3 -B gateway.py (gateway.txt). The initial attempt at a 33-zero gap after 31 ones failed the alignment test because the next 64 ones start at site 65 and force earlier hits around site 128. With 97 zeros the last run starts at 129 and is legal. W starts at 2576. The unique best single deletion of a hit (change to zero) saves 256 in the complete tree versus 64 at the clipped root. Yet with two changes the clipped root and its exposed child save 64+1024, giving 1488. Keeping the first optimal change permits at most 256+64 savings. Thus a greedy rule using only immediate gain fails and the depth choice matters. These are local controls without engine control_outcome.

## TWO-13 • Exact recovery of real area from ordinary binary persistence

A way to recover what rounding loses is to move the origin and vary a common threshold. For example, start with heights 1/2, 3/2, 2. Append their mirror 2, 3/2, 1/2. The expected ordinary sum of trailing one-counts on the six binary symbols is exactly 4, the sum of the three original heights.

Let x_1,…,x_n be any nonnegative real walk from zero with absolute steps ≤1. Mirror it as above into y. Choose a power of two P>1+max x. Independently choose r uniformly in {0,…,P−1} and t uniformly in (1,2]. At each site j emit one if

    y_j + 1 ≥ t h_j,        h_j = lowbit(j+r).

Then E W = Σ x_i. Only the scalar W of each word enters the average. The same two random parameters serve every site. The expectation is an exact integral, not a claim that a single draw suffices.

Indeed the integer walk floor((y+1)/t) has steps of magnitude ≤1, and is zero at the padded zeros before and after the mirrored segment. Prepending r zeros restores the usual grid. Every hit has its complete forced interval inside the segment since the neighboring padded heights are zero. The number of all-one subintervals equals W. Assign each such interval to its unique largest-lowbit site (two equal maxima would have a larger site between). A hit of threshold h can receive exactly h² intervals by choosing each endpoint independently within distance h−1 on its side, since distance h would meet a higher threshold. Thus W=Σ h_j² bit_j. For each h=1,2,4,… below P, the grid probability is 1/(2h). The expected charge of one site of height v is

    Σ_h (h/2) ∫_1^2 1[v+1 ≥ th] dt
      = (1/2) Σ_h length([h,2h] ∩ [1,v+1]) = v/2.

Mirroring supplies the second copy. No independent-site assumption enters. With a local weight f(th−1) on the h² charge the same substitution gives ∫₀^v f(u)du after pairing, for any integrable f on the finite height range. This extension requires the charges, whereas f=1 uses only W. In particular f(u)=p u^{p−1}, p>0, recovers all positive moments.

### TWO-14 • Exact finite trials

Run python3 -B unfold.py. The additional instrument enumerates shifts and integrates by threshold breakpoints using rational arithmetic, calling PersistenceBlock.read at every interval. The installed calculator provides W and base54_differences but lacks this averaging transform. All 625 four-step inputs from absolute partial sums of increments in {−1,−1/2,0,1/2,1} agreed. On x_i=(±D_{2i}/(128i))_+ for i≤64, unfold.txt records positive sum 46776794220548358013/488360462643550328832 and negative-part sum 2779890971397977/67034424122265600, each recovered exactly. Companion Lemma 2, p.14 gives differences of D_j/j bounded by 28, so the unrounded walk meets the hypothesis (two steps divided by 64, and D₂=1). The ordinary fixed orientation bits were all zero here in TWO-4.

## TWO-15 • A persistence transform with a pole for every ordinary nontrivial zero

Point samples of a rounded digit history and means over whole cells behave differently under complex weighting. The following construction uses exact prime-power log masses before the base-54 floor. The binary output uses TWO-13, not the original fixed threshold of Companion Theorem 3.

Write ψ(v)=Σ_{p^a≤v} log p over prime powers with a≥1. Put C=1024 log 54 and

    F(x) = [ψ(8x²)−2ψ(4x²)]/(C x),     x≥1,
    a_i = ∫_i^{i+1} F(x) dx.

Each cell can be formed by splitting at square roots of prime powers divided by 8 or 4 under the radical, and integrating 1/x on each piece. Let A_n be expected W for the mirrored positive parts of the first n cell means minus expected W for their negative parts, A_0=0. Then A_n−A_{n−1}=a_n by TWO-13.

Here are explicit domain checks. In units log 54 let G(x)=CxF(x)/log 54. Since ψ(v)≤3v (Companion p.14), |G(x)|≤8x². For x≥1, j=floor(2x), the separate increasing terms in G change on [x,x+1] by at most their change between square-grid indices j and j+3. The weighted digit increment bound in the proof of Companion Lemma 2, p.14 applies separately to b(2l²) and 2b(l²), where b(v)=floor(ψ(v)/log 54), with cost ≤26l at step l. Restoring the floors costs ≤2 in total per term. Hence |G(x+1)−G(x)|≤26(3j+6)+2≤314x, using the maximum of the two increases. Dividing by 1024x and accounting for the changing denominator bounds |F(x+1)−F(x)| by 322/1024. Integration gives the required step bound, including the first cell since |F(x)|≤8x/1024. Taking either positive part is contractive.

For complex s initially Re s>1 define

    T(s)=Σ_{i≥1}(A_i−A_{i−1}) ∫_i^{i+1} x^(−s−1) dx.

This transform extends meromorphically to Re s>−1. Its only poles there are simple poles at s=2ρ−1 for every distinct nontrivial zero ρ of ordinary ζ. Their residues are

    −m_ρ (8^ρ−2·4^ρ)/(C ρ),

where m_ρ is multiplicity. Thus both position and multiplicity survive the binary measurements. No assumption on attainment of the supremum of real parts is used.

To see this, subtract ∫₁^∞ F(x)x^(−s−1) dx. In each cell the mean of a_i−F(x) vanishes, so subtract i^(−s−1) from the test weight. The oscillation of F is bounded uniformly by the same monotone increment estimates above. The cell error is O_K(i^(−Re s−2)) on each compact K, by differentiation. This gives a holomorphic remainder throughout Re s>−1. Using the integrated test weight is essential to this argument.

Put w=(s+1)/2. Substitution v=c x² for c=8,4 gives the continuous transform as

    (8^w−2·4^w)/(2 C w) · (−ζ′/ζ)(w)
      − [8^w ∫₁^8 ψ(v)v^(−w−1)dv − 2·4^w ∫₁^4 ψ(v)v^(−w−1)dv]/(2C).

Here the Euler product logarithmic derivative and partial integration enter for Re w>1. Use standard meromorphic continuation of ζ, its simple pole at one and its classical zero-free line Re w=1. The finite integrals are entire. The multiplier cancels the pole at one and is nonzero for 0<Re w<1, giving the stated residues after changing variables. In particular ordinary RH is equivalent to holomorphy of T in Re s>0 by functional symmetry. The holomorphy on that full half-plane is open. This is a recovery theorem and an equivalence, independent of the earlier tensor estimates.

## TWO-16 • One causal sign per cell retains every pole

The continuum of experiments in TWO-13 is unnecessary if the goal is the poles alone. Use second-order sigma-delta feedback, with a difference input and four delays. This construction discards finite detail deliberately. In fact the first 64 arithmetic signs agree with the zero source (TWO-17).

Set d_i=a_i−a_{i−1}, a_0=0, and v_j=0 for j≤0. Emit

    z_i=d_i+4v_{i−1}/3−v_{i−4}/3,
    q_i=sign(z_i) in {−1,1},    v_i=z_i−q_i.

Either sign at zero works. Even a decision using a real approximation within 1/128 of z_i works. Inductively |v_i|≤129/128 because |d_i|≤322/1024 and |z_i|≤322/1024+(5/3)(129/128)<2. A sign mismatch requires |z_i|≤1/128. Every decision can thus be made with finite precision by refining enclosures, recomputing prior states with the previously chosen signs fixed. No equality oracle is required.

Let L be backward shift with zero padding. Then

    d−q=(1−L)²(1+2L/3+L²/3)v.
    Q_i=Σ_{j≤i} q_j,     E_i=Σ_{j≤i}(a_j−Q_j)=(1+2L/3+L²/3)v_i.

In particular |E_i|≤258/128. Replace a_i by Q_i in T. The difference is holomorphic on Re s>−1 since summation by parts pairs bounded E_i with successive differences of ∫_i^{i+1} x^(−s−1) dx, of size O_K(i^(−Re s−2)). Thus the signed walk alone retains every pole and residue of TWO-15. Equivalently the simple Dirichlet series Σ q_i i^(−s) equals s times the walk transform on Re s>1 by telescoping, hence inherits the continuation, with residues multiplied by 2ρ−1. There is no nontrivial real zero (the alternating eta series is positive on the real interval (0,1)). Ordinary RH is equivalent to absence of poles in Re s>0 for this binary series. No zero data enters the encoder.

## TWO-17 • Arithmetic implementation and a finite collision

Run python3 -B binary.py. The calculator gives sieve_primes, TernaryBall and native_log. The cell integrator and feedback are additional operations. Each new prime power m=p^k strictly inside the c-cell contributes log p times log(c(i+1)²/m)/2 to the corresponding integral before normalization. Earlier mass contributes its value times log((i+1)/i). To reduce interval dependency use z_i=E_{i−1}+a_i−Q_{i−1}−(2v_{i−1}+v_{i−2})/3, from the identity in TWO-16. The demonstration asserts sufficient precision on each step and stops if refinement is needed. The general refinement procedure above is not automated here.

At scale 3^64 the widest arithmetic z interval had width 10624 times 3^(−64). The 64 arithmetic signs and zero-input control both equal eight repetitions of +--+-++-. The arithmetic cumulative discrepancy at 64 was enclosed in [0.001344608235,0.001344608236], while the zero control gave zero. The ramp a_i=i/4 ended at Q_64=16. See binary.txt. No engine control_outcome was returned for these local controls. The finite collision shows why the transform conclusion concerns the infinite record.

## TWO-18 • Compressing the meromorphic information again

For integer M=1,2,4,… use the log block M log 2≤u<2M log 2, x=exp u. Let Q(x)=Q_floor(x). The omitted initial interval [1,2) contributes an entire function. The block of the walk transform is ∫ Q(exp u) exp(−su) du. For any computable integer g(M) tending to infinity, nondecreasing, use J=M g(M), and store

    b_j=∫ Q(exp u) (u/(2M))^j du,     0≤j≤J,

rounded with error ≤2^(−J) by interval refinement. Each magnitude is at most M·2^(2M), so O(J) bits per value suffice. Decode the polynomial Σ b_j(−2Ms)^j/j! with the stored coefficients. On |s|≤R the rounding error is bounded by 2^(−J)exp(2MR), and the Taylor error by

    M·2^(2M) exp(2MR) (2MR)^(J+1)/(J+1)!.

Both are summable over these blocks for each fixed R, by the factorial lower bound (k/e)^k. The decoded series therefore differs from the walk transform by an entire function, first comparing on Re s>1 and then continuing. All poles and residues survive. The total output through completed blocks ending by N is O((log N)² g(ceil(log₂ N))²) bits. This measures storage after dense acquisition. These moments can be formed from integer Q_i and differences of powers of log endpoints. This construction is analytic and has not been benchmarked.

## TWO-27–28 • Practical finite arithmetic

The encoder can round once per input and retain a queue of O(log⁴ n) bits apart from the arithmetic source. A delay bound of 32 bitlength(n)² and dyadic rounding at 32+bitlength(n)² bits suffice. The total extra Dirichlet error is entire. The all-site equivalence persists. In short.py with short.txt the first 32767 updates gave final registers −1 and −7884. Every second-register value was negative, and 9/19 at N=19 remained the unique normalized maximum. See ENTIRE.md §§TWO-27–28.

## TWO-29–32 • Three ways to repair a sign word

For the signs x_j=q_{j+1} form S_t=Σ_{j≤t}x_j and T_t=Σ_{j≤t} S_j=J_{t+2}. Ask what it costs to enforce T_t<0 at every prefix. On +−+− the values 1,1,2,2 need two adjacent swaps, or one sign flip. The exact finite rule in TRANSPORT.md §TWO-29 allows simultaneous budgets for flips, maximum displacement and adjacent swaps. Flip the earliest available pluses, then match equal signs in order to the least possible plus-prefix counts under the displacement limit. If this word is safe, stop that matching procedure after exactly max(0,max_t floor(T_t/2)+1) swaps, using T after the flips. Otherwise no repair meets the budgets. Exhaustive comparisons are retained in repair.py, repair.txt, mixed.py and mixed.txt.

For the arithmetic word off RH the minimum maximum displacement is asymptotic to twice the minimum flips. Each has exponent α=Θ−1/2. Minimum adjacent swaps have exponent 1+α, and the minimum sum of pth powers of displacements has exponent 1+pα for every fixed p≥1. See TRANSPORT.md §§TWO-31–32 for the transfer from signed lcm increments, including the positive isolation argument needed for an unattained edge.

## TWO-33–37 • Where a sign violation would locate a zero

The arithmetic question becomes more specific after averaging the second register. Start R₀(n)=J_n and extend each row linearly between integers. R_{m+1}(n) is the nearest integer to 4/3 times the mean of that interpolant on [n/2,n], ties upward. This takes integer prefix sums only. If n≥4096·2^m and R_m(n)≥0, some ordinary zero β+iγ has

    β>1/2,     n^(β−1/2) (10/(3|γ|))^m > 3.

At positive depth this bounds the witness height. Conversely if RH fails, positive readings occur at every sufficiently large depth with log n=Rm+O(1) for some fixed integer R, so the inferred height stays bounded. The proof uses the completed-product mass and exact interpolation error in DETECTOR.md §§TWO-33–35. The earlier floor rule had a larger threshold and loses affine reproduction (§TWO-36). In linear.py and linear.txt all qualified entries through 65536 at depths 0–4 are negative. The finite experiment and controls appear in §TWO-37, detector.py and detector.txt.

## TWO-38–41 • What divisor inversion costs

Attempting to bound the register by bounding the log inputs individually encounters an exact difficulty. If log k has independent error at most k^(−b), b≥0, then the worst error in the weighted prime-power average P(N) is

    U_b(N)=Σ_{2≤k≤N} k^(−b−1/2) |M(N/k)| = N^(max(Θ−1/2,1/2−b)+o(1)),
    M(x)=Σ_{j≤x} μ(j)(1−j/x)/√j.

Even at b=1/2 the error grows at least logarithmically. A critical zero of multiplicity m forces growth at least (log N)^m. The causal filter in DIVISOR.md §TWO-39 extracts this lower bound without separation of zeros. In sensitivity.py and sensitivity.txt, direct summation and inversion agree to the enclosed precision, but 2734 coefficient intervals are strictly negative at N=16384. The sign bound therefore needs more than independent upper estimates on log rows. This led to the mean-square problem.

## TWO-42–45 • A mean-square converse for the Möbius function

Write M₀(x)=Σ_{n≤x}μ(n). The weak Mertens bound ∫₁^X M₀(x)² dx/x²=O(log X) is equivalent to the conjunction of ordinary RH, simplicity of all nontrivial zeros, and convergence of Σ_ρ |1/(ρζ′(ρ))|² over those zeros. Under these equivalent conditions the integral divided by log X tends exactly to that sum. A parallel result for the triangular inverse in TWO-38 uses its corresponding residues. Neither conjunction is established independently here.

The decisive estimate in MERTENS.md §TWO-43 uses only two neighboring zeros at a time. On an interval [a,b] between consecutive zeros of P(z)=ξ(1/2+iz), assuming RH and simplicity, the function |(x−a)(x−b)/P(x)| is log-convex. Its chord and the vertical product bound yield

    1/|P(x+iy)| ≤ Σ_{v=a,b} 1/(|P′(v)| |x+iy−v|).

An exponentially fine Gaussian smoothing on a finite logarithmic window absorbs the gamma factor while changing the normalized mean square by a vanishing amount. This gives convergence in mean square to the residue expansion with no additional condition on spacings. The full derivation and standard dependencies are in MERTENS.md §§TWO-42–44. Section TWO-45 translates the criterion into an aggregate cost of independent Euclidean log-row errors.

## TWO-46–52 • Every reciprocal power and the sparse-sequence converse

Even a bounded subsequence of the normalized weak Mertens energy suffices in TWO-42. More generally for positive integer k form μ^{*k}, the k-fold Dirichlet convolution of μ, and integrate the squared partial sum against dx/x² up to X. Divide by (log X)^(2k−1). The resulting quantity has a limit including possible +∞. It is finite exactly under RH, simplicity and finiteness of

    S_k=Σ_ρ 1/(|ρ|² |ζ′(ρ)|^(2k)),

and then equals S_k/[(2k−1)Γ(k)²]. For every k simultaneously this tests the subpower bound on reciprocal derivatives together with RH and simplicity. POWERS.md §§TWO-46–51 gives the proof, including the real-power extension with a correction for the pole at one. The real-power normalizer changes at r=1/2 to log log X. Below one half the condition is a boundary integral. This does not establish those spectral hypotheses independently.

The key to the sparse-sequence direction is that polynomially bounded truncated transforms cannot approximate an analytically continued singularity exponentially well on a surrounding circle. After excluding interior poles the same principle on a half-disk controls the boundary residue mass. SAMcalc's exact Dirichlet convolution and ternary enclosures supply the first four integer powers through X=32768 in powers.py and powers.txt (§TWO-52).

## TWO-53–57 • Removing the simplicity requirement

Differentiate the corrected inverse-power source at power zero. This gives a concrete arithmetic history

    D₁(u)=exp(−u/2)[Σ_{l≥1}u^l/(l l!)−Σ_{p^l≤exp u}1/l].

Ordinary RH alone is equivalent to finite total energy ∫₀^∞ D₁² du. On RH the value is twice the mean of log²|ζ(1/2+it)| with probability density 1/[2π(1/4+t²)]. Its finite integral through log 64 lies in [0.232264,0.239425] using tangent.py and tangent.txt. The uniform bound is open.

A second link appears at the half-power endpoint. On RH the coefficient S/π, S=Σ_ρ 1/(|ρ|²|ζ′(ρ)|), is simultaneously the critical half-power energy limit from TWO-46, the limiting value of A times the probability of |ζ|<1/A, and the limiting even log moment divided by (2k)!. All limits include +∞. TANGENT.md gives the derivation, the integer tangent cross-energy formula, the radius of its series and the finite calculation.

## TWO-58–61 • How many readings does it take to check the sign?

When each coordinate of an unknown sign word can be queried repeatedly with at most b false replies, both the terminal test and the simultaneous test of all negative second prefixes cost

    n + b n/√2 + O((b+1)√(n log n))

in the worst case, uniformly over the error budget. This is a result for arbitrary sign histories. It concerns information access after encoding. The upper bound comes from a general procedure that confirms a Boolean certificate in waves. If the largest minimum certificate has C bits, at most n+b(C+1) queries suffice. For nonconstant monotone functions the asymptotic price per fault is exactly C+1. See STRATEGY.md for the derivation and all assumptions.

At six sites and one fault, fixed sampling costs 18, the wave procedure 11, and SAMcalc's optimal adaptive strategy 10. The saved all-prefix policy register.json has 85 nodes. On the all-negative path it answers after four readings. The executable evidence is exploreprice.py, exploreprice.txt, certificate.py, certificate.txt and replay.txt. TWO-60a records the instances stopped by the 35,000-state limit.

## TWO-62–70 • Preserving multiplication can reverse error growth

At precision |e(k)|≤1/√k, allowing independent log errors makes the worst error in the prime-power average grow at least logarithmically. **Retaining the single relation e(2k)=e(k) keeps that error bounded.** Retaining e(pk)=e(k) for every prime p≤Y makes it vanish precisely when Y→∞, however slowly. Additive calibration e(pk)=e(p)+e(k) has the same vanishing criterion. At N=65536 the finite worst errors were about 5.83831 for independent rows, 0.67023 for doubling alone, 0.22873 at Y=40 and 0.14564 at Y=256.

COHERENCE.md derives the sharp constants for full and partial consistency at a fixed power cutoff. ROUGH.md treats the remaining range by comparing the signed rough-number kernel to a continuous Dickman kernel in integral norm, including one derivative. It uses the prime number theorem with classical remainder and the uniform rough-count estimate of de Bruijn. At any unbounded subpower cutoff the leading constant multiplying 1/log Y is exp(−γ_E)(C_{1/2}+4/3) in the notation of TWO-62. See coherence.py, coherence.txt, cohere_more.py and coherence_more.txt. The exact receiver still requires an arithmetic upper bound.

Approximate relations have two distinct thresholds. Write U for the independent error norm at b=1/2 and let 0≤η≤1. If |e(pm)−e(m)|≤η/√m the worst error tends to zero iff Y→∞ and ηU→0. With defects ≤η/√(pm) it instead requires and suffices that Y→∞, η→0 and ηU/√Y→0. TWO-69 gives the proof. TWO-69a records the preliminary constant comparison, which did not distinguish the two scales.

## How the missing mass returns (TWO-71–75)

[RESPONSE.md](RESPONSE.md) compares the signed rough Möbius sum W_Y to its continuous Dickman model. For either sign of their difference Δ, every fixed Lp norm of the positive part, 1≤p≤∞, is Y^(Θ−1+o(1)) even up to log³ Y. The local prime discrepancy on the first shell forces a lower bound. Zero total integral and a negligible far tail force the other sign too. With Θ<1, the local response g carries mass which returns spread over a length of order log Y. The total absolute error is ∥g∥₁+|∫g|+o(∥g∥₁). For 1/2<Θ<1 multiplying it by Y^(1−Θ)log Y detects whether a zero attains Θ.

For fixed 1<c<2 integrate Δ from cL+v to L³ with Y=exp(L+r), averaging r,v independently from 0 to 1. Eventual nonpositivity for all real L is equivalent to RH. The proof first obtains a strict zero-free gap by iterating an inequality between scales. The infinite upper endpoint gives the same criterion and reduces exactly to a weighted prime sum minus an integral. [shell.txt](shell.txt) gives six negative enclosures at c=3/2, L=3 through 8. The eventual sign remains open.

## A prime inequality on a factor of 3/2 (TWO-76–79)

For h=log(3/2), or any fixed h≥1, ordinary RH holds exactly when, for every X≥exp h,

    Σ_{X exp(−h)<p<X exp(h)} (log p)/√p · (h−|log(p/X)|)
      < 8(cosh(h/2)−1)√X.

Only primes enter. At X=3 and the narrower width only 3 contributes. The inequality fails at X=3 for every 0<h≤.36. The optimal width is unknown.

[TRIANGLE.md](TRIANGLE.md) gives the full argument. Under RH all even powers omitted from the sum contribute h²/2 in the limit. The maximum possible spectral error is the exact trace F(h) computed from data below exp h. Recurrence shows the limsup of the right minus left side equals h²/2+F(h). At log(3/2) the square contribution exceeds .08220097 and F≤.08169350. SAMcalc interval sweeps ([narrow.txt](narrow.txt)) cover the finite startup and the gap exceeds .000027 on RH. In reverse, the transform of the triangle is nonzero in the right half-plane so eventual nonnegativity rules out off-line zeros. Establishing this inequality directly for unbounded X remains open.

## Which zeros can a root see? (TWO-80–82)

[ROOTS.md](ROOTS.md) gives an arithmetic test for divisibility of zero multiplicities. At each prime power p^j place the coefficient (r)_j/j!, extend multiplicatively and sum with the kernel K_{−r} defined there. For 0<r<1 the resulting normalized g_r has total squared integral ≤(log(2π)−γ_E)^r exactly when every zero right of the critical line has multiplicity m with mr integral. An irrational exponent tests RH. For r=√(1/2) the integral through log 16 lies in [.832462,.956497] ([roots.txt](roots.txt)). The uniform bound is open.

The proof uses a general way to force both signs of an arithmetic signal. High derivatives of its Laplace transform measure it through a positive gamma density concentrated inside the last fixed fraction of the time interval. Move the center slightly toward the nearest nonreal singularity. The tilted moment becomes exponentially larger in absolute value than the real one. Both signs must contribute, even when the singularity is a branch point. This recovers the sharp exponential rate in each such window for all visible zeros, without assuming a largest real part exists.

## Count the intervals instead of estimating one energy (TWO-83–86)

Let r vary continuously from 0 to 1. Keep the exponents for which the arithmetic norm through T is at most C exp(cT), C>2, c≥0. If no zero lies strictly right of 1/2+c then eventually the whole interval survives. Otherwise the number of connected components eventually equals **one plus the greatest common divisor of the multiplicities of all zeros strictly right of that line**. For c=0 even connectedness at arbitrarily large times is equivalent to ordinary RH. Each surviving interval shrinks with exponent c−Θ+1/2 in the disconnected case.

The moving-exponent estimate of [ROOTS.md](ROOTS.md) forces all surviving exponents near the rational centers j/gcd. A rescaled Taylor expansion about each center gives a quadratic limiting profile and strict local convexity. For a solvable delay model with double zeros, [islands.py](islands.py) uses SAMcalc packed polynomial products and an exact sign-change count. At 4, 8, 12 and 16 delay steps the counts are 1, 1, 2 and 3. The three intervals shrink at the same exponential rate but have distinct polynomial factors. See [islands.txt](islands.txt) for exact finite evidence through 64 steps. The actual arithmetic count at arbitrarily large T remains open.

## A rational polynomial of logarithmic degree (TWO-87–90)

For N=2^m, [POLYNOMIAL.md](POLYNOMIAL.md) constructs E_m of degree at most 18m with rational coefficients of O(m²) bits. It requires only integer arithmetic. The single rational evaluation E_m(1/m) tends to 1 under RH and otherwise grows as N^(2Θ−1+o(1)). The eventual component count for E_m≤4 on [0,1] is one under RH and one plus the gcd of right-zero multiplicities otherwise.

The construction samples the inner sum at integer x, paying less than .654 in norm by an integrable derivative estimate. A rational logarithm grid and kernel truncation cost o(1) further, uniformly through two parameter derivatives. Binomial translation of moments avoids a quadratic sum over all pairs of integers. [rootpoly.py](rootpoly.py) and [rootpoly.txt](rootpoly.txt) certify E_m≤1.936101 on the entire interval for m=1,…,6 by exact Bernstein coefficients. The eventual arithmetic bound is open.

## Three readings locate a zero and recover its multiplicity (TWO-91–96a)

Put Z(w)=(w−1)ζ(w)/w, w=(2+z)/(1−z). Expand (Z(w)/Z(2))^r at z=0 for r=floor(√(2N²))/(2N). Multiply by ((1+z)/2)^a ((1+iz)/2)^b with a=floor(√N) and b=floor(N^.4). Read Y₀,Y₁,Y₂ at degrees N,N−1,N−2 of this same product. Ordinary RH is equivalent to |Y₀|<3 at every N≥8 or even at arbitrarily large N. Off RH the magnitude grows exponentially and

    Y₁/Y₀ → α,       N²(Y₂Y₀/Y₁²−1) → 1+m/√2.

Here α is the nearest disk zero, ties resolved by largest real part then smallest imaginary part, and m is its multiplicity. A contour along cuts from the nearest zeros turns the last reading into a centered second moment. [THREE_READINGS.md](THREE_READINGS.md) yields the limits and gives a rational implementation with polynomial bit complexity in N. [fasttie.txt](fasttie.txt) shows finite ordinary readings and a tied model. The first filter ([receiver.txt](receiver.txt)) left severe cancellation in the multiplicity estimate at order 4096. Changing the secondary exponent from .25 to .4 brought the tied model's statistic to 3.137719−.039497i against its own target 3.1.

For several analytic functions at once, let M contain their orders at every interior zero, zeros for missing entries. For exponents r in a nonnegative box, the bounded-energy region of their product of powers eventually contracts onto exactly the set Mr integral under the hypotheses of [LATTICE.md](LATTICE.md). For instance the rows (2,1),(1,2) give three solutions modulo the integer lattice even though each function individually has gcd one. Disjoint spiral cuts and a finite Vandermonde matrix separate tied locations. These results give arithmetic and analytic tests. The unbounded-order bound for ordinary ζ is open.

## A rational matrix reads all right-hand zeros (TWO-97–103)

Put the Taylor coefficients of Z((2+z)/(1−z)) into the first column of a lower triangular Toeplitz matrix T of size N. Set λ=2^(ceil(log₂ N)^3). For each ordinary zero ρ right of the line write α=(ρ−2)/(ρ+1), including multiplicities. The first diagonal entry of (I+λ T T*)^(−1) is

    1−∏ |α|² + O((log N)^(5/2)/√N).

This holds unconditionally, including with the rational input of TWO-95. The limit vanishes exactly under RH. The other entries in the first column recover the analytic Blaschke product with those zeros. In [PROJECTION.md](PROJECTION.md) the proof controls the tail of finite Blaschke products without minimum spacing, using only the classical local zero count for that estimate. The sorted positive parts of −log singular value minus (log λ)/2, divided by N, approximate the entire list of −log|α| with the same error rate in total absolute difference.

Taking λ=exp(2cN)N^(2a) instead, c>0 and nonintegral a, selects zeros with −log|α|>c. At equality a zero of multiplicity m keeps exactly the number of integers 0≤j<m with m−1−2j>a. This follows by expanding the poles of the inverse series into finite matrices whose successive sizes differ by factors N². Determinant ratios alone give the scalar. [triple.txt](triple.txt) shows the predicted changes for a triple-zero model.

The SLC solve TWO_PROJECT_1 ([full return](project_return.json)) and standalone [projection.txt](projection.txt) at N=8 agree to trillionth intervals on the first two coordinates. A redirection collided with the submission wrapper's local file. [recover_project.py](recover_project.py) reconstructs it from the input and actual return and checks payload equality and the surviving suffix. The binding key order was restored after the first comparison failed. The model 1−4z gives a reading around 1.25·10^(−10) at N=24 despite a limiting value of 15/16. For ordinary ζ the missing step is a bound that forces vanishing in the limit.

## The original marked positions can all be lost (TWO-104–106)

Mark each change in the lcm. Move the hits of each length-60 block to previously empty positions in that block. This is always possible and leaves no shared hit. Yet the cumulative count changes by at most 30. [HIT.md](HIT.md) shows that the full projection survives any O(√X) prefix count discrepancies. Use (w−1)/w times the exponential of the received Dirichlet series. The earlier alternative TWO-104a used bounded residual feedback on (Λ(n)−1)/log n. The log correction is analytic on the right and has controlled radial growth. With λ=2^(ceil√N ceil log₂ N), the scalar and ordered losses have error O(N^(−1/4) log^(3/2) N). A centered feedback version works too. One bit per square block suffices, improved to O(√X/log X) total bits by longer blocks. [hitmatrix.txt](hitmatrix.txt) includes swaps and a one-position shift changing 3901 sites through 16384.

## The cost of keeping a frequency band (TWO-107–109)

For arbitrary binary words through X and fixed 0<σ<1, approximate Σ x_n n^(−σ−it) on |t|≤H to any fixed positive absolute tolerance. If H→∞ but log H=o(log X), the minimum worst-case number of bits is asymptotic to

    (1−σ) H log² X / (2π log 2).

[CAPACITY.md](CAPACITY.md) obtains this cost by packing independent occupancies on geometric intervals and matching them with local Fourier sampling. To preserve every fixed band at once with bounded error, the bit count divided by log² X must diverge. Any nondecreasing divergent overhead suffices. Chebyshev moments on successively longer log intervals preserve the transform up to a holomorphic error in Re w>0. The earlier dyadic method TWO-108a takes O(log³ X) bits with explicit vertical growth control. In [moments.txt](moments.txt) the 6565 lcm hits from 256 through 65535 give 33 integers. Their decoded block differs from the direct sum at w=1/2 by about .0063994. The lower bound concerns uniform recovery for arbitrary inputs. It does not impose a minimum cost on recovering only the zeta zeros.

## What a fixed frequency band costs (TWO-110–117)

For fixed 0<σ<1 put a=1−σ. For arbitrary words through X, require uniform error ε X^b on |t|≤H with ε,H>0 fixed and 0≤b<a. [BAND.md](BAND.md) obtains two sharp leading prices. Let I be the minimum average of log(sqrt(u²+4a²)/|u|) when u is the difference of two independent draws from one probability on the band. The least worst-case bit count is asymptotic to (a−b)²log² X/(2I log 2). The minimum real dimension of a common linear approximation is asymptotic to (a−b)log X/I.

The Cauchy kernel on the band has eigenvalues exp(−2In+o(n)) from its determinant products. Greedy selection of real sine and cosine vectors obtains the square-root rate. A polynomial projection in log time and rounding of cumulative mass transfer lower bounds from a Hilbert ball to actual binary words. The large-band limit I∼πa/H agrees with the growing-band law. At a=.5, H=1 repeated redistribution by a Poisson kernel gives I in [.962654398034667,.962654398034668] ([band.txt](band.txt)). The first 24 greedy choices on a finite grid are certified in [bandgreedy.txt](bandgreedy.txt).

## Order the probes once (TWO-118–121)

[PROBES.md](PROBES.md) gives an interpolation theorem for any nested sequence of continuous real function spaces of dimensions 1 through m. One ordered list of evaluation points gives sup interpolation norm ≤m³ simultaneously at every prefix. Squared minors define probability laws on row sets, and exterior contraction permits coupling these sets by inclusion. This controls conditioning at every stage. [flag.txt](flag.txt) and [flags_more.txt](flags_more.txt) give finite optimized examples.

For the band problem, fixed independent encoders now send low bits of rounded readings. Earlier answers predict the next sample well enough to identify its representative. This meets both leading prices. A separate finite experiment on eight variable bits at powers of four gives 246 distinct rounded targets at six-bit fractional precision. Sending each coordinate by its range costs 46 bits, the first residue method 31, and the centered version 27. The best centered fixed subset costs 18. SAMcalc adaptive planning lowers this to 16. Both saved strategies replay on every input ([residue.txt](residue.txt), [centered.txt](centered.txt)).

## A shared quarter-turn experiment (TWO-122–130)

Both local rules can read one arithmetic signal. Start from the base-54 digit difference of FOUR-116, h_n=b_n−2b_{floor(n/2)}. Sum it twice to T_n, put v_k=T_{k²}/k⁴ and w_k=v_{k+1}−v_k. Output the spin x_k=(−1)^floor(k/2+3/4+w_k). This is an alternating-axis observation as in THREE's phase construction. Three equal signs give −1, an isolated sign gives +1, and unequal endpoints give zero. These are exactly the native W8 commands minus one using the pair tile in the ONE handoff. Inverting alternate sites negates the count. The convention here is W−1, the negative of the saving 1−W in [ONE-163–164](../ONE/QUARTER.md). In the latter convention take φ_j=−π(1/4+w_j) for the same spins, with the matching tie choice. See [THREE-95](../THREE/words.md) for the separate isolated-bit receiver. The common construction gives an analytic relation between the sources, while their original bit streams are distinct.

The cumulative signed count D_k equals 2w_k+O(1) by an integer lift. With L=log 54 and P(s)=1−2^(1−s),

    (L/2)(s+1)(s+2) Σ D_k k^(−2s) = P′(s)−P(s)η′(s)/η(s) + analytic error

in Re s>1/2, by continuation from Re s>1. Thus the count recovers every right zero and its order. [QUARTER.md](QUARTER.md) yields the transfer, using [FOUR-116](../FOUR/BITS.md) for the bound |w_k|≤5/27 on RH. That bound freezes the exact quarter cycle. Off RH both signs of cumulative deviation have peak exponent 2Θ−1. Hysteresis gives the same exponent for both unsigned defect counts separately. Two filtered readings recover the nearest right pole and multiplicity if present. The required arithmetic proof of perpetual quarter cycling remains open.

Parity majority repair preserves the right divisor for fewer than 1/4 changed symbols in upper Banach density. The RH decision alone tolerates fewer than 1/2 by comparison with the known cycle. [quarter.txt](quarter.txt) includes all eight W8 commands and a 20% corruption test. A second controller replaces phase rounding by unit-step tracking with bounded cumulative error. It uses one spin per square and the same signed triples to retain all nontrivial zeros, including critical ones. The proof gives a sharp invariant-region theorem for bounded input steps, with [lift.txt](lift.txt) testing four bounds and their failures after a .01 reduction.

## The same information can have very different error costs (TWO-131–134)

An offset tending to zero improves the spin reconstruction threshold from 1/4 to **every upper Banach error density below 1/2**. In blocks of length about twice log₂ j, both parities scan an interval of width about 1/(10 log₂ j). Two candidate phases close to antipodal predict too many opposite symbols to explain the same received block. Successive phase estimates therefore cannot wind past each other. Tracking any admissible path on the longest feasible suffix retrieves the slope up to bounded error. The RH quarter cycle remains exact before transmission.

The W8 commands plus the initial pair contain the same noiseless information. But all exceptional commands together now have upper Banach density zero. Erasing precisely those sites destroys the distinction. This difference between symbol and command corruption is derived in [ANTIPODE.md](ANTIPODE.md). In a separate finite test with 1,568,098 flips among 3,200,200 symbols, every surviving path stayed within 3987/4000 of the true phase ([antipode.txt](antipode.txt)). Applying the same decoder at every integer to T_j/j² retains every nontrivial zero and multiplicity under the half-density budget. This second mode carries critical-line information and has no frozen-cycle assertion.

## TWO-143–147 • Recovery even if whole intervals are wrong

When two spectral models share their leading modes, a smaller term can be hard to identify. Add a known rotation 2√2 k before reading the parity of the integer part of A_k, with output zero whenever |A_k|<1/4. Any two different right-hand spectra in the class of ROTATION.md TWO-143 now disagree on **exactly half the sites in the limit**, even if they differ in only one lower mode. The resulting record determines every zero to the right of the line with multiplicity after any substitutions of upper natural density <1/4. This budget allows entire long intervals of mistakes. At 1/4 splitting the disagreement set gives ambiguity for the model class. TWO-144 treats erasures and lists. TWO-145 supplies a finite search converging in the sense of test functions, using the classical zero-free region and the uniform [Ingham density bound](https://arxiv.org/abs/2507.15184). Its general running time may be very large.

A synthetic oscillation and its triple differ 2717 times among 8192 measured sites without rotation and 4097 with rotation. Five chosen sites distinguish four models under one substitution. See rotate.py, rotate.txt and rotate.json for all 24 replays in TWO-146. For M candidates and b lies, with unpriced waiting time, the query count is within O(b+1) of the sphere bound by a weighted split and list cleanup in TWO-147.

## TWO-148–152 • A strategy can be located on a binary record

Can an observation strategy designed in the calculator be performed just by choosing dates to read one bit? In UNIVERSAL.md a public schedule takes one rounded geometric average per block and reports polynomial tests of its digits. The arithmetic output is **identically zero on RH and normal in base two off RH**. Normality comes from the measurement schedule once the arithmetic separates labels. The stronger fact is joint normality on every finite list of distinct nonempty right spectra. Any finite binary table of questions about the candidates then appears at arbitrarily late consecutive positions, up to flipping the labels of individual questions if an empty right spectrum is included. Even repeated questions can be read at fresh sites. TWO-149 gives the exact density threshold for every list size. TWO-150 transfers the full binary strategy cost with waiting unpriced.

In universal.py the 3.4 planner selects one-error questions among four synthetic phases. Interpolation locates all seven nonconstant binary cuts up to complement at five sets of consecutive sites. universal.json, universal_sites.json and universal.txt retain the strategy, coordinates and 24 successful replays, with optimal worst cost five. The first attempt overwrote three interpolation coefficients and failed a table check. TWO-152 retains this fault and TWO-151 corrects it. The model labels at 2^1024 are exact and use no lcm of that size.

## Handoff clarifications and unfinished routes

The following notes connect interim proposals to the retained results. Line numbers refer to outbox.jsonl.

* **TWO-10a.** Line 10 proposed a finer limit at k near u n^(1−I) edits for 0<I<1. TWO-10 determines the exponent. The proposed integrated quantile and its inversion from terminal price curves remain open.
* **TWO-13a.** Lines 11–12 used a continuous gain and then the positive dyadic intervals [h,2h]. Their union starts at one, losing the bottom layer unless it is charged separately. TWO-13 shifts all thresholds by one and recovers the full height without that extra readout.
* **TWO-21a.** The factor-of-two and prime-doubling variants in lines 21–22 are in ENTIRE.md under “Two intermediate forms”. The shift by one in the direct log increment makes the residues uniform. TWO-25 corrects the sign of the centering in line 25.
* **TWO-29a.** The initial swap formula in line 32 addressed a weak sign constraint. For strict negativity replace ceil(T_t/2) by floor(T_t/2)+1, with the maximum clipped at zero. The feasibility test and exact construction are in TRANSPORT.md. A separate assertion about nested repairs across prefix lengths is unnecessary and was not used.
* **TWO-33a and TWO-35a.** The earlier continuous threshold 5/2 of line 38 is superseded by 3 in DETECTOR.md. The issue in line 41 was aliasing when only one point in each dyadic scale is retained. The proof in TWO-35 allows a bounded interval of phases. It does not require a single predetermined phase to catch every maximum.
* **TWO-44a.** Line 44 proposed a ratio of completed functions as an alternative to frequency truncation. TWO-44 uses Gaussian truncation. The result in MERTENS.md concerns its two specified weights. The more general formulation of line 45 was a proposal.
* **TWO-74a.** Line 75 considered using just one averaged cutoff for general broad intervals. TWO-74 gives the precise two-endpoint result and the variant with one infinite endpoint. The wider one-average conjecture remains open.

The live service was used for the two keys in TWO-4 and TWO-101. Neither was a declared control. The output capture issue in TWO-101a affected a local copy of the task wrapper. The retained full return supplies the actual operands. All other controls in this report are local, with no engine control_outcome.

**TWO-4a.** The runner's compact display of TWO_PACK_1 had explanatory text after its JSON object. Its full display stopped at 12,000 characters. native_short.txt and native_full_display.txt preserve those views. native_return.json contains the complete engine return copied from the receipt path printed by the runner. Comparing only outer keys initially missed the suppression of request and implementation under returned.result. After accounting for these two fields and the outer native_payload and portable_bundle, all displayed fields agree. Use the complete receipt for machine reading.
