# THREE · What a clock learns before its frame resets

**Six paired clock trials per shared orientation suffice to identify any rational histogram up to rotation, however many bins it has. With arbitrary real masses the sharp worst case is as many trials as there are bins.** Here identification uses exact transcript probabilities over repeated blocks. A nonzero Fourier mode of a rational histogram forces an entire family of modes to occur. The clock can compare their orientations in small groups.

**With five bins, withholding the count total changes the optimal sample exponent from 6 to 20/3.** Three trials per orientation suffice for identification in both cases. Recovering the normalized histogram up to rotation with worst-case error at most one third costs order D⁶ blocks for known total D and order D^(20/3) blocks for unknown total at most D. The hard examples have totals in a ratio very close to √5. One wave reverses sign. The stronger three-factor signal contains that wave twice, so the reversal shows up only in the weaker three-factor signal. For example, the histograms (94,79,54,54,79) and (111,146,201,201,146) give three-sign distributions only about two ten-millionths apart in total variation at the centered setting.

The clock experiment joins the cyclic half-click example in **115R/R-THREE-026** to the paired clock in **116/ONE-338–342**, with the alias calculations checked in **116R/R-TWO-066–067 and R-THREE-016**. Each trial draws a fresh rate and compares two half-turn labels at a chosen integer time separation and offset. It returns one sign. Rates are uniform inside their bins. All rates in one block share a random rotation by a whole number of bins. Between blocks the rotation is redrawn independently and uniformly. The shared rotation, resets and statistical questions are the new ingredients.

### Reading routes

* **Identification.** Begin at S-THREE-010 for the equivalence with products of Fourier coefficients whose frequencies sum to zero. The exact rational table is in 011. For known total D, 016 gives the finer rules. They are sharp by D≥3N for N bins allowing zeros, or D≥4N with positive counts. Both constants are best possible (023–025). At six bins, 019 finds the first six-trial obstruction at D=18. Of 5,620 orbits exactly two still coincide at five trials.
* **Cost of recovery.** At fixed N the known-total cost at the table length s is Θ_N(D^(2s)) blocks (013–014,018,021). For an unknown total bounded by D the same exponent holds when the unrestricted length is at least four (038). For five bins read 048–052. With m≥3 trials per rotation the sharp cost is Θ(max{1,(D²/m)^(10/3),D⁶/m²,D⁴/m}). Section 052 explains the crossovers at √D and D². Section 059 independently checks the first seven example pairs by directly averaging integer counts.
* **A real wave shifted by half a bin.** Sections 001–005 optimize the first visible signal. The odd-bin shortcut in 003 is replaced by 004. Sections 006–009 give a wrapped normal transition at N²/ρ² trials for contrast ρ. Feedback gains nothing at first visibility but strictly improves that transition. Sections 026–032 derive costs below the transition and compare repeated resets with saved anonymous equality levels from 115R/R-FOUR-094,108 and R-TWO-033.
* **What the recorder can change.** Sections 034–036 and 040–045 use discrete carry labels from 115R/R-ONE-011,018, including the corrected starting-position restriction. In this separate model d continuous unknowns need only d reported binary probabilities with internal randomization. When labels can be pooled before the shift, allowing the two ticks to use distinct pooling programs changes the short-lag penalty from a fourth power to a square.
* **A schedule hidden from the recorder.** Sections 033,037,046–047 treat the Gaussian carry sensor of 116/TWO-3,11 and 116R/R-ONE-012. At six steps exactly 129 side messages suffice for every schedule. At seven the range is now 255–259. Section 046 gives the table format and an independent check over every schedule. The encoder sees the inputs. The decoder knows the schedule and the readings.

Results retain their discovery numbers. References such as 116/ONE-338 abbreviate DRX-000116, peer ONE, result ONE-338. A peer prefix beginning with R identifies the review index. Paths without a parent label are relative to this run's peers/THREE. For exact parent paths use python3 ../../../prep/sources.py show followed by the qualified IDs from this directory. Review checks that use the original computation share its dependencies. All new theorems below use the stated observation models. Computations are identified separately with their inputs and checks.

## How long must a clock keep its orientation?

A binary clock can recover a histogram one probability at a time when its frame is fixed. If the rate bins rotate together by an unknown uniform number of bins between blocks, the same clock can need a whole block of N independent rates to see a half-bin change. Even unlimited independent shorter blocks miss that change.

## S-THREE-001 · The first visible term

Combine 115R/R-THREE-026 (ONE-108) with 116/ONE-338–339 and 116R/R-TWO-066–067. The shared random orientation is a new experiment. For N≥2 put ζ=exp(2πi/N). Draw J uniformly modulo N once per block. Each trial draws an independent rate U conditional on J, uniform within bin [j/N,(j+1)/N) with bin mass

    (1+ρ Re(exp(iθ) ζ^(J+j)))/N,     0<ρ≤1.

Use fresh uniform phase V and compare the two binary half labels at V and V+kU+δ, k a positive integer. Write s=1 for equal and −1 otherwise. If both labels are retained, the first is an independent fair bit conditional on this sign and the rate, by translating V through a half turn. Integrating V gives conditional mean g(kU+δ), g(x)=1−4||x||. Set

    A(k,δ)=∫₀¹ ζ^floor(Nu) g(ku+δ) du.

The uniform contribution vanishes for each positive integer k. Conditional sign probability is (1+sρ Re(exp(iθ) ζ^J A))/2. Even when settings depend on prior signs, along any specified transcript the settings are fixed. Multiply these probabilities and average J. Only exponents divisible by N survive. Below length N the law is independent of θ. At length N only the two extreme terms depend on θ. Subtracting the θ=π/N law from θ=0 gives per path

    2^(2−N) (ρ/2)^N (∏ s_i) Re(∏ A_i).

Randomized strategies follow by conditioning on their coins. Independent resets erase cross-block products, so the lower bound applies under adaptive scheduling across shorter independent blocks as well.

## S-THREE-002 · Exact best strategy at first visibility

Only span one is needed. Report the parity of signs. For even N center a bin on the peak of g. Odd N requires a relative offset, derived below.

Write B(x)=A(1,−(x+1/2)/N), so the peak is at bin-coordinate x measured from bin zero's center. B(−x)=conj B(x), B(x+1)=ζB(x), B(x+N/2)=−B(x). Put h=1 for even N and 1/2 for odd N, b=πh/N, and a=0 for even N and 1/4 for odd N. Then B(x+h)=exp(2ib)B(x). On x=a+hy/2, −1≤y≤1,

    B(x)=exp(2πia/N) L z(y),
    z(y)=1+2c²−y²+2icy,  c=cot b,
    L=2h²/N² (even),   2h² cos(π/(2N))/N² (odd).

Indeed B is continuously differentiable by integration. In the interval interior its second derivative in x is 8/N² times the antipode bin phase minus the peak bin phase, by the slope jumps of g. Those phases are −1 and 1 for even N, −exp(iπ/N) and 1 for odd N. Reflection about a after removing the displayed rotation conjugates the value. Matching value and first derivative at the ends by exp(2ib) gives the stated linear and constant coefficients (N=2 included). Thus |z|²=(1+2c²)²−2y²+y⁴.

For N≥3 no larger span can improve the maximum real product. Use the odd Fourier expansion in 116/ONE-338 and set C_N=(4/π²) sinc(π/N), where sinc(t)=sin(t)/t. For each positive odd harmonic m at most one signed frequency ±km is congruent to −1 modulo N. All other frequencies cancel in the bin sum. A surviving term has magnitude C_N/(km³), since bin integration contributes sinc(π/N)/(km) in absolute value. The tail sum over odd m≥3 of m^(−3) is at most 1/27+1/18=5/54 by integral comparison. Consequently

    |B(x)| ≥ C_N (49/54),     |A(k,δ)| ≤ C_N (59/54)/k.

For even N one may take a span-one response on the required line, since the phase along each arc varies continuously between its two endpoint directions and the arcs cover the circle. For odd N rotate a center by an integer multiple of π/N to within b of any required line. Its projection is at least (√3/2) C_N (49/54), exceeding C_N (59/108). This replaces any individual longer span holding all others fixed. For N=2 even k cancel and odd k give A(1,δ)/k by integration over half turns.

**Correction S-THREE-053.** The earlier primitive bound |A(k,δ)|≤N sin(π/N)/(4k) is valid by summation over bin boundaries, but its k=2 constant π/8 exceeds (4/π²)(49/54)√3/2. The old comparison had this inequality reversed. The harmonic bound above supplies the needed strict inequality for both parities. All downstream uses of span one or the maximum response use this corrected argument.

Let M be the maximum absolute real product of N responses. For even N, M=[L(1+2c²)]^N by taking x=0 every time. In either parity the optimal TV is 2(ρ/2)^N M by summing absolute path differences and halving. Fixed settings attaining M realize this bound, with parity of signs retaining all TV.

## S-THREE-003 · Failed odd-bin shortcut

An earlier handoff suggested identical settings by pair averaging. In fact z(m)²−z(m+d)z(m−d)=d²(2+2m²−d²−4imc). The imaginary term prevents that comparison. Moreover although N center phases total π/2, independent rotations by 2b allow that total to be reduced to b modulo π. The odd-N common centering claim is superseded by S-THREE-004.

## S-THREE-004 · Sharp odd-bin optimization

For odd N≥3 put A₀=1+2c², φ(y)=arg z(y). Choose the unique 0<y*<1 satisfying

    (N−1)φ(y*)+arctan(y*/c)=b.

Use x=a+hy*/2 on every trial except one, where x is increased by h times −(N+1)/2. This makes the center sum −b. Then

    M=L^N |z(y*)|^N cos(b−Nφ(y*)).

Here are details of global optimality. Reflect each y to its magnitude and write T=Σφ(|y|). Center sums are odd multiples of b modulo π. For T≤b the best possible absolute cosine is cos(b−T), attained by all positive parameters and center sum −b. For T>b scale the magnitudes down together to reach T=b, increasing the product of moduli and attaining unit cosine. Thus optimize on 0≤y_i≤1, T≤b.

An endpoint 1 would force all others zero. It loses to taking φ(y_i)=b/N. Indeed φ'=2c(A₀+y²)/|z|² increases from 2c/A₀ to 1/c. Thus this equal y is at most bA₀/(2cN)≤7/(6N), since b cot b≤1 and c²≥3. The squared modulus product normalized by A₀^(2N) is at least 1−2Ny²/A₀²>1−1/A₀², beating the endpoint. At T=b with any interior coordinate decreasing it improves modulus to first order at only second-order cosine cost. At T<b any zero can increase profitably. Thus all coordinates are interior.

Stationarity now requires

    tan(b−T)=y(1−y²)/(c(A₀+y²))

for every coordinate. If two distinct values u<v occur, cross multiplication gives A₀(1−u²−uv−v²)=uv+u²v², hence (u+v)²=1+uv(1−(1+uv)/A₀)>1. Take u minimum and v maximum. Then T≥φ(v)+2φ(u)>b since b−φ(v)≤(1−v)/c and 2φ(u)≥4cu/A₀>(1−v)/c. All values therefore agree. Differentiating the real product at equal y gives the displayed root equation, whose left side increases from zero to Nb. This also explains why feedback adds no TV at first visibility.

## S-THREE-005 · A three-bin reference

For N=3 and ρ=1 the common centered setting x=0 has B=1/3 (bin means 2/3,−1/3,−1/3). Averaging the conditional sign product leaves only the two extreme terms, giving parity mean ±1/108. With equal prior the parity information in nats is D((109,107)/216 || (1,1)/2). Duck 2.3.5 core 0.11.3 GEN5_RELATIVE_ENTROPY at 128 bits returned COMPLETED, CERTIFIED_RELATIVE_ENTROPY, bounds in par3.out lines 56–60, key THREE_PAR3, input par3.submitted.json, no control_outcome. This baseline is strictly improved in TV by S-THREE-004.

## S-THREE-006 · The cost past first visibility

Write D_m for the largest single-block TV in S-THREE-001. Uniformly for m≥N≥2 and 0<ρ≤1 there are absolute constants c,C>0 such that with H=N log(1+N/(mρ²)),

    exp(−CH) ≤ D_m ≤ min(1,C exp(−cH)).

Thus at first visibility even full-strength profiles can require exponentially many blocks. With a sufficiently long common orientation, order N²/ρ² observations give constant distinguishability. Feedback cannot change this order. The proof uses the smoothness of a *transcript law* rather than separate estimates of each outcome probability.

**Upper bound.** Before the random rotation let P(θ) be the vector of path probabilities, a trigonometric polynomial of degree m. At θ+it each binary branch contributes to the sum of absolute weights by at most √(1+ρ² sinh² t). Indeed for a response magnitude r≤ρ the two half factors have moduli |1±r cos(α+it)|/2. Their sum is the semimajor axis of the ellipse with foci ±1 through r cos(α+it), bounded by the ellipse of axes √(1+r² sinh² t), r sinh t since r cosh t≤√(1+r² sinh² t). At t=0 the sum is one. Inducting from the leaves handles feedback. Thus Fourier coefficient j has ℓ¹ norm at most

    exp(−|j|t + (m/2) log(1+ρ² sinh² t)),    t>0,

by shifting the finite Fourier integral. Averaging J then differencing removes everything except odd multiples of N. Summing the two tails and halving yields

    D_m ≤ 2 exp(−Nt + (m/2)ρ² sinh² t)/(1−exp(−2Nt)).

Take t=log(1+x)/2, x=N/(mρ²). Since sinh² t=x²/(4(1+x)) and x/(1+x)≤log(1+x), the exponent is ≤−3H/8 and the denominator is 1−exp(−H). Use D_m≤1 for H<1.

**Lower bound.** A continuous randomization removes all higher harmonics exactly. Draw α uniformly on the circle each trial and choose δ with density 1+cos(2πδ−α) relative to uniform turns. The first harmonic of g is (8/π²)cos(2πu). Integrating in δ and over rate bins for k=1 gives mean sign

    r cos(ψ−α−π/N),   r=(2/π²)ρ sinc(π/N),   ψ=θ+2πJ/N

for N≥3 (the signed exponent surviving in A is −1). Equivalently use angle β=α+π/N. For N=2 both signed exponents survive and ψ is restricted to 0, π/2, π, 3π/2. This case is handled separately below.

Split m trials into N groups of q=floor(m/N), discarding the remainder. In each group construct a complex random variable W of modulus ≤1 with conditional expectation λ exp(iψ), where

    −log λ ≤ C log(1+1/(qr²)).

For qr²≥32 use W equal to the direction of the mean of s exp(iβ), setting W=0 at zero. Rotation and reflection give the required expectation. The unnormalized mean has expectation (r/2) exp(iψ) and mean squared error ≤1/q. Normalization changes distance to the true direction by at most 2 times the unnormalized error divided by r/2. Thus 1−λ≤8/(qr²), also valid at zero by the same pointwise loss bound.

For qr²<32 use the same uniform β throughout a group with fresh offset randomization. Put W=exp(iβ) times majority sign on the largest odd l≤q. If f_l(t) denotes the mean majority of independent signs of mean t, differentiation of the binomial tail gives

    f'_(2d+1)(t)=(2d+1) binom(2d,d) 4^(−d) (1−t²)^d.

This is ≥c√q on |t|≤r by the central binomial estimate and qr²<32, r≤2/π². Integration against cos(β−ψ) gives λ≥c r√q, with a possibly smaller absolute c. These two regimes give the asserted logarithmic bound. The real part of the product of N independent group outputs has expectations ±λ^N under the two hypotheses, hence TV≥λ^N. Since q≥m/(2N) this suffices.

For N=2 the centered sign has conditional mean (ρ/2)cos ψ. Take majority on odd l≤q as above in each of two groups, giving product expectation f_l(ρ/2)^2 versus zero. This gives TV at least c min(1,mρ²) by restricting the derivative integral to |t|≤min(ρ/2,1/√l). To reach TV approaching one for large mρ² use the event that absolute mean sign exceeds ρ/4. Bounded independent sign concentration gives TV≥1−4 exp(−mρ²/32). Together these imply the stated lower bound by increasing C.

## S-THREE-007 · Exact transition curve

Let N tend to infinity, allowing arbitrary 0<ρ=ρ_N≤1, and mρ²/N²→τ in (0,∞). Put a=4/π², σ²=1/(a²τ), and let w_σ denote the centered normal density of variance σ² summed over translates by 2π. Then

    lim D_m = (1/2) ∫₀^{2π} |w_σ(t)−w_σ(t−π)| dt.

In ordinary terms, the best clock acts as a Gaussian phase reading rounded around a circle. The two candidate orientations sit opposite each other on this rescaled circle. The formula also yields equal-prior success by adding one and halving.

**Upper bound by a more informative experiment.** Set a_N=max |A(k,δ)|. By S-THREE-002 this is L(1+2c²) at span one, tending to a. A sign of mean μ=ρ Re(exp(iψ)A) has phase Fisher information

    I=μ'²/(1−μ²) ≤ ρ²a_N²,

since μ²+μ'²≤ρ²a_N²≤1. Fix an integer K. Give the receiver the index of the consecutive packet of K shifts J containing the truth, discarding a last incomplete packet at TV cost ≤K/N. Packet weights agree under both laws. In each packet the local phases relative to its first null phase ψ₀ are ψ₀+u/N with u=2πj or 2πj+π for 0≤j<K.

For any strategy, augment each sign by an independent conditional Gaussian of variance one and mean

    (u/N) √(ρ²a_N²−I_i),

where I_i is that sign's conditional information at ψ₀ computed from its chosen setting given the past. This is a mathematical enlargement for an upper bound. The original strategy ignores the added observations. Under u=0 the combined conditional score X_i for phase has mean zero, variance exactly ρ²a_N², and third absolute moment O(ρ³) uniformly over histories. Indeed the sign score is sμ'/(1+sμ) with denominators uniformly bounded below for large N. The extra Gaussian provides the missing variance. Consequently Δ=Σ X_i/N converges to a centered normal of variance V=τa². To see this directly, expand each conditional characteristic function to second order. Its deterministic part is 1−t²ρ²a_N²/(2N²), and iterating costs O_t(mρ³/N³)=o(1).

For the finite set of u, the joint log likelihood ratios against u=0 are

    uΔ − u²mρ²a_N²/(2N²) + o_P(1).

For clarity when ρ can be very small, put d_i=μ_i(ψ₀+u/N)−μ_i(ψ₀). Expand log(1+s d_i/(1+sμ_i)) to second order. In the linear sum replacing d_i by uμ'_i/N costs variance O_K(mρ²/N⁴), because s/(1+sμ_i) is conditionally centered. Replacing the quadratic sum by its conditional expectations costs variance O_K(mρ⁴/N⁴), and the deterministic Taylor error is O_K(mρ²/N³). Cubic remainders total O_K(mρ³/N³). The Gaussian log likelihood is exact. Moreover the second moment of each full likelihood ratio is at most exp(O_K(mρ²/N²)) by iterating the one-step conditional second moments, so expectation of the absolute difference of the two mixture likelihoods converges. All estimates hold for arbitrary sequences of packet indices and strategies.

The packet bound therefore tends to TV between two equally weighted K-point grids blurred by N(0,σ²), one grid shifted by π. Let K increase. Reducing this observation modulo 2π gives exactly the displayed wrapped laws. Conversely add a uniform independent cell index from 0 to K−1 to the reduced observation (times 2π). Its TV discrepancy from the original is bounded by E min(1,|floor((Z+θ)/2π)|/K), with Z normal and θ=0 or π, by translating the uniform cell index. This tends to zero.

**Attainment.** Use floor(m/√N) pilot signs at two span-one offsets with response arguments 0 and π/2, splitting nearly equally. These exist by the continuous arcs, and both magnitudes tend uniformly to a (also immediate from the bin phase converging uniformly to exp(2πiu)). Divide the means by their known amplitudes with the appropriate sign to estimate cos ψ and sin ψ. The angle estimate ψ̂ has circular error O_P(N^(−3/4)) uniformly by the second moment bound. Choose a span-one offset making the remaining sign mean ρ|A| sin(ψ−ψ̂). Add the remaining sample mean divided by ρ|A| to ψ̂. Conditional on the pilot, the centered scaled error times N tends to N(0,σ²) by the bounded Bernoulli central limit theorem, and the scaled sine approximation error is O_P(N·N^(−9/4)). Thus the final estimate multiplied by N modulo 2π tends to the respective wrapped laws. Total variation has lower limit at least their distance by testing continuous bounded functions. This attains the upper bound with just two stages.

## S-THREE-008 · Feedback is strictly valuable at the transition

Here ρ_N→r in [0,1]. Write F(V) for the wrapped TV of S-THREE-007 at variance 1/V, F(0)=0. The optimal limit with every setting fixed before any answer is

    max_ν ∫ F(τ ∫ f(ψ+t) dν(t)) dψ/(2π),
    f(t)=a² sin² t/(1−r²a² cos² t),

where ν ranges over probability measures on the circle. It is strictly less than F(τa²) for every finite positive τ. This differs from first visibility, where a fixed schedule was already optimal.

Indeed F is continuous including at zero by the absolutely convergent wrapped normal Fourier series at bounded V (coefficients exp(−j²/(2V))). Increasing the variance strictly decreases TV because convolution with an everywhere positive density strictly contracts the signed density difference which has both signs. Compactness and continuity therefore give a maximum, and every ν has average information strictly below a² by integrating in ψ first. This gives the strict gap.

For the upper bound fix a deterministic schedule (randomization is a mixture) and take a subsequence along which the empirical distribution of response arguments converges to ν, assigning arbitrary arguments to zero responses. Increase each response magnitude to a_N as an oracle. The original signs are obtained by independent sign flips with mean multiplier |A|/a_N. Packet likelihoods now have deterministic information per step, so the preceding expansion applies without Gaussian additions. Total scaled information converges uniformly in the packet origin ψ to τ∫f(ψ+t)dν(t) by continuity and compactness. At zero information all likelihood ratios converge to one. Averaging the packet bounds as Riemann sums and taking K→∞ by bounded convergence gives the claimed upper bound.

For attainment first mix ν with arbitrarily little uniform measure to ensure information bounded away from zero. Approximate it by deterministic schedules of response arguments at span one (magnitudes uniformly approach a). Use the same fixed pilot as S-THREE-007, then add to ψ̂ the sum of sign scores at ψ̂ divided by their summed information there. No later setting depends on the pilot. Conditional on the pilot the score expectation for sign i is

    μ'_i(ψ̂)[μ_i(ψ)−μ_i(ψ̂)]/(1−μ_i(ψ̂)²)
      = I_i(ψ̂)(ψ−ψ̂)+O(ρ²|ψ−ψ̂|²),

and its variance is I_i(ψ̂)+O(ρ²|ψ−ψ̂|). The scaled bias tends to zero since N|ψ−ψ̂|²=o_P(1). Bounded scores give the conditional normal limit, with variance reciprocal to the local scaled information. Jointly retaining ψ̂ and the final multiplied phase modulo 2π yields a uniform coarse phase with these conditional wrapped laws by Riemann summation. Their TV is the stated average. Let the uniform mixture weight tend to zero.

## S-THREE-009 · In weak signal the best fixed design changes

If r=0 then ∫ f(ψ+t)dν(t)=a²(1−d cos(2ψ+γ))/2 where d∈[0,1] is the magnitude of the second Fourier coefficient of ν. At τa²≤1/8 a single axis (d=1) is optimal, while for sufficiently large τ equal orthogonal allocation (d=0) is strictly better than a single axis.

For the first claim the wrapped density difference has sign cos t in this range. Indeed in its odd cosine series, |cos jt|≤j|cos t| for odd j and the first coefficient dominates the weighted tail. Hence

    F(V)=(4/π) Σ_{j positive odd} (−1)^((j−1)/2) exp(−j²/(2V))/j.

This is strictly convex on 0<V≤1/8. After two derivatives each term relative to the first is bounded by 2j³ exp(−4(j²−1)) for j≥3, whose sum is below one (bound by 2j³ exp(−8j) there). The same bound suffices for sign dominance. Symmetric averaging of a convex function increases with d. At large τ the orthogonal design loses at most 2 Pr(|Z|≥π/2) with Z normal of variance 2/(τa²) by nearest-center testing. A single axis loses at least a constant times 1/√τ from the interval |ψ|≤1/√τ near its blind direction, since F(a²)<1. This establishes a design change without specifying the entire maximizing curve.

## S-THREE-010 · From clock trials to all orbit moments

Now allow arbitrary N-bin probability masses x_j, retaining uniform within-bin rates, uniform shared cyclic shift and fresh phases. Recover the masses up to cyclic shift from exact transcript laws. The minimum block length changes dramatically if the masses are rational.

Write X_r=Σ x_j ζ^(rj). For a shift by J bins each coefficient acquires a factor ζ^(rJ) (choose shift direction accordingly). At block length m the available data are precisely equivalent to

    ∏ X_(r_i),    Σ r_i=0 mod N,    number of factors ≤m.

Indeed each sign probability is affine in the rotated masses. Conversely by 116/ONE-339 and 116R/R-TWO-067 the N−1 prescribed probabilities plus the constant span all linear forms, so expand each desired product and use separate independent trials within a block for its factors. Averaging over J selects exactly zero sums. Settings may repeat. This is an exact-law statement involving potentially many distinct schedules. The shorter span in 116/ONE-342 and 116R/R-THREE-016 works as well. It is still necessary for the entire class, since an invisible Fourier pair under all shifted rows stays invisible in every product, even against the uniform histogram. In detail the triangle supports only odd multiples of each lag. Below the stated span the mode 2^v₂(N) for non-powers of two (or N/2 for powers of two) and its negative cannot occur. Rational witnesses can use all conjugates of that mode, which share the obstruction.

For real masses the worst necessary and sufficient length is N. At degree two one knows support and magnitudes. Ratios of two matching coefficient sets on support are unit phases z_r with z_(−r)=1/z_r. At length N every zero sum splits into zero sums of length ≤N by repeated partial residues. Thus products of ratios give a well-defined character on the generated subgroup (compare words by reversing signs), necessarily the restriction of a cyclic shift. S-THREE-001 gives necessity. This argument uses orientation-preserving cyclic symmetry, distinct from an unlabeled tree observation.

## S-THREE-011 · Exact rational block lengths

For rational masses, the worst required length is as follows. The same table holds for strictly positive rational masses. Here p,q are distinct odd primes and exponents are positive.

| N | Block length |
|---|---:|
| 2 | 2 |
| odd prime power or pq | 3 |
| other odd N≥3 | 4 |
| divisible by 6 or even with at least two distinct odd primes | 6 |
| 2^a p^b with a≥2 and p≥5 | 5 |
| remaining even N≥4 | 4 |

**Why rationality helps.** On every supported order d>1 all frequencies (N/d)u with u a unit modulo d occur. Indeed the rational coefficient polynomial vanishes at one primitive dth root iff it is divisible by the cyclotomic polynomial. The support is therefore a union of full order layers. Once a ratio on each layer has the form exp(2πi s_d u/d), a common shift exists exactly when s_d and s_e agree modulo gcd(d,e) for every pair, by ordinary simultaneous congruences. We derive the length cost of each step.

**Odd layers need only triples.** Suppress d in z_u. For an increment h and units x,x+h put D_h(x)=z_(x+h)/z_x. Comparing zero triples (x+h,y,−x−h−y) and (x,y+h,−x−h−y) shows D_h(x)=D_h(y) when the four arguments are units and x+h+y is a unit. For primes ≥5 two admissible x,x' have a common intermediate y by avoiding 0,−h,−h−x,−h−x' modulo each prime. If 3 divides d, first take h divisible by 3. Then choose y≡x modulo 3 for x,x' of the same class. The two classes have identical derivatives by D_h(−x−h)=D_h(x). In all cases choose residues simultaneously by CRT.

Thus D_h is constant for h in the subgroup H of all increments if 3 does not divide d, or multiples of 3 otherwise. These constants multiply under addition, since x,x+h,x+h+k can all be made units by avoiding three residues at primes ≥5 and just zero at 3. Divide by a character extending this subgroup character. The remaining ratio is constant on each occupied coset of H. For H full the constant is one by inversion and the triple 1,1,−2. Otherwise opposite cosets have reciprocal constants and the same triple forces a cube root, again a character.

**Even layers.** Every even residue is a sum of two units (avoid 0 and the target at each odd prime, use odd summands at 2). Every odd residue is a sum of at most three by first subtracting 1. At length six the product representing each residue is well defined by comparing any two such words. Adding a single unit respects products because the two representative lengths have opposite parity, so their sum plus one is at most six. This gives a character.

When 3 does not divide d, four suffice. For every even h the equality of products on x+h,y and x,y+h gives constant D_h directly. The same three-point argument as above applies to all even increments including at prime 2. Remove an extending character. The remaining constant on odd units is ±1 by inversion, absorbed by a shift of d/2.

**Gluing layers.** For g=gcd(d,e)>1 compare representations of N/g in the two layers. The needed residues d/g and e/g cost one unit if equal to 1, two for a nonunit in odd modulus or an even residue in even modulus, and three for an odd nonunit in even modulus. For odd modulus two suffice by avoiding two residues at every prime. This comparison enforces agreement modulo g. Costs total at most six. For odd prime powers and odd pq every overlapping pair is nested, hence total at most three. Other odd moduli cost at most four. For even N with a single odd prime p≥5, two even layers with identical 2-adic valuation are nested, hence cost at most four. With different valuations one cost is two, total at most five. A mixed odd and even pair costs at most four. Pure powers of two are nested with comparison cost at most three. Together with the direct order-two case these are the table's upper bounds.

**Sharp examples.** In each construction fix DC equal to one and multiply all supported nonzero Fourier values by the same sufficiently small positive rational ε<1/N. Unspecified frequencies vanish. Inversion then gives strictly positive masses and the specified conjugate assignments give rational masses (the sums are fixed by all cyclotomic automorphisms).

* One trial always averages to uniform. For d>2 use a single order-d layer with values one versus z_u=(t+exp(2πiu/d))/(t+exp(−2πiu/d)) for an integer t≥2 chosen so z_1 is not a dth root. This is possible since the ratios are distinct as t varies. Pairs agree, and for even d no triple in this layer sums to zero. For d=6 only ±1 occur and every zero sum below length six balances the signs, giving the sharp six whenever 6 divides N.
* For odd N outside the first two odd forms choose incomparable d,e with g>1. Such a pair exists by taking pq,pr with three primes or p²,pq when p²q divides N. Use ones on both layers versus shifting just one by one bin. No mixed triple can sum to zero since the singleton would have to lie in the intersection, and the two shifts disagree modulo g.
* When 2pq divides N take d=2p,e=2q. For 4p dividing N take d=2p,e=4. Again shift only one layer. A distinguishing mixed product must sum to the nonzero intersection element in each layer (g=2). Reaching p modulo 2p requires three units, reaching q modulo 2q requires three, and reaching 2 modulo 4 requires two. These give the six and five lower bounds respectively.

These witnesses also work with integer counts after clearing a common denominator. In contrast, the real half-click family can isolate a primitive pair at arbitrarily large order. Closing the support under cyclotomic conjugation changes the worst-case block length from N to at most six.

## S-THREE-012 · A short second derivation with fewer measurements

The layer proof simplifies further when comparing **two rational candidates**. The unit argument in S-THREE-011 also covers arbitrary real candidates with full order layers, whereas this shortcut exploits the actual coefficient field.

For d>2 in support let z=Y_(N/d)/X_(N/d). Its conjugates under σ_u sending a primitive dth root to its uth power are exactly the ratios on the layer. They have modulus one by pair moments. One further moment family per layer suffices.

| d | relation from equal moments | length |
|---|---|---:|
| odd | z²=σ₂(z) | 3 |
| even, 3∤d | z³=σ₃(z) | 4 |
| 6 divides d | z⁴=σ_b(z)σ_c(z), b+c=4 | 6 |

In the last row choose b odd avoiding 0 and 4 modulo every odd prime dividing d, c=4−b. Each relation means repeated frequency 1 against the listed frequencies, in units of N/d. Apply all automorphisms. In turns the vector of arguments satisfies an integer linear system modulo one with diagonal scalar 2,3 or 4 minus respectively one, one or two permutation matrices. It is nonsingular by the maximum norm. Its adjugate forces every phase rational in turns. Hence z is a root of unity in the dth cyclotomic field. If its order is l then adjoining it to that field gives the lcm(d,l)th cyclotomic field by Bézout, so φ(lcm(d,l))=φ(d) by the cyclotomic degree formula. Consequently l divides d for even d and divides 2d for odd d. In the latter case the negative of a dth root fails z²=σ₂(z). Thus all ratios are shifts. Order two already follows from the pair. This replaces the many internal tests by at most Σ_{d|N}φ(d)=N conjugates per family.

## S-THREE-013 · Linear many moments suffice for finite count recovery

Suppose the masses are counts divided by a known common total D. Write s for the table length. There is a two-stage procedure using O(N) moment settings of degree ≤s and

    O(N D^(2s) log(N/η))

independent s-trial blocks to recover the exact rotation orbit with probability at least 1−η for 0<η<1/2. This counts measurement work. Enumerating all candidate count vectors may be costly.

Use **unnormalized** Fourier coefficients for decoding. All moment values are algebraic integers. Any distinct such values differ by at least one in magnitude in some conjugate, because the product of all conjugate differences is a nonzero integer. First estimate all conjugates of the pair and S-THREE-012 moments to error below 1/8 and retain matching candidates. The norm argument makes their internal data identical. Thus support and each layer are known up to its own shift.

For each pair of overlapping layers use the mixed comparison in S-THREE-011. With g their gcd, fix any surviving base candidate. The unknown product at the base frequency is its value P times a gth root. At conjugate u the product is σ_u(P) times that root raised to u. If any conjugate has magnitude ≥g it alone separates every possibility by at least g·2sin(π/g)≥4. Otherwise, for each nontrivial relative root, conjugate discrepancies are ≤2g and their geometric mean is ≥1 by integrality. Hence at least log 2/log(4g) of them have magnitude ≥1/2. There are only g−1 different discrepancy patterns, since taking absolute values cancels the base rotation. Greedily select a conjugate covering that fraction of remaining patterns until all are covered, costing O(log²(2g)) measurements. These choices depend only on first-stage data. Error below 1/8 suffices. The total mixed count is O(τ(N)² log²(2N))=O(N), writing τ here for divisor count. Indeed τ(N)≤C N^(1/4) since e+1≤p^(e/4) for p≥16, and each smaller prime costs a bounded factor over all exponents. Pairwise compatibility now identifies one orbit.

**Measuring a moment.** For 1≤k≤N/2 choose a uniform angle α and a fresh offset of density 1+cos(2πδ−α) per trial. The expectation of s exp(−iα) conditional on U (here s is the sign) is (2/π²)exp(2πikU) by triangle orthogonality. Divide by (2/π²)exp(iπk/N)sinc(πk/N) to estimate X_k of the rotated normalized histogram without bias. Conjugate for negative frequencies. Modulus is at most π³/4. Multiply estimates from independent trials conditional on the same shift, then multiply by D per factor. For zero sums this estimates the desired invariant with modulus ≤(Dπ³/4)^s. Bounded-variable concentration on real and imaginary parts and a union bound give the displayed budget, also conditional on the first stage for the second. Each moment setting is a randomized schedule. The construction uses ideal real offsets as in the comparator model.

## S-THREE-014 · Matching count exponent

For fixed N and D→∞ through multiples of N, constant-error recovery with exactly s trials per block requires Ω_N(D^(2s)) blocks even with feedback, matching the upper exponent. Take the table's sharp pair, remove the uniform part and clear denominators to obtain fixed integer perturbations of zero sum. For N=2 take zero versus (1,−1). Add to D/N in each bin. Positivity holds eventually. The first unequal degree remains s by homogeneity of non-DC products. Every conditional sign probability is 1/2+O_N(1/D) since the uniform histogram gives zero sign mean for all integer spans. In any fixed path product all orders below s agree after shift averaging, leaving path difference O_N(D^(−s)), uniformly over settings. Path probabilities stay bounded below at fixed s. Thus per-block relative entropy is O_N(D^(−2s)) by the chi-square bound. Conditional addition over blocks and TV²≤KL/2 give the claim for error at most 1/3. This cost distinguishes exact identifiability from information available at finite count resolution.

## S-THREE-015 · Two positive histograms with 90 counts

Take X=(29,22,8,1,8,22) and Y=(17,4,2,13,26,28). Their deviations from 15 are 14 cos t and 2 cos t−8√3 sin t at t=πj/3, equal amplitude 14. All blocks through length five agree. At length six, using span one and δ=−1/12 on every trial gives parity TV 117649/1992903750. The menu has no cyclic tensor enumeration. Independent exact enumeration in witness.py and witness.out fixes the first index to zero by translation. All 1,6,36,216,1296 entries agree at lengths one to five, all 7776 differ at six, with unnormalized sum differences ranging from −2332800 to 2332800. The same file derives parity probabilities by averaging sixth powers of conditional means. Duck 2.3.5 core 0.11.3 GEN5_RELATIVE_ENTROPY at 128 bits, key THREE_PAR6, par6.submitted.json and par6.out returned COMPLETED, CERTIFIED_RELATIVE_ENTROPY with strictly positive bounds (value.lower and value.upper), no control_outcome.

## S-THREE-016 · The total count changes the table

A sharper question asks for the worst block length **at a given total D**. Even a six-bin instrument changes regime. With D large, six bins need three trials when 3 does not divide D, four when 3 divides D but 2 does not, and six when 6 divides D.

The following upper bounds hold for every D. They are attained for all sufficiently large D at fixed N. Write a for the exponent of 2 in N, w for the number of distinct odd primes in N, and u for how many of those divide D. Let B=u+floor((w−u)/2). Apply the first applicable rule.

1. N=2 gives length two.
2. For odd N≥3 use four if some prime p divides both N and D and N/p has at least two distinct prime divisors. Otherwise use three.
3. For even N≥4 use six if D is even and either 3 divides both N and D or B≥2.
4. Otherwise use five if D is even, B≥1 and either a≥2 or w exceeds the minimum size of a costly set (one when u>0, two otherwise).
5. Otherwise use four if w≥2, or u≥1, or both D even and a≥2. Use three in the remaining cases.

Here a costly set means a set of odd prime divisors containing at least two members or one dividing D. B is the maximum number of disjoint costly sets. The distinction comes from the cost of expressing a common frequency using available layers.

**Mandatory layers.** If a prime power p^j dividing N is absent, its cyclotomic polynomial divides the integer count polynomial and evaluates to p at one. Thus at most v_p(D) powers of p can be absent. In particular every power is present when p does not divide D.

**Triples.** For odd N the only obstruction after S-THREE-012 is gluing incomparable overlapping orders. If a shared prime p divides D, incomparability requires two distinct primes dividing N/p. Otherwise the needed pure power p^j at the minimum valuation is present. Express its generator by two units in each odd layer and compare with the singleton pure layer, using triples separately. Nested pairs already use triples.

For even N in the three-trial cases, every odd primary power is present and there is at most one odd prime. If D is odd, all primary powers are present. Pure powers of two have compatible shifts by induction starting at order two. For order 2^j with j≥2 any two units sum to a lower frequency, already aligned (including zero). The products of any two ratios after alignment equal one, hence a constant ±1 absorbed by the remaining lift of the shift. Each mixed order splits into one pure frequency of each prime, hence triples suffice. If D is even and a=1, align all odd frequencies first. Any two supported even-order frequencies add to an odd-order frequency or zero. Their ratios consequently have a single common sign, absorbed by a shift N/2.

**Four-term internal relations.** Only orders d divisible by six need attention by S-THREE-012. Outside the six-trial cases, at least one of 2,3 does not divide D. If 2 does not, the pure 2-part of d is supported. Choose in d-coordinates a pure 2-primary generator t. Then t−2 is a unit. Comparing 1+1+(t−2)=t gives z²σ_(t−2)(z) a root of unity since the pure layer is already a character. The dominant exponent argument gives a root for z.

If 3 does not divide D, all pure 3-powers are available. For h divisible by 6 the unit derivatives D_h of S-THREE-011 are constant by four-term relations. They form a character on multiples of 6 by the same three-point argument. Remove an extending character. On the two unit classes modulo six the residual constants are η and η⁻¹. Choose a pure 3-primary generator t in d-coordinates with t≡2 modulo 3. For 1 and 1−t the ratio of their residual phases equals η², also the residual pure-layer character at t by a triple. At 3t that character is trivial because 3t is a multiple of six expressible as a difference of two units in the same class (or zero), and the lower pure layer is aligned with the top pure layer. Hence η⁶=1 and the two constants form a character. This settles internal relations for all four- and five-trial cases.

**Gluing in four or five trials.** Odd-primary components of any two shifts agree by comparing a pure common generator expressed with two units on each side, even if that generator is unobserved. For D odd the pure 2-primary layer is present, so at most three units versus one suffice for the 2-part. Now suppose D even.

For even orders with the same 2-adic valuation choose a common target generating their intersection, i.e. primitive on every common prime at the lesser valuation. For each side take its excess set of odd primes where its valuation exceeds the other's. If empty, the target itself is a unit in that layer. If a single excess prime p does not divide D, use a unit plus a pure p-power frequency. To do so, insert an arbitrary primitive p-component into the unit and subtract the difference, available by mandatory support. Its shift is already compatible on that component by the odd-primary comparison. Otherwise three units suffice by parity. Thus the costs are 1,2,3 respectively. Comparing the two expressions tests their 2-components because all odd components already agree. The two excess sets are disjoint. Total six requires two disjoint costly sets, total five or more requires a costly set and another prime unless already in the six case.

For unequal 2-adic valuations, the higher side costs two units by parity. The lower side costs at most three and only needs three when a costly set exists, by expressing just the common pure 2-primary generator. Unequal positive valuations require a≥2. This yields the stated upper bounds.

## S-THREE-017 · Sharpness at prescribed totals

**Integer construction.** With one chosen missing power p^j for each prime in a set of divisors of D, all other pure layers can be made present with no mixed ones. For p^A exactly dividing N use a vector of period p^A given by coefficients of Φ_(p^j) if that power is omitted, or by the constant polynomial 1 otherwise. Its total after repetition is (N/p^A) times p or 1 respectively. The gcd of these totals over the primes of N is the product of the omitted primes. Integer linear combinations therefore achieve the required D. Choose one combination for each residue modulo N (adjust by a uniform integer), then add the uniform background for larger D. To activate a desired layer add a zero-sum integer vector supported spectrally just on it, obtained by clearing denominators of the inverse transform of unit amplitudes there. Choose fixed noncancelling multiples. This gives positivity for all large D and bounded deviations from D/N throughout. The same construction works with no omissions.

**Degrees two and three.** A nonuniform pair versus uniform is unnecessary because any two different orbits of the same total agree after a single draw. For N≥3 reflection preserves all pairs. Use distinct counts, with bounded deviations from D/N, to prevent a reflected histogram from being a rotation. Such vectors exist in every residue by spacing the first N−1 deviations far apart and choosing the last to fix the sum.

**Odd degree four.** Omit order p. If p² divides N and another prime q occurs, add order pq, shifting only that layer by q bins in the second histogram. Its p-component conflicts with the supported p² layer. If p² does not divide N use orders pq,pr with q,r distinct other primes, again shifting just pq by q. No triple detects the change. A singleton pq cannot be matched by two pure frequencies without order p. Including pr would also require removing the r-component and the q-component. Two pq terms can be matched by a pure term only with p-component zero, or by the absent order p. Products internal to the shifted layer are unchanged.

**Even degree four.** For w≥2 add order 2pq with all pure layers present and reverse its sign. No singleton there can be matched by two pure terms, and three terms there have odd 2-component. For u≥1 instead omit order p for a shared odd prime p, add order 2p and reverse its sign. Matching a singleton now requires both a pure 2 and a pure p frequency, the latter absent. Neither reversal is a global shift because order two is fixed.

For D even and a≥2 omit 2^(a−1) and retain all other pure layers. To the base integer vector apply twice the identity minus a shift by N/4, versus twice the identity minus a shift by −N/4. Each operation preserves total and bounded deviations. The ratio differs from one only on order 2^a, where it is (2+i)/(2−i) or its reciprocal by the unit class modulo four. This is not a fourth root and hence not a root of unity in the Gaussian field. A triple with a single top term cannot cancel its top 2-component. Two top terms in a zero triple must be opposite modulo four by the missing layer, so their changes cancel.

**Five.** For a costly set choose a minimal one, either a shared prime p (omit order p), or two odd primes. Write m for its squarefree product. Omit order two, add order 2m and reverse its sign. If a≥2, order four is present. Otherwise add order 2q with q outside the chosen set and keep it fixed. A detecting product needs an odd number of 2m terms. To cancel their odd-prime components takes at least three terms counting these terms and the pure odd corrections. With a singleton, two distinct odd components or the missing p force at least two corrections. Independently its parity requires two more terms, since order two is absent and a single 2q would leave q unmatched. A global shift is excluded by the fixed order four or 2q.

**Six by disjoint sets.** Choose two disjoint minimal costly sets of products m,n. Omit the top 2-power 2^a and each singleton costly prime order. Add orders 2^a m, 2^a n and reverse the sign on only the first. A detecting product must have odd multiplicity on each by the top 2-component. Each requires at least three terms including pure corrections as before. Their inconsistent shifts modulo 2^a exclude rotation.

**Six by 2 and 3.** Omit the highest powers 2^a,3^b and add just the mixed order 2^a 3^b. Give the mixed layer amplitudes one versus conjugates of (1+4i√3)/7 according to the unit class modulo three, scaling both by the same integer to clear inverse denominators. This phase is not a sixth root. The top 2-component forces an even number of mixed terms in a zero sum. Their signed class sum modulo three must vanish by the top 3-component. Below six these two constraints force equal class counts. Thus all shorter products agree and the two profiles are not rotations.

Together the bounds give the first applicable rule exactly for large D. The proof also shows why simply reusing the six-bin witness inside a larger group can fail. Extra primary layers can make its phase visible sooner. Omitting the top powers in the last construction prevents those extra observations.

## S-THREE-018 · Sharp statistical exponent in every residue class

For fixed N let s(D) be the first applicable length of S-THREE-016. Exact recovery up to rotation at error ≤1/3 with this many trials per independent block has minimax cost

    Θ_N(D^(2s(D))) blocks, as D→∞.

Use the finite collection of all zero-sum products to this degree and all conjugates, with the estimation and rounding of S-THREE-013. Constants may depend on N. Conversely every sharp construction in S-THREE-017 has bounded deviations for each residue modulo N. Hence the path and entropy argument of S-THREE-014 applies without the earlier divisibility restriction. S-THREE-023–024 give the uniform onset thresholds.

## S-THREE-019 · Exact onset at six bins

For N=6, including small positive totals and allowing empty bins, the minimum trials per block are as follows, in priority order.

* D=1 needs no data (one orbit) and D=2 needs two trials (the pair gives the separation).
* Multiples of six starting at 18 need six.
* Other multiples of three starting at 9 need four.
* All remaining D≥3 need three.

Reflection of counts (D−1,1,0,0,0,0) shows the three-trial lower bound for D≥3. If order three is present, the internal proof for triples works even without order two because after aligning the order-three layer every pair of even-order frequencies sums into the aligned subgroup. Hence only absence of order three matters. This forces opposite sums equal L=D/3 by the vanishing of the three-point Fourier coefficient. The even counts (A,B,C) determine the opposite counts L−(A,B,C). Cyclic shifts act by cyclic permutation and simultaneous complement. Only odd indices remain off DC, so triples contain no more information than pairs. Pairs give |2(A+B+C)−3L| and the energy by Parseval, hence after choosing the complement to fix the sum, also the sum of squares.

For L=1 or 2, sum and squared sum determine the multiset by counting each value. A distinction between the two cyclic orderings requires three distinct values, and (0,1,2) at L=2 is identified with its reversal by complementation. For every L≥3, (0,1,2) and its reversal instead give a genuine obstruction since their complement has different sum. Four suffice whenever order two is present, by S-THREE-016's internal relation with the pure 2 component.

If order two is also absent then L=2b and the even deviations from b sum to zero. For b≤2 the possible sorted triples up to negation are (0,0,0), (−1,0,1), (−2,0,2), (−2,1,1) within the bound. Their squared sums are distinct and inversion or cyclic permutation handles order. For b≥3 take (−3,1,2) and its reversal. The two orientations are inequivalent. With only ±1 as nonzero frequencies off DC, every product through five depends just on the magnitude. Six suffice by S-THREE-011.

**Finite independent check.** six_check.py enumerates all integer compositions at N=6 for D=1 through 24, canonicalizing rotations and comparing symmetric translation sums directly, without a Fourier support assumption. six_check.out lists total orbits and the number remaining in nonsingleton classes after each degree starting at two. At D=18 there are 5620 orbits, 5495 unresolved after pairs, 34 after triples and precisely two after both four and five. They are (0,1,4,6,5,2) and (0,2,5,6,4,1). Six resolves them.

## S-THREE-020 · A uniform onset bound

The thresholds in S-THREE-016 are exact for **every D≥12N**, with strictly positive examples. This sharpens the unspecified onset in S-THREE-017–018. Here are implementation details that avoid any growing coefficient bound.

For each obstruction mark only the primes used in that construction (at most five, comprising 2 and two disjoint pairs of odd primes). Use the full primary factors for marked primes. Bundle all unmarked factors into one more CRT coordinate, omitting it when trivial. A row on that coordinate has zero frequency projection on all marked components, so its extra modes cannot shorten a distinguishing word. Work with sums of rows lifted from these at most six pairwise coprime factors.

For each factor q choose a row total m_q between 0 and q−1 solving

    (N/q)m_q ≡ D mod q.

If power p^j in q=p^A is to be absent, p divides m_q. Use a binary row with m_q ones, choosing whole disjoint packets of size p differing by p^(j−1) within each interval of size p^j. Each packet vanishes on the omitted order by geometric summation. Other rows need only have the specified number of ones. The sum of lifted rows has total D modulo N. Adjust uniformly to D. The deviation from D/N is strictly below six in absolute value.

For a required pure power p^j, a repeated period-p^j pulse δ₀−δ_(p^(j−1)) has exactly that nonconstant order layer, mean zero and sup norm one. Either sign can be chosen to avoid cancelling the required layer (at most one sign cancels). Products of such pulses on distinct prime coordinates give exactly the mixed orders with the same bound. Translations and sign flips preserve the bound.

Here is the amplitude accounting for S-THREE-017. Odd degree four requires at most two added layers (one pure and one mixed, or two mixed). Even degree four from a mixed sign needs the mixed pulse and the order-two anchor. For the sign to be inconsistent with a global shift when odd components are unanchored, note that −1 on the entire layer forces the shift to equal half its order modulo that order by evaluating the unit 1. This conflicts with order two. The pure 2-power degree-four construction activates the top layer with one pulse and applies the two filters 2I−shift(±N/4). Only the 2-primary row changes, with deviation below two before filtering and below six after it. In that case only prime 2 needs marking, so total deviation is below seven. The five-term example needs one mixed pulse and one anchor, and the disjoint six-term example two mixed pulses.

For the remaining six-term example on 2^a 3^b, take one mixed pulse and apply 2I−shift(±3^(b−1)) on its 3-primary coordinate alone, keeping the base untouched. The two multipliers are conjugates 2−ω and 2−ω² with ω a primitive cube root. They have squared modulus seven. Their ratio has real part 11/14, so is not a sixth root. It depends only on the two unit classes modulo three, just as required in S-THREE-017. This costs at most three in deviation. Finally for the triple lower bound use a binary remainder row plus uniform adjustment and add (4,2,−6,0,…) versus reflecting the entire result. The two unique largest entries at adjacent positions preclude rotation equivalence to its reflection for N≥3. For N=2 a pair of different orbits is immediate. All deviations are strictly below twelve. Thus no prime count or size restriction enters the sufficient bound.

## S-THREE-021 · Linear measurement budget at the shorter lengths

The O(N D^(2s) log(N/η)) upper bound of S-THREE-013 holds with **s=s(D)** of S-THREE-016, including when only three or four trials are needed. The following compression details matter because measuring every four-term derivative would cost more settings.

Use pairs to learn support first. In degree three, odd layers use the Galois triple. For pure 2-powers with all lower ones present, compare 1+1 with 2 in layer coordinates and use all its conjugates. After aligning lower layers the ratio at unit 1 squares to one and hence all conjugates are the same sign. For a mixed layer with both primary components present compare one generator to its two pure components, again with conjugates. If only the odd component is compulsory and the even part is exactly two, use 1+1=2 as above with odd-order output. This gives one sign after odd alignment. These assertions require compatible primary alignments. Enforce these first by comparing each pair of supported powers of the same prime, using the larger layer twice against one smaller generator. Both layers already have their own shifts, so the greedy compression below applies within this preliminary stage.

In degree four or five the only additional internal issue is d divisible by six. With pure 2-component present use the dominant relation of S-THREE-016 with its conjugates. Otherwise all 3-powers are present. Write d=3^b l with 3∤l. Align the pure 3-powers using triples. In CRT frequency coordinates compare (1,1) and (2,1) by their pure 3-primary difference, and use every conjugate. Multiplication by two cycles all units modulo 3^b since its order modulo three is two and (1+3)^(3^j)−1 has 3-adic valuation j+1 by binomial induction. Thus the ratio on (x,y) is independent of the unit x after alignment. Compare

    (1,1)+(1,1)+(−1,1)=(1,3),

where the last coordinate is taken modulo l. This is a four-term comparison on the layer. The common residual z at y=1 now satisfies z³=σ(z), where σ fixes the 3-part and multiplies l-coordinates by three. It is Galois conjugation after the alignment, which itself is a character. Iteration gives a root of unity. Since z is fixed by every automorphism on the 3-component it belongs to the lth cyclotomic field (equivalently use the CRT decomposition of the automorphism group). As l is even, it is an lth root, yielding the desired shift. This uses only a bounded number of conjugate families per layer.

Finally impose the gluing comparisons in S-THREE-016. For odd-primary compatibility, compare the two unit sums at each common prime component separately or via available pure anchors. For the three-trial nested odd case compare against the smaller generator directly. For signs in the even three-trial case with a=1 compare two even-order generators by their odd-order sum (DC allowed). The other comparisons are exactly those in S-THREE-016. This takes O(τ(N)² log(2N)) base comparisons, because a pair shares at most log₂ N primes. After internal characterization, the value of any product differs between candidates only by an Nth root, even if more than two layers occur. Apply S-THREE-013's greedy conjugate selection with N replacing g, costing O(log²(2N)) per base comparison. The total is O(N) by the same divisor estimate. Use independent samples for support, primary internals, primary gluing, other internals and final gluing. A constant number of stages suffices.

## S-THREE-022 · An exact onset governed by two coin denominations

The order N in S-THREE-020 is necessary. Take N=2pq with distinct odd primes p,q and D coprime to N. Four observations are necessary exactly when

    D=pq+2(qr+ps),    r,s≥1 integers,    max(r,s)≥2.

Otherwise triples suffice. For D≥3 the latter length is also necessary. This gives arbitrarily large totals just short of 3N/2 for which the large-count table has not yet set in.

**Necessity.** Use CRT coordinates of sizes 2,p,q. All pure layers are present. Align them by triples. All two-prime layers agree since each generator splits into two pure components. If any such layer occurs, the three-prime layer is likewise determined by adding the remaining pure component. Thus ambiguity requires support only at DC, the three pure layers and order 2pq. On the latter any change in just one of the p,q unit coordinates is a pure supported difference, forcing a constant ratio by triples. This ratio is ±1 by inversion, hence −1 for distinct alternatives.

For j modulo p and k modulo q write F_jk for the sum of the two opposite counts, and write their differences in the two candidates as c+h_jk and c−h_jk. Absence of order pq means F is an additive row-plus-column array. The pure 2-component is c, and h has all row and column sums zero by absence of orders 2p,2q. Since the two differences have the same parity, c and h are integers. The sum pq c is odd, and F_jk≥|c|+|h_jk|. Thus F−1 is nonnegative additive integral, say a_j+b_k with both nonnegative integers by subtracting a minimum row. Its entries agree with h modulo two. Summing along rows and columns and using odd p,q shows all a_j have the same parity and all b_k that same parity. Hence F−1=2(A_j+B_k) with nonnegative integer A,B (move a common odd remainder into one of the arrays). Set r=ΣA,s=ΣB. Coprimality forces both positive. If both are one, h is supported on the union of one row and one column, forcing h=0 by its zero sums.

**Sufficiency.** Use c=1 and the stated F. If r≥2 spread A over at least two rows, or if s≥2 spread B over at least two columns. A two-by-two square then has room for the alternating matrix with entries ±2, extended by zero elsewhere. Use this as h and set the two opposite counts to (F±(1+h))/2, then replace h by −h for the second candidate. Nonnegativity, parity and totals hold. The support conditions above hold by construction. No zero triple can involve an odd number of order-2pq factors, and all pure layers anchor the orientation, so this gives distinct orbits agreeing through triples.

In particular D=3pq−2p−2q is coprime to 2pq but misses the representation because qr+ps=pq−p−q would force r≥p−1 and s≥q−1 by reduction modulo p,q. As both primes grow, D/N→3/2. The obstruction is an integer occupancy constraint on the same alternating square that transfers one unit between two rows and columns.

## S-THREE-023 · Sharp universal onset constant three

For nonnegative integer counts the table of S-THREE-016 is exact whenever **D≥3N**. No smaller universal multiplier works, even asymptotically. S-THREE-024 handles strictly positive counts. The mechanism behind the factor three is a four-denomination integer sum.

**Lower obstruction.** Take N=2M with M the product of four distinct odd primes, D even coprime to M. Suppose two distinct orbits agree through five. The odd-order layers can all be aligned by S-THREE-011. Every even layer then differs by just a sign because it is a character on the layer and its odd components have already been aligned (two-unit comparisons). There must be two even layers with different signs or a single shift by N/2 would settle every sign.

Index each even layer by the subset of the four odd primes in its order. For two different signs both set differences must have size at least two, or the equal-valuation comparison of S-THREE-016 costs at most five. Thus the sets are complementary pairs. Every additional even layer would have to be the complement of one of them, so there are exactly two. Every odd layer must be pure. An odd layer containing at least two primes would give a zero sum using one generator from each even layer, one from that odd layer and at most two pure corrections. Indeed choose opposite residues in each covered prime and cancel the remaining prime components separately. This would detect the sign difference in at most five trials.

Write opposite counts as F±(H+K) for the first candidate, F±(−H+K) for the other after interchanging labels if needed. F is a sum of one-coordinate functions. H and K are functions on their respective pairs with zero row and column sums. The arrays 2F,2H,2K are integral by taking sums and differences of counts, and 2F≡2H+2K modulo two. Sum over the three other coordinates for any fixed prime coordinate. The right side sums to zero. Decompose 2F into a constant plus four nonnegative integer single-coordinate arrays by subtracting its minimum and taking differences along axes. Since each summation multiplicity is odd, each single-coordinate difference is even. The constant is even too by summing the parity identity. Consequently F is integral additive and nonnegative, so

    D/2 = Σ_p (M/p) r_p,   r_p nonnegative integers,

absorbing a constant into one term. Now take D/2=3M−Σ_p M/p. This is coprime to M but reduction modulo each p requires r_p≡−1 mod p. The minimum possible sum would be 4M−Σ_p M/p. Thus five trials suffice for this D even though the table gives six. Letting all four primes grow gives D/N→3 from below.

**Upper construction.** A witness on a divisor n of N embeds with the same total by putting counts at multiples of N/n and zero elsewhere. Equal orbit moments persist by reducing frequencies modulo n. A shift relating the new vectors must preserve their supporting subgroup coset, so distinct orbits persist. Hence choose only the factors needed below and use D/n≥3.

* Lengths two and three use the elementary witnesses of S-THREE-019. For odd length-four obstructions take n=pqr or p²q as in S-THREE-017 with p dividing D. In the first case write D/p=qA+rB with positive A,B. On CRT coordinates (i,j,k) of size (p,q,r), take an array on (i,k) with row sum A concentrated at k=0 except k=1 for i=0, plus one on (i,j) of row sum B concentrated similarly. Each mixed layer occurs and the pure p layer vanishes. Shift only one array in i by one. For n=p²q write D/p=qA+pB. Take an array on the p² coordinate having sum A over the p lifts of every residue modulo p, concentrated on its first lift, plus the same (i,j) construction with i modulo p and row sum B. Order p² occurs, and shift only the mixed array. The triple checks are S-THREE-017's. Positive representations exist in both cases. To see this, choose A from 1 through the other coefficient to solve the congruence and use D/p≥3 times the product of the two coefficients.
* For even length four when an odd p divides both totals and bin count use n=2p. In CRT coordinates choose opposite sums L=D/p and on one side take (0,1,2,0,…) versus its reflection. The complement cannot give this reflection since L≥6, and the unique entries 1 and 2 exclude a rotational reflection. Only odd frequencies occur off DC, so pairs and triples agree. For D even and 4 dividing N one may instead use n=4 with (L,L−1,0,1) and its reflection, L=D/2. The opposite sums are equal, and the two nonzero unequal absolute components of the order-four coefficient exclude equivalence. If two odd primes remain with D odd and coprime to them use S-THREE-022 on n=2pq. The required representation follows by choosing r between 1 and p inclusive and solving for s, since (D−pq)/2≥5pq/2.
* For length six with 6 dividing both N and D take n=6 and D≥18 as in S-THREE-019.

The remaining constructions use signed corrections to a nonnegative background. First take n=2mn' with disjoint odd squarefree groups of sizes m,n'. For six choose two disjoint minimal costly sets. For five with an extra odd prime choose a minimal costly set and a remaining mandatory prime. For four with D even and two mandatory primes choose two single mandatory primes. The latter case needs only be used when no other four-trial construction applies. In the five case a remaining prime is mandatory since a second shared prime would already give six. Each group is thus a shared singleton, a pair of mandatory primes, or a mandatory singleton.

Let M=mn'. For each mandatory prime p choose 1≤r_p<p with (M/p)r_p≡D/2 mod p. The background is

    F=L+Σ_p A_p,   Σ A_p=r_p,   L=D/(2M)−Σ_p r_p/p,

where the sums of arrays denote their one-coordinate totals. L is integral by CRT since every shared prime divides D/2. Use counts F±(H+K) and F±(−H+K) on opposite sides. A singleton correction is a difference of two point masses. A pair correction is a two-by-two alternating square of unit magnitude. They require room one on their supports. For a mandatory singleton with r_p≥2 place ones on two distinct sites. For a pair with either r_p≥2 do the same on that axis, covering two rows or columns. Distribute unused mass arbitrarily. Otherwise reserve one unit from L for that group, also for each shared singleton. These reservations always fit. A group needing no reservation contributes strictly less than two to Σr_p/p. A group needing a reservation contributes at most 2/3. Since L is integral and D/(2M)≥3, zero, one or two reservations respectively leave L≥0, L≥1 or L≥2. These profiles have only mandatory pure odd layers and the two even layers from the corrections. Pure components in the chosen mandatory primes occur because r_p is nonzero modulo p. An odd use of either correction in a zero sum costs at least three factors including its own pure corrections for a costly group, or two for a mandatory singleton. Both corrections must occur oddly to distinguish. This gives exactly the requested lower bounds, and no global shift reverses only one sign because the two orders share the same 2-component.

Finally for length five with 4 dividing N use n=4m for one minimal costly group. Let μ=D/(4m). For mandatory primes in m choose 1≤r_p<p solving (2m/p)r_p≡D/2 mod p. Put F=L+Σ A_p with L=μ−Σr_p/p a half-integer by CRT, L>1. Use the four rows

    F+g_i+(−1)^i H,    i=0,1,2,3,

and the version with H reversed. Take g=(1,0,−1,0) if L is integral and (1/2,1/2,−1/2,−1/2) otherwise. This makes every count integral and leaves the order-four anchor with no pure order two. Cover H as above. If a reservation is needed then L≥3−2/3, sufficient even after g. An odd use of H costs at least three within the odd group and requires two order-four factors to cancel parity. This completes the universal bound.

## S-THREE-024 · Strict positivity costs exactly one more N

Positive counts of total D are in bijection with nonnegative counts of total D−N by subtracting one from every bin. When D>N this preserves every equality of orbit data at every degree (all non-DC coefficients scale by a common positive constant), and the divisibility table is unchanged. Therefore **4N** is the sharp universal positive onset, by translating both sides of S-THREE-023. This supersedes the 12N sufficient estimate in S-THREE-020. It also explains why S-THREE-015's positive example can be reduced to much smaller totals. At six bins the first positive length-six example has D=24 by adding one to the exceptional pair at D=18.

## S-THREE-025 · Exact occupancy test for the four-prime obstruction

Retain N=2M, M the product of four distinct odd primes, D even coprime to M. For each p let 1≤r_p<p solve (M/p)r_p≡D/2 modulo p. Put

    L=D/(2M)−Σ r_p/p,    t=number of r_p≥2.

Six trials are necessary exactly when L≥max(0,2−t). If so, pair the primes to put the t available two-row allocations in distinct groups as far as possible, and use the construction of S-THREE-023.

Conversely its lower-obstruction proof forces F integral additive and H,K on independent pairs. They are integral too because H+K and H−K are integral, so H and K each have constant fractional part, zero because the row sums vanish and lengths are odd. Write F=L' plus four nonnegative arrays each of minimum zero, L'≥0. The array sums have the form r_p+n_p p with n_p≥0 and L=L'+Σ n_p. Within each pair take the largest value of the absolute correction minus its two arrays. This maximum is nonnegative by evaluating at their simultaneous minima. The maxima for the two pairs must sum to at most L' since F≥|H|+|K| and the coordinates are independent. A pair whose two array sums both equal one has maximum at least one. Otherwise its zero-row, zero-column correction would be supported on a single row and column and vanish. At most t+Σn_p pairs can avoid this requirement. This gives the claimed inequality.

For the specific gap D=2(3M−ΣM/p) the actual minimum is five. Six is excluded above, and deleting one prime from M gives a three-prime divisor n of N after including the factor two. Since D≥3n, S-THREE-023 on that divisor supplies a five-trial lower bound by embedding. Adding two to D need not preserve any of these residue conditions.

## S-THREE-026 · Exact exponential loss below the transition

Return to the real half-click model of S-THREE-001. The uniform bounds in S-THREE-006 can be sharpened to a leading constant throughout the rare-signal regime. For N→∞, m≥N and mρ²/N²→0 put r=4ρ/π² and

    I = sup_{t≥0} [Nt−(m/2) log(1+r² sinh² t)].

Then −log D_m = I+O(log(2+I)). In particular a **nonadaptive schedule** with a suitable final statistic is optimal on the exponential scale. This agrees with the first-visible result in exponent and coexists with the strict feedback gap at the transition.

**Upper bound.** In the ellipse bound of S-THREE-006 retain the logarithm and use r_max=ρ max|A|. At span one all response magnitudes equal 4/π²+O(1/N) uniformly, by replacing the bin phase by exp(2πiu) inside the integral. Other spans cannot exceed the maximum by S-THREE-002. Replacing r by r_max or any span-one magnitude times ρ changes the optimized exponent by O(1). At an interior optimum,

    p=N/m=r² sinh t cosh t/(1+r² sinh² t),
    α=r² sinh² t/(1+r² sinh² t),
    p²=α²+r²α(1−α),    0<α≤p.

The right side increases strictly from zero to one in α. Thus the derivative of I with respect to log r is −mα, bounded by N in magnitude. When m=N the supremum is approached at infinity and I=N log(2/r), same derivative bound. Also I≥cH by the choice in S-THREE-006 and H→∞. The geometric tail denominator at the optimum tends to one. This gives −log D_m≥I−O(1).

**Lower bound.** For m>N use a span-one setting whose conditional mean is R sin x, with x=ψ+β, R=ρ|A| and β chosen below. Such directions are available continuously by S-THREE-002. Use the optimum t,α above for R replacing r and set tan γ=R sinh t, 0<γ<π/2. The modulus-one statistic exp(iγΣs_j) has conditional mean

    f(x)=(cos γ+i R sin γ sin x)^m.

Its Fourier coefficient at N, shifted to x−it, equals exp(−I_R) times

    (1/2π) ∫ [1−α+α cos x+i p sin x]^m exp(−iNx) dx,

integrated over a full circle. The saddle is exactly centered because mp=N. Let v=m(α−p²)=m(1−R²)α(1−α).

**Extracting coefficients.** For either construction below choose strengths R independent of β. This is possible with R=r(1+O(1/N)) by mixing neighboring span-one directions at the same radius, whose convex polygon contains the circle at that radius times cos(π/N). Discard the mixing choices. For any statistic of modulus at most one independent of β given the returned signs, its conditional mean is a fixed function f(x). Averaging the difference of the two experiments against exp(−iNβ) gives twice the Nth Fourier coefficient by orthogonality. Hence the largest TV over β is at least its magnitude. A fixed realization of the prechosen settings can do at least as well by convexity. This extraction avoids cancellations between the two frequency signs.

**When mR²/N stays bounded.** Then α is comparable to p because p²=α²+R²α(1−α) and R²=O(p). Also 1−α is comparable to 1−p. If v→∞ the integral including the prefactor above is asymptotic to 1/√(2πv). In fact the squared modulus of the bracket is

    1−2α(1−α)(1−cos x)+(p²−α²)sin² x
    ≤1−2(1−R²)α(1−α)(1−cos x).

Near zero the centered log bracket is −(v/m)x²/2+O((v/m)|x|³). For α≤1/2 the first three derivatives are O(α) since p=O(α). For α>1/2 factor out exp(ix), leaving a function 1+O(1−α) with derivatives to order three of that size. Rescaling by √v and using the modulus bound gives the integral. Here v=O(N)=O(I) since H≥cN in this regime.

Otherwise pass to a subsequence with m−N=l a fixed positive integer and R→R₀. The integral equals the coefficient of z^l in

    [(α+p)/2 + (1−α)z + (α−p) z²/2]^m.

Since m(1−α)→B=l/(1−R₀²/2), the polynomial converges on compact sets to exp(−B+C+Bz−Cz²), C=R₀²B/4. The coefficient at l is strictly positive. Writing c_j for the coefficients without the constant multiplier, j c_j=B c_(j−1)−2C c_(j−2) gives c_j/c_(j−1)≥B/(2j) by induction through l since B²≥8C(l−1). The case m=N follows directly from S-THREE-002–004 or the coefficient of sin^N x.

**Why the same integral needs care for long blocks.** The cubic phase before raising to the mth power can be order p rather than order α. For p/R²→0 the earlier Gaussian argument could require N/v^(3/2) small, which does not follow from I→∞. Use a different statistic in this regime.

**When mR²/N→∞.** Use the optimizing t for all m, so t∼N/(mR²)→0, I_R∼mR²t²/2→∞. Use l=ceil(1/(R²t)) independent cosine signs of mean R cos x as a gate and n=m−l sine signs of mean R sin x for estimation. Here l/m→0, lR²→∞ and lR²t²→0. Set

    W_s(x)=(1+sR sin(x−it))/2,   E(x)=|W_+|+|W_−|,
    u(x)=(|W_+|−|W_−|)/E(x)=R cosh t sin x/E(x)²,
    E₀=√(1+R² sinh² t).

Write Q_x for the product law on the n sine signs with probabilities |W_s|/E. It has mean sign u(x). The ellipse identity gives

    E²−1 = R² sinh² t cos² x /(1−R² cosh² t sin² x/E²).

Since R<1/2 eventually, E₀²−E² is between constant multiples of R²t² sin² x. Thus (E/E₀)^n≤exp(−c I_R sin² x), with matching reverse bound for a larger constant. Near zero u'≥cR in a fixed neighborhood. Use the clipped inverse on this neighborhood applied to the empirical sine mean to obtain X. Under Q_x and |x|≤B/√I_R (B fixed), X−x=O_P(1/(√m R)) uniformly.

For sine signs s_i let

    Φ(y)=Σ arg W_(s_i)(y)−Ny.

Use the statistic exp(−iΦ(X)) times the indicator of positive cosine majority. To justify the phase correction, write w_s(y)=d arg W_s(y)/dy. In a fixed small neighborhood,

    |w_+(y)−w_−(y)|≤C R t |y|,
    |Σ_s (|W_s(y)|/E(y)) w_s(y)−p|≤C R²t y².

Indeed w_s=Im[sR cos(y−it)/(1+sR sin(y−it))]. At zero both equal p. The difference is odd and the weighted average is even. Their first and second derivatives respectively are O(Rt) and O(R²t) by smoothness, vanishing at t=0 and, for the average, evenness in R. These claims concern the derivatives of the difference and average. Between x and X the empirical mean differs from u(y) by O_P(1/√m). Integrating therefore yields

    |Φ(X)−Φ(x)| = O_P((lp + mR²t/I_R + √m R t/√I_R)/(√m R)) = o_P(1).

Here lp=O(1) and the main term is O(1/√I_R). This shows that under the normalized absolute weights the phase is recovered with vanishing error without observing x.

The cosine gate at complex argument x−it has total absolute weight ≤E₀^l=1+o(1). Near zero its missed weight tends uniformly to zero by ordinary majority concentration under normalized moduli, whose mean is ≥cR. Near π its passed weight similarly tends to zero. Since signed weights sum to one, the complex gate equals 1+o(1) and o(1) respectively there. Shift the Fourier integral as before (the statistic is a fixed function of signs so its mean is a trigonometric polynomial). After extracting exp(−I_R) the integrand is

    E₀^(−l) (E/E₀)^n · complex gate · E_(Q_x) exp(i[Φ(x)−Φ(X)]).

Its real part integrates to at least c/√I_R. To see this, use |x|≤B/√I_R for a positive Gaussian-sized contribution, the neighborhood of π for a negligible one, then take B large to bound both remaining tails. This completes the long-block argument.

Every sequence has subsequences in one of these regimes, including the fixed-limits used above. In fact the estimates give D_m≥c exp(−I)/√(1+I) asymptotically by contradiction along any sequence with the normalized ratio tending to zero. Together with the upper bound this yields the claimed logarithmic accuracy.

## S-THREE-027 · A sharp feedback gain before the transition

Use S-THREE-026's r,I and assume

    m r²/N²→0,     m r²/N→∞.

Let t be the optimizing tilt, so t∼N/(m r²)→0 and I∼m r²t²/2→∞. Let D_m^fix denote best nonadaptive TV. Then

    D_m^fix ∼ (4/π) exp(−I) / √(π I (1−r²)).

If additionally t² log(m r²)→0 then

    D_m ∼ (4/π) exp(−I).

In particular feedback can gain the unbounded factor √(π I (1−r²)) although it gives no increase at first visibility and no leading exponential improvement. The exact I is used inside the exponential. Replacing it by its first-order expansion there requires a separate error estimate.

### A common integral representation

Use R either the largest possible response including ρ or a common achievable strength at every angle from the inscribed polygon of S-THREE-026. In both cases R/r=1+O(N^(−2)) since the first harmonic has sinc(π/N) and the other surviving signed frequencies are ≡−1 modulo N with integrated coefficients O(|j|^(−3)) by S-THREE-002. The polygon loss is also quadratic. Hence I_R=I+o(1), by the derivative bound there. Below use the optimum t for R, changing no hypotheses. Put b=R² sinh² t and E₀=√(1+b).

For a fixed base phase x uniform on the circle, let Q_x be the sequential law obtained by replacing each conditional branch probability W_s at x−it by |W_s|/E, with E the sum of moduli on that step. Settings can depend on the past. Set

    L=∏ (E/E₀),      Φ(x)=Σ arg W_s(x)−Nx.

For any real transcript statistic T in [−1,1], its difference of means divided by two is

    2 exp(−I_R) ∫ E_(Q_x)[L T cos Φ(x)] dx/(2π) + O(exp(−I_R−2Nt)).

This follows from the two coefficients ±N by contour shift and the geometric estimate for the remaining odd multiples. Taking the supremum over T gives TV. The remainder is negligible even relative to exp(−I)/√I. Since T cannot observe x, attaining the bound with |cos Φ| needs an estimator.

### Adaptive upper bound

Write a single sign mean as μ, with derivative μ' at x. All amplitudes are ≤R<1/2. The conditional phase increment ξ=arg W_s is O(√b). With v=E_Q ξ²≤b+O(b^(3/2)), one has, uniformly,

    E_Q ξ=O(b^(3/2)),    E/E₀=1+(v−b)/2+O(b^(3/2)).

Indeed Σ W_s=1 gives both expansions by sine and cosine Taylor estimates. E≤E₀ gives the variance bound. For any fixed ε>0 let f_u(φ)=E|cos(φ+√u Z)| for Z standard normal and u≥ε. The derivatives needed below are bounded uniformly in u (constants may depend on ε). Gaussian convolution gives ∂_u f=f''/2 and f+f''≥0, since on each smooth piece the sum is zero before convolution and each corner adds a positive derivative jump. Thus

    (E/E₀) E_Q f_u(φ+ξ)
      = f_u + (v/2) f_u'' + ((v−b)/2) f_u + O_ε(b^(3/2))
      ≤ (1−b/2)f_u + (b/2)(f_u+f_u'') + O_ε(b^(3/2))
      = f_(u+b)(φ)+O_ε(b^(3/2)).

Use this inequality backwards over only the last l signs, with lb→∞, lb^(3/2)→0, possible since mb∼2I→∞ and b→0. The omitted earlier factors contract. The smoothed terminal function differs from |cos| by O(√ε), and f_(ε+lb) tends uniformly to 2/π by its Fourier series. Sending ε down to zero gives the upper bound (4/π+o(1)) exp(−I). No condition on t² log(m r²) was needed here.

### Fixed schedules

At fixed x the signs under Q_x are independent. When Σ v_i≥mb/2, their total phase modulo π approaches uniform, uniformly over such schedules and x. For each fixed nonzero Fourier index h, expansion of the conditional characteristic function of 2hξ gives a product bounded by exp(−2h²Σ v_i+O_h(mb^(3/2))) in magnitude. Approximate |cos| by a finite trigonometric polynomial. When Σ v_i<mb/2, the modulus expansions give L≤exp(−c mb). Thus the integral upper bound reduces to (2/π+o(1)) times the mean of L plus an exponentially small term.

For each fixed angle the ellipse factor increases with amplitude because the sum of distances to opposite foci is an even convex function of the radial scale. Hence all amplitudes can be bounded by R. Hölder's inequality on the circle gives

    ∫ L dx/(2π) ≤ ∫ (E(x)/E₀)^m dx/(2π)

with the sine response R sin x on the right. The ellipse formula in S-THREE-026 gives

    1−E²/E₀² = [b/(1+b)] sin² x · (1−C)/(1−C sin² x),
    C=R² cosh² t/E².

In the two neighborhoods x=0,π of size O(1/√I), C=R²+o(1). Gaussian rescaling using the global bound in S-THREE-026 gives mean asymptotic to 1/√(π I (1−R²)).

To attain this, keep the cosine pilot there, now using its majority to select the inverse branch near zero or π. At π the inverse of the tilted sine mean is decreasing. All phase estimates and derivative bounds follow by reversing the sign labels and translating by π. The cosine pilot phase can be included exactly in the statistic, or omitted. Its increments have total variance O(lb)=o(1) and total mean o(1) under Q_x for the pilot length l=ceil(1/(R²t)). Its modulus product tends uniformly to one. The other signs have total phase variance ∼mb in the contributing neighborhoods. Take T=sign cos Φ_est with the estimated sine phase including −NX. The argument errors are o_P(1) there by S-THREE-026, so the expected loss relative to |cos Φ| tends to zero uniformly there (pointwise loss is at most twice the phase error, capped at two). Thus both neighborhoods contribute with mean 2/π, giving the stated fixed constant.

### Adaptive attainment

The following strategy is a genuine real sign experiment. The tilted inverse formulas specify deterministic functions of its observed bits. Their performance is evaluated under Q_x, which is only the measure in the integral identity.

Write H₀=mR². Begin with n₀=ceil(C log H₀/R²) trials in two quadratures, split evenly. Under Q_x their mean signs divided by R are sin x and cos x up to O(t²), uniformly by the formula for u. The angle of the corresponding empirical vector has circular error below a fixed small δ with probability tending to one by bounded concentration. Take δ small enough for the local inverse in S-THREE-026 to have slope bounded by C'/R on [−2δ,2δ] in angle coordinates. Now use successively doubled batches, each taking its setting to have conditional mean R sin(x−current estimate), updating the estimate by the clipped local inverse of u applied to the batch mean. Arrange the final batch to have length comparable to m by merging a short tail with its predecessor. Neighboring lengths have bounded ratio.

While the previous error is ≤δ, the new error has conditional second moment O(1/(n_j R²)) and probability at most 2 exp(−c n_j R²) to exceed δ for a batch of length n_j. Thus with probability 1−o(1) no such failure occurs. Writing d_i for the angular displacement from tangency at step i (bounded by π), summing the conditional estimates up to failure gives

    Σ R² d_i²=O_P(log H₀),    X−x=O_P(1/√H₀),

where X is the final estimate. These bounds hold uniformly over x. The first pilot and its immediate successor can be charged their full O(log H₀) cost. The ellipse formula now gives −log L=O_P(t² log H₀)=o_P(1).

The sign of cos Φ(X) is computable by replaying the settings along the observed path at the candidate phase X. **Hold each realized setting fixed during this evaluation.** The derivative of Φ at x has conditional drift sum O_P(t log H₀) after subtracting N because the average derivative differs from p=N/m by O(R²t d_i²), by S-THREE-026 and smoothness on the whole circle. Its centered increments have conditional variance O(R² t² d_i²). Stopping when Σ R² d_i² exceeds a large multiple of log H₀ and using the second moment bound gives a centered sum O_P(t√log H₀). For completeness, the second derivative of each branch argument is O(Rt), and its Q_x mean is O(R²t) by evenness in R. Hence Φ''(x)=O_P(H₀ t+√H₀ t). Over a distance O(1/√H₀), a crude sum of absolute third derivatives O(mRt) could depend badly on small R. Instead, for each realized branch the function y↦arg W_s(y) equals s R sinh t times a shifted cosine up to sign, plus a remainder whose first three derivatives are O(R²t) by Taylor expansion in R. The lead sinusoid summed over all steps has both coefficients O_P(H₀ t+√H₀ t), since its conditional means are O(R²t) and its coefficient variances O(R²t²). Consequently the same bound holds for the supremum of |Φ''|. Taylor's formula yields

    |Φ(X)−Φ(x)|=O_P(t log H₀/√H₀ + t)=o_P(1).

Finally, condition on the past just before the last batch. On the high-probability event of a small entering error, each sign in that batch has phase second moment at least c b by the explicit W_s. The batch contains a fixed fraction of m signs with one fixed setting, so the characteristic-function argument above gives mean absolute cosine 2/π+o(1), uniformly in the entering phase. Since L→1 in probability and phase estimation loses o(1) in bounded expectation, this strategy attains (4/π+o(1)) exp(−I). The additional hypothesis t² log H₀→0 is used to control accumulated loss of modulus.

## S-THREE-028 · Accumulated cost of learning the setting

The additional small-loss condition in S-THREE-027 can be removed by computing the loss. Throughout its two displayed regimes m r²/N²→0 and m r²/N→∞, define

    b=r² sinh² t,   κ=r cosh t/(1+b),
    c=b(1−r²)/(1+b)²,   g=κ²+c,   λ=c/(2g),   H=m r².

Here t is the positive optimizer for r in S-THREE-026. Then

    D_m ∼ (4/π) exp(−I) H^(−λ).

The exponent λ is asymptotic to (1−r²)t²/2, but retaining the exact expression matters over long runs. S-THREE-027 follows when t² log H tends to zero. In the proof use the upper and lower strengths R there, replacing r throughout the definitions. This makes relative error o(1) in the displayed result. Indeed I changes by O(1/N), t changes relatively by O(1/N²) by the stationary equation at small t, and H≤N² eventually.

### The mass to optimize

Let P_i be the mean product L of S-THREE-027 through i steps under the uniform x and sequential normalized absolute weights Q, with tilt t fixed for the full experiment. For upper bounds enlarge the instrument to radius R at every direction. We may assume exactly this radius, since a smaller setting is a full-radius sign multiplied by a coin of the required mean. Reveal the original signs for an upper bound and condition on the independent coins. For d=x−a the displacement from the chosen direction a, write

    w_s(d)=|1+s R sin(d−it)|/E₀.

Thus P_i also equals the integral of ∏w over x and independent fair signs. At d=0 the first and second derivatives of log w_s are κs and −g. The ellipse identity gives the global loss

    1−E(d)/E₀ ≥ (c/2) sin² d.

We first establish sup P_m ∼ H^(−λ), keeping the leading constant one. This step concerns absolute weights.

### Upper bound on P

Let expectation with prefix weights ∏w divided by P_i be denoted by brackets. The expected negative second derivative J_i of log ∏w equals its expected squared score by periodic integration by parts. For the next direction, fixed given the prefix, put D=⟨sin²(x−a)⟩. Integrate the derivative of sin(2(x−a))/2 against the prefix weight. Cauchy gives (1−2D)²≤J_i D, so D≥1/(J_i+4). In particular

    P_(i+1)/P_i ≤ 1−c/[2(J_i+4)].

Write h=iR² and A=log(1/P_i). Under Q at each step the conditional mean negative curvature is at most g+C R² sin² d. Indeed it equals g at multiples of π, is even there and is smooth with derivatives bounded by C R² by symmetry under R→−R. Its fluctuations are bounded by C R. The change from Q to bracket expectation has relative entropy ≤A because its density is L/P_i≤1/P_i. In particular ⟨−log L⟩≤A and the expected sum of centered curvature errors is at most C√(hA). For the latter, the conditional bounded-variable exponential inequality gives log moment generating function ≤C h u² at argument u. Jensen after changing measure bounds the mean by (A+C h u²)/u, then minimize. Hence

    J_i ≤ i g + C R² A/c + C√(hA).

For h≥h₀=t^(−4) and P_i≥1/h, the relative excess of J_i+4 over ig is bounded above by

    e(h)=C[(log h)/(h t²)+√(log h/h)+1/h].

It follows that P_(i+1)≤P_i exp[−(λ/i)(1−e(h))]. Summing λ e(h)/i on this tail gives o(1) by integral comparison, and λ log h₀=o(1). Prefixes with P_i<1/h are covered as well. The inductive envelope obtained by multiplying these exponential bounds starting at one at h₀ is larger than 1/h even at the next index since λ<1/2. If H<h₀, P_m≤1 suffices. This gives P_m≤(1+o(1))H^(−λ), also through any prefix of length m−o(m).

### Lower bound on P by a recursion with fair signs

Use a two-quadrature pilot of length n=ceil(1/(t R²)), so nR²→∞, n/m→0, nb→0. Let a_n be its ordinary empirical angle. For i=n+1,…,m choose mean R sin(x−a_(i−1)) and update

    a_i=a_(i−1)+κ s_i/(ig).

This choice is made on the real instrument. For the analysis after the pilot take the signs under the fair measure. The quadratic part of their log weights telescopes exactly, giving

    Σ [κ s_i (x−a_(i−1))−g(x−a_(i−1))²/2]
     = ng(x−a_n)²/2 − mg(x−a_m)²/2 + κ²/(2g) Σ 1/i.

Use real lifts of the estimates. Write y=√(ng)(x−a_n), z=√(mg)(x−a_m) and restrict both to bounded intervals. Then x=a_m+z/√(mg) and

    y=√(n/m) z + (κ√(ng)/g) Σ s_i/i.

For bounded z the second term converges under the fair signs to a standard normal by the elementary triangular-array limit. Its variance tends to one by κ²/g→1, and the maximum coefficient tends to zero. In particular the laws converge uniformly in bounded z against equibounded equicontinuous functions of compact support, by finite approximation.

**Remainder control in these coordinates.** The error at d=x−a_(i−1) after subtracting the quadratic expression splits into an even term O(R²d⁴) and s_i times an odd term B(d) with |B(d)|≤C R|d|³, |B'(d)|≤C R d². These bounds follow by Taylor expansion, sign reflection, and smoothness for R≤1/2. For |d|≥1 the same bounds follow by enlarging C. Conditional on bounded z, d=z/√(mg)+(κ/g)Σ_{j≥i}s_j/j has moments of orders 2,4,6 bounded by constants times (iR²) to the respective negative half powers by the fair-sign exponential bound. Thus total even error has expected absolute value O(1/(nR²)). In B first remove the s_i term from d. The resulting reverse martingale differences have summed variance O(Σ R²/(iR²)³)=O((nR²)^(−2)). Restoring the term costs expected absolute error O(Σ 1/(i²R²)) by the derivative bound. All remainder estimates are uniform on bounded z. We can discard the exceptional signs where the total error exceeds o(1) in a lower bound.

**Pilot normalization.** Let G(x) be the product w on the pilot. For a large fixed K retain only pilots whose empirical two-vector of signs has length within K/√n of R. In local y-coordinates define

    B_n(y)=E_fair,pilot[1_retained G(a_n+y/√(ng))]/(2π√(ng)).

On each fixed compact set B_n is uniformly bounded and equicontinuous. To see this, each retained pilot there has empirical component means differing from R sin x and R cos x by O_K(1/√n), with constants also depending on the compact set. In the derivative of log G the discrepancy from averaging by the normalized absolute probabilities thus contributes O_K(√n R+nR²t²), since the tilted means change by O(Rt²). The averaged derivative is the derivative of the log modulus sum, O(nR²t²). After division by √(ng) the bound is constant. The same relative derivative bound survives averaging. Integrating on a slightly larger interval gives a bound on values because the total integral over one local period is ≤1. Furthermore the integral on large bounded y intervals can be made arbitrarily close to one by increasing K and the intervals. Under pilot Q the empirical errors are O_P(1/√n), and its loss factor tends uniformly to one by nb→0. This argument does not require a density limit for the pilot itself.

Now integrate the quadratic expression in z. The Jacobian relative to y and the harmonic-sum factor give

    √(n/m) exp[(κ²/(2g))Σ 1/i] ∼ (m/n)^(−λ) ∼ H^(−λ),

because λ log(nR²)→0. The remaining lower-bound integral on bounded z is

    ∫ exp(−z²/2) E_fair,future[B_n(y) exp(y²/2) χ(y)] dz

up to o(1), with any continuous compactly supported cutoff 0≤χ≤1. The remainder control applies after pilot averaging since the future displacements depend only on z and future signs. The normal limit replaces this expectation by ∫B_n(y)χ(y)dy/√(2π)+o(1). Taking arbitrarily large fixed cutoffs gives the lower bound with constant one. In particular under the normalized full weight, √(mg)(x−a_m) is tight modulo the circle because the retained bounded-z portion can account for arbitrarily close to the entire upper bound. Real lifts introduce no multiplicity because the bounded-z interval has width below a period for large m.

### From mass back to TV

For an upper bound apply the heat calculation of S-THREE-027 on the last l steps with lb→∞, lb^(3/2)→0, l/m→0. The preceding mass is at most (1+o(1))H^(−λ), giving the factor 2/π in the integral. The omitted frequency tail is negligible even on this scale, since Nt∼2I and λ log H=o(I).

For the constructed strategy, fix a large constant A₀ and use l=ceil(A₀/b). The mass ratio P_m/P_(m−l) tends to one by the matching bounds. Starting from the normalized prefix and using Q on these last steps therefore differs from the final normalized law by o(1) in TV because the extra factor is at most one and its mean tends to one. Under this continuation the expected sum of modulus losses Σ(1−E/E₀) tends to zero, since it is bounded by O(A₀) and its product of surviving factors tends to one in probability. The step expansions of S-THREE-027 then give Σ E|v−b|=o(1) on these steps. For any fixed nonzero integer j the conditional characteristic function at 2j differs from 1−2j²b by O_j(|v−b|+b^(3/2)). Iteration bounds the final absolute Fourier coefficient by exp(−2j²A₀)+o(1), including any entering phase. Send A₀ to infinity. It follows that the bracket mean of |cos Φ| tends to 2/π.

It remains to read its sign without x. Under the weighted law the phase score Φ'(x) has expected absolute value bounded by

    C[(log(1/P_m))/t + √(H t² (1+log(1/P_m)))].

Indeed the conditional drift is at most C R²t sin² d per step after subtracting p, by the signed-argument bounds in S-THREE-027. For the centered terms use the same exponential tilt estimate as for J_i, now with increment bound C R t, applying it to both signs of the sum. The drift divided by √H tends to zero since log(1/P_m)=λ log H+o(1), t√H→∞. For the centered terms the displayed crude estimate alone may lose a logarithm. The following sharper bound removes it.

By the tangent symmetry, the centered increments Y_i in the derivative have bound C R t |sin d_i|. For either sign the exponential moment under Q of

    ±ΣY_i − C' Σ R²t² sin² d_i

is ≤1 by conditioning. Jensen after the change of measure gives bracket expectation of |ΣY_i| at most C''(1+log(1/P_m)), using the loss bound. This is o(√H). For the supremum second derivative use the sinusoidal decomposition of S-THREE-027. The two centered coefficients now have expected magnitudes O(√(Ht²(1+log(1/P_m)))) by the crude estimate, which is o(H). The remaining terms are O(Ht)=o(H). Thus Φ(a_m)−Φ(x)=o_P(1) by tightness of the scaled displacement and Taylor expansion. Taking T=sign cos Φ(a_m) attains the upper constant. This completes S-THREE-028.

## S-THREE-029 · Sharp polynomial order through near-minimal blocks

For N→∞, m>N, m r²/N bounded above, put b,κ,g,c,λ as in S-THREE-028 and

    h=b/(1+b)²,   J=mh.

Then, with constants depending only on the upper bound on m r²/N,

    D_m ≍ exp(−I) (1+J)^(−λ),
    D_m^fix ≍ exp(−I) (1+J)^(−1/2).

Here J≍min(N,m−N). In particular at fixed m/N>1 and fixed ρ the feedback gain is a power of N. The near-edge case J=O(1) already follows from S-THREE-026 and its fixed-coefficient calculation. Assume J→∞. Use either common strength R as in S-THREE-028. The optimum satisfies p=N/m=√(b(R²+b))/(1+b), so R²≤C b. Relative changes O(N^(−2)) in r give relative changes O(N^(−2)) in b by implicit differentiation (the log derivative ratio is 2R²(1+b)/(2b+R²(1−b))). Thus the two choices of R are interchangeable at this precision. Write D₀=√(R²+b). We have κ²≍g≍c≍h, with constants uniform also as b→∞.

**Upper bounds.** The geometric Fourier remainder beyond the leading pair is bounded as in S-THREE-027 because the optimum t is bounded below. At a displacement d the fair-sign weights satisfy

    w_s(d)² = 1+2s κ sin d + R² sin² d/(1+b).

The loss 1−E/E₀ is at least c sin² d/2, even at a zero branch. To verify this directly set Z=E². Squaring the ellipse equation gives

    (1+b)−Z = sin² d [(R²+b)/Z−R²].

Use Z≤1+b, then 1−√(1−y)≥y/2+y²/8. This also justifies the global inequality used in S-THREE-028. Hölder on fixed angular settings as in S-THREE-027 gives O(1/√J) for the mean product. Its lower bound follows from S-THREE-026 since v=(1−R²)J there.

For adaptive schedules, apply the P_i upper argument of S-THREE-028 with h in place of R² in the error bounds. The weight w_s may vanish away from tangency. For an upper bound only, when b lies in [1/4,4] increase w_s smoothly by replacing it with √(w_s²+ε sin⁸ d). The added mean is at most √ε sin⁴ d. Choose √ε less than the minimum c²/8 on this compact parameter range. The preceding quadratic slack preserves 1−mean≥c sin² d/2. This leaves derivatives at tangency unchanged. Outside that range the weights are uniformly positive. For the modified weights the centered curvature increments are bounded by C√h and their conditional mean by g+C h sin² d. This follows from the squared weight display by sign symmetry since κ=O(√h) and R²/(1+b)=O(h), or compactness in the modified range. Thus when ih≥2 and P_i≥1/(ih), the relative error in the information bound is at most

    C[log(ih)/(ih)+√(log(ih)/(ih))+1/(ih)].

Its sum against 1/i from ih≥2 is bounded. Starting the envelope at a sufficiently large constant ih as in S-THREE-028 gives P_m≤C J^(−λ).

**A mass lower bound on a narrow set of directions.** Reserve a terminal group of l=O(1/h) signs as specified below. For the first n=ceil(K/h) signs use direction zero, with K a large fixed constant, and ignore these signs for setting updates. Start a_n=0. Repeat the fair-sign telescoping recursion of S-THREE-028 until M=m−l. Retain only histories on which every a_i stays within a fixed small interval [−δ,δ]. Their integrated mass is at least c_K J^(−λ).

Here are details to avoid any localization assumption. In the fair future coordinates take |z|=|√(Mg)(x−a_M)|≤1. With fair probability at least 1−O(1/(Kδ²)) the running estimates stay within the specified interval by the maximal second moment bound on their independent centered increments. The displacement in the initial group is then small, and averaging its signs yields a factor (E(x)/E₀)^n≥exp(−C K) by the local squared-weight formula. The Taylor remainder bounds in the telescoping proof apply with h replacing R². On the small interval the even remainder is O(h d⁴), the odd derivative remainder O(√h d²). Extend these remainders smoothly with a cutoff outside a neighborhood of radius 3δ before using the reverse martingale argument. Only estimates inside the interval are retained. The expected absolute total error is O(1/K) uniformly in |z|≤1, so a positive fraction of fair histories have error at most one and stay inside. Dropping the nonnegative initial ng x²/2 in the exponent, the Jacobian and harmonic factor give

    (Mg)^(−1/2) (M/n)^(κ²/(2g)) ≍_K J^(−λ).

This supplies the asserted lower mass without using a normalized pilot limit.

**Reading a Fourier coefficient despite the opposite saddle.** Denote the retained normalized weight on x and histories through M by W. Its density relative to uniform x and Q is at most C J^λ, so under W

    Σ sin²(x−a_(i−1))=O_P(log J/h).

Here the initial directions are zero. Let A be half the argument of the average of exp(2i a_(i−1)), taking the representative near zero. Then x is within O_P(√(log J/J)) of A modulo π by the triangle inequality. The two possible neighborhoods correspond to x near zero and near π. Their masses may differ. The lower bound above specifically put at least c_K J^(−λ) near zero. In that neighborhood let

    Φ_M(y)=Σ_{i≤M} arg W_(s_i)(y−a_(i−1)) − M p y,

using W_s(d)=(1+sR sin(d−it))/2 as in S-THREE-026. Then Φ_M(x)−Φ_M(A)→0 in W-probability there. To check, the branch argument derivative is

    (s√b sin d + D₀√b)/(1+b+2sD₀ sin d+R² sin² d).

On the small arc it equals p at the origin, its centered fluctuation is O(√h |sin d|), and its mean minus p is O(h sin² d) under normalized moduli. Second and third derivatives have centered sizes O(√h), with means respectively O(h |sin d|) and O(h). These bounds follow by expanding the denominator after division by 1+b, using sign symmetry. For uniform third derivative control on this arc, the branch argument derivative is p plus a signed multiple of sin d of size O(√h) and a remainder O(h) with its first two derivatives. The sum of signed terms has sine and cosine coefficients controlled by two centered sums with increments O(√h) and drifts O(h). Stop the probabilistic estimates if a displacement leaves the small arc. On retained paths near zero this never occurs, taking the arc radius larger than 3δ. Bounded conditional exponential estimates with the density bound C J^λ give first derivative O_P(log J) (stop also at the displayed squared-displacement bound), second derivative O_P(√(J log J)) by Cauchy for its drift, and supremum third derivative O_P(J) along the short segment. Taylor expansion gives the claim.

It remains to select the near-zero neighborhood. In the last l signs use mean R cos(x−A). We construct a bounded complex statistic on these signs whose tilted expectation divided by E₀^l, called G(y) for y=x−A, obeys

    G(0)≥c_*>0,  G(π)=0,

and G(y) exp(−ilp y) has uniformly bounded derivative near zero and π. The constants may depend on the bound on m r²/N. Write U(y)=D₀ cos y+i√b sin y.

* If b≤4 use l=ceil(K'/b) with K' large and choose tan γ=tan(π/(2l))/D₀. The statistic exp(iγΣs) has normalized tilted expectation B(y)=[(cos γ+i U(y)sin γ)/E₀]^l. At zero and π these are ±i times the same positive modulus. That modulus is bounded below since γ=O(√b) at small b and l b is bounded. Add the constant statistic i |B(0)| E₀^l to cancel B(π), rotate and scale to modulus at most one. The coefficients stay bounded. Derivatives are bounded since l D₀ sin γ and lp are bounded.
* If b>4 use l=ceil(K'b), tan γ=D₀ tan(π/(2l)). The product of signs gives B₀=(U/E₀)^l, and multiplying it by exp(iγΣs) gives B₁=[(U cos γ+i sin γ)/E₀]^l. Their ratio at zero and π is respectively ±i times the same positive modulus. Both moduli at zero are bounded away from zero, since l/D₀² and lγ² are bounded. Combine the statistics to cancel at π and reinforce at zero, rotating and scaling as before. For both powers the logarithmic derivative of the base is i+O(1/b) near either point, by U/D₀=exp(iy)+O(1/b) with its derivative. As p=1+O(1/b), demodulated derivatives are bounded. The moduli never exceed one before combination by the ellipse bound.

Multiply this terminal statistic by the retained-history indicator and exp(−iΦ_M(A)+ilp A). The Nth coefficient, after extracting exp(−I_R), integrates

    exp(i[Φ_M(x)−Φ_M(A)]) G(x−A) exp(−ilp(x−A))

against the unnormalized retained weights, since mp=N. Near zero this gives G(0)+o_P(1), near π it vanishes in probability, and all other mass is negligible relative to J^(−λ). Hence the real part is at least a positive constant times J^(−λ). The common rotation extraction in S-THREE-026 applies also to this adaptive transcript function by rotating all settings together, leaving the decoding rule on the signs unchanged. This gives the matching order.

## S-THREE-030 · Independent resets have a different learning cost

Suppose the hypothesis is fixed and B independent blocks each have m trials. Orientation resets uniformly between blocks. Allow feedback within and across blocks. In the moderate regime of S-THREE-027 (both displayed limits, with no extra small-loss assumption), set

    κ₂=2κ−r,    c₂=2b [2/(cosh t+1)−r²]/(1+b),
    g₂=κ₂²+c₂,   λ₂=c₂/(2g₂),    v=2 exp(−2I) H^(−λ₂).

If Bv→u in [0,∞], the largest TV tends to

    2 Φ_normal(√u)−1,

with Φ_normal the standard normal CDF. Thus the constant and the learning cost can be read directly from the tilted branch weights. This conclusion concerns independent resets of the same binary question. Independent short blocks with m<N remain identical by S-THREE-001.

### The local squared signal

Use r or the two approximating radii R from S-THREE-028 interchangeably in asymptotic expressions (the preceding perturbation estimate applies to the smooth squared-weight parameters too). For a path s let P(x,s) be its likelihood at real phase x and P₀(s) its uniform continuous phase average. Here P₀ is a reference law, not the first hypothesis. Let a_j(s) be the jth Fourier coefficient of P divided by P₀. Set U=2 Re a_N. The two block likelihoods relative to P₀ have the form 1±U+residuals, where residuals contain only frequencies of modulus ≥2N. We will show

    sup E₀ U² ∼ v,    E₀|U|⁴≤exp(−4I+o(I)),

and the residuals have L⁴ norms ≤exp(−3I+o(I)) (a weaker exponent here is sufficient).

For the fourth-moment estimates shift to x−it and apply Jensen in the posterior P(x,s)dx/(2πP₀(s)). The one-step factor summed against the real sign law is

    Σ |W_s(d)|⁴ / P_s(d)³ ≤ 1+2b+O(bt²),

where P_s=(1+sR sin d)/2. Indeed the real relative increment is O(Rt²), centered under P_s, and the imaginary increment has second moment b cos² d/(1−R²sin² d)≤b. Expand the squared modulus squared. All remaining terms are O(bt²). Conditional iteration and the factor exp(−4jt) give the claim for j=N and a geometric sum for larger multiples. Here mb∼2I and Nt∼2I.

For the sharp second moment write

    V_s(d) = |1+sR sin(d−it)|² / [(1+sR sin d)(1+b)].

These are weights relative to fair signs. Their mean and log derivatives at tangency are respectively

    1−(c₂/2) sin² d/(1−R² sin² d),
    (log V_s)'(0)=s κ₂,     (log V_s)''(0)=−g₂.

The formulas follow by division and the two mean identities of S-THREE-028. In particular c₂>0 for large N, κ₂∼R, g₂∼R² and λ₂=O(t²). The same contour shift and conditional Jensen give

    E₀ U² ≤ 4 exp(−2I_R) ∫ E_fair [∏ V_s · cos² Φ(x)] dx/(2π).

### Total squared weight and the phase factor

The integral without cos² has supremum asymptotic to H^(−λ₂). Here and below replace κ,g,c in the P argument of S-THREE-028 by κ₂,g₂,c₂. The loss is at least c₂ sin² d/2, normalized signs have probability differing from the real probability by O(Rt²), log derivatives have centered bounds O(R), even averages and their derivatives are O(R²), and the pilot total loss is O(nb). The posterior information argument and fair telescoping proof therefore apply word for word with update a_i=a_(i−1)+κ₂s_i/(ig₂). In particular for this strategy the normalized joint weight induces tight scaled displacement z=√(mg₂)(x−a_m), and its transcript marginal has asymptotic total mass one after normalization.

The cosine squared multiplies the upper bound by 1/2+o(1). For completeness let v_i be the conditional phase second moment under normalized V. Then

    v_i=b cos² d/(1−R² sin² d)+O(bt²),
    1−mean(V)=b−v_i+O(bt²),   E ξ_i=O(bt).

The last estimate follows from the sine identity under modulus weights and the O(Rt²) change under V. Smooth f=cos² by Gaussian convolution as before. The one-step comparison uses (2+∂²)f=1−cos(2φ)≥0 and has error O(bt), using v_i≤b+O(bt²). On the last l steps with lb→∞, lbt→0 and l/m→0 this gives the upper factor 1/2. For the attaining mass strategy the factor tends to 1/2 by the same final-prefix ratio argument as in S-THREE-028 with l=ceil(A₀/b). The mean cumulative loss there tends to zero, and any fixed Fourier mode contracts to zero as A₀→∞.

### Why conditional Jensen loses asymptotically nothing

There is an extra step in the squared problem. Real phase is hidden, so matching the joint second moment requires relating the real and squared-weight conditional phase laws. Denote the normalized joint squared weight by Q₂. Given a transcript, write q for its conditional phase density under Q₂ and p₀ for the density under the real reference P₀. We show

    E_(Q₂ transcripts) ∫ |q−p₀| dx →0,    Φ(x)−Φ(a_m)→0 in Q₂ probability.

Densities here use the same phase measure. The second assertion follows from the phase derivative proof of S-THREE-028. The derivative conditional drift changes by at most C R²t³ sin² d because the probability change is O(Rt²|sin d|) and the derivative difference is O(Rt|sin d|). The same conditional variance and tilt bounds apply. For the first assertion we give details of posterior localization to handle the possible opposite phase.

Put n=ceil(1/(tR²)), d_i=a_m−a_(i−1) for i>n, and use the real lifts in the telescoping proof. Under the Q₂ transcript law,

    √(nR²)(a_m−a_n)=O_P(1),
    Σ_{i>n}|d_i|=O_P(m/√H),
    Σ R² d_i²=O_P(log H),      Σ R²|d_i|³=o_P(1),
    Σ s_i=O_P(√m)    (all sums in this display over i>n).

Also the pilot empirical vector differs from the true quadrature vector evaluated at a_m by O_P(1/√n). Here is a transfer justification. On the bounded y,z and retained-pilot portions of the fair telescoping integral, with Taylor error tending to zero, the future signs are dominated up to a constant by their fair law after integrating the pilot, exactly by boundedness of B_n there. These portions have arbitrarily high Q₂ probability by equality of the lower and upper mass constants. Under the fair law d_i=(κ₂/g₂)Σ_{j≥i}s_j/j has moments of order k bounded by C_k(iR²)^(−k/2). Summing gives the bounds and also yields max |d_i|=o_P(1) by the maximal second moment inequality on reverse tails. The pilot assertion follows from the retention and the bounded y,z scales.

The conditional density q in z=√(mg₂)(x−a_m) tends to standard Gaussian in total variation in Q₂ transcript probability. To see this directly, its log ratio between z and zero on any compact z interval is −z²/2+o_P(1) by the telescope. The initial quadratic and pilot log terms vary by O_P(√(n/m)). The remainder estimate is uniform on compacts. For the odd remainder derivative use Σ R d_i²/√H, which by absolute values could be large for tiny R. Instead use reverse centering as follows. At each z the remainder and its z derivative have expected absolute values tending to zero under fair future signs. For the derivative, removal of the current sign from the displacement in B' costs at most CΣ (iR²)^(−1/2)/(i√H)=o(1) since |B''(d)|≤C R|d|. The centered variance is O(Σ R²/(H(iR²)²))=o(1). The even derivative costs O(Σ R²(iR²)^(−3/2)/√H). These estimates include bounded z shifts by adding O(1/√H) to displacement scales. Integrate the absolute derivative on the compact interval. The transfer just described and tightness of z now give the conditional normal assertion by normalization and truncation (use Markov for conditional tail probabilities).

For the real likelihood, its score at a_m divided by √H tends to zero. For i>n its leading sum is RΣs_i−R²Σd_i. The exact update gives

    Σs_i = (g₂/κ₂) [Σd_i+n(a_m−a_n)].

The leading cancellation follows from g₂/κ₂∼R, the displayed bounds and n/m→0. In expanding the score, the term RΣ s_i(cos d_i−1) is o_P(√H) by reverse centering. Removing the current sign costs O(Σ(iR²)^(−1/2)/i), and the remaining variance is O(Σ R²/(iR²)²). Other errors are bounded by CΣ R² d_i². Pilot score is O_P(√(nR²)). The real log likelihood second derivative is −H(1+o_P(1)) on shrinking neighborhoods of a_m. To verify, the first-order term in the log is RΣs_i sin(x−a_(i−1)). Its sine and cosine coefficients are O_P(√H+log H) as shown next. The quadratic and higher terms have normalized second derivative tending to −1 there by max |d_i|→0 and direct differentiation of log(1+sR sin d). The pilot contributes o_P(H) uniformly by its empirical vector. Hence the real likelihood has the same compact normal shape since g₂/R²→1.

For localization write θ=x−a_m. The future linear term is L cos θ+B sin θ with B=O_P(√H) by the preceding score estimates. Moreover

    L=Σ R s_i sin d_i
      = (κ₂ R/g₂) Σ_{i>n} 1/i + O_P(√log(m/n)).

Indeed the cubic difference after replacing sine by d_i is negligible by the same reverse-centering argument as the odd Taylor remainder. For the resulting linear sum the diagonal gives (κ₂ R/g₂)Σ1/i and the off-diagonal term has variance O(log(m/n)) under fair signs. Thus the needed bound is L=(κ₂ R/g₂)log(m/n)+O_P(√log(m/n)), and in particular L→+∞.

Outside fixed small neighborhoods of 0 and π the log likelihood relative to a_m is ≤−cH with probability tending to one, by log(1+v)≤v−c'v² on |v|≤1/2 and the linear bounds. Indeed the sum of squares is of order H there, versus O_P(log H) at a_m. The pilot likelihood can increase by at most exp(O_P(1)) relative to a_m. To see this, compare each empirical Bernoulli likelihood to its unrestricted maximum using the pilot vector estimate. Near both centers the curvature is at most −cH on a sufficiently small fixed neighborhood by the same differentiation argument as above. For the future likelihood at π relative to zero the log ratio is −2L+o_P(1), since the cubic absolute error is bounded by CΣ R³ |d_i|³. The future score at π is O_P(√H) by the same linear estimates without needing cancellation. Hence the integral there relative to the peak at zero is at most exp(−2L+O_P(1))/√H, negligible against the local Gaussian mass. The real posterior therefore converges to the same normal density. Boundedness of total variation upgrades convergence in probability to convergence in expectation.

Finally, at each transcript, Jensen's squared expression before integrating x is proportional to ∫q cos² Φ. The actual square is proportional with the same multiplier to

    (∫ √(p₀ q) cos Φ)^2.

Their difference vanishes on average under the Q₂ transcript law by the two assertions and the elementary Hellinger bound. This yields attainment of the second moment v using the stated update.

### Combining adaptive blocks

Under a reference law use a fresh continuous phase each block. Even if the next strategy depends on the past, the leading statistic U has conditional mean zero and variance V_i≤(1+o(1))v uniformly. The fourth moment and residual bounds are uniform too. For Bv bounded the log likelihood ratios of the two hypotheses have the expansions

    ±Σ U_i − (1/2)Σ V_i + o_P(1).

Indeed B times the third absolute moment tends to zero since λ₂ log H=o(I). The fourth moment controls the centered quadratic sum. The residuals have negligible total L¹ norm by the fourth-moment bound. Taylor expansions on the event where each deviation is less than 1/2 suffice by the union bound. To remove dependence of V_i on the past enlarge each block by an independent conditional normal with variance one and mean ±√(v_*−V_i) under the two laws, zero under the reference, where v_* is a deterministic uniform upper bound asymptotic to v. Ignore this extra reading in the original strategy. Just as in S-THREE-007 the augmented centered sum converges to N(0,u) by conditional characteristic functions with deterministic total variance, and its drift is −u/2. Second moments of full likelihood ratios are bounded by exp(O(Bv)) by iterating conditional bounds. Therefore the limiting TV is the distance of two normals with means ±√u and unit variance. Repeating the attaining block strategy independently already has V_i∼v and gives the same limit without augmentation. If Bv→∞ use any fixed large target value of Bv on a prefix and then let the target tend to infinity.

## S-THREE-031 · Reset cost with fixed settings inside each block

Keep S-THREE-030's assumptions, allow each schedule to depend on earlier blocks but fix it before the current block. The same TV curve holds replacing v by

    v_fix = 2 exp(−2I) / √(2π I (1−r²)).

Here is the change to its proof. For fixed schedules, normalized squared weights have independent increments at fixed x. When the sum of phase second moments is ≥mb/2, the characteristic-function modulus argument of S-THREE-027 gives the factor 1/2 for cos², and otherwise total weight is exponentially small by the step loss expansion. Hölder on the individual mean weight factors gives the upper bound attained in mass by one repeated direction. Near either maximum the mth power of the squared weight mean is asymptotic on the rescaled coordinate to exp(−2I(1−R²)d²), with Gaussian domination. Thus its circle average is asymptotic to 1/√(2π I (1−R²)). Conditioning on exogenous random settings and revealing their values cannot improve this bound.

Take l=ceil(1/(R²t)) cosine signs and the remaining sine signs. As before lb→0 and lR²→∞. Under normalized squared weights, x is within O_P(1/√I) of zero or π. The cosine majority selects the correct neighborhood with probability tending to one. On this event take X to be the local inverse of the **real** sine sign mean applied to the observed mean, clipped to the neighborhood. The squared-weight conditional sine mean differs from the real one by O(Rt²|sin x|), so their difference times √m is O_P(t). Consequently X−x=O_P(1/√H), and replacing the inverse by the squared-weight inverse changes X by o_P(1/√H).

Both posterior densities at √H scale about X tend to the standard normal. Details follow to make the two-branch selection explicit. For either posterior the sine factor is a binomial likelihood in its respective mean times, for squared weights, the product of their normalization factors. The mean derivative on each small neighborhood has magnitude R(1+o(1)) as x approaches its center. Thus the binomial log likelihood has compact normal shape by Taylor expansion and a Gaussian tail bound on either neighborhood by the quadratic binomial entropy bound. The extra log normalization changes by O_P(I/(√I√H)+I/H)=o_P(1) on compact rescaled intervals. It is nonpositive everywhere and bounded below in probability at X. Outside both neighborhoods the binomial bound is exp(−cH) relative to its maximum. For the pilot, the empirical cosine mean is within O_P(1/√l) of the respective mean at X because the tilt discrepancy contributes O(√l R t²)=o(1), and √l R/√H→0. Hence its likelihood changes locally by o_P(1) in log, is within a bounded-in-probability factor of maximum at X, and suppresses the opposite neighborhood by exp(−c lR²). These claims establish the normal limit and therefore the same vanishing conditional Jensen loss as in S-THREE-030. The phase estimate follows as in S-THREE-026 using the squared-weight mean, with the same O(R²t³ sin² d) change of drift as in S-THREE-030. The independent reset argument now applies unchanged.

## S-THREE-032 · When does retaining the clock direction beat retaining equality?

The same half-click site law can be read in two ways. In one, store which sampled sites coincide, possibly at several residue depths. In the other, add an independent uniform within-bin location on every draw and use a binary clock in a cyclic frame that persists for m draws. The latter signal is one equality bit between two clock readings per draw. The former is equality between sampled **sites** across draws. Comparisons below count draws and state which memory persists, without equating storage or control costs.

Write X=N²/(m r²)→∞ with X=O(log N), r=4ρ/π². Then 2I=X+o(1), λ₂ log H=o(1), uniformly in ρ. To see this, expand the stationary equation using t∼X/N and note H=N²/X. By S-THREE-030–031, at any fixed binary testing error strictly between zero and 1/2 the total draw budgets have orders

    adaptive   (N²/ρ²) exp(X)/X,
    fixed      (N²/ρ²) exp(X)/√X.

For worst error use the symmetric normal test in the independent repeated strategy, or amplify a fixed advantage by independent repetition. For N=3^h and fixed L levels including site equality, the optimal nested anonymous budget in 115/ONE-171, reviewed in 115R/R-FOUR-108 (review row 108, original ONE/REPORT.md lines 2400ff), is Θ_L(N^(2+d)/(ρ² log^(1+d) N)), d=1/(2^L−1). Hence the budgets agree in order exactly at

    X=d log N−d log log N+O_L(1)            adaptive,
    X=d log N−(d+1/2) log log N+O_L(1)      fixed.

Subtracting a divergent amount from the respective center gives a smaller clock budget, adding one gives a larger one within the stated range. The flat L=1 case recovers the scale of 115R/R-FOUR-094 (115/ONE-148). For known residue names with N=bg and within-group equality, 115R/R-TWO-033 (115/ONE-156–157, original ONE/REPORT.md lines 2125ff) instead gives overhead order R₀/log² R₀ when R₀=b/g→∞. Substituting log R₀ for log N and d=1 gives the respective centers there. If R₀ is bounded the named-group experiment already has quadratic order and an unbounded X incurs a larger clock cost. These joins depend on the parent statistical rates, whereas the clock bounds were derived separately here.

## S-THREE-033 · A blind side code reaches the lower bound at six

A separate finite join answers a question from S-ONE-004,014–015. The encoder sees the inputs of 116/TWO-3, but the schedule of retained sensor coordinates is hidden from it. At six steps, even this encoder needs exactly **129 messages**. At five the answer is 63, confirmed here by a second certificate independent of S-ONE-034's coloring. Both finite codes use one universal table per length.

For balanced trit pairs (x,y), start with Gaussian carry c=0, compute z=c+(3−4i)(x+iy)/5, emit balanced X+iY congruent to z modulo three, and set c=(z−X−iY)/3. The schedule keeps either (x,Y) or (y,X) each step. A single alternating all-zero transcript has 2^(n+1)+(−1)^n histories by 116/TWO-11 and 116R/R-ONE-012 (review row 12, original TWO/REPORT.md lines 134–149). Its histories need distinct messages. This is the fiber counting principle also used in 115R/R-TWO-193, whose own numerical bound concerns a different opposite-reading model.

Form a graph on n−1 pair prefixes. Two different prefixes are adjacent if, at every step, some common sensor would give equal readings and their ending carries admit at least one equal reading under a common final sensor, allowing arbitrary final pairs. Use lexicographic digit index 3(x+1)+(y+1) in order of arrival, first digit most significant for table indexing. The certificates, in this peer's blind/ directory, are

| n | vertices | undirected edges | colors | file | SHA-256 |
|---|---:|---:|---:|---|---|
| 5 | 6561 | 133392 | 21 | c21 | 749db2358088f438b9bd21b3a9c7d3b7c4c4f5dd0a661d5e2ea54459c8a50122 |
| 6 | 59049 | 2605002 | 43 | s215 | c30a4d0f67db29c136a7db464b5cae15afbb16ff70848cc41b98c3011b2fbd42 |

Send the table color and the final x+y modulo three. An identical transcript with different prefixes would force an edge, so the color isolates the prefix. One final input coordinate is known from its sensor and the sum supplies the other. The proof permits adaptive schedules known to the decoder. A fixed binary stream therefore needs six and eight bits respectively.

**Reproduction.** No schedule-coloring operation appears in the supplied native menu. The graph uses retained 116/TWO/samcalc_v3_1.py lines 4683–4711 and scan.py lines 1–11, copied module in blind/ with SHA-256 bda04cc58d0caf1af0ff6732b069c3b40f900d03c21c5af7cd51e4cdcd27f2e5. From blind/ run python3 -B validate.py c21 s215. The first check regenerates every edge with gen.py. A separate integer simulation uses coordinates of 5c and balanced reduction after multiplication by 2, the inverse of five modulo three. For each schedule and prefix transcript it checks disjoint masks of possible final readings within each color. Both checks passed for every prefix and schedule (c21check, s215.check). There is no native task or control_outcome for this graph.

The search itself is reproducible with python3 -B gen.py 4 and 5 separately to build edges4 and edges5. Compile color.cpp and tabu.cpp with g++ -O3 (tabu also used -march=native). The five-step run ./color 21 42 <edges4 >c21 reached zero at step 613021 (log21). For six, impose that simultaneous sign reversal negates colors modulo 43. The center gets color zero. Collapse antipodes, retaining constraints forbidding either equal or opposite colors, and forbid zero on an edge to the center or one's own negative. Run ./tabu 1 115 20000000 43 s115 <edges5 then ./tabu 1 215 100000000 43 s215 s115 <edges5. The first left two quotient conflicts. Continuing with changed seed reached zero at 93057106 (s115.log, s215.log). The certificate is checked on the full graph regardless of the search symmetry.

## S-THREE-034 · A uniform sampling lemma for short clock lags

This line joins S-FOUR-014,035,048–049 and S-TWO-001 with S-THREE-010,013. In 115R/R-ONE-011,018 the carry diagrams reduce unpaired-table recovery to selected sum counts. The review of 115/TWO-11 corrects the span of diagonal starts. The (4,3) example has span 36/25, and the needed bound is below two. We use the selected-bin interpretation from the reviewed diagram and the independent digit family of S-FOUR-014. For the carry family in S-FOUR-014,035 take d=h−1, the lowest selected bin at a single and both extreme bins at a double. Label these in a fixed order and map the other categories to zero. S-FOUR-035 addresses identification by two ticks on that fixed encoding. The triple question below concerns statistical stability when the lag is capped. Sections 040–045 allow the recorder to change its encoding across settings, which is outside the fixed-map lower bounds of FOUR. The statistical theorems below apply directly to the following box whether or not a particular grid comes from a carry.

Let N=2d+1, d≥4. Put atoms on j/N for 0≤j≤d with p_j∈[0,1/(2d)] for j>0 and p₀=1−Σ_{j>0} p_j. In the carry example p_j=x_j/(2md), x_j∈[0,m], and all other categories pool at zero. Write P_r=Σ p_j ζ^(rj) with ζ=exp(2πi/N). In a block the hidden uniform cyclic rotation persists across three fresh atoms. Each is read with the binary equality experiment of 116/ONE-338 and 116R/R-TWO-066. This uses point atoms, so the within-bin sinc factor of S-THREE-013 disappears. For any fixed c>0 assume integer lags through K≥cN.

**Mask.** Given ε>0 choose a finite set of odd primes j>1/c such that ∏(1−1/j)<ε/2. This follows by expanding finite Euler products to dominate partial harmonic sums. Retain nonzero r in [0,N) divisible by at least one j and symmetrize by adjoining negatives modulo N. This mask O has density ≥1−ε for large N. Every retained r is ±jk modulo N at a lag k≤K with bounded odd j. This argument works whether or not j divides N. It was also proposed in FOUR's handoff at 2597 seconds. The mask construction and proof are shared with S-FOUR-049.

**Uniform sampling.** If ε≤1/20, for all sufficiently large N there is C(c,ε) such that every complex polynomial P of degree ≤d satisfies

    Σ_{all r}|P_r|² ≤ C Σ_{r in O}|P_r|².

Indeed let L be the product of the chosen primes. In any ordinary interval of length R in [0,N) at most εR/2+O(L) sites are missing, by periodicity. In the periodic lift to all integers a seam costs O(L) per N sites. Thus every fixed interval, even when recentered, retains ≥(1−ε)R−O(L) sites uniformly as N grows.

If the inequality failed for arbitrarily large N, demodulate the samples by exp(−πi d r/N) so their frequencies lie in [−1/4,1/4] turns. Choose a center i with probability proportional to squared magnitude. Divide the translated demodulated sequence by its nonzero center value. The expected sum of its squared magnitudes weighted by 1/(1+k²) over integer k is bounded by the sum of these weights by periodicity in modulus. Restricting the same sum to translated mask points gives expectation tending to zero. Thus choose centers with bounded first sum and second sum tending to zero. Pass to a subsequence on which each translated mask indicator and normalized sample converges. The limit has value one at zero, grows at most linearly, and vanishes on the limiting mask.

For details of the bandwidth implication, take a smooth cutoff equal to one on [−1/4,1/4] supported inside [−3/10,3/10]. Its inverse Fourier transform K₀ satisfies |K₀(z)|≤C exp(0.6π|Im z|)/(1+|z|)^5 by integration by parts. Each demodulated polynomial f satisfies f(z)=Σ f(k)K₀(z−k). To verify the identity, expand the cutoff times exp(2πiξz) in its Fourier series on [−1/2,1/2] and evaluate at each frequency ξ. Dominated convergence on compact sets gives an entire limit extending the limiting samples, with growth ≤C(1+|z|) exp(0.6π|Im z|). Jensen's formula bounds the integrated zero count in radius R by 1.2R+O(log R) from the circle mean. The limiting mask contributes at least 2(1−ε)R−O_L(log R), a contradiction.

## S-THREE-035 · A sparse list of triple readings

For any retained frequency choose its lag k and signed odd j. Offset density 1+cos(2πjδ−α) leaves a conditional sign mean (4/(π²j²)) Re(exp(iα)P_r ζ^(Jr)), with phase conjugation adjusted for the sign convention. Using independent offsets and multiplying three signs at nonzero r,s,−r−s leaves a known constant times the real or imaginary part of

    B(r,s)=P_r P_s conj(P_(r+s)).

In the expansion into exponentials only the two common-sign choices survive, since any other would require twice one frequency to vanish. The multiplier in absolute value is the product of the three amplitudes divided by four, uniformly bounded below at fixed mask. This is a randomized setting returning a single sign. Its internal offsets need not be recorded.

The following **sparse list** avoids a quadratic number of distinct triples. Use O of density ≥0.99, symmetric. For each r in O with 2r also retained take B(r,r). Otherwise choose a+b=r so that a,2a,4a,b,2b,4b all belong to O. Choose a and b injectively across the exceptional r, up to the required reflected choices for −r. Indeed at most 6% of possible a fail the membership tests because doubling is bijective. At most four times the number of previously used anchor indices fail avoidance of previous indices and their negatives. Exclude a=b as well. This leaves choices for all sufficiently large N. Use B(a,b) on these endpoints. Conjugate symmetry requires only two real settings per pair ±r, hence at most N−1 overall.

**Stable inversion.** For nonzero r, Re P_r≥1/2−1/(4d) since Σ_{j=1}^d cos(2πrj/N)=−1/2 and each p_j is capped. Also |Im P_r|≤1/2, so |arg P_r|≤arctan(8/7)<π/3. All triple phases are within a fixed compact subinterval of (−π,π), and moduli bounded below. Thus the principal logarithm on the admissible output set is uniformly Lipschitz, by the modulus lower bound and the phase gap. Put x_r equal to the difference between two log magnitudes or between two phases. The diagonal data differences give 2x_r±x_(2r), with plus for magnitude, minus for phase. The endpoint differences give x_a+x_b±x_r. Twice substitute the diagonal equations at a,2a,b,2b. The unresolved endpoint term is then a signed sum of x_(4a),x_(4b) divided by four.

In the resulting expression x=known+T x, the squared ℓ² norm of the diagonal remainder is at most ||x||²/4 by injectivity of doubling. The endpoint remainder adds at most ||x||²/8 by the anchor injectivity. Each known term occurs with bounded multiplicity. Hence ||T||≤√(3/8) and the inverse is uniformly bounded. Exponentiate and apply S-THREE-034. The forward Lipschitz bound also holds by bounded multiplicities. These are explicit stable measurements of phase and magnitude. The next result reduces the count further by allowing mixtures across lag triples.

## S-THREE-036 · Exactly d binary probabilities for d free digits

At any fixed lag fraction c>0 and all sufficiently large odd N, **d randomized triple settings suffice**. Each setting reports a single bit, with internal random choices discarded. Fewer continuous scalar probability settings cannot identify the open d-dimensional box by invariance of domain. These d suffice with uniform stability and optimal rate.

Use a primary mask O from S-THREE-034. There is a real linear left inverse L from complex samples on O to real coefficient vectors of degree ≤d, with operator norm ≤C/√N by that lemma and Parseval. As in the second-mask suggestion from TWO at 2627 seconds, choose a separate symmetric mask S of density ≥1−ε, where ε may now be as small as needed depending on C. For each r in O choose a uniformly in S∩(r−S). The mean triple data, divided by known factors, estimate

    F_r=P_r conj(H_r),       H_r=average_a P_a P_(r−a).

This is the averaging map in S-FOUR-048. Its main term is p₀²P_r. To bound the error put Δ=P−Q, u=p₀−q₀ and R₀=||Δ||₂ on the full grid. For full averages H_r=Σ_j p_j² ζ^(jr). The tail past zero is O(1/N) and its difference between candidates is O(R₀/N). Indeed Σ|p_j−q_j|≤C R₀ by Parseval. Omitting at most 2εN entries changes the difference by O(√ε R₀/√N) by Cauchy–Schwarz. For individual H_r the error from p₀² is O(1/√N) since ||P−p₀||₂ is bounded. Thus

    ||[F(P)−p₀² P]−[F(Q)−q₀² Q]||_(2,O)
          ≤ C₁(√ε+N^(−1/2)) R₀.

Let U project the coefficient vector onto its zeroth coordinate and any d−1 orthonormal contrasts of the d remaining coefficients (orthogonal to the all-ones vector). The measured vector is

    U L F(P).

Its main term has first coordinate p₀³ and remaining coordinates p₀² times the tail contrasts. On p₀≥1/2 this is uniformly bi-Lipschitz in coefficient norm. To invert it, recover p₀ by the cube root, divide the contrasts by p₀² and recover the tail mean from total one. Conversely these operations before inversion have bounded derivatives. The above error after applying U L has arbitrarily small Lipschitz constant by choosing ε small and then N large, since R₀=√N||p−q||₂. Thus the measured vector has the same stability up to constants.

**One bit per row.** Each real row of U L has ℓ¹ norm bounded by a constant by Cauchy–Schwarz. Select a real or imaginary coordinate of F with probability proportional to absolute weight. Select its internal pair a,r−a as above. Return the signed parity with the row coefficient sign. The known scale of each triple can be adjusted down to a common positive lower bound by an independent sign flip of specified mean. Scale the row similarly, or pad with independent fair signs, to give the same fixed multiple of U L F on all rows. None of these random decisions need reach the receiver. This is a mixture of physical settings, counting only the d scalar probabilities. A requirement of deterministic lag tuples would count differently.

With M blocks allocate equally and fit the nearest feasible measured vector. Individual estimates have variance O(d/M), giving

    E [N Σ_{j>0} |p̂_j−p_j|²] ≤ C_c min(1,N²/M)

by stability, using a trivial bounded estimate for small M. The lower order follows by a hypercube of independent tail changes of size a=c' min(1/N,1/√M) around 1/(4d), balancing each at zero. Any single-bit flip changes path probabilities by O(a) by coupling three independent draws. For a uniform lower probability bound on each specified sign path, each tick receives at least the contribution from every atom in the uniform tail floor. Across the d consecutive tail sites with any nonzero lag modulo N, the triangle for either sign has a uniformly positive average. The rate progression has odd order q≥3, and d contains at least (q−1)/2 consecutive positions of each full progression when N=q, or whole cycles when N≥3q. In the first case even the smallest d grid values have positive mean bounded away from zero for large N, by counting points in a short arc around the zero. In the second case the full-cycle average is bounded below and full cycles occupy a fixed fraction of d. For a zero lag the answer is independent of the atom and can be simulated. Thus conditional KL per block is O(a²), also for adaptive schedules by considering fixed paths. With c' small the TV between neighbors stays below 1/2, so averaging each bit's testing loss forces scaled error Ω(N d a²). This lower bound even allows all three signs and settings to be retained.

## S-THREE-037 · A quarter-turn code for seven steps

In S-THREE-033's experiment,

    255 ≤ B(7) ≤ 261.

The upper bound uses **blind/q87**, a binary file of 531441 unsigned bytes in the same lexicographic order. SHA-256 f38888b28386890c3167b773846bcaf64748697d053e396d44c927501139b223. Each six-pair prefix receives its byte in 0,…,86 and the last sum trit completes the message. Run python3 -B validate7.py q87 in blind/. The retained transition check covers 50,511,420 undirected prefix edges with zero conflicts, and the independent integer simulation checks all 128 schedules (q87.check).

Multiplying every input pair by i rotates output and carry and interchanges the sensors up to sign, hence acts on the graph. Impose one fixed color 0, cyclic quarter-turns on the 21 consecutive groups of four colors starting at 1, and interchange 85 and 86 at each quarter turn. Search on one vertex per noncentral orbit, carrying relative rotation on each edge. The search uses 132860 noncentral representatives, and the all-zero input is fixed. To regenerate, run python3 -B build.py for transition.txt, compile fast.cpp and f87.cpp with g++ -O3 -march=native, run ./fast 6 85 321 50000000 f321, then ./f87 6 87 162 20000000 q87 f321. This second run reached zero at step 6095595. The full check is independent of the symmetry restriction. The exact minimum at seven remains open. S-THREE-046 improves this upper bound to 259.

## S-THREE-038 · Recovering rational masses without knowing the count total

Suppose the denominator is unknown but bounded by D, and use the unrestricted rational length s of S-THREE-011. For s≥4 the optimal constant-error budget at fixed N is still Θ_N(D^(2s)) independent s-trial blocks. Unknown total means recover the normalized orbit. Common rescaling of raw counts is invisible.

Here is a short arithmetic explanation. For two candidates with denominators d,e≤D, if pair measurements differ, some conjugate pair product differs by at least (de)^(−2)≥D^(−4) by clearing denominators and taking the algebraic norm. If pairs agree, each common squared magnitude has denominator dividing gcd(d,e)² in the cyclotomic integers by Bézout. For corresponding zero-sum products A,B of length k this implies

    (de)^k |A−B|²  is an algebraic integer.

Indeed both squared magnitudes have denominator dividing gcd(d,e)^(2k), and both cross terms already clear. If the difference is nonzero, some conjugate therefore has |A−B|≥(de)^(−k/2)≥D^(−k). This step avoids squaring the observation cost when the denominator is unknown. Estimate all the finitely many needed moments as in S-THREE-013 and choose the nearest candidate. The lower bound uses the largest multiple of N below D and S-THREE-014.

## S-THREE-039 · Unknown total at orders two and three

For N=2,3 the sharp unknown-denominator exponent is six at the rational block length. For N=2 the single nonconstant Fourier magnitude is rational with numerator integral before dividing by the total. Distinct magnitudes differ by at least D^(−2) and the larger is at least D^(−1), so their squares differ by at least D^(−3). Conversely take odd totals d and d−2 near D and counts differing by one at both totals. The two squared magnitudes differ by O(D^(−3)), all two-step path probabilities differ by that order and stay bounded away from zero by proximity to uniform. This gives the lower bound by conditional KL as in S-THREE-014.

For N=3 write z,w for the first coefficients of the two candidates. Their nonzero magnitudes are ≥1/D because multiplying by their denominators gives nonzero Eisenstein integers. Rotate w by a cube root to put the relative angle in [−π/3,π/3]. If either vanishes the separation is immediate from squares. Otherwise, if not collinear, |Im(z conj(w))|≥√3/(2D²) by the same lattice. Thus |z−w|≥√3/(2D² min(|z|,|w|)). The other two rotated distances in |z³−w³| are bounded below by a constant times the larger magnitude by angle separation. This gives a gap at least c D^(−3). If collinear but unequal the linear difference is at least D^(−2) and the squared magnitudes give the gap. The known-total lower bound at multiples of three supplies the reverse inequality on sample order. For other odd N with s=3 the general gap argument here gives an upper cost O_N(D⁸) versus Ω_N(D⁶). The issue is unequal pair measurements, since equal pairs already have cubic separation. See 048–052 for a sufficient spectral condition and the sharp N=5 answer.

## S-THREE-040 · Programmable pooling turns two ticks into a linear measurement

Change the recorder in S-THREE-034 explicitly. The bin labels 1,…,d can be routed to the existing pooled value zero with programmable probabilities before the common hidden shift. The receiver sees only a sign per block. Both fresh draws use the **same** retention vector w∈[0,1]^d, independently conditional on the program. This is related to S-FOUR-058's retention idea. Here the recorder varies the program across blocks and can randomize internally. Neither the atoms themselves nor a separate calibration measurement is supplied to the receiver.

Let the binary equality sign at lag k have mean g(x)=1−4||x|| given the shifted atom argument x. Choose equal lags and zero offsets. Define

    C_k(j)=N^(−1) Σ_{u mod N} g(ku/N)g(k(u+j)/N),
    L_k(j)=C_k(0)−C_k(j),       L_j=average_{1≤k≤K} L_k(j).

Assume 1≤K≤d. For retention t w the routed measure is δ₀+t Σ w_j p_j(δ_j−δ₀). The parity expectation A(t,w,k) is quadratic in t with constant C_k(0) and linear term −2Σ w_j p_j L_k(j). Hence

    4 A(1/2,w,k) − A(1,w,k) = 3 C_k(0) − 2Σ w_j p_j L_k(j).

For a signed row |u_j|≤1 subtract the formula for w=u_+ from the formula for w=u_−, averaging uniformly over k. Implement each of the four signed coefficients by drawing one setting with probability proportional to its absolute weight and flipping the reported parity according to its sign. Total absolute weight is ten. The resulting **single sign** has expectation Σ u_j p_j L_j/5. Only a fair choice of row sign, a 4:1 choice of half or full retention, the uniform lag and the digit retention coins are used. The programmed row itself is fixed.

The attenuations satisfy L_j≍min(1,(Kj/N)²) uniformly. In fact L_k(j) is half the averaged squared change of g, giving the upper bound by Lipschitz continuity. On the cycle of odd length N/gcd(k,N)≥3 its discrete first coefficient is at least 4/π² by the positive odd Fourier expansion of g (116/ONE-338). Parseval on that cycle gives L_k(j)≥c sin²(πkj/N). For K j/N≤1/2 sum the squared lower chord. Between 1/2 and 1 take the first half of the lags. Above one the geometric sum bound |Σ exp(2πikj/N)|≤N/(2j) gives a constant mean. In the middle range K≥2.

Take as rows U any real orthogonal basis scaled to have entries at most one and squared row lengths ≍d, for instance the discrete cosine transform with unnormalized cosine rows including the constant. There are d reported probabilities. Invert the transform and divide by L_j/5. This is minimal by dimension for continuous single-probability settings. In contrast to the fixed recorder's two-tick arithmetic of S-FOUR-039, no condition on divisors of N enters the attenuation.

## S-THREE-041 · Sharp risk for every lag ceiling

Use loss N Σ_{j>0}(p̂_j−p_j)² and M independent two-tick blocks. Put H=N/K, B=N²/M. For equal routing the minimax risk has order

    (1/N) Σ_{j=1}^d min(1, B max(1,(H/j)^4)).

For upper bounds use S-THREE-040, allocating equally. Orthogonality gives variance O(1/(M L_j²)) per inverted coordinate. Clip to the known interval. If M<d use a constant estimate. These attain the expression. The ordinary order min(1,B) holds uniformly in M precisely when K is at least a constant times N^(3/4), by summing j^(−4) and taking large M. This is a different operating range from the fixed-routing rates.

**Lower bound with adaptive settings.** Allow the receiver both signs, all known internal settings, and arbitrary offsets with the second lag and offset depending on the first reading. Keep the same routing vector throughout each pair. It may depend on earlier blocks. Consider laws supported on zero and the first l positive sites. For a specified sign path the averaged path probability is the sum over two routed sites a,b of the mass product times a cyclic correlation C(b−a). Here C is the mean over uniform integer phase of the product of the two conditional sign probabilities f₁,f₂. Each f_i is 2K/N Lipschitz per grid step. Only the even part of C matters since the routed laws are identical. The discrete identity

    C(v)+C(−v)−2C(0) = −average_u [(f₁(u+v)−f₁(u))(f₂(u+v)−f₂(u))]

bounds the nonconstant part by O(min(1,(l/H)²)). Changing one digit probability by a (and compensating at zero) thus changes each specified path probability by O(a min(1,(l/H)²)).

For any nonzero lag modulo N each conditional sign probability evaluated across the common shift is ≥1/8 on at least two thirds of the shifts. On an odd q-point progression at most floor(q/8)+1 points lie in the bad interval, at most q/3 for q≥3. Hence both hold on at least a third of shifts for each atom pair. Every path has probability bounded below by a constant. Conditional KL is therefore O(a² min(1,(l/H)^4)). This argument is pathwise even when the second question depends on the first. No observations of the routing coins tied to specific inputs are allowed. Revealing those would define another channel.

Take independent binary choices on l sites with values zero or a=c₀ min(1/N,max(1,(H/l)²)/√M), c₀ sufficiently small. The two laws on each edge of the cube have total TV bounded away from one by conditional entropy addition. Pairing neighbors gives risk at least c N l a². Maximizing over l gives the sum above up to constants. The summand is the maximum of a constant floor and a clipped inverse fourth power. The floor uses l=d. The clipped power is controlled by its initial plateau plus the first dyadic tail, or by its first term if no plateau exists.

## S-THREE-042 · Exact digit recovery

For x_j=2md p_j in {0,…,m} and 0<δ≤1/4 the worst-case number of blocks for recovery of every digit with probability ≥1−δ is

    Θ(m² N² [log(N/δ)+H⁴ log(1/δ)]).

The same d settings work. A bounded-sum tail estimate after orthogonal inversion bounds coordinate error beyond half a digit by 2 exp(−c M L_j²/(m²N²)). Sum over the floor region and the tail Σ_{j≥1} exp(−c M j⁴/(H⁴ m² N²)), which is bounded by a geometric series. Conversely test zero against a one-digit change at j=1 using S-THREE-041. The binary decision entropy lower bound gives the H⁴ term. For the log N term use the d singleton alternatives. Conditional KL relative to zero per block is O(1/(m²N²)), so the uniform index information required to decode them gives the claim (equivalently sum the binary output divergences for their disjoint success events).

## S-THREE-043 · Separating the two routing decisions

If the two independent ticks can use different retention vectors, the powers four in S-THREE-041–042 become **two**. Thus the all-budget ordinary-risk threshold becomes K≳√N. For the lower bound there is no even projection of the correlation. Its ordinary variation over l sites is O(min(1,l/H)) by the same Lipschitz bound, and all other arguments are unchanged.

For attainment route the second draw entirely to zero before the same shift. Use the fundamental random offset on each tick from S-THREE-035 at equal lag k. By choosing the relative angle zero or π/2 and reporting parity one measures, up to a constant, respectively the real or imaginary part of the Fourier coefficient on the first routed law (the doubled harmonic vanishes since N is odd and k<N). Randomly select either part and subtract positive and negative programs as in S-THREE-040. In assigning the signs of u_j for the chosen program, include the sign of the known real or imaginary part of ζ^(kj)−1. The constants cancel, leaving a row response proportional to Σ u_j p_j times coordinatewise gains

    average_k (|cos(2πkj/N)−1|+|sin(2πkj/N)|) ≍ min(1,j/H).

For small Kj/N this follows from the chord, and for larger values use the squared chord bound of S-THREE-040. Identical inversion and testing arguments give both rates. The second draw becomes a known marker within the existing grid. This option was excluded in the equal-routing lower bound.

## S-THREE-044 · Native solve and a deliberately invisible column

For N=9 take p₁,…,p₄=(1,3,2,0)/32 and the four Hadamard rows listed in thinning.py. The menu has no programmable pooling assembler. The script independently averages the conditional signs over nine shifts, checks the four-program identity using rational arithmetic, and prepares the matrices for Duck 2.3.5 core 0.11.3, GEN3_COMPLEX_SOLVE, 192 bits. The test uses a single specified lag in each arm.

* THREE_ROUTE1 at lag one gives L=(64,208,368,480)/729. Signed means (89,11,−3,−81)/7290. Native return COMPLETED, CERTIFIED_SOLVE, control_outcome absent. check_thinning.out confirms both returned solution arrays enclose the inputs with real and imaginary widths below 2^(−180).
* THREE_ROUTE3 uses lag three alone. L=(16,16,0,16)/27 and means (2,−1,2,−1)/135. The third coordinate always translates by a whole turn. Native return COMPLETED, INVERTIBILITY_UNRESOLVED, control_outcome **COMPLETED_AS_DECLARED**. This is why the all-K construction averages over lags.

Exact operands and returns are in thinning.out, THREE_ROUTE1.submitted.json, THREE_ROUTE1.out, THREE_ROUTE3.submitted.json and THREE_ROUTE3.out. The first reader check_thinning_v0.py failed with Extra data because ./native show appends explanatory text after the JSON. check_thinning.py decodes the initial object without altering the return. See check_thinning_v0.out and check_thinning.out.

## S-THREE-045 · Extra ticks cannot change the exponents at fixed block size

For every fixed integer b≥2 replace two ticks per reset by b. Both sharp laws S-THREE-041–043 persist with constants depending on b. In the equal-routing model select one retention vector before the block for all its independent draws. In the separate model each vector may depend on the preceding signs. In both models allow arbitrary adaptive lags and offsets. Extra ticks can be ignored for upper bounds.

**The cancellation with b equal routings.** Fix a sign path and denote its factors by f_i(u), functions of grid position. Let V_i be the independently routed index on tick i. For support in 0,…,l compare

    average_u E ∏ f_i(u+V_i)   and   average_u E ∏ f_i(u+V₁).

The second quantity is independent of the law by common translation. Expand each product in f_i(u) and differences f_i(u+v)−f_i(u). The constant and single-difference terms are identical because the one-coordinate laws agree. Every remaining term contains at least two factors bounded by 2Kl/N. Changing one underlying digit mass by a changes any product expectation by O_b(a) times its sup bound by coupling. Thus the path discrepancy remains O_b(a min(1,(Kl/N)²)). With different programs the single-difference terms need not agree and the analogous bound loses one power. When N/K≥4b every lag progression has at least 4b points. For fixed sites the fraction where any individual conditional sign probability falls below 1/(4b) is at most 1/(4b)+1/(4b). A union bound gives a strictly positive path floor depending only on b. The previous testing proofs apply.

**Why a different baseline argument is needed.** With many ticks at high lags a single path may have zero probability from the pooled site alone. A universal positive floor on every path no longer follows. Instead use just the sites divisible by the fixed integer L=lcm(1,…,4b)^b. These have positive density for sufficiently large N. For each path separately start with J uniform modulo N. On a current residue class J mod h (initially h=1), if some remaining lag k has order q=N/gcd(N,hk)≤4b on the progression, split into classes modulo hq and remove that tick. The new modulus divides N and after at most b steps divides L. Each removed tick has constant phase on a final class and cannot see any shift by the selected sites. All remaining ticks have order greater than 4b there. Their joint sign probability conditional on the class has the same positive floor as above, even after specifying all the sites.

For two competing laws on these sites differing by one mass a, the probability of a path in each class is its common removed-factor product times a quantity between c_b and one that changes by O_b(a). After summing classes, the probability difference is O_b(a) times the path probability, including exact zeros. Hence KL per block is O_b(a²) uniformly over choices. This argument only compares probabilities on each path and does not assume that path-specific partitions are observed. Use the full hypercube on these sites for continuous risk and the singleton alternatives for exact integer recovery. With N/K<4b the baseline terms give the required orders. This is an asymptotic statement for fixed b and sufficiently large N.

## S-THREE-046 · One shared spare message reduces seven steps to 259

The schedule-blind minimum now satisfies **255 ≤ B(7) ≤ 259**. The lower bound remains the alternating fiber from S-THREE-033. The upper bound replaces the 261 of S-THREE-037. The saving comes from allowing a message to mean different final sum trits at different prefixes. Instead of one color for every prefix, assign three distinct labels to each prefix. Neighboring prefixes must have disjoint sets of labels. Send the label in slot (x+y) mod 3 of the final input. A receiver can first identify the prefix from all seven readings and the label. It can then interpret the slot and recover the remaining coordinate. This is a three-fold coloring, sufficient for decoding even if a schedule is selected by feedback from readings.

**Construction.** Use three palettes of 86 symbols plus one common spare. In blind/, snap863 and snap864 each miss the ordinary 86-color target by one quarter-turn orbit of edges, four actual edges each. Their edges are listed in fold2.log. For slot zero select prefixes 82548, 223836, 307604, 448892 in the first table. For slot one select 80235, 307865, 223575, 451205 in the second. This covers all eight edges with mutually nonadjacent prefixes. Assign the spare there. For slot two start at snap864, permit an 87th symbol everywhere except those eight vertices and all their neighbors, and repair on the full graph with extra.cpp. The search reached zero in 68 steps (ex.log). The table ex differs from snap864 at 20 positions and uses the spare at ten. Adding the slot times 86 to the ordinary colors and identifying all spare uses gives 18 occurrences of message 258.

**Independent finite verification.** blind/code259 is an array of 531441 rows in the order of S-THREE-033. Each row is three consecutive little-endian unsigned 16-bit integers. SHA-256 c05cd4a808040001e3ba320ebe9c8668a081ad5cee382f84ee7c467d85eda005. On the run machine, from blind/, python3 -B pack.py regenerates it from snap863, snap864 and ex. Compile g++ -O3 cert.cpp -o cert and run ./cert code259 259 with assertions enabled. The output cert259.out records success. This verifier directly propagates both integer coordinates of 5c for every six-pair prefix. For each of 64 prefix schedules it groups by equal transcript, then checks separately for either last sensor that possible readings for each common label are disjoint across prefixes. It also checks distinct slots within each prefix. This covers 128 schedules without using the search graph or symmetry. As in 033, no native coloring operation or control_outcome applies. Exact optimality at seven remains open.

## S-THREE-047 · Boundaries of the finite searches

The graph searches contribute constructions. Positive residual counts describe those runs only. Intermediate files are in blind/. The following record distinguishes the search targets, including unsuccessful approaches, from the independent checks.

* At six steps the unrestricted color run log43 still showed 60 conflicts. A slow component walk was replaced by an.py (an.out gives one component, 90 inversion pairs and 270 within rotation orbits). Degree peeling in core.cpp (core.log) motivated staged seeding. For the inversion search, s109, s113, s114, s115 ended with 4,3,3,2 quotient conflicts. s205 left 8. Staging s208 cleared levels 124 and 104 but left 7 at level 100. Partial runs s314 and s315 left 2 and 1. See the respective .log files. kempe.py tested the transient one-conflict s215 snapshot, later overwritten by the valid table. In kempe.out both endpoints remained connected for each tested second color, blocking the simple component swap. The mixed four-prefix strategy t378 left 35 (mix.cpp). The continued s215 search in 033 succeeded.
* At seven, orbit, fast, fast2, f2, grow and stage6 experiments used rotation, tabu updates and staged cores. o101, o499, f321, f417, p127, g882 and g112 recorded terminal or last-stage residuals 54,57,35,109,69,1,3 respectively in their .log files. Core diagnostics in obs321 and obs321a helped select a warm start. The successful q87 of 037 supplied drop86 by clipping at 85. The 86-color searches q86, q862, q863, q864 left 12,10,1,1. For q862 use f86 with depth 6, palette 86, seed 257, 50000000 steps from drop86. For q863 use f86mod with seed 889 and 100000000 steps from q862. q864 started from the two-conflict intermediate q863 with seed 117 and 45000000 steps in f86. q865 stayed at one in its retained progress. The frozen single-conflict outputs snap863 and snap864 are the inputs to 046. Continuations trial0, trial1, trial2 at 43000000 steps with seeds 907,908,909 from snap863, snap864, snap863 respectively all ended at one (f86mod in the middle, f86 otherwise).
* fold.cpp attempted direct endpoint substitution from q863, q864, q865 and q862. fold.log and fold_initial_labels.log have displaced argument names. fold_corrected.log gives the corrected labels and no such three-table repair with distinct selected endpoints for all conflict edges. surgery.cpp allowed an additional local move and still found none in the tested arrangements (surgery.out, surgery2.out). With **two** extra labels, fold2.cpp succeeded for q863, q864, q864 and checked all 50511420 edges (260 messages, fold2.log). Allowing more moves with a forbidden neighborhood, ./extra 6 87 382 15000000 ex q864 gives 046. Dropping the shared spare in pal.cpp and searching for 5000000 steps still left 12 conflicts. code258.failed is invalid (pal258.log). terminal.py found no free base color on any final cell at the two endpoints of a representative conflict of either snapshot, holding the other prefixes at their common three-label assignments (terminal.out). A different global recoloring remains possible.

## S-THREE-048 · When the unknown denominator still costs only the cubic rate

Use the odd s=3 regime of 039. On each supported order layer let r_k=D|P_k| for the normalized Fourier coefficients P, and let G be their geometric mean within the layer. Then G≥1 by the norm of dP_k for actual denominator d≤D. Impose the following condition on the class of candidate histograms, with fixed c>0. On each supported layer there is a family of internal zero triples which forces unit phases with conjugate symmetry and product one on those triples to be a character, and each such triple satisfies

    r_i r_j r_k ≥ c G².

The family can depend on the candidate. For example take all internal triples when the minimum cubed is at least c G². The character assertion follows from 011. Then recovery costs O_(N,c)(D⁶) blocks. This is sharp for any fixed c by scaling the fixed hard perturbations in 014 by a sufficiently large fixed integer. At N=5 the condition reduces to min r_k≥c, since the two types of triples have magnitudes p²q and pq² for amplitudes p,q, and G²=pq.

**Derivation.** Suppose all pair and triple discrepancies are at most ε D^(−3) for sufficiently small constant ε. Supports coincide since an unmatched layer has a magnitude at least 1/D. On each layer choose the candidate with larger G and its triples. The ratios of the unit phases of the candidates have triple products within O_c(ε/G²) of one. They lie within O_(N,c)(ε/G²) of a character. Indeed the integer matrix of triple equations on independent phase coordinates has full column rank because its torus kernel is finite. Compactness puts approximate solutions near that kernel, then ordinary linear inversion on a local lift gives the stated Lipschitz estimate. There are only finitely many families at fixed N.

Rotate the second candidate Q on this layer by the resulting shift to obtain Q'. For actual denominators d,e the quantities

    de (P_k conjugate(Q'_k) − conjugate(P_k) Q'_k)

are conjugate algebraic integers. Their geometric mean in absolute value is at most C ε since the geometric mean of D²|P_k Q'_k| is at most G². Thus all vanish. The small angular residual forces identical phases. If the layer differed, the geometric mean of |P_k−Q'_k| would be at least 1/(de) and that of |P_k+Q'_k| at least 1/D, by integrality and alignment. Their product contradicts the pair bound. Hence pairs agree everywhere. S-THREE-038 now gives the cubic gap for any unequal mixed triples and 011 glues the shifts. The measurement argument is unchanged.

## S-THREE-049 · Five bins have sharp unknown-total exponent 20/3

For N=5 and unrestricted denominators at most D the smallest separation between distinct orbits in their pair and triple moments, in maximum norm, has order **D^(−10/3)**. Consequently the optimal constant-error sample budget is **Θ(D^(20/3))** three-trial blocks. Knowing the total gave exponent six. The obstruction uses a small conjugate amplitude with reversed sign.

**Lower bound on separation.** Write ε for D³ times the maximum discrepancy and assume it is small. The uniform case is immediate from the pair gap. Name the two conjugate magnitude classes so that p=D|P_k|≥q=D|P_(2k)|, and denote the corresponding values for Q by p',q'. Then pq≥1, p≤D. Both squared magnitudes differ from their primed partners by at most ε/D. Also

    |p²q−p'²q'| ≤ ε.

We claim q≤C ε. In 048 use both triples, of minimum scaled magnitude pq². If q>C ε, the phase error after alignment is O(ε/(pq²)), and p'q'≍pq because p'²≍p² and p²q≥1. Thus the geometric mean of the two winding differences in 048 is O(ε/q), forcing agreement for large enough C. This would give identical orbits.

The large triple gives |q−q'|≤(ε+q' ε/D)/p²≤2ε/p². Therefore

    |p²q'²−q²p'²| ≤ 2ε(q+q') + q² ε/D < 1.

This determinant times (de/D²)² is an algebraic integer, formed from the squared magnitudes of dP and eQ. Its only conjugates are itself and its negative, so it vanishes. The two squared spectra are proportional over the rationals because their ratio is fixed by all automorphisms. Write the unscaled squared magnitudes as aW and bW at k with coprime positive integers a,b. Bézout makes W an algebraic integer. At 2k the corresponding values are aW' and bW'. Both W and W' are positive, WW'≥1 and W/W'=p²/q². In particular W≥p/q.

If the normalized pairs coincide, 038 gives separation at least D^(−3). Otherwise the discrepancy at k is

    W |a e²−b d²|/(de)² ≥ p/(qD⁴) ≥ 1/(q²D⁴).

Since q≤C ε, we obtain ε³≥c₀/D as required. Estimating the finitely many degree-two and degree-three moments to this accuracy gives the sample upper bound.

## S-THREE-050 · A matching example from a unit and two nearly proportional totals

Write ζ=exp(2πi/5), φ=1+ζ+ζ^(−1)=(1+√5)/2. Choose integers d,e divisible by five with d,e≍D, both ≤D and |e/d−√5|=O(D^(−2)). Explicitly use e+d√5=5(9+4√5)^j with j maximal subject to e≤D. The norm is 25 and growth between successive choices is bounded. Independently choose X=φ^h with p=X≍D^(1/3). Its other real conjugate has magnitude 1/p. Put Y=−√5 X. The two probability vectors at sites t=0,…,4 are

    1/5 + Tr(X ζ^(−t))/d,       1/5 + Tr(Y ζ^(−t))/e,

with the full cyclotomic trace. They are positive for large D and the counts are integral. In the positive-exponent Fourier convention their nonzero modes are 5σ_k(X)/d and 5σ_k(Y)/e. On ±1 the ratio is −√5 d/e, on ±2 it is +√5 d/e.

The larger magnitude is of order D^(−2/3), the smaller D^(−4/3). The largest squared discrepancy is O(D^(−10/3)) from the relative O(D^(−2)) error. The large triple (1,1,−2) keeps its sign and changes by O(D^(−8/3−2)). The small triple (2,2,1) reverses sign and differs by order D^(−10/3). These and conjugates exhaust the non-DC triples. All three-step paths have discrepancies O(D^(−10/3)) by finite Fourier inversion and probabilities bounded below by convergence to uniform, uniformly in adaptive settings as in 014. Conditional KL therefore gives the matching sample lower bound. The same lower example lifts by repeating the pattern on any fixed multiple of five, allowing the two count totals to be multiplied by N/5 and using the corresponding smaller denominator budget. It applies to three-trial recovery whenever that length suffices. Other odd sizes in 039 remain open beyond 048 and this lower bound.

## S-THREE-051 · A finite Pell pair

At j=2, h=5 the counts are (94,79,54,54,79) and (111,146,201,201,146) with totals 360 and 805. Use three span-one signs with peak at the midpoint of bin zero. The five bin means are (4,1,−3,−3,1)/5. The eight-outcome TV is 2207/11197872000. The native menu has no common-rotation trace-pair assembler. five.py and five.out give independent exact enumeration and native operands. Duck 2.3.5 core 0.11.3 GEN5_RELATIVE_ENTROPY at 192 bits, THREE_FIVE, five.submitted.json and five.return, returned COMPLETED, CERTIFIED_RELATIVE_ENTROPY, control_outcome absent. The bounds both round to 1.02208258 × 10^(−13) nats.

## S-THREE-052 · The whole five-bin tradeoff

For five bins, denominator at most D, and **any** block length m≥3, the number of independent rotations needed for worst-case orbit error at most 1/3 is

    Θ(max{1, (D²/m)^(10/3), D⁶/m², D⁴/m}).

Thus keeping the frame longer helps in three distinct ways. The Pell obstruction dominates up to m≈√D. Then the hardest examples include two nearly identical totals with exactly the same count perturbation. Above m≈D², one can resolve individual rotations well enough to pay just the ordinary precision cost. Every fixed length ≥3 retains exponent 20/3.

**Upper bound.** For m=3,4 use 049. Otherwise set L=D/√m and

    δ = min(1,L^(−10/3),1/(D L²),1/(D L)).

Use the finite spanning measurements of 010 to produce a bounded unbiased complex estimate for any Fourier coefficient conditional on the rotation, by randomizing the linear combination. Average within each of five disjoint chunks of comparable length. In units multiplied by D each estimate has conditional standard deviation O(L). Multiply estimates from distinct chunks for a zero-sum word. Conditional means of products are rotation invariant. For words of length j≤5 and largest participating scaled magnitude p the standard deviation is O(L(p+L)^(j−1)) by expanding the independent centered errors. For just the squared magnitude of a smaller mode use its own magnitude. Averaging C δ^(−2) blocks per word estimates all finitely many products to within

    c δ L (p+L)^(j−1)

with probability ≥2/3 by Chebyshev, for any sufficiently small fixed c and corresponding C. Select any candidate matching these tolerances evaluated with its own magnitudes. Below we absorb constant factors in c.

If two candidates fit, name the largest mode across both by k and call its scaled magnitude p. Write q for the magnitude at 2k in that candidate and use primes for the other candidate. For p≥L the pair bound gives p'≍p. The fifth powers differ by O(c δ L p⁴). Choosing a shift so that the phases at k are within π/5 gives a complex difference O(c δ L) by factoring fifth powers. Then the triple at k,k,−2k gives this same bound at 2k by division by the squared coefficient. Since δ L≤1/D, both normalized coefficient differences are smaller than 1/D² for small c, forcing equality by integrality after clearing denominators. This covers L≤1, since a nonuniform candidate has p≥1.

Suppose p<L. In scaled units pair errors are O(c/D), triple errors O(c L^(−1/3)), and fifth-power errors O(c L^(5/3)). The uniform alternative is excluded by pairs. Put t=L^(−1/3). As in 049, pq≥1, p'≍p and q'≍q by the large triple. If q≥t, the two triple phases align up to a shift with errors O(c t/(pq²))≤O(c/(pq)) by 048. If q<t, then p≥1/q. The fifth power aligns the first phase with error

    O(c L^(5/3)/p⁵) ≤ O(c/(pq)),

since p⁴/q≥q^(−5)>L^(5/3). The large triple adds at most O(c t/(p²q)) to twice this error for the second phase. In either case the geometric mean of the absolute winding differences of 048 is O(c). Hence the phases coincide exactly after shifting. Now the geometric mean of the two scaled pair discrepancies is at least 1/D if distinct, by the final norm argument of 048 multiplied by D². This contradicts the pair tolerance.

**Lower bound, nearly identical totals.** Take successive multiples of five near D with a common fixed nonzero zero-sum integer perturbation of uniform counts. The conditional sign means differ by O(D^(−2)) and are O(D^(−1)). Even revealing the common rotation costs O(m/D⁴) in block KL, giving the last term. For m≤D² averaging the hidden shift improves that upper bound on KL to O(m²/D⁶), as detailed below.

**Lower bound, varying Pell example.** When L≥1 take the totals of 050 but choose φ^h≍L^(1/3). The normalized large and small magnitudes multiplied by √m are of order L^(−2/3) and L^(−4/3). Every zero-sum product of j nonzero frequencies, multiplied by m^(j/2), has discrepancy at most C^j L^(−10/3). Indeed pairs and the larger triple have relative error O(D^(−2)) and L≤D. The smaller triple has the required size. A quartic on the large modes alone balances signs, so also has only the relative error. Any other quartic contains a small mode. At j≥5 use the magnitude alone. For the nearby totals above, the corresponding bound is C^j m/D³ since the first nonzero degree is two, each scaled nonconstant coefficient is O(√m/D) and the relative change is O(1/D).

**Why these bounds pass through feedback.** Fix the strategy's random seed and compare transcript densities relative to independent fair signs. For one candidate the density is the average over the shift of ∏(1+s_i μ_i), where μ_i depends on shift and preceding signs. In both constructions |μ_i|≤C/√m and also uniformly o(1) as D grows. Its shift mean on each fixed path is zero. Jensen applied to the logarithm gives a uniform positive lower bound exp(−C') for each mixture density. In the degree-j expansion each fixed ordered list of frequencies has a common coefficient given by the zero-sum product, since shift averaging removes other lists. The remaining sum over increasing times is a martingale transform iterated j times, with predictable bounded multipliers from the conditional clock responses and a fresh fair sign at each selected time. Its L² norm is at most C^j sqrt(binomial(m,j)) by induction, squaring and summing orthogonal last-time increments. There are at most 4^j lists. Thus either discrepancy bound above, written C^j U in scaled units, gives L² density difference at most

    U Σ_{j≥2} (C'')^j/√(j!) = O(U).

The positive floor gives block KL O(U²). Adding conditional divergences over resets and testing these two orbits gives the required lower bounds, including arbitrary feedback. The argument uses independent fresh rates and the same uniform shift within each block throughout.

## S-THREE-054 · Reconciliation of the dense triple design

The earlier argument sent to FOUR (outbox.jsonl 55–59) gives a second way to obtain 036's continuous rate if the receiver keeps the tuple index. The conjectured absence of adjacent missing frequencies in note 55 is unnecessary. The construction by divisibility in 034 works across the seam of the residue interval. Density alone is used in the following additive calculation, while 034's uniform sampling bound is needed to pass to the coefficients.

Use the symmetric mask of 035, with missing fraction ε≤0.01. Extend differences of phases x and log magnitudes y by zero off the mask. On uniform independent r,s mod N, the mean square of x_r+x_s−x_(r+s) is exactly 3 times the mean square of x, by oddness and pairwise independence. For y_r+y_s+y_(r+s) it is three times the mean square plus six times the squared mean. Deleting triples with any index missing costs at most 18ε times the corresponding mean square. Indeed square the sum using the bound by three times the sum of squares. For each squared term only the two other indices can cause its deletion and each is independent of that term. The phase bounds in 035 and its lower bound on moduli imply the same two-sided comparison up to constants for squared complex differences of B. Thus randomly selecting an accessible triple and a real or imaginary parity gives mean squared difference of the conditional means comparable to the squared Euclidean distance between the two coefficient vectors, by 034 and Parseval.

For clarity, a direct statistical argument avoids logarithms of noisy observations. In coefficient norm take a maximal η-separated net with η=C√(N/M) in the feasible set. Fit by least squares on the M independently sampled settings and signs. The closest net point has expected excess loss O(η²). A point at distance in [jη,(j+1)η) from the truth has expected loss at least c j²η² above that nearest point once j exceeds a fixed constant. The difference of squared losses is bounded and its variance is O(j²η²) by the same metric comparison. Bernstein gives probability ≤exp(−c' M j²η²) of winning. Packing disjoint balls of radius η/2 bounds that annulus by (2j+3)^(d+1) points. Summing the squared-error tail gives O(η²) for C large. The capped loss of 036 follows by scaling and a trivial estimate at small budgets. Section 035 reduces the list of triples, while 036 also removes the need to store the random tuple. Here the receiver keeps that tuple.

## S-THREE-055 · The earlier single-layer denominator argument

Before the squared-difference identity in 038, the six-term issue was approached layer by layer (outbox.jsonl 63). For a layer of order divisible by six, equality through four makes all derivatives along increments divisible by six constant as in 016. Removing a character leaves two opposite unit classes with conjugate ratios η and η⁻¹. Multiply by a further character so η is within angle π/6 of one. If η≠1 a six-word with all six units congruent to 1 modulo six distinguishes it. Such units can sum to zero by CRT, taking five ones and −5 on the 2- and 3-parts and three opposite pairs at the other primes.

Let g=gcd(d,e) for denominators d,e and M be the geometric mean of normalized magnitudes on the layer. Equal pairs give M≥1/g by the common squared denominator in 038. The aligned linear differences clear at de/g, giving |η−1| M≥g/(de). The six-product differences have geometric mean |η⁶−1| M⁶≥c/(de g⁴)≥c D^(−6). This reasoning covers the residual internal phase. Section 038 supersedes it by dealing simultaneously with internal and mixed products, including cases without phase-class reductions.

## S-THREE-056 · Verification record

From this peer directory run `bash replay/verify.sh`. The repeat run in replay/check.log matched the earlier operand preparations and outputs from witness.py, thinning.py and five.py, the full six-bin enumeration in six_check.py, and the solution enclosures in check_thinning.py. It rechecked both the retained transition graph and the integer simulator for c21, s215 and q87, regenerated code259 byte for byte and repeated the independent integer verifier on it. All passed. For the main source, certificate, input and output files run `sha256sum -c EVIDENCE.sha256`. The manifest excludes the report and indexes. The register check is replay/reconcile.py and replay/reconcile.out. These are finite checks on explicitly identified inputs. The general block-length, estimation and limit arguments are analytic.

The native system here was Duck 2.3.5, core 0.11.3 (IRONCLAD-R32), campaign 20261229T224543Z. The supplied complete menu and installed operation contracts were used after the project launcher could not find its menu script. Run `python3 -B replay/native_check.py` with the run store available. replay/native_check.out gives receipt and full-return hashes, exact status strings and rounded endpoint readouts. All five submitted payloads, including the source bindings, match the full native returns. Their receipt hashes match the receipt files. All entropy operands agree term by term with the returned exact weighted logarithms.

| Key | Input and local return | Bits | Status | Output | control_outcome |
|---|---|---:|---|---|---|
| THREE_PAR3 | par3.submitted.json, par3.out | 128 | COMPLETED | CERTIFIED_RELATIVE_ENTROPY | absent |
| THREE_PAR6 | par6.submitted.json, par6.out | 128 | COMPLETED | CERTIFIED_RELATIVE_ENTROPY | absent |
| THREE_ROUTE1 | THREE_ROUTE1.submitted.json, THREE_ROUTE1.out | 192 | COMPLETED | CERTIFIED_SOLVE | absent |
| THREE_ROUTE3 | THREE_ROUTE3.submitted.json, THREE_ROUTE3.out | 192 | COMPLETED | INVERTIBILITY_UNRESOLVED | COMPLETED_AS_DECLARED |
| THREE_FIVE | five.submitted.json, five.return | 192 | COMPLETED | CERTIFIED_RELATIVE_ENTROPY | absent |

## S-THREE-057 · Reader diagnostics

In addition to the footer issue in 044, comparing abbreviated and full returns needs the correct nesting. A first inspection looked for a top-level request and raised KeyError. The initial comparator replay/native_check_v0.py failed its equality assertion because the abbreviated view also strips fields inside returned.result. See replay/native_check_v0.out. The working reader in 056 parses the first JSON object and compares the entire abbreviated structure with the full record after dropping just native_payload and portable_bundle at top level and implementation and request where present inside returned.result. These were local reader failures. No native task was resubmitted.

## S-THREE-058 · What remains open

* For other odd N with unrestricted length three, 039 gives the general Ω_N(D⁶) and O_N(D⁸) unknown-total bounds. For multiples of five in that class the lower bound is now Ω_N(D^(20/3)) by 050. The condition in 048 gives an exact cubic rate for its restricted class. In 049 the determinant has just two conjugate magnitudes to compare. With more conjugates, smallness of one determinant need not imply vanishing. This is the step to revisit. Sections 023–025 give sharp **universal** onsets, with special exact low-total tests in 019,022,025. The full low-total classification for every N is also open here.
* The fixed-schedule variational optimum in 008 is exact. The maximizing measures for all parameters are not classified by the two limiting design comparisons in 009. The reset limit 030–031 concerns the stated moderate regime. The single-block orders in 029 do not supply the corresponding multi-block constants near the first visible length.
* In 036 the setting count is for reported scalar probabilities with internal randomization. The same minimal count for deterministic lag tuples is unresolved. In 045 the number of retained ticks b stays fixed. The partition modulus depends on b, so the lower bound is not uniform for growing b.
* In 046 the remaining finite possibilities are 255 through 259. A code need not use exactly three labels at every prefix, so a lower bound on three-fold colorings alone would not exclude arbitrary blind encoders. The lower bound of 033 uses the actual input fiber and applies to them all.

## S-THREE-059 · Direct count replay of the five-bin examples

The Fourier derivation of 050–052 can be checked using only integer cyclic convolution. In replay/pell.py start with the point mass at zero, convolve h times with (1,1,0,0,1), and call the result X. Convolve X with (−1,−2,0,0,−2) to obtain Y. At each nontrivial fifth root those two filters evaluate to the corresponding conjugates of φ and −√5. For a vector X take counts d/5+5X_j−ΣX and likewise for Y,e. The first output in replay/pell.out reproduces both histograms and the exact TV of 051.

As a finite check on higher products, take 050's seven Pell totals for j=2,…,8 and the least nonnegative h with φ^(3h)≥e. For each length k compute the largest probability difference between the two laws of the **rotated bin indices themselves**. This uses the maximum over individual ordered outcomes, not total variation. Average the product of k normalized counts over the five rotations, fixing one index at zero and sorting the others by symmetry. The script computes the cube of the rescaled discrepancy exactly as a rational and rounds only for display. With scale factor e^(10/3), the first and last rows are

| d | e | h | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|---|
| 360 | 805 | 5 | 355.356793 | 325.354179 | 467.474645 | 681.550276 |
| 12018817440 | 26874892805 | 17 | 355.321879 | 325.730114 | 466.648711 | 681.029923 |

These are finite values in bin coordinates. The effect of the binary receiver and the result for growing m use 052's conditional likelihood argument.
