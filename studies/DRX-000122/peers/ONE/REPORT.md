# ONE · Reading a ring from fluctuations in systematic samples

**Two known offsets recover the orientation of a binary ring from one variance profile.** Add 1/8 at site zero and 3/8 at site one. Sweep sample sizes through half the ring, retaining only the variance over starting phases. Every nonconstant word is recovered in its original coordinates. A constant shift disappears under centering, which explains the single indistinguishable pair, all zeros and all ones. In the largest simulation, all **4,194,304 bits** returned correctly in **1.67 seconds** of decoding. A separate exact SAMcalc calculation checked all 2,097,152 supplied variances.

In SAM terms the record keeps fluctuations of accumulated observations and discards their individual directions. The two offsets make the fluctuations carry two reflections about neighboring sites. Their composition advances around the ring, so local readings recover global order.

| Question | Result | Where |
|---|---|---|
| How much uncertainty is allowed? | Below 1/200 in every variance is sharp. The simple rounding rule needs below 1/256. | ONE-005, 009–011 |
| What if readings are lost? | For a shuffled fixed alphabet with unknown counts, the first floor(q^(3/4−ε)) sizes can be omitted with failure probability decaying faster than any fixed inverse power. | ONE-022–028, 032 |
| Can the readings be real and unbounded? | With a separate bounded marker pattern, 4n sites suffice for n unknowns with gain bounded uniformly in n. | ONE-029–031 |
| Which arguments ran in Lean? | The finite cyclic binary and multilevel uniqueness theorems from centered autocorrelations. | ONE-021, 033 |
| How is the large result replayed? | Dyadic FFT inverse and a separate exact integer forward computation. | ONE-014–016 |

### Measurement and provenance

For a ring y of length q, take the sum of the m entries at positions floor((j+iq)/m), i=0,…,m−1. Let j range uniformly over 0,…,q−1. The mean square deviation from m times the ring mean is V(m). The data consist of V(1) through V(floor(q/2)). Let C(d)=Σ_i y_i y_(i+d), using indices modulo q. The jump autocorrelation is J(d)=2C(d)−C(d−1)−C(d+1). In particular, once nonzero lags are read, J(0) follows by zero sum. A pilot is a known fixed signal added before sampling.

All paths below are relative to DRX-000122 peers/ONE unless absolute. Set PYTHONPATH=$PROJECT/samcalc4/SAMcalc and OPENBLAS_NUM_THREADS=1. Use python3 -B for scripts. SAMcalc 4.0.0 sampling_error and jump_correlations (FOUR-01 in the installed docstring) supply the existing measurement and exact inverse. demo.log gives the source checksum. The new work starts with how to encode two references and invert the measurement across all lengths. The separate Duck 2.3.5 controller lookup attempts and corrections are recorded under ONE-007 below.

## ONE-014/015 · Recovering four million oriented bits from noisy variances

**A single marked ring of length 4,194,304 was recovered bit for bit in 1.67 seconds from a simulated noisy variance profile.** Each site carried a binary value. Add 1/8 at index zero and 3/8 at index one, and measure the variance of the sum at each systematic sample size through half the length, averaging over sample phase. These two small offsets preserve the orientation in data that otherwise lose it. The exact universal error radius is 1/200 (ONE-011). This implementation uses the simpler 1/256 rounding rule and binary64 arithmetic.

### Fast inversion

For any power-of-two length q, put D_p V(m)=V(pm mod q). From the Dirichlet identity ONE-004,

    W(m)=V(m)−V(2m)/4 = Σ_{n odd, n≥1} Jhat(nm)/(2π²n²).

Partition frequencies m by their additive order t. Order one has zero jump signal. At order two Jhat(q/2)=16V(q/2). For t≥4 list the representatives m=(q/t)5^i mod q for i=0,…,t/4−1, identifying a residue with its negative. These cover the layer since v₂(5^(2^k)−1)=k+2 by repeated squaring, and powers of five are 1 mod 4. Denote Jhat on this list by Z_i. Then

    W_i=Σ_j b_j Z_(i+j),     b_j=1/[2t² sin²(π(5^j mod t)/t)].

Grouping the odd integers modulo t up to sign gives the weights by Σ_{l∈ℤ}1/(x+l)²=π² csc²(πx). Another derivation takes the Fourier transform of the cyclic quadratic covariance in ONE-004 using its constant second difference away from zero. Divide the FFT of W by the conjugate FFT of b and inverse transform. Fill both signs, then invert the ordinary additive transform to get J. For forward synthesis reverse the process, treating lower orders first so V(2m) is available.

The block norm in maximum norm is 1/16 by the odd reciprocal-square sum. Its inverse has norm at most 2π²Σ_{n odd}|μ(n)|/n²=24 by odd Möbius inversion. The condition number is thus at most 3/2, correcting an early conjecture in outbox.jsonl. The algorithm uses O(q log q) real arithmetic and O(q) memory, including generating powers by doubling the list, forming kernels and all FFTs. Trigonometric evaluations and arithmetic have unit cost here. Measurements, bit precision and data acquisition are separate. For general q the analogous product ∏_{p|q}(I−D_p/p²) restricts the sum to units modulo q. They permute each order layer, giving a finite group convolution there. Only powers of two were implemented.

### Numerical evidence and reproduction

The installed SAMcalc 4.0.0 jump_correlations explicitly builds a dense rational matrix. It has no FFT layer solver. fast.py implements the new transform in NumPy 1.26.4 and calls the native exact inverse on independent phase measurements for powers of two through 128. Maximum absolute disagreement was 1.07×10⁻¹⁴ or less. The independent phase routine starts from phase zero and accumulates changes at ticks im mod q. fast_draft.py included the transition to zero twice for shared factors and failed a total-count assertion. fast.py zeroes that already included tick. fast.log and fast.time include inverse tests through 2²². In stable.py the sine uses min(u,t−u), reducing endpoint cancellation. On the 2²² test in endtoend.py the five independent exact phase values at sizes 1,3,floor(q/3),q/2−1,q/2 agreed to within 1.17×10⁻¹⁰. Forward and inverse FFTs share a kernel, so the independent checks are important.

Run with PYTHONPATH=$PROJECT/samcalc4/SAMcalc and OPENBLAS_NUM_THREADS=1, using /usr/bin/time -v python3 -B fast.py and /usr/bin/time -v python3 -B endtoend.py. The latter seeds NumPy default_rng with 122, generates words in sequence for exponents 4,8,12,16,20,22 and applies alternating ±1/257 to nonzero sizes before clipping to nonnegative values. All six outputs matched every bit. endtoend.log times the complete decoder including inverse kernels, FFTs, lattice rounding, integration and binary reconstruction from an already available symmetric array. endtoend.time reports process peak 499084 KiB. These are single-run timings. Mathematical error bounds assume exact arithmetic. For the executed sizes the integer integration uses int64 and the FFT is floating point.

## ONE-016 · Full-profile verification by native integer convolution

A separate calculation produces an exact profile with no trigonometry. Let a_i=8(y_i−y_(i−1)), let j be its circular sum autocorrelation, and write q=2^h. Then

    128 q² V(m)=−Σ_d j(d) r(q−r),   r=md mod q.

Use SAMcalc 4.0.0 _integer_convolution with method packed, followed by cyclic folding, first for j and then for each pair of layers m=2^a 5^i, d=±2^b 5^l. Each order-two layer has one representative and multiplicity one. Other nonzero layers have multiplicity two for sign. Terms with a+b≥h vanish. Otherwise set t=2^(h−a−b), u=5^(i+l) mod t. The kernel becomes −4^(a+b)u(t−u). Sum j over l modulo the length of the order-t list, reverse cyclically, multiply by this kernel via native integer convolution, fold the result, then repeat periodically across i. This gives the formula above on every lag representative. The total input lengths to the layer convolutions are O(q), since Σ_{a,b≥0}2^(h−a−b)≤4q. Repeating the results over receiver layers costs O(q log q) additions. The bit cost of each packed multiplication depends on the native integer backend.

certify.py regenerates the six ONE-015 inputs and compares the simulated and perturbed binary64 values as exact integer ratios to the native convolution answers. Each noiseless error must be below 2^−25 and each reported noisy error below 1/256. It also directly enumerates all phases at q=16,256. Each output digest in certify.log covers the deterministic stream of 4-byte index followed by 16-byte numerator, unsigned little endian, denominator 128q². Use the same environment and /usr/bin/time -v python3 -B certify.py (certify.time). The bound is checked on the arrays generated here. It is independent of a general floating-point error model.

Every comparison passed, including all 2,097,152 sizes at q=4,194,304. The largest exact verification took 358.90 seconds, separate from decoding. Its digest is 9a28a6e71510e51eeb72d9067dd01bc1590f4f88bc19cd6ea61c88ce17c21b3a.

## ONE-004 · All-length inversion and uniform error tolerance

For a real ring y, sample m points at floor((j+iq)/m), 0≤i<m, phase j uniform in 0,…,q−1. The count MSE V(m) is the variance of their sum. Equivalently use continuous uniform phase U in [0,1) in floor((U+i)q/m), since the counts change only at multiples of 1/q. Site a occurs ceil((a+1)m/q−U)−ceil(am/q−U) times. After centering, summation by parts gives the sum of (y_(a−1)−y_a) times the centered sawtooth ceil(z)−z−1/2 at z=am/q−U. Its nonzero Fourier coefficients have magnitude 1/(2π|n|) by integration. Parseval therefore gives

    2π² V(m)=Σ_{n≥1} Jhat(nm)/n²,

where Jhat is the unnormalized discrete Fourier transform of J, the squared modulus of the transform of the jumps. Hence V is even and periodic with V(0)=0, so the measured half profile suffices. Integration of the product of two sawteeth gives covariance 1/12−u(1−u)/2 at fractional shift u (split at 1−u). Since ΣJ=0 this gives precisely the matrix in samcalc_v4_0.py jump_correlations, including its single midpoint weight.

On functions of residues, the maps f(m)→f(nm) compose multiplicatively even at composite lengths. Absolute convergence and Σ_{d|n} μ(d)=[n=1] give

    Jhat(m)=2π² Σ_{n≥1} μ(n) V(nm)/n².

This identity applies by linearity to arbitrary even zero-sum J through the covariance matrix, establishing invertibility. Inverse normalized DFT has sup norm at most one. Consequently absolute profile errors ≤ε give each jump correlation error ≤30ε, since Σ |μ(n)|/n²=ζ(2)/ζ(4)=15/π² by the squarefree Euler product. Subtract the known pilot jump autocorrelation first. Every remainder is in (1/11)ℤ, so nearest lattice rounding recovers J exactly for ε<1/660, independently of length. For unmarked binary rings ε<1/60 suffices for exact jump recovery. These are sufficient bounds. Extend noisy observations symmetrically with zero at zero, and clip negative MSE estimates to zero before the native call. Recover J(0) by zero sum after rounding the nonzero lags.

## ONE-005 · Sharp uniform gain

**ONE-005. The sharp length-independent gain of SAMcalc's systematic-sampling jump inverse is 16.** Each nonzero jump correlation moves by at most sixteen times the largest absolute error in a measured mean-square error (MSE). Powers of two approach the bound. Thus errors strictly below 1/32 permit exact binary jump recovery by rounding. With two known fractional offsets, errors below 1/352 permit recovery of the entire ordered nonconstant binary ring, with no extra sites or mean measurement. The offsets turn two reflections into a coordinate system. The only indistinguishable pair consists of the two constant rings.

The gain statement concerns the real linear inverse on arbitrary half profiles with the maximum norm on both sides. It is independent of reconstruction cost and does not optimize the separation of realizable binary profiles. The measurement is an all-phase variance at each size, so the bound applies to errors in these variances.

### Derivation of the sharp constant

Use the Fourier inverse in ONE-004. Write d/q=a/t reduced for a nonzero lag. Extend a half-profile perturbation e evenly with e(0)=0 and |e|≤1. The inverse row divided by 2π² is the sum over n≥1 of

    μ(n)/n² · average_{m mod q} cos(2πam/t) e(nm).

For any finite selection of n take a uniform integer K modulo a common multiple of all nq. Conditional on n dividing K, K/n is uniform modulo q. Thus this row truncated to that selection is the average of e(K) times

    F(K)=Σ_{n|K, selected} μ(n)/n · cos(2πa K/(nt)).

Each omitted term costs at most |μ(n)|/n² in mean absolute value. A longer common period leaves earlier averages unchanged. This supplies all limiting steps without assuming the maps m→nm are permutations.

**Orders t≥3 except 5.** Select n≤80. Squaring, averaging and applying the cosine product identity gives

    E F² = Σ_{n,m≤80} μ(n)μ(m) g/(2n²m²)
               · ([gt divides n+m]+[gt divides n−m]),  g=gcd(n,m).

Indeed joint divisibility has probability g/(nm) and K/lcm(n,m) then averages a full period. The expression stabilizes for t>160. The exact maximum over 3..161 excluding 5 occurs at 7 and is below 631/1000. By Cauchy–Schwarz and the tail integral the gain is at most 2(22/7)²(795/1000+1/80)<16.

**Order 5.** Select divisors of P=2310. Over 5P residues average |F|, replacing √5 by 2.236 in cosines 1, (√5−1)/4, −(√5+1)/4. The average error is at most b/4000 for b=Σ_{n|P}1/n². Let c be this approximate average plus b/4000. The omitted squarefree weight is 15/π²−b. Hence the gain is at most 30+2π²(c−b) ≤ 13919490859/889350000 < 16 using π>3.14 and c<b. Run python3 certificate.py for both finite rational checks, with exact output certificate.log. No numerical fitting enters the bound.

**Order 2.** Select all divisors of an increasing primorial containing 2. Odd divisors combine into G(K)=∏_{odd selected primes p|K}(1−1/p)>0. The whole sum is

    F(K)=G(K)[(−1)^K − ½ [2|K](−1)^(K/2)],

where the second term is zero on odd K. Thus the sign is parity. The bracket has average absolute value one over four residues and is independent of G by coprimality. The limiting average |F| is ∏_{p odd}(1−1/p²)=8/π². Multiplying by 2π² gives 16. For q=2^s, s≥2, choose e(K)=(−1)^K except zero on multiples of q. The loss there is 2π²(8/π²)/(2q)=8/q by the same independence. This achieves the exact midpoint row norm 16−8/q since the perturbation matches the sign everywhere permitted. The full operator norm therefore approaches 16. If nonnegative inputs are desired, take differences around a strictly positive profile.

Native gains in gains.log (gains.py, q=2..64) reach 191/12 at q=60. The truncated Fourier exploration sweep.py and sweep.log led to separating small orders. norm.py and norm.log located the order-five exception to the 80-term second-moment estimate. certificate.py replaces both floating-point explorations for the upper bound. The installed native inverse operates on a specified length. The independent checks here evaluate a common-period bound over all lengths.

## ONE-013 · Exact gain at every even length

At every even q the midpoint is a worst row. The full inverse gain is

    16 − (c/q) ∏_{odd primes p dividing q} p/(p+1),
    c = 8 if 4 divides q, otherwise 16.

Thus one may read off the sensitivity from the distinct odd prime factors and parity of q/2. This saves a dense rational matrix inversion when only the bound is wanted and factors are available. It leaves the reconstruction itself unchanged.

In the midpoint argument for ONE-005 the sign of F depends only on parity. The only loss occurs on multiples of q. Conditional on q|K, the average of the absolute bracket is 1/2 for 4|q and 1 otherwise. For every odd prime dividing q replace the independent expectation 1−1/p² by 1−1/p. The ratio is p/(p+1). This gives the claimed midpoint norm including the q=2 endpoint.

For every order other than two the gain is below 63/4. Keep the order-five estimate, repeat the 80-term estimate excluding 5 and 7 with square-root bound 778/1000, and use 400 terms for order seven with square-root bound 794/1000. even.py checks both by integers and adds the corresponding tails. Thus for even q≥64 the midpoint dominates since 16−16/q≥63/4. The smaller finite cases are checked exactly against SAMcalc rational gains (gains.py, gains.log, even.py, even.log). In even_draft.py a loop reused the name of the maximum and caused the subsequent assertion to compare 4 against the second-moment bound. Renaming that loop variable fixed the check.

## ONE-009/010 · Reading both reflections

**ONE-009/010. Add 1/8 at site zero and 3/8 at site one.** From the resulting systematic sampling variances at sizes 1 through floor(q/2), recover an arbitrary oriented binary ring of length q≥2. All nonconstant words are unique. Only the two constant words coincide, inevitably because centering discards a uniform shift. No mean, padding or baseline run is needed. Absolute variance errors strictly below **1/256** are allowed independently at every size. The same result holds with 4/8 replacing 3/8.

Among fixed adjacent rational offsets of magnitude at most half a unit, **eight is the smallest universal common denominator**. At that denominator 3/8 is the smallest achievable peak magnitude. These costs concern pilot design. The decoder uses one native linear inversion, then linear work after the inverse coefficients are available and applied. Timing and matrix preprocessing are separate. The universal noise guarantee comes from the sharp real inverse gain in ONE-005 below.

### How the mark reads the ring

For pilot numerator t=(1,r,0,…), r=3 or 4, mark y=x+t/8. Let C and P be cyclic sum autocorrelations of y and t/8, respectively. Compute J, the autocorrelation of first differences, via SAMcalc jump_correlations (measurement definition and all-length justification in ONE-004). Subtract the known pilot jump autocorrelation, round to the nearest eighth and restore the pilot term. This is exact since the unmarked contribution is integral and cross terms are eighths, and 16/256=1/16 is half the lattice spacing. Recover C(d)−C(0) by the recurrence in ONE-002. Define the integer observations

    U(d)=8[C(d)−C(0)−P(d)+P(0)].

Retain the residues modulo eight and just one extra integer, their original unwrapped sum. With A(d)=x_d+x_(-d), B(d)=x_(1+d)+x_(1−d), w=Σx,

    U(d) ≡ A(d)+r B(d)−2(x_0+r x_1)   (mod 8)
    ΣU = 8w(w−q)+2(1+r)w−2q(x_0+r x_1).

Both follow by expansion and summing all lags. Try the four initial pairs (x_1,x_0). For r=3 successive unknowns x_(-d)+3x_(d+1) occupy distinct residues 0,1,3,4 after removing known terms, so march inward and check overlaps and sum. For r=4 read A modulo four after adding 2x_0, then B modulo two. Use x_(d+2) ≡ x_d+B(d+1)−A(d) modulo two. Check all residues and sum.

### Why the sum settles every ambiguity

Write h=x−x′, H=Σh. For r=4 the congruences give h_d+h_(-d) ≡ 2h_0 mod 4. If h_0 is nonzero all entries are ±1, so B for h is even and h_d+h_(-d) must equal 2h_0 modulo eight, forcing a constant. Otherwise h is antisymmetric and H=0. The sum identity forces h_1=0. Then h_(d+1)+h_(1−d) is even, propagating zero parity from 0,1 to every site.

For r=3 start at v=(h_1,h_0). As d advances cyclically the pair z=(h_d,h_(1−d)) goes to u satisfying

    u₂+3u₁ ≡ 2(v₂+3v₁)−z₁−3z₂ mod 8.

The nine ternary pairs give distinct residues except ±(1,1) at residue four. Up to global negation the full transition list from each seed is short.

- (0,0) stays fixed.
- (1,1) stays among ±(1,1). All entries are nonzero, so x and x′ are complements. The quadratic sum terms cancel and the sum forces H=q.
- (1,−1) alternates with (−1,1), giving H=0.
- (1,0) cycles through (−1,0), (0,−1), (0,1), then repeats.
- (0,1) cycles through (0,−1), (−1,0), (1,0), then repeats.

A cyclic word must complete whole periods. The last two cycles also have H=0. In all three zero-sum nonzero cases the unwrapped sum would force v₂+3v₁=0, impossible. This explains why retaining one integer improves on the residue-only optimum of eleven.

### Lower bound and checks

For denominators k=1..7 exhaustive witnesses are in eighth.log as k,p,r,x,x′ with actual offsets p/k,r/k. Reflecting about the gap exchanges offsets and complementing both words reverses both signs without affecting equality of variances. Thus 0≤p≤|r|≤floor(k/2) suffices. Every representative has an explicit collision by length 14. At denominator eight, peak at most 2/8 leaves zero, equal magnitudes, or (1,±2). A lone offset preserves site reflection. Equal offsets preserve gap reflection, and opposite offsets preserve complemented gap reflection. For (1,2) the words 100 and 011 collide, and for (1,−2) use 01011 and 00100 (full.log). These are lower bounds even for the exact full data under the stated design constraints.

Run python3 -B eighth.py and python3 -B smaller.py with PYTHONPATH as above. Each tested all 2,044 words at lengths 2..10, perturbing each phase-averaged variance by ±1/257 with signs depending on position and input and clipping below zero. All recovered the expected candidate sets (eighth.log, smaller.log). The search paths.py and full.py generated candidate collisions by ternary folding and assigning common bits, with exploratory outputs paths.log and full.log. eighth.py independently remeasures the lower-bound witnesses by phase enumeration. Missing collisions in a finite search were used only to select designs for derivation.

## ONE-011 · Sharp binary recovery radius 1/200

**With offsets (1,3)/8, arbitrary variance errors strictly below 1/200 permit exact recovery up to the constant pair. At equality recovery can fail.** This strengthens the direct rounding guarantee by using the whole lattice of possible jump correlations.

More generally let W be a difference of profiles whose jump difference j is even under index reversal, has sum zero and has integer entries. Assume j≠0. Then ||W||∞≥2/25. Indeed if ||W||∞≤2/25, ONE-004 gives ||jhat||∞≤12/5. Parseval gives Σ j²≤144/25. Its parity is even by zero sum. Both j(0) and the midpoint (if present) are even for differences arising from integer signals, but we can also handle the general lattice as follows. For the zero coordinate the common-period argument of ONE-005 at order one has positive product ∏_{p|K}(1−1/p) over selected primes and mean tending to 6/π². Its gain is 12. Therefore |j(0)|≤24/25, so it vanishes. The midpoint is now even by symmetry and zero sum, and magnitude two would cost at least six in total squared norm. Thus only two opposite signed pairs remain,

    j = δ_a + δ_(−a) − δ_b − δ_(−b),

at four distinct nonzero sites. Let c=j*j be circular convolution. Then c(0)=4 and Σ c²=average |jhat|⁴≤(144/25)·4=23.04. The off-origin entries sum to −4 and their squares total at most seven. A positive entry would give positive mass at least two by symmetry (a midpoint coefficient is even by pairing terms in the convolution), hence absolute mass at least eight. All off-origin entries are therefore nonpositive.

The positive contributions at ±2a and ±2b must coincide with negative ones at ±a±b. Since a≠±b this forces b=±3a and a=±3b. Thus 8a=0 or 10a=0. Only orders 5,8,10 survive distinctness. By ONE-004 the maximum absolute difference of f(u) and f(3u), f(u)={u}(1−{u}), over fractions of these orders and their multiples is respectively 2/25, 1/8, 3/25. This establishes the lattice bound and identifies equality.

Apply it after subtracting the pilot contribution and multiplying by eight. Distinct recoverable rings have profile distance at least 1/100. At q=5, words 10000 and 00011 have profiles (153/800,81/400) and (29/160,17/80). The midpoint (149/800,83/400) is within 1/200 of each. The same pair that obstructed ONE-001 without the mean sets the noise limit here.

**Decoder.** After scaling by eight, each nonzero lag lies within 16/25 of its true integer by ONE-005. List the one or two integers in each interval. At ambiguous lags the true error is at least 9/25. By ONE-004 the total squared error over all sites is at most (30/25)². Thus at most eleven sites, or at most six distinct measured lags, can be ambiguous. For at most 64 combinations restore the zero lag by zero sum, compare forward variances to the error budget, and run the linear decoder on survivors. At strict radius use strict comparison. sharp.py includes equality to display both midpoint answers. sharp.log records 1,020 exact round trips with perturbations of magnitude 1/201 before clipping and the boundary ambiguity. The independent exploratory nearest-pair search near.py used the run virtualenv SciPy cKDTree because the native interface has no all-pairs nearest-profile search. near.log reports lengths 2..17 in units of eight times variance, with integer differences scaled by another q². Exact derivation above supersedes the finite search.

## ONE-033 · Lean verification for the sharp binary design

LM-10 accepted Binary.lean, including Pilot8.measured. In a finite additive commutative group generated by nonnegative multiples of a, let x,y be binary. If the autocorrelations of 8x+δ₀+3δ_a and 8y+δ₀+3δ_a agree after subtracting their respective zero lags, x−y is constant. Pilot8.binary only uses the residues and score of ONE-010. The finite transition check yields a telescoping alternative to the periodic case split. For c=h₀, d=h_a, c≠d, a potential on u=h_i is

    φ(u)=−u if c+d=0, otherwise 2d [u=−d]−2c [u=c].

On every reachable transition φ(h_(i+a))−φ(h_i)=2h_i. Summing over the finite group forces H=0 as required. This permits direct verification without enumerating possible lengths. Pilot8.scored and RingRecovery.expand connect the signature to the actual marked correlation. Binary.log reports only propext, Classical.choice and Quot.sound on keep, binary, expand and measured. This check leaves the analytic inversion and numerical error statements to their separate derivations.

## ONE-017 · Multilevel recovery by an antipode obstruction

For a ring with entries 0,…,B−1, B≥2, set M=4B−3 and let S be the least power of two at least 2B. Add 1/(MS) at site zero and 1/S at site one. Compute MS times the centered autocorrelation after removing the centered pilot autocorrelation, reduced modulo MS. These residues determine the ring up to an additive constant, the unavoidable ambiguity of centered measurements. Normalize the minimum to zero, or supply one absolute reading. The simpler rounding guarantee now requires variance error below 1/(32MS) by ONE-005.

For two words with identical residues, write h for their difference, c=h_0, d=h_1. Then

    h_i+h_(−i)−2c + M(h_(1+i)+h_(1−i)−2d) ≡ 0 mod MS.

The first term has magnitude at most 4(B−1)<M. Hence h_i+h_(−i)=2c exactly. Each h_i differs from c by at most B−1, since the reflected value is equally far on the other side. Substituting into the second term gives h_(i+2)−h_i ≡ 2(d−c) mod S. If this step is nonzero its multiples include S/2, since S is a power of two. Starting from c would reach a value at least B away. Therefore the step vanishes and d=c, making h constant on both parity classes. For decoding try B² starting pairs and march as in ONE-010, now using quotient and remainder by M. generic.py checks SAMcalc inversion on seeded samples, generic.log records decoding through B=256 and translation checks at larger B.

## ONE-018 · A smaller pilot for powers of two

At each B=2,4,…,2048 the same conclusion holds with M=2B−1, S=2B. For 256-level data this means offsets 1/261632 and 1/512. A finite seed test covers **all ring lengths** for each stated alphabet size.

By negating h take c≥0. Start (u,v)=(d,c) at lag i=1 with u=h_i,v=h_(1−i). The next second coordinate w=h_(−i) is 2c−u reduced into [1−B,B−1] modulo M. Put b=(2c−u−w)/M. The next first coordinate z=h_(1+i) must equal 2d−v+b modulo S. If this gives the missing residue B, the seed fails. Otherwise continue with (z,w). The transition is injective on its domain since w recovers u and z then recovers v. A nonconstant cyclic solution needs c≠d (equal seeds force the constant path) and a complete cycle. All unequal seeds hit the missing residue. Compile g++ -O3 alpha.cpp -o alpha and run ./alpha. powers.log lists B, cycles, steps, longest failure time and its c,d. The initial four-second run alpha.log reached 1024. The full run reached 2048, with 13,489,382,010 transitions for that final alphabet. The longest observed time was 2B−2 in every row. Extension to all larger powers remains open.

The same smaller pilot fails at **every B having an odd divisor b>1** for the residue-only problem. Set h_i equal to the representative of i·(2B/b) modulo 2B in [1−B,B−1], with period b. No missing residue occurs because the subgroup is odd. Then c=0, the first mirror sum vanishes exactly and the second equals 2d modulo 2B. Realize the nonconstant h as the difference of its positive and negative parts. These congruences explain the observed contrast in seeds.py.

## ONE-019 · Minimum universal residue denominators by alphabet

For an adjacent rational pair (p,r)/k using just the k-scaled centered residues, the least k at B=2 through 8 is respectively **11,33,56,87,141,203,240**. Witness numerators are in optimum.log. At length three alone there are B³−(B−1)³ words normalized to minimum zero but just one independent residue. Hence k≥3B²−3B+1. This gives a quadratic lower bound for the general construction too.

Run python3 opt.py (uses alph.py). It starts below this lower bound. For each normalized pair, alph.bad performs the ONE-003 graph search with pair components in [1−B,B−1]. Accepting states are searched by reachability including a flag for nonconstant paths. Negation of the difference permits v₁≥v₂. Negating both coefficients or exchanging them preserves the question, and if one is invertible modulo k it can be scaled to one. Zero offsets admit reflection, equal magnitudes admit reflection or complemented reflection, and a shared divisor of both coefficients and denominator reduces to a smaller denominator. These reductions justify the enumeration. opt.log records an initial time-limited prefix. alph.log shows why adding a small constant to (2B−1)² with a fixed ratio is unreliable. The universal minimum as a function of B is open.

## ONE-021 · Lean verification of the arbitrary-alphabet theorem

LM-10 accepted Unique.lean including RingRecovery.unique. For any finite additive commutative group generated by a, integer signals x,y in [0,L], M>4L and S>2L a power of two, form the integer marks MS·x + δ₀+Mδ_a and similarly for y. If their centered autocorrelations (lag d minus lag zero) agree modulo (MS)² at every d, then x−y is constant. This includes the residue theorem ONE-017 with L=B−1. The source derives the pilot expansion, reduces the residue equations and excludes any nonconstant progression by repeated halving of a power-of-two divisibility statement. Unique.log reports only propext, Classical.choice and Quot.sound for descent, mirror, expand and unique. The Fourier transform, variance error estimates and optimized smaller pilot designs are separate derivations.

## ONE-022 · Recovering an erased prefix almost as long as the square root

For either denominator-eight pilot, let ε>0 be fixed. At every sufficiently large q, **all measurements of sizes m≤q^(1/2−ε) can be omitted**. Set them to zero, invert, subtract the known pilot jump contribution and round to eighths. The guarantee is uniform over binary words. Here the remaining readings are exact.

For an error at one m, let g=gcd(n,q). In the inverse sum from ONE-004, at most 2g frequencies can land at ±m under multiplication by n, and only when g divides m. Thus in any output lag the absolute coefficient is at most

    (4π²/q) Σ_{n≥1,g|m} |μ(n)|g/n² ≤ (60/q) Σ_{d|m}1/d.

For the inequality group by g=d, write n=du and bound the remaining sum by 15/π². For the first M sizes the divisor sum is at most 1+log M.

Interpolate the marked samples by a periodic step function f taking value y_i on [i/q,(i+1)/q). Sampling m equally spaced copies at uniform phase gives

    V(m)=m² Σ_{k≠0, m|k} |fhat(k)|²

by Fourier orthogonality (the random shift is uniform modulo 1/m). Hence Σ_{m≤M} V(m) ≤ M² Σ_{k≠0} τ(|k|)|fhat(k)|², with τ counting positive divisors. For 0<δ<1, τ(n)≤Cδ n^δ since e+1≤2^e≤p^(δe) for all large primes and each remaining prime has bounded sup_e (e+1)/p^(δe). Also

    Σ_{k≠0}|k|^δ |fhat(k)|² ≤ C′δ q^δ.

Indeed |fhat(k)|≤|Y(k mod q)| min(1,q/|k|), with Y the discrete transform divided by q. Summing the weights on each residue class costs Oδ(q^δ) by convergence of Σ j^(δ−2), and Σ|Y|²≤(3/2)². Total jump error from zero filling is therefore Oδ((1+log M) M² q^(δ−1)), which tends to zero for δ<min(1,2ε) at the claimed size. Once below 1/16, direct rounding works.

A concrete sufficient rule without asymptotic constants is **q>180 M³**. Fill missing V(m) by V_pilot(m)+m²/8. The unmarked sampled count lies in [0,m] with variance in [0,m²/4]. The sampled pilot is nonnegative with mean ≤5m/(8q), so twice the absolute covariance is ≤10m²/(8q). Thus the scaled errors 8|ΔV(m)| are bounded by (1+10/q)m². In the first displayed coefficient sum use Σ_{m≤M,g|m}g m²≤M³. The scaled jump error is at most 60(1+10/q)M³/q<1/2 under the stated rule.

## ONE-023 · A missing size as an integer congruence

Let A be SAMcalc's exact inverse matrix. For two possible profiles agreeing outside size m, put H=8q²ΔV(m). This is an integer by expanding the squared counts and cancelling the pilot square. Every 8ΔJ(d)=H A_(d,m)/q² is integral, so

    lcm_d denominator(A_(d,m)/q²) divides H.

If the lcm divided by q² exceeds 2(m+5/8)², the measurement is forced by the others. Indeed the count lies in [0,m+5/8] so its variance is at most one quarter of the squared range. For reconstruction subtract the known pilot profile before scaling. One can solve the resulting linear congruences for the missing integer, or enumerate the finite range testing integrality. This test is sufficient. A surviving congruence can still fail the binary realization test.

Even without matrix computations, missing m=1 is universally recoverable for q≥105. Its error coefficient into lag zero is strictly positive and equals (24/q)∏_{p|q}(1−1/p²)^−1≤4π²/q, since only g=1 contributes. For two marked profiles 8ΔJ(0) is even by the doubled difference-of-autocorrelations formula. At q≥105 the maximal possible product (4π²/q)·2(13/8)² is below 2 (use π<22/7), forcing equality. The finite matrix checks extend this to q≥17.

### Evidence for erased measurements

Using the SAMcalc environment, mkdir -p columns then python3 -B missing.py 2 180 > missing.log. The program applies SAMcalc _inverse to the jump matrix. verify_columns.py multiplies every stored rational matrix back by the forward map over integers after denominator clearing (verify_columns.log records hashes of columns/2.json through columns/180.json). erase_decode.py and erase_decode.log confirm that size one is dispensable at all checked q≥17. For every prime in [17,180] **any one size can be erased**. This last range is finite. At q=17 the nonzero difference in 8V would be at least 14016/17. missing.log lists sizes unresolved by this particular range test and minimum lattice steps indexed by additive order. No collision is inferred from a failed bound. erase.py and erase.log independently group exact profiles after one deletion for q=4..18. Word ID i means site d is bit d of i. All ones is omitted to factor out the constant pair. Entries record excess multiplicity and one example pair, or zero. At q=16,r=3 removing size four gives a collision at IDs 25452 and 37788. At q=13 both pilots already tolerate any one deletion in the exhaustive test.

## ONE-024 · Missing observations expose a divisor product

A failure of zero filling led to a precise signature. At q=2²⁰ with the first 1024 sizes erased, scaled jump error at lag one was about −39.466. For independent fair bits with either fixed pilot, M=floor(c√q) and fixed lag d, the scaled zero-fill error converges in probability to

    −4π² c² Σ_{n|d} μ(n)/n².

This is −4π²c²∏_{p|d}(1−p⁻²) at nonzero d, and −24c² at d=0 with all n included. For instance at c=1 the expected magnitudes at q=2²² were 39.4884, 29.6108 and 35.0961 at lags 1,2,3. The numbers refer to 8J.

For m≤q/2 the expected variance is m(1−m/q)/4+V_pilot(m), by distinct sampling sites and uniform phase coverage, since each site appears in m of q phases. The pilot variance is O(m/q). In the Dirichlet inverse fix n. Solutions of n k ≡ m mod q average cos(2πdk/q) over a complete fiber. With g=gcd(n,q), there is no fiber unless g|m, and the sum is zero unless g|d. Otherwise it is g cos(2π(d/g)(n/g)⁻¹(m/g)/(q/g)), with inverse modulo q/g. Writing (n/g)⁻¹=(1+a(q/g))/(n/g) shows a periodic cosine in m/g multiplied in complex notation by a phase tending uniformly to one for m≤M. The periodic factor averages to zero unless n|d, because a is coprime to n/g. The bound on its partial sums is uniform for fixed n, including changing gcd as q varies. Summing with weight m gives O_n(M) for the nonconstant factor, before the vanishing phase correction. When n|d, g Σ_{m≤M,g|m}m/q tends to c²/2. Combining both signs of m, the factor 8, mean slope 1/4 and 2π² yields the formula. The sum and limit commute since g Σ_{m≤M,g|m}m/q ≤ M²/q and Σ1/n² converges. ONE-025 bounds the stochastic remainder.

## ONE-025 · A larger recoverable prefix for random rings

For independent fair bits, replace each missing reading by its expectation above. For every fixed ε>0, erasing the first floor(q^(3/4−ε)) sizes still allows simultaneous exact recovery by eighth rounding and binary decoding with probability tending to one. The remaining sizes are exact. This is an asymptotic statement. At a specified finite length, a simple mean fill can exceed the rounding threshold.

To see the concentration, write V(m)=yᵀB_m y for the positive semidefinite sample variance matrix. It annihilates constants. Its trace is m−m²/q. Put B=Σ_{m≤M} B_m. The Fourier estimate of ONE-022 applied to an arbitrary real vector u gives

    uᵀ B u ≤ Cδ M² q^(δ−1) ||u||₂²,

since the normalized transform has squared norm ||u||₂²/q. Hence ||B||_F ≤ (trace(B)||B||op)^(1/2) = Oδ(M² q^((δ−1)/2)). For any output lag d let T be the sum of B_m weighted by the inverse coefficients at d over the erased prefix. Since trace(B_i B_j)≥0, the squared Frobenius norm of T is bounded by the maximum squared coefficient times ||B||_F². Thus

    ||T||_F ≤ Cδ (1+log q) M² q^((δ−3)/2).

Write y up to a constant as ξ/2+p with independent uniform signs ξ and a fixed two-site pilot p. The centered quadratic yᵀTy−E[yᵀTy] is a polynomial of degree at most two in these signs. Its L² norm is at most a constant times ||T||_F by orthogonality of sign monomials and bounded ||p||₂. For every fixed integer l≥1 its L^(2l) norm is at most (2l−1) times its L² norm. For completeness split off one sign as A+ξ_i D. Binomial expansion gives the two-point bound E_i(A+ξ_i D)^(2l)≤(A²+(2l−1)D²)^l, since binom(2l,2j)/binom(l,j)≤(2l−1)^j by successive ratios. Apply the L^l triangle inequality and induct on the number of signs, weighting each squared coefficient by (2l−1) to its monomial degree. This gives the claimed degree-two estimate.

Take δ small enough that δ/2<ε. Then ||T||_F=O(q^−ε), uniformly in d. A union bound over q lags after Markov's inequality with 2lε>1 makes the probability of any unscaled error reaching 1/16 tend to zero. This supersedes the preliminary exponent 3/5 from summing separate size bounds in outbox.jsonl.

Replay erase_decode.py, loc.py and iid.py with Python -B and NumPy. loc.log localizes the original zero-fill error. iid.log records binary64 mean-fill trials, one random ring per length from seed 122. At q=2²² the first 2048 erased sizes gave maximum scaled error 0.090981, whereas 9410, 26007 and 92681 erasures gave 1.454, 16.36 and 154.84. The comparison uses the computed perturbation via stable.inverse. These trials locate finite failure cases for direct rounding. They do not give a finite probability estimate.

## ONE-026 · The exponent 3/4 is sharp for expectation filling and direct rounding

In the fair-bit model of ONE-025 let 16≤M≤q/8 and M≥q^(3/4)/2. The probability of a nonzero lag error strictly greater than 1/16 is at least 1/324. Hence direct mean filling followed by independent jump rounding cannot have success probability tending to one in this range. This is a threshold in exponent for this particular decoder. Other decoding strategies may use the surviving exact values differently.

For size m let A be the mean over phases of the outer product of the binary site-selection vector with itself. Each row sums to m²/q. A row has at most 2m−1 nonzero entries because the other sampled sites have offsets floor(jq/m) or ceil(jq/m) for j=1,…,m−1. Therefore ||A||_F²≥m³/(2q). Centering removes the constant eigenvalue m²/q, and the diagonal of B_m contributes at most m²/q to its squared Frobenius norm. For 8≤m≤q/8 its off-diagonal squared norm is at least m³/(4q). The quadratic sign monomials have variance one and are orthogonal to the linear pilot terms, so Var V(m)≥m³/(32q).

Let e be the symmetric full variance error with erased entries replaced by expectations. Put Z=||e||₂². Counting both signs and summing m³ from 8 through M gives E Z≥M⁴/(80q). The degree-two fourth-moment bound of ONE-025 and Cauchy–Schwarz yield E Z²≤81(E Z)². Applying Cauchy–Schwarz to the event Z≥E Z/2 gives probability at least 1/324.

Remove the constant component of e. Since at most 2M entries are nonzero, the remainder has squared norm at least Z/2. In the forward Dirichlet formula the contribution of jump lag zero is constant, and the dilation by n has Euclidean operator norm √gcd(n,q)≤√n. Using Σ n^(−3/2)≤3 and unnormalized Parseval yields

    Z/2 ≤ 9q/(4π⁴) Σ_{d≠0} |ΔJ(d)|².

Consequently on that event the largest squared error is at least (2π²/3)² M⁴/(320q³) ≥ (2π²/3)²/5120 > 1/256. This accounts for the finite failures at the three-quarter-power scale. It bounds exact jump recovery by this rounding step, without claiming an information-theoretic impossibility.

## ONE-027 · Finite mean-fill trials

cohort.py runs a paired simulation using stable.py, independent seeds [122,h,i] for q=2^h and replicate i, comparing the effect of replacing erased values by their means on the exact linear model in binary64. The table counts replicates whose largest absolute scaled nonzero-lag error stayed below 1/2, with M=floor(c q^(3/4)). The last column uses a separate M=floor(√q) zero fill and gives the average scaled signed error at lag one.

| q | replicates | c=1/32 | c=1/16 | c=1/8 | c=1/4 | c=1/2 | zero fill |
|---:|---:|---:|---:|---:|---:|---:|---:|
|4096|128|128|113|0|0|0|−39.592|
|65536|128|128|102|0|0|0|−39.509|
|1048576|64|64|16|0|0|0|−39.500|
|4194304|32|32|3|0|0|0|−39.494|

See cohort.log and trials12.jsonl, trials16.jsonl, trials20.jsonl, trials22.jsonl. These are observed counts under direct rounding, with the success condition evaluated from the error array. Each trial reuses one ring across prefix sizes.

## ONE-028 · Blind recovery of shuffled data with unknown histogram

Even the histogram can be withheld. Fix a finite alphabet 0,…,B−1, any multiset of q entries, and shuffle uniformly. For any ε>0 and A>0 the following decoder fails with probability O(q^−A) when M≤q^(3/4−ε), uniformly in the multiset. It recovers up to a constant for ONE-017, with the same constant-pair convention for binary pilots. Only observed variances outside the prefix and the known pilot p are used. Let t_m=m(1−m/q). Estimate

    s = Σ_{M<m≤q/2} (V(m)−V_p(m)) / Σ_{M<m≤q/2} t_m.

Fill missing values with V_p(m)+s t_m. This estimates the needed variance directly, avoiding a decision between a density and its complement.

First take iid draws from any distribution on the alphabet with variance σ². The expectation of V(m) is V_p(m)+σ² t_m. For a symmetric T annihilating constants the centered quadratic in ONE-025 still has L^(2l) norm ≤C_(B,l,p)||T||_F, uniformly in the distribution. To see this, center the inputs individually. Separate diagonal terms (independent centered squares), linear terms and off-diagonal terms. For the last two use independent copies and replace each centered variable by its difference from the copy. Conditional expectation over the copies recovers each multilinear monomial, so Jensen bounds the original moment by the new one. The differences have independent symmetric distributions and may be multiplied by independent random signs. Conditional on the differences apply the sign bound from ONE-025 using their uniform magnitude bound. Treat diagonal centered squares separately by the same argument for linear polynomials.

The visible sum has matrix Σ B_m with Frobenius norm Oδ(q^((3+δ)/2)) by ONE-025 at M=floor(q/2) and positivity of all pairwise traces. The denominator is of order q². Thus ||s−σ²||_(2l)=Oδ,l(q^((δ−1)/2)). In each recovered lag the extra error has moment norm bounded by this times O((1+log q)M²/q), using ONE-022 and Σ_{m≤M} t_m≤M². This matches the existing bound for the ideal fill. Taking l arbitrarily large gives every fixed polynomial failure rate, including the union over lags and rounding at the fixed pilot lattice spacing.

Finally draw iid with probabilities equal to the given multiset frequencies. Its specified histogram is a most likely histogram. Moving a unit from any overrepresented symbol to an underrepresented one increases the multinomial probability by the factorial ratio times the probability ratio. Zero-probability symbols are omitted. There are at most (q+1)^B histograms, so conditioning on that histogram costs at most this polynomial factor. Conditional order is the desired uniform shuffle. Increase l to absorb the factor. This transfers the bound to arbitrary fixed histograms.

## ONE-032 · Unknown-density trials

blind.py checks the ONE-028 estimated fill in binary64 on seeded Bernoulli rings, probabilities 1/16,1/4,1/2. At exponents 12,16,20,22 there were 64,64,32,12 trials per probability using M=floor(q^(3/4)/32). All 516 trials had maximum scaled nonzero-lag error below 1/2. At q=2²² with 2896 erased entries, the largest errors by probability were 0.04479, 0.12329 and 0.22279. See blind.log, blind.time and blind{12,16,20,22}_{0.0625,0.25,0.5}.json. These trials use independent bits. The fixed-histogram conclusion is obtained by conditioning as in ONE-028.

## ONE-029/030 · Bounded markers and bounded noise amplification for arbitrary real data

**At q=4n, n consecutive arbitrary real entries can be read with uniformly bounded error amplification using only fixed markers in [0,1].** Both bounds are independent of n and of the payload magnitude. DRX-000122 TWO's high-lag construction prompted the question of stability as n grows. The sufficiency argument here stands independently. The threshold below 4n belongs to TWO's report.

Put unknowns x_j at j=0,…,n−1 and a known real marker p on the remaining 3n sites, with zero extension to the payload. At separations d=n,…,3n no unknown pair can meet. Subtract the known marker autocorrelation from C(d) to leave just the cross terms. ONE-004 determines C up to a constant, so use nonconstant coefficients only.

### ONE-029. A first improvement by a unit block

Equivalently place ones at 0,…,n−1 and data at n,…,2n−1 with all other entries zero. Then C(n+i)=Σ_{j≥i}x_j for i=0,…,n. Consecutive differences recover x. For absolute variance errors ≤η, the jump Fourier perturbation is bounded by 30η by ONE-004. Dividing by a single difference instead of two bounds every recovered error by

    (30η/q) Σ_{k=1}^{q−1} 1/(2 sin(πk/q)) = O(η log q).

This follows from sin(πk/q)≥2min(k,q−k)/q. The next construction removes the logarithmic growth.

### ONE-030. A marker built from signed sine waves

Let P₀=Q₀=1 and P_(j+1)=P_j+z^(2^j)Q_j, Q_(j+1)=P_j−z^(2^j)Q_j. On each block 2^j≤k<2^(j+1) take the coefficient sign σ_k from P_j in order and set c_k=σ_k 2^(−3j/4). For k=1,…,n define the fixed sequence

    p_(n+l)=1/2 + (1/64) Σ_k c_k sin(π k(l+1/2)/n),    0≤l<3n.

On the unit circle |P_j|²+|Q_j|²=2^(j+1) by expansion. A prefix of either polynomial splits into shifted signed complete blocks of distinct dyadic lengths by recursion. Its modulus is at most √2·2^(j/2)/(1−2^(−1/2)). Summing with block weights gives total modulus ≤√2/[(1−2^(−1/2))(1−2^(−1/4))]<32. This bounds the sine sum and places every marker in [0,1].

Put L=2n, G_i=C(n+i)−C_p(n+i) for 0≤i<L. By the sine addition identity,

    X_k=Σ_{j=0}^{n−1} x_j sin(π k(j+1/2)/n),
    G_i=Σ_j x_j + (2/64)Σ_{k=1}^n c_k X_k cos(2πki/L).

Both marker arguments j+i and j+L−i lie in the prescribed range. An unknown additive constant in G is harmless. Write g_k for the normalized length-L discrete Fourier coefficient. Then g_k=c_k X_k/64 for 1≤k<n, and g_n=2c_n X_n/64. Orthogonality gives

    x_j=(2/n) Σ_{k<n,k≥1} X_k sin(πk(j+1/2)/n)+(1/n) X_n (−1)^j.

This is a transform of the known high lags followed by a sine synthesis. With ONE-014 it has O(q log q) real arithmetic cost for dyadic n including marker generation and marker autocorrelation.

### The window estimate needed for stability

Take the periodic second difference 2G_i−G_(i−1)−G_(i+1). For the error in G this equals the global jump error at n+i except possibly at i=0. At i=L−1 the omitted value at 3n equals the value at n by symmetry. The local difference sums to zero. Thus

    L·4 sin²(πk/L) Δg_k = Σ_{i=0}^{L−1} ΔJ(n+i) (exp(−2πiki/L)−1).

The normalized sum of absolute q-point Fourier coefficients of the zero-extended window on the right is ≤12(1+log(2k)). Here and below log is natural. To check, let D_m=Σ_{0≤i<L}exp(−2πimi/q) and l=2k. The desired sum is Σ_m|D_(m+l)−D_m|/q. Even m contribute at most one in total. At odd m use D_m=1−i cot(πm/q). For r,s the circular distances of m and m+l from zero, the summand is bounded by πl/(4rs) using the cotangent difference and the sine lower bound. Where r<l/2 one has s≥l/2 and the sum is at most π(1+log l). The symmetric region has the same bound. On the remainder use 1/(rs)≤(1/r²+1/s²)/2. The sum there is at most (πl/2)Σ_{r≥l/2}1/r²≤2π. Adding the pieces gives at most 1+4π+2π log l. For l≥2 this is ≤12(1+log l).

By Fourier pairing and ONE-004, |Δg_k|≤360η(1+log(2k))/(L·4sin²(πk/L)). As |c_k|≥k^(−3/4) and sin(πk/L)≥2k/L, the maximum error of the data is bounded by

    5760 η Σ_{k≥1}(1+log(2k))/k^(5/4).

This finite constant is an explicit uniform upper bound. The cancellation of the two Dirichlet kernels prevents an unwanted log n from the cut at lag n. No assumption on the payload size, sign or regularity enters.

### ONE-031 · Finite gain measurements and pilot search

analog.py tests ONE-029 and ONE-030, using FFT synthesis and the dyadic inverse. At n=1,2,4,8,16 it also calls SAMcalc jump_correlations on the exact binary64 fractions of the synthesized profile. Those returns agree with jump autocorrelations to within 2.5×10⁻¹⁵. For each n it constructs the full linear noise map by applying all symmetric unit perturbations, then computes maximum absolute row sum. At n=4096 the trial with random real inputs recovered all entries to maximum error 2.32×10⁻¹¹. The unit-impulse design uses C(n+i)−C(2n). The rescaled sine design stretches the centered sine signal to peak 1/2, which scales the gain by twice the original peak. This rescaling preserves the bounded-gain theorem.

| n | single | block | sine as written | rescaled sine | alternate |
|---:|---:|---:|---:|---:|---:|
|128|993.90|34.42|429.57|37.05|29.85|
|512|3980.19|41.59|451.79|44.16|39.95|
|2048|15925.08|48.74|466.88|50.50|45.74|
|4096|31851.78|52.32|472.78|54.01|48.06|

The alternate column is a finite design experiment. At n=128 design.py tried six powers from 0.65 to 0.95 and 128 periodic sign masks on the dyadic sign sequence. Power 0.85 and mask 32 led to the smallest tested initial gain. Greedy coordinate rescaling of the first 32 coefficients reduced it from 31.68 to 29.85 (design.log, design.json). valdesign.py reuses those coefficients and the fixed tail rule at the lengths in valdesign.log, normalizing peak per length. The gain improvements shown are for these measurements. No minimum over the continuous design space is asserted. Reproduce using the SAMcalc environment with OPENBLAS_NUM_THREADS=1. analog.time records the first sweep.

TWO reported a uniform lower bound 15/4 for n≥2 using the high-row difference and the density of attainable differences. At n=1 the missing fourth size is identically zero and the rescaled sine gain equals 3.5. The bounded construction above does not rely on that lower bound.

## ONE-035 · Correction on real payloads and erasures

At q≥6n, n≥3, keep sizes 1 through 2n. Every pair of sampled positions has circular separation at least three. Hence lag-one and lag-two covariance entries only affect centering through their sum. Taking their changes opposite gives an invisible covariance direction. My first handoff wrongly inferred a barrier to payload recovery. DRX-000122 TWO identified that a smaller rank of these low-lag nuisance columns leaves **more** linear contrasts to distinguish the payload. The example obstructs full covariance recovery. The payload inference is withdrawn. See outbox.jsonl and TWO's high-contrast argument. Exploratory sparse.py and sparse_grid.py scans of combinations of low columns (sparse.log and sparse_grid.log) supplied no stronger obstruction and are superseded for the payload question.

## ONE-001 · A second reading supplies the mean

**ONE-001.** Add 1/9 at site zero and 3/9 at site one of a binary ring. Given its mean and systematic count MSE profile, the oriented original word is uniquely recoverable whenever the SAMcalc jump inverse exists. The ring length stays fixed. The mean is a separate measurement. The offsets encode two mirror sums in the fractional part of one correlation.

Write y for the marked word, C(d)=Σ y_i y_(i+d) with cyclic indices. SAMcalc 4.0.0 jump_correlations recovers J(d)=2C(d)−C(d−1)−C(d+1). Supply J(0) by zero sum. The kernel consists of constants by successive differences, and Σ C=(Σ y)^2 fixes that constant. Subtract the known offset autocorrelation P. Then

    9(C(d)−P(d)) mod 9 = x_d+x_(-d)+3(x_(1+d)+x_(1−d)).

Both digits are in 0..2. Call them A(d), B(d). Start with x_0=A(0)/2 and x_1=B(0)/2. Then x_(d+2)=x_d+B(d+1)−A(d). This works on odd and even rings including self-reflected sites.

## ONE-007 · Retained lookup and route to SAMcalc

The native binary sampling_error forward routine cannot take rational offsets. The independent forward measurement uses its phase definition directly. The inverse uses the installed exact SAMcalc method. Duck 2.3.5 core 0.11.3 retained discovery attempts ONE_DISC and ONE_DISC2 failed field validation and ONE_LOOKUP failed adapter admission at execution (disc.return, disc2.return, lookup.return). No retained operand entered this derivation.

## ONE-002 · One profile without a mean reading

The mean-free construction adds 1/11 at zero and −2/11 at one, allowing signed readings. All nonconstant binary rings of any length q≥2 are uniquely recovered in their original coordinates. The two constant rings give the same observations, since constant shifts disappear in centering. To keep readings nonnegative add a uniform 2/11 everywhere.

With pilot numerator vector t=(1,−2,0,…), y=x+t/11 and P the autocorrelation of t/11, obtain D(d)=C(d)−C(0) from D(0)=0, D(1)=−J(0)/2 and D(d+1)=2D(d)−D(d−1)−J(d). Retain

    R(d)=11[D(d)−P(d)+P(0)] mod 11
        =A(d)−2B(d)−2(x_0−2x_1) mod 11.

The unknown integer autocorrelation disappears. For each guess v=(x_1,x_0), walk through pairs w=(x_d,x_(1−d)) starting at d=1. The next pair u must satisfy

    w₁+u₂−2(w₂+u₁)−2(v₂−2v₁) ≡ R(d) mod 11,

with pair components numbered from one. Since u₂−2u₁ ranges over four distinct residues there is at most one continuation. Odd lengths 2n+1 end at pair n+1 with equal entries. Even lengths 2n require the step at d=n to reach the swap of pair n. Thus decoding takes linear time after inversion, using at most four candidate paths.

## ONE-003 · Why 11 is sharp for adjacent residue measurements

Consider any integer numerators p,r at the same two sites and denominator k. Compare words via h=x−x′. Every ternary difference vector is realizable by binary words. The homogeneous transition becomes

    p(w₁+u₂)+r(w₂+u₁) ≡ 2(p v₂+r v₁) mod k.

Use the same terminal rules and ternary pairs. These rules are sufficient because successive pairs assign disjoint coordinates until the center and R is even. Track a flag for whether any assigned coordinate differs from the first. Exactly the accepting paths with flag true are collisions beyond constant shifts.

graph.py starts all nine v, tracks (v,current pair,flag) and advances the whole reachable set until it repeats. Each iteration tests odd then even lengths starting with 1,2. The recurrence is autonomous so the repeat covers all later lengths. graph.log columns are k,p,r, number of lengths before periodicity, collision string through one period (X means collision), first collision length (0 for none). Sign reversal of both coefficients and interchange by reflection preserve collision existence. Representatives 0≤p≤|r|≤floor(k/2) thus suffice. Every k from 2 to 10 fails by length five. Denominator one gives no information. Row 11 1 −2 has four transient lengths and two repeating lengths, all clear. This minimizes common denominator for universal recovery up to constants using only these residues with two fixed adjacent pilots. Full rational measurements can retain further information.

### Evidence for ONE-002 and ONE-003

Run PYTHONPATH=$PROJECT/samcalc4/SAMcalc python3 -B demo.py and python3 graph.py in peers/ONE. demo.log records Python, SAMcalc version, source hash, the full q=8 example and exhaustive round trips for 1,020 binary words at q=2..9. For 10110010 the marked MSEs are (2239/7744,1163/1936,6887/7744,625/484), native jump output (−603/121,178/121,−2/11,2/11), gain 15. Residues (0,5,9,8,9,8,9,5) recover precisely 10110010. Independent scaled phase enumeration also matched native sampling_error on every unmarked input. No declared controller controls were used.

## ONE-006/008 · Failure without the mean and the remaining optimum

Without a mean, the ONE-001 residues after subtraction of the zero lag fail precisely at multiples of 3 or 5. Read the thirty positions of graph.log row 9 1 3, repeating from the start. Even the full marked MSEs collide for 00011 and 10000 at length five, since their scaled centered autocorrelation differences agree (scan.py, scan.log). At length three 001 and 010 collide only under the residue reduction. The scan tests lengths 2..16 and prints first collisions other than the constant pair in five columns, respectively (k,r,modulus)=(9,3,9),(9,3,10000),(7,3,7),(5,2,5),(17,5,17), p=1. Modulus 10000 exceeds the possible difference magnitude in these tests. ONE-009 resolves the bounded-offset full-data question. The unbounded-offset minimum remains open.

## ONE-012 · Does the second pilot distinguish the extremal pairs?

Equality in ONE-011 forces q=5n. Interchange the two words so the scaled jump difference has +1 at ±n and −1 at ±2n. Its integrated autocorrelation difference is

    L(d)=−max(0,min(d−n,q−d−n,n)),  0≤d<q.

The remaining question is binary realization for r=4. equality.py counts admissible ternary differences h using the residues of L and the sum. The initial open-ended diagnostic was interrupted by a closed head pipe. The bounded rerun through n=17 is in equality.log. Given h and its zero positions Z, choose common bits x_i there. Put H=Σh. The sum filter requires

    [8(2Σ_{i∈Z}x_i−|Z|)+2(1+r)]H=ΣL+2q(h_0+r h_1).

Subtracting the known pilot cross terms from L leaves exactly

    4 Σ_{i∈Z}(2x_i−1)(h_(i+d)+h_(i−d)).

This follows from the symmetrized product of difference and sum vectors. The constant part in the latter cancels after subtracting lag zero. Real least squares (lift.py and showlift.py logs) left nonintegral candidates and free directions. A modular elimination and exact binary check supersedes that diagnostic.

Compile g++ -O3 -Wall exact.cpp -o exact. Run ./exact 3 1 4 for a positive control (exact_control.log) and ./exact 4 1 17 then ./exact 4 18 40 for the search (exact.log and extended.log, use only completed rows). Each row gives n, number of folded h paths, sum-filter survivors, parity-consistent systems, binary assignments checked after parity and weight, and h with a witness. Integer equations are reduced modulo two, free binary variables are enumerated, and pivot variables found by back substitution before the full integer check. This independent realization search is absent from the native jump interface. The r=3 control found both 10000 vs 00011 and 11010 vs 01001. For r=4 no order-five equality occurred through n=26 (q=130). This leaves the general realization question open.

## ONE-034 · Joint elimination of mirror choices

The second pilot search in ONE-012 had a redundancy. For fixed h₀,h₁ and a specified set of nonzero h positions, the sums h_d+h_(−d) are determined. Indeed the residue modulo eight fixes each such sum since four times the other mirror sum depends only on parity. Only a mirror pair of occupied sites with sum zero permits either orientation. For d>1 use (+1,−1) and assign one sign swap bit. Thus one path now represents a whole family. At a self-reflection require both entries identical.

In the lifting equations let C_d=h_d+h_(−d)+4(h_(1−d)+h_(1+d))−2(h₀+4h₁). On the common bits Z the equations are

    Σ_{i∈Z} x_i(h_(i+d)+h_(i−d))
      = (L(d)−C_d)/8 + (1/2) Σ_{i∈Z}(h_(i+d)+h_(i−d)).

The left coefficients are independent of swap bits modulo two. Swapping changes the reflected terms in C_d in multiples of eight, and each occurrence on the right contributes linearly modulo two. Hence **one parity solve handles common bits and all free mirror orientations together**. Impose the parity of the weight when prescribed. For each solution passing the weight filter, test the full integer equations. The Gray code version precomputes both binary words as affine functions of the parity free variables. Consecutive assignments use a single XOR of each word with its direction mask. The unmarked centered autocorrelation equals minus half the Hamming distance to the corresponding cyclic shift, so each integer check reduces to counting changed bits plus the known pilot terms.

Build compressed.cpp with g++ -O3 and gray.cpp with g++ -O3 -mpopcnt. Their arguments are first and last n. compressed.log covers 1..36, longer.log extends via run_compressed.sh. gray.log covers 1..42, gray_more.log via run_gray.sh. Column order is n, grouped paths, weight-filter survivors, consistent systems, maximum number of free parity variables, weight-compatible assignments and witnesses. At n=35 the grouped calculation used 1024 paths, leaving 198 systems and 51080 candidate tests. At n=53 it used 24576 paths with 108090212 final candidate tests. No witness occurred through n=56, i.e. length 280. This extends ONE-012. Absence of equality at these lengths leaves the general distance of the (1,4)/8 design open.

### ONE-034 · Final coverage and computational limits

The exact realization test excluded the extremal ambiguity for the (1,4)/8 pilot through **q=320** and also at q=330. For lengths not divisible by five the analytic argument already excludes equality. For multiples q=5n use check_lifts.py and check_lifts.log. These reconcile the direct and compressed tests by final candidate counts and the two compressed implementations by all seven columns. In particular n=61 used 98,304 groups and checked 1,685,760,559 weight-compatible assignments. No length-independent improvement to the 1/200 radius for this second pilot is claimed.

The older sign-by-sign process stopped at its 3000-second budget during n=35. check_even.sh has per-size limits listed in even_runtime.log. The compressed and Gray-code loops use per-size limits in compressed_runtime.log and gray_runtime.log. Capacity-specialized builds short.cpp and medium.cpp use bitset widths 320 and 384. Compile with g++ -O3 -march=native. The runs ./short 57 59 and ./short 61 61 completed in short.log and sixtyone.log with timing files short.time and sixtyone.time. The command timeout 630 ./medium 65 65 reached its time budget before a complete row, leaving sixtyfive.log empty (sixtyfive.time, exit 124). **Length 325 remains unresolved** by this search. The boundary concerns the second pilot only. The sharp binary example at q=5 for the first pilot is exact.

### Replay and handoff

The named artifacts are under DRX-000122 peers/ONE. The evidence indexes separate mathematical deductions, exact finite checks, numerical trials and controller diagnostics. The two standalone Lean sources share the declaration RingRecovery.expand. For a single library import that declaration once. For computation start with stable.py and endtoend.py for the power-of-two inverse, certify.py for exact regeneration, smaller.py and sharp.py for small rational instances, and analog.py for real signals. Reconciliation is in reconcile.py and reconcile.log. The three controller returns contain a JSON object followed by a file-location line, so the checker uses raw_decode on the object. None of the three failures was a declared control.

The next mathematical question for the second pilot is whether the order-five shape in ONE-012 can occur for any binary pair. For multilevel data the sharper coefficient choice in ONE-018 is verified through eleven powers of two. A general termination argument would replace that seed search. For missing data, the threshold in ONE-026 concerns the mean-fill decoder. The information remaining in the observed sizes may support a larger erasure range.
