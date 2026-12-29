# When does an arithmetic stream contain every balanced word?

**Keywords** — ordinary RH, SAM arithmetic, binary language, balance, Farey fractions, rational capture, critical multiplicity, zero supremum.

A word is balanced if two equally long pieces never differ by more than one in their counts of ones. For example 0010 is balanced, while 0011 contains 00 and 11. A single binary arithmetic stream has a sharp alternative. **If RH fails, every finite balanced word recurs. If RH holds, even 000 and 111 are absent.** In both cases every fixed unbalanced word eventually disappears. The stream also reads the supremum of zero real parts by counting changes of triple type.

The starting question was how few observations of an arithmetic history can retain information about the zeros. A difficulty appeared at rational slopes. A tiny change across one of them can create a word that a constant slope would forbid. Rounding the slope to a nearby simple fraction keeps it at that fraction long enough to exclude these extra words. The resulting recurrence test is an equivalence. **Independent unconditional RH closure remains open.** The precise remaining bound is stated below.

Four useful routes through the results are listed here.

| Question | Result and evidence |
|---|---|
| What is the shortest arithmetic target? | FOUR-68–74, one normalized integer sum with a record at 21. See RECORDS.md and scan_records.json. |
| What survives a binary observation? | FOUR-116–126 and FOUR-154–174, phase recovery, octahedral actions and gap timing. See BITS.md, PHASE.md, EDGE.md and PAIRCLOCK.md. |
| What does a finite frequency estimate predict? | FOUR-38–44, a withheld arithmetic suffix after 8,388,608 readings. See ACQUISITION.md, DYADIC.md and forecast.json. |
| What can local frequencies miss? | FOUR-191–208, exact rotation areas and complete messages with the same local laws. See MIXTURE.md, PEAKS.md, CYCLE.md and EPOCHS.md. |

The standalone calculator supplies arithmetic and strategy operations. The dense ordered digit source, pulse clocks and word geometry are compositions and additional instruments. The record approach uses the classical integrated explicit formula, the completed zeta product and Landau's theorem. The binary language also uses quantitative prime number estimates. The decisive implications in these routes use no earlier tensor inequality. GUIDE.md gives runnable inputs, CAPABILITIES.md separates the operations, and RESULTS_INDEX.md maps the findings and controls to retained evidence. Result numbers identify this run, with no historical priority claim.

### FOUR-185–190 · Recipe

Let b_i be the base-54 digit count minus one of lcm(1,...,i), b₀=0. Set S_n=Σ_{i≤n}(b_i−2b_{floor(i/2)}), T_n=Σ_{i≤n}S_i, v_k=T_{k²}/k⁴ and w_k=v_{k+1}−v_k. At each k round the distance from (1+w_k)/2 to the nearest even integer to the closest rational of denominator at most D_k=2+128·bit_length(k). Accumulate these rounded numbers from zero. Emit the change of the floor of the total, always zero or one. Ties favor smaller denominators then smaller values.

The rounding serves a mathematical purpose. Each fixed reduced p/q eventually captures a neighborhood of radius 1/(2qD_k), by separation of rational numbers. The classical quantitative prime number theorem makes w vary by less than any inverse power of log k per step. Thus a fixed window cannot have rounded slopes on both strict sides of p/q sufficiently late. But two pieces of length q whose counts differ by two require just such a straddle, by the floor rule. This argument covers window lengths up to D_k. A larger polylogarithmic budget extends it to any specified power of log k.

On RH the absolute step record is 5/27 by FOUR-116. The rounded slopes stay between 1/3 and 2/3, excluding both constant triples. Twice the number of ones through J minus J equals v_{J+1}+O(J/log J). The logarithmic spectrum of these signed sums retains every critical multiplicity even after o(J) changed bits. The recurrent words are exactly the mechanical words with slopes in the closed range [l,h] of the arithmetic trace (1+Σ 2ρ c_ρ exp(2iγt))/2, where c_ρ=−m_ρ(1−2^(1−ρ))/(log(54)ρ(1+ρ)(2+ρ)). Mechanical means the cumulative counts P_i equal floor(i a+θ) for a single slope a and initial phase 0≤θ<1. Each recurrent word has positive lower density.

Off RH let p=2Θ−1>0 with Θ the supremum of the real parts of nontrivial zeros. The maximum absolute step through K is K^(p+o(1)) by FOUR-117. Moving to this extreme forces that many sweeps of the folding operation. In the middle third of the excursion each fixed interior band takes at least K^(1−p−o(1)) steps to cross, with lengths tending to infinity. Every balanced word admits an open interval of slopes, and a nearby irrational rotation forces the word from any phase in bounded time. Each balanced word therefore has K^(1−o(1)) starts. Any power saving for one such word along an unbounded sequence would establish RH. This independent arithmetic bound remains open.

List just the occurrences of 000 and 111 in order. One plus the number of changes between these two types through K is K^(2Θ−1+o(1)). Each change consumes a fixed variation of the folded slope, and the sweeps force changes. The number of length n recurrent words is asymptotic to (h−l)n³/π² on RH and n³/π² off RH by rational phase cuts. BALANCE.md gives the arguments including the finite balance criterion.

The first grid, with multiplier 1 instead of 128, erased all visible differences from the zero-input alternating stream through 2895 bits. The finer grid gave 30 triples other than 010 and 101 and no constant triples. Gain 100 gave 39 switches. Exhaustion through length ten found 136 balanced words at length ten, agreeing with the cell formula. See balance.py, balance_initial.json, balance.json and balance.txt.

### Proof of the opening result from the arithmetic

This section collects the argument of FOUR-68, FOUR-116–117, FOUR-157 and FOUR-185–189 so the dependencies can be read together. It establishes the alternatives in the opening result. The outstanding implication is the unconditional exclusion of the second alternative by an arithmetic estimate.

**1. The ordinary arithmetic input.** Put L=log 54 and ψ(x)=Σ_{p^a≤x}log p, summing over prime powers with a≥1. Unique factorization gives b_i=floor(ψ(i)/L). Let d(t)=b_{floor t}−2b_{floor(t/2)}, U(t)=ψ(t)−2ψ(t/2), V(x)=∫₀ˣU(t)dt and

    R(x)=x^(−2)∫₀ˣ (x−t)d(t)dt.

Replacing d by U/L costs at most two pointwise, hence at most one in R. At positive integers n, integrating the constant cells gives

    T_n/n²=R(n)+(3 S_n−d(n))/(2n²).

Write ρ=β+iγ for the distinct nontrivial zeros of ordinary ζ, of multiplicities m_ρ. The classical von Mangoldt explicit formula integrated once gives

    ∫₀ˣ ψ(t)dt=x²/2−Σ_ρ m_ρ x^(1+ρ)/(ρ(1+ρ))−x log(2π)+E(x).

For x≥1 integrate from 1. The elementary terms in the remainder are bounded by 1/2+log(2π)+Σ m_ρ/|ρ(1+ρ)|+log 2, using the integral of −log(1−t^−2)/2 from 1 to infinity. Ordinary zero counting gives absolute summability. On RH the completed-product trace Σ m_ρ/|ρ|²=2+γ_E−log(4π)<.05 gives |E|≤4. Below one use the vanishing left side for the same bound. Thus, subtracting four copies at x/2,

    V(x)=−Σ_ρ m_ρ(1−2^(1−ρ)) x^(1+ρ)/(ρ(1+ρ)) + x log(2π)+O(1),

where the residual is at most 20 on RH. A further integration gives, unconditionally,

    R(x)=Σ_ρ c_ρ x^ρ+O(1),   c_ρ=−m_ρ(1−2^(1−ρ))/(Lρ(1+ρ)(2+ρ)).

The sum of (1+|ρ|)|c_ρ| is finite. Every coefficient is nonzero, since β<1. This is the specific arithmetic transfer used here.

**2. Why the RH side gives a hard bound.** At integers n≥2 the last cell contributes d(n), of modulus ≤n log n/L by the factorial bound. Hence on RH

    |S_n|/n^(3/2) ≤ .031+(5+log n/L)/√n.

The zero contribution uses .05(1+√2)/L<.031. The integrated digit error costs at most 2n and the elementary terms at most 3n. The bound decreases beyond 4096 and is below .143 there. For the finite part, the exact recurrence in twentyone.py starts with lcm value one and next boundary 54, replaces the value by its lcm with i and multiplies the boundary by 54 while the value reaches it, counting each such multiplication. Compute d(i) from these cumulative counts and add to S. At i=1 through 4096 the integer comparison 343 S_i²≤12i³ has equality just at 21, with S₂₁=18. Thus |S_n|≤√(12/343)n^(3/2) for every n on RH.

Differentiate the integral directly:

    R′(x)=x^(−2)∫₀ˣ(2t/x−1)d(t)dt.

The digit error in this derivative is at most 1/x. The exact logarithmic term is (V(x)−2∫₀ˣV(t)dt/x)/(Lx²). The linear term cancels, the zero coefficients in V gain factors ρ/(ρ+2) of modulus below one, and the residual costs at most 60/(Lx²). Hence |R′(x)|≤.031/√x+1/x+60/(Lx²). Integrating from k² to (k+1)² and including both endpoint discrepancies gives

    |w_k|≤.062+2.564/k+60/(Lk²)+2 log k/(Lk²)    (k≥2).

This is below 1/11 for k≥128. The finite comparison in bitsquare.py orders the exact rational differences T_{(k+1)²}/(k+1)⁴−T_{k²}/k⁴. Through k=127 the two largest magnitudes occur at 2 and 4, with positive values 5/27 and 18587/160000. All others are below 1/11. The finite bounds can be reproduced using the same integer lcm recurrence through 128² with a second running sum. The saved calculation used the dense prime-power generator in rebuild.py, which bounds the normalized integer mantissa by rounding down and up after each division by 54 and checks that the resulting bounds decide every digit. The full finite runs and comparisons are retained in twentyone.json, bitsquare.json and rebuild.txt.

**3. Why a zero off the line forces large changes.** The standard truncated explicit formula gives d(t)=O(t^Θ log²(2t)) at large t and the classical quantitative prime number theorem gives O_A(t/log^A t) for every fixed A>0. Differentiating the preceding integral almost everywhere gives R″(x)=O(x^(Θ−2)log²(2x)), with R′ locally absolutely continuous away from zero. By the chain rule, the second derivative of R(u²) and the integer endpoint error in v_k are O(k^(2Θ−2)log²(2k)) on a unit neighborhood of k. Both are also O_A(log^(−A)k), using the second bound for d and splitting integrals at √x. This gives the claimed slow variation of w and the upper growth bound |w_k|≪k^(2Θ−1)log²(2k).

For completeness a positive averaging argument supplies the matching lower growth without requiring a rightmost zero. On integer sequences let C denote exact prefix averaging. At integer X the cost of replacing C(n^ρ) by X^ρ/(1+ρ) is O(1+|ρ|) uniformly, by integrating the absolute derivative over each cell and dividing by X. The errors contract in supremum norm and the coefficients are summable with this weight. For m≥1 we obtain

    (C^m R)_X=Σ_ρ c_ρ X^ρ(1+ρ)^(−m)+O(m+1).

Fix 0<u<Θ. Choose a small positive b for which the maximum of β−b log|1+ρ| exceeds u and is attained by a unique upper-half-plane zero. Indeed a single fixed zero can witness the strict bound, only finitely many lines compete near any positive b, and two distinct upper zeros cannot define identical lines. At m=floor(b log X) there is a fixed power gap below the leading conjugate pair. To bound the infinite tail despite the floor, first discard |1+ρ| above a fixed large constant using m≥(b/2)log X and absolute summability. The leading term rotates by −arg(1+ρ) at each additional depth with a fixed positive attenuation. The angle has magnitude in (0,π/2). Finitely many successive rotations covering a full turn with that mesh include projections of both signs bounded away from zero. Thus at a bounded additional depth, for either prescribed sign, a mean has that sign and modulus ≥X^u for all sufficiently large X. By positivity of the averaging weights an actual R(n), n≤X, does as well.

Let u approach Θ. The two signed maxima of R(n) have exponent Θ, and maximizing sites have size X^(1−o(1)) by the upper bound. Moving such a site to a neighboring square costs O(n^(Θ−1/2)log²(2n)), negligible at that order. Taking X=floor(K²/3) and using the endpoint correction yields both signed maxima of v through K of order K^(2Θ+o(1)) in exponent notation. Telescoping from v₁=0 forces the corresponding signed maxima of w through K to have exponent 2Θ−1. Also any bound |S_n|≪n^(3/2) would imply |v_k|≪k and hence Θ≤1/2. The zeta functional equation makes Θ=1/2 equivalent to ordinary RH. This gives the reverse direction for the squared record bound as well.

**4. Turning the sweep into words.** A finite binary word is realized by some slope 0<a<1 if and only if all its pieces of length p and count m admit the same strict inequalities (m−1)/p<a<(m+1)/p. Indeed these say the range of P_i−ia is less than one, so a common initial phase exists. To see that balance suffices, compare the lower bound for (p,m) to the upper bound for (q,h). Equal lengths follow from balance. For p>q remove the first q letters from the first piece. They contain at most h+1 ones. Apply induction on p+q to the remainder and add back this bound. For q>p remove p letters from the second piece, containing at least m−1 ones, and apply the same induction. Thus all lower bounds are strictly below all upper bounds. The converse follows by comparing equal lengths.

When Θ>1/2 put p=2Θ−1. The path to a maximum magnitude M through K crosses order M disjoint fixed-width bands in the middle third of the excursion which fold into any chosen open interior slope interval. This uses the periodic triangular fold. Every such crossing lies at indices K^(1−o(1)), by the maximum growth just derived. The step bound O(k^(p−1)log²(2k)) and its o(1) refinement imply crossing lengths at least K^(1−p−o(1)) tending to infinity. For disjoint passages take the last entrance before first crossing each far edge. The rounding error tends to zero. For an irrational slope strictly realizing a word, choose an open interval of starting phases separated from all its boundaries. By density of irrational rotations and compactness, some bounded number of steps reaches this interval from any phase. Shrink the interval first so that small changes in the step values preserve the word. Thus every sufficiently long fixed block whose slopes are sufficiently close to this slope contains the word. Subdividing the passages gives K^(1−o(1)) starts. Taking alternating bands near slopes zero and one similarly forces order M changes of constant triple type. Conversely a 000 needs some rounded slope below 1/3 and a 111 some slope above 2/3. Every late switch costs a fixed variation of w, bounded in total by summing the step bound. This completes the exponent argument.

# A quarter-turn test that keeps every zero readable

**Keywords** — Riemann hypothesis, SAM arithmetic, W8 edge action, paired feedback, arithmetic information, silent even starts, nonperiodic odd starts.

If every bit is forced to be the opposite of the bit two places back, the whole stream is periodic. How can that pattern still carry the fine structure of the zeros? **Require the quarter turn only at even starting positions.** The remaining observations can retain every nontrivial zero, including critical-line zeros and their multiplicities. On RH the even-start readings are constant and both values occur with positive lower density on the odd starts. Those odd readings cannot become periodic.

### FOUR-161–166 · Construction and result

Let b_i be the base-54 digit count minus one of lcm(1,...,i), b₀=0. Set S_n=Σ_{i≤n}(b_i−2b_{floor(i/2)}), T_n=Σ_{i≤n}S_i and v_k=T_{k²}/k⁴. Start q₀=0. At block j≥1 take

    E=v_{2j−1}−Σ_{i=1}^{2j−2}q_i,   σ=+1 if E≥0 and −1 otherwise,
    R=v_{2j+1}−v_{2j−1}−2q_{2j−2}.

Append two successive increments to q. Use (σ,σ) if σR>1/2, (−σ,−σ) if σR<−7/2, and (σ,−σ) otherwise. Form x_i=(−1)^((i+q_i)/2). Record just the Z-axis twice-action of the four-turn edge circuit below. The first signs are +,−. The first four readings on the arithmetic record are 12,8,12,8.

**Ordinary RH is equivalent to all even starts reading 12.** Even eventual periodicity of that subsequence suffices. On RH the square-sample slopes have modulus at most 5/27, so every pair cancels. Off RH, each orientation of even-start defects occurs J^(1−o(1)) times through J pairs. The slope traverses many bands where holding the even state fixed would make the accumulated error drift by at least half a unit per block. The feedback keeps that error bounded. Other bands force arbitrarily long runs of 12. A power saving for the even defect count along an unbounded sequence would establish RH independently. That bound remains open.

Unconditionally, from the unsigned actions recover x_{i+2}=(10−Z_i)x_i/2 and q_i=q_{i−1}−x_{i−1}x_i. The partial sums of q through 2j differ from v_{2j+1} by O(1). Interpolate those sums linearly at odd nodes and evaluate at √x. The resulting Mellin transform has, throughout the critical strip, precisely the zero poles with residues −m_ρ(1−2^(1−ρ))/(log(54)ρ(ρ+1)(ρ+2)). Thus a single bit per triple retains the full nontrivial divisor. This is an infinite-record identity.

See PAIRCLOCK.md for the full stability, counting and nonperiodicity arguments. pairclock.py on the SAMcalc input produced 2893 bits in pairclock.bin. There were no even defects and 1431 odd defects among 1446 odd starts. Tripling the source gave one even defect of each orientation. An early synthetic test exposed the cost of rounding a square root before multiplying. The controls are in pairclock.json.

# The two forbidden triples share an octahedral clock

**Keywords** — Riemann hypothesis, SAM arithmetic, W8 octahedron, quarter turn, endpoint difference, alternating inversion, ordered defects, zero multiplicities.

Two one-bit tests initially seemed to look for opposite events. One excluded three equal bits, the other excluded an isolated bit. **A single octahedral measurement can detect both, and its ordered unsigned defect positions carry all zeta zeros to the right of the critical line, with multiplicity.** Here is the small example. The repeating signs +,−,−,+ give a quarter turn at each step. For a triple (+,−,−) the edge midpoint is (−1,−1,0). For (−,−,+) it is (1,−1,0), the positive Z quarter turn of the first.

### FOUR-154–155 · The operator's bridge

The operator note at elapsed 6629–6630 seconds asked about endpoint difference and alternating inversion for FOUR-119 and THREE-95. Read the sign of the real coordinate of (−i)^j exp(iφ_j). At a tie use (−1)^floor(1/2+j/2−φ_j/π). Conjugating the input phasor, including the side of approach at a tie, implements alternating sign inversion. This exchanges the flat and isolated families on all overlapping triples. The product of the endpoints is unchanged. Avoiding both families forces x_{j+2}=−x_j, leaving only four possible initial phases. When phase advances have modulus below π/2, an increasing residual phase permits only flat defects, a decreasing phase only isolated defects. In FOUR-119 the residual phase is π/2−π(v_j+j/5). In THREE-95 it is the controlled linear phase plus the argument of the finite eta approximation. The inverted phase π(v_j+j/5−1/2) agrees with the convention of ONE-164. These connections concern the transformation and the permitted defect orientation. The sampling clocks differ.

For any triple (a,b,c) form ((c−a)/2,b,(a+c)/2). These eight states are two orthogonal squares of edge midpoints of the octahedron with vertices ±2e_j. Complementing all signs takes the antipode. Mark the two incident faces in an OctahedronTile. Sum command_action_twice for four successive positive quarter turns about each axis. For every offset the totals are (8,8,12) if endpoints differ, (12,8,8) otherwise. Each axis ring with m marks contributes 2m(4−m). The sum 28 is conserved in this encoding.

### FOUR-156–160 · Arithmetic and recovery

Let b_j be lcm digit count minus one in base 54, b₀=0. Set S_n=Σ_{i≤n}(b_i−2b_{floor(i/2)}), T_n=Σ_{i≤n}S_i, v_j=T_{j²}/j⁴ and w_j=v_{j+1}−v_j. Take the angular velocity as the new phase and read

    x_j=(−1)^floor(j/2+1/4+w_j).

RH is equivalent to the Z total being **12 at every triple**. On RH |w_j|≤5/27 freezes the four-cycle. Replacing w by g w, the connected interval of perfect gains around zero is exactly [−27/20,81/20) on RH, set by w₂=5/27. Off RH the maxima of both signed slopes through K have exponent 2Θ−1 and slope changes tend to zero. Each defect type occurs at least K^(2Θ−1−o(1)) times. Replacing 1/4 by almost every offset in [1/5,3/10] gives that exact exponent, as does a single computable offset selected by nested intervals.

The first two signs are +,−. The unsigned Z totals recover x_{j+2}=(10−Z_j)x_j/2. If the positions with Z=8 are t₁<t₂<..., assign the mth position sign (−1)^(t_m+m). This gives + for isolated, − for flat. Their cumulative sum C_k through k equals 2w_k+O(1) by telescoping integer advances. Thus L(s+1)(s+2)Σ C_k k^(−2s)/2, L=log 54, has poles in Re s>1/2 exactly at the right-hand zeros with residues −m_ρ(1−2^(1−ρ)). EDGE.md gives the derivation and dependencies. Independent closure still requires an arithmetic bound, for example subpower total defects along an unbounded sequence.

The 2895 arithmetic signs had 2893 ordinary triples. Synthetic rising and falling square-root slopes gave 126 isolated only and 125 flat only. Gain 2 preserved the arithmetic cycle. Gain 81/20 produced one defect at index two. See edgeclock.py, edgeclock.json, edgegain.py and edgegain.json.

# One arithmetic bit and two forbidden words

**Keywords** — Riemann hypothesis, SAM base 54, lcm digits, cumulative sums, squares, binary runs, local criterion, fault tolerance.

The ordinary Riemann hypothesis is equivalent to a rule about three consecutive bits. Neither 000 nor 111 may occur. The sequence starts **010110100100**. Each bit uses only integer arithmetic.

Let b_i count digits of lcm(1,...,i) in base 54 minus one, with b₀=0. Starting both sums at zero, form

    S_n=S_{n−1}+b_n−2b_{floor(n/2)},    T_n=T_{n−1}+S_n.
    B_k=floor((10 T_{k²}+7k⁵)/(10k⁴)) mod 2,   k≥1.

In fact eventual avoidance of either individual triple suffices. If RH fails, **each** constant word of any fixed length has K^(1−o(1)) starting positions among the first K bits. Thus the distinction survives any K^(1−δ) bit changes for fixed δ>0 by counting triples. The unresolved estimate is a power saving in either triple count on an unbounded sequence. This is an unconditional equivalence.

### FOUR-116–121 · Why a local test works

Write v_k=T_{k²}/k⁴. On RH its largest absolute step is 5/27 at k=2. The added 7/10 per step therefore makes every real advance strictly between 1/2 and 1. Two consecutive floor advances cannot both be zero, and each advance is at most one. This excludes equal triples. The bound comes from the integrated explicit formula after the second averaging cancels the linear term, plus a finite comparison below 128.

Unconditionally the largest absolute step through K has exponent 2Θ−1, where Θ is the supremum of the real parts of the nontrivial zeros. The change in the step itself is o(1) and O(k^(2Θ−2)log² k). The first statement follows from the large integrated digit sums in FOUR-70. The second follows from the prime number theorem and the ordinary explicit formula. Off RH the step must traverse many narrow bands near even integers slowly. In each band the output spends long intervals at both bit values. Multiplying the number of bands by their minimum traversal time gives the exponent one. For length ceil(K^a), 0<a<1−Θ, each constant word still occurs at least K^(1−a−o(1)) times.

There are two other exact criteria. Without the 7/10 offset, floor(v_k) modulo three avoids three consecutive distinct symbols exactly on RH. For real c>0, floor(c v_k) never skips an integer level exactly when RH holds and c belongs to (0,1875/202) or [512/53,54/5). The excluded intermediate interval comes from the fourth step.

See BITS.md for the derivations and bitsquare.py, bitsquare.json, bitsquare.bin for the 2896-bit replay. There were 1160 single runs and 868 double runs, with no triple. The finite computation supplies the startup comparison and an example of the language. The following sections trace the arithmetic source and other discoveries.

# FOUR-68–70, FOUR-74 · Why does the base-54 record stop at 21?

As each integer arrives, count how many digits its inclusion gives the least common multiple in base 54, using total digit count minus one. Subtract twice the corresponding count at half the index, rounded down to an integer site. Add the result to a running sum S. At site 9 the sum is 5. At 21 it is 18. The normalized record S(N)/N^(3/2) reaches a new high there and never exceeds it in the first 8,388,608 readings.

**Ordinary RH is equivalent to 21 being the unique global maximizer.** The exact integer version is 343 S(N)²≤12 N³ at every N. Even a fixed one-sided bound on the normalized sum suffices. The independent all-scale estimate remains open. RECORDS.md §§FOUR-68–70 gives the proof and twentyone.py verifies the finite comparisons. The initial hand estimates of the first digit jump were corrected to 5 because lcm(1,...,5)=60. The exact scan in FOUR-74 verifies both signed extrema through 2^23.

## FOUR-71–73 · A record's lifetime measures the zero boundary

Change the base to B. Let p_B be the first site where the least common multiple reaches B. Start a clock at 2p_B−1 and let T_B be the first later site matching or beating that site's normalized score, with infinity if none does. Then as B increases,

    log log B / log T_B → 2Θ−1,

where Θ is the supremum of real parts of the ordinary nontrivial zeros. An infinite lifetime contributes zero. On RH the starting site is the unique global maximizer in every sufficiently large base. Off RH the lifetime is finite and its exponent measures the departure from the critical line. In base 54 the starting site is 9, and its record is broken at 21. The small-base behavior is part of the measurement. RECORDS.md gives the compact limiting profile and the unbounded growth argument.

Keywords — Riemann hypothesis, base-54 lcm digits, record lifetime, prime-power intensity, one-bit prediction, arithmetic averaging.

## FOUR · A single positive digit measurement at each doubling

Count how many base-54 digits the least common multiple gains whenever the next integer enters. A weighted sum of those gains gives a single comparison at each doubling. **Ordinary RH is equivalent to every comparison passing.** If RH fails, every sufficiently late block of n^.6 successive comparisons starting at scale n contains a failure (round up and include both endpoints).

At the first scale, n=10, SAMcalc evaluated 47,094 nonzero jumps. The sum was about 9.998789 against a predicted 9.999244, a discrepancy below .000456. The permitted discrepancy is one half. The independent bound for all scales remains open.

Keywords — Riemann hypothesis, digit jumps, log Gaussian, dyadic sampling, alias cancellation, Hermite interpolation, one-bit prediction, Hankel matrices, floor means.

## FOUR-51–55 · The measurement

Let b(j)=floor(log₅₄ lcm(1,…,j)), b(0)=0, v=n log 2−log j, G(v)=exp(−v²/2)/√(2π). For each integer n≥10 take

    P_n = Σ_{|v|≤2√n} [b(j)−b(j−1)] G(v) [1+(.5−v)/n] / √j,
    M_n = 2^(n/2) exp(1/8) (1+1/n) / log 54.

Test |P_n−M_n|≤1/2. Even a final absolute computation error of at most 1/8 preserves the equivalence. PULSE.md gives the full argument. FOUR-52 bounds floor, tail and explicit-formula errors on RH. FOUR-53 uses the changing positive weight to distinguish zeros that look identical at dyadic sample times. The proof works even if the rightmost zero boundary is never attained. FOUR-54 gives the certified finite input and output, with pulse10.py and pulse10.json. FOUR-55 records the initial main-term correction. The all-scale estimate on prime-power intensity remains the decisive task.

The route began by asking how many sites a receiver needs. Floor averages exposed individual oscillations. Reconstructing 29 complex candidates from a one-bit prefix then predicted later smoothed data with 0.2243% relative error (FOUR-44). That experiment suggested studying Gaussian readings at unbounded scales (FOUR-45–49), leading to the single positive sum above. The forecast and first-bit check are finite results.

## FOUR · Reading zeros by repeated whole-number averaging

Take a signed arithmetic history, replace every entry by its prefix average rounded down, and repeat. A sparse calendar of single yes-or-no observations recovers the right boundary of the zeta zeros even if no zero lies on that boundary. A single positive reading would contradict ordinary RH. For example [1,−2,4] becomes [1,−1,1] then [1,0,0]. See FOUR-10–12 for the derivation, dependencies and finite records. This receiver uses dense arithmetic. FOUR-7–8 instead read isolated sites and retain individual edge frequencies.

Keywords — ordinary Riemann hypothesis, iterated floor means, Cesàro averaging, zero multiplicity, sparse observation, SAMcalc 3.4.

## Starting question · Can a reader skip most sites?

A reader can skip almost all of the base-54 persistence word and still recover the zero boundary with probability one. At length 16, the sites testing height four are 4 and 12. Reading just one of them asks whether the source reaches four at that site. Repeating that kind of question across scales gives an exponent without counting runs.

Keywords — Riemann hypothesis, dyadic thresholds, random access, pairwise independence, base 54.

## FOUR-1 · Sparse observation theorem

Use either fixed orientation in reading volume 11, section “The base-54 source and its receiver”. Write I=2Θ−1 for the excess of the supremum of real parts of nontrivial ordinary zeta zeros. We use the three arithmetic inputs listed on p8 of volume 10. The nonnegative integer heights y start at zero, move by at most one, and have maximum ≤ N^(I+o(1)) through N. If I>0 their sum is ≥ N^(1+I−o(1)). The argument below depends only on these estimates. The site bit tests y_i ≥ lowbit(i).

Fix 0<δ<1. At N=2^k take M=2^floor(δk) uniform independent draws with replacement from each stratum lowbit(i)=2^j, 0≤j<k. Pairwise independence within each stratum suffices. Output the largest j/k giving a hit, default zero. Almost surely this converges to I, with ≤ kM bit queries. Distinct sites and arithmetic construction costs are separate resources.

Indeed no hit can exceed the maximum height. For 0<a<I take j=floor(ak), H=2^j. At least N^(1−o(1)) sites have height ≥3H by subtracting 3HN from the area and dividing by the maximum. Each such site has a preceding or coincident odd multiple of H within 2H since y_i≤i. That multiple hits by the increment bound. At most 2H sites map to each hit, so among N/(2H) possible samples the hit fraction p is ≥ N^(−o(1)). The number of positive replies has expectation Mp and variance ≤ Mp. Its probability of vanishing is ≤1/(Mp), summable over k. Borel–Cantelli and countably many rational a suffice. At I=0 the upper estimate alone gives convergence. Thus ordinary RH is equivalent to almost sure limit zero. The arithmetic value of that limit remains open.

## FOUR-214 · Source record

The staged ../../reading/03_samcalc_v3_4.py was copied byte for byte as samcalc_v3_4.py, version 3.4.0, SHA-256 e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52. The root capabilities launcher could not locate CURRENT_REVISION/capability_menu.py. The staged ../../reading/00b_CAPABILITY_MENU.md supplies the installed operation list. See ../../reading/00a_NATIVE_ENGINE.md for the runner contract and READING_NOTES.md for the volume map. Native status was live.

### Priority and scope

Volume 24 lines 446–491, 109-THREE-6/7, already gives independent random and deterministic polynomial budgets with corruption allowances. FOUR-1 isolates the pairwise independence version. The stronger question is whether all fixed powers can be replaced by one subpower budget.

## FOUR-2 · The cost of delay

An unrestricted reader can spend **any unbounded cumulative budget** to recover I. Read the initial segment whose length equals the available integer budget (capped at the horizon), and divide the logarithm of one plus its longest run by the logarithm of that segment length. Volume 10 Theorem 4 gives convergence for either orientation. This uses increasingly old information. An attempted lower bound based on hiding pulses at recent scales fails when repeated access to old sites is allowed. Normalizing by the current horizon instead would attenuate the recovered exponent by the ratio of the two logarithms.

## FOUR-3 · A sharp distinction for expiring observations

Suppose sites in [B,2B), B=2^k, cease to be available after horizon D(B)≥2B, where D is finite and fixed. Suppose a randomized adaptive reader makes at most Q(D(B))=B^o(1) cumulative queries by then. Even exact signed height queries cannot give convergence in probability to the correct exponent for every signed integer walk starting at zero with unit step bound, maximum magnitude N^(I+o(1)), area of each sign N^(1+I+o(1)), and quadratic variation O(N^I). Here quadratic variation means the supremum over ordered partitions of the square root of the sum of squared increments. In particular any fixed polynomial delay and subpower cumulative budget are covered. This result concerns the information supplied by the height and variation bounds of volume 10 p8 and volume 20 T84b. Additional structure of the prime-power source is available outside this model.

Fix 0<b<c<1. In each sufficiently late block use two disjoint triangular pulses of opposite sign and integer magnitude floor(B^b) in the first half, each of width B/4. A pulse of width w and magnitude A on [s,s+w] takes values floor(2A min(i−s,s+w−i)/w) times its sign. Early blocks are zero. This is the baseline walk.

In a second walk add two opposite pulses of magnitude floor(B^c) in one uniformly selected cell of the second half. Use M_k=ceil(k²(1+Q(D(B)))) equal cells of width 2 floor(B/(4M_k)), ignoring leftover space. Each added pulse occupies half a cell. Widths are B^(1−o(1)), hence eventually twice the magnitude or larger. Endpoints vanish and slopes after rounding have magnitude at most one. Each sign contributes area B^(1+I−o(1)) at its respective exponent I=b or c. The previous complete block gives the lower estimate through arbitrary N. Total variation through N is O(N^I) by geometric summation and dominates quadratic variation.

Couple the reader's coins across walks. Conditional on its baseline query path, any first discrepancy must involve a baseline query in a selected cell. The probability over the added pulses of ever touching such a cell is at most the sum of 1/k² from the first modified block onward. Start late enough to make this less than 1/4. Averaging fixes a single deterministic second walk with probability of any discrepancy at most 1/4 over the reader's coins. Outputs thus agree at every horizon with probability at least 3/4, precluding convergence in probability to distinct constants. This argument permits complete retention of past replies. A lowbit probe is simulated by one height query.

The baseline also explains why a single-horizon argument cannot exclude unrestricted consistency. Once observations expire the probability of ever finding each hidden cell can be bounded. Without expiry, old blocks can eventually be read in full.

## FOUR-4 · Exact calendar criterion

Consider the class in FOUR-3, allowing 0<I≤1 and also I=0 with only upper bounds on peak and quadratic variation. We can relax O(N^I) to N^(I+o(1)) for both upper bounds. The calendar specifies finite integer deadlines D_j≥2^(j+1) for each block [2^j,2^(j+1)), and nondecreasing cumulative integer budget Q(t). At each time any number of already released, unexpired sites may be read subject to that cumulative bound. The calendar is known in advance. Define

    r_j = log₂(max(1,Q(D_j)))/j,   j≥1.

A deterministic reader using only the positive lowbit word can consistently recover I for every walk **if and only if** there exist constants δ,η in (0,1) and arbitrarily large integers k with

    min { r_j : ceil((1−η)k) ≤ j ≤ k } ≥ δ.                 (C)

If (C) fails, even randomized signed-height readers cannot attain pointwise convergence in probability on this class. The theorem concerns abstract walks. For the base-54 source the sufficiency argument uses the variation bound of volume 20 T72 and area input of T82b as used at T84b. The necessity construction is synthetic. This formulation permits arbitrary expiry order and budgets with jumps. Existence of a reader allows fixed rational witnesses δ,η when (C) holds.

### Sufficiency

Choose disjoint successful bands tending to infinity. For each included j put B=2^j and H=2^l for 0≤l<j. Partition the block into M=min(2^floor(δj/2), B/(2H)) equal cells. Query the bit at each left endpoint plus H. The cell length is a multiple of 2H so these are exactly threshold H tests. Do this at D_j. Even if deadlines are permuted, at time t every charged block has j≤log₂ Q(t)/δ, if there are any. Summing j·2^(δj/2) to that bound costs O_δ((1+log Q(t))√Q(t)). Discard a fixed initial segment so this is within Q(t) whenever a charge occurs. Report the largest l/k with a hit across the latest completed band by largest k, default zero. Every selected band eventually completes.

The peak bound gives limsup ≤I. For 0<a<I test l=floor(ak) throughout the subband j≥ceil((1−ε)k) for fixed 0<ε<min(η,1−a). The omitted prefix contributes at most 2^((1−ε)(1+I)k+o(k)) to the area through 2^(k+1)−1. The remaining area is therefore ≥2^((1+I)k−o(k)). Every M in this subband grows at least as 2^(γk) for some fixed γ>0. If all those tests miss, the block area is at most

    B H + (B/M) sum_cells osc(y) ≤ B H + B V₂(y)/√M.

Here y is the positive part. Ordered disjoint extrema pairs give the sum of squared oscillations bound, and taking positive part contracts variation. If variation is known only for a pre-rounded walk within one unit of y, add 2B. Summing gives an exponentially smaller order than the required area, a contradiction. All rational a<I suffice. This extends the cell argument of 109-THREE-7 to irregular calendars.

### Necessity

If (C) fails, for each m≥2 every sufficiently large k has some j in [ceil((1−1/m)k),k] with r_j<1/m. Choose strictly increasing cutoffs K_m after which this holds, tending to infinity. For each k≥K₂ let m be the largest with K_m≤k and mark one such j. On the union of marked indices r_j→0 since bounded k mark only finitely many indices. Every sufficiently large k has a marked predecessor j≤k with j/k→1.

Use the coupled construction of FOUR-3, adding c pulses only in marked blocks and using Q(D_j) there. The same probability sum applies. Through any horizon in block k the mark for k−1 gives a complete block of index k−o(k), ensuring area ≥2^((1+c)k−o(k)) for both signs and peak ≥2^(ck−o(k)). All upper bounds persist. This gives two different exponents whose histories can agree forever with probability at least 3/4, completing the converse.

### Monotone deadlines

For nondecreasing D_j condition (C) is simply limsup r_j>0. A positive spike at j pays for all blocks from j to 2j at half the rate. For example with Q(t)=floor(2^√(log₂ t)) and D_j=max(2^(j+1),2^ceil(j^p)), p>0, the transition occurs at p=2 inclusive. The observation delay alone changes what the same budget can learn.

## FOUR-5 · Finding one hidden pulse

The finite experiment behind the obstruction asks whether a block contains no pulse or one in one of m disjoint slots, m≥1. Each slot has a positive tent of width eight and height four followed by its negative copy. Only the positive lowbit word is available. Slot starts are aligned to 16. The positive tent gives seven successive hits, since at interior distances 1 through 7 from the start the thresholds are 1,2,1,4,1,2,1. Every informative site is equivalent to its slot center. With b≥0 arbitrary substitutions among repeatable binary probes, unit costs and a known slot layout, the exact adaptive worst cost is

    m(b+1)+b.

Query each center until b+1 zeros there, stopping immediately on b+1 total ones. The former excludes that slot and the latter excludes the empty block. Before termination at most m(b+1) zeros and b ones are possible, with one fewer zero if the final reply is one. For necessity follow all zeros until the query about to eliminate the last slot. At least m(b+1)−1 replies have been received. The empty block can still afford b lies, and the remaining slot has spent b. From here give truthful answers for that slot. The empty block survives the next b answers, forcing at least b+1 further questions.

The SAMcalc optima for m=2,4,8 were 2,4,8 without errors and 5,9,17 with one error. The portable four-slot strategy accepts eight zeros as decisive. Native FOUR_PULSE_RATIO returned EXACT_LOG_EXPRESSION for log(17)−log(9), preserving the exact comparison. The operation completed with no control_outcome field. FOUR-213 records the display issue. See pulse_log.json, pulse_log.submitted.json and the complete native return pulse_full.json. The console views pulse_return.json and pulse_full_view.txt include a footer and the latter was truncated at 12000 characters. This finite decision problem is separate from the cost of generating a digit sequence.

## FOUR-6 · Arithmetic input check

The first 48 actual D values from SAMcalc yielded no hits in either orientation. The synthetic pulse test used supplied differences 128 i times the signed height to exercise the same receiver. Its outputs demonstrate observation behavior on constructed walks. See calendar.json and calendar_demo.py for the source distinction.

## FOUR-7 · Reading the individual zeros at the edge

The longest run gives a growth exponent. A different reading of the same integer differences retains the oscillations behind that growth. For example, a conjugate pair at β±iγ contributes a real wave with frequency 2γ in log site number. Its complex coefficient gives the multiplicity including the exact phase correction for the two digit grids. A single recording works for all frequencies and trial exponents. It can use fewer than any prescribed positive power of log N readings through site N.

### Arithmetic profile

Write t_i=floor(1/2+D_{2i}/(128i)) as in volume 11. Suppose I=2Θ−1>0. With ρ ranging over **distinct** nontrivial zeros at real part Θ and m_ρ their multiplicities,

    i^(−I) t_i = F(log i)+o(1),
    F(v)=Σ C_ρ exp(2i_im Im(ρ) v),
    C_ρ = m_ρ 4^ρ (2−2^ρ)/(128 ρ log 54).

Here i_im denotes the imaginary unit. The series converges absolutely and uniformly, with the empty sum allowed. No assumption that Θ is attained is used.

For detail, use the classical truncated explicit formula for ψ at x=4i² and 8i² with a common good height T between 8i² and 16i². At integer arguments the endpoint correction is O(log x) and the truncation error is O(log² x) (equivalently use the unit interval average in volume 20 T72a). The two linear terms cancel. The zero terms −m_ρ x^ρ/ρ give exactly the displayed coefficients with an extra factor i^(2(Re ρ−Θ)). Flooring the two log digits incurs O(1) before dividing by 128i, and final rounding costs at most 1/2. Both disappear. For 1/2<c<Θ the terms with Re ρ≤c cost O(i^(2(c−Θ)) log² i) by the ordinary zero count. For Re ρ>c the classical Ingham density estimate N(c,T)≪T^(3(1−c)/(2−c)) log^5 T has exponent strictly below one. This is the summability input in Run 107 THREE T8a, used by volume 20 T72a and T82b. Dyadic summation gives Σ m_ρ/|ρ|<∞ on that strip. Dominated convergence removes every subedge term and the truncation simultaneously. This step also covers Θ=1, where there are no edge zeros. For I=0 the same crude zero count alone gives t_i=O(log² i).

### Sampling without frequency aliasing

Fix an integer d≥1 and s=d+1/2. Choose strictly increasing integers n_j with log n_j=j^s+o(1), ignoring a finite prefix. For example use ceil(exp(j^s)) or approximate the exponential to vanishing relative error and round. For every real λ define

    A_J(a,λ) = (1/J) Σ_{j≤J} n_j^(−a) t_{n_j} exp(−i_im λ log n_j).

At a=I>0 the limit is C_ρ when λ=2 Im ρ on the edge and zero elsewhere. For a>I the limit is always zero. Indeed the classical van der Corput derivative criterion for uniform distribution applies to every nonzero real multiple of j^s divided by 2π. Its derivative of order d+1 is a nonzero constant times j^(−1/2), monotone to zero with j times its magnitude diverging. Thus each nonconstant exponential has mean zero, unchanged by o(1) perturbations of log n_j. Absolute summability permits finite truncation uniformly in J. The same deterministic sequence works for every λ. No pairwise independence or unproved linear independence of ordinates is required.

At a known positive edge, the resulting function of λ gives all edge ordinates by its nonzero set and recovers multiplicity on dividing by the displayed coefficient for m_ρ=1. The divisor cannot vanish because Θ<1 for any attained edge. This is an asymptotic transform, without a finite stopping rule to certify a missing frequency. If the positive edge is attained, then

    limsup_j log(1+|t_{n_j}|)/log n_j = I.

The upper bound follows from boundedness of F. A nonzero coefficient forces normalized absolute samples bounded below along a subsequence. At an unattained positive edge the normalized signal tends to zero and this argument leaves the limsup identification open. FOUR-7 does not decide occurrence of an off-line zero.

## FOUR-8 · One binary question per visited site

Preserve the transform above without knowing I or λ during acquisition. The following new receiver asks comparisons of t_i, replacing the fixed lowbit question. It uses a small cluster of adjacent but distinct sites per j. This distinction matters for comparisons with FOUR-4.

Let n=n_j and fix a sample j≥2. The signed integer t_n has |t_n|≤n² for sufficiently large n by the elementary factorial bound on lcm. Consider the ordered list of rational cut points

    0 and ±(1+1/j)^h,   0≤h≤L=ceil(4j log n).

The outer cut points exceed n² since log(1+1/j)≥1/(2j), strictly for j≥2. Locate t_n by ordinary binary search, except that at step r starting at zero the one comparison is t_{n+r}≥cut. Use the reported branch without correction. At most R=ceil(log₂(2L+4)) questions are needed. For the final interval [u,v) use its endpoint closest to zero as reconstruction x_j (zero on the middle intervals). The extreme unbounded intervals cannot be selected for large j because all queried values stay within R of t_n by volume 11's unit-step lemma. The selected bracketing lower and upper comparisons give

    u−R ≤ t_n < v+R,
    |x_j−t_n| ≤ R+1+(|t_n|+R)/j.

Indeed the distance to the interval is at most R, and its width is at most one or 1/j times the smaller endpoint magnitude. Thus n_j^(−a)(x_j−t_{n_j})→0 whenever a≥I and a>0. The limsup assertion for an attained positive edge persists. Cut points are specified by integer powers and comparisons can use exact integer cross multiplication. The adaptive comparison strategy is reproducible from j,n and the ordered reply bits alone.

The cost through N is O_d((log N)^(1/s) log log N), since R=O_d(log j) and clusters are eventually disjoint. Given any ε>0 choose s>1/ε. This gives o((log N)^ε) binary probes. Digit generation, integer lengths, site addressing and evaluating the continuum of possible frequencies are separate costs. The construction preserves the edge coefficients, discarding most individual heights.

### FOUR-8 finite replay

cluster.py uses 4j times the bit length of n for L, a larger integer cutoff with the same order. At site 24, j=3 the exact SAMcalc differences gave replies 100000 and reconstruction zero. On 771 local ramps with starting value −128 through 128 and slope −1, 0 or 1, both the bound and bit-only replay held. The falling ramp from 100 produced 10010101 and reconstruction 95367431640625/1099511627776. These are single-cluster examples, independent of the infinite site schedule.

## FOUR-10 · A one-bit aggregate receiver even for an unattained edge

Repeatedly replace each signed height by the floor of the average of all heights through that site. For [1,−2,4] the first pass gives [1,−1,1], and the second gives [1,0,0]. The ordinary floor, including at negative values, is intentional. With more passes high-frequency oscillations lose more of their amplitude. This makes a finite pair of zeros visible even when no zero is rightmost.

**Theorem.** For any fixed positive integer d there is a predetermined collection of binary questions about the signed base-54 heights through N, numbering O((log N)^(1/d)), whose positive threshold exponents have limsup I, including when the supremum Θ is unattained. Use zero for an empty output. This is a bound on answers retained. Each question may require the whole initial history. It does not settle FOUR-9 for isolated sites.

### The filter and a uniform error

Write C for exact prefix averaging and A for its coordinatewise floor on integer vectors. For every m≥1, N≥2,

    (A^m t)_N = Σ_{Re ρ>1/2} C_ρ N^z (1+z)^(−m) + O(log²(2N)+m),
    z=2ρ−1,    C_ρ=m_ρ(8^ρ−2·4^ρ)/(128ρ log 54).

Use distinct zeros and their multiplicities m_ρ throughout. The constant is independent of m,N. Here are details establishing the uniformity.

Set f(x)=(ψ(8x²)−2ψ(4x²))/(128 x log 54), x≥1. Replacing t_i by f(i) costs O(1). Over [i,i+1] the ψ changes cost O(i log(2i)) before division by x, by counting integers and bounding each von Mangoldt weight by its logarithm. Changing the denominator costs O(log(2i)) after division by the elementary ψ bound. Hence (Ct)_N equals N^−1 times the integral of f from 1 to N up to O(log(2N)), including the last site.

Use the classical integrated von Mangoldt explicit formula. More explicitly, the explicit formula for ψ in distributions on x>1 consists of x, the terms −x^ρ/ρ, the constant −log(2π), and −(1/2) log(1−x^−2). Integration against dx/x after substituting 8x² or 4x² gives absolute convergence of the integrated zero series by Σ m_ρ/|ρ|²<∞. Equivalently take the continuous primitive with respect to log x term by term, uniformly convergent on compact intervals, whose distributional derivative is the explicit formula. Thus endpoint jumps cause no term. The linear terms cancel and the elementary remainder costs O(log(2N)/N). The zero terms are C_ρ(N^z−1/N)/(1+z). The subtractions and the terms at or left of 1/2 cost O(1) in total. This establishes the first pass without any density estimate.

For subsequent passes compare C applied to i^z with N^z/(1+z) by integrating from 0 to N. For 0<Re z<1 the first cell has error ≤2 before division by N. On the rest integrate |z|x^(Re z−1)≤|z|. The normalized quadrature error is ≤2+|z|. For pass two this estimate alone is too costly in the zero sum. Use instead the lesser of this bound and the trivial 2N, together with the sharper integral estimate

    error ≤ 2/N + |z| N^(Re z−1) log N.

For |Im ρ|≤N the earlier bound 2+|z| after weighting by |C_ρ/(1+z)| sums to O(log²(2N)) by the ordinary zero count. Beyond N the trivial 2N costs O(log(2N)). At every pass from the third onward the extra denominator makes Σ |C_ρ|(2+|z|)/|1+z|² finite. Here |1+z|=2|ρ|>1. Prefix averaging contracts the supremum norm on each initial segment, and flooring adds less than one at every pass. Combining errors gives the asserted uniform formula.

### Calendar and competing frequencies

Enumerate all pairs (L,a) of positive integers L and rationals 0<a<1 by increasing L plus reduced denominator, breaking ties by L then numerator, starting at index zero. At k≥1 use pair number v₂(k). Set

    m=k^d,    log N=Lm+√k+o(1).

Use for example a rounded positive exponential with relative error ≤1/k for large k. For a rational a=p/q ask whether the output integer is positive and its qth power exceeds N^p. Emit a on yes, zero otherwise. The pair and the site are known to the decoder. Requests may be sorted by N since N≥exp(k^d)/2 eventually, giving the stated cost and preserving limsup.

No output eventually exceeds I+ε for any ε>0. Indeed the absolute peak of t through N is ≤N^(I+o(1)) by the explicit formula and ordinary zero count, and m≤O(log N). This also handles I=0.

Fix a rational 0<a<I. Choose a zero with σ=Re z>a and choose L so large that Lσ−log|1+z|>La. This channel occurs on an arithmetic progression of k. The scores

    S_ρ=L Re z−log|1+z|

tend to minus infinity with ordinate, so the largest score S>La occurs on a finite set. Among its maximizers take the largest σ. Equal score and equal real part imply equal |Im z|, leaving exactly one conjugate pair. No real nontrivial zero exists. All other maximizers lose an exponential in √k. For the infinite lower-score tail there is a fixed positive score gap g. Use Σ |C_ρ| exp(S_ρ)<∞ to bound that tail by O(exp((m−1)(S−g)+√k+O(1))). After division by exp(mS+σ√k) the answer is therefore

    2 Re[C_ρ exp(i_im ((L Im z−arg(1+z)) k^d + Im z √k))] + o(1).

On every fixed arithmetic progression this phase is uniformly distributed modulo 2π. The derivative of order d+1 eliminates the polynomial but for d>1 the second term then decays too fast for the simplest derivative criterion. Instead separate two cases. For irrational leading polynomial coefficient after division by 2π, apply Weyl differencing d−1 times at fixed positive lags. For d≥2 the surviving linear coefficient is irrational and the differenced square root tends to zero. The van der Corput difference theorem gives cancellation back through every stage for each nonzero integer harmonic. For d=1 sum the linear exponential by parts against the square-root exponential, whose variation through K is O(√K). For rational coefficient split into finitely many progressions to freeze the polynomial modulo one. The nonzero square-root term is uniformly distributed by the first derivative criterion. This handles all possible resonances. Thus the main wave is bounded positively away from zero infinitely often, and S>La forces infinitely many yes answers. Rational a increasing to I finish the argument.

**Consequence.** Ordinary RH is equivalent to each fixed positive rational threshold receiving only finitely many yes answers across its channels. The proof establishes the measurement law independently of RH. Establishing this finite-occurrence assertion from an arithmetic bound remains open. The full history cost distinguishes this receiver from FOUR-8. A related earlier route, volume 20 T63–66, uses rotating register signs. The present derivation uses a real integer prefix operator and a calendar that breaks equal growth scores.

## FOUR-11 · One yes is enough

The aggregate criterion strengthens to an all-site statement using the on-RH bound in Companion p8 (volume 10, Theorem 3 proof, estimate 3). On ordinary RH, Σ_{i≤N} max(t_i,0)²<N/128 for every N≥1. Since the heights are integers the same upper bound holds for Σ t_i. Hence (At)_N≤0 for all N and every later floor mean is nonpositive. Conversely if ordinary RH fails, FOUR-10 gives infinitely many strictly positive answers above a fixed polynomial threshold. Thus **RH is equivalent to no yes answer anywhere on this calendar**, and also to finitely many yes answers. This strengthening uses the Companion estimate only in the RH direction. The off-line implication is derived in FOUR-10.

One can even drop all threshold powers and use the single test (A^m t)_N>0 at each calendar point. Set N=ceil(exp(Lm+√k)) to define the sites exactly. No zero ordinate or candidate Θ is supplied. Fixing the rounding of N matters for an actual finite replay, while the asymptotic argument tolerates o(1) log errors. The arithmetic statement still to establish for closure is nonpositivity of these specific iterated floor means. No imported tensor inequality enters.

## FOUR-12 · Finite cascade record

cascade.py uses actual SAMcalc base54_differences through 64. The six terminal means were zero. For synthetic heights 1 through 64 the means ended at 32,16,8,3,1,1. A strict square-root comparison accepts only the first two, correctly excluding 8. For the negative ramp the outputs were −33,−17,−10,−6,−5,−4. Exact rational averaging independently confirmed the pointwise floor loss in [0,m) for every pass of all three records. These examples test the finite operator at fixed N and varying m, separate from the asymptotic calendar.

**FOUR-215 · Reproduction repair.** The later partition experiment reused the names cascade.py and cascade.json. Its script and data were preserved as partition_cascade.py and partition_cascade.json. The earlier cascade.py helper was reconstructed from the documented signed-height and floor-mean recurrences and cascade.json regenerated. These two are replacements, with no byte-identity claim for the overwritten originals. The repair reproduced the recorded six-pass values above. Dependent terminal.py, volume_demo.py and determinant.py reproduced their retained JSON byte for byte. The helper matched the preserved octave.json traces through n=15 at the final depth. See cascade_repair.txt.

## FOUR-13 · Three signed comparisons at every large site

The rotating phase in FOUR-10 can be handled at a single site instead of waiting for a suitable phase on the calendar. The adjacent-depth observation in the Run 118 ONE note at 510 seconds motivates this variant. Volume 20 T63 uses five adjacent outputs of a different arithmetic register with sublinear depth chosen in an interval. Here the depths are a sparse deterministic selection and the detector only tests for positive excess.

Put u_ρ=2 Re ρ−1, r_ρ=2|ρ|, θ_ρ=arg ρ for upper off-line zeros. Define the envelope

    E(b)=sup_ρ (u_ρ−b log r_ρ),      b>0,

with empty supremum −∞. At a fixed b with E(b)>0 and a unique maximizing upper zero, take m=floor(b log N). Then

    P_b(N)=max(0, (A^m t)_N, (A^(m+1) t)_N, (A^(m+3) t)_N)
           ≍_b N^E(b).

Both inequalities hold at **every** sufficiently large N. The constant in the lower bound may depend on the maximizing zero. FOUR-10 gives, for h=0,1,3,

    (A^(m+h)t)_N = 2 |C_ρ| N^u r_ρ^(−m) r_ρ^(−h) cos(φ_N−hθ_ρ) + o(N^E(b)),
    φ_N = arg C_ρ + 2 Im ρ log N − m θ_ρ.

For the tail, split off two powers of r_ρ in the denominator. More precisely choose a fixed c≥2/b. Since m≥b(log N−c)+1, each remaining term is bounded in modulus by |C_ρ| r_ρ^(−1) exp(c) times exp((log N−c)(E(b)−g)), where g>0 is the score gap. This is summable. A finite gap exists since the scores tend to minus infinity. The rounding remainder is negligible.

For completeness θ_ρ lies strictly between π/3 and π/2. One elementary check uses Euler–Maclaurin at 1, giving ζ(s)=1/(s−1)+1/2+s/12 plus remainder ≤|s(s+1)|/(12(σ+1)) by the periodic second Bernoulli bound. If 1/2≤σ≤1 and |Im s|≤√3, the ratio of the last two bounds together to |(s+1)/(2(s−1))| is at most

    |s||s−1| (1/|s+1| + 1/(σ+1))/6 ≤ 2√(13/4)·(4/3)/6 < 1.

Thus no zero there. The three observing angles 0,θ,3θ have circular gaps θ,2θ,2π−3θ, each strictly below π. Every phase lies within half the largest gap of some angle. The weighted maximum is at least r^(−3) cos(maxgap/2)>0. This establishes the claim. Two signed positive-only samples cannot give a positive lower bound for every phase in this single-wave model, since two open semicircles do not cover the circle. This minimality concerns phase-independent coverage by unshifted sign tests, with no assertion that the actual phases visit every gap.

## FOUR-14 · Arbitrarily slow growth of the number of terminal readings

Enumerate a dense sequence b_j in (0,1), for instance the reduced fractions in increasing denominator then numerator. Use natural logarithms. Let g(N) be **any** positive integer tending to infinity. At N take the first g(N) slopes, clipping each depth below at one. Write P(N) for the largest nonnegative reading in the triples of FOUR-13. Then

    log(1+P(N))/log N → I.

On RH every reading is nonpositive by FOUR-11. Otherwise E(b)→I as b decreases to zero by testing each fixed zero. On compact positive slope intervals only finitely many lines can maximize, and two distinct upper zeros give distinct lines. Thus for every 0<a<I there is an open slope interval of unique maximizers with E>a. Its first enumerated member is eventually always tested, giving the lower bound by FOUR-13. The upper bound follows from the arithmetic peak since flooring averages never increases the maximum. This also works at an unattained edge.

Consequently RH is equivalent to P(N)=0 for arbitrarily large N, equivalently for every N≥2. Three times g(N) **sign bits alone** suffice for this dichotomy. A quantitative output with at most 3g(N) binary comparisons is obtained by instead enumerating pairs (b,a) dense in (0,1)², testing each of the three values against N^a and taking the largest passing a, default zero. The same open-interval argument gives convergence to I. For exact depth scheduling one can replace log N by floor(log₂ N) and multiply the enumerated slopes by log 2 in the theoretical formula, or simply take m=floor(b floor(log₂ N)); the effective natural-log slope is then b/log 2 with bounded depth error. This preserves the tail estimate after increasing c and preserves angular coverage.

No particular rate of approach to the zero edge is needed. The cost counts terminal comparisons at a requested N. Computing the registers still reads the dense input; a maximum depth of order log N suffices. Independent closure requires showing that no positive triple occurs along some unbounded sequence when the chosen slope count diverges.

### FOUR-15 · Streaming implementation

At site i add t_i to register 1, then pass its new total divided by i rounded down to register 2, and so on. By induction each register holds exactly the sum of the preceding layer through i. With H layers this takes H integer totals and H updates per site, apart from source generation. terminal.py compared all seven terminal layers with the batch cascade on three 64-site inputs. For the pairs (1/4,1/2), (1/2,1/4), (3/4,1/3) using the binary-length schedule, the increasing unit ramp returned 110,110,000. The negative ramp and actual digits returned only zeros. The selected pairs illustrate finite queries.

## FOUR-16–19 · Measuring the volume of cancellation

A second route reads **how many averaging rules nearly erase the signal**. The full derivation is in VOLUME.md. For example, mix four consecutive depths with nonnegative weights adding to 20. Of 1771 mixtures, exactly five erase the alternating test wave [64,0,−16,0,4,0,−1] across four shifts. No subtraction is needed in the mixing rule.

Use d_i=b(i)−2b(floor(i/2)), with b(0)=0, and floor-average it m=floor(δ log N) times at depth start, δ>0. Put K=ceil(log log N). Count all weak compositions of N² into K+1 weights. Normalize by N². Take the fraction V passing the following test. Mix consecutive terminal outputs from depths m through m+K, repeat the same mixture at shifts 0 through K, and require absolute values ≤N^a log³ N throughout, for fixed a≥0. Then

    −log V / log N → Σ_{distinct ρ} (Re ρ−δ log|1+ρ|−a)_+.

The right side counts both conjugates. The limit as a function of a and δ reveals every distinct ordinary nontrivial zero by slopes and intercepts, including modes that never dominate an individual signal. Multiplicities drop out of this exponent. Ordinary RH is equivalent to a zero exponent at a=1/2 for every δ>0. An independent lower bound on cancellation volume remains open. FOUR-17 gives the positive polynomial construction, upper and lower volume bounds and lattice count. FOUR-19 gives the finite replay. The historical input is the base-54 digit count in volume 11. The dense difference source is specified in the Run 118 input note at elapsed 700 seconds and replayed in rebuild.py.

## FOUR-20–23 · The missing multiplicities

The leading constant in the cancellation volume **recovers multiplicities**. The exponent from FOUR-18 first gives the distinct nodes. At fixed score cutoff a, form a reference sequence from the same active modes, setting each multiplicity to one. The ratio of actual to reference passing fractions tends to the product of inverse squared multiplicities over the active upper zeros. Moving the cutoff across a single isolated score therefore gives that zero's multiplicity from a square root. VOLUME.md §§FOUR-20–21 gives the local density, phase cancellation, integer lattice argument and calibration. This resolves the information loss from retaining only the exponent.

For example, in a four-weight synthetic model, multiplying a wave by three reduces its asymptotic passing fraction by nine. The exact integer calculation in ratio.json reaches a unit-to-triple ratio of 184435776074660577/20494688514361760. The initial second-shift bound failed a direct enumeration check and was corrected from 4s/m to 8s/m. See VOLUME.md §§FOUR-22–23. The multiplicity theorem is an asymptotic reconstruction without a finite stopping guarantee.

## FOUR-24–27 · An exact determinant replaces mixture enumeration for spectral reading

DETERMINANT.md derives an alternative average with the same decay exponent. For H the Hankel matrix of consecutive terminal depths and T the tolerance, compute J=det(I+H²/T²)^−1/2. This Gaussian average has leading term ∏(T/|B_ρ|)/det G over all active nodes including conjugates, with G_pq=1/(1−conj(λ_p)λ_q). This removes the density integral from multiplicity calibration. FOUR-25 packs all coefficients in one exact integer. SAMcalc Hankel products in determinant.py agreed with independent minor enumeration, including the wave's coefficients 1,4913,1336336,0,0. A caller error using raw integers was corrected by exact scale-zero balls. See determinant.json and DETERMINANT.md §§FOUR-26–27.

## FOUR-28–29 · One window recovers the zero boundary

Choose any K tending to infinity more slowly than log N. Begin at depth m=ceil(4 log N/log K). Retain 2K+1 successive terminal values. Their weighted sum of squares with triangular weights 1,2,...,K+1,...,2,1, plus K+1, has logarithmic growth exponent 2Θ for the dense digit difference d and 2I for the signed heights t. The maximal depth is o(log N). The width may grow arbitrarily slowly, including for an unattained edge. Higher integer minor sums recover the ordered suprema of real parts. DETERMINANT.md §§FOUR-28–29 establishes the law by isolating any finite set of fixed nodes. Only distances from each fixed node to other nodes enter the estimate. The unresolved arithmetic estimate is an upper exponent of one for the dense energy on any unbounded sequence.

## FOUR-30–37 · A three-way reading from depth signs

Use the signed-height window of FOUR-28. Write one when a terminal floor mean is strictly positive. Compare each bit with the bit two depths later. The fraction that disagree tends to zero on RH, to 2 arg ρ*/π for the lowest upper zero on an attained positive edge, and to one for an unattained positive edge. These limits hold in every consecutive subinterval of length at least K^η for each fixed 0<η≤1. SIGNS.md §FOUR-37 includes the rational-angle tie argument. The unattained case adapts volume 20 T63b–d to local depth intervals. The distinction is conditional on the zero configuration; the measured limiting value remains unknown.

In the same intervals the absolute-value order statistic of FOUR-36 recovers I despite any fixed fraction below 40% adversarial replacements of stored register values. A single sign channel with magnitude information tolerates below 20%. FOUR-30–33 give a different proof of large signed values even within each residue modulo six by positive polynomial filtering. The damage model is terminal storage only.

## FOUR-38–43 · Complex frequency recovery in a finite one-bit history

ACQUISITION.md gives the experiment and controls. On 8,388,608 one-bit replies, a log-time delay matrix and free complex fitting recovered 29 cross-rank candidates with imaginary part between 5 and 100. Every retained group had support from all three trial ranks. Real parts ranged from .49947013 to .50030600, with median absolute zeta residual .000198878 and maximum .001872210. The underlying dense digit record yielded 29 groups with maximum .000834253. No zero ordinates were provided and both coordinates were fitted. The simple-mode amplitude and normalization are explicit in FOUR-40. The figures are finite estimates, with no inference that a true zero is displaced or that the list is exhaustive.

When separate smoothed synthetic modes at .4+16.5i and .6+16.5i were injected, the real estimates were .40019835 and .60001376. The fitting method retains supplied off-line displacements. The injection tests the fitted waveform after encoding. Initial higher-rank overcounts, changes to band and interpolation, and full fit histories are retained. See consensus.json, injection.json and GUIDE.md.

## FOUR-44 · Forward prediction on a new suffix

Using only the 29 complex coordinates estimated from the first 8,388,608 one-bit replies, a forecast with no refitting achieved **0.2243% relative Euclidean error** and correlation **0.99999897** on 100 smoothed dense observations from a new suffix ending before site 33,554,432. All smoothing support is outside the training prefix. Moving every estimated frequency up or down by .05 raised relative errors to 77.97% and 74.31%. Projecting the estimated real coordinates to 1/2 improved the result to 0.2087%. The observations are overlapping Gaussian averages, not individual prime predictions. DYADIC.md §FOUR-44, forecast_inputs.sha256, forecast.py and forecast.json give the design and returns.

## FOUR-45–49 · Can accuracy persist indefinitely?

Two derivatives of a Gaussian average of the dense digit differences, measured at log times n log 2, have maximal growth exponent Θ−1/2 on every block from n to n+ceil(n^.6), with the exponent measured relative to 2^n. Distinct zeros can produce identical discrete frequencies. The two measurements prevent their total cancellation. DYADIC.md establishes this from the Gaussian tail and an explicit multiplicity bound, then isolates a frequency even among accumulating neighbors using a contour integral. The theorem includes an unattained edge. At width .030 the same construction works with 34 ticks per doubling.

For either theorem grid, any fixed bounded predictor has bounded residual on an unbounded sequence of complete blocks iff RH. An independent upper bound for those residuals remains open. The finite forecast motivates this question, using a different grid without the two derivatives.

**FOUR-50 · Unsmoothed alias attempt.** A common multiplier from integrating log shells left an unresolved tail estimate at clusters of nearly coincident frequencies. FOUR-45–47 use Gaussian decay to control that tail.

## FOUR-56–60 · One integer comparison at each doubling

A second principal result removes the Gaussian weights from the test itself. Write b(i) for the base-54 lcm digit count minus one, b(0)=0, d_i=b(i)−2b(floor(i/2)), and A for replacing every entry by its prefix mean rounded down. At doubling exponent n≥2 write n=2l²+2j+e with 0≤j≤2l and e=0 or 1. Apply A exactly ceil(4l²/bitlength(l))+j times. Let Y_n be the resulting entry at 2^n.

**Ordinary RH is equivalent to Y_n²≤2^n at every doubling**, or even to this holding through arbitrarily late complete l-blocks. The maximal absolute reading per block has base-two log divided by 2l² tending to Θ. OCTAVE.md gives the derivation. Advancing two doublings and one averaging depth makes the spectral nodes tend to zero. The two parities resolve remaining conjugate collisions. No logarithm or zero ordinate enters the integer test.

The first 22 comparisons passed. At n=22 the successive outputs start 0,1,0,−1 and end −1 at depth 20. octave.json and octave.py preserve the trial. FOUR-60 extends the theorem to arbitrarily late separated blocks with slowly diverging widths and subpower-in-width observation losses as specified there. Establishing the integer inequality through arbitrarily late complete blocks independently remains open.

## FOUR-61–67 · A three-integer comparison and the last nonzero layer

FRONT.md gives an all-site criterion requiring three running integers after digit acquisition. Set d_i=b(i)−2b(floor(i/2)) with b the base-54 lcm digit count minus one. Begin S=T=e=0. At site i add nearest(d_i/√i) to S using squared integer comparisons. Set y=floor((2(S+e)+i)/(2i)), replace e by S+e−iy and add y to T. **RH is equivalent to 2(S−T)<i at every site**, or just eventually. The reverse one-sided lower bound 2(S−T)≥−i also gives an equivalence. FOUR-67 derives the converse by Mellin transformation and Landau's theorem. The unresolved independent step is the one-sided bound on S−T.

The source rounding costs at most 1/e (Euler's number in this expression) after differencing consecutive means, and the accumulated feedback error has an explicit bound. Through 2^23 the largest 4d_i²/i is exactly 16/17, only at i=17. Thus this initial input is all zero. The nonzero synthetic checks in carry.json exercise the feedback separately.

FOUR-64–65 show a stronger pointwise distinction with several layers. Repeat the feedback at consecutive depths. On RH the entire selected bank vanishes at every N. Off RH the last nonzero layer at every sufficiently large N is a log N+O(1), where a=max_(β>1/2)(β−1/2)/log|ρ+1/2|. Thus a completely zero bank at arbitrarily large sites suffices. FOUR-61–63 give the underlying absolute-error transfer and the different transition for unnormalized digits.

## FOUR-75–78 · The record at 21 is also a record at rank two

The same excess of 18 appears in two descriptions. Count sites as before, or record p_k, the first site when the least common multiple reaches 54^k. Let P(k) add the first k such arrival times, with repeated times for simultaneous jumps. Then J(k)=4P(k)−P(2k). The first arrivals are 5,11,13,17,23. Thus J(2)=4(5+11)−(5+11+13+17)=18=S(21).

**Ordinary RH is equivalent to 2J(k)²≤81k³ for every k≥1**, with equality at rank two. INVERSE.md derives this from exact convex duality and the integrated arithmetic estimate. Its basic sandwich is S(p_{2k}−1)≤J(k)≤S(2p_k−1). Equality on the right at k=2 accounts for the matched records. inverse.py verifies the squared inequality through rank 1024. The independent bound remains open.

With variable integer base B, the first normalized rank record at k=1 eventually stands on RH. If K_B is the first later matching or better rank, then log log B / log(K_B log B) tends to 2Θ−1, taking the ratio as zero when K_B is infinite. This is the rank version of FOUR-72.

## FOUR-79–83 · The first digit sets the record in every base

There is a version in which **the same rank wins in every base**. Choose any real L≥log 2 and let p_j be the first integer i where log lcm(1,...,i) reaches jL. Put P(k)=p₁+...+p_k. In base 54 use L=log 54, giving p₁=5, p₂=11 and P(2)=16.

On ordinary RH the score (P(k)−Lk²/2)/k^(3/2) is uniquely maximal at k=1 simultaneously for every L≥log 2. Off RH its supremum is infinite for each such L. The rank-one bound in even a single base therefore suffices. The independent arithmetic estimate remains open.

RANK_ONE.md gives the convex dual argument, analytic tails, and finite coverage. SAMcalc supplied certified prime logarithms for 6,128,298 exact integer comparisons across 5,947 intervals covering the remaining continuum of parameters. The recorded certificate is rank_one.json. Exploratory interval bounds originally left two cells unresolved; keeping the first arrival shared on both sides resolved them.

## FOUR-84–85 · Which bases come closest?

On RH, the closest challenger to the first arrival score across **integer** bases is rank two in base 51. The ten largest ratios belong to bases 51 through 60 in descending order, placing 54 fourth. Among **real** bases the supremum is .949317043474343… and occurs only as a limit from above at √2520, where the second digit changes its arrival index. Exactly the bases √2520<B≤60 at rank two exceed .92. Off RH each base has unbounded ratios. GAP.md gives the analytic bounds and modified interval certificate gap.py, with endpoint enclosures from gap_constants.py.

Historical context for the earlier channels: volume 12 §§7.2–7.3 already uses one-sided lcm energy and paired dyadic alias removal. The new results here specify a changing single pulse, an exact register schedule, and record laws in site and rank. The earlier use of geometric samples is preserved in that source.

## FOUR-86–91 · What a lost direction costs

For each cut in an ordered integer history, add the odd distances by which the entries cross the cut. The sum of these readings equals the sum of squared displacements. Recording the direction makes the code lossless. Without directions the three histories (1,1,2), (2,2,2) and (2,3,3) all give (0,1,1,0). DIAGONAL.md gives a sequential inverse and the exact worst ambiguity, the largest product of integer parts summing to N.

With b false answers and the unsigned record supplied, the exact worst adaptive price to recover the whole monotone map [N]→[N] is floor(2N/3)(b+1)+b for N≥2. The fixed price is (N−1)(2b+1). SAMcalc confirmed the formulas over every unsigned fiber through N=6 and two faults. The saved strategy for two three-site blocks at one fault costs nine. See diagonal_game.py and diagonal_strategy.json.

For actual base-B digits rescaled to the site axis, even the unsigned record retains Θ. The sum of its pth powers through X has exponent 1+2pΘ for every p>0. A bound at exponent two for the first moment along an unbounded sequence would establish RH. This estimate remains open.

## FOUR-92–96 · Reading the prime sequence from unsigned distances

A change of arithmetic coordinates removes the sign cost. Let b_i=floor(ψ(i)/log 54), q_i=6+3 floor(b_i log(54)/3). For the preceding odd-distance record, Δ²E_n+4=2Δq_n+m_n+m_{n−1}, where m_j counts entries equal to j. For each possible level j, either j or j+1 is known to be free of prime powers by division by three and a mod-eight test. At that quiet site we read m_j directly. Thus a stencil of at most five unsigned cuts determines an exact arithmetic jump. This recovered 1048432 digit levels with no sign probes. Spacing alone fails even with jumps confined to prime powers.

For an even smaller reading use D_n=Σ_{i≤n}(q_i−n)_+ + Σ_{i>n}(n−q_i)_+. At each odd i take q_i=2+3k with k greatest below or equal to b_i log(54)/3 having the parity of the cumulative number of odd digit jumps. Repeat q_i at i+1. Inverse counts are now even. Every even distance reading is even and every odd reading has last bit equal to one plus the cumulative odd jump count modulo two. Odd cut bits start 1,1,0,0,0,1. Differences identify jumps at 5 and 11. Removing perfect powers above 53 and adjoining the small primes recovers all primes. The high part of D still carries the moment exponent 1+2pΘ of FOUR-91. This construction uses digit changes in the encoder and preserves them in a causal bit of a potentially noncausal distance.

The 524215 bits in cutbit.bin recover 82017 primes through 1048429. Without pairing there were eight defects in the all-site XOR rule, each at a multiple of three as predicted. See UNSIGNED.md, unsigned.py, unsigned.json, cutbit.py and cutbit.json.

## FOUR-97–100 · Can the block boundaries all be empty?

Partition the first X sites and sample the rescaled base-54 digit at one site per block, repeating that value throughout its block. At any interior boundary n the unsigned D is positive exactly when the left value exceeds n or the right value falls below n. For every fixed a<Θ and **every** partition of largest width at most X^a, each crossing direction separately charges blocks of total length X^(1−o(1)). Even adaptive selection of boundaries and sampling sites is allowed. The decisive step applies FOUR-70 directly to ψ(i)−i, retaining both signs of its integrated error, then bounds all within-block losses by O(X^(1+a) log X).

The minimum possible largest width with every boundary empty has exponent Θ. At equal even widths asymptotic to √X log³X, midpoint sampling and dropping the last incomplete block, RH gives eventual silence. Off RH each direction occupies X^(1/2+o(1)) boundaries at every sufficiently large scale. Finding an unbounded quiet sequence independently remains open.

Another exact readout uses D_n ≡ n(q_n−n) modulo the common block width. With odd width near √X and power-of-two rounding above twice the binary length of X, one residue per block lifts to the full coarse record. Its pth moment sum still has exponent 1+2pΘ. At 8388608 sites the 2895 residues lifted without error. See BLOCKS.md, blocks.py and blocks.json.

## FOUR-101–104 · A new site can reorganize an entire optimum

For a nonnegative monotone integer word f clipped at N let M=max_i max(i−f_i,f_i−i+1). The minimum largest block length K with every sampled boundary empty satisfies ceil((M+1)/2)≤K≤M, both sharp. Two monotone queues compute the optima of **every prefix in linear time**, including a witness partition. On 1048576 rescaled base-54 sites M=513 and K=446 with a saved partition of 25521 blocks. This exact online statistic has growth exponent Θ.

Adding one site can increase K by at most one. It can reduce K from 2h−1 to h, as when appending h to 2h−1 zeros. Even if every increment is at most B≥2, the sharp drop ending at width h≥4B² is ceil((B−1)h/(2B−1)). Earlier boundaries can amplify a single change. For B=2 a staircase landing at width 128 drops by 43. The arithmetic optimum fell 1262 times, with largest fall 26. See PARTITION.md for the construction, sharp upper bound and algorithm, partition_linear.json and partition_path.json for arithmetic evidence, and partition_cascade.json for the small-jump counterexamples.

## FOUR-105–107 · An off-line zero would force the optimum to follow the maximum

Let h be the optimal sampled width at X and M the clipped maximum displacement of FOUR-101. The gap M−h is at most the largest variation of f_i−i over distances at most h. Brun–Titchmarsh gives the unconditional M/h≤7/4+o(1) and a one-step drop of h at most (3/7+o(1))h.

**If RH fails**, both M−h and the positive part of K_{X−1}−h are at most h exp(−c(log X/log log X)^(1/3)) for some c>0 eventually. For Θ<1 the relative bound improves to X^(−δ+o(1)), δ=(1−Θ)(2Θ−1)/(2−Θ). Thus even inverse-polylogarithmic relative gaps infinitely often would establish RH. Such a sequence remains open.

The key is the upper limit Θ in Ingham's zero-density estimate. At scale h=X^(Θ+o(1)), differencing the explicit formula bounds the local variation exponent by the maximum of σ−(1−Θ)(1−3(1−σ)/(2−σ)) for 1/2≤σ≤Θ, attained at Θ. At Θ=1 the Vinogradov–Korobov region supplies the saving. See RIGIDITY.md for all endpoint ranges. At 1048576 sites the variation was 229 and the gap 67. See rigidity.py and rigidity.json.

## FOUR-108–111 · An arithmetic clock that sets its own stopping time

Start at any integer i through X. Replace it by the rescaled digit f(i)=floor(log(54)b_i), or by g(i)=floor((2/i)Σ_{j≤i} f(j)), with zero fixed and outputs capped at 2X. At step m read the greatest distance D_m travelled upward by any starting site. Stop when m D_m≥X. The downward version works independently.

For the averaged map the stopping time has exponent **(1−Θ)/2**. The raw map gives the same exponent off RH. For either map, RH is equivalent to limsup log τ/log X≥1/4. The slow subsequence remains to be established independently. The key is that averaged displacement varies by at most X^(αΘ+o(1)) on every interval of length X^α for Θ≤α<1. Off RH with Θ<1 the raw displacement also has a power saving from FOUR-106. Large steps therefore persist along orbits. At Θ=1 one step already has exponent one.

For g, at time floor(X^b) the sum of positive travel distances raised to any fixed power p>0 has exponent 1+p min(Θ+b,1), and similarly downward. See ORBIT.md for the proof and the exact scope for f. At 1048576 sites, upward and downward clocks were 66 and 55 for f and 201 and 180 for g. The upward g clock at 65536 was exactly 256 with one-step maximum one. See orbit.py and orbit.json.

## FOUR-112–115 · The single orbit that ends at 21

Use just the integer sum S(n)=Σ_{i≤n}(b_i−2b_{floor(i/2)}) from FOUR-68. Start at k⁴, repeat the assignment n←max(1,n+trunc(5S(n)/n)) exactly k times, and call the endpoint E_k. Truncate toward zero.

**Ordinary RH is equivalent to 8|E_k−k⁴|≤5k³ for every positive integer k.** On RH equality occurs only at k=2. Here the orbit is 16 → 18 → 21 with S values 8,12,18, reaching the original digit record. Even an eventual one-sided bound on the normalized displacement would suffice. Five was selected from a finite multiplier comparison.

For k≥13 the RH trace estimate gives |S(n)|<.095 n^(3/2) throughout [k⁴/2,3k⁴/2]. Each step is smaller than .59 k² and induction suffices. The initial twelve signed displacements are 0,5,9,16,15,30,21,40,36,50,0,12. For the converse, a stronger unconditional law holds. Start at floor(k^r), iterate floor(k^s) times with r>0,s≥0. For either sign the maximum signed displacement through K has exponent min(r,rΘ+s). This exceeds three at r=4,s=1 off RH.

The map is eventually nondecreasing. Large steps of each sign occur near every logarithmic scale by FOUR-70, and persist over every fixed sublinear polynomial radius by differencing the running mean. A negative step above the starting region traps even arbitrarily long positive orbits. FOURTH.md gives the full proof, moment law, and the version for the averaged map. See record_orbit.py and record_orbit.json. The independent arithmetic bound on terminal displacement remains open.

## FOUR-122–126 · One bit per square preserves every zero and multiplicity

A second offset turns the same arithmetic v_k=T_{k²}/k⁴ into a phase measurement. Keep only floor(v_k+k²/53) mod 2. The binary sequence alone gives a function whose Mellin transform has every nontrivial zero as a simple pole with its multiplicity in the residue.

The key finite result applies to any real sequence with second differences tending to zero. Model a window of 53 consecutive sites by a+r t+r²/53 with |r|≤26, allowing errors ≤1/128. An exhaustive integer grid of 64 by 2048 cells gives 2856584 compatible cell-word pairs, with 941444 distinct words. The first compatible cell estimates a,t modulo two with errors ≤13/64 and 27/2048. Subtract the known quadratic components. Lift each slope to the nearest preceding slope, then each value to the nearest preceding value plus preceding slope. Eventually the only uncertainties are bounded errors and an intrinsic even affine offset 2A+2Bk. Any finite corruption preserves this conclusion.

Linearly interpolate the lifted values at √x to obtain P(x). The second derivative estimate of FOUR-117 controls interpolation. Bounded errors have holomorphic Mellin transform for Re s>0. Thus in that half-plane by continuation,

    ∫₁^∞ P(x)x^(−s−1)dx = −(1−2^(1−s))(ζ′/ζ)(s)/(log(54) s(s+1)(s+2))
                            + 2B/(s−1/2) + holomorphic error.

The extra real pole is distinguishable. All nonreal poles there are precisely the ordinary nontrivial zeros. Separately the exponent of one plus the maximum absolute lifted slope is 2Θ−1. A five-row median of flip rates with offset (k mod 5)²/5 also gives that exponent by counting alternating high and low visits.

PHASE.md gives the proofs and replay. See phasegrid.py and phasegrid.jsonl for eight earlier unsuccessful outer grids and the certificate. Of 2844 windows in the arithmetic replay, 181 were outside the table. All 50 meeting the sufficient residual bound decoded within the guaranteed errors. See unwrap.py, unwrap.json and chirp.bin. The pole result concerns the infinite record.

## FOUR-127–132 · A sharp recurring error threshold

Change the quadratic offset to √2 k². For any sequence with second differences tending to zero, the parity of floor(v_k+√2 k²) determines the source up to affine plus bounded error even after adversarial changes of **upper Banach density below 1/4**. This is the worst asymptotic fraction over long intervals. For the actual T_{k²}/k⁴ a finite growing-window decoder therefore preserves every nonreal pole and multiplicity in FOUR-125.

Uniform quadratic equidistribution makes the disagreement rate of two locally affine phases the average distance of their difference to even integers. Irrational slope differences give 1/2. For rational slope 2p/q in lowest terms the minimum is 1/2 for even q and 1/2−1/(2q²) for odd q. Below half disagreement only finitely many rational slopes survive. Slow variation prevents switching. The residual phase stays confined to one bounded interval. The decoder fits two scales of windows and joins compatible cells, taking the earliest extendable start and lexicographically first path. At exactly one quarter the general class admits ambiguity between zero and √2 k+√k cos(log k) by alternating disagreement positions. The second source has extra nonreal poles.

DENSITY.md gives the proof. density_demo.py generated 2896 arithmetic bits with a second stream carrying 579 edits. The fixed-grid experiment density_path.py found a full clean path but repeatedly lost feasibility at 20% errors. Four further parameter settings in density_trials.py also required restarts. The growing-window guarantee is asymptotic. The finite results and all fault counts are retained separately.

## FOUR-133–137 · Resolving sixteen trillion tied histories

The recurring-error experiment improved when local quarter limits gave way to a global cost. Position and velocity are residues modulo 128. Move by the new velocity, allowing changes by at most one. Pay one per bit disagreement and four per velocity change. On the 2896-bit arithmetic input with every fifth position flipped, the selected optimum flagged 514 of 579 edits and 97 extra sites. It tracked phase with mean absolute error .0672. All 16264595128320 optimal paths stayed within 27/64 of the true signal. This is a finite experiment, separate from the infinite decoder theorem.

Suppose extra observations report the full state of a hidden minimizing path at chosen layers. After trimming to all optima, consecutive disagreement intervals suffice by splicing paths. Greedy interval piercing is the exact fixed price, multiplied by 2b+1 for b substituted answers. With honest adaptive observations each chosen vertex splits the problem into independent segments whose costs add. Minimizing their worst sum over query layers gives a polynomial dynamic program.

On the edited record the exact prices are 25 fixed and 23 adaptive, compared with 27 and 27 on the clean one. The full graph has only 1361 vertices after contracting bijective transitions on the edited record. SAMcalc confirmed both costs of two for an eight-path factor, where one fault gives five adaptive versus six fixed. See PATHS.md, soft_fiber.jsonl, graph_price.txt, graph_control.json and the saved graph_strategy.json.

## FOUR-138–143 · The leading cost of faulty path observations

For each path count how many disjoint intervals admit replacement by a rival differing at every interior site of the replacement and nowhere else. Maximize over paths to get c. For any fixed finite simple layered graph with at least two histories, the optimal adaptive number of whole-vertex observations tolerating b substituted replies is **(c+1)b+O_graph(√(b+1))**. The fitted graphs have c=23 clean and c=19 edited. The asymptotic prices per fault are therefore 24 and 20, compared with 54 and 50 for fixed schedules. The exact one-lie prices lie in [47,55] and [39,47].

The key splitting rule assigns total weight c+1 to paths with no individual weight above one. Some layer leaves at least one unit excluded by every reply. Otherwise the strict majority vertices form a path and its at most c certificate sites cannot exclude the required weight. Apply this to inclusion probabilities in exponentially weighted subsets of c+1 paths. Newton identities and forward and backward sums compute the inclusion masses without listing paths. FAULT.md gives the bounds and algorithm. See bubble.py, bubble.txt, inclusion.py and inclusion.json for witnesses and the exact eight-path comparison.

## FOUR-144–147 · Bounded overhead, with no weighted arithmetic needed

The square-root error term in FOUR-140 can be replaced by a graph constant. Put r=c+1 and H equal to the largest number of interior layers on which some r paths agree. For every number b of substitutions,

    r(b+1)−1 ≤ adaptive price ≤ r(b+1)−1+H.

Keep pending replies consistent on a common path. Ask a missing certificate question for that path. If incompatible, remove the reply together with one conflicting earlier vertex. Every path must disagree at least once in that pair. Remove complete certificates of length at most c as they form. Any r paths must disagree at least c times in such a certificate. This accounting leaves the sum of the r smallest mismatch counts at least the elapsed cost minus H. Once fewer than r paths remain, separate any two survivors. A general finite balancing lemma gives another proof by linear programming.

Thinning the graphs without changing c yields upper bounds 24b+111 and 20b+93 respectively, competitive for large budgets. See BOUNDED.md, thin.py and thin.txt.

## FOUR-148–150 · A fractional price for arbitrary observation tables

For any finite table of at least two distinct rows with repeatable unit-cost columns, let A_b be the adaptive cost of exact identification under b substitutions. Choose a hypothetical answer word y, including words no row gives. Assign each row mass in [0,1], requiring for each column that the mass disagreeing with y is at most one. Let R be the maximum total over words and masses. Then **A_b=R(b+1)+O_table(1)**. The lower bound answers according to y until only one row survives and then uses a remaining rival. The balancing lemma on the extreme weights totaling R gives the matching upper bound. See PRICE.md.

Here is the mechanism behind the upper bound. Let P be the box of row weights between zero and one cut by total mass R. For each p in P some column has disagreement mass at least one for every answer. Otherwise choose answers giving strict slack everywhere and raise one unsaturated weight, contradicting maximality. When all weights are one, use any nonconstant column. Index coordinates by the finitely many extreme points of P. For each column-answer pair write a vector v whose coordinates are disagreement mass minus one at these extremes. By convex combination, for every nonnegative vector λ some column has λ·v≥0 for every answer.

Let S be cumulative response vectors. Maintain S≥Σ α_v v coordinatewise with 0≤α_v≤1, starting at zero. Minimize Σ α_v under this invariant. Linear programming duality gives multipliers λ≥0 so an optimal choice minimizes Σ(1+λ·v)α_v over the box. Therefore every vector for the column just selected has coefficient zero. Raise the coefficient for the actual reply to one. This preserves feasibility, so S is uniformly bounded below by the sum of negative parts of the finite list. After t replies the minimum weighted mismatch count over P is at least t minus a table constant. Stop this stage the first time fewer than ceil(R) rows remain live. At least ceil(R) rows still have at most b+1 mismatches by the preceding stage. The minimum weighted count is now R(b+1) minus all remaining lives, since each live row takes unit weight and any residual can be filled at mismatch count b+1. Separating two live rows at a time costs at most those remaining lives. This yields the bounded overhead.

For seven rows and all questions asking membership in a pair, R=7/2. Uniform half masses and all negative replies attain it. Any positive reply limits total mass to three. Exact costs through eight faults are 4,7,11,14,18,21,25,28,32. SAMcalc verified the first two strategies. See pair_cost.py, pair_cost.json, pair_b0.json and pair_b1.json.

## FOUR-151–153 · The exact pair rule

The finite pattern of FOUR-150 extends to every fault budget. With at least four rows and all pair-membership questions, ask the two largest remaining life counts. For at least four survivors of ordered lives x₁≥x₂≥... the exact remaining cost is max(ceil(Σx/2),x₁+x₂+x₃−1,3x₅) with missing entries zero. The last term emerged when five equal twos broke the initial formula. For N≥6 rows starting at b+1 lives the cost is ceil(N(b+1)/2). More generally the leading price with all q-subsets, q≤N/2 and N≥3, is max(3,N/q). See PAIRS.md, group_scan.txt and pair_law.txt.

## FOUR-167–170 · One pulse, no adjacent ones

A direct integer test eliminates the feedback loop. Set z_j=j/5+v_{2j+1}, H_j=floor((j+z_j)/2) for j≥0, H_{−1}=−1. Output P_j=1 when H_j and H_{j−2} have the same parity, otherwise zero. This is exactly an unsigned Z=8 event. **RH iff 11 never occurs.** On RH, pulse m arrives at the first j of the same parity as m with z_j≥m. The gaps are odd and between 3 and 15. Off RH there are J^(1−o(1)) starts of 11 through J. Each sufficiently long sweep of slopes near odd integers supplies a positive fraction of adjacent ones.

On RH the same pulses are the odd-start Z=12 observations of the paired controller with bias 1/5 added per block. Their count through J is z_J+O(1). The logarithmic Fourier average of (P_j−1/5)j^(−2it), using weights 1/j divided by log J, converges for every real t. At ρ=1/2+it the limit is

    −2^(1+2it)(1+2it)m_ρ(1−2^(1−ρ))/(Lρ(1+ρ)(2+ρ)),

taking multiplicity zero when absent. Thus even o(J) arbitrary pulse errors preserve all critical frequencies and multiplicities under RH. The ordinary density has no limit.

Direct computation through 1447 produced 289 pulses with 25 gaps of three, 236 of five and 27 of seven. Gain three produced one adjacent pair. All 1446 available feedback outputs matched after excluding file padding from comparison. See GAPCLOCK.md, bias.py, bias.json, bias.bin, pulsegap.py and pulsegap.json.

## FOUR-171–174 · Three gaps and their arithmetic meaning

Halve the v term in the preceding pulse clock, so z_j=j/5+v_{2j+1}/2. **RH iff the gap alphabet is exactly {3,5,7}.** On RH each of the three letters has positive lower density. Off RH the forbidden gap one alone occurs J^(1−o(1)) times through J. The trace bound and exact startup confine every slope to (1/7,1/3) under RH. Each arrival is the first same-parity index reaching its level. The next cannot occur one step later and must arrive within seven steps.

The arithmetic meaning of the letters is a signed timing error. Place +1 at the start of a three, −1 at the start of a seven, zero elsewhere. Through J this sums to (5/4)v_{2J+1}+O(1). The logarithmic spectrum therefore reads all critical multiplicities under RH, even after o(M) substitutions, insertions or deletions among M gap letters. The letters themselves specify their times starting at five.

For a string with partial sums s_i starting at zero, recurrence requires range(i−a s_i)≤2a for some limiting slope a. Strict inequality suffices for positive lower density. This explains why a three directly next to a seven requires the resonant slope 1/5 in the limit. GAPWORD.md gives the signed density law and the boundary distinction. The 288 gaps in gapword.txt begin with 80 fives, with totals 10 threes, 267 fives and 11 sevens. See gapword.py and gapword.json.

### FOUR-175–178 · How often does a whole string of gaps appear?

For a word with partial lengths s₀=0,s₁,...,s_ℓ, calculate W(a) as half the positive part of 2a minus the range of i−a s_i. On every stretch with monotone slopes a_j in (1/7,1/3), the number of starts equals Σ W(a_j) with error O((ℓ+1)³) independent of stretch length. To see why, put y_j=(z_j−j)/2 and d_i=(i−s_i)/2. Count integers in

    ( max_i(y_{j+s_i−2}−d_i−1), min_i(y_{j+s_i}−d_i) ].

These inequalities say each prescribed time first reaches its target on the right parity. Each pair of endpoint functions can change order only once. Between changes, the floor errors cancel except for end terms because both fractional parts are translates of the same sequence. Freezing the slope costs only the summed local variation. This works at exact rational resonance.

Make z_j=j/5+v_{2j+1}/4+Σ_{i≤j}u_i, with u_i=(−1)^r(i−r²−r)/(40r), r=floor √i. The added slopes sweep between ±1/40 with zero block sum. On RH each sufficiently late block has monotone slopes, since O(log² j/j) arithmetic variation per step is smaller than 1/(40r). So every word has total counting error O_word(√J) through J. In particular 37 and 73 occur at most that often, since their widths vanish identically. The block frequency is the average width over the sweep around the local arithmetic slope. This gives a positive lower density versus zero density criterion for every fixed word. The sweep retains both RH equivalence and every critical multiplicity on RH. SWEEP.md gives the derivations. In sweep.json neither boundary pair appeared through 1447 slots at quarter gain. Suppressing arithmetic gave one 73, so a zero width can coexist with an actual hit.

**FOUR-179 · Correction to FOUR-116.** The linear term in V is +log(2π)x by FOUR-57. The earlier factor three was a transcription error. The derivative operation annihilates the term in either case.

### FOUR-180–184 · A complete recurrence law by rational rounding

A small change to the half-gain clock settles its resonance question for the changed stream. For example the gap pairs 37 and 73 eventually disappear on RH. Every word that does recur has positive lower density. Its frequency in **any** late window of growing but sublinear length equals its frozen width at the local arithmetic slope, up to o(1).

At step j round the raw slope a_j=1/5+(v_{2j+1}−v_{2j−1})/2 to the nearest rational of denominator ≤floor √j. Keep the raw value if the candidate lies outside (1/7,1/3). Accumulate these slopes into z from zero and use the same parity pulses. The total change is O(√J) through J, so all spectral coefficients survive on RH. Off RH the small changes preserve the passages forcing neighboring pulses. Thus absence of adjacent pulses remains equivalent to RH.

On RH let I be the range closure of A from FOUR-172. A gap word with partial lengths s_i recurs exactly when range(i−a s_i)<2a for some a∈I. Strict feasibility gives positive lower density by local rotation. For the converse, an occurrence needs z_{j+s_i}−z_{j+s_k−2}>i−k for every pair i,k. These inequalities compare local slope averages with fixed rationals. Around each reduced p/d the rounding captures a radius 1/(2d√j), wider than the raw variation O_word(log² j/j) and the error in approximating A(log j). Thus nearby slopes cannot straddle a required threshold or escape beyond a rational endpoint of I. All strict inequalities must be simultaneously feasible in I for recurrence. The same comparisons freeze endpoint order on blocks of length proportional to √j/log² j, so the telescoping count of FOUR-175 applies. Even growing words of length o(j^(1/4)/log j) admit a local constant-slope description.

Write [−B₋,B₊] for the image of I under (1/a−5)/2. The integer partial sums (s_i−5i)/2 must be floor(it+θ) for some t in this interval and 0≤θ<1. On the positive side only 5 and 7 occur, and on the negative side only 3 and 5. For either side the number of recurrent words of length n is

    C_n(B)=n+1+Σ_{reduced 0<p/q<B, q≤n}(n+1−q) ∼ B n³/π².

At p/q the n+1 phase cuts coincide in q groups, creating n+1−q new intervals when they separate. Each word has a convex parameter set so it cannot disappear and return. The two sides share just the all-five word. Their separate leading coefficients therefore give both arithmetic slope extrema. See FAREYWORD.md for the counting argument and uniform bounds. In fareyword.json, exact slope-cell enumeration through length 16 gives 96, 250 and 498 one-sided words at length 16 for model B values 1/5, 1/2 and 1. The 1447-site arithmetic replay locked onto 1/5 at 549 sites. Dropping the guard gave 15 inadmissible slopes. The remaining RH step is an independent arithmetic exclusion of neighboring pulses.

### FOUR-191–195 · How much information is in a balanced word?

Replace the step w_k in the opening binary recipe by the rational average A_k of TWO-137. With h_n the digit difference, A₁=0 and A_k=k^−3 Σ_{n≤k³} h_n(1−1/k²)^(n−1) otherwise. On RH every constant triple remains forbidden. **Off RH, the observed frequency of every fixed binary word equals the area of its cell under a uniform slope and phase.** For cumulative counts P_i including P₀=0 this is

    p_G = ∫₀¹ [1−range(P_i−ia)]_+ da.

TWO-140 gives uniform folded slopes off RH. In a fixed long block away from the finitely many slopes at which the order of the phase cuts changes, the initial phase counting errors telescope between two translates of the same fractional parts. Averaging over block starts and then increasing block length yields the formula. Each constant word of length n has frequency 1/(2n), hence both constant triples separately have frequency 1/6 off RH. Sublinear substitutions preserve the limits.

The following results concern the uniform rotation law on its own. The least positive mass for n≥4 is 1/[n(n−1)(n−2)], attained by the word with ones only at both ends and by its complement. The maximum is 1/(2n). For example the two extremes at length eight are 1/336 and 1/16. For the sum Z_s of positive masses raised to a fixed real power s there is a transition at order 3/2.

    Z_s ≍ n^(3−3s)                           for s<3/2
    Z_{3/2} ∼ (6/π²)n^(−3/2) log n
    n^s Z_s → 2^(1−s)−1+ζ(2s−2)/ζ(2s−1)    for s>3/2

A reduced slope r/q with 2≤q≤n/4 has q phase cells each of area (1+O(q/n))/(nq²). Indeed each reaches height 1/q, and copies of all residue classes among the first and last q indices force the width to decrease with slope magnitude between n−2q+2 and n. Elsewhere the peak height is ≤4/n. Approximating any admissible slope by a rational of denominator d≤n/4 within O(1/(nd)) bounds the whole slope support by O(1/(nd)), using near-extreme phases among the first and last d indices. Integrating this residual bound leaves the small denominators dominant above order 3/2. The transition comes from summing φ(q)/q². Shannon entropy is 3 log n+O(1), while collision probability for independent draws is asymptotic to (ζ(2)/ζ(3)−1/2)/n².

MIXTURE.md gives the full derivations and separates the off-RH arithmetic implication from the independent geometry. mixture.py integrates affine phase lengths exactly on rational slope cells. The retained mixture.json includes lengths through 32, with 3650 words at 32. law8.json gives every positive length-eight mass. The arithmetic limit is taken at each fixed word length before increasing that length.

### FOUR-196–201 · The full distribution of rotation word areas

The phase-width maximum gives a way to enumerate each nonconstant positive word once. If the maximizing slope is reduced r/q, record x=q/n, y=(inverse of r modulo q)/q and z=i/q where i is the earliest index attaining the lowest phase residue. At length eight the word 10000001 peaks at 1/7 with i=1. Its mass is 1/336.

For e≥0 put L_e=x{z+ey}, H_e=x{z−(e+1)y}, R(u)=u+x floor((1−u)/x). These give the first and last normalized indices of each residue measured from either end. Select the region E where L₀<R(H₀) and H₀<R(L₀). These are exactly the two strict declines away from a maximum. Write

    B(t;L,H)=[1+min_e(e+t L_e)+min_e(e−t R(H_e))]_+
    F=x^−2 ∫₀^∞ (B(t;L,H)+B(t;H,L)) dt.

Moving the slope by ±t/(nq) shows that F=n³p exactly. Consequently the measure assigning weight n^−3 at each n³p converges to the image ν of (6/π²)x² dx dy dz restricted to E in the unit cube. The inverse residues simply permute the reduced residues. Ordinary coprime counting gives the density, and the strict declines make the envelopes locally finite almost everywhere. The limiting measure is absolutely continuous since F locally scales as x^−3 at fixed y,z between relevant floor changes. It has mass 1/π², first moment one. For every s<3/2 the normalized moment n^(3s−3)Z_s tends to ∫u^s dν. The Shannon offset H(n)−3 log n tends to −∫u log u dν.

Among all positive words the fraction with n³p>R is asymptotic to 2R^(−3/2) for R→∞, R=o(n²). Small peak denominators up to about n/√R give the leading term. The fraction with n³p<1+δ is asymptotic to 2δ³/27 for δ→0, nδ→∞. In the latter case q=n−h and both extreme residue classes must repeat. Their earliest indices i,j satisfy i,j≤h, gcd(i−j,q)=1. The area is 1/[q(q²−(i−j)²)], reducing the count to a coprime sum through h≈nδ/3.

See PEAKS.md for the derivations. peaks.py compared every word and exact area with mixture.py through length 16, with agreement throughout in peaks.json. These are geometric laws for the uniform mixture. Their application to the smoothed arithmetic record uses FOUR-191.

### FOUR-202–205 · One balanced stream can retain the complete divisor

The two local frequency laws can also be installed deliberately while preserving a separate channel for all nontrivial zeros. This construction uses a flag, whereas the uniform law in FOUR-191 arises by arithmetic equidistribution.

At packet j let ℓ=bit_length(j), H=ℓ³, b=bit_length(64H), m=64+ℓ². Starting at k=1 sample v_k and w_k modulo two to b bits each and advance k by H. A permanent flag turns on if any sampled |w_k|>1/4. This happens exactly off RH, since the quantitative prime number theorem makes changes of w over each packet o(1/H) and FOUR-117 gives the full growth of the maximum. On RH the record is 5/27.

Send each label bit by a 4m-step triangular slope cycle from 1/2 through 1/2±c to 1/2∓c and back to 1/2, with orientation chosen by the bit. Take c=1/6 before the flag and 1/2 after. Round slopes to denominator ≤ℓ+8 and emit successive floor differences of their sum. A full cycle adds an integer. All fixed unbalanced words eventually disappear by rational capture. The limiting local law is the uniform mixture on [1/2−c,1/2+c], independent of the transmitted labels. Thus there are no constant triples on RH. Off RH each has frequency 1/6.

For robust readout insert a pilot before each cycle. With D=2ℓ+8 emit floor differences for D steps at slope 1/2, then 4D at 1/2±1/(2D), then D at 1/2. On positions 2 through D−1 in the middle segment the two orientations give exactly complementary alternating patterns. Under any substitutions of upper Banach density below 1/2, the majority therefore recovers all sufficiently late bits. The pilot has density zero and preserves eventual balance. This error assumption controls all sufficiently long intervals. It is stronger than an error bound just on prefixes.

Lift the slope label nearest to its preceding estimate and the value label nearest to the preceding estimate advanced by H times the preceding slope estimate. Prediction errors eventually stay below one apart from a fixed affine ambiguity 2A+2Bk. Interpolation therefore gives the full Mellin readout of FOUR-125 with at most an extra real pole at 1/2 and a holomorphic discrepancy. Every nontrivial zero and multiplicity survives. Even though the emitted length is asymptotically sublinear in the last square index, the short replay has substantial overhead. In cycle.json and pilot.json, 33 packets through k=2854 gave 277272 and 360000 bits respectively. The finite lifts slipped by about six units at unit gain. All label bits decoded correctly. See CYCLE.md for precise quantifiers and controls.

### FOUR-206–208 · Prefix errors and identical frequencies

A separate version fixes the same public slope range for every message. All noiseless messages now have **identical limiting frequencies of every finite word**, with eventual balance at every fixed length. Nevertheless the orientation of the cycle can carry an arbitrary bit. Its two possible outputs are complementary except next to integer cumulative slopes. The tie density is O(ℓ^−1/2). Indeed two ties at distance at most √ℓ/10 force every intervening slope to round to the same rational by capture. At denominator q these sites lie near fractions in intervals of radius O(1/(qℓ)). Summing over small denominators and counting longer gaps gives the bound.

Use cycle j with ℓ=bit_length(j). End epoch e at cycle 2^(e²), repeating message bit 1+ord₂(e) throughout the epoch. Every bit is revisited infinitely often. Earlier epochs occupy a vanishing fraction at each endpoint. Thus **any upper natural density of substitutions strictly below 1/2** leaves the closer orientation template correct in every sufficiently late epoch. At half, alternating the assignment of disagreements makes two messages ambiguous. This variant handles prefix density with unbounded delay. Feeding it the phase labels of FOUR-202 retains all nontrivial zeros in the limit while giving a uniform slope mixture on [0,1] unconditionally if c=1/2. This illustrates the distinction between local frequencies and recoverable positional information. See EPOCHS.md. The full-range templates at ℓ=128 differed in 65670 of 65792 positions in epochs.json.

### FOUR-209–212 · Open implications and earlier constructions

**FOUR-209.** The decisive missing estimate can be stated with one signed integer prefix sum. Establish 343 S(N)²≤12 N³ independently for every sufficiently large N. Equivalently it would suffice to give fixed ε>0 and one fixed balanced word whose count in FOUR-185 through arbitrarily large K is at most K^(1−ε). The derived implications from those bounds to ordinary RH are unconditional. Neither bound has been established independently here. The checks through 2^23 concern the signed record, while the binary balance replay reaches 2895 sites.

**FOUR-210.** For the original unswept and unrounded half-gain clock, whether 37 or 73 recur on RH remains unresolved. FOUR-172 leaves equality in the width test. FOUR-177 bounds counts for a swept clock and FOUR-180 excludes late hits for a captured clock. Neither alters the conclusion for the original.

**FOUR-211.** A preliminary version of FOUR-180 used the nearest multiple of 1/d!, increasing d slowly. For instance take d maximal with d!≤√j and keep the same guard. Each fixed rational threshold is eventually on every grid. Its capture radius is ≥1/(2√j), and the rounding error tends to zero. The fixed-word argument and spectral limit therefore still work, with o(J) accumulated error. The bounded-denominator rule gives a simpler O(√J) accumulated estimate.

**FOUR-212.** An earlier binary receiver used |w_k|/(1+|w_k|) rounded to denominator ≤bit_length(k) before cumulative floor differencing. On RH the raw slope is at most 5/32, hence the rounded slope is at most 1/2 and 11 is absent. The recurrent slope range is [0,M/(1+M)] for M the supremum of the absolute trace in FOUR-189, by the same capture argument and the trace's mean zero. Off RH both signs have unbounded extrema by FOUR-157 and the step change tends to zero. Thus every open interior slope interval gets arbitrarily long visits, giving every balanced word by rotation, with eventual exclusion of each unbalanced word by FOUR-186. The signed fold of FOUR-185 replaces this version because it preserves the signed trace on RH and gives a counting exponent off RH. Both preliminary variants here are analytic constructions without a separate finite replay.
