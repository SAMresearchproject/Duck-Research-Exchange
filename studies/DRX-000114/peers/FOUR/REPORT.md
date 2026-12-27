# Which speaker answered first?

Can a stereo click change its timing while **every static pan setting** keeps exactly the same power spectrum? Yes. Put one unit click in the left speaker at sample 2. On the right, play amplitudes 1 and 2 at samples 0 and 1, or 2 and 1 at samples 3 and 4. In the first pair the right channel leads. In the second it trails. Each real weighted sum in the second experiment reverses the first in time. Reversal preserves Fourier magnitude. Delay the right speaker by one sample before adding at equal gain. The first sum now has energy 1²+3²=10 and the second 1²+2²+1²=6. Total energy is the sum of squared sample amplitudes. A single delay changes what the meter can tell us.

**The larger answer.** For two real tracks lasting N+1 samples, knowing both individual power spectra and their mono sum leaves at most one global choice of cross-correlation direction. One carefully chosen extra power reading resolves it. For stable linear recovery of all N lag differences, the best N frequencies are equally spaced inside the half-circle. A single real filter can turn the right channel by a quarter cycle at every one of them without amplifying any frequency. The shortest such filter spans 2N−1 samples on either side of its center if the turn always goes the same way.

Let the meter reverse its sign at selected frequencies. Nothing is saved until **2,309 bins**, when the radius falls by one sample. At **4,619 bins** it can first fall by two. The record jumps straight from two to four at **6,692,786,099 bins**. The possible savings grow without bound but extremely slowly. These thresholds come from the prime factors of the grid size. They measure filter radius in samples. Computational cost and perception are separate questions.

A live mixer can leave the left track untouched. The largest required delay for a positive quarter turn then has an exact minimum of 3N samples for odd N≥3 and 3N+1 for even N.

For repeating music, see “What changes when the clip loops?” A ten-tick rhythm can hide two independent timing choices in the same three spectra. At 24 ticks the uncertainty can reach four independent choices, giving 16 distinct loops. The graph there tells which harmonics to measure.

Keywords: stereo phase, mono compatibility, impulse response, cross-correlation, finite filters, time reversal, delay, FIR quadrature, sine transform, cyclotomic polynomial, Fejér interpolation, SAM turn, cyclic rhythm, binary phase retrieval

**Reading paths**

|If you want to…|Go to|Result IDs|
|---|---|---|
|Reproduce the effect with delayed copies|Try the three-bin filter|FOUR-01, 17, 37|
|Determine exactly what the spectra reveal|The two possible directions|FOUR-03–05|
|Choose a tone for quantized clicks|When one fixed SAM turn works|FOUR-07–10, 38–48|
|Measure the timing of a repeating pattern|What changes when the clip loops?|FOUR-49–59, 61–63|
|Understand the optimal frequency grid|How to hear direction with a meter that has finite precision|FOUR-11, 13|
|Follow the filter length proofs|Why the radius records have these sizes|FOUR-12, 14–16, 21–33|
|Design the zero-left-delay version|Can the left speaker play immediately?|FOUR-34–36|

## Starting question

Run 114 target.md asks “What can mathematics discover about music, and what new mathematics can music lead us to?” The FOUR invitation was to follow a musical question outside pitch, rhythm and instruments. I started with the timing of stereo transients under identical left, right and mono spectra. The energy example raised a broader question. What information does a delay recover for arbitrary finite signals? Fixed-tone failures led to quantized clicks, and the need to avoid weak responses led to the grid and filter problem. The question changes again when a repeated pattern has only discrete harmonic lines.

## The two possible directions

Model a common input impulse and two real responses L,R supported on samples 0,…,N with N≥1. Equivalently these are two short audio buffers with a common time origin. At angular frequency θ radians per sample set z=exp(iθ), L(z)=Σ L_j z^j and similarly for R. A delay d multiplies R by z^d. The positive exponential fixes our sign convention. The meter reads squared modulus, the power at a single frequency. Each sampled frequency is called a bin. Assume exact spectra over a full period for L, R and L+R. This is finite data because each power is a polynomial of degree at most N in cos θ and N+1 distinct cosine values suffice.

Write P=|L|², Q=|R|² and C=conj(L)R=S+iA. A Laurent polynomial permits negative as well as positive integer powers. The coefficients of C in this form are the cross-correlations c_k=Σ L_j R_{j+k}, taking out-of-range entries as zero. The observation target is C, hence every relative lag. A common delay or polarity reversal leaves all these readings fixed, so the individual waveforms can still be ambiguous.

For k>0 define b_k=c_k−c_{−k}. The first sum measures how strongly the right track matches the left k samples later. The second measures the opposite timing. Their difference changes sign on reversal.

The mono power gives 2S=|L+R|²−P−Q. Thus a static mix with real gains a,b carries only a²P+b²Q+2abS. Yet the missing quantity satisfies

    A² = PQ−S²,       A(θ)=Σ_{k=1}^N (c_k−c_{−k}) sin(kθ).

**Only one global sign is missing.** If another pair gives B instead of A, then (A−B)(A+B)=0 identically. Finite Laurent polynomials have no zero divisors (multiply by a power of z to use ordinary polynomials). Equality on the whole circle is polynomial identity since a nonzero polynomial has finitely many roots. Thus B=A everywhere or B=−A everywhere. Simultaneously reversing the two buffers realizes the latter because each becomes z^N times its conjugate. There is one possibility exactly when A vanishes identically. Treating the signs in separate frequency bins as independent would miss this constraint.

## One chosen observation or N fixed observations

Delay the right track by d samples and measure M_d=|L+z^d R|². Then

    D_d = (P+Q+2S cos(dθ)−M_d)/2 = A sin(dθ).

For d=1 any interior angle 0<θ<π with PQ>S² determines the sign there, hence the entire cross-correlation. To construct it, write A=sin θ H(cos θ). The identity sin((k+1)θ)=2 cos θ sin(kθ)−sin((k−1)θ) makes H a real polynomial of degree at most N−1. Take a polynomial square root of (PQ−S²)/(1−cos²θ), choosing its sign at the observed point. For example recover coefficients from the leading term downward by squaring, each new coefficient entering linearly with twice the leading coefficient. For H=0 no delayed observation is needed.

**Sharp fixed design.** For arbitrary real responses, N preassigned interior frequencies with distinct cosines suffice at delay one. At least one escapes the roots of every nonzero H. Conversely, for fewer than N preassigned frequencies, even with individually chosen integer delays, take H(x) equal to the product of x−cos θ over those frequencies. Expand sin θ H(cos θ) in the first N sines (the recurrence gives successive degrees with nonzero leading coefficients). Set L=1 and take those sine coefficients as R₁,…,R_N with R₀=0. This realizes that nonzero A. Its reversed pair gives identical static data and identical powers at every selected probe, since A vanishes there. Thus one adaptive observation suffices in the worst case while N fixed ones are necessary. This counts extra scalar power readings after static spectra are known.

## A grid with full sensitivity

Take θ_j=(2j−1)π/(2N), j=1,…,N. A delay of N samples gives sin(Nθ_j)=(−1)^(j−1), cos(Nθ_j)=0. The two possible powers differ by 4|A(θ_j)|, the largest possible with unit gains and any delay at that frequency. No smaller positive integer delay can reach this at all N distinct interior angles since cos(dθ) has just d interior roots. A musician can use the same delay setting throughout and read the single bin maximizing PQ−S² if the static spectra are already available.

## How to hear direction with a meter that has finite precision

Small contrast at one frequency can make the exact sign test hard to use. Allow a real finite filter T on the right channel with |T|≤1 at every frequency. Negative time indices are relative to the left track and can be implemented by adding a common buffer delay. The extra meter reads M=|L+TR|². The linear data are

    D=(P+|T|²Q+2S Re T−M)/2 = (Im T) A.

Assume errors bounded in Euclidean norm on D after subtraction. The design criterion now concerns **linear recovery of the lag differences b** directly from the measured vector D. The Euclidean norm is the square root of the sum of the squared entries. This also describes the contrast between a signal pair and its reversal, whose raw mixed power vectors differ by 4D. Errors in a model of human hearing are outside this criterion.

### Sharp stability bound and its only frequency grid

With N bins write D=Wb, where W_{jk}=h_j sin(kθ_j), h_j=Im T(θ_j), 1≤j,k≤N. Normalizing b to length one lets us ask how much signal survives in the least favorable direction. Even allowing different filters for each bin, the smallest squared gain over all unit b satisfies

    min ||Wb||² ≤ (N+1)/2.

Equality requires, up to permutation and folding into [0,π], θ_j=jπ/(N+1) and |h_j|=1 throughout. These conditions suffice. At equality the right track is rotated by a quarter cycle in one direction or the other, since a complex number with |Im T|=1 and |T|≤1 is +i or −i. Any b can arise by using a unit impulse at left, so the worst direction is physically available in this buffer model.

Put m=N+1. The minimum is bounded by the weighted average of the squared column lengths with weights m−k. At each angle,

    Σ_{k=1}^{m−1} (m−k) sin²(kθ) = (m²−|Σ_{r=0}^{m−1} exp(2irθ)|²)/4

by expanding the square. Summing N rows and dividing by Nm/2 gives the bound. Equality forces full sensitivity and a vanishing geometric sum in every row. Repeated rows up to sign would lose rank, so the indicated grid is forced. On this grid the sine columns have inner products (m/2) times the identity by summing the complex exponentials on all 2m roots and pairing reflected terms. Thus lag error is at most √(2/m) times data error, sharply. Also the largest power gap across bins is at least 4√(m/(2N)) ||b||, sharply since the square matrix maps some b to a constant vector.

For N>1 no pure integer delay achieves this optimum. Unit sine at the first grid angle gives zero sine at twice that angle. With increasing delay d, choosing the nearest odd half-multiple of π/d to each grid angle does approach it. Deviations are ≤π/(2d), so after correcting row signs the matrix error in Frobenius norm is at most π√(N Σ_{k=1}^N k²)/(2d), also bounding any loss of minimum gain by the triangle inequality. The earlier half-grid with d=N already has orthogonal columns of squared lengths N/2 except the last of length N, by the same cosine summation on shifted roots.

## Try the three-bin filter

A filter tap is a delayed copy multiplied by a gain. To reproduce a quarter turn at three bins, use the following taps. The proof is in “Why the radius records have these sizes.” For four-sample stereo buffers use N=3, bins π/4, π/2, 3π/4. At sample rate f these are f/8, f/4, 3f/8 Hz. Set

    a₁=(1+√2)/2,  a₃=(3√2−2)/8,  a₅=(2−√2)/8.

Delay the left channel five samples. For the right, add a_k/2 times the difference between the copy delayed 5+k and that delayed 5−k for k=1,3,5. Record the entire filtered tail. Call the mixed power M. The three power readings after mixing give D=(P+Q−M)/2 there. Recover b_k=Σ_j D_j sin(kjπ/4)/2 for k=1,2,3. A two-sample delay alone loses the middle bin.

SAMcalc at 100 fractional trits encloses each filter sensitivity in [0.999999999999999,1.000000000000001] after display rounding. FOUR_GRID encloses 2I entrywise within 10^−44 on the real part. FOUR_BLIND returned INVERTIBILITY_UNRESOLVED with control_outcome COMPLETED_AS_DECLARED. The zero middle row explains the singularity. An initial transcription used 3(1+√2)/8 for a₁, giving sensitivities near 0.787,0.698,0.787. The kernel expansion at k=1 actually contributes (7+1)/16 times (1+√2), hence (1+√2)/2. The erroneous draft was retained and corrected before native submission.

### A live example you can reproduce

Use a signed four-sample pair. The section on SAM turns explains why a single seemingly useful tone misses this pair. Keep L=(1,0,1,1) unchanged. Feed R=(1,1,−1,1) through five delayed copies and sum with L. Only the following coefficients are nonzero.

|Delay in samples|1|3|5|7|9|
|---|---|---|---|---|---|
|Right gain|√2/8|(√2−1)/4|−(√2−1)/4|−(1+√2)/4|(2+√2)/8|

Record all 13 output positions, including the tail. Reverse both input tracks and repeat with the same filter. Here is what the meter reads, rounded to six decimals.

|Frequency as fraction of sample rate|Left power|Right power before filter|Mixed power|Mixed power after reversing inputs|
|---|---:|---:|---:|---:|
|1/8|3|1.171573|7.343146|1|
|1/4|1|4|1|9|
|3/8|3|6.828427|1|18.656854|

At the middle frequency the same two motions either largely cancel or reinforce. The three original values D=(P+Q−M)/2 are (√2−3, 2, √2+3). Reversal negates the whole vector. The native solve FOUR_MIXER returned CERTIFIED_SOLVE with both lag vectors (2,−3,0) and (−2,3,0) enclosed to widths below 10^−40. Run python3 -B mixer.py for SAMcalc convolution and meter readings, and python3 -B readmix.py to extract the enclosures from MIXER.return. Compare mixer.out and readmix.out. MIXER.json is the live-service input.

## When one fixed SAM turn works

A message from the vibrating-string investigation (THREE) on decoding a binary mass chain by modular arithmetic prompted a change of question. If amplitudes are quantized, can the same fixed frequency work without first reading the data? In the Substrate Accumulation Model (SAM), one receiver weights earlier inputs by the cosine of their accumulated rotation. See Foundations of SAM-Native Arithmetic rev5 pp. 2–3. Here that angle selects a measurement frequency. Set θ=arccos(1/3), the positive principal angle with the same cosine as the SAM step (opposite sine). Folding frequencies back to [0,π] only changes the sign convention for the sine. In this section a signed trit means one sample from {−1,0,+1}.

**One fixed frequency for every bounded integer class.** Assume samples are integers in [−B,B], B≥1. Choose any positive integer k with 3^k>2NB² and use kθ with a one-sample right delay. The static spectra and this one scalar always determine C. For binary samples 0,1 the condition improves to 3^k>N.

Indeed put x=2cos θ and F₁=1, F₂=x, F_{j+1}=xF_j−F_{j−1}. Then sin(jθ)=sin θ F_j(x). Each F_j is monic integral of degree j−1. The polynomial

    J(x) = Σ b_j F_j(x),    b_j=c_j−c_{−j}

equals H(x/2) above. Its leading coefficient is the last nonzero b_j, bounded by 2(N+1−j)B² since each summand is a two-by-two determinant. For 0,1 each determinant has magnitude at most one. From the inherited recurrence u₀=u₁=1, u_{k+2}=2u_{k+1}−9u_k, one has 2cos(kθ)=2u_k/3^k. Reducing the recurrence modulo 3 shows that after u₁ the residues alternate between −1 and +1. Thus no factor of 3 cancels. This excludes sin(kθ)=0. At a rational root in lowest terms the denominator must divide the leading coefficient, by clearing denominators and reducing modulo the denominator. Hence J cannot vanish there unless identically zero. The same argument works at k=1 whenever b_N≠0 for signed trits because |b_N|≤2. Only exact readings are claimed here. A nonzero J at k turns has magnitude at least 3^(−k(N−1)) by clearing denominators, potentially very small.

### Where one turn loses the answer

These two pairs have A≠0 as a function but A(θ)=0 at the basic SAM angle. Every delayed real mix at that one frequency agrees with the reversed pair, however large the delay. Changing the observation frequency is essential.

|Alphabet|L in time order|R in time order|Nontrailing b entries|J(x)|
|---|---|---|---|---|
|Signed trits|1,0,1,1|1,1,−1,1|2,−3|2−3x|
|Binary|001011100|100001011|1,1,3|3x²+x−2|

At x=2/3 both vanish. The second turn gives x=−14/9 and escapes both. The two examples first occur at lengths 4 and 9 respectively in the finite search in directions.out. Length counts the entire shared buffer including any padding. An all-zero channel always gives A=0. For every other word we can flip the sign to make the first nonzero sample positive. No such word vanishes at the chosen angle. A nonconstant word polynomial with leading coefficient ±1 would have to contain 3z²−2z+3 as a factor over the rationals, impossible by the primitive polynomial lemma (this quadratic has negative discriminant and leading coefficient 3). A nonzero constant is immediate.

The search computes the real and imaginary parts divided respectively by 1 and sin θ, both scaled by 3^N. Dividing the resulting integer pair by its greatest common divisor and normalizing its sign gives the bin key. Two words share a key exactly when A(θ)=0. Only one representative per bin is needed because identically zero cross imaginary part is transitive among nonzero words. The rational function R/L then equals its own value under z↦1/z, and such ratios are closed under products and inversion. The search compares all later words to that representative until the first nonzero lag difference. At each completed shorter length the last column is the number of bins.

### The next turn changes the shortest hidden signal

At the second SAM turn, 2cos(2θ)=−14/9. The first signed trit pair with directional information invisible at this tone now takes **16 samples**. Here + and − are unit clicks of opposite polarity and 0 is silence.

    L   0+00+0-00+---+-0
    R   +00+0++0-+----+-

The nontrailing lag differences are (4,1,−1,−4,9). Expanding with the monic sine recurrence gives

    J(x)=(9x+14)(x−1)(x²−x−1).

Thus the same pair is blind to reversal at the second SAM turn and at frequencies with periods six and ten samples, since 2cos(π/3)=1 and 2cos(π/5)=(1+√5)/2. It separates at turns one and three. A detector can therefore miss direction at several different frequencies.

**Exact search.** If the two supports have different centers (midpoints of the first and last nonzero indices), one extreme lag extends farther than the other. The last nonzero lag difference is then ±1, excluding a root of denominator nine. So trim zeros at each end and center the two words on the same point. Their trimmed lengths have equal parity. Negate each nonzero signed word if necessary to make its first nonzero entry positive.

Put D=√−2, α=1+2D, β=1−2D. Then αβ=9 and α/β=exp(2iθ). For length l compute E=Σ w_j α^j β^(l−1−j). This is the response times β^(l−1). Padding both ends by one position multiplies E by 9, preserving direction. Thus proportionality of the two integer coordinate pairs of E is precisely the single-frequency condition for centered words. No E vanishes, since evaluation modulo 3 at D=1 leaves the first nonzero endpoint times a unit.

To avoid storing every word at once, set D to a root of D²+2 modulo 9^K with D≡4 modulo 9. The implementation finds this root by enumeration. Then α is divisible by 9 and β is a unit. E divided by its conjugate modulo 9^K depends only on the first and last K digits. The denominator is a unit by the final nonzero digit. Equal directions must have equal keys by cross multiplication. Within each key, complete the middle digits and sort by exact slope, normalizing the sign to place each vector in one half-plane. Adjacent equal slopes are checked for a nonzero b. Transitivity of the all-frequency relation makes this sufficient. Words up to length 32 have coordinates bounded by 32·3³¹, fitting signed 64 bits and their cross differences in signed 128 bits.

Run with a C++17 GNU compiler supporting OpenMP and 128-bit integers. No engine service is required for the enumeration.

    g++ -std=c++17 -O3 -fopenmp turn.cpp -o turn
    for n in 14 15 16 17 18 19 20; do ./turn "$n"; done
    python3 -B witness.py
    g++ -std=c++17 -O3 -fopenmp binary.cpp -o binary
    for n in 24 28 30 31 32; do ./binary "$n"; done

Each length includes all shorter trimmed lengths of the same parity. Signed runs use K=5, binary K=8. The words column counts normalized words. Excess counts words beyond the first in each direction class. Novel adjacent counts inequalities of full lag data between adjacent equal slopes, not total unordered collisions. The order of tied rows and sample printouts can vary. The first signed run is recorded in search.md. Runs 15–20 are in turn.out, with respective novel adjacent counts 0,2,8,10,25,30 on this build. Lengths 14 and 15 cover all shorter possibilities. The two length-16 witnesses in turn.out have opposite b vectors. The independent SAMcalc recurrence in witness.py reads those witnesses from turn.out and returns zero only at turn two among the first three turns (witness.out).

No binary miss occurred through length 32. The two largest runs cover odd and even lengths with 715,827,883 and 1,431,655,765 normalized words respectively. They recorded 1,667,230 and 2,669,162 excess words and zero novel adjacent comparisons (binary.out). A binary miss beyond this range remains open.

### Several SAM turns as one test

Use distinct positive turn numbers in a set T with a delay of one sample. Their rational x values are all distinct because their reduced denominators are different. If a nonzero J vanishes at all of them, the primitive linear factors 3^k x−2u_k for k in T have product dividing J over the integers by the primitive polynomial lemma. With j the last nonzero lag difference, this gives

    j≥1+|T|,      3^(Σ_{k in T} k) ≤ |b_j| ≤ 2B²(N+1−j).

For binary signals replace 2B² by one. This is useful when accessible tones are limited to early turns. For example, turns one and two together suffice for signed trits in buffers of length ≤16 by the bound (j≥3 and 2(16−3)<27), even though each can fail alone there.

### Longer guarantees from energy and orientation

Put n=N+1 and q=3^(Σ T). We can strengthen the simple coefficient test without searching all words. Suppose j is the last nonzero lag and swap tracks to make b_j positive. A miss forces b_j≥q.

**Signed case.** For samples in [−1,1] one always has b_j≤4n/3. Split the sequence of vectors (L_i,R_i) into chains by step j. Rotate the vector at chain position a by −a quarter turns. Successive dot products then sum to b_j. Dot products three positions apart sum to −b_{3j}=0. Rotation preserves the coordinate bounds. For numbers in [−1,1],

    1−xz ≤ (1−xy)+(1−yz)

since the difference is multilinear and nonnegative at the eight corners. Apply twice per coordinate to steps of length three. The two-coordinate loss on each such step is at most the sum of the three successive losses. Each successive loss is used at most three times, so when n≥3j,

    2(n−3j) ≤ 3[2(n−j)−b_j].

If n<3j the ordinary bound 2(n−j) is already smaller than 4n/3. Thus turns one and two together suffice through **20 signed samples**, since 4·20/3<27. This also holds for any alphabet scaled from trits by a common nonzero gain.

**Binary case.** For odd q≥3 the selected tones cannot miss any length-n binary pair with nonzero A when n≤2q. For j>n/2 the ordinary bound is below q. For j=n/2, equality at n=2q would require all q determinants +1. Such a determinant requires first vector (1,0) or (1,1), second vector (0,1) or (1,1). The overlap at (1,1) requires care. In this case q is odd. The argument below addresses this boundary separately.

For j<n/2 the circular sum of determinants at step j is b_j−b_{n−j}=b_j. Subtract (1/2,1/2) from every vector. The circular sum is unchanged by telescoping. Each determinant is now ≤1/2, giving n≥2q. Equality forces each step to be a positive quarter turn between centered corners. Every cycle length must be divisible by four, impossible for n=2q with q odd.

At j=n/2 write the paired vectors as v_i,w_i for 0≤i<j. All det(v_i,w_i) must be one. For i<k every det(v_i,w_k) is nonnegative from the listed possibilities. Their sum is the sum of all b_l for l>j, hence zero. This forces v_i=w_k=(1,1) whenever i<k. For j≥3 the middle pair would then have zero determinant, a contradiction. For turns one and two this first gives **54 binary samples**.

### What a coefficient screen missed

As an independent diagnostic, enumerate possible integer J in the sine basis as multiples of (3x−2)(9x+14)=27x²+24x−28. The highest coefficient of the multiplier is bounded by the remaining lag cap divided by 27. Descend recursively, using xF_j=F_{j−1}+F_{j+1} with F₀=0 in the monic convention. Discard candidates violating |b_j|≤2(n−j). For n=17,18,19 there are 1,4,13 candidates respectively after choosing positive leading sign. Each fails an energy test. On any shifted grid of m≥n equally spaced frequencies the mean of |A| is at most n by |A|≤(P+Q)/2 and discrete orthogonality. SAMcalc encloses the sine table at 36 trits. The program uses a lower bound from integer midpoints widened by the full interval widths. At n=20 the ninth candidate (3,−2,2,−3,27) survives the tested grids, but the three-step inequality excludes it. Passing the energy test does not imply that any signals realize the coefficients.

An initial binary extension used a variance allowance n/4 on shifted grids. Subtracting a constant affects nonzero readings on such grids, so those exclusions were discarded. On a zero-offset grid of m≥n bins, deleting the DC contribution leaves energy per binary channel at most m/4 because a word of weight w contributes w−w²/m. The circular proof above gives the binary result directly. Run python3 -B lattice.py to reproduce the signed check (lattice.out). The interrupted draft lattice_initial.py and its output are retained only to identify the mistake.

**One further binary sample.** In fact n=2q+1 also cannot miss for odd q≥9. First consider j≥q. The cap n−j forces j=q or q+1. Pair v_i at sample i with w_i at i+j, for t=n−j pairs. At least q pairs have determinant +1. If j=q, the sole possible shared site of the two lists is harmless. For i<k the cross term det(v_i,w_k) contributes to lag j+k−i, so all these terms sum to zero. Among q good pairs divide the first vectors into (1,0) and (1,1). Within either group each such cross term equals one, and cross terms between good groups are nonnegative. Thus the total is at least

    binom((q−1)/2,2)+binom((q+1)/2,2)−q > 0,

since at most one other pair can contribute negatively with the q chosen ones. Contradiction.

If j<q, the circular sum equals q, just half a unit below its maximum. The centered corners therefore make positive quarter turns except for one step of zero determinant. A complete cycle of positive turns is impossible at odd length. There is just one cycle, and since n≡3 modulo four the exceptional step must be an opposite turn. In cycle order beginning just after that step the corners are consecutive positive turns for n positions. The circular sum at r steps in that order is

    [(n−r) sin(rπ/2) + r sin((r−n)π/2)]/2.

For 0<r<n exactly one sine is nonzero. Every nonzero time lag thus has a nonzero circular sum since the cycle is single. But at time lag q it equals b_q−b_{q+1}=0. Hence the first two SAM turns suffice for binary buffers through **55 samples**.

## What changes when the clip loops?

The investigation of direction in binary rhythms (TWO) suggests a useful distinction. In a finite clip recorded with its full tail, the cross-correlation has at most one unresolved sign. When a loop repeats and only its harmonic lines are measured, several independent signs can survive. This section counts **extra single-bin delayed power measurements after the static powers are known**. The left track is a single unit marker at tick zero, and the right is an unknown P-tick pattern. Positions are measured relative to the marker. Leading and trailing silence now meet at a seam.

### Why the answer splits

Write R(z)=Σ R_t z^t, now only at z^P=1. The right power gives |R|, and the mono power gives Re R=(|1+R|²−1−|R|²)/2, leaving one possible sign of Im R per conjugate pair. One tick of delay separates the two choices at any nonreal bin with nonzero imaginary part. With unrestricted real entries every choice is realized by inverse Fourier transformation. At worst this takes floor((P−1)/2) additional bin readings.

For rational entries group the nodes by exact order d dividing P. The order is the smallest positive d with z^d=1. In a P-tick loop the kth harmonic has order P/gcd(P,k). The primitive roots of order d have the same irreducible polynomial Φ_d, the dth cyclotomic polynomial. Within an order, agreeing at one primitive root implies agreement at every primitive root by rational polynomial divisibility. So two candidate patterns must agree or be complex conjugate throughout that order. Conversely the independent choices are all rational by the Chinese remainder theorem for the factors Φ_d of z^P−1. Orders 1 and 2 are real. The worst-case number of readings is therefore the number of divisors d>2, attained by a single off-center hit at position one for P≥2. For binary entries the requirement that the reconstructed pattern consist only of bits can link the signs.

### Binary loops on prime-power clocks

At P=p^a the rational upper bound is attained even for binary patterns. For each 1≤k≤a with p odd, put a signed function on residues modulo p^k, +1 at p^(k−1), −1 at its negative, zero elsewhere. Lift by repetition. This function has exactly the order-p^k frequencies, since its multiplier is a sine at a pth root which vanishes just when the frequency index is divisible by p. Every tick in its support has exact p-adic valuation k−1 (the highest power of p dividing the tick is p^(k−1)), so the supports are disjoint. For p=2 use k≥2 and ±2^(k−2), giving a sine on fourth roots and again disjoint supports. Add the functions with independently chosen signs and take the positive entries as hits. Then R_t−R_{−t} is the signed sum, while R_t+R_{−t} is its fixed support indicator. For odd p there are **a** independent bits, one per exponent. For p=2 there are **a−1**.

At P=8 use **both** 1 and 5, or both 7 and 3. Independently add either 2 or 6. The four loops have identical static powers. The second harmonic sees the choice between the two pairs, since the pair pattern repeats every four ticks. The fundamental sees whether the extra hit is at 2 or 6.

### Squarefree clocks and an exact graph decoder

Suppose P is the product of w distinct primes, w≥1. For a binary pattern put h(t)=R_t−R_{−t}. Decompose h=Σ h_d by exact Fourier order. These are rational vectors, obtained by projecting onto the primitive dth roots. Call an order active when h_d≠0. For a chosen set of active orders A, flipping their imaginary signs replaces R by

    R' = R − h_A,     h_A = Σ_{d in A} h_d.

**The flip works exactly when h_A is integral.** Necessity follows from R,R' integral. Conversely an integral R' has the same sum and sum of squares as R by the static observations and Parseval. Thus Σ R'_t(R'_t−1)=0. Every summand is nonnegative for integer entries, so every entry is a bit. This uses the binary moment identity also noted by TWO in the rhythm exchange.

View the clock via its prime coordinates. The order d projection is the product of averaging in the coordinates outside d and subtracting the average from the identity in the coordinates inside d. This follows directly from the product Fourier basis. Each entry therefore has denominator dividing P. For a prime p|P hold all choices on other axes fixed, giving two orders d and pd with p not dividing d. Their sum as projections removes the p denominator. Join d to pd when the d part has a denominator divisible by p in any entry after reduction. Equivalently the pd part has such a denominator. Both vertices are then active.

To see that no cross-pair cancellation has been missed, apply the specified projections on the other coordinates to h_A. Their denominators are prime to p, so if h_A had no p denominator, each isolated pair would have none. Conversely integrality at every prime suffices. Thus the feasible flip sets are exactly unions of connected components. The graph is determined by the static observations. For each active order, either choice of its imaginary sign gives h_d up to a global minus, preserving denominator tests. One may find a starting feasible pattern by finite enumeration. There is also a direct way to orient the graph. Let s(t)=R_t+R_{−t}, known from Re R. Choose either sign at the first vertex and proceed along a spanning tree. On a linked pair d,pd choose the relative sign so that the projection of (s+h)/2 onto the pair has no p denominator. Changing the second sign changes that projection by ±h_{pd}, whose denominator includes p, so at most one choice works. A binary source and its reflection provide the two starting orientations. At p=2 it matters that we divide by two before this test. Checking only that h_d+h_{pd} is integral could accept both relative signs. One bin from each component is sufficient and necessary in the worst case even for adaptive questioning, since unqueried components can still be flipped.

### Sharp bound for squarefree clocks

There are at most **2^(w−1)** independent bits. First, the integral component sums have disjoint supports in time. They are mutually orthogonal by disjoint frequency support. Their squared norms sum to Σ h(t)²=Σ |h(t)|, while at each tick the sum of squares of their integer entries is at least the sum of their absolute values and hence at least |h(t)|. Equality forces at most one nonzero component at each tick, of value ±1.

Identify each order with its subset of prime coordinates and choose the lexicographically largest subset in each component, in one common coordinate ordering with 1 larger than 0. No two such leading subsets can be complements. Otherwise project the pointwise product of those two components onto the full-order space (subtract the average on every axis). All terms except the leading pair disappear. At the first coordinate where either subset has decreased it loses a one, and the other cannot gain a one there. That product is independent of this coordinate. The leading product survives because its two nonzero factors use disjoint coordinates and have zero means on their respective axes. This contradicts the zero pointwise product. Counting complementary pairs gives the bound.

For sharpness choose an odd prime p among the factors with (p−1)/2≥2^(w−1), and choose the other primes different from 3. For each subset of the other coordinates reserve a different opposite pair ±a modulo p. Take the signed difference of their indicators and multiply by a zero-mean even trit function on every selected other coordinate. At 2 use (1,−1), and at odd primes ≥5 use +1 at ±1 and −1 at ±2, zero elsewhere. On unselected axes use the constant one. The products are odd under reflection, have disjoint support by the reserved pairs, and each has exactly one order, the product of p with the selected primes. As on prime powers take the positive entries of any independently signed sum. This attains the bound for every w. If 3 is among the other primes, a sufficient larger supply is two reserved pairs per subset. When 3 is selected use an odd difference on that coordinate and an even difference of opposite-pair indicators on p, with the other factors unchanged.

For example at P=10 use signs + at residue 1 and − at 4 modulo 5 for the first component. Use signs + at 2 and − at 3 modulo 5 times (−1)^t for the second. The positive positions are {1,2,3,6}. The four patterns obtained by independent component reversal have identical static powers and require both an order-five and an order-ten reading.

### Try two ten-tick patterns

Use the letter x for a hit and a dot for an empty tick. Keep the marker on the first tick.

    marker        x.........
    two choices   .xxx..x...
    one choice    .x........

Here “two choices” means two independent yes/no decisions. In the four-hit pattern, flip the hits 1,6 to 4,9 or flip 2,3 to 7,8 or do both. All four loops preserve left, right and mono powers at every harmonic. Delay the right by one tick. Check the fundamental for the second flip and the second harmonic for the first. In the one-hit pattern the hit can be at 1 or 9. Either harmonic distinguishes them.

FOUR_LOOP applied (I+shift₅)/2 and (I−shift₅)/2 to h. For an odd ten-tick function these extract orders 5 and 10, since the real orders vanish. For the first pattern the two outputs are integral and supported on {1,4,6,9} and {2,3,7,8} respectively. For the second both have half-integer entries, linking the orders at prime two. Run python3 -B loop.py to build LOOP.json and python3 -B readloop.py to read LOOP.return. Compare readloop.out.

### Extension to cube-free periods and sharp counts by exponent pattern

For P≥2 with no prime cube divisor the same independent-bit description holds. Here a cube-free period has no prime factor raised to a power of three or greater. The following local argument starts from any one feasible binary candidate, obtainable by finite enumeration if necessary. Fix p^a exactly dividing P, and a divisor d of the remaining part. Hold all other prime-power orders fixed at d. Projection onto an exact prime-power order p^j is the difference of averaging onto periods p^j and p^(j−1), with just the constant projection at j=0. In particular the projections on the other axes have denominators prime to p. The same isolation argument as before shows that the integrality condition at p can be tested separately on the fiber

    d, dp, …, dp^a.

Call a subset of a fiber allowed when the sum of its projected vectors has denominators prime to p. The whole fiber is allowed. Thus allowed sets are closed under complement and under disjoint union. On at most three elements this implies closure under intersections. Two sets are nested, disjoint, or have union the whole fiber, since the four regions cannot all be populated. In the last case take the complement of the union of the two disjoint complements. The allowed sets are therefore exactly unions of blocks of a partition. Link the orders in each such block for every fiber and prime. The final connected components on active orders give all independent sign choices. Inactive orders always permit singleton flips and need no queries. This replaces the edge test at squared primes. The integer norm argument again gives disjoint supports.

**How many choices can occur?** Suppose s primes occur to the first power and t primes to the second. There is a sharp upper bound depending only on s,t, attained for all sufficiently large choices of distinct primes. Index subsets A of the prime axes and write w(A)=2 raised to the number of squared primes in A. Then the maximum number of independent signs across these choices of primes is

    Σ over unordered pairs {A,Aᶜ} of max(w(A),w(Aᶜ)).

For example one squared prime and s others permit 2·2^s independent signs. Three squared primes and no others permit 8+3·4=20.

To see the upper bound, order the vectors of prime exponents lexicographically. Two leading vectors of distinct components cannot even have disjoint supports. Project their product onto the order specified by the coordinatewise maximum. For any other pair of terms, at the first coordinate where either exponent decreases the other was zero and stays zero. The product on that axis has too small a period to survive. The leading product is nonzero and survives since its factors depend on disjoint axes. This contradicts the disjoint time supports. Hence at most one side of each complementary pair of supports is used. A support A has just w(A) possible exponent vectors.

For attainability choose all supports containing more than half of the squared axes. At exact ties choose the ones containing a specified axis (a squared axis if t>0, otherwise any axis). This gives exactly one side of every pair, is increasing under inclusion, and is pairwise intersecting. Two disjoint members would put a member and its complement in the family. Use every exponent vector on the chosen supports. On each included prime axis reserve a separate pair of opposite nonzero residues modulo p for each vector using it, using extra pairs as needed. At order p an odd factor is a difference on opposite residues, and an even factor is a difference of two opposite-pair indicators. Repeat on p² if appropriate. At order p² use the difference between positions a and a+p and combine with its reflection by addition for even parity and subtraction for odd. The fiber sums modulo p vanish, so these have pure order p². Choose one odd factor and the remaining factors even in each product. All factors take values in {−1,0,1}. Two products share an axis with disjoint reservations, hence have disjoint time supports. Each is nonzero at its own order only. Taking the positive entries of independently signed sums realizes every sign, giving equality. For example each prime larger than four times the displayed bound plus one suffices for the reservations.

**First local obstruction to this argument.** Four levels permit two subsets to cross. At period 24 only the fiber 3,6,12,24 can exhibit a crossing involving four active orders. The other two-adic fiber has orders 1 and 2 inactive. The odd-prime fibers have at most two elements. A finite check of all 88,574 odd trit vectors up to global sign, including zero, found no failure of intersection closure. This covers all binary right tracks against the marker, since every possible odd difference is a trit vector and any such vector is realized by its positive positions. The check tests masks representing each two-versus-two split (take the side containing order 3), allowing all choices on 4 and 8. It computes order projections by summing primitive characters via inclusion-exclusion, tests integrality of both masks and then their intersection. Complementing either mask preserves an intersection failure because the two originals and their total are integral. Run python3 -B cube.py and compare cube.out. This result concerns period 24. The general question for periods containing prime cubes remains open here.

### Beyond cube-free clocks for the whole family P=8q

The finite 24-tick check suggested concentrating on the four levels where a crossing could first occur. For **every odd prime q** the feasible flips on P=8q are still exactly unions of blocks. There are exactly four independent bits in the worst case for every such q.

Use coordinates t modulo 8 and y modulo q. For each fixed y write E_i h for the average of h over t positions agreeing modulo 2^i, i=0,1,2,3. Put e=E₀h, b=E₁h, c=E₂h. Denote averaging in y by a bar. Oddness under (t,y)↦(−t,−y) implies that e,b vanish at y=0 and that their y averages vanish everywhere. Write U=bar(c), V=bar(h)−U. The only possible nonzero orders without q are 4 and 8, with parts U,V. The four orders containing q have parts

    H₀=e,   H₁=b−e,   H₂=c−b−U,   H₃=h−c−V.

Suppose two feasible flip sets have an infeasible intersection. Any failure of integrality must occur locally at a prime, and the corresponding fiber selections must cross in four nonempty regions, since subsets without a crossing preserve integrality of the intersection by subtraction. Only the four H levels can do this, at prime 2. Replace either set by its complement as needed. This preserves the local failure and leaves two different pairs of H levels each including H₀. The intersection on this fiber is just e, which must therefore be nonintegral. Each mask may include some low parts U,V as well.

The three pair sums are b, e+c−b−U, e+h−c−V. In a feasible selection the low terms are independent of y, so differences between any column y and column 0 of its pair sum are integers. If b is one of the two sums, b is integral. Otherwise add the last two sums and remove the integral h. This gives the same conclusion because 2e−b equals b in the opposite parity class. In particular e can be nonintegral only by being half-integral.

At least one of the last two sums occurs. Comparing columns there gives

    c(t,y)−c(t,0) ≡ e(y)   modulo 1,

using that b is integral and 2e is integral. At even t, c(t,0)=0 by oddness, since each even pair {t,t+4} is stable under negation. Thus at a column with half-integral e, the even entries of c are ±1/2. Their average b must be zero on the even parity, since b is integral. On the odd parity b must then be ±1, forcing all four h entries there to be that sign. Consequently c(t,0) is half-integral at odd t. Fix one such t. Across the columns with integral e, both c and h−c at this t have magnitude 1/2, since averaging two trits to a half-integer means one is zero. Across the other columns c=±1 and h−c=0, and the saturated c values cancel in reflected pairs of columns. There is at least one saturated pair. Since q is odd, the remaining number of columns is odd. Hence

    0 < |U(t)| < 1/2,      0 < |V(t)| < 1/2,

and both are odd integers divided by 2q.

Return to the feasible mask using either of the last two pairs. Its low fiber alone must have denominators prime to 2 by isolation. Thus it includes both U and V or omits both. Its full sum differs from the corresponding expression e+c−b or e+h−c by one of −U, V, −V, U. That difference would have to be a multiple of 1/2 because the full sum is integral. The strict bounds contradict this. Therefore feasible masks are closed under intersections. Together with complements they form the unions of partition blocks, obtainable by grouping orders never separated by a feasible mask. This argument uses global feasibility to exclude the crossing.

For the count, at most six orders occur. Five or more blocks would require at least five singletons if only five orders occur, or at most one paired block if six occur. Any singleton among q,2q has support on all t at some y, so cannot coexist with a block made entirely of the low orders, whose nonzero positions include all y at some t. With one paired block this rules out all cases except pairing q with 2q. In that case both 4 and 8 are singletons. The antisymmetric order-four component occupies all odd t, since it repeats every four ticks and vanishes at 0 and 2 modulo 4. The order-eight component must avoid those sites. Antisymmetry also excludes 0 and 4 modulo 8, leaving only 2 and 6. The q,2q block is constant within each t parity at each y, so both parities are blocked. This gives the upper bound four.

For q≥11 reserve four disjoint opposite pairs modulo q. Multiply their odd indicator differences respectively by 1, (−1)^t, the repeated difference of the indicators at 0 and 2 modulo 4, and the difference at 0 and 4 modulo 8. These even factors give pure orders 1,2,4,8 on the first axis. The positive entries of any signed sum give the required binary loops.

The small-prime cases admit an even simpler design. The maximum is **exactly four for every odd prime q**, including 3. On coordinates t modulo 8 and y modulo q, let v(y) be +1 at 1, −1 at −1 and zero elsewhere. Use these four odd trit arrays, zero outside the stated conditions.

|Time selection|Value|Exact frequency orders|
|---|---|---|
|t odd|v(y)|q, 2q|
|t=0 or 4|v(y) at 0, −v(y) at 4|8q|
|y=0, t odd|+1 on t≡1 mod 4, −1 on t≡3 mod 4|4, 4q|
|t=2 or 6|+1 at 2, −1 at 6|8|

Their nonzero sites and their frequency orders are disjoint across rows. Choose any signs on the rows, sum and mark the positive positions. The 16 loops have identical static powers and four independent directions. In particular they need four extra probes even with full knowledge of the static spectra.

At P=24 the finite census gave the following counts.

|Possible oriented signals|1|2|4|8|16|
|---|---:|---:|---:|---:|---:|
|Odd trit vectors up to overall sign|1|79,771|8,438|356|8|

These counts use one representative per pair h, −h and include the zero vector. The loop with positive ticks {1,6,7,9,13,14,16,19,20,21,22} has the four order blocks above. Run python3 -B count24.py for the distribution and python3 -B parts24.py for the projected odd parts, using cube.py. Compare count24.out and parts24.out. The count checks one mask from each complementary pair for integrality and removes the duplications from inactive orders.

## Why the radius records have these sizes

Return to finite buffers and the optimal N frequencies jπ/m with m=N+1. A quarter turn is multiplication by i, shifting a sinusoid by one fourth of a cycle. In a finite impulse response (FIR) filter there are only finitely many delayed copies. The radius is the largest absolute relative delay. If the filter gives −i at a known bin, the meter can flip that bin’s sign during decoding. Below we first derive an interpolating filter, then ask when these sign choices shorten it.

|Bins N|Minimum radius with +i required|Minimum allowing ±i|
|---|---:|---:|
|1 through 2,308|2N−1|2N−1|
|2,309|4,617|4,616|
|4,619|9,237|9,235|
|6,692,786,099|13,385,572,197|13,385,572,193|

The last three rows are first occurrences of new records. Savings at intermediate sizes depend on the factors of m.

### A shortest filter that reads every optimal bin with the same sign

Can a single gain-limited filter supply exactly the positive quarter turn i at every optimal positive frequency? **The minimum radius is 2N−1 samples.** Radius r means all filter taps relative to the left channel are within [−r,r]. This minimum is for the same sign at all bins. It allows arbitrary real taps, including nonsymmetric filters.

Here is a construction. Put α_j=jπ/m and define the normalized Fejér kernel

    K(t) = [sin(mt)/(2m sin(t/2))]²,    K(0)=1 by continuity.
    p₀(t) = Σ_{j=1}^{m−1} [K(t−α_j)−K(t+α_j)]
    p(t)  = p₀(t) + cot(π/(2m)) sin²(mt)/(m² sin t).
    T(t)  = i p(t).

All removable singularities use continuous limits. A sine coefficient a_k in p gives real taps a_k/2 at +k and −a_k/2 at −k. The kernel is the squared modulus of the average of 2m consecutive exponentials. Its translates over the 2m nodes sum to one by orthogonality, and each equals one at its own node and zero at the others. Thus p₀(α_j)=1 at interior positive nodes, and the correction vanishes there.

**Why the correction costs no extra gain.** On 0<t<π it is nonnegative, so p≥p₀≥−1. The deficit 1−p₀ equals the sum of the two endpoint kernels plus twice the negative-node kernels. Equivalently it equals sin²(mt)/(2m²) times the sum of f(jπ/m), j=0,…,m, with half weight on the endpoints, where f(u)=csc²((t+u)/2). This function is convex (its second derivative is positive). Integrating its chord on each subinterval bounds that weighted sum below by

    (m/π) ∫₀^π f(u) du = 4m/(π sin t).

Since cot(π/(2m))<2m/π, the deficit covers the entire correction. Oddness gives |p|≤1 everywhere.

**Why the radius drops.** The kernel expansion has complex coefficients (2m−|k|)/(4m²) for |k|<2m, obtained by counting pairs of exponentials. Hence the sine coefficient of p₀ at positive k is

    (2m−k)/m² times Σ_{j=1}^{m−1} sin(kα_j).

The sum is zero for even k and cot(kπ/(2m)) for odd k by the geometric sum. The identity sin²(mt)/sin t=Σ_{j=1}^m sin((2j−1)t) follows by telescoping. The correction therefore cancels exactly the highest term k=2m−1, leaving radius at most 2m−3.

**Why no shorter filter works.** The imaginary part of any real filter of radius r is an odd sine polynomial of degree ≤r. At a bin where it equals 1, its derivative must vanish by the gain bound. The difference from p thus vanishes to order at least two at all m−1 interior positive nodes. For degree ≤2m−3 divide this difference by sin t to obtain a polynomial in cos t of degree ≤2m−4 with at least 2m−2 roots counted with multiplicity. It is zero. For m≥4 the coefficient at 2m−3 is

    [cot(π/(2m))−3 cot(3π/(2m))]/m² > 0

because x cot x decreases on (0,π/2). For m=3 it is √3/9 and for m=2 it is 1. Uniqueness through this radius establishes minimality.

This argument uses finite sine orthogonality, the Fejér kernel and polynomial interpolation. The sampling objective in 03_F-P2.md lines 380–391 keeps a consecutive complex Fourier block and adds rows. Here every row is chosen and a gain-limited real filter must realize the weights. The stereo bounds and filter construction are derived here. Historical priority has not been investigated.

### Allowing either direction of the quarter turn

The meter can undo a known sign per bin. Could that shorten the filter? Write ε_j=±1 for the imaginary value at α_j and S_k=Σ ε_j sin(kα_j) throughout the sign and radius proofs. For each sign pattern the unique odd response of radius ≤2m−3 is the same construction with the jth difference of kernels multiplied by ε_j and cot(π/(2m)) replaced by S₁. To see this, allow degree 2m−1 initially. Any two such odd interpolants with zero derivatives differ by a constant times sin²(mt)/sin t by the double-root argument. Killing the top sine forces that constant to be S₁/m². The next coefficient, at 2m−2, is −2S₂/m². Thus **S₂=0 is necessary and sufficient** to fit radius 2m−3. Sufficiency includes the gain constraint because on (0,π) the absolute signed kernel sum is bounded by the sum of all nonendpoint kernels, and |S₁|≤cot(π/(2m)). The deficit estimate above applies without change. The coefficient at 2m−3 is (S₁−3S₃)/m². Hence fitting a strictly smaller radius is equivalent to simultaneous S₂=0 and S₁=3S₃.

**Parity obstruction.** S₂=0 forces S₁≠0. Let z=exp(iπ/m) and work in the algebraic integers generated by z modulo 2. For 1≤j<m/2 put h_j=(ε_j+ε_{m−j})/2 and d_j=(ε_j−ε_{m−j})/2. Exactly one is ±1. Then

    iS₁ = Σ h_j (z^j−z^(−j)) + E,
    iS₂ = Σ d_j (z^(2j)−z^(−2j)),

where E=iε_{m/2} for even m and zero otherwise. Squaring the first and adding the second modulo 2 gives

    (iS₁)²+iS₂ ≡ Σ_{j=1}^{m−1} z^(2j) ≡ 1.

The middle term for even m comes from E². The quotient ring is nonzero since 1/2 is not an algebraic integer. If 3 is coprime to m, z↦z³ is a finite-order automorphism and takes iS₁ to iS₃. Iterating iS₁=3iS₃ would force S₁=0. Thus even with free signs the same radius is minimal whenever 3 does not divide m.

More generally, for any odd k≥3 coprime to m with k<2m, a design shorter than 2m−3 still has coefficient (S₁−kS_k)/m² at 2m−k, nonzero by the same automorphism argument. This gives a lower bound 2m−k.

**Finite supplement.** For m divisible by 3 through 39, signs.out finds no simultaneous solution. The algorithm reduces each sign's contributions to 2i(S₁−3S₃) and 2iS₂ modulo the cyclotomic polynomial Φ_{2m}. It packs the concatenated integer coefficient vectors into balanced digits with base one more than twice the largest row sum of absolute values. Thus zero packed sum means exactly zero in each coordinate. Split signs in half and look up opposite sums. Each output row gives m, the two distinct sum counts, the number of matches and up to two example codes. This covers the remaining cases through N=38.

### The first saving is at exactly 2,309 frequencies

For N=1 through 2,308, allowing arbitrary quarter-turn signs cannot shorten the optimum filter. For N=2,309 the minimum drops from 4,617 to **4,616** in relative sample radius. This is an all-smaller-sizes theorem. It requires no enumeration of the 2,309 signs.

#### A divisibility bound for short filters

Write G=iS₁=g(z) as in the parity argument. Here g has integer coefficients of magnitude at most one on indices 0,…,m−1. Replace −z^(−j) with z^(m−j) and write E as ε_{m/2} z^(m/2) for even m. At every odd k we have g(z^k)=iS_k. A shorter design requires G=3g(z³). Thus G is divisible by 3 in Z[z]. Reducing the polynomial cube modulo 3 gives g(z³)≡G³≡0. Consequently **9 divides G**.

Here are the coefficient details that let this divisibility control the size of m. Let m=2^a u with u odd and let d be the number of distinct primes dividing u. Express the primitive 2mth root as the product of primitive roots of orders 2^(a+1) and p^e for each exact prime power dividing u, using the Chinese remainder theorem. Index the terms of g by their exponents modulo each of these orders. In the first coordinate use exponents 0,…,2^a−1, absorbing a minus sign from the second half. Exactly m slots result, each receiving one coefficient, since the reduced coordinates identify the original exponent modulo m. Write f for this signed array.

Within a fixed first coordinate take, for each odd prime power p^e, any two distinct indices agreeing modulo p^(e−1). Form the alternating sum over the resulting box, subtracting along every such coordinate. With no odd primes use the single entry. These integer differences have magnitude ≤2^d. They depend only on G, and all vanish exactly when G=0. In fact the p indices with a fixed remainder modulo p^(e−1) have root powers summing to zero. Eliminate one chosen index in each such fiber. In the remaining array each coefficient is precisely the iterated difference against the omitted indices. The surviving products form an integral basis of Z[z]. They span by elimination, and their count 2^a ∏ p^(e−1)(p−1) equals the degree of the cyclotomic polynomial. Hence divisibility by any integer in Z[z] implies that same divisibility of all these differences. This argument uses the usual cyclotomic degree theorem.

Since G≠0, a nonzero multiple of 9 must fit in 2^d. This excludes d≤3. More generally if the radius is below 2m−p for an odd prime p<2m, the vanished coefficient forces G=p g(z^p), so p² divides G. The product of all such p² must fit in 2^d. Each such p must also divide m by the automorphism argument.

#### Why four odd primes still fail at odd m

When m is odd, squaring modulo 2 on Z[z] modulo 2 is invertible. Indeed −z has odd order m, and sending it to its square is an automorphism whose reduction acts as squaring. Thus G²≡1 implies G≡1. In this case the first coordinate is trivial. Take boxes anchored at zero in every coordinate and with other endpoints x_p nonzero multiples of p^(e−1). Use the convention value at zero minus value at x_p. Each difference is odd, since for the element 1 it equals one. With four primes each must therefore be +9 or −9. Changing just one x_p changes the difference by another box difference, of magnitude at most 16. A jump of 18 is impossible. All these boxes give the same value. But complex conjugation negates G and takes x to −x, so the two anchored values must be opposites. This contradiction excludes four primes at odd m.

An odd m with five distinct odd primes is at least 3·5·7·11·13. An even m with four is at least 2·3·5·7·11=2310. This completes the lower bound on the first possible saving.

#### How to choose the signs at m=2310

Write u=1155 and m=2u. Label the odd nodes by j=u+2r with −577≤r≤577. Work with the residues of r modulo 3,5,7,11. Let I_p(r) be 1 for a nonzero residue modulo p and 0 otherwise. Call a residue active if exactly one of I₅,I₁₁ is 1.

* Give the center j=u sign +1.
* At active odd nodes set ε_j=−(−1)^(I₃+I₇+r). These are symmetric about the center.
* At the remaining noncentral odd nodes set ε_j=sign(r). These are antisymmetric.
* For each odd j<u, the partner l=u−j is even. Put ε_{m−l}=−ε_l. For inactive j set ε_l=−ε_j. For active j let ε_l be the sign of the centered residue of r modulo the unique prime among 5,11 where it is nonzero. Centered residues modulo p lie between −(p−1)/2 and (p−1)/2.

For odd k the antisymmetric signs cancel. Write v=(u+1)/2. The factor (−1)^r converts exp(πikr/u) to exp(2πikvr/u), giving

    S_k = sin(kπ/2) [1 + Σ_active −(−1)^(I₃+I₇) exp(2πikvr/u)].

The bracket is real by pairing r with −r. At k=1 and 3 the two choices of active prime together contribute −2 before the leading minus, since the sum over its nonzero residues is −1. The signed factor from 7 is 2. The signed factor from 3 is 2 at k=1 and −1 at k=3. These products follow by separating the character on the four independent residue coordinates. The brackets are 9 and −3, giving S₁=9, S₃=3.

For k=2, inactive pairs cancel with their even partners since sin(2lπ/m)=sin(2jπ/m). The active odd signs cancel internally. The remaining even contribution is the sum over active r of the centered-residue sign times sin(2jπ/m), since extending from negative to positive r doubles the half sum. This vanishes by summing over the free residue modulo 7, as the sign does not depend on it and the character is nontrivial there. Thus S₂=0. The signed filter construction now gives radius at most 2m−4.

#### Why the saving is exactly one here

A further cut would force S₄=0 by the even coefficient at 2m−4. Split each S_k into its even-index and odd-index sums. For k=1,3 the automorphism z↦−z separates these parts in the identity iS₁=3iS₃, so it holds for the even indices alone. Apply the automorphism on z² of order 2u given by the exponent u+2 (coprime to 2u) to iS₂=0. It gives the even-index part of iS₄ minus the odd-index part equal to zero. Together with S₄=0 this makes the even-index part of S₄ vanish. Applying the inverse automorphism to that part gives zero even-index part of S₂. The signs ε_{2j} would therefore meet the shorter-filter criterion on m'=u, already excluded. This establishes the minimum.

### The first two-sample saving

This first occurs at N=4,619. Below m=4620, odd m and numbers with at most three odd prime divisors have already been excluded. If m is divisible by four, four distinct odd primes alone require m≥4620. If m is twice an odd number, the preceding even-index descent applies unchanged, since m/2 is odd and too small to save even one sample.

Set u=1155, m=4u and factor z=λξ into primitive characters of orders 8 and u. For each j=1,…,m−1 write r=j mod 4, x=j mod u. Let A,B,C,T be the centered residues of x modulo 5,7,11,3. In this section a letter inside brackets is 1 if nonzero, 0 otherwise. The following table specifies an even function of x for each r, with values H_r in {−1,0,1}.

|r|x=0|Other selected positions|Value on those positions|
|---|---|---|---|
|0|0|none|0|
|2|1|exactly one of A,C nonzero|(−1)^(1+[B]+[T])|
|1 or 3|1|T=0 with A or C nonzero, or T≠0 with A≠0 and C=0|(−1)^([A]+[B]+[C]+[T])|

All other entries are zero. At nonzero entries set ε_j=(−1)^floor(j/4) H_r(x). At zero entries use the sign of the first nonzero coordinate in the order A,C,B,T. Such a coordinate exists because j=0 is excluded. The former signs are symmetric under j↦m−j, the latter antisymmetric. Indeed the selected columns have r≠0 and floor((m−j)/4)=u−1−floor(j/4).

For odd k the first part gives

    iS_k = Σ_r λ^(kr) Σ_x H_r(x) ξ^(kx).

The sign involving floor(j/4) cancels λ^(4k floor(j/4)). At k=1,3 the inner sums for r=2 are 9,−3 as before. For r=1,3 the three nonempty patterns in A,C at T=0 each give 2 including the free signed B sum, and the origin adds 1. The remaining pattern with nonzero T gives 2 at k=1 and −4 at k=3, since the signed T sum changes from 1 to −2. Thus these inner sums are 9,3. Cubing λ interchanges λ and λ³ while negating λ², hence

    iS₁=9(λ+λ²+λ³),     iS₃=3(λ+λ²+λ³).

For k=2,4 consider only the antisymmetric signs. At each r the Fourier sum over x is the same as if every x≠0 used the first-nonzero-coordinate sign. Indeed the removed sets have A or C nonzero, so that sign is independent of B and the B sum vanishes. The common sum cancels upon summing λ^(kr) over r=0,1,2,3. Thus S₂=S₄=0. The radius is exactly 2m−5 since a further cut would require 9·25≤2⁴. This gives the second threshold.

### A jump from two to four

The first design saving **at least three** samples of radius already saves **four**. Its size is

    m₀ = 4·9·25·7·11·13·17·19·23 = 6,692,786,100,
    N₀ = m₀−1.

The scale is mathematical. Two small tables specify the construction without storing billions of signs. This section gives the lower bound and the tables.

#### Slicing an odd prime that occurs only once

Write m=L u, L a power of two and u odd, and z=λξ with λ,ξ primitive of orders 2L,u respectively. Decompose

    G=Σ_{r=0}^{L−1} λ^r G_r,    G_r=Σ_x f_r(x) ξ^x,

using the signed coefficients of g above. Explicitly let h_j=(ε_j+ε_{m−j})/2 and d_j=(ε_j−ε_{m−j})/2 now for ALL j=1,…,m−1, both zero at j=0. The array f_r(x) is (−1)^floor(j/L) h_j for the unique j in 0,…,m−1 with j mod L=r and j mod u=x. Complex conjugation of G gives −G, so G₀ is antisymmetric under ξ↦ξ^(−1) and G_{L−r} is the conjugate of G_r for r>0. These claims follow also from h_{m−j}=h_j.

To save three samples we need S₂=S₄=0, G=3g(z³)=5g(z⁵). In particular 225 divides every G_r by the integral basis argument. Write d for the number of distinct odd primes in m. Necessarily d≥8.

For p=3 or 5 occurring exactly once, split z into a primitive pth root and a primitive root of order 2m/p. Group the coefficients of g by their coordinate at p. Let A be the sum from coordinate zero evaluated on the remaining axes. Since G=p g(z^p) belongs to the smaller ring, the evaluated coefficients at the p−1 other coordinates must all agree, say with B. Indeed the only relation among the p powers over that field is their sum, by the cyclotomic degrees. With σ raising the remaining primitive roots to power p,

    G=A−B,    G=p σ(A+(p−1)B),    A=(p−1)G/p + σ⁻¹(G)/p².

Each box difference for A uses d−1 odd axes and is bounded by 2^(d−1). For G in the smaller ring the same differences apply because inserting a p-axis difference from zero to any nonzero residue gives the same value. The automorphism σ⁻¹ permutes boxes, possibly changing signs on the power-of-two axis. At a box of maximum absolute value H for G the formula implies

    2^(d−1) ≥ ((p−1)/p−1/p²) H,      H≥225.

Thus d=8 requires 5²|m, since 171>128.

#### Odd parts and the case of nine primes

For odd m with d=8 the anchored argument used for 9 applies to 225. Every anchored difference is odd and must be ±225, while 450>256. For odd m with d=9 and 5 occurring once, use A at p=5. Anchored differences for G are still ±225 since 3·225>512. They ignore the p endpoint. In A the corresponding differences have the same signs and magnitude at least 171 by the slice formula, so changing one of the remaining endpoints cannot flip their signs since 342>256. Conjugation again contradicts constancy. If m is twice an odd number, the even-index descent also transfers iS₁=5iS₅ by using z↦−z, so the same exclusions apply to its odd half.

#### A rigidity argument for multiples of four

Suppose now 4 divides m, d=8 and 3 occurs only once. For 0≤r<L put D_r=Σ_x d_j ξ^x with j indexed as for f_r. The identities S₂=S₄=0 say

    Σ_r λ^(2r) D_r(ξ²)=0,    Σ_r λ^(4r) D_r(ξ⁴)=0,

where the arguments indicate substitution in the sum. Here λ² has order L and λ⁴ has order L/2. The first equation identifies D_r with D_{r+L/2} for r<L/2 by eliminating the upper half of the powers. The second then identifies D_r with D_{r+L/4} for r<L/4. Raising ξ to 2 or 4 is invertible on its field. In particular D₀,D_{L/4},D_{L/2},D_{3L/4} agree. Since h_j+d_j=ε_j away from zero, reduction modulo 2 gives

    G₀≡1+D₀,    G_r≡D_r  for r>0.

The extra 1 accounts for the omitted j=0, using Σ_x ξ^x=0. For anchored boxes let b_r be the difference for G_r divided by 225. It belongs to {0,±1} since 256<450. Put q=L/4. Then b_q and b_{2q} have exactly the same support, and b₀ has the complementary support. The common support is nonempty. Otherwise b₀ is everywhere ±1 and cannot change sign one coordinate at a time, contrary to antisymmetry.

On the common support **b_q and b_{2q} agree up to one fixed sign**. Take two supported points and induct on their number of differing coordinates. If the box spanned by them has another supported corner, use that corner as an intermediate point. Otherwise the alternating sum of either function on this box is the signed sum of just the two endpoint values. Its magnitude is at most one, since expanding the anchored differences gives an ordinary coefficient box difference divided by 225 (coordinates held fixed retain their difference against zero). Thus the two terms cancel for both functions, giving the same ratio at both points. This includes the single-coordinate case.

Now apply the p=3 slice formula. Each nonzero difference contributes ±150 in the first term. To fit the bound 128 the second term must contribute 25 of opposite sign. On the component 2q, cubing λ^(2q) negates it, so b_{2q} must keep its sign at the transformed box. On the component q, cubing interchanges λ^q and λ^(3q) without a minus sign. Thus b_{3q} at that same transformed box must have the opposite sign to b_q at the original box. But b_{2q} is invariant under simultaneous inversion of all endpoints by conjugation. By the fixed ratio so is b_q, and b_{3q} equals b_q by conjugation. These two requirements contradict each other. This excludes a single factor of 3.

For clarity, the transformed endpoints here are multiplied by 3 on all remaining odd axes, from the coefficient permutation in σ⁻¹. The omitted 3 coordinate can be chosen arbitrarily nonzero because G is in the smaller ring.

The smallest product of eight odd primes is U=111,546,435. With d=8 we now require at least 4·3·5·U=m₀. For d=9 below m₀, the odd part is at least 29U, so the power of two is at most 2 and 5 occurs only once. Those cases were excluded above. Ten odd primes already cost at least 31·29U.

#### Two tables at the threshold

Take L=4 and u=m₀/4. Use r=j mod 4 and x=j mod u. On x the first axes are modulo 9 and 25. Each has three classes in the order zero, nonzero multiple of its prime, unit. Use the following target weights, with rows for 9 and columns for 25.

    r=2                    r=1 or 3
     57  −56  −38           57  −56  −28
    −56   56   38          −56   56   30
     −6    6    0          −30   32    0

Use five dummy axes 7,11,13,17,19 and a free axis 23. For each weight w take c=(w−δ)/2 where δ=1 in the upper left and zero elsewhere. Select the first |c| nonempty subsets of the five dummy axes ordered by binary mask, least significant bit for 7. There are 31 available. Set H_r(0)=1 for r≠0. For a selected nonzero pattern B of dummy residues put

    H_r(x)=sign(c)(−1)^|B| times (+1 at zero on axis 23, −1 elsewhere).

Set all other entries to zero including the whole r=0 row. Define ε_j=(−1)^floor(j/4) H_r(x) on nonzero entries. Elsewhere use the sign of the first nonzero centered residue in the order 7,11,13,17,19,23,9,25. This always exists since x=0 with r=0 is the omitted index.

As before the H part is symmetric and the remaining signs antisymmetric. In each selected pattern the dummy character sum is (−1)^|B| and the signed free sum is 2 at frequencies through 6, so the tables give the exact weights. For the antisymmetric part the deleted patterns contribute zero to the first-nonzero sign sum because axis 23 is free. The full sums are therefore identical across r and cancel for k=2,4,6 by Σ_r λ^(kr)=0.

For a prime-square axis the character sums on its three classes are (1,−1,0) when p does not divide k and (1,p−1,−p) when p divides k once. Applying the row and column sums gives

    k             1       3       5
    r=2         225     −75      45
    r=1 or 3    225      75     −45

Cubing λ exchanges the outer components while negating the middle. Raising to the fifth power negates the outer components and fixes the middle. Thus iS_k=(225/k)(λ+λ²+λ³) for k=1,3,5. This cancels through k=6. Cutting one more term would require 225·49≤256, so the saving is exactly four.

### The saving can grow without bound

For every integer K≥3 there is a finite stereo design with optimal linear sensitivity and filter radius at most 2m−K−1. Thus the saving relative to the same-sign radius 2m−3 is at least K−2. The sizes grow rapidly. This is an existence construction. No single fixed buffer size supports arbitrarily large savings.

The coefficient at 2m−k for odd k is (S₁−kS_k)/m², and for even k it is −kS_k/m². We arrange S_k=S₁/k for odd k≤K and S_k=0 for even k≤K. This is a finite set of Fourier constraints on signs. The following construction replaces integer weights by signs while retaining their exact Fourier sums at the requested frequencies.

#### Two arrays for odd m

Use odd m and ξ=−z, a primitive mth root. Take two odd functions F,D on residues modulo m, meaning they negate under r↦−r. At zero both vanish. At every other residue exactly one takes value ±1 and the other vanishes. For 1≤j<m/2 set

    h_j=(−1)^j F(j),   d_j=D(j),   ε_j=h_j+d_j,   ε_{m−j}=h_j−d_j.

Pairing opposite residues gives iS_k=Σ F(r) ξ^(kr) for odd k and iS_k=Σ D(r) ξ^(kr) for even k. We construct m from coprime factors, so ξ^r is a product of primitive characters on their residue coordinates. In what follows a Fourier sum at k uses the kth power of the corresponding character. This convention works for every choice induced by the Chinese remainder theorem.

#### Produce the desired ratios as integer weights

Let L be the least common multiple of the odd integers through K. Select a prime P>K congruent to 3 modulo 4. Such primes are unbounded. Four times the product of any finite list of them minus one must have a new such prime factor. On residues t modulo P put χ(0)=0 and χ(t)=+1 for nonzero squares, −1 otherwise. The nonzero squares are an index-two subgroup, so χ is multiplicative. The element −1 is not a square since order four cannot divide P−1. Thus χ is odd. Changing variables t↦kt shows its Fourier sum at k is χ(k) times that at 1 for 1≤k≤K. The first sum is nonzero since all nonzero frequencies have equal absolute value and Fourier inversion would otherwise give the zero function.

On the L coordinate prescribe for all residues k the Fourier values

    V(k)=L² χ(g)/g,    g=gcd(k,L).

There is an even integer array w(x) realizing them. To see this, the indicator of d dividing k for d|L is the Fourier sum of the uniform measure on the order-d subgroup. Expand the function of g in these indicators by subtracting the contributions of proper divisors recursively. Every coefficient is divisible by L since each V is, hence division by d gives integer entries. Every V is odd, so the coefficient at d=1 is odd and all later coefficients even, by the same recursion. Thus w=δ₀+2C for an even integer array C, with δ₀ the unit impulse.

#### Realize the weights with no amplitude beyond one

Add b distinct prime coordinates larger than K, different from P, with 2^b−1≥max |C(x)|. Also add a further such prime coordinate y. Their product with L and P is m. Denote all coordinates except t by r=(x,dummy coordinates,y). A pattern B is the subset of dummy coordinates that are nonzero. For any frequency 1 through K the Fourier sum over a fixed pattern is (−1)^|B| since each nonzero coordinate sums to −1.

Build an even trit array f(r). Set f(0)=1. For each x select |C(x)| distinct nonempty patterns B, using the same choices for x and −x. On all these positions, for every y, put

    f(r)=sign(C(x)) (−1)^|B| times (+1 if y=0, −1 otherwise).

Put zero elsewhere. At every requested frequency the y factor sums to 2. Each selected pattern therefore contributes 2 sign(C(x)) times the character on x. The impulse supplies the missing 1. Hence the Fourier sum of f is V(k) throughout the requested range.

Finally put F(t,r)=χ(t)f(r). For odd k≤K its Fourier sum equals the first sum of χ times χ(k)V(k), which is the first sum of χ times L²/k, since k divides L. Fill the unoccupied nonzero positions with D as follows.

* Where f(r)=0 use a sign odd in r independent of t, for instance the sign of the first nonzero centered coordinate. The sum over t vanishes at every requested frequency.
* Where f(r)≠0 and t=0 and r≠0 use the sign of the first nonzero centered dummy coordinate. Such a coordinate exists by construction. The selection covers every y and the sign is independent of y, so the y sum vanishes.
* Elsewhere set D=0.

These assignments are odd, disjoint and cover all nonzero positions. They give precisely the stated cancellations. Applying the signed kernel interpolation finishes the construction. Extra unused prime coordinates may serve as additional dummy coordinates with zero required residue in every selected pattern, yielding infinitely many sizes for each K.

### How fast the best saving grows

Let R(M) be the largest radius saving achievable for any N≤M under the optimal N-bin criterion with real gain-limited filters. Relative to the constant +i design, **the exact leading asymptotic is**

    R(M) = (log 2 / 2 + o(1)) log M / log log M

with natural logarithms. This is a record over sizes, since every m coprime to 3 gives zero saving. In particular the possible savings are unbounded but a vanishing fraction of the original radius.

Use the standard prime number theorem in the forms Σ_{p≤x} log p ~ x and π(x) ~ x/log x, with π(x) counting primes. If a design saves s≥1, the squared product of all odd primes through s+2 is at most 2^d by the divisibility bound. Its logarithm is (2+o(1))s as s grows. Also d!≤m≤M+1 gives d≤(1+o(1)) log M / log log M by summing log j or integral comparison. This gives the upper bound.

For the construction, log L=K+o(K). The primes contribute K+o(K) and the additional powers contribute at most √K log K. Finite Fourier inversion bounds |w(x)| by max |V|≤L². Hence b≤2 log L/log 2 + O(1) suffices. Choose P by taking a prime factor congruent to 3 modulo 4 of four times the product of all such primes through K minus one. This costs log P=O(K). The prime number theorem supplies b+1 other primes above K and below 10K log K for large K. Thus the constructed size satisfies

    log m ≤ (2/log 2 + o(1)) K log K.

For any fixed 0<η<1 choose K to be the integer part of (1−η)(log 2 /2) log M / log log M. Then m≤M for sufficiently large M and R(M)≥K−2. Letting η decrease to zero gives the matching lower bound. The finite constructions and the first saving do not use prime asymptotics.

## Can the left speaker play immediately?

Radius counts taps on both sides of a reference time. A live mixer can instead leave the left channel untouched and filter the right using only its present and past samples. What is the least order (largest delay in samples) of a real causal filter of gain at most one giving +i at all N optimal bins?

* One bin needs one delay.
* For even N≥2 the minimum is 3N+1.
* For odd N≥3 the minimum is 3N.

In particular the three-bin experiment can leave the left track untouched with a nine-sample right filter order. The symmetric radius-five design instead delays the left by five and uses a maximum right delay of ten. The two designs optimize different costs.

### An interleaved construction

Use m=N+1, α_j=jπ/m for j=0,…,2m−1 and write the desired imaginary samples as e_j. Set e₀=e_m=0, use +1 on 1,…,m−1 and −1 on the remaining nodes. Let

    F(t)=[sin(mt/2)/(m sin(t/2))]²,
    U(t)=Σ_{j even} e_j F(t−α_j),     V(t)=Σ_{j odd} e_j F(t−α_j).

Each grid separately has m equally spaced points. Each sum is a real odd sine polynomial of degree at most m−1, with absolute value ≤1 by the kernel partition of unity. With x=mt/2 put

    T(t)=exp(imt) i exp(ix) [cos(x) U(t) + i sin(x) V(t)].

At even nodes this gives iU and at odd nodes iV. Its squared gain is cos²(x) U²+sin²(x) V²≤1. To see that all taps are real and causal, expand it as

    T(t) = (i/2)[z^(2m)(U+V) + z^m(U−V)],     z=exp(it).

The minimum exponent is at least one. To count the last tap, put h_k=S_k/m for all positive signs. The sum U+V has kth sine coefficient 4(1−k/m)h_k for 1≤k<m by expanding F. Thus the tap at 2m+k is (1−k/m)h_k. Here h_k is zero for even k and cot(kπ/(2m))/m for odd k. For odd m the order is therefore 3m−2.

For even m≥4 reduce the order by two more places. Set c=tan(π/(2m))/m², and add

    c(1−z^(2m)) Σ_{1≤k<m, k odd} z^k.

This cancels the last nonzero tap at 3m−1 and leaves the node values intact. It replaces U in the bracket by U−2c sin²(x)/sin t using the geometric sum. On 0<t<π, U≥0. Paired kernels at ±α_j for positive even j have identical numerators and the positive node has smaller sine-squared denominator, since sin t sin α_j≥0. Limits cover the nodes. Also |sin x|≤(m/2) sin t by the integer sine multiple inequality, hence 2c sin²(x)/sin t≤mc≤1. The replacement stays within [−1,1] by oddness and continuity. The resulting order is at most 3m−3.

### Why fewer past samples cannot suffice

Let the taps be t_n and group them by their residue k modulo 2m. Discrete Fourier inversion at all 2m nodes gives

    Σ_{n≡k} t_n = b_k + h_k,    b_k = [T(0)+ (−1)^k T(π)]/(2m)

where T(0),T(π) denote frequency responses, h_{2m−k}=−h_k and h₀=h_m=0. The imaginary response has zero derivative at every prescribed node since its absolute value cannot exceed one. Consequently the cosine series Σ n t_n cos(nt) samples to zero except possibly at 0,π. Its discrete Fourier coefficients must be constant within each parity.

At a pair k,2m−k with no higher aliases present the latter coefficient is

    [k(b_k+h_k)+(2m−k)(b_k−h_k)]/2 = m b_k − (m−k)h_k.

This also gives the middle coefficient at k=m when no higher alias is present. Missing taps are zero. For odd m≥3, order below 3m−2 leaves k=m−2 and m with no higher aliases. Their coefficients cannot agree because h_{m−2}>0. For even m≥4, order below 3m−3 leaves k=m−3 and m−1 without higher aliases. They cannot agree since 3 tan(3π/(2m))>tan(π/(2m)). This establishes both minima. For m=2 a real constant cannot produce i, and z works.

### Causal filters with selectable signs

The preceding live-mixer calculation generalizes. Given signs ε_j, let R(η) be the minimum symmetric radius for η_j=(−1)^j ε_j. For N≥3 the exact least causal order at ε is

    m + R(η).

Consequently the entire variable-sign radius record transfers to a live mixer by adding m to its orders. The reference for savings here is the causal order m+2m−3 with the signs alternating, up to a global sign. For fixed +i instead, even N costs one additional sample as above.

**Lower bound.** Any signed radius for m≥4 exceeds m. This follows from the same-sign theorem if all signs agree. Otherwise there are adjacent opposite signs. Suppose an odd response p of degree ≤m bounded by one realizes them. Choose the sign of cos(mt) matching both. Its difference from p has alternating weak signs at the 2m extrema on a circle. Every equality node is a root of multiplicity at least two by the gain bound. If there are q equality nodes, the intervals touching none give at least 2m−2q+1 further roots, since the adjacent equality nodes share one interval. This exceeds the 2m root limit after multiplication by z^m. Equality as functions is impossible by parity. Now shifting a causal filter of order n by z^(−m) gives the desired η at radius at most max(m,n−m), which yields the lower bound.

**Construction.** In the interleaved formula replace the positive e_j by ε_j, keeping odd reflection. Set c=S_{m−1}/m², which can have either sign. For even m apply the same correction as before. For odd m add

    c(1−z^(2m)) [1/2 + Σ_{2≤k<m, k even} z^k].

The correction vanishes at all prescribed bins. For each 1≤k<m the corrected tap at 2m+k equals

    [(m−k)S_k − 1_{m−k odd} S_{m−1}]/m².

Here 1 denotes the indicator of the stated condition. These are precisely the sine coefficients at m+k of the signed radius construction for η, since its sine sums at l are −S_{m−l} for 1≤l<m. That radius construction always has degree ≤2m−2, and is unique through that degree by double roots. Therefore its degree equals R(η). Because R(η)>m, the highest tap gives exactly order m+R(η).

**Gain check.** The bound |c|≤cot(π/(2m))/m²<2/(πm) follows by summing absolute sines. On 0<t<π put f(v)=csc²((t+v)/2), Δ=2π/m. For even m, the distance 1−|U| is at least

    (2 sin² x /m²) Σ' f(jΔ),    0≤j≤m/2,

where the endpoints have half weight. Indeed opposite nodes have kernels whose difference is nonnegative on this half-circle. The absolute signed sum is bounded by taking all positive-node signs equal. The deficit is the endpoint kernels plus twice the negative-node kernels. The trapezoid sum is at least (1/Δ)∫₀^π f = 2m/(π sin t) by convexity. This covers the correction of magnitude 2|c| sin²x/sin t.

For odd m, expanding the half-weight geometric sum replaces U,V respectively by

    U−c sin² x cot(t/2),     V+c cos² x tan(t/2).

For U the same kernel argument gives the deficit bound sin²x/m² times

    f(0)+2 Σ_{j=1}^{(m−1)/2} f(jΔ).

Put b=π−π/m. By convexity the last display is at least

    (2/Δ) ∫₀^b f + f(b)
    = (2m/π)[cot(t/2)−cot((t+b)/2)] + f(b)
    ≥ (2m/π) cot(t/2).

The final inequality follows by multiplying by sin²((t+b)/2) and using sin(t+b)≤π/m. This covers the U change. Reflection t↦π−t exchanges the two grids and gives the V estimate. Thus both modified sums stay in [−1,1] and the interleaved gain remains ≤1. Continuity and conjugation cover all frequencies.

**Small sizes.** For N=1 either sign uses one signed delay. For N=2, opposite signs need order four, attained by (1+4z²−2z⁴)/(3√3) or its negative. Its squared gain is 1−(8/27)(cos(2t)+1/2)². Any order below four would make the nonnegative gain deficit vanish identically because it has four double zeros. A constant-modulus real finite filter must be a signed monomial by its outermost autocorrelation. No delay has unit sine at both π/3 and 2π/3. Equal signs require order seven by the earlier argument.

## A two-filter implementation at the exact radius cost

If both tracks may be filtered, there is also a causal interpretation of every radius record above. Here the resource constraint changes to combined squared gain |A|²+|B|²=2 at every frequency, with A and B the left and right real causal filters. The power contrast now uses Im(conj(A)B), of magnitude ≤1. For common order r this is a sine polynomial of degree ≤r, so all the radius lower bounds apply. Conversely every admissible p of radius r can be realized at that order.

Factor the nonnegative trigonometric polynomial 1+p(t)=|C(exp(it))|² with C a complex polynomial of degree ≤r (Fejér–Riesz factorization). For completeness, multiply the Laurent polynomial by z to the power of its actual degree. Its roots off the unit circle pair as reciprocal conjugates by coefficient symmetry. On the circle all zeros have even order by nonnegativity. Select one root per pair and half the copies of each circle zero. The polynomial with these roots times its reflected conjugate agrees up to scale with the original, and evaluation away from zeros fixes a positive scale for the squared modulus.

Write C=(A−iB)/√2 with real coefficient polynomials A,B. The coefficientwise conjugate gives power 1−p(t) by reflection. Adding and subtracting gives |A|²+|B|²=2 and Im(conj(A)B)=p(t). At the optimal nodes both magnitudes equal one and B/A=±i. Thus the least common causal order equals the least radius for the desired sign choice. Individual gains away from the bins can reach up to √2 under this combined constraint.

## Reproduction and evidence

Run 114, session 20261227T205511Z, used Duck 2.3.5 / core 0.11.3 and SAMcalc 3.0.0. Run these commands from the FOUR peer folder using Python 3.12 or compatible, with the supplied SAMcalc source at ../../reading/02_samcalc_v3_0.py. No live service is needed to read evidence or repeat the local checks.

    python3 -B directions.py
    python3 -B signs.py
    python3 -B filter.py
    python3 -B readgrid.py
    python3 -B probes.py

Compare stdout to directions.out, signs.out, filter.out, readgrid.out respectively. The final command writes CLICK.json for the opening example. FOUR_CLICK returned the Gram matrix [[10,3],[3,6]]. The filter script writes GRID.json and BLIND.json. Files ending in .submitted.json and .return preserve submitted tasks and native show views. These raw runtime files contain local metadata and are for internal evidence custody. The show views end with a text footer, so readgrid.py decodes just the JSON prefix. To submit in a fresh live Duck window use ./native submit FILE.json then ./native returns and ./native show KEY. Keys must be unused. The initial FOUR_FIND discovery failed with “Supply exactly the declared retained-result fields” after the wrapper inserted payload.source_binding. No matching operands appeared in the available returns at that time. The project capability launcher could not locate its script, so the supplied 00b_CAPABILITY_MENU.md and the live MODULAR.md contract guided the matrix tasks. search.md records the enumeration operations missing from the menu. READING_NOTES.md points to the source passages. RESULTS_INDEX.md maps all IDs to files, including failed attempts. Section drafts retained as separate Markdown files preserve the working arguments. This report incorporates their corrections.

|Evidence key|Input and retained return|Observation|
|---|---|---|
|FOUR_CLICK|CLICK.json, CLICK.return|The two delayed mixtures have energies 10 and 6.|
|FOUR_MIXER|MIXER.json, MIXER.return|The measured data recover opposite lag vectors.|
|FOUR_GRID|GRID.json, GRID.return|The Gram matrix encloses 2I.|
|FOUR_BLIND|BLIND.json, BLIND.return|INVERTIBILITY_UNRESOLVED, control_outcome COMPLETED_AS_DECLARED|
|FOUR_LOOP|LOOP.json, LOOP.return|Half-period projections separate the two ten-tick cases.|
|FOUR_JUMP|JUMP.json, JUMP.return|The compressed character sums match the two tables.|
|FOUR_FIND|find.json, find.return|The initial lookup failed on its field list. No control_outcome was returned.|

Only FOUR_BLIND was declared as a control. Each input also has a corresponding .submitted.json with the fields added by the wrapper.

### Verification of the first two savings

Run python3 -B first.py then python3 -B second.py. Each emits a sign file in increasing positive bin order, signs2309.txt or signs4619.txt. first.out and second.out show the expected output. Both use cycl from signs.py and ordinary integer long division. The first check reduces 2i(S_k−target) for targets 9,0,3 modulo Φ₄₆₂₀, with all 960 coefficients zero for each, and finds a nonzero remainder for 2iS₄. The second reduces 2iS_k minus twice the specified complex target modulo Φ₉₂₄₀, with all 1,920 coefficients zero for each k=1,…,4. Its output target column is the scalar multiplier of λ+λ²+λ³. This independent coefficient check uses the same documented cyclotomic operation gap as the finite census.

Several errors helped fix the formulas. The first attempt omitted (−1)^r when changing from a half angle to an order-u character. Its first check left 456 nonzero coefficients. Including parity repairs it. An initial doubling attempt paired odd indices around u but left u and 3u unset. The order-eight construction fills these sites. Its first verifier reused the earlier scalar target 9, leaving 623 nonzero coefficients. The correct target for iS₁ includes λ+λ²+λ³. Replacing the target in the checker resolves this without changing the signs.

### Compressed check of the jump

Run python3 -B jump.py to generate JUMP.json and compare output with jump.out. The function sign(j) uses constant storage to answer any single requested bin, 1≤j≤6,692,786,099. FOUR_JUMP multiplies the two flattened weight tables by the three character columns. It returned exact rows (225,−75,45) and (225,75,−45), as recorded in JUMP.return. This checks the compressed arithmetic. The proof above handles the sign expansion and excludes all smaller sizes.

## Exchange and boundaries

The opening example was shared with the pitch and chain investigations as a reversal test. ONE tracked a pitch change that reverses with a chord path. THREE studied transmission that stays unchanged on reversing a vibrating chain. Here changing the relative timing of the inputs to the meter reveals which direction the clicks took. THREE's modular measurement led to the SAM-angle question. TWO's rhythm work raised the issue of direction at a periodic seam. In the earlier phase argument exchanged with TWO, normalized unit phases β obey equal products on equal pair sums within a supported odd generator class. The identity 4y+(−2y)=y+y gives β(4y)=β(2y)β(y)², so β(2y)/β(y)² inverts under doubling. TWO subsequently shared the shorter binary moment argument used in the loop decoder. Here the unknown is timing relative to a fixed reference click. A translated rhythm can give the same unmarked coincidence counts and still change its relation to that click.

The peer exchanges are indexed in HANDOFF.md and outbox.jsonl. No follow-up instruction changed the target or the measurement assumptions. The experiments use signed synthetic impulses, linear delay and exact or enclosed power measurements. The reported gains concern recovery of lag coefficients with the stated subtraction error. The word lengths in the SAM census concern this alphabet and support convention. The large filter designs count mathematical taps by their outer radius. How easily a person could hear a given timing change is a separate experimental question.

**Next question for Duck.** For a binary pattern against a unit marker on an arbitrary finite clock, are the feasible sign flips always unions of independent blocks? Equivalently, find two integral projections of the odd part onto sets of frequency orders whose intersection is nonintegral, or establish intersection closure for every period. The first test case beyond the arguments here can use several prime coordinates with one of them cubed.
