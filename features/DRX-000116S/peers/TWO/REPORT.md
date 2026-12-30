# TWO · What one extra tick or one more digit lets a clock observe

**One additional tick can save a factor of order N² in the number of trials.** This occurs on infinitely many actual carry diagrams from the rotation problem in DRX-000115R. It also occurs in the continuous histogram problem left open in DRX-000116. In both cases a pattern repeated q times is hard to see at every lag below the prime q. The moment the lag reaches q, the repetitions line up. On the carry diagram, simply changing the order in which labels are encoded can recover the missing information without waiting that tick.

A concrete example uses the rotation from (8,1). There are 285 carry states, with 65 fractional groups. A binary comparison on the group sensor must distinguish two populations each distributed evenly over 13 labels. Its largest probability difference at lags 1 through 12 is 4/845. At lag 13 the difference is 4/5, **169 times as large**. With a second order available, lag one alone gives 634/845. These are exact contrasts on one sensor. Sections 021–024 show how the same phenomenon changes the worst-case trial count for the whole population.

### Three questions resolved together

1. **What does the observer lose by shortening the wait?** In 116/ONE-355, retained as open in 116R/R-FOUR-234, the reader gets a fresh random phase and rate for each trial. For odd N bins, maximum lag K and M trials, 005–006 give a finite optimization for the leading minimax risk A(N,K)/M whenever (A/M) log(2N) tends to zero. At every lag k a single offset gcd(N,k)/(4N) simultaneously maximizes all the Fourier weights, followed by known cyclic shifts. For K a fixed positive fraction of N bounded away from half, and M/N² tending to infinity, 019 gives a sharp criterion for risk O(N²/M). The fourth smallest odd prime absent from N must stay bounded, and eventually N must have no prime proper divisor above K. For equally spaced atoms the fourth becomes the third (020). This change comes from integrating across each bin. The rotation norms themselves guarantee the three needed absent primes.
2. **What if the phase origin is forgotten between pairs of ticks?** A fresh common shift in each pair leaves squared Fourier magnitudes. Now a change of just one in the largest allowed integer digit changes which grids are hard. At N=nq, fixed odd n>1, growing prime q, lag limit q−1 and fixed failure probability, the sharp exact-recovery costs for the digit experiment of 042,048 are below. The explanation is an integer constraint on how much two autocorrelations can differ outside a repeating pattern. Sections 044–058 and S-FOUR-035,038–039,043–045,054–056 give the construction, rigidity argument and matching bounds. This is a specific recoding of selected groups with unused mass pooled at zero.
3. **How much can a single fixed duration experiment reveal?** The 2K calibration bound of 116/ONE-306 applies to the leading folded profiles. The review 116R/R-TWO-058 explicitly leaves the other duration information available. In 025–035, with K≥3 bins, a single preparation of two nonuniform smooth reference clocks recovers any continuous unknown rate density from all exact duration probabilities. Higher even powers of the same local difference return 2K independent weighted sums, which can be inverted point by point. One continuous nonuniform reference in a single preparation is insufficient by an exchange symmetry, while two preparations of that one reference suffice. The count changes again with jumps in the reference (037) or a piecewise polynomial unknown (039). Here K counts bins, independently of the lag notation above.

| Digit values, fixed alphabet | n prime | n a higher prime power | n with at least two distinct prime factors |
|---|---:|---:|---:|
| 0,1 | N² log N | N² log N | N⁴ |
| 0,1,2 | N³ | N⁴ | N⁴ |
| 0 through m, m≥3 | N⁴ | N⁴ | N⁴ |

The entries are orders up to constants for the fixed assignment in 048. See 055 for failure probability and growing m. At n=9, the raw autocorrelations of two distinct three-level laws differ by exactly four unit entries after removal of a periodic array. This is the smallest possible nonzero absolute departure. The same extremum holds for infinitely many cofactors by 056 and the finite certificates of 058. At prime n, the same three levels force a squared departure at least proportional to N. A nonintegral field norm explains that difference (052).

### What is shared, and what is measured

The label assignment matters twice. Section 023 switches orders on the unpaired carry grids, with the observer receiving a single equality bit. In the separate experiment with a hidden common shift, the table above keeps the same one-outer-bin assignment throughout. FOUR/REPORT.md §§062,069–071 changes that assignment once at manufacture. At N=15q with enough single squares, reassigning O(log N) labels already restores order N²m² log(N/δ) for fixed m. The table and the rerouting result answer different design questions. The initial large-atom argument in §§067–068 had a scaling error, so this comparison uses the corrected chain construction.

The reviewed square response (1,−2,1) supplies both the missing direction after unpaired carry projections and a local perturbation invisible to a short linear stretch of the clock kernel. The first use needs the corrected span <2 in 115R/R-ONE-011. The second gives a lower bound in the original rate experiment (011). The atom and histogram models then separate by one prime in their criteria. Paired readings with a hidden shift and exact run durations use different operations on the same underlying rates. We track these separately because a setting count, a number of independent trials and a sequence of exact probabilities pay for different resources.

Read 001–004 for the carry inverse, 005–020 for lag costs, 021–024 for the return to rotations, 025–041 for duration calibration, and 042–058 for common shifts. IDs without a run prefix in these ranges refer to S-TWO in DRX-000116S. The full evidence map and reproduction notes follow the derivations.

## The starting observation

A receiver can recover all N carry frequencies from **N−1 equality probabilities**, even when each trial sees only a single projection of one fresh carry. Just **h−1** of these probabilities use the sum sensor. Both counts are minimal. With M independent trials the same fixed settings attain the optimal order of squared error for populations within a factor 3/2 above and 1/2 below uniform. This joins the missing pairings of 115R to the clock of 116. The new operation is a known relabeling of a sensor bin as a clock rate. It requires access to the bin inside the sensor. The observer gets one bit and knows the setting.

## S-TWO-001 · An atomic clock code

Use 116/ONE-338 (116R/R-TWO-066). Assign m categories to rates i/m, 0≤i<m. With V uniform independent, return equality of the half labels of V and V+k i/m+δ mod 1. The conditional probability is H(k i/m+δ), H(t)=|1−2{t}|. Take aligned δ=0 for 1≤k≤floor(m/2) and quarter δ=1/4 for 1≤k<m/2. These are m−1 settings. At even m the Nyquist reading is **aligned**, reversing the midpoint choice of 116/ONE-339. Quarter there would always give 1/2.

Write C,S for real and imaginary parts of the positive-exponent discrete Fourier moments. Multiply aligned probabilities minus 1/2 and 1/2 minus quarter probabilities by π²/4 respectively. By the absolutely convergent triangle series in ONE-338 these become

    Σ (C_jk / j²),       Σ (χ₄(j) S_jk / j²)

over positive odd j, χ₄(j)=sin(πj/2). Indices reduce modulo m by even or odd reflection. Zero-frequency values C₀=1,S₀=0 are known, as is S at even Nyquist (zero). Thus subtract known terms and invert I+T. The tail has maximum absolute row sum ≤π²/8−1. Its Euclidean norm is ≤Σ odd j≥3 j^(−3/2) ≤3^(−3/2)+1/√3<1. Indeed in full cyclic coordinates multiplication by j has ≤gcd(j,m) preimages, and restriction to even/odd vectors with known coordinates projected out is contractive in that norm. Folding duplicates a coordinate at most twice. This handles composite grids including aliases to zero where the atomic cosine is one. Fourier inversion gives absolute category error ≤K times the largest probability error and squared Euclidean category error ≤K/m times summed squared probability errors, for an absolute K by Parseval. These are exact finite linear systems with rational H entries. No density or jitter is required.

## S-TWO-002 · Three grids reach two lower bounds simultaneously

Take coprime integers a>b>0 of opposite parity, q=a+ib, U=conj(q)/q, S the open centered unit square. Carries are (US+S) intersected with Z[i]/q (scaled lattice). Write h=a²+b², L=2a(a+b)−1 and N=2L−1. Use 115/TWO-08,09,11,13,18 as reviewed in 115R/R-ONE-009,011,013,018. Each of x,y has L labels. In the bipartite graph of labels, states are edges. The h components are fractional groups of at most six edges. Each diagonal label x+y belongs to a unique group since equal sums imply difference r(1−i) with r(a±b) integral, hence r integral. All laws here refer to one common population.

* Encode all x labels on L atoms.
* Omit the lowest y in each component. Encode the remaining L−h labels separately and all omitted ones together on L−h+1 atoms.
* Select the h−1 sums at lower-left corners of occupied unit squares. Encode these separately and pool every other sum on one further atom, giving h atoms.

Use increasing labels starting at 1/m on each grid, pooled rate zero, wrapping the final x rate to zero. This costs (L−1)+(L−h)+(h−1)=N−1. The omitted y weights follow locally from the x total minus retained y weights. For each component the invisible changes at fixed margins are exactly combinations of alternating square changes by TWO-09. The selected sum response to a square starting at s is (1,−2,1) at s,s+1,s+2. Starts are distinct by the preceding integrality and center diameter <√2. Their span is <2 by Cauchy–Schwarz, using the correction 115R/R-ONE-011 to TWO-11 (36/25 at (4,3) exceeds √2). Thus coefficients from residual sums are R(s)+2R(s−1), absent starts read as zero. This gives full rank. Equivalently the retained x,y,sum incidence system is block diagonal with square invertible blocks of order ≤6 (full rank and exactly N rows). Cofactors bounded by 5! and integer nonzero determinants give a uniform inverse bound in both maximum and Euclidean norm. No estimate of a pooled mass is divided among groups.

Fewer than N−1 fixed scalar probabilities leave a zero-total perturbation at an interior law. Even allowing all possible x-only and y-only probabilities leaves h−1 square directions, so at least h−1 additional sum settings are necessary. These dimension statements concern exact linear observations. The designs read one projection per sample, without matching records across samples.

## S-TWO-003 · Sampling cost

For 1/(2N)≤p_i≤3/(2N), loss NΣ(p̂_i−p_i)², the minimax risk is Θ(min(1,N²/M)). Give each setting floor(M/(N−1)) fresh independent trials when M≥N². On each grid the variance sum is O(mN/M), hence the squared category error in expectation is O(N/M) by 001. Only three grids feed the bounded inverse in 002. Euclidean projection to the simplex cannot increase distance to truth. For smaller M report uniform. The upper bound O(N²/M) for large M also holds for arbitrary laws.

For the lower bound transfer 116/ONE-340 and 116R/R-TWO-068 directly to the N carry labels. Pair labels with masses (1±εθ)/N, independent fair signs per pair, leftover 1/N. Given the past let a_i be any binary channel probabilities and b their uniform mean. Flipping one sign changes success by 2ε times its pair difference divided by N. For ε≤1/2 output probabilities are ≥half their uniform counterparts. Bounding divergence by chi-square and summing over flips costs ≤32ε²/N since summed squared differences ≤2Nb(1−b), with constant channels contributing zero. Chain over M, average over pairs, and choose ε=c min(1,N/√M) for small absolute c. The square-root divergence bound gives average total variation ≤1/2. Thus a constant fraction of signs are misordered in expectation, each costing ≥2ε²/N in loss. This includes adaptive binary channels with independent fresh draws. The permitted grid lag is O(N) and setting count measures distinct probabilities, separately from trial count.

## S-TWO-004 · Exact 21-state check

Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_RANK, 256 bits, U345 (2,1), normalization row included. TWO_GRID_FULL returns EXACT_RANK 21 on 11,7,5 atom grids. TWO_GRID_MARGINS drops the last grid and returns 17. TWO_GRID_ALIGNED drops every quarter setting and returns 11. All COMPLETED, control_outcome absent for each ordinary rank computation. Inputs and returns in build.py, operands.txt and {FULL,MARGINS,ALIGNED}.submitted.json and corresponding .return. Retained 115/TWO/probe.txt lines 2–22 supply the carry order. Python prepares rational operands for the new sensor mapping, absent as a single menu operation. The project capabilities launcher lacked CURRENT_REVISION/capability_menu.py. Used the supplied complete 00b menu and MODULAR.md contract.

## S-TWO-005 · Intermediate span, sharp small-error law

The open question 116/ONE-355 (116R/R-FOUR-234) asks how much trial count can be saved by allowing longer waits. Here is a finite design formula giving the **leading constant** for every intermediate span in the high-precision regime. Unlike the preceding carry experiment this section uses the original continuous histogram exactly. The formula treats even the arithmetic dependence on the allowed lags.

Let N≥3 be odd, 1≤K≤floor(N/2), density heights 1+x_i with |x_i|≤1/2 and Σx_i=0, loss ||x̂−x||²=Σ(x̂_i−x_i)²/N. Use M independent fresh rates and uniform phases, with binary half-label pairs at chosen integer lags k=1,…,K and arbitrary offsets t, possibly adaptive. As in 116/ONE-345 and 116R/R-THREE-015, the first half label is a fair bit independent of equality by phase translation through half a turn. Thus equality Y is sufficient. Put

    a_i(k,t)=N∫_[i/N,(i+1)/N] H(ku+t)du − 1/2,
    P(Y=1)=1/2+〈a,x〉,     〈a,x〉=Σa_i x_i/N.

In the orthonormal Fourier basis e_r(i)=exp(2πiri/N), define w_r(k,t)=4|〈e_r,a(k,t)〉|². For the uniform-offset benchmark, with sinc(z)=sin(z)/z,

    ∫₀¹ w_r(k,t)dt=(16/π⁴) Σ_{j signed odd, kj≡r mod N} sinc²(πkj/N)/j⁴,
    A(N,K)=min_{q on (k,t)} Σ_{r=1}^{N−1} 1/(E_q w_r(k,t)),   R=A(N,K)/M.

Zero denominators cost infinity. For k=1 every nonzero residue has an odd representative and positive weight. The benchmark weights follow by integrating the Fourier series of H (coefficient 2/(π²j²) at signed odd j) over each bin. Averaging t kills cross terms and diagonalizes 4 E[a⊗a]. Alternatively integrate the piecewise quadratic a_i products exactly with knots at −ki/N and 1/2−ki/N modulo one. The resulting real matrix is rational and circulant. For A use the full offset-dependent weights. Their attainable means form the compact convex hull of K piecewise quartic curves in (N−1)/2 dimensions by conjugacy. At most (N+1)/2 support points suffice by eliminating affine dependencies. For λ_r=E_q w_r>0 a design is optimal iff Σ_r w_r(k,t)/λ_r² ≤ Σ_r 1/λ_r for all (k,t), by directional derivatives toward the vertices. Equality holds on its support.

**Result.** The adaptive minimax risk D satisfies

    D ≤ min(1/4,R),     D=(1+o(1))R whenever R log(2N)→0.

The asymptotic is uniform in K, including fixed N with M→∞. Below we also give finite bounds. In particular the answer at small error only requires computing A once for each (N,K).

**Upper bound.** Draw (k,t) from an optimal q and add kJ/N to t for an independent uniform cyclic index J, independently each trial. This cyclically shifts a, preserving w and diagonalizing its averaged outer product. Let B=4 E[a⊗a] on the zero-mean space. Estimate by averaging 4 B⁻¹a(Y−1/2). Its expectation is x. Since (Y−1/2)²=1/4, its single-trial second moment matrix is B⁻¹. Thus risk before projection is exactly (tr B⁻¹−||x||²)/M. Projection to the admissible box in the zero-mean space can only reduce loss. The constant estimate zero costs ≤1/4.

**Lower bound with explicit cutoff.** Use real sine/cosine orthonormal coordinates. Choose v>0, 0<d<1/2. Let q* minimize A and set Λ=B at q*. Use the centered Gaussian density g with covariance V=(v/A)Λ⁻¹ on the zero-mean space. Every height perturbation has variance v by cyclic symmetry. Let F be one up to max|x_i|=d/2, decrease linearly in this maximum to zero at d, and remain zero. With P=2N exp(−d²/(8v))<1, use prior gF²/Z, Z≥1−P. This prior has cyclic symmetry and compact support. For each real unit Fourier basis direction e, |∂_e F|≤2√2/d almost everywhere and the derivative vanishes in the inner box. The prior score's directional second moment obeys

    J_ee = (4/Z)∫ |∂_e(F√g)|²
         ≤ [2(A/v)λ*_r + 64 P/d²]/(1−P),

by the square inequality and the Gaussian score identity. Piecewise linear cutoffs suffice by one-dimensional integration by parts. Here λ*_r are eigenvalues of Λ.

For any adaptive experiment let q be its expected proportions under this prior. Conditional score increments have mean zero. Their squared contributions add, with conditional information a⊗a divided by p(1−p), p=P(Y=1|x,past,setting). Since |a_i|≤1/2 and max|x_i|≤d, this is bounded by 4a⊗a/(1−d²). Settings chosen from history contribute no score at fixed history. Average the resulting information bound over cyclic coordinate shifts. This shifts t by multiples of k/N. The shifted average is diagonal in Fourier coordinates with entries bounded by M E_q w_r/(1−d²). Aliases in a single residue can interfere at fixed t, which is why the optimization retains t.

For clarity, integration by parts gives E[(x̂−x) scoreᵀ]=I for the joint prior and transcript score. Subtracting the linear regression on that score gives error covariance at least the inverse joint information in second-moment order. Its trace is bounded below by the trace inverse of the cyclic average by convexity (each directional inverse quadratic form is a supremum of affine functions). The prior score and experiment score are orthogonal and prior information is cyclically invariant. Thus

    D ≥ Σ_r [ M E_q w_r/(1−d²) + (2A λ*_r/v + 64P/d²)/(1−P) ]⁻¹.

For the asymptotic take v=√(R/log(2N)), d²=32v log(2N/v), eventually <1/4. Then P≤v⁴, and λ*_r≥1/A. The last constant term can be absorbed in the λ*_r coefficient since Aλ*_r≥1. The denominator vector is bounded by a positive combination of two design vectors, with total weight

    W = M/(1−d²) + A(2/v + 64P/d²)/(1−P).

Its normalization by W is feasible, so D≥A/W. Since W/M→1 this yields the claimed leading constant. Taking d=1/4 and v=c/log(2N) with sufficiently small absolute c gives the all-sample bound D≥c' min(R,1/log(2N)). The remaining discrepancy for larger errors is at most logarithmic. The benchmark using only uniform offsets cannot silently replace the optimized design.

**S-TWO-007 · Derivation correction.** The initial trial formula averaged over continuous offsets. Cyclic symmetry alone retains alias cross terms. The final design optimizes over actual offsets before random cyclic translation. A second issue with an isotropic box prior is its information cost of order N even in a single weak direction. Allocating covariance proportional to inverse optimal information removes this loss at high precision.

## S-TWO-006 · One best offset at every lag

The continuous design in 005 reduces exactly to K columns, with a single offset per lag plus cyclic shifts. For lag k set g=gcd(N,k), D=N/g. Every mode's weight is maximized at

    t_k=1/(4D).

This extends the quarter-bin choice of 116/ONE-344 to **simultaneous information optimality**, including noncoprime lags. There is no offset tradeoff between modes.

Each w has period 1/(2D) because shifting t by 1/D permutes bins cyclically, and adding 1/2 negates the centered row. Reflection t↦−t reverses bins. Thus all w are symmetric about 1/(4D). On [0,1/(2D)] each a_i is quadratic, since a primitive of H is piecewise quadratic and its moving endpoints meet knots only on the period grid. Each w is therefore a quadratic in (t−1/(4D))² with nonnegative leading coefficient (squared modulus). Its maximum occurs at midpoint or endpoint.

For nonzero r not divisible by g the weight vanishes identically. Otherwise kj≡r has exactly one odd class j=j₀+2Dℓ. Replace r by −r if needed to choose 0<j₀<D. The Fourier coefficient of a has terms

    [2N/(π³ k)] exp(πikj/N) sin(πkj/N) exp(2πijt) / j³.

The first exponential and sine are constant on the alias class, with nonzero product. At t=0 the remaining sum is Σ(j₀+2Dℓ)⁻³, strictly positive by pairing ℓ≥0 with −ℓ−1. At t_k remove a common phase and multiply summands by (−1)^ℓ. Each pair ±ℓ for ℓ≥1 had negative sum, so switching odd pairs strictly increases the real sum. Hence the midpoint wins strictly on active modes.

Consequently write b_kr=w_r(k,t_k), A=min_q Σ_r 1/(Σ_k q_k b_kr) for K ordinary lag probabilities. A candidate design certifies its own optimality by checking just K inequalities of 005. At K=1 the midpoint is the quarter-bin design. At larger K using a grid tied to N alone ignores the shortened period structure of the rate bins when g>1. For odd g the offset 1/(4N) is generally different from 1/(4D).

## S-TWO-008 · A fourth of the trial count, then an arithmetic split

For every fixed K the leading risk constant admits a much smaller limiting design. As odd N→∞ take M/N⁶→∞ at **any speed**. For K=1,2,3 respectively the adaptive minimax risk divided by N⁶/M tends to

    4/3,
    1/3,
    (1/3) min_{0≤t≤1} [ (8/9)/(1−t+ut) + (1/9)/(1−t+wt) ],

where (u,w)=(0,81) if 3 divides N and (196/9,1/9) otherwise. Use the third formula along each subsequence. Here t is the limiting fraction assigned to lag three. The change at lag two is uniform, while the value of the third tick depends on the divisibility of the bin count. All three have risk order min(1,N⁶/M) at arbitrary sample sizes. More generally the constants below work for fixed K on each odd residue class modulo lcm(2,4,…,2K).

**Derivation.** Let P be the first power of two exceeding K. For each fixed positive frequency r not divisible by P, some k≤K has r/k odd integral (take its two-part). The corresponding weight has a positive limit by the leading alias. For P dividing r no such lag exists. Write g=gcd(k,N). If g fails to divide r put c_kr=0. Otherwise choose l modulo 2k/g such that r+lN≡k mod 2k. Choose a representative of least absolute value. This is nonzero. The odd aliases are j=(r+lN)/k+2(N/g)m. At t_k their phases alternate with m. From 006,

    N⁶ b_kr → r² c_kr,
    c_kr = (16/π⁴)(g⁶/k²) |Σ_{m∈Z} (−1)^m /(y+2m)³|²,    y=lg/k.

Indeed sin(πkj/N) has magnitude sin(πr/N), and j/(N/g)→y+2m with summable cubic tails. The paired primitive has no zero for 0<|y|≤1. Constants repeat in r modulo lcm(2,4,…,2K) on this hard set.

For reference the sum equals π³(1+cos²(πy/2))/(16 sin³(πy/2)). One elementary justification starts with the finite identity Σ_{m=0}^{n−1}(−1)^m csc(z+mπ/n)=n csc(nz) for n odd. Both sides have the same poles and residues, difference entire, periodic and vanishing at imaginary infinity, hence zero. Replace the representatives by symmetric ones (odd n), set z=πy/(2n), multiply by π/(2n), and differentiate twice in y. Each absolute term is bounded by a constant times |y+2m|⁻³ for large n, so passage to the limit gives twice the sum. In particular c_1r=π²/16.

It follows that

    A(N,K)/N⁶ → min_q 2 Σ_{r>0, P divides r} 1/[r² Σ_k q_k c_kr] = C.

For the lower limit pass to a convergent subsequence of designs and keep finite partial sums. For the upper mix an optimizer with arbitrarily small fixed positive uniform mass on all lags. By 116/ONE-344 and 116R/R-THREE-050, b_1r is bounded below by an absolute multiple of r²/N⁶ throughout 1≤r≤N/2 (odd r even have order r⁻⁴). Thus reciprocal contributions after scaling are dominated by a summable constant times r⁻². Take limits and then remove the mixture. This reasoning permits lags with *zero limiting fraction* to recover modes that would be lost if those lags were deleted entirely.

The same C is the sharp risk constant without the logarithmic precision condition in 005. For any fixed finite subset of positive hard frequencies, place independent smooth compactly supported priors on their sine and cosine coordinates, all other coordinates zero. For example use scaled cos² on a symmetric interval of halfwidth (N⁶/M)^(1/4), zero at its endpoints. The finitely many perturbations together are uniformly o(1). Each prior costs O((M/N⁶)^(1/2)) information, negligible beside M/N⁶. Apply the integration-by-parts bound of 005 to those coordinates, cyclically averaging the information matrix (the prior information is scalar). By 006 actual weights are at most midpoint weights for each lag. A subsequence of expected lag proportions converges, giving the indicated partial lower sum on that subset after minimizing over proportions. Increasing finite minima converge to C by compactness and monotonicity. Upper follows from 005. For arbitrary M the same argument on the single pair r=P with a fixed small prior gives a lower bound of order 1/(1+M/N⁶). The upper uses lag one.

At K=1,2 the powers P are 2,4. On multiples of four c_2r=c_1r/4 so lag one optimizes the limiting hard modes. Summing reciprocal squares gives the first two constants. For K=3 the same P=4 applies. Among r=4m, multiples of three contribute one ninth of reciprocal-square weight. When 3 divides N the third lag misses all other modes and gains a factor 3⁴ on those multiples. Otherwise |y| is 1 on the multiples and 1/3 elsewhere, giving factors 1/9 and 14²/9. This yields the stated split.

## S-TWO-009 · Numerical checks and receipt handling

The K=1 midpoint information matrix B in ordinary coordinates is circulant with first row 4Σ_i a_i a_(i+j)/N². With J the orthogonal constant projection, solve (B+J)X=I−J. Then tr X/N⁶=A(N,1)/N⁶. Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_SOLVE at 256 bits, TWO_INFO_9 and TWO_INFO_11, both COMPLETED CERTIFIED_SOLVE, control_outcome absent for both, give respectively approximately 0.571592 and 0.683156. Exact rational outward endpoints are in trace.txt. Inputs info.py, info.txt, design.py, TWO_INFO_{9,11}.submitted.json. The .return and .full displays both cut at 12000 characters, causing a JSON parsing failure. The .raw copies from the run's native_returns directory contain the complete records used by trace.py.

The installed menu lacks a histogram-offset design optimizer and a direct transform from moving triangle bin integrals to mode weights. Independent check design.py forms the rational integrals and evaluates a floating DFT (design.txt). At N=399 the third-to-first weight ratios at r=4,12 were numerically zero and 81.00000008. At 401 they were 20.50191 and 0.110026. The former zero follows exactly from 3 not dividing 4. These finite values illustrate convergence, with the limits derived in 008. Both checks share bin integral preparation.

## S-TWO-010 · An unbounded arithmetic separation at the same lag budget

The split at K=3 grows into an arbitrarily large effect. For every sufficiently large K there are two progressions of odd bin counts, each containing arbitrarily large N. In the first the minimax risk is of order

    min(1, N⁶/(K² M)),

and in the second it is at most a constant times

    min(1, N⁶ log K/(K³ M)).

All constants are absolute, for N≥C₀K³ with large absolute C₀. One can therefore choose two bin counts with ratio arbitrarily close to one and the same K and M yet risk ratio at least a constant times K/log K in the small-error range. This also rules out a universal intermediate power interpolation in N,K alone if it ignores residues.

**Universal baseline.** Again P is the least power of two exceeding K. For r≤N/2 not divisible by P choose k=2^s the two-part of r. Then j=r/k is odd and the midpoint coefficient has magnitude at least its leading term by the positive alternating-pair sum in 006 (paired corrections alternate with decreasing size). Thus b_kr≥c/j⁴ since sinc(πr/N)≥2/π. Allocate a fixed fraction across dyadic lags proportionally to 1/k. Their inverse sum cost for these modes is at most

    C Σ_{k dyadic≤K} k Σ_{j≤N/(2k)} j⁴ ≤ C' N⁵.

Retain a fixed fraction on k=1. Remaining r=Pm cost O(N⁶/P²) by 008's uniform bound b_1r≥c r²/N⁶. These estimates apply to conjugate frequencies too.

**First progression.** Require every odd integer ≤K to divide N. The mode r=P can then only be seen by dyadic k, since gcd(k,N) must divide P. For such k, j=P/k+N(2l+1) are precisely its odd aliases. Here P/k is even and ≤N/2. Their absolute inverse cubes sum to O(N⁻³), giving b_kP≤C P²/(k²N⁶) by 006. For any offset the same bound holds. Take opposite height perturbations ±ε cos(2πPi/N) with ε a small constant times min(1,N³/(P√M)). By 005 each Bernoulli success is in [1/4,3/4] and the adaptive transcript divergence is O(Mε²P²/N⁶) by the chain rule. The two-point testing bound then gives risk at least cε². Together with the baseline this gives the first order.

**Second progression.** Put B=floor(K/(10 log K)). There exist B distinct odd primes k_m in (B,K], m=1,…,B. Indeed the largest binomial coefficient of order K is ≥2^K/(K+1). Each prime has valuation at most floor(log_p K) by the factorial floor differences, so the coefficient is ≤K^π(K) where π counts primes. Subtracting the at most B primes ≤B leaves enough. Impose N≡−Pm mod k_m for each m, plus odd parity, by simultaneous congruences. Each k_m is coprime to N, and at frequency r=Pm the alias j=(N+r)/k_m is odd, positive and below N. The midpoint coefficient again has magnitude at least the leading term. In 006 use sin(πr/N)≥2r/N and j≤2N/k_m. This yields

    b_(k_m,r) ≥ c r² k_m⁴ / N⁶.

Use half the trials in the baseline design and half uniformly among these B new lags (as design probabilities). Then the first B multiples of P cost O(N⁶/(P² B³)), and the tail using k=1 costs O(N⁶/(P² B)). Add O(N⁵) and apply the exact second-moment upper bound of 005. The second progression follows. Large moduli affect how soon such N appear. The construction is existential and does not assume frequent occurrences.

## S-TWO-011 · A carry difference gives a time lower bound

The (1,−2,1) response of a unit square in 115R/R-ONE-011 is exactly the local perturbation that a short-lag continuous triangle reader cannot see away from a corner. Partition N bins into floor(N/3) disjoint consecutive triples. In each put height deviations εθ(1,−2,1), with independent fair θ and ε≤1/4. Leave any extra bins flat. At lag k the function H(ku+t) is affine between its 2k corners. The change in probability when a sign flips vanishes on every triple with no interior corner. On a remaining triple it is at most 8εk/N² by the 2k Lipschitz bound on adjacent bin averages. Since all successes lie in [1/4,3/4], the summed divergences over single flips per trial are O(ε² k³/N⁴). With a total expected budget B₃ for the sum of cubed lags under each parameter, the same testing argument as 003 gives

    D ≥ c min(1,N⁵/B₃).

In particular B₃≤MK³, or ≤K² times total expected clock ticks. There is no logarithmic loss in this bound. The perturbations use the algebra of the reviewed carry response in the continuous histogram experiment. No identification of the two sample spaces is assumed.

## S-TWO-012 · Four primes suffice near half a turn

Now take ceil(5N/12)≤K≤floor(N/2) and gcd(N,1155)=1. Then

    D ≍ min(1,N²/M)

with absolute constants, at every sample size. This improves the sufficient maximum lag floor(N/2) in 116/ONE-340 on these grids. Here is the discrete mechanism that also controls exceptional modes.

For 1≤r≤K choose k=r, j=1. For K<r≤N/2 put d=N−2r, so 0<d<N/6. For p=3,5,7,11 set j_p=p^(1+v_p(d)) and use the smallest j=j_p. Each j is coprime to N. Let ±k be the centered representative of j⁻¹r mod N, with k positive. If k>K then d'=N−2k<N/6 and

    j d' = ±d + 2N l

for some integer l, because j is odd. Here l is nonzero since j does not divide d. It is divisible by j/p since p does not divide 2N and j/p divides d. Consequently d'≥2N/p−d/j≥(2N−d)/p>N/6, impossible. Thus an allowed lag exists. The multiplier j is below N for large N since j⁴≤1155d. For small N reduce the signed odd alias to least absolute value modulo 2N, which can only improve its size. In fact gcd(k,N) might exceed one. In that case choose the least absolute odd representative modulo 2D, D=N/gcd(k,N), as in 006. It is positive up to sign and below D. The coefficient at this alias has magnitude at least c/j³ by 006 since sin(πr/N) is bounded below and k≤N/2. Thus a plain bound gives inverse square root cost O(j³).

If j≥T, then d is divisible by the product of the smallest powers of each of the four primes ≥T/p, hence by a fixed integer ≥T⁴/1155. The number of such d is ≤1155 N/T⁴. Dyadic summation gives Σ_r j(r)³=O(N). For each positive frequency assign its chosen lag design mass proportional to j(r)³ (add masses for repeated lags). Since b≥c/j⁶, the sum of reciprocal information weights is O((Σ j³)²)=O(N²). Apply 005 and the lower bound of 011. This allocation accounts for the sinc loss even at large aliases.

**S-TWO-015 · Earlier attempt.** With 3,5,7 alone the same argument works through d<N/4, but the third moment estimate becomes O(N log N), giving an upper bound O(N² log² N/M) when gcd(N,105)=1 and K≥ceil(3N/8). The initial two-power cost estimate missed a sinc factor. The fourth prime restores summability. A preliminary argument using independent residues across distinct small primes controlled typical frequencies but did not account for exceptional ones. Nested prime powers give a deterministic count.

## S-TWO-013 · Divisible grids near the same lag

At K=ceil(5N/12), the order in 012 cannot hold uniformly over odd N. Let L≥5 grow and N be an odd multiple of P, the product of all odd primes ≤L. For sufficiently large L assume P≥L (the binomial argument in 010 suffices). Restrict attention to frequencies

    K<r<N/2,   gcd(r,P)=1.

Their number m is at least cN/√L for large L. Indeed inclusion-exclusion gives (N/2−K)φ(P)/P+O(2^π(L)), with φ(P)/P≥∏_{3≤i≤L, i odd}(1−1/i)≥c/√L by summing logarithms and bounding the square remainder. The error is negligible since P/2^π(L) grows faster than √L by 010.

No signed odd |j|≤L reaches these modes at any allowed k because ±1 misses by lag, and each larger such j shares an odd prime with P. Furthermore if gcd(k,P)>1 there is no response at all. Otherwise D=N/gcd(k,N) is a multiple of P, so odd aliases in any one mode are spaced 2D≥2L. The triangle coefficient before summing has absolute value ≤C/j². The total squared response on these m frequencies is O(L⁻³) uniformly in t. To see this, bound each absolute alias sum by its largest term plus O(D⁻²) using the spacing and the nearest representative. There are at most D reachable residues. Squaring and summing uses Σ_{j>L} j⁻⁴=O(L⁻³) and D·D⁻⁴≤L⁻³.

Use an independent smooth fixed prior on each bin variable z_i in [−1/4,1/4] with finite scalar information (scaled cos²), and set x_i=z_i−mean(z). This keeps the heights admissible. In unit real Fourier coordinates under the averaged inner product the prior information is CN per direction, because the coordinate direction has ordinary squared length N. Integration by parts as in 005 is valid on the original z box, including the unused mean direction. Sum scalar score bounds over the 2m real components, noting that p(1−p)≥3/16. Cauchy–Schwarz yields

    D ≥ c m²/(Nm+M/L³) ≥ c' min(L^(−1/2), N²L²/M).

Thus at sufficiently large M, the overhead against coprime grids is at least of order L². No prime density assumption about N is needed. Neighboring counts N+2 are coprime to 1155 for L≥11. At common lag ceil(5(N+2)/12) the same bad-grid argument holds by shortening the frequency interval by at most one. This gives an unbounded contrast between grids only **two bins apart**.

## S-TWO-014 · Every fixed positive fraction of the full grid

A more general argument extends 012 down to **every** fixed 0<c<1/2. There is an explicit finite odd Q(c) such that for odd N coprime to Q(c), K≥cN gives D≍_c min(1,N²/M). In particular this holds for all sufficiently large prime grids. In combination with 011, a positive fraction is necessary to keep the small-error cost within a constant factor of N²/M, and suffices on these grids. By 013, every fixed c<1/2 also has exceptional divisible grids, since the unused frequency interval still has length proportional to N. Thus the near-neighbor separation extends to each such c.

**Why a mode can hide only near a rational direction.** Write ||·|| for distance to an integer. Set B=ceil(2/c), choose an integer H>max(12B²,2/c,11), and let Q be the least common multiple of odd integers ≤H. If ||ay||>c for every positive odd a≤H, then y is within 1/H of a unique reduced rational on the circle with even denominator ≤B. Indeed two among 0,y,…,Hy fall in the same interval of length 1/H. Reducing the resulting approximation gives b/d with d≤H and distance ≤1/(Hd). Odd d would allow a=d. For even d, choose the odd inverse of b modulo d between 1 and d−1. Its multiple has distance ≤1/d+1/H from an integer, forcing d≤B. Distinct candidate rationals are separated by at least 1/B². In particular the approximation is unique within 1/H.

**A count across four prime powers.** For positive r≤N/2 let J(r) be the smallest positive odd j such that ±kj≡r mod N for some 1≤k≤K. It exists by k=1. Suppose J(r)>T≥Q. For p=3,5,7,11 and each s≥0 with U=Qp^s≤T, let y_U be the grid point with U y_U=r/N modulo one. It is unique by coprimality. Every odd a≤H divides U. If ||a y_U||≤c then the centered signed numerator of a y_U gives an allowed lag up to sign, and j=U/a≤T works. It cannot be zero since r≠0. Thus each y_U lies near a rational as above.

Denote its rational by b_U/d_U and its signed error by e_U. From p y_(pU)=y_U modulo one, the mapped rational and the earlier rational have distance ≤(p+1)/H<1/B². They must agree, since multiplying by odd p cannot increase the denominator. Therefore e_U=p e_(pU) exactly. Let F=lcm(1,…,B). The integer FN e_Q is nonzero because N is odd and the approximating rational has even denominator. It is divisible by p^s for all four maximal powers p^s≤T/Q, since FN e_(Qp^s) is integral. Their product is at least (T/Q)⁴/1155. The number of possible nonzero errors is consequently O_c(N/T⁴). There are only finitely many candidate rationals depending on c, and y_Q determines r. This gives

    #{r : J(r)>T} ≤ C_c N/T⁴

also for T<Q by enlarging the constant. This is a deterministic count including rare frequencies.

For r≤K use j=1. Otherwise sin(πr/N)≥sin(πc), so the midpoint coefficient for a lag witnessing J(r) has magnitude ≥c' / J(r)³ by 006. As in 012, Σ J(r)³=O_c(N). Allocate mass proportional to J(r)³. This establishes the upper bound. Q(c) is sufficient and can be large. The direct argument in 012 gives a much smaller condition near half the grid.

## S-TWO-016 · Classification with four absent primes

Fix 0<c<1/2 and four distinct odd primes p₁,…,p₄. For sufficiently large odd N divisible by none of them and cN≤K≤floor(N/2), the minimax risk for every M has the following order, with constants depending only on c and the four primes.

* If N=nq with q prime, n>1 and K<q, the order is **min(1,N⁴/M)**.
* Otherwise the order is **min(1,N²/M)**.

The first case forces 1<n<1/c. In particular a fixed odd prime-power sequence has ordinary order, whereas N=3q with q a growing prime has the larger cost below one third of N. The sharp jump can occur in **one clock tick** from K=q−1 to K=q. This uses the original bin integration of 116/ONE-355. Section 019 settles when the ordinary order persists without fixing the missing primes in advance.

### A circle lemma

For distinct primes p,q the closed set of y satisfying ||p^i q^j y||≥c for all i,j≥0 is finite and rational. Here is a self-contained argument. Products p^i q^j have successive ratios tending to one in increasing order, also after replacing either base by a positive power. Indeed log p/log q is irrational. Its nonnegative multiples form an arbitrarily fine finite net modulo one by taking repeated multiples of a nonzero small signed step from pigeonholing. Using finitely many i for such a net and then a nonnegative j approximates every sufficiently large logarithm with arbitrarily small error.

Any infinite closed invariant set has the full circle as its difference set. Take positive differences tending to zero and scale by those products to approach each positive target. Suppose the closed survivor set is infinite. Its nonempty compact set of accumulation points is forward invariant, since multiplication has finite fibers. If this latter set contains no rational, choose arbitrarily large m coprime to pq and use fixed positive powers of the generators that equal one modulo m. Intersect the accumulation set with its translate by 1/m. Their intersection is nonempty by the difference property, compact, invariant under the powers, and infinite since it has no rational and a finite forward orbit forces rationality. Repeat on the intersection m−1 times in total, each time intersecting the current set with its own translate. This supplies a full shifted m-grid, impossible in the survivor set. Thus there is a rational accumulation point. Multiply by a fixed product to strip its denominator of p,q factors. Then choose powers fixing the new rational. Scale small signed differences from this point along a subsequence of constant sign by products of those powers. The same approximation fills the circle, again impossible. Finiteness and rationality follow.

### The exceptional frequencies are exact rational directions

Apply the lemma to the first two absent primes, writing E for the finite survivor set. The generators preserve E. For primes p₃,p₄ this follows by instead taking E to be the subset surviving **all four** generators, still finite. Choose a neighborhood radius η so small that (1+max p_i)η is below one and below the minimum distance of distinct rational candidates (ignore an empty minimum). Compactness gives H such that any y surviving products with each exponent ≤H is within η of E. Indeed nested finite-stage compact survivor sets intersect to E. Set Q=(p₁p₂p₃p₄)^H. As in 014, for T≥Q and J(r)>T all y_U, U=Qp_i^s≤T, survive this finite test since every test multiplier divides U. Their nearest candidates therefore propagate exactly, and the four-power integer count applies to all modes with nonzero error. The common denominator F is now the lcm of denominators in E. More explicitly, if e_Q≠0 then the same product of powers divides the nonzero integer FN e_Q, so the tail is O(N/T⁴). The constants depend only on the fixed data. The resulting ordinary modes cost O(N²/M) by 014.

There are at most |E| remaining modes, where y_Q itself is in E. Thus r/N=b/d reduced with d|N bounded and d>1 (take 0<b<d/2). To reach such a mode start D=d. While D<N/K, multiply D by the least prime factor of N/D. At the last multiplication the previous value is <1/c. If at least two factors remained before that multiplication, its prime is ≤√N, hence D=O_c(√N). If only one remained, N=nq with n the previous value and q prime greater than K. If no multiplication was needed D was already bounded.

Take k=N/D and let j be the odd representative of bD/d modulo D of smallest absolute value up to conjugacy. Since D is odd and b/d lies strictly between zero and 1/2, its magnitude is either bD/d or (1−b/d)D. Thus sinc(πkj/N) in magnitude is bounded below by a positive constant depending only on E. At the midpoint b_kr≥const·D⁻⁴ by 006. Assigning fixed total mass uniformly to these finitely many modes adds O(N²/M) if all D=O(√N), and at most O(N⁴/M) even in the exceptional case. For the lower bound when N=nq and K<q, take r=q. Since q is prime, every allowed alias requires q|j. Summing absolute triangle coefficients gives O(q⁻²) at every offset, and the opposite cosine test of 010 yields Ω(min(1,N⁴/M)). Otherwise use 011.

**Why the exact cases matter.** A preliminary sufficient condition required a bounded divisor of N above the reciprocal lag fraction. Reaching a bounded rational frequency with a divisor up to order √N already suffices because its sinc factor remains bounded below. This leaves only the final large prime obstruction above.

## S-TWO-017 · What the hidden population looks like

Take N=nq with n≥3 fixed odd and q a growing odd prime, cN≤K<q with c fixed positive. The difficult population is **exactly the n-bin pattern repeated q times**. It can be read in isolation even when every bin has additional variation.

Write z_i=q⁻¹Σ_{l=0}^{q−1}x_(i+nl), 0≤i<n. Its periodic lift is orthogonal projection onto modes divisible by q. Randomly add kL/q to the offset with L uniform on 0,…,q−1, and discard L. This averages the response over the periodic projection by cyclic bin translation. Alternatively the same output law holds without randomization on the periodic submodel. If h is the centered residue of k modulo n, the resulting centered probability is

    0                                               if h=0,
    (h/k) q⁻² 〈a^(n)(|h|,sign(h) qt),z〉            otherwise.

To see this, break the unit interval into q copies, using v=qu mod one within a copy. Averaging H over q equally spaced shifts retains only multiples of q in the odd Fourier series because k is coprime to q. For odd q this yields 1/2+q⁻²(H(kv+qt)−1/2). Next integrate over each of the n bins in v. For a periodic primitive G of H−1/2, the row is n/k times the endpoint difference of G, unchanged inside that difference on replacing k by h. If h=0 the difference vanishes. Otherwise the scaling is h/k and reflection uses H(−u)=H(u).

Consequently the revealed periodic problem is exactly the n-bin experiment of 005 with lags through floor(n/2) and centered probabilities attenuated by q⁻². Each small lag is realized directly with offset scaled by 1/q. Larger lags can be simulated by retaining a small-lag output with probability |h|/k, complementing it for negative h, and otherwise using a fair bit. This holds under adaptive setting choices. The two raw half labels, if requested, can be generated from equality with an additional fair bit.

Let D₀(m) denote the minimax normalized squared error in this attenuated experiment. For all 1≤m<M,

    D₀(M) ≤ D(N,K,M) ≤ D₀(M−m)+O_c,n(N²/m).

Restriction to periodic inputs and projection give the lower bound. For the upper use randomization to estimate z and separate trials to estimate its orthogonal complement. All exact rational exceptions of 016 have bounded denominator dividing N and hence divide n for large q. They belong to z. Thus the nonperiodic modes admit the O(N²/m) design from 016. Use the same unbiased estimator as 005 inverted on the complement only, with cyclic averaging eliminating leakage from z in expectation. Add the two orthogonal estimates and project onto the box if needed.

**Two consequences.** First, whenever M/N²→∞, D=D₀(M)+o(1) in absolute error. Choose N²≪m≪min(M,q⁴). The last m observations of any M-step small experiment can be simulated by fair bits with total variation O(√m/q²) by conditional divergence, so D₀(M−m)−D₀(M)=o(1) for bounded projected loss. In particular if N²≪M≪q⁴ the risk tends to **(n−1)/(4n)**. In the absence of data the optimal estimate is zero by symmetry, and the maximum squared norm is attained by (n−1)/2 heights at each extreme and one centered height (all but one coordinate of a vertex must saturate). Simulation by M fair bits costs o(1).

Second, when M/q⁴→∞,

    D ~ A(n,floor(n/2)) q⁴/M.

The information weights on the small experiment are scaled by q⁻⁴. The fixed-dimensional upper estimator of 005 and lower integration by parts with shrinking coordinate priors of width (q⁴/M)^(1/4) as in 008 give the stated constant. Choosing m of order M/q makes the complementary error negligible. For n=3 the midpoint row is (0,−7/24,7/24), its two weights are 49/432, and the leading constant is **864/49**. The intermediate plateau is 1/6. At K=q the plateau disappears by 016 for N=3q.

## S-TWO-018 · Sign correction and finite check

Independent rational integration in folding.py with design.py checks all k=1,…,q−1 at offsets j/(4N), 0≤j<4N, on (n,q)=(3,5),(3,7),(3,11),(5,7),(7,11),(9,13). First attempt used |h|/k. At (3,5), k=2, t=0 the projected row is (−1/300,1/150,−1/300), opposite that prediction. The primitive difference requires signed h/k. This changes the bit simulation but leaves squared weights unchanged. After correction 240,504,1320,840,3080,5616 row comparisons agree (folding.txt). Both sides use the same primitive. The grid contains the endpoints and midpoints of each length 1/(2N) interval. Each row is quadratic there, so these comparisons cover all offsets in the listed cases.

## S-TWO-019 · When the ordinary trial count is possible, exactly

Consider any sequence of odd N→∞, cN≤K≤(1/2−δ)N with fixed c,δ>0 and M/N²→∞. Write p₄(N) for the fourth smallest odd prime **not dividing** N. Then

    D=O(N²/M) along the sequence

if and only if both of the following conditions hold.

1. p₄(N) stays bounded.
2. Eventually N is never nq with n>1 and q a prime larger than K.

Thus the count of four in 016 is sharp. The proof does not require an estimate of the constants in the circle lemma. Sufficiency uses 016 over finitely many possible choices of four primes. The prime obstruction alone forces an unbounded ratio by the cosine test there since q≥cN. It remains to show what happens as p₄(N) grows.

### Information on several groups of modes

If p₄(N) is unbounded, pass to a subsequence along which it tends to infinity and each fixed odd prime eventually divides every N or eventually divides none, using diagonal extraction. The set S of eventually absent odd primes has size m≤3. All arguments below first fix finitely many scales, then take N sufficiently large on this subsequence.

For any nonnegative weights y_r on positive frequencies r≤N/2, the prior of 013 and weighted Cauchy–Schwarz give, up to absolute constants,

    D ≥ c₁ (Σ_r y_r)² /
        [ N Σ_r y_r² + M max_(k,t) Σ_r y_r² w_r(k,t) ].

Indeed use integration by parts in each real Fourier coordinate. For a coordinate estimating its own coefficient the mean product of error and joint score is one. Multiply by y_r for both coordinates and sum before Cauchy–Schwarz. The squared scores on the two coordinates together cost O(N) from the prior and O(w_r) per observation by p(1−p)≥3/16. For any finite collection of fixed weights bounded independently of N, the first denominator term is O(N²)=o(M), with constant allowed to depend on the collection.

### The hard frequencies at one scale

Take T large, fixed before taking N large. Let d=N−2r be odd in [δN/2,δN]. This ensures r>K. For p in S require v_p(d)=ceil(log_p T), and for all other odd primes p≤T³ require p not dividing d. Call this set of r the set H_T. Then for large N,

    c₂ N/(T^m log T) ≤ |H_T| ≤ C₂ N/T^m.

The constants may depend on δ and S. Count the residue classes of d by the Chinese remainder theorem with the fixed modulus. Each prescribed valuation costs a factor (1−1/p)p^(−ceil(log_p T)), comparable to 1/T. The remaining avoidance density is ≥c₃/log T. For an elementary bound, primes in (u,2u] for integer u divide the central binomial coefficient of order 2u, so by dyadic summation Σ_{p≤X} log p/p=O(log X). At s=1+1/log X the log of the ratio of the finite Euler products ∏(1−1/p)⁻¹ and ∏(1−p^(−s))⁻¹ is at most Σ_{p≤X}(s−1)log p/(p−1)=O(1). The second product is ≤Σ_{n≥1}n^(−s)≤1+log X. This supplies the required density without an asymptotic prime-counting formula.

At any allowed lag k, a signed odd alias j with kj≡r mod N, r∈H_T, and |j|≤T³ must have all prime factors in S. Indeed every other odd prime up to T³ divides N but does not divide r. Further |j| cannot divide d. Otherwise, since |j| is coprime to N, the unique centered lag has magnitude (N−d/|j|)/2≥r>K. Hence some p∈S contributes a power larger than T in |j|. At m=0 there are no such aliases. The bin integral costs one more power of T even when the assigned lag is short. Indeed write 2kj=N(2l+1)−d. For the offending prime p, both d and j are divisible by p^ceil(log_p T), whereas N is coprime to p. Thus the odd integer 2l+1 has magnitude at least T. This gives k|j|/N≥(T−δ)/2 and |sinc(πkj/N)|=O(1/T). For any m≤3 the sum of |j|⁻⁴ over the short aliases for a fixed lag is O_S(T⁻⁴), by summing geometric tails in each possible large prime power and unrestricted geometric sums for the others. Each signed j specifies a single residue. With the squared sinc factor the total short contribution is therefore O_S(T⁻⁶).

Long aliases are harmless uniformly. If k reaches any member of H_T, then gcd(k,N) is coprime to every odd prime ≤T³ outside S. Thus D'=N/gcd(k,N) is divisible by their product, which exceeds T³ for all sufficiently large T by the binomial estimate in 010. Alias classes have spacing 2D'. As in 013, the total squared weight arising from |j|>T³ over these modes is O(T⁻⁹). In particular the short aliases have no collision within a mode. The squared modulus of their sum with the long part is bounded by twice each squared contribution.

Taking y_r=T³ on H_T gives a bounded per-trial denominator contribution and numerator square at least a constant times N² T^(6−2m)/(log T)². For m<3 the risk ratio to N²/M is therefore unbounded. For m=3 one must combine scales.

### The critical case of exactly three missing primes

Take T=B^s with B an integer larger than every prime of S and s a sufficiently large positive integer. Use a finite range s₀≤s≤s₁. The sets are disjoint by their prescribed valuations. Say a lag serves scale T when it reaches one of its frequencies by |j|≤T². The aliases beyond T³ contribute O(T⁻⁹) as above. To bound those between T² and T³, for integers made from S only,

    Σ_{j>T²} j⁻⁴ ≤ T⁻⁷ ∏_{p∈S}(1−p^(−1/2))⁻¹.

We use the latter O(T⁻⁷) bound, which is summable across scales after multiplication by T⁶.

A lag cannot serve both T and U when T<U≤T^(5/4). Write d_T,d_U for the respective odd differences and j_T,j_U for the signed witnessing multipliers. Then

    d_U j_T − d_T j_U

is divisible by N from the congruences, and also by ∏_{p∈S}p^ceil(log_p T)≥T³, coprime to N. Its absolute value is ≤2N T^(5/2), so it vanishes for large T. But d_U/d_T=j_U/j_T would lie in [1/2,2], whereas the ratio on the right has only primes of S and the valuations on the left increase by at least one at each such prime. This is impossible.

For distant scales, delete from H_T every frequency served by a lag also serving some U>T^(5/4) in the finite collection. Each |j|≤U² in question uses only S, with O_S((log U)³) signed choices. For each frequency and such j there is at most one allowed lag because j is a unit modulo N. Thus the total deleted at T is at most

    C (log T)³ Σ_{U>T^(5/4)} (N/U³)(log U)³
      = O(N T^(−15/4)(log T)⁶).

For sufficiently large s₀ this is below half the lower bound on |H_T|, uniformly in s₁. No lag now serves two retained sets. Put y_r=T³ on each retained set and zero elsewhere. The maximum weighted per-trial information is O(1) from at most one served scale and O(Σ_T T⁻¹) from all tails. But Σ y_r≥c N Σ_{s=s₀}^{s₁} 1/s. The information inequality gives an arbitrarily large ratio by first choosing s₁ and then taking N large. This completes necessity.

The argument furnishes the order criterion in the stated range. It leaves the precise divergence rate for general sequences with p₄(N)→∞ open. It does not require all such sequences to have identical costs.

## S-TWO-020 · Atoms change the arithmetic threshold

Return to the atomic grid of 001 with odd size m and heights m times the category probabilities in [1/2,3/2]. At fixed lag fraction c m≤K≤(1/2−δ)m, M/m²→∞, the criterion of 019 holds with the **third** smallest missing odd prime in place of the fourth. With three fixed absent odd primes and K≥c m the two orders in 016 still hold (m replaces N). This is a difference between an atomic alphabet and a uniform density on bins of the same size.

Here are the proof changes. The centered equality vector is H(ki/m+t)−1/2 with its uniform mean removed for estimating the perturbation. The uniform success probability before centering equals 1/2+(H(Dt)−1/2)/D² for D=m/gcd(k,m) odd, by the triangle series. For k not a multiple of m it is in [4/9,5/9]. The bounded-height model therefore has success and failure uniformly positive. Multiples of m carry no information. The signed odd coefficient is now 2/(π²j²) times exp(2πijt), without sinc or a bin-center phase. All aliases have like sign at t=0, which maximizes every weight simultaneously. For arbitrary trial schedules including the cyclic shifts, use the 005 estimator with Y minus the known uniform success replacing Y−1/2. Its second moment costs at most four times the earlier bound. The prior lower argument centers the rows in the zero-mean space and uses the just established uniform bounds on the binary variances.

For sufficiency use three generators throughout 016, with two still available for the circle lemma. The nonzero-error count is O(m/T³). At lag witnessing least alias J the information is ≥const/J⁴ by alignment, hence Σ J²=O(m) and lag masses proportional to J² suffice. Exact rational modes use the same divisor selection, with coefficient ≥const/D² for the chosen divisor D simply by |j|≤D. In the large-prime case the opposite-mode test again gives Ω(min(1,m⁴/M)). The ordinary lower bound uses 003 applied to m categories.

For necessity repeat 019 with l≤2 absent primes. Use the same H_T, y_r=T² and T³ avoidance cutoff. The short aliases now cost O(T⁻⁴) in squared response, by summing inverse fourth powers over the same finite-prime products. The ordinary tail beyond T³ is still O(T⁻⁹). A single scale gives divergence for l<2. At l=2 call service |j|≤T^(3/2), and compare nearby scales through U≤T^(6/5). The congruence difference in 019 is ≤2m T^(9/5), strictly below m T² for large T, forcing equality to zero and the same forbidden valuation ratio. More distant scales delete at most O(m T^(−12/5)(log T)⁴) modes, negligible against m/(T² log T). The tail from products of the two absent primes beyond T^(3/2) is O(T^(−21/4)) by the same finite geometric series with exponent 1/2 reserved. Thus the weighted tail is summable. The harmonic sum of retained weights diverges exactly as in 019. Taking grids divisible by every odd prime up to a growing bound except three prescribed ones separates the two criteria, for example choose their product over all the other odd primes and K=floor(m/3). This example eventually has no prime factor >K.

## S-TWO-021 · The rotation itself supplies the missing primes

The synthesis now comes back to the original 115 carry populations. A fixed code using four sensor maps has a sharp arithmetic clock transition. Throughout take the arbitrary common carry law near uniform as in 003 and the normalized squared loss there. Maps and label order are fixed and known before trials, and each new carry supplies only the equality bit at the chosen map, lag and offset.

Use h=a²+b² and put G=L−h+1=(a+b)²−2b². Use the following grids, each assigning its labels bijectively to equally spaced rates.

1. All h fractional groups (observable from x alone).
2. All x labels except the lowest per group, with omitted labels pooled into one category, giving G atoms.
3. The same construction for y, again G atoms.
4. The h−1 selected sum labels of 002 with the others pooled, giving h atoms.

Discard pooled masses after estimation. Retaining all group weights gives h+2(G−1)+(h−1)=N coordinates. Each group recovers the omitted marginal weights by subtraction. The same component argument of 002 now gives a block diagonal invertible 0/1 matrix with blocks of order at most six. This uses the corrected 115R/R-ONE-011 diagonal selection. Both operator norms of the map and its inverse (Euclidean and maximum) are bounded by absolute constants. In particular perturbations of one grid with all others held fixed really can be made locally in the population. Without a lag restriction the design of 001 again uses N−1 settings, h−1 of them sum settings.

At lag cap K≥cN the minimax cost for these **fixed four codebooks** is

    Θ_c(min(1,N⁴/M))  if h or G is n q with n>1 and a prime q>K,
    Θ_c(min(1,N²/M))  otherwise.

Indeed h and G are both odd and comparable to N, since h<G≤√2 h. No prime 3,7,11 divides h by coprimality and nonsquareness of −1. No prime 3,5,11 divides G by nonsquareness of 2 modulo each (square residues checked directly), since dividing b too would force it to divide a. Thus both grids automatically admit the three-prime upper bound of 020. That estimator's upper bound in fact needs no upper or lower constraint on the category probabilities because its centered bit is bounded. Allocate roughly one quarter of the samples to each grid, recover the unpooled masses, invert locally and project. Conversion between grid and population normalized losses costs only absolute factors. For small M use the uniform population estimate.

The ordinary lower bound is 003. If a grid has size m=n q with q>K, perturb its category weights by ±ε cos(2πqi/m)/m around their values at the uniform population. Their sum is zero, so the discarded pooled weight follows correctly. For a group-grid perturbation the sum of group weights also stays one. The local inverse gives deviations O(ε/N) in each state and other grids unchanged. In Euclidean norm the retained perturbation has squared size at least (m/2−1)ε²/m² before inversion, so population loss separation is Ω(ε²) by the forward norm bound. At the uniform population every grid category has weight ≥1/N since in the sum grid the highest sum cannot be a lower-left start. Hence both bit probabilities remain bounded below uniformly for ε small by comparison with the uniform grid and the atomic mean formula in 020. Each informative lag is below q, so the probability difference is O(ε/q²). The adaptive cosine test of 010 applies.

In particular **K≥ceil(max(h/5,G/7))** suffices universally because h has least prime factor at least five and G at least seven. The number of distinct settings for the restricted-lag statistical design can exceed N−1. The earlier minimum for exact probabilities and the trial bound have separate resource accounts.

## S-TWO-022 · One tick changes the carry cost on infinitely many rotations

The jump in 021 occurs for actual rotations. Take a prime q>5 representable as x²+y². Infinitely many exist by the following elementary argument. For any finite prime list take an even multiple t of all of them. Every prime divisor q of t²+1 lies outside the list, with −1 a square mod q. Put s=floor(√q). Among (s+1)² pairs of integers 0≤u,v≤s two have the same u+tv residue. The nonzero difference has squared length divisible by q and less than 2q, hence equal to q.

Sort the absolute components of (x+iy)² as u≥v>0. Their Euclidean length is q. Multiply x+iy by 2+i or 2−i, choosing the sign so that after squaring, up to axis signs and swap, the components are 3u−4v and 4u+3v. Indeed sorting and changing signs amounts to a unit rotation and possibly conjugation, which just interchanges the two multiplier choices. Sort the absolute coordinates of the unsquared product to obtain a>b>0. Its squarefree norm h=5q ensures coprimality, and odd norm gives opposite parity. Then

    G=|3u−4v|+4u+3v < 7q.

When 3u≥4v the sum is 7u−v. Otherwise it is u+7v≤4√2 q since u≥v and u²+v²=q². Any prime proper factor of G is at most G/7<q by 021. Thus K=q−1 has the h obstruction and K=q does not. The risk changes from order min(1,N⁴/M) to min(1,N²/M) in one tick, for fixed codebooks. For example q=13 permits (a,b)=(8,1), h=65, G=79, N=285. The jump concerns the family asymptotically.

## S-TWO-023 · A second ordering removes the obstruction

If the sensor can reorder its labels, the four-grid carry code has a remedy for every fixed c>0 at K≥cN. It attains ordinary order with exactly N−1 scalar probabilities using **internally randomized offsets**, and at most two label orders per sensor map. Each probability is over both the carry and internal randomness. Each externally chosen distribution counts once, regardless of its support size.

First, on a grid of size m, realize a Fourier moment by choosing the allowed lag k and sampling a fresh hidden offset t with density 1+cos(2πjt−α), j positive odd. Integrate the equality probability against this density. The result is

    1/2 + 2/(π²j²) E cos(2πjkI/m+α)

for category I. Choose α for cosine or sine, adjusting the sign for conjugate residues. This is the single-harmonic random-offset method of THREE/REPORT.md S-THREE-035. That section uses three signs to obtain a triple Fourier product. Here one bit yields a linear moment. The per-moment variance with s samples is O(j⁴/s). For the ordinary modes of 020, Σ j²=O_c(m). Give each real mode samples proportional to j², rounding up from half the budget when the budget is at least twice the number of modes. Parseval gives total normalized risk O_c(m²/M) for any grid population. A known normalized mean supplies the remaining constant. Without internal randomness one can instead use the full cyclic family of 020 at the expense of more settings.

The only exceptional sizes are m=nq with n>1 bounded and q prime>K. Only frequencies q,2q,…,(n−1)q need replacement because all bounded-denominator exact exceptions in 020 belong to them for large q. All other modes are estimated as above using their original order. In the second order send label I=i+n l to position qi+l, 0≤i<n and 0≤l<q. Use the n−1 real low modes at frequencies 1,…,(n−1)/2 with j=1. Subtract the contribution of the already estimated orthogonal complement. On the unknown repeated component z the resulting frequency r is its n-point moment times

    (1/q) Σ_{l=0}^{q−1} exp(2πirl/(nq)),

whose magnitude is sin(πr/n)/(q sin(πr/(nq)))≥2/π. Thus this replacement is uniformly invertible. Permutation and orthogonal projection have norm one, so the subtraction costs at most a constant times the previous error in squared norm. Half the grid budget suffices for each part. This keeps m−1 scalar probabilities per grid, hence N−1 overall and h−1 using the sum. No paired records are restored. Cost information is in the lag, number of sensor maps, and offset randomization. A deterministic calibrated rate map varying freely per setting would define a different instrument.

For deterministic offsets with extra settings, estimate the second-order low modes by the same hidden-offset integrals as finite mixtures. At fixed lag the atomic response vector is piecewise affine in t between the knots −kI/m and 1/2−kI/m modulo one. Integrating interpolation gives nonnegative weights on finitely many knots summing to one. This supplies an exact implementation by random choice among deterministic offsets, with no continuous random source required in the mathematical model.

## S-TWO-024 · A visible jump by a factor of 169

Take the 65 fractional groups of (8,1), sorted into rates I/65, and the signed difference of two grid laws uniform respectively on I≡0 and I≡2 mod 5. The largest absolute change of the equality probability over all offsets is

| Instrument | Maximum |
|---|---:|
| Original order, lags 1 to 12 | 4/845 |
| Original order, lag 13 | 4/5 |
| Transposed order, lag 1 | 634/845 |

The first two values have ratio **169**. For k<13 each class averages over thirteen equally spaced shifts. The triangle average leaves attenuation 1/169 as in 017, with phase difference 2k/5 in the reduced clock. At k=13 the classes collapse to points separated by 2/5 turn. In the transposed order the classes become consecutive blocks 0–12 and 26–38. At offset 59/130 reflection about the valley at half a turn and the peak at one turn gives a signed contrast −634/845. Checking all 130 knots suffices since the intervening response is affine. This contrast concerns one sensor. The small perturbation embedding in 021 separately handles that law.

Independent rational scan in transition.py and transition.txt covers all knots. The native engine lacks a direct offset maximum on a periodic categorical contrast. Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_PRODUCT at 256 bits evaluates the selected rows. TWO_STEP_SHORT returns enclosures of (4,2,2,4,0,4,2,2,4,0,4,2)/845, TWO_STEP_AT of 4/5 and TWO_STEP_TRANSPOSE of −634/845. All COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent each. Inputs and returns TWO_STEP_{SHORT,AT,TRANSPOSE}.submitted.json and .raw. verify_step.py and verify_step.txt give containment and widths below 7·10⁻⁷⁷. Row selection and native checks share the constructed operands.

## S-TWO-025 · A single calibration recovers an entire continuous rate law

We now turn to agreement durations. In 116/ONE-306 (116R/R-TWO-058), **2K** calibrated reference settings are necessary and sufficient if only the leading profiles are used. Keeping exact duration probabilities changes the answer to **one**. The following construction works for arbitrary continuous densities without requiring differentiability of the unknown. Sections 026–027 give a second construction with a Lipschitz calibration.

Use s≥3 independent clocks with independent uniform phases, K≥3 equal bins and one unknown continuous rate density f on the circle, as in 116/ONE-302. Here K is the number of bins. Give two reference clocks densities exp(g)/Z₊ and exp(−g)/Z₋, where Z are their integrals and the bounded continuous function g is known. Keep any other references uniform. This is one fixed joint experiment. Only exact probabilities R_n of unanimous runs of length n bounded by nonunanimity are used.

**Baseline and remainder.** Multiply R_n by Z₊Z₋. By 116/ONE-302–303 (116R/R-TWO-054–055) their leading law determines the folded projection of f because the reference factors cancel on the diagonal, giving

    B_f(x)=(1/(2K)) Σ_{j=0}^{K−1} [ f((j+x)/K)+f((j−x)/K) ].

Consequently we can compute the entire uniform-reference R_n and survival probabilities S_n by integrating their known symmetric kernels against B_f(Ku), using 116/ONE-306. This calculation requires no second experiment. The actual survival S_n (unanimity for n successive ticks) follows from exact R by S_n=Σ_{l≥n}(l−n+1)R_l. Indeed by stationarity R is the second forward difference of survival, which tends to zero. For the last fact, two agreeing rates have circular distance ≤2/[K(n−1)]. In bin units the lifted integer increments for any clock are among two consecutive values. If the common word has two increment residues modulo K their order as consecutive integers is unique modulo K because K≥3. Lift all rates accordingly. If only one residue occurs choose its common integer lift. Summing increments fixes the endpoint difference of lifted floors, placing each bin-unit rate within 1/(n−1) of the common average. Independent continuous rates thus give zero probability of perpetual agreement.

By exchange of the two reference clocks the survival residual is

    Z₊Z₋ S_n − S_n^uniform(f)
      = ∫_{unanimous n} f(u₁) [ cosh(g(u₂)−g(u₃))−1 ] dμ,

where μ gives independent uniform rates and phases. The same identity holds on the exact-duration event. This symmetric square response is the extra information lost by keeping just the leading profile. Uniform survival is O(n⁻ˢ) by summing the O(n^(−s−2)) uniform bound of 116/ONE-281.

**Construction by separated scales.** Enumerate a dense sequence of rational rates v_j repeating each infinitely often. Fix α in (0,1) and β strictly between α and 1. For v_j of denominator b choose a small radius parameter ρ_j=1/(100 K b). At length n_j put a triangular bump ψ_j(u)=max(0,1−n_j dist(u,v_j)/ρ_j). Its amplitude multiplier is A_j=n_j^(−β). The known normalization

    I_j=∫_{unanimous n_j} (ψ_j(u₂)−ψ_j(u₃))² dμ

is at least c_j n_j^(−s) with c_j>0 depending only on b,K,s. To see this, start all phases inside an interval of radius ρ_j around 1/(2Kb). The orbit at rate v_j stays at least 1/(2Kb) away from every boundary. Allow all rates within 3ρ_j/n_j of v_j, clock two within ρ_j/(4n_j), and clock three between 2ρ_j/n_j and 3ρ_j/n_j to its right. Then all agree and the squared difference is ≥9/16. One can take c_j=(9/16)(2ρ_j)^s (ρ_j/2)ρ_j(6ρ_j)^(s−2).

Choose n_j recursively increasing. Require the Hölder seminorm of A_j ψ_j to be ≤2⁻ʲ, possible since it is bounded by A_j(n_j/ρ_j)^α. Require also the variation of the sum of previous bumps on distances ≤2/[K(n_j−1)] to be ≤2⁻ʲ c_j A_j. This is possible since the finite sum is Lipschitz and β<1. Impose A_(j+1)≤2^(−j−2)c_j A_j and A_j≤2⁻ʲ. Then g=Σ A_j ψ_j has the chosen Hölder regularity. On the survival event the difference of g equals the jth bump difference times A_j plus O(2⁻ʲ c_j A_j). Squaring and using cosh z−1=z²/2+O(z⁴) gives, after division by A_j² I_j/2, a vanishing error because the cross and pure error terms use S_n^uniform(1)=O(n⁻ˢ), and the Taylor remainder is bounded by O(A_j²) times the integrated quadratic term. Whenever the jth bump difference is nonzero the unknown rate is within ρ_j/n_j+2/[K(n_j−1)] of v_j. Thus

    2[ Z₊Z₋ S_(n_j) − S_(n_j)^uniform(f) ]/(A_j² I_j) = f(v_j)+o(1).

Every rational value follows by repetition and continuity gives all others. This establishes exact identification. The lengths can grow rapidly and the divisors in this readout can be small. It is a statement about the number of calibrated settings with access to the complete probability sequence.

## S-TWO-026 · The duration coefficient that sees derivatives

Keep the reciprocal references in 025. Suppose now g is Lipschitz, differentiable at rational rates and has derivative zero at j/K. Put

    C(x)=(1/(2K)) Σ_{j,±} f((j±x)/K) g′((j±x)/K)²
    W*_n = 2K² n² · [2K^(2s−2)n^(s+2)/(s(s−1))]
                   · [Z₊Z₋ R_n − R_n^uniform(f)].

Initially C is needed only at rational x. With m=n+1, U_q the reduced residues as in 116/ONE-302, λ=(s+3)/(s−1),

    W*_n = A_s Σ_{q|m} q^(−2s) Σ_{a∈U_q} C(a/q)
           + λ B_s Σ_{(q,m)=1} q^(−2s) C((m⁻¹ mod q)/q) + o(1),

    A_s = (s+4)/(3s) + 16/[9s(s−1)],
    B_s = [4(s+5)/(3s) + (s−1)((s+4)/(3s) − 16/[9s(s−1)])]/(s+3).

Set the q=1 terms to zero. Here B_s is a positive constant, distinct from the folded function B_f. The extra inverse-square weight and the two coefficients describe the information surviving after the leading-profile subtraction.

**Contact calculation.** Use the two-end cell decomposition 116/ONE-276,277,281 (116R/R-THREE-018) and the triangular moment integration in 116/ONE-307 (116R/R-TWO-059). Fix q>1. In one cell let u₀=(j+p/q)/K be its central slope and z=nqK(u−u₀) signed on the local lift. Each side triangle of denominator D∼n has area 1/(2q²D) in bin units. The local absolute displacement in z is (n/D)v with density 2(1−v), 0<v<1. The two sides tend to equal weight. An ordinary clock thus has limiting mean zero and second moment 1/6. An end departure on one side replaces that triangle by its difference from the one with D+q. For moment order l=0,1,2 the original unnormalized moment is

    (±n)^l D^(−l−1) / [q²(l+1)(l+2)].

Taking one difference and dividing by the mass difference gives limiting moments (±1)^l·2/(l+2). Two differences yield (±1)^l. This follows directly by first and second differentiation at scale D with fixed increment q. Hence a single departing clock has mean ±2/3 and second moment 1/2. A double departure has second moment one. Conditioning the other clocks to stay changes their moments by o(1) since departure fractions are O(q/n). All displacements here are uniformly bounded at fixed q.

For the divisor case of 116/ONE-281 two distinct clocks depart on opposite sides. For coprime contact, one clock departs at both ends with limiting weight 4/(s+3), or two distinct clocks depart on the same side with weight (s−1)/(s+3). These follow from the terms s A^(s−1)h and s(s−1) A^(s−2)f_strip² with A∼1/(q²n), h∼1/n³ and f_strip∼1/(2qn²). These roles are uniformly assigned to the s clocks by symmetry. For two departing clocks the expected average square per clock is (s+4)/(6s). The cross moment of two specified distinct clocks is ±8/[9s(s−1)] since they must be the two departures. For a single double departure the average square is (s+5)/(6s) and the cross moment zero. Thus E[(z₂−z₃)²] is precisely A_s or B_s respectively.

At fixed q differentiability and the cosh identity in 025 give the uniform local replacement

    2K²n² f(u₁)[cosh(g(u₂)−g(u₃))−1]
      = q⁻² f(u₀)g′(u₀)² (z₂−z₃)² + o(1).

Both orientations have the same squared coefficient. Summing slope lifts and reflection pairs yields C in exactly the positions of B_f in 116/ONE-302. The merged q=1 cells give o(1) since g′ vanishes at their centers. For passage to all q, the scaled weight on the left is bounded independently of n by the survival distance bound of 025 and Lipschitz continuity. The uniform-contact estimates of 116/ONE-281 give a summable bound O_s(q^(1−r)) for q≤m/4, r=2s−2, and o(1) total for larger q in the original normalization. These also dominate the weighted remainder. No derivative uniformity over all rational centers is needed.

## S-TWO-027 · One Lipschitz calibration

Choose a dense sequence v_i of irrational rates in (0,1), no two related by u↦±u+j/K. It suffices to choose an unused irrational orbit in each rational open interval. Put w(u)=sin²(πKu), and

    h(u)=sin(2πKu)+t w(u) Σ_{i≥1}2^(−i) [1_{u≥v_i}−c_i],
    c_i=∫_{v_i}^1 w(u)du / ∫₀¹ w(u)du,
    g(u)=∫₀ᵘ h(v)dv.

The series converges uniformly and h integrates to zero. Thus g is periodic Lipschitz with g′=h at every rational and h(j/K)=0. The one-sided limits of h exist everywhere and h is continuous away from the v_i. At v_i the jump is t w(v_i)2^(−i). Choose 0<t<1 so every jump of h² is nonzero. Such choices exist because the sum of the two limiting values is affine in t with nonzero constant 2sin(2πK v_i), excluding at most one t per i. This is one fixed preparation independent of f.

Define C everywhere by substituting h for g′ in 026. At every x, one-sided limits exist because the orbit sum is finite and h is a uniform limit of functions with that property. Apply the contrast extraction of 116/ONE-303 to W*_n. For each prime P choose sequences with m divisible by every other fixed prime power eventually, and with fixed unit inverse residues through increasing P-powers. Holding valuations fixed and changing the inverse at P from b to a cancels the divisor part. The q=1 term cancels and only powers of P survive. Multiplying the limiting difference by P^(2s)/(λ B_s) yields C(a/P)−C(b/P) to within 2||C||∞/(P^(2s)−1). This step requires boundedness only.

For each v_i let x_i be its folded position in (0,1/2). Take a/P and b/P immediately to its right and left as P tends to infinity. The limit is the jump of C. Only one argument of the folded sum crosses v_i, and all others are continuity points by the orbit choice. Hence the jump equals

    ± f(v_i) [ h(v_i+)² − h(v_i−)² ] / (2K),

with sign given by the orientation of the lift. Divide by this known nonzero factor. This recovers f on a dense set and therefore everywhere. The single-setting conclusion of 025 now holds with strictly positive Lipschitz reference densities arbitrarily close to uniform by scaling g. It uses two differently prepared reference clocks simultaneously, possible because s≥3. The leading-only lower bound of 116/ONE-306 remains intact.

## S-TWO-028 · One smooth calibration and a finite sequence of recovered profiles

This version needs neither a dense list of perturbations nor derivative jumps. The number of calibration settings is **one for every K≥3 and s≥3**, with strictly positive smooth reference densities. The distinction from the 2K leading-profile bound is exact. The other 2K−1 profiles occur at successively smaller orders in the *same* duration sequence.

Index the open branches of x(u)=dist(Ku,Z) by b=(j,σ), u_b(x)=(j+σ x)/K modulo one, j=0,…,K−1 and σ=±1. Choose 2K distinct positive constants d_b. For 0<x<1/2 put

    ψ(x)=exp(−1/[x(1/2−x)]),     g(u_b(x))=d_b ψ(x),

and set both functions to zero at the endpoints. Flatness gives a smooth periodic g. Use the two reciprocal references of 025. Define

    F_l(x)=Σ_b d_b^(2l) f(u_b(x))/(2K),   0≤l<2K.

These continuous functions on the closed half interval use branchwise limits at its ends. Once they are known, the distinct nodes d_b² give an invertible Vandermonde matrix for every interior x. Continuity then gives f everywhere.

**Exact lower-order subtractions.** Put Δ=ψ(x(u₂))−ψ(x(u₃)). On an n-duration event at large n all rates lie within O_K(1/n) of u₁. Within one branch the cosh factor of 025 is exactly cosh(d_(b₁) Δ). If any branch changes, all rates are within O_K(1/n) of an endpoint. Both arguments are then O_J(n^(−J)) for every fixed J. Replacing the true cosh by this common-branch expression therefore gives superpolynomially small error after the usual normalization of 116/ONE-302. At order i the resulting Taylor term is

    f(u₁)d_(b₁)^(2i) Δ^(2i)/(2i)!.

Its integral on the duration event is **exactly computable** from F_i alone by replacing the first two factors by F_i(x(u₁)). In fact the event is invariant under common rate shifts j/K and under reflection of all rates and phases, and Δ is invariant under these transformations. Average over that finite symmetry group. This subtraction is at the actual length n. Subtracting only its leading approximation would not suffice.

**Induction.** F₀ follows by 025. For l≥1 subtract from Z₊Z₋R_n all the preceding exact Taylor integrals, multiply by the normalization of 116/ONE-302 and additionally by (2l)! n^(2l). The next and higher terms contribute O(n⁻²) since |Δ|=O(1/n). In each fixed q>1 contact cell the resulting leading profile is

    C_l(x)=ψ′(x)^(2l) F_l(x),

extended evenly and periodically. Indeed nΔ tends locally to ±ψ′(x)(z₂−z₃)/q using the bin-unit z in 026. The K factor cancels. The new inverse-power exponent is r+2l. The divisor coefficient is the limiting moment E[(z₂−z₃)^(2l)] with two opposite-side departures. The coprime coefficient is λ times the same moment under the mixture in 026. These are strictly positive and known since the limiting laws assign positive probability to distinct slopes, and the moments can be formed from the displayed triangle differences of 026 for any nonnegative order. The q=1 term vanishes by flatness. The same uniform domination applies by the Lipschitz bound on ψ.

As in 027, contrasts at growing prime grids give differences of C_l everywhere by continuity. Its additive constant is fixed by C_l(0)=0. Divide out ψ′^(2l) on its nonzero set, which is dense since the only interior zero is 1/4. This recovers F_l by continuity and finishes the induction.

A finite polynomial alternative is ψ(x)=[x(1/2−x)]^(2K). Its mixed-branch errors are O(n^(−4K)) in the normalized cosh factor, enough through l=2K−1. It gives a C^(2K−1) calibration. The smooth construction can use arbitrarily small distinct positive d_b. Estimating the highest term requires resolving contributions at order n^(−s−2−2(2K−1)) in R_n and controlling errors propagated by lower-order subtractions. No finite sample optimality is assumed.

## S-TWO-029 · A signed contact coefficient

A one-sided contact can also read an odd orientation profile, despite the exchange symmetry of the clocks. This is the mechanism for the analytic calibration in 030. Let X,Y,Z denote the first three signed scaled displacements z of 026 and l≥1. In the coprime mixture with departures on the **positive** side,

    E[(Y−Z)^(2l) (Y+Z−2X)] > 0.

The opposite orientation reverses its sign. In the divisor mixture this moment is zero by reflection.

To derive it, let T_(a,b) be the unnormalized triangle of height one with endpoints −a,b and apex at zero, and G(a,b) the integral of P=(Y−Z)^(2l)(Y+Z−2X) against s independent copies of T_(a,b). G is antisymmetric and homogeneous of degree s+2l+1. Its mixed derivative at (1,1) vanishes by antisymmetry. Euler differentiation therefore gives G_bb=(s+2l)G_b there. The positive-side double contact corresponds to applying ∂_bb+2∂_b at (1,1), then dividing by s(s+3)/4. Indeed each positive moment of the triangle, including order zero on its positive half, is b^(j+1)/[(j+1)(j+2)]. A first derivative gives mass 1/2 and the single departure moments of 026 after normalization. A second derivative plus twice the first gives mass one and all moments one. Applying the product rule gives the double departure and the ordered pairs of single departures with exactly the mixture weights in 026. The denominator is the result on the constant polynomial. Thus the desired moment equals (s+2l+2)G_b/[s(s+3)/4].

For positivity normalize the triangle by its mass (a+b)/2. Differentiating that normalization contributes nothing since G(1,1)=0. A draw can be written bV−aU with (U,V) uniform on the unit simplex U,V≥0,U+V≤1 by taking parallel cross sections. At a=b=1, conditional on draw x, V is uniform between max(0,x) and (1+x)/2. Its conditional mean is 1/4+x/2+|x|/4. Differentiate P along these velocities. The constant part cancels by translation invariance and the linear part by homogeneity and zero mean of P. What remains, multiplied by four, is

    E[(Y−Z)^(2l)(|Y|+|Z|−2E|X|)]
      + 2l E[(Y−Z)^(2l−1)(|Y|−|Z|)(Y+Z)].

The first is positive by strict positive covariance of |Y| with E[(Y−Z)^(2l)|Y], a strictly increasing polynomial in |Y| for |Y|>0 by symmetry. The second is nonnegative since (|Y|−|Z|)(|Y|+|Z|)=(Y−Z)(Y+Z). This establishes the sign for every order.

## S-TWO-030 · Odd bin counts need only a cosine in the log density

For odd K≥3 take g(u)=cos(2πu+φ) with φ/π irrational and the reciprocal references in 025. They are strictly positive real analytic. For x on the circle write

    C_l(x)=(1/(2K)) Σ_{j,σ=±} f((j+σx)/K) exp[2ilσ(2π(j+σx)/K+φ)],

where j ranges from 0 to K−1. C_l(−x)=conj C_l(x). The profiles l=0,…,2K−1 determine all lift values. At fixed x the nodes have the common factor exp(4πix/K) times exp[±i(4πj/K+2φ)]. They are distinct by odd K and the phase choice. This is a complex Vandermonde system. C₀ is known from 025.

Let v=u₂−u₁ and w=u₃−u₁ on short lifts, θ=2πu₁+φ. The difference of the two g values is

    −2 sin(π(v−w)) sin(θ+π(v+w)).

At term 2m in cosh, use sin^(2m) z=Σ_{l=0}^m b_ml cos(2lz), with b_mm=(−1)^m 2^(1−2m) for m>0. For each harmonic l the product of f(u₁) and the cosine can be replaced inside the integral exactly by

    Re C_l(Ku₁) cos(2πl(v+w)) − Im C_l(Ku₁) sin(2πl(v+w)).

Indeed averaging over common shifts leaves v,w unchanged and reflection reverses both. The multiplier sin^(2m)(π(v−w)) is unchanged. Short lifts exist on all sufficiently long events by 025. This gives explicit integrals for every already known harmonic at any required Taylor order.

Suppose lower harmonics are known. Subtract their terms through m=l exactly, using the actual n. Terms m>l are O(n^(−2l−2)) after the original 116/ONE-302 normalization. Divide by the nonzero coefficient 2^(2l)b_ll/(2l)! and scale by (Kn/π)^(2l). The limiting fixed-cell factor is q^(−2l)(Y−Z)^(2l) Re C_l(p/q). The prime-grid contrast of 027–028 recovers all differences of Re C_l. The q=1 contribution cancels in differences because its limiting displacement moments depend only on the two affine halves, by the finite differences of the half areas in 116/ONE-277, with no dependence on m mod P. Alternatively subtract the exact response for a provisional profile up to its unknown constant. The coefficient of a constant in this scaled readout stays bounded away from zero along the even m subsequence because the integrand sin^(2l)(π(v−w)) cos(2πl(v+w)) has fixed nonnegative sign at large n and the q=2 cells alone have a positive limit along n+1 divisible by two. Dividing by this known coefficient along that sequence determines the constant.

Now subtract the recovered real part exactly. Multiply the scaled residual further by Kn/(2πl). At fixed q the limiting factor is

    −q^(−2l−1) (Y−Z)^(2l)(Y+Z−2X) Im C_l(p/q).

The divisor average vanishes, as does q=1 since Im C_l(0)=0. For the order in 116/ONE-277 with first upper contact q−1 and lower contact n mod q, p=(n+1)⁻¹ mod q and the extended triangle is on the negative side (last lower and first upper). Thus the minus sign cancels the negative orientation of 029. Reversing contacts reverses both p and the signed moment. The two contributions add. The coprime coefficient is λ times the positive moment in 029, at exponent r+2l+1. All limit passages again use the bounded scaled weights from the O(1/n) rate distance and the uniform tail of 026. The prime-grid differences therefore recover Im C_l, whose zero at the origin fixes its constant. Induction completes the reconstruction.

**Boundary.** Even K admits a common half-turn shift of the labels that interchanges the two reciprocal cosine references. The experiments at f and its half-turn translate are identical. Thus this particular simple analytic pair cannot give 030 for even K. The smooth general construction in 028 still works.

## S-TWO-031 · Independent contact check

For s=3 the limiting moment pairs in 028–029, ordered by l=1,2,3, are

| Contact | l=1 | l=2 | l=3 |
|---|---|---|---|
| Positive side | 61/81, 14/135 | 107/90, 6/35 | 4663/1890, 11/35 |
| Opposite sides | 29/27, 0 | 61/30, 0 | 2987/630, 0 |

Each pair gives the even difference moment followed by its signed companion. Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_PRODUCT, 256 bits, TWO_CONTACT_SAME and TWO_CONTACT_OPPOSITE, both COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent each, enclose the displayed rational values within widths below 5·10⁻⁷⁶. See TWO_CONTACT_{SAME,OPPOSITE}.submitted.json and .raw and verify_contact.py/.txt for the mixtures.

A separate integration in contact.py uses intersecting linear strips, an operation absent from the menu. It constructs the lifted q=3 word floor((t+c)/3), with c=0 for n=3L and c=1 for n=3L−1. With phase in bin units multiplied by three called B, each label a at t imposes 3a−t≤B+tz/n≤3a+3−t. Within a residue class only the extreme times are needed. Integrate the interval length between upper and lower envelopes against powers of z, splitting at every line intersection. Enforce nonunanimity by inclusion-exclusion over the two adjacent labels (all strip masses checked to sum back to the interior masses). The first word gives the negative-side moment, the second opposite sides. This check does not use the limiting triangle mixture to form the finite moments. For s=3,4,7 and L=10,100,10000, contact.txt records rounded values obtained from exact rational moments. At L=10000 all six entries in each row differ by less than 0.00190 from their corresponding signed limits. At s=3 the two signed l=1 entries are approximately −0.103725 and −0.00000766. The finite divisor example has a small residual sign. Cancellation in 029 is a limiting statement.

## S-TWO-032 · A single setting needs two nonuniform continuous references for K≥3

The upper bound in 028 uses two nonuniform clocks in a single calibration. For K≥3, even the entire joint pattern of unanimous and nonunanimous ticks cannot identify every continuous density with only one nonuniform continuous reference clock in one setting.

To see this, let T be the shift by 1/K. Write L(f,g) for any one of the event probabilities with unknown density f, reference density g and all remaining clocks uniform. Extend it bilinearly to signed inputs. Exchangeability and common rotation give

    L(f,g)=L(g,f),       L(Tf,Tg)=L(f,g).

Here Tf means composition with T. Hence L(Tg−T⁻¹g,g)=0. If the difference is nonzero, it has zero integral and small positive and negative perturbations of uniform by it give two distinct continuous densities with identical probabilities. If the difference vanishes, T²g=g. Then L(T²f,g)=L(f,g) for every f. This shift is nontrivial for K≥3. The same argument includes uniform g. Thus continuous reference profiles require at least two nonuniform reference clocks, and 028 attains two even with just the exact-duration readouts. This lower bound applies to a single fixed product experiment. The sensor need not know which clock produced a disagreement for these invariant events.

## S-TWO-033 · One fixed pair with a polynomial finite readout

The exact sequence in 025 has a finite accuracy version for Lipschitz f. For fixed K,s and bounded Lipschitz norm, one fixed pair of positive Lipschitz references suffices to recover f to uniform error O(1/H) using only polynomially long durations and polynomially many independent trials. Here is a deliberately explicit bound. The exponents depend on s and are independent of K. The constants can depend on K,s and the norm bound. This uses the finite conditional averages of 116/ONE-304,305 (116R/R-TWO-056,057) together with the new coefficient of 026.

**Preparation.** Let B=2K+1, τ=√2−1 and z={u−τ}. On [0,1) set

    h(u)=1_{z≥1/2} + Σ_{t≥1} B^(−2t) Σ_{1≤a<B^t, B∤a} 1_{z≥a/B^t} − mean.

The mean is that of the preceding two terms. The staircase after the first step has total variation on this interval at most 1/(B−1)≤1/6 before resetting. Thus |h|≥1/3 everywhere, and its square jumps by at least (2/3)B^(−2t) at the designated level-t points. Put g(u)=∫₀ᵘ h. It is Lipschitz and periodic. Use the same reciprocal densities as above. All jump locations are irrational. Here h need not vanish at j/K. The q=1 term in 026 is a constant independent of m plus O(1/n), removed by centering. Its estimate follows by the affine halves in 116/ONE-277, with the triangle moments in 026 at denominator n−1, and end differences at increments one. More explicitly each half has area 1/[2(n−1)]. One departure has relative size O(1/n) and a double departure O(1/n²). In the merged cell, retain assignments with one double or two single departures at distinct ends. For these assignments nonunanimity holds at both ends when s≥3. All higher assignments have relative size O(n⁻³). After n² scaling the moments for each retained assignment are rational functions of 1/n regular at zero. No residue-dependent term remains.

**Uniform error of the weighted forward law.** For integers d≥1, b≠0, and integer a,

    dist(b τ + a/d, Z) ≥ c₀/(|b| d²).

This follows from |l√2−p|≥c₀/|l| for nonzero integer l by taking a nearest integer p and using |2l²−p²|≥1. For a center of denominator at most Kq, any level-t jump within C/n therefore has B^t≥c√n/q. There are at most C' B^t/n+2 such points per level by spacing. Summing their weights bounds the variation of h in that neighborhood by O(q²/n). The reset and half-step obey the same bound since their proximity requires n=O(q²). For q≤m/4 a contact cell lies in such a neighborhood. Replacing g increments by the central derivative incurs an error O(q²/n) after multiplying increments by n. This also bounds the squared-weight error since the scaled increments are bounded. Lipschitz f contributes O(1/n). For the triangle moments, the relative scale parameters D/n,E/n differ from one by O(q/n). The first and second denominator differences in 026 are integrals of derivatives on intervals of relative length O(q/n), so the normalized role moments and weights have absolute errors O_s(q/n). Higher departure assignments cost O_s(q/n) of the leading contact bound as in 116/ONE-281. The leading squared moment has the additional q⁻² factor. To see that the forward error sums to O(1/n), observe that the local O(q²/n) increment error can use the sharper per-cell variation bound O(1/(qn)) for the rate radius, so both scaled increments are O(1/q) and their scaled linearization error is O(q²/n)/q. Equivalently multiply the relative derivative variation by the square of the scaled radius. The uniform bounds Σ q^(1−r)<∞ and Σ q^(2−r)<∞ of 026 and the O(1/n) large-q tail of 116/ONE-281 finish the estimate.

**What to extract.** Set b=2s, C equal to the folded mean of f h² in 026, and

    G(x)=Σ_{j≥1} j^(−b) T_j C(x),     T_j C(x)=j⁻¹Σ_{i=0}^{j−1} C((x+i)/j).

Choose H=B^t and prime P comparable to H³. The existence of primes within a fixed multiplicative factor is enough (116/ONE-283, binomial bounds). For each 1≤a<P use lengths m=n+1=Pv+(a⁻¹ mod P), P^(b+1)≤v<2P^(b+1). Average W*_n in each class and center across classes. The periodic terms have incomplete-period error O(P^(−b−1)) by 116/ONE-305 since the period-q summands are O(q^(1−b)). The forward error is smaller. The divisor part has no variation across the nonzero classes. The centered 116/ONE-304 formula, replacing r by b and λ by λ B_s, gives the centered G(a/P) to O(1/P) even for this discontinuous C. Indeed that identity uses permutations and absolute convergence only. In detail if Y denotes the class means and brackets centering, use

    P^b/(λ B_s) Σ_{P∤d} d^(−b−1) [Y](d⁻¹ a mod P).

Truncation at d=P² costs O(P^(−b)) since the means are bounded. No global interpolation through jumps is needed.

**Resolution of the tags.** For u_i=τ+a/H modulo one, B∤a, let x_i=dist(Ku_i,Z). Its jump in the first term C has magnitude at least f(u_i)/(3KH²) with known signed coefficient of f(u_i). No other tag of the same orientation hits that folded position because K is coprime to B and differences are B-adic rationals. The half-step and reset cannot collide there, and opposite orientations have an irrational difference. Both neighboring P-grid points are available for large H since distance from x_i to 0 or 1/2 is Ω_K(H⁻²). Use immediately adjacent grid points on opposite sides.

Here are the details that prevent spurious jumps from the averaging operators. A level-v jump in T_j C between the two samples requires

    || jσ K(τ+a'/B^v) − σ_i K(τ+a/H) || ≤ 2/P

for some signs and numerator a'. For jσ≠σ_i, the irrationality bound implies max(B^v,H)≥c_K√(P/j). For j=1 and matching signs, either it is the desired tag or the rational separation is at least 1/max(B^v,H). The two special jumps can be counted with denominator 2, changing constants only. Thus for j≤c'_K P/H², with c'_K sufficiently small, every unwanted jump must have B^v≥c_K√(P/j). In each of the j lifted intervals of length O(1/(jP)), each branch contains at most O_K(1+B^v/(jP)) tags of that level. Summing B^(−2v) and averaging over the j lifts gives O_K(j/P) for unwanted jumps. The continuous variation of f is O(1/P) by Lipschitz continuity. For j>c'_K P/H² the full series tail costs O((H²/P)^(b−1))=O(H^(1−b)). Consequently the observed difference in G equals the desired signed jump of C to O(1/P). Divide by its known coefficient, of magnitude ≥1/(3KH²), to obtain f(u_i) to O(1/H). These level-t tags leave gaps at most 2/H on the circle, so linear interpolation gives the uniform claim. The finite construction uses B-adic tags to avoid collisions under multiplication by K, which can arise on a dyadic list.

**Obtaining the baseline from the very same measurements.** Let Q be a prime comparable to P^(3b+5). First apply 116/ONE-304–305 to the original leading law with exponent b−2, class length Q^(b−1), to recover B_f in sup norm to O(1/Q). The folded product is B_f after the known rescaling, and the integral fixes its constant. In that inversion the permutation sum may be cut at Q² and the inverse T series at Q² by the tail bounds of ONE-304. Only lengths O(Q^b) are needed. Subtracting the exact uniform-reference kernel with this approximation changes W*_n by O(n²/Q)=O(P^(−b−1)) for n=O(P^(b+2)). This is within the preceding tolerance.

For example absolute errors at most η=Q^(−b(s+2)−b+1) on all R_n used suffice since even the largest ordinary normalized error is O(Q^(−b+1)), and the shorter residual lengths satisfy the tighter weighted tolerance since P^((b+2)(s+4))η=O(P^(−b−1)). With independent paths observed through O(Q^b) ticks, the same record can test all these run events. By the Bernoulli Hoeffding inequality and a union bound O(η⁻² log(Q/δ)) paths suffice for probability ≥1−δ. This resource bound counts lengths and independent paths. The reference normalization integrals, baseline kernels and finite linear combinations are treated as known deterministic operations. A cost bound for their numerical implementation is separate.

## S-TWO-034 · Two clocks suffice, with two preparations of the reference

There is also a sharp result under the restriction that just **one** reference clock per experiment can be prepared nonuniformly. Exactly **two settings** are necessary and sufficient. This works already with **s=2 clocks total**, for every K≥3. Necessity is 032. Sufficiency uses two interlaced sequences of coefficients. With s>2 keep every extra clock uniform.

Take the branch notation, positive d_b and flat ψ of 028. Program the one reference in turn with the two densities below, normalizing each and recording its integral. The unnormalized functions are

    g₁(u_b(x))=exp(d_b ψ(x)),     g₂(u_b(x))=(1+d_b ψ(x)) g₁(u_b(x)).

Both are strictly positive smooth periodic. Undo the known normalizations. Use the first response and the difference between second and first. Dependence on the single reference is exactly linear. Put

    F_i(x)=(1/(2K)) Σ_b f(u_b(x)) exp(d_b ψ(x)) d_b^i.

For x=x(u₁), y=x(u₂), the reference factor is an exponential at x times the series in ψ(y)−ψ(x). The difference response has an extra factor d_b ψ(y). On the same branch this expansion is exact. On different branches its error is superpolynomially small by flatness as in 028. After the symmetry average, term i has integrand

    F_i(x) [ψ(y)−ψ(x)]^i / i!                   in the first response,
    F_(i+1)(x) ψ(y) [ψ(y)−ψ(x)]^i / i!          in the difference.

The leading laws determine F₀ and ψ F₁, hence F₁ by division on the interior. Now use only even orders 2l. In the first response all preceding terms through 2l−1 are known. Subtract their exact integrals. Scaling by (2l)! n^(2l) beyond the original normalization recovers the profile (ψ′)^(2l) F_(2l) by 028, this time with the even moment of (z₂−z₁) instead of (z₂−z₃). By symmetry the same moment applies. Next, all terms through 2l−1 in the difference response are known, including the just recovered F_(2l). This gives ψ (ψ′)^(2l) F_(2l+1). Division on a dense set and continuity give both functions. Odd-order leading moments alone would cancel by exchange symmetry. Alternating the two responses ensures they are already known when their integrals are required. Stop after l=K−1 and invert the Vandermonde matrix in d_b. The result applies to continuous f without differentiating it.

**A finite-degree option.** Replace exp(d_b ψ) in g₁ by (1+d_b ψ)^p for p=2K−1, and take g₂=g₁+d_b ψ(1+d_b ψ)^(p−1). The same formulas use F_i with weight (1+d_b ψ(x))^p and nodes d_b/(1+d_b ψ(x)), still distinct. Replace 1/i! by the known binomial coefficients of p and p−1 respectively. Taking ψ=[x(1/2−x)]^(2K) makes the preparations piecewise polynomial. The mixed-branch error is then O(n^(−2K)), sufficient through 2K−2 even under the logarithmic pointwise growth at s=2.

## S-TWO-035 · Why the two-clock endpoint works

The uniform formula 116/ONE-278 (116R/R-THREE-019) has exponent r=2. Its divisor term is not uniformly bounded in length. A direct transfer of the uniform tail argument of ONE-302 to that endpoint would leave a gap. Use ordinary conditional means instead.

For fixed q the same geometry and continuity replacement as in ONE-302 holds with normalization K²n⁴ and coefficients 1 and 5 (K≥3). Write B for the folded product of the two densities. Average over m=Pv+a, T≤v<2T, a a nonzero residue mod the fixed prime P. The contribution of q>Q in the divisor part is bounded up to a constant depending on the densities by

    Σ_{Q<q≤2PT+P} q⁻¹(1/q+1/T) + o(1).

Indeed q divisible by P cannot divide m. All others hit with frequency ≤1/q+1/T. The uniform geometric estimates of ONE-278 apply after multiplication by bounded densities, including its m=2q edge case O(log m/m). The coprime tail is O(1/Q)+o(1) by the same source. Take T→∞ then Q→∞. The same bounds hold on all lengths without conditioning. Thus class means exist and agree with the termwise averages of the folded formula. The divisor part is independent of the nonzero residue. The proof of 116/ONE-304 applies verbatim to the coprime part with r=2 and λ=5, since both operator series converge absolutely. Centered G on prime grids determines B up to a single constant. Its overall mean response fixes this constant, since for the constant profile one the limiting mean is strictly positive and finite by the same averaging. This does not assume the integral of the density product is known.

After leading subtraction at order 2l≥2 the additional factor n^(2l)|ψ(y)−ψ(x)|^(2l) is uniformly bounded by 025. The preceding mean-tail argument again permits fixed-cell limits, now giving exponent 2+2l. Both limiting even moment coefficients are positive for s=2 too. In the same-side case the double departure alone has positive weight and a nondegenerate displacement difference. For opposite sides the two distinct departures are on opposite triangles. Thus the centered inversion and the known zero at x=0 give exactly the profiles invoked in 034. This establishes the two-clock claim.

## S-TWO-036 · Binary sensors have a different symmetry

For two equal bins, reflecting **one clock** by (phase,rate)↦(1/2−phase,−rate) preserves each label off null boundaries. Thus even with arbitrary calibrated independent references, only the folded rate w=2 dist(u,Z) in [0,1] is identifiable. Its density is F(w)=[f(w/2)+f(−w/2)]/2. After this individual reflection the positive representative has bin-unit slope w. Its unwrapped increments are zero or one, uniquely given by changes of the binary labels. Consequently agreement for n ticks implies |w_i−w_j|≤2/(n−1), and the residual common symmetry on slopes is w↦1−w (add a half-turn to every rate before folding).

The binary contact counts in 116/ONE-271,277,278,281 give the leading folded product as above, now with κ=2 and with the two lifts x,1−x for 0<x<1/2. For clarity, in the positive representative the phase in bin units has a uniform fractional part and independent uniform starting bit. Each nonaffine word has the same slope triangles in w as before, with the starting-bit multiplicity canceled by κ^(s−1). At q|m sum both reflected unit slopes. In the coprime case the two orientations give their average, including q=2 where the slope is its own reflection. The two q=1 half cells tend separately to w=0,1, contributing a known constant multiple of the folded endpoint value by reflection. The missing leading term at q=1 relative to the K≥3 formula is independent of m. Therefore the prime-grid contrasts still recover the entire profile up to a constant, also at s=2 by 035. The overall mean determines that constant since all cell masses for the constant profile are nonnegative with positive mean. Higher-order weighted terms use the same argument as long as the q=1 coefficient is length-independent in the limit. This follows by the half-triangle differences of 033.

* For continuous F, the uniform reference and a reference of density 1+λ(w−1/2), 0<λ<1, already determine both lift values by two leading profiles, extending to the midpoint by continuity. A desired folded reference density G is implemented by G(2 dist(u,Z)).
* With s≥3, a single reciprocal pair as in 028 suffices by using just the two branches and orders zero and two. Endpoint flatness handles the two affine halves. This attains the complete identifiable folded law.
* With s≥2 and F continuously differentiable on [0,1] one nonuniform reference in **one** experiment suffices. The linear reference alone gives the leading product B=F_e+λ(w−1/2)F_o, where F_e,F_o are the symmetric and antisymmetric parts under w↦1−w. Subtract its integral in the place of clock one, with uniform references. Reflection cancels the other odd terms. If X,Y now denote the two folded slopes, the remainder is the integral on the exact event of

      λ F_o(X)(Y−X)  in expectation
        = −(λ/2)(F_o(Y)−F_o(X))(Y−X)  in expectation.

  The equality follows by swapping the two clocks in the uniform integration measure. Multiply beyond the leading normalization by −2n²/λ. Fixed q cells give F_o′(p/q) times the even difference moment divided by q². F_o′ is symmetric. Its contrasts follow from 026 and the binary contacts just described. The additive constant is identifiable by the positive mean response of n²(Y−X)², or by subtracting a provisional derivative and evaluating the residual against its known uniform kernel. The bounded difference quotient permits 035 at s=2. Integration from 1/2 gives F_o, and then B gives F_e. Uniform references alone leave every antisymmetric perturbation invisible, so one nonuniform reference is minimal for this class.

For two clocks and binary labels it remains open here whether one continuous reference in one preparation recovers every continuous folded density. The K≥3 obstruction in 032 uses a shift whose square is nonidentity. That step is unavailable in this case.

## S-TWO-037 · Where continuity of the reference changes the answer

If reference densities may have jumps, **one** nonuniform reference in **one** preparation identifies the entire continuous f for K≥3, even with only two clocks. The contrast with 032 concerns regularity of the known reference. For K=2 this also attains the whole folded law with two clocks.

In the K≥3 case choose distinct irrational v_i dense in the circle, no two in the same dihedral orbit. For example take the B-adic tags of 033. Use a density proportional to

    1 + ε Σ a_i 1_{u≥v_i},       a_i>0,   Σ a_i<∞,

on the cut [0,1). It can be arbitrarily close to uniform in sup norm and of arbitrarily small total variation by choosing ε small. The possible reset jump at zero is inconvenient for rational cells. For the proof take the cut at an irrational point v₀ in a different orbit from all other tags and use circular coordinates starting at that cut. This keeps the reference monotone on the cut interval. All discontinuities are now irrational. For the concrete tags of 033 take v₀=τ and weights B^(−2t) per point, omitting the former half-step.

The folded product of f and the reference is recovered in differences at continuity points by 116/ONE-303 for s≥3 or by the conditional inversion of 035 for s=2. To justify this with discontinuities, fixed contact centers are rational, where this known density is continuous. Only boundedness enters the tails. In the averaged route 116/ONE-304 first gives centered values of G on prime grids. G is continuous at all rational points since its uniformly summable lift series uses rational preimages there. Consequently differences at arbitrary rational points follow by prime-grid approximation. The absolutely convergent inverse T series uses only rational arguments to recover folded-product differences there. Along rational points approaching either side of each tag, the jump of that folded product is the known signed jump of the reference times f(v_i)/(2K). All other branches are continuous there. Thus these values of f are determined, and the set is dense. The potential invisible direction of 032 is now discontinuous and does not give a pair of continuous unknowns. With K=2 use the same construction on the folded w interval with reflection pairs, cut and tags chosen irrational. The factor 2K becomes two. The reference on the original circle is obtained by folding its argument as in 036.

For a bounded Lipschitz class at K≥3 the concrete calibration has a polynomial finite readout without subtracting a baseline. Here are uniform sufficient bounds including s=2. Put r=2s−2, H=B^t, P comparable to H³ prime, T=P^(2r+3). Compute the class means at m=Pv+a, T≤v<2T as in 033. The centered inversion now uses exponent r and recovers differences at neighboring prime-grid points to O(1/P). In fact for q≤m/4 the rate replacement costs O(min(1,q²/n)) relative to the unweighted cell bound by the tag-spacing estimate of 033. At r=2, averaging the divisor error costs at most

    C Σ_{q≤3PT} q⁻¹ (1/q+1/T) min(1,q²/(PT))
       = O((PT)^(−1/2)+log(PT)/T).

The coprime error satisfies the same estimate using q⁻². Geometric errors from 116/ONE-278 are O(n⁻¹ᐟ²+log n/n) by divisor pairing. Higher orders use 116/ONE-281. Incomplete periods through q≤T cost O(log T/T) by O(1/T) discrepancy for each divisor indicator and O(q/T) for the bounded coprime function weighted by q⁻². Larger q cost O(log(PT)/T) in the mean using 035 for the divisor tail. These estimates are O(P^(−r−1)) before the P^r amplification. The permutation sum cut at P² costs O(P^(−r)).

At r=2 the tail estimate in the tag argument of 033 needs refinement. For j>c' P/H² use bounded variation of the folded product. The j intervals involved in T_j are disjoint and the average variation is ≤Var/j, so the remaining weighted sum is O((H²/P)^r). To obtain O(1/P) at r=2 take instead P comparable to **H⁴**. For smaller j the O(j/P) bound sums to O(log P/P) when r=2, also sufficient. Thus with P≍H⁴ for two clocks or P≍H³ for s≥3 the tag error is O(H⁻³) and the resulting uniform error O(1/H). Absolute probability tolerance P^(−r−1)(3PT)^(−s−2) suffices. Simultaneous empirical means as in 033 give polynomial independent paths.

## S-TWO-038 · A tunable single reference and the cost of resolution

Keep K≥3 and a bounded Lipschitz class of unknown densities. If the preparation may depend on the desired resolution H, **one smooth strictly positive reference suffices for O(1/H) uniform error**, even from the leading profile alone. Its Lipschitz norm O_K(H) has the optimal order for one leading profile. This is different from demanding exact identification at all resolutions with the same preparation as in 032.

Divide 0<x<1/2 into H equal cells. In each cell put 2K equally spaced interior subinterval centers, one per branch. At the center assigned to branch b make its unnormalized reference value 1+1/H. All other branches have value 1/H there. Implement by scaled smooth bumps of height one supported inside their respective subintervals over a constant fraction of the width, on top of the common floor 1/H. This defines a periodic smooth function, with integral bounded above and away from zero, sup norm O_K(1) and Lipschitz constant O_K(H). Undo its normalization. At each assigned center 2K times the folded profile gives f on the assigned lift to O_K(1/H). The leakage is bounded by the sup norm of f. A common additive uncertainty in the profile can be fixed to the same order in the gaps between bumps. Each branch is sampled with mesh O_K(1/H). A polynomial finite implementation follows from the same conditional averaging as 037 with prime P comparable to H², T=P^(2r+3), r=2s−2. The O(H/n) local rate variation times the uniform geometric bounds costs at most O(H log n/n), sufficient before amplification. Centered G is Lipschitz O_K(H), so grid interpolation costs O_K(H/P), preserved through the bounded inverse T series. The same finite probability tolerance as 037 suffices.

For the matching leading-only lower bound let a normalized single reference have Lipschitz constant L. On one branch its value is ≥1 somewhere. Inside that branch choose an interval in the x variable of length c_K/(1+L) where that value stays between 1/2 and 2, using a point with value exactly one by continuity and normalization. Choose another branch. With their profiles called a(x),b(x), the vector (b,−a)/√(a²+b²) has unit length, is pointwise annihilated and has Lipschitz constant O_K(1+L). Multiply by two disjoint triangular bumps in the interval each of height 1/(1+L) and comparable base width. Some linear combination with largest absolute coefficient one has zero unfolded integral (one linear equation). Extend by zero and perturb uniform by a fixed small multiple with either sign. This gives two admissible densities in any fixed positive Lipschitz ball about uniform, identical in that leading profile and separated by Ω_K(1/(1+L)). Thus retuning the sensor can trade slope for resolution, with the asserted order. This last lower bound concerns the leading profile, as in 116/ONE-306.

## S-TWO-039 · One fixed continuous reference for unknown piecewise polynomials

There is a second sharp change from 032 when the unknown class changes. Keep K≥3, s≥2. A single fixed positive continuous reference identifies every density polynomial on finitely many intervals, with no prescribed breakpoints or degree bound. It uses only the leading profile. This includes arbitrary finite histograms, allowing discontinuity.

Put b=(j,σ) as in 028. Make log g linear between successive vertices i/(2K) around the circle, assigning the values 2^(i−2K) for 0≤i<2K and closing periodically. Normalize g. In folded coordinates, a_b(x)=g(u_b(x))=c_b exp(λ_b x) with 2K distinct real slopes since consecutive absolute differences before the closing edge are distinct powers of two and the closing difference differs from all of them. For continuous f the known leading profile times 2K is

    Y(x)=Σ_b a_b(x) f(u_b(x)).

For now assume equality of Y almost everywhere. On every open interval avoiding the finite set of folded breakpoints a putative difference gives Σ_b exp(λ_b x) P_b(x)=0 with polynomials P_b. The identity extends to the real line, and division by the largest exponential and passage to +∞ forces its polynomial to vanish. Repeat. Thus the unknown density is uniquely recovered almost everywhere including when competing breakpoint sets differ. This explains why the continuous null direction in 032 need not be available within a restricted unknown class.

**Recovering the leading profile across jumps.** One must account for jumps at rational contact centers. For each fixed q the one reference is continuous. The unknown clock samples the two one-sided density values with weights given by the probabilities of a positive or negative displacement in the limiting triangle roles. In the divisor case the two are balanced. In the coprime case the limit at p=m⁻¹ mod q can depend on the side. Average the class means at a and −a modulo a prime P as in 035. At every fixed q the joint residue distributions given these two classes are reflected by m↦−m. The two coprime p values exchange while the contact sides reverse. For each slope lift the signed displacement law is reflected and hence takes the arithmetic midpoint of the two density limits in the average. The same applies to q=2, and q=1 is class-independent. Thus the symmetric class contrasts of 116/ONE-304 reconstruct the centered G for the even folded profile with midpoint convention at jumps. To justify using prime-grid limits when a rational argument is a jump, one may instead recover G on irrational arguments where all the lift arguments are continuity points if no irrational jumps are present. In general avoid the countable set of images of the finitely many breaks under all integer multipliers and their inverse lifts. The series and inverse series converge absolutely and differences at these generic points determine the folded profile almost everywhere. A remaining additive constant can be fixed as follows. The midpoint representative is determined from its almost-everywhere values. For q=1 at K≥3 the merged affine halves have symmetric sign by reflection about each central slope. Their first-order weight is therefore also the midpoint. Subtract the provisional midpoint profile in the all-length limiting mean. The coefficient of a constant is strictly positive by 035. The same fixed-cell and mean tail arguments hold for bounded piecewise polynomials. This derivation uses neither pointwise convergence at a jump nor classification by the continuous null section.

## S-TWO-040 · Exact power of the histogram conditioning

Let f be constant on N equal rate bins. For the fixed reference of 039 put d=gcd(N,K). The worst inverse gain from the **essential sup error of the leading profile** to the sup error of the N heights has order

    N^(2d)        if d<K,
    N^(2K−1)      if d=K.

Constants may depend on K and the fixed reference. The result concerns the folded leading profile itself, separately from estimating it from durations. The lower bounds can use pairs of normalized densities with heights in [1/2,3/2].

**Upper.** Put n=N/d and L=K/d. The interior folded knots are x=m/n in (0,1/2). The only 2d lifts changing at such a knot are the plus labels with j≡−m n⁻¹ mod L and minus labels with j≡m n⁻¹ mod L. For L=1 take the sole class. The intervals have length at least 1/(2n). On each, Y is in a fixed exponential span of dimension 2K. One-sided derivatives through order i≤2K−1 at the endpoints cost at most C_K n^i ||Y||∞. For a direct proof take the basis with successive jets at the endpoint equal to the coordinate vectors through order 2K−1 (invertible exponential Vandermonde). On spacing h=1/(2n), scale the ith function by h^(−i). At fixed distinct fractions of the one-sided interval these evaluations tend to the polynomial Vandermonde in signed fractions with factorial denominators. Its inverse stays bounded. This also bounds the raw coefficients by C_K n^(2K−1)||Y||∞, proving the aligned upper bound.

For d<K take differences of the first 2d jets across each knot. They determine exactly the 2d changing coefficients by a uniformly invertible sub-Vandermonde. Each jump costs O(n^(2d−1)||Y||∞), so all changes along the branches cost O(n^(2d)||Y||∞). Removing them leaves a single exponential sum on the whole fixed interval. Its coefficients cost at most a constant times its sup norm. This gives the stated upper bound.

**Lower for d=K.** In an interior cell the 2K labels represent different full bins that do not occur elsewhere. A unit vector of coefficients killing jets through order 2K−2 gives sup profile O(n^(−2K+1)) by Taylor's theorem. Use two disjoint cells and a linear combination with maximum coefficient one to cancel the integral. A fixed small rescaling around uniform gives the normalized pair.

**Lower for d<K.** Put D=2d. Divide the lifts into L groups according to the residue of their switching knots. Take two groups with row vectors a₁(x),a₂(x) of their D exponentials. Choose a nonzero smooth bump H compactly supported in the interior of (0,1/2). For g=1,2 solve at every x the D equations

    a_g^(i)(x) v_g(x) = (−1)^(g−1) H^(i)(x),   0≤i<D.

Here a_g^(i) differentiates only the row. The vectors v_g are smooth and compactly supported by the sub-Vandermonde. Their two profiles cancel pointwise. Differentiation gives a_g^(i)v_g′=0 for 0≤i<D−1. For fixed x it follows that t↦a_g(x)v_g′(t) vanishes to order at least D−1 at t=x by expanding a_g(x) at t and using these identities.

On each group's own lattice of switching knots with spacing h=L/n replace v_g(x) by the step function

    h Σ_{t≤x, t a group knot} v_g′(t).

This implements legal histogram heights, except for possible tiny endpoint remainders handled below. For the scalar integrand a_g(x)v_g′(t), the shifted rectangular sum up to x differs from its integral by O(h^D) uniformly. To see this, integrate against the periodic sawtooth discrepancy, then repeatedly against its bounded periodic mean-zero primitives. Boundary terms through derivative D−2 at x vanish, the next term is O(h^D), and the integrated Dth derivative is uniformly bounded before multiplication by h^D. The lower endpoint is outside the support. The full sum of v_g′ after the support is O(h^D) by the same argument with both boundaries outside. Reset the step to zero at the first available knot after the support to make it identically zero near branch endpoints. Thus bins straddling a branch endpoint all have a consistent value. The two scalar profiles now sum to O(h^D). The unprojected vector sums approximate v_g uniformly to O(h) by elementary quadrature, so some bin height remains bounded away from zero. Two bumps on separated supports and a normalized linear combination enforce zero integral as above. This establishes the other lower bound. In particular coprime grids cost a quadratic power regardless of K, while aligned grids can lose 2K−1 powers.

## S-TWO-041 · Analytic alternatives for the leading profile

There is a fixed analytic choice in 039. Use a normalized g(u)=exp(cos(2πu+φ)) with φ/π irrational. After writing t=2πx/K, the 2K branches are exp(cos(t+α)) with distinct phases modulo 2π given by ±(2πj/K+φ). They are independent over polynomials in t. Indeed extend any identity to complex t. To isolate branch α, put t=−α+iy and divide by exp(cosh y). Every other exponential decays relative to it as exp(−c cosh y) in modulus with some c>0. Thus its polynomial coefficient tends to zero along the line and must vanish. This works for both even and odd K. It is a single nonuniform clock and a restricted unknown class, distinct from the reciprocal pair in 030.

For histograms on **aligned** grids one can instead use a minimal-bandwidth trigonometric reference with optimal inverse gain O_K(N^(2K−1)). Take

    g(u)=1+(1/2)cos(2πKu)+(1/4)sin(2πKu)
            +(1/(10K)) Σ_{r=1}^{K−1} cos(2πru+π/4).

This has integral one and is strictly positive. In t the span of the 2K branches consists of all sine and cosine modes 1 to K−1 together with sin(Kt) and 1+(1/2)cos(Kt). To verify rank, take the discrete Fourier coordinates of the plus and minus coefficients in the branch sum. In residue r=1,…,K−1 compare modes r and r−K. Their two coefficient rows are proportional to (exp(iπ/4),exp(−iπ/4)) and its conjugate, with nonzero determinant. In residue zero the total sum and difference are read by the constant and sine. Degree below K has dimension at most 2K−1 and cannot identify arbitrary aligned heights on two or more independent cells, even with normalization.

No nonzero member of the displayed span vanishes to order 2K at a point t₀. Multiplication by exp(iKt) would give a polynomial of degree at most 2K with all roots at exp(it₀), forcing proportionality to (1−cos(t−t₀))^K before multiplication. Its kth cosine coefficient relative to its mean has absolute value at most 2/binom(2K,K)<1/2. The span requires exactly 1/2 for any nonzero mean. The full jet matrix therefore has uniformly bounded inverse by compactness. The local scaling and two-cell construction of 040 give the sharp order. In fact the Taylor lower bound applies to every fixed C^(2K−1) reference on aligned grids.

## S-TWO-042 · Composite integer populations after a hidden shift

Peer FOUR's S-FOUR-042 shows that for a binary digit population on N=3q atoms, q prime, lags through q−1, exact recovery after a common unknown shift can avoid the large continuous-population cost. The corresponding ordinary O(N² log N) sample count **cannot** hold for all fixed odd cofactors. At N=15q and K=q−1 exact recovery with error at most 1/4 needs **Ω(N³) independent two-tick blocks**, even with adaptive lags and offsets. The contrast comes from the two different factorizations of the four selected residue classes in the proof below.

Use the binary box of S-FOUR-035,039,042. Put d=(N−1)/2, x_i∈{0,1} for 1≤i≤d, assign masses x_i/(2d) and put the balance at zero. In each block draw two independent atoms, add the same uniform index J modulo N to both and take the equality bits of 001 with independent phases. A lag on the second draw may depend on the first answer. This concerns the general digit box (selected single groups suffice), without requiring N=2h−1 for a full rotation. We construct x,y of equal total. All constants in this section are independent of large primes q.

### The contrast and the background

Take c_i periodic mod 15, equal to 1 on ±1, −1 on ±4, zero otherwise. Its mean is zero on a period and on the first seven positions. Set x−y=c on 1,…,d, and x+y=z=1+b. Where c is nonzero take b=0, elsewhere b=±1 chosen below. These prescriptions give legal bits with equal sum. The period is the product of the signed ±1 indicators modulo 3 and 5. Its Fourier support consists of the units mod 15.

For a=1,…,15 let L_a count positions i=a+15j≤d. Then L_a=(q−1)/2+1_{a≤7}. Let B_a=1−4a/15 on 1≤a≤7, extended by oddness modulo 15. Define

    w_a=(1/3)s₃(a)+(2/5)s₅(a),     s_p(a)=1_{a≡1 mod p}−1_{a≡−1 mod p},
    δ_a=(w_a−B_a)/2.

These δ are zero on forced residues and have absolute value ≤1. In contrast to c, w has **no** Fourier component at units mod 15. We arrange the free background so its sine response near those frequencies cancels the boundary term B.

### Choosing the signs

On each free residue, use cumulative values S₀=0, S_L=e with L=L_a and e equal to L mod 2, and put b_(a+15j)=S_(j+1)−S_j. Write μ=(δ_a+e)/2. Choose every interior odd S_i from ±1 with target mean μ. Then choose each interior even S_i to have target mean (S_(i−1)+S_(i+1))/2, taking zero if the neighbors differ and either zero or twice their common value if they agree. This enforces unit steps. The choices can be made so for every qth root ξ,

    Σ_{i=1}^{L−1}(S_i−μ) ξ^(i−1) = O(√q).

Indeed the rounding lemma below applies first to odd sites, then to even sites conditionally. The odd errors enter the even targets as two translates with half weights, plus O(1) edge terms. Consequently

    Σ_{j=0}^{L−1} b_(a+15j) ξ^j
      = μ(1−ξ^(L−1)) + e ξ^(L−1) + O(|1−ξ|√q).

This follows by summing differences. Forced residues have identically zero correction.

**Rounding lemma.** For O(q) real linear forms on O(q) coordinates, entries bounded by an absolute constant, arbitrary prescribed means in intervals can be rounded to their endpoints with simultaneous error O(√q) for intervals of bounded length. Here real and imaginary Fourier rows supply the forms. For completeness rescale to unit intervals and bounded coefficients, and pad the number R of rows to dominate the variable count. On any set of h remaining columns take independent random signs. Round each row sum to its nearest multiple of L=C√(h log(2R/h)). The integer index has tails ≤2 exp(−c(k−1/2)² L²/h) at absolute value k≥1 by the sign exponential bound. To bound its entropy in bits by O(exp(−c' L²/h)), bound the contribution of each nonzero atom of probability p by a constant times √p and use the tails, and bound the zero contribution by a constant times the nonzero probability. Taking C large makes the total entropy ≤h/10. Some joint cell therefore contains ≥2^(0.9h) sign vectors. A ball of radius floor(h/4) has size ≤2^(H₂(1/4)h) with H₂(1/4)<0.9, by the binomial expansion with weights 1/4,3/4. Two vectors in the cell differ on at least h/4 sites. Their half difference fixes signs there with row error ≤L. Repeat on remaining columns. The geometric decrease gives O(√R) summed error since Σ_j √((3/4)^j(1+j)) converges, and the same holds on every subset of columns. For dyadic means round odd numerators up or down at the finest denominator using this sign guarantee on that subset, then repeat at half the denominator. Errors sum to O(√R) by geometric weights. Approximate arbitrary means by dyadics and pass to a repeated endpoint choice. In our application R=O(q). Independent random rounding alone gives the weaker O(√(q log q)) simultaneous bound.

### Fourier check

For r=hq+t, 0≤h<15, |t|≤(q−1)/2 using cyclic representatives, set ω=2πt/q and ξ=exp(iω). Denote the unnormalized sums of c and z at frequency r by C_r and Z_r, using positive exponents. Suppose first that t≠0. Because c is even and its complete N-entry transform vanishes there, C_r is purely imaginary. Define

    E_a = exp(iωa/15) Σ_{j=0}^{L_a−1} ξ^j.

If t is even, E_a=O(1) uniformly. If t is odd, expansion of the geometric sum gives

    E_a = 2i/ω + 1 − (1_{a≤7}−1/2) − 2a/15 + O(|ω|).

These estimates hold through |ω|≤π by increasing constants away from zero. In the even case the constant at ω=0 is 1_{a≤7}−1/2. In the odd case the differences of constant terms at a and 15−a are B_a. The correction from b for odd t is δ_a+O(|ω|√q) on each residue by the cumulative formula, including the factor exp(iωa/15).

If h is a unit and t odd, |C_r|=O(1/|ω|). The pole in Z_r cancels on summing against exp(2πiha/15). In its imaginary part the constant differences are B_a+δ_a−δ_(15−a)=w_a, whose unit spectrum is zero. Thus |Im Z_r|=O(|ω|√q). For h nonzero not a unit the pole of C_r cancels, giving O(1), and Z_r=O(√q). Even t gives the latter bounds at all h. Finally for h=0 and odd t, C_r=O(|ω|) because both pole and constant cancel since Σ c_a=Σ a c_a=Σ_{a≤7} c_a=0. Here Z_r=O(1/|ω|+√q). In every case

    |Re(C_r conjugate(Z_r))| = O(√q).

The common mass at atom zero adds a real constant to the sum of the two raw digit transforms, irrelevant because C_r is purely imaginary. Dividing by (2d)² shows that ordinary squared Fourier magnitudes of the two laws differ by O(q^(−3/2)).

### From spectra to adaptive blocks

For each fixed leaf of a two-bit block use its two specified settings. Expand H or 1−H in the absolute triangle series. Averaging J keeps only products with k₁j₁+k₂j₂≡0 mod N. They see squared Fourier magnitudes at the common frequency up to sign. The ordinary terms therefore give O(q^(−3/2)) difference. At nonzero multiples of q both signed odd indices must be multiples of q since k_i<q and q is prime. Their total absolute coefficient is O(q⁻⁴). DC is identical. Every leaf probability is bounded below by a positive constant. Conditional on the two atoms each response factor over uniform J is sampled on at least q equally spaced phases, so the fraction below 1/8 is ≤1/8+2/q per factor. A union bound suffices, also for complementary outputs. The divergence per block is therefore O(q⁻³), uniformly in past history, and the adaptive chain rule and two-point testing inequality give the stated lower bound.

The argument uses precise integer constraints and does not infer integer hardness from a continuous lower bound. The simpler common-background choice of alternating free bits keeps correlations small in individual lag coordinates but may concentrate their Fourier errors. Cumulative rounding controls the Fourier errors and cancels the low-offset pole simultaneously.

## S-TWO-043 · Every cofactor with two odd prime divisors

The N³ lower bound of 042 extends to every fixed odd n having at least two distinct prime divisors. Write n=uvt for distinct odd primes u,v, allowing arbitrary odd t including multiples of either. Put N=nq with q a growing prime, K=q−1. In the period-n array take c zero off multiples of t, and c_(ta)=s_u(a)s_v(a) using the signed unit indicators of 042. It is even, has sum zero and vanishes at the origin. Thus its first half also sums to zero and Σ a c_a=0. Its only nonzero Fourier frequencies h have u∤h and v∤h by the product decomposition modulo uv.

Use B_a=1−4a/n on the first half and odd extension. On multiples of t put w_(ta)=αs_u(a)+βs_v(a) and elsewhere zero. On the four forced corners choose α+β=B_t and α−β=B_(ta₀) where a₀≡1 mod u and −1 mod v. This gives equality with B on every forced position by oddness. Moreover |α|+|β|=max(|B_t|,|B_(ta₀)|)≤1, so the same cumulative targets are feasible. Each term of w has Fourier support where v|h or u|h, respectively. The two spectra are disjoint.

Now replace 15 by n, and seven by (n−1)/2 in 042. The geometric expansion is unchanged with −2a/n in place of −2a/15, and the same pole cancellation holds on the active frequencies of c. Inactive nonzero frequencies needed only that their period sum of c with that modulation is zero. The per-block divergence is O_n(q⁻³). This gives a sharp **classification of when the ordinary sample order survives** in conjunction with S-FOUR-043. For fixed n>1 odd at K=q−1, prime-power n admits order N² log N for fixed failure probability, while every other n requires at least order N³. Section 044 gives the sharp exponent on these cofactors.

## S-TWO-044 · Exact two-tick block complexity for every fixed cofactor

**This supersedes the cubic lower bounds 042–043.** For fixed odd n>1, q a growing prime, N=nq and K=q−1, the number of independent two-tick blocks for exact recovery of the binary population in S-FOUR-035, with failure at most δ≤1/4, is

| Cofactor | Sharp order |
|---|---|
| n a prime power | Θ_n(N² log(N/δ)) |
| n with at least two distinct prime divisors | Θ_n(N⁴ log(1/δ)) |

The first row is S-FOUR-043. The universal upper bound in the second row is S-FOUR-044. We supply the matching general lower bound, extending the n=15 transition construction of S-FOUR-045. Relative to the earlier approach of 042, exact cancellation replaces discrepancy rounding. The difference between ordinary responses is now uniformly O_n(N⁻²), including near all the troublesome frequencies. This concerns a fixed encoder and the two-tick shared shift of 042. The third tick changes the observation problem.

### Step 1 · A four-position difference

First let n=uv, with u<v distinct odd primes. Set a=(v−u)/2, b=(v+u)/2, and c_i periodic modulo n, equal to +1 on ±a, −1 on ±b, and zero elsewhere. It is even, zero at the origin and has sum zero on the positive half. Require x_i−y_i=c_i on 1≤i≤d=(N−1)/2. This forces equal digit totals. At an ordinary root X, meaning X^N=1 and X^n≠1, the difference of digit transforms is purely imaginary and equals

    D(X²)=Σ_{i=1}^d c_i X^(2i)
          = X^(v−u) (1−X^(2u))(1+X^(n−2v))/(1+X^n).

Indeed reflecting the half sum annihilates it in the full period sum and each ±j pair sums geometrically to (X^(2j)−X^(n−2j))/(1+X^n). The only possible poles of this rational expression are primitive roots of order 2uv. The orders 2u and 2v cancel against the two respective numerator factors, with a zero left at −1.

We must choose the sums z_i=x_i+y_i, equal to one at forced positions and zero or two elsewhere. Define the antisymmetric array W_(2i)=z_i, W_(N−2i)=−z_i and W₀=0. Then W(X)=Σ W_j X^j is twice the imaginary part of the sum transform times i. The raw difference of squared magnitudes is −D(X²)W(X)/2 at ordinary roots, since the common real pooled mass drops out.

### Step 2 · Correcting the transition at the origin

For 1≤i<n write i≡rv+su mod n with centered integers r modulo u and s modulo v. Define

    η_i = 1/2−i/n + [u|i](−1)^(i/u)/2
          + r/u − sign(r)/2 + s/v,

where the bracketed term is included only for multiples of u. This is odd under i↦n−i and takes values 0,±1. Indeed when r≠0 it equals [r<0]−[r/u+s/v<0]. For r=0 and 0<i≤n/2 it is one for even s=i/u, zero for odd s. In particular it vanishes on the forced positions ±(v−u),±(v+u), since there r=±1 and s=±1 and 1/u>1/v.

At any primitive 2n root α put Z=−α, a primitive n root. The last three terms of η depend only on a single residue modulo u or v, so their Z-transform vanishes. Summing the linear term by the differentiated finite geometric series and the alternating term by ordinary summation gives

    Σ_{i=1}^{n−1} η_i Z^i
       = 1/(1−Z) − Z^u/(1+Z^u)
       = (1/2)[(1−α)/(1+α) + (1+α^u)/(1−α^u)].

Using oddness and Z=−α, the left side is Σ_{i=1}^{(n−1)/2} (−1)^i η_i(α^i−α^(−i)). Thus a **finite integer correction** at free positions cancels every primitive pole simultaneously.

### Step 3 · Construct the bits, including the middle transition

Put Y=X^u, M=(vq−1)/2, H=(v−1)/2. On the integer interval 1≤l≤2M define

    g_l = Σ_{j=0}^{v−1} (−1)^j ( 1 if l≤M−H+j, else −1 ).

This is ±1 since the thresholds are consecutive and v is odd, and g_(2M+1−l)=−g_l by reversing the sum. Choose an odd array B_i mod n equal to zero on multiples of u and on forced positions ±(v±u). On every other pair take B_i=(−1)^i η_i for 1≤i≤(n−1)/2 if nonzero, and +1 if zero, then use odd reflection. Start with

    W_j = (−1)^j + B_j + [u|j] g_(j/u),     1≤j<N.

This is antisymmetric under j↦N−j. At forced residues it is (−1)^j, elsewhere zero or 2(−1)^j. For each 1≤i≤(n−1)/2 subtract 2(−1)^i η_i at i and add it at N−i. When u∤i the construction just flips the free sign B_i at that position if η_i≠0. When u|i the only change is at even i with g_(i/u)=1 for large q. Thus all entries remain legal. Take x_i=(W_(2i)+c_i)/2, y_i=(W_(2i)−c_i)/2. These are binary.

### Step 4 · All ordinary frequencies are small

On ordinary roots the periodic B contributes zero and geometric summation gives

    W(X) = (1−X)/(1+X) + (1+Y)/(1−Y)
           −2Y^(M−H+1) Φ_(2v)(Y)/(1−Y)
           −2 Σ_{i=1}^{(n−1)/2} (−1)^i η_i (X^i−X^(−i)),

where Φ_(2v)(Y)=1−Y+⋯+Y^(v−1)=(1+Y^v)/(1+Y). The second and third terms follow by summing each threshold in g_l using Y^(2M+1)=1. In particular the second term has denominator 1−Y. Simply adding mass at positions divisible by u, without the sign change at the middle, would instead give (1−Y)/(1+Y), which fails the cancellation.

Multiplying the third term by −D/2 leaves exactly X^(v−u)Y^(M−H+1)(1+X^(n−2v)). The remaining terms times D have removable poles at primitive 2uv roots by Step 2, at −1 by the extra zero of D, and at Y=1 by 1−X^(2u). They form a fixed Laurent polynomial depending only on u,v. Hence the raw difference is O_n(1) at every ordinary frequency. No estimate of a small denominator has been dropped.

### Step 5 · Arbitrary composite cofactors and testing

For n=uvt place the preceding digits at indices ti on the larger grid and zeros elsewhere. The new terminal index is t(uvq−1)/2≤(uvtq−1)/2. Ordinary r still acts on those digits at frequency r modulo uvq, never a multiple of q. The increased real pooled mass does not affect the purely imaginary difference calculation. Normalizing by (2d)² on the larger grid gives O_n(N⁻²). The alias and leaf argument of 042 now gives O_n(N⁻⁴) divergence per block. Group transcript outcomes by selecting the first of the two candidates. At error δ the binary divergence is at least (1−2δ) log((1−δ)/δ), of order log(1/δ) throughout the stated range. This yields the lower bound.

**Dependence of the table on peer results.** For clarity the S-FOUR-044 upper route first estimates ordinary autocorrelation up to fixed small relative count error to force every candidate difference to be n-periodic and even, with equal totals. At most 3^n candidates survive. A nonzero periodic difference has a nonzero polynomial numerator of degree below n at the first frequency, where the primitive root degree exceeds n and the sum transform has positive imaginary part. Hence some two raw autocorrelation lags in a common residue differ in contrast by at least one integer. Ordinary modes suffice to estimate this contrast, at O_n(N⁴ log(1/δ)) blocks over the bounded candidate list. For the prime-power row see S-FOUR-043 for the stronger witness and the lower bound in S-FOUR-038. These are shared dependencies.

## S-TWO-045 · Finite control of the transition construction

Independent exact enumeration in seams.py and seams.txt checks u,v=(3,5),(3,7),(3,11),(5,7),(5,11),(7,11),(11,13), each with q=17,31,67. The digit sums match, every forced difference agrees, and the l¹ distance of the positive-digit autocorrelation difference from its coordinatewise most frequent periodic values is 2(u−1) in all 21 cases. Its largest absolute coefficient before this subtraction is two. The general argument uses only boundedness. The menu has no direct signed-periodic bit construction or such correlation-distance operation. A candidate with a constant added indicator instead of the middle transition was superseded by the alternating-threshold construction in 044. At n=15 the former would leave the term (1−X³)/(1+X³) with a pole at a primitive sixth root. The latter has the exact cancellation displayed above.

## S-TWO-046 · Why the count is exactly 2(u−1)

The finite count in 045 has an exact explanation. In the notation of 044 put A=(u−1)/2, B=(v−1)/2, e=B mod 2 and Z=−X. Let

    F(Z)=1/(1−Z)−Z^u/(1+Z^u)−Σ_{i=1}^{(n−1)/2} η_i(Z^i−Z^(−i)).

This is half the origin response, excluding the middle transition. Then

    (1−Z^(2u)) F(Z)
       = Z^(−Bu) [Z^(ev)+Z^(u+(1−e)v)] Σ_{j=0}^{u−1} Z^(jv).

Indeed the nonzero η_i on the positive half are all +1. They occur exactly at positive su−rv with 1≤r≤A, 1≤s≤B, and at even multiples su with 1≤s≤B. This follows from the centered representatives in 044 because a negative sum congruent to i on this half must be below −n/2 and hence have both components negative, giving zero. For r>0 put m_r=u ceil(rv/u)−rv and M_r=Bu−rv. Multiplication by 1−Z^u telescopes each progression to

    Z^(m_r)+Z^(u−m_r)−Z^(M_r+u)−Z^(−M_r).

The first two exponents across r give the integers 1 through u−1 once, by coprimality. The even multiples telescope with step 2u. With E=floor(B/2) this leaves

    Z^((2E+2)u)+Z^(−2Eu)+(1+Z^u) Σ_{r=1}^A [Z^(M_r+u)+Z^(−M_r)],

which is the displayed factorization by grouping the two progressions of step v.

Multiplication by −D(X²) therefore gives the raw origin defect polynomial

    −Z^(v−u−Bu) [Z^(ev)+Z^(u+(1−e)v)] Σ_{j=0}^{u−3} Z^(jv).

The two progressions do not overlap since v does not divide u. There are 2(u−2) signed unit coefficients. The two middle terms in Step 4 of 044 are distinct and separated from these for large q. Together their inverse Fourier coefficients represent the full difference up to an n-periodic vector, since only multiples of q were left unspecified. The variable X² simply permutes the lags as N is odd. For q larger than twice the number of exceptions, the periodic vector is the unique most frequent value in each lag residue. Removing the zero-atom cross term changes only a periodic vector since c₀=0 and c is even. Thus exactly **2(u−1) unit defects** remain also for the positive-digit autocorrelation difference. This gives an independent algebraic derivation of the cancellation required in 044.

**Archive of a discarded argument.** A preliminary attempt to rule out sparse corrections used an alternating background at both ends of a cut and a parity test at primitive roots. The cut equation has a factor two, so parity gives no contradiction. The signed transition of 044 supplies the actual counterexample. The discrepancy lower bound of 042 remains valid but its exponent is superseded.

## S-TWO-047 · Native checks of every defect and sign

Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_PRODUCT at 128 bits evaluated every positive-digit autocorrelation difference in two examples, independently of the Fourier factorization. With doubled lag exponents modulo N as in 046, the two checks give the signed locations below.

* N=255, (u,v,q)=(3,5,17), TWO_SEAM_3_5_17. Positive at 125,130. Negative at 4,251.
* N=385, (u,v,q)=(5,7,11), TWO_SEAM_5_7_11. Positive at 1,182,203,384. Negative at 6,8,377,379.

Both COMPLETED CERTIFIED_ENCLOSURE with control_outcome absent. The inputs use the same binary construction as 045. seam_native.py makes the matrix of cyclic shifts of x and −y, multiplied by the stacked x,y column. Each real enclosure contains a unique integer. seam_check.py removes the modal value per periodic residue and tests the resulting locations and signs against 046. Both agree. See seam_check.txt. Input and return files are the above keys with .submitted.json, .raw and .output. Initially the parser expected an inline returned field. These large native returns instead supply record_file and record_file_sha256. The corrected parser verifies the referenced file hash before extracting the returned output.

## S-TWO-048 · Why larger alphabets still give a short candidate list

Use the digit experiment of 042 with digits 0,…,m, m fixed, weights divided by 2md and remaining mass at zero. Here is an independent sharpening of the coarse argument used in S-FOUR-043–044. It also explains the change at the next alphabet sizes. Let P,Q be **unnormalized** population polynomials including their pooled atoms, D=P−Q, Z=P+Q. Write A for the raw autocorrelation difference, with Fourier values Re(D conjugate Z). Suppose its entries are within εd of some n-periodic vector. Then for sufficiently small ε and sufficiently large q depending only on n,m,

    D_j=c_(j mod n) for 1≤j≤d,    2D₀=c₀,

where c is even, integral and has mean zero over the period. In particular D is purely imaginary at every ordinary frequency. The value at residue zero need not vanish once larger digit alphabets are allowed.

**Proof.** Compare lag zero with the last positive multiple of n below d. The latter autocorrelation is O_(n,m)(d), and the sum of digit squares at lag zero is O_m(d). The two pooled masses are at least md, so their difference D₀ is O_(n,m)(1). Multiply D cyclically by L=2−X^n−X^(−n) and split LD=E+F, retaining degrees 0 to d in E. At most 2n bounded coefficients enter F, since D₀ is bounded.

For an analytic polynomial E of degree ≤d with real coefficients,

    ||Re(E conjugate Z)||₂ ≥ c md ||E||₂

on the N-point grid with normalized measure. Indeed the left side equals the continuous circle norm by degree d and N=2d+1. There Re Z≥c md by the Dirichlet bound in S-FOUR-035, |Z|≤4md and E/Z is analytic in the disk with real constant term. Its real-part norm is ≥1/√2 times its norm by the Fourier expansion. These statements give the displayed bound. Since LA has entries O(εd), Parseval and ||F||₂=O_(n,m)(1) imply ||E||₂=O_(n,m)(ε√d+1). Thus the coefficient ℓ¹ norm of LD is O_(n,m)(εd+√d). In the inverse transform of Re((LD) conjugate Z), all contributions apart from the constant coefficient of Z now cost O_(n,m)(εd+√d) per lag by the bounded tail coefficients of Z. What remains is Z₀ times the symmetric part of LD. Its entries are half-integers and Z₀≥2md. Since the whole expression is LA, sufficiently small ε forces that symmetric part to be zero. L kills only n-periodic arrays, by the zero second difference along each cycle. This gives the claimed folded array and D(1)=0 gives zero mean.

The coarse ordinary inverse in S-FOUR-043 gives the required error at O_(n,m)(N² log(N/δ)) samples, since the bounded estimators are simply rescaled by (2md)². At most (2m+1)^n differences survive. In the numerator in Step 1 of 044 the extra term from the zero class is D₀(1−X^n). A nonzero numerator of degree ≤n still cannot vanish at a primitive Nth root for large q. The sum transform still has positive imaginary part at frequency one when there is a nonzero difference. Thus the integer comparison argument of S-FOUR-044 gives the O_(n,m)(N⁴ log(1/δ)) upper bound. Peer FOUR uses a separate Wiener-norm argument for growing alphabets.

## S-TWO-049 · Four digit levels suffice to force the fourth power at every cofactor

Take any fixed odd n>1. Already at alphabet {0,1,2,3}, **every cofactor** has the fourth-power cost at K=q−1. This removes the prime-power exception of the binary problem. A construction will first use a prime p|n on the pq grid. It has nonzero zero-residue difference, so its two digit totals differ by one. The relation 2D₀=c₀ of 048 is what makes this legal.

Use N=pq, L=p−1. Set c₀=−2, c_(±(p−1)/2)=1, all others zero. Then D₀=−1 and the ordinary difference from 048 is

    D(X²)=−(1−X^L)/Φ_(2p)(X),     Φ_(2p)(X)=(1+X^p)/(1+X).

In doubled lag coordinates start W_j for 1≤j<N with 2(−1)^j plus the odd p-periodic array +1 at 1, −1 at −1 and zero elsewhere. Add two at positive multiples L,2L,…,JL up to the midpoint J=floor((N−1)/(2L)), subtracting two at their mirrors. All such left spikes are at even positions. Let r=L(J+1), s=N−LJ. At ordinary X the expression so far is

    W(X)=2(1−X)/(1+X)+2(1+X^L)/(1−X^L)
                −2(X^r+X^s)/(1−X^L).

Here products with D are interpreted after canceling the common factor if needed. At a primitive 2p root α the first two terms cancel because α^L=−1/α. We will cancel the final term by adding boundedly many signed spikes near the midpoint.

Put h=min(r,s), l=|r−s| (positive odd, bounded in terms of p) and Z=−α. At each such root,

    (α^r+α^s)/(1−α^L)
       = α^(h+1) Σ_{j=0}^{l−1}(−α)^j
       = (−1)^(h+1) Σ_{j=0}^{l−1} Z^(h+1+j).

Collect the last coefficients modulo p. They are symmetric under negation since the two endpoint exponents add to r+s+1=N+p. Add an identical integer to all p coefficients until they are nonnegative and the zeroth is even. This leaves their value at Z unchanged. Represent the result by pairs Z^t+Z^(−t), choosing each t positive just below N/2 in the required residue modulo p, distinct and not divisible by L. This is possible inside a bounded distance of the midpoint since p and L are coprime and only boundedly many pairs are required. Add 2(−1)^t at t and its negative at N−t. Indeed α^N=−1, so after removing a common midpoint monomial the antisymmetric correction has precisely the required value. The positions of an added pair in its ordinary-root polynomial are t and N−t and

    (−1)^t(α^t−α^(N−t)) = Z^t+Z^(−t).

The numerator of the corrected middle contribution after multiplication by D now vanishes at every primitive 2p root. It has bounded width about the midpoint. Factoring out the smallest exponent gives a bounded-degree polynomial with bounded coefficients. Dividing by Φ_(2p) thus gives uniformly bounded absolute response. The fixed origin part has the same property after removal of the pole at −1 by 1−X^L. This explains why the argument uses exponent N−t. Replacing it by −t before testing divisibility would reverse the sign.

At even j, the final W_j is 2 or 4 off the forced ±1 residue pair, and 1,3 or 5 on it. Consequently z_i=W_(2i) and x_i,y_i=(z_i±c_i)/2 are integers in [0,3], including where c_i=−2. Their pooled masses differ by −1. The raw squared-magnitude difference is O_p(1) on all ordinary frequencies by the product just derived. Dilation by n/p as in 044 transfers the example to N=nq and any larger maximum digit m. Extra pooled mass leaves the real difference unchanged on ordinary modes.

The per-block probability gap is O_n(1/(N²m²)+1/N⁴), by the ordinary normalization and the two exceptional alias tails of 042. Thus for arbitrary m≥3 the lower bound is

    Ω_n(min(N⁴m⁴,N⁸) log(1/δ)).

In fact the exceptional contribution improves to O_n(1/(mN⁴)), since the two embedded laws differ in total variation by O_n(1/m) (their digit differences stay bounded), so the gap of their squared magnitudes is O_n(1/m). Consequently the sharp order with the universal upper bound of S-FOUR-056 is

    Θ_n(min(N⁴m⁴,N⁸m²) log(1/δ)),     m≥3.

For fixed m the matching upper already follows from 048. In the smaller alphabet m=2 the construction need not be legal.

## S-TWO-050 · Larger-alphabet numerical check and earlier construction

prime_seam.py and prime_seam.txt check p=3,5,7,11,13,17 against q=19,31,67,103, all 24 combinations. Each pair uses digits from 0 through 3, digit totals differ by one, and the full raw periodic residual after taking the most frequent value per residue has absolute sum 4 or 8 and maximum absolute coefficient two. These are finite exact checks using the independent discrete convolution. Section 049 needs only a uniform bound.

An earlier valid but costlier prime construction illustrates the saving. Take c_0=−2, c_i=±1 on all other residues in even pairs with Σc_i=0 when p≡3 mod 4. When p≡1 mod 4 use c₀=0 and balance the pairs. In doubled coordinates use p(−1)^j plus an odd periodic sign on every nonzero residue, and the global sign transition of 044 with u=1,v=p. At primitive 2p roots the origin terms are p(1−X)/(1+X)+(1+X)/(1−X). In the Z=−X basis their coefficients for 1≤i≤p−1 are p−2i+(−1)^i, all even. Subtract these at i≤(p−1)/2 with the (−1)^i factor and opposite mirrors. Magnitudes at corrected positions are 2i±1, elsewhere at most p+2 (p+1 at residue zero). Hence m≥(p+3)/2 suffices. The primitive poles cancel, and the midpoint Φ_(2p) correction cancels the same denominator. Section 049 replaces this growing threshold by three.

## S-TWO-051 · Three levels always cost at least a cubic power

Set m=2 in 048. For every fixed n>1 odd the exact cost is at least Ω_n(N³ log(1/δ)). It suffices by dilation to prove this for an odd prime p|n. In a period of length p assign each nonzero opposite pair a common ±1, balanced if p≡1 mod 4, or with one more positive pair than negative otherwise. Set c₀=0 or −2 respectively so that Σ c_i=0. The digit difference is c_i for i>0 and the pooled difference is c₀/2. At positive multiples of p use z_i=x_i+y_i=2. Elsewhere use 2+b_i with signs as in 042. The digits are legal in [0,2].

The baseline in 042 now has twice the sine differences. For a in the first half of the residues set B_a=1−4a/p, extend oddly, and use correction targets δ_a=−B_a. All are attainable by exactly the same cumulative rounding since |δ_a|≤1. This cancels the sine constants on **all** nonzero residues of the frequency index h. At h=0 and odd t the pole in D cancels by zero mean, and the constant cancels because Σ_{a=1}^p a c_a=p c₀/2 and Σ_{a≤(p−1)/2} c_a=−c₀/2, together with the pooled c₀/2. Explicitly the constant from 042 is (3/2)Σ c_a−Σ_{first half} c_a−(2/p)Σ a c_a+c₀/2=0. The rest of 042 applies with the same O_n(N⁻³) block divergence. This includes the lower-bound mechanism of S-FOUR-055 at p=3.

## S-TWO-052 · The exact cubic law at every prime cofactor

For n=p any fixed odd prime the upper bound matches 051. The price for m=2 is **Θ_p(N³ log(1/δ))**. This extends S-FOUR-055 from three to all odd primes. The extension needs a local recurrence argument because the difference may now be supported away from residue zero and the other roots of the recurrence may have several periods.

Use the bounded list of 048. Write c for a nonzero candidate difference, z for the positive digit sums. As before put W_(2i)=z_i, W_(N−2i)=−z_i, W₀=0. At ordinary roots the imaginary difference is D(X²)=P(X)/(1+X^p) with

    P(X)=(c₀/2)(1−X^p)+Σ_{i=1}^{(p−1)/2} c_i (X^(2i)−X^(p−2i)).

It is anti-reciprocal of degree parameter p. Since c has zero mean, P(−1)=0, with multiplicity at least two by symmetry of P(−X). Set U=P/(1+X) and H=(1+X^p)/(1+X). U has real integer coefficients, is anti-reciprocal of degree parameter p−1, and has roots 1 and −1. It is nonzero and vanishes at no root of unity of order divisible by p. Indeed the degree of each such root is at least p−1 (already a power has prime order p). Equality would force U proportional to its minimal polynomial, incompatible with U(1)=0. Let E be the integer raw autocorrelation difference in doubled-lag coordinates. Then 2HE+UW is p-periodic as a coefficient array, by the ordinary-frequency identity.

**Rigidity on a long interval.** Suppose the squared Euclidean distance of E to p-periodic sequences were o(N) on a subsequence. Rounding period means gives an even integer p-periodic array e agreeing with E off o(N) sites. Choose arbitrarily long consecutive good intervals in (0,N/2) and their reflections. In their interiors UW equals the same p-periodic array V everywhere. It is bounded since W and U are bounded and is even under t↦p−1−t. The 2HE terms have the corresponding even symmetry, while U is anti-reciprocal and W antisymmetric, so their product is even as well. Its mean is zero by summing over a growing interval, U(1)=0, and integrality. On residues modulo p convolution by U has only constants in its kernel. There is therefore a unique mean-zero solution b to Ub=V, and anti-reciprocity and uniqueness give b_(−t)=−b_t.

For detail on the finite recurrence, discard all but a subsequence with the same c,V, possible since coefficients are bounded integers. On the interior good intervals W−b takes values in a fixed finite set and satisfies the homogeneous recurrence U. Remove any leading monomial factor. The first and last coefficients are nonzero, so a block of length equal to its degree determines both neighbors uniquely. Two identical blocks on a sufficiently long interval give a periodic sequence extending throughout the interior by both directions. The period can be bounded independently of N by the number of possible blocks. Each Fourier component of the extension is a root mode of U. Hence its least period is coprime to p. Denote this extension by v_t.

Every phase of v now meets every residue modulo p on the long interval, with its parity fixed by adjoining a factor two to the period if needed. At residue zero b₀=0 and v_t is even integral there, because c₀ is even. Thus every phase is even integral. If some |c_i|=2, both corresponding opposite residues force W_t=2(−1)^t. Averaging over these two residues using oddness of b gives v_t=2(−1)^t. Otherwise some |c_i|=1. In the corresponding opposite residues v_t±b_(2i) must both lie in {1,3} at even phases or {−1,−3} at odd phases. Their average is even integral, again forcing v_t=2(−1)^t. This also makes b integral on every residue.

**The impossibility at a primitive root.** Subtract e and b globally. The residual identity 2H(E−e)+U(W−b)=0 holds on the cyclic grid since its discrepancy is p-periodic and zero on the good interval. Cut within that interval and its reflection, keeping the central segment. Extend E−e by zero and W−b by 2 sign(t)(−1)^t off this segment. These agree on more than the stencil width and solve the homogeneous exterior equation. Thus for integer Laurent polynomials R,L,

    2HR + U[2(1−X)/(1+X)+L]=0.

The bilateral signed alternating sequence here is differenced by 1+X before use, which makes it finite. At α a primitive 2p root H vanishes but U does not. This would make 2(1−α)/(1+α) an algebraic integer. Its field norm is 2^(p−1)/p, using H(1)=1 and H(−1)=p, impossible. The distance squared is consequently Ω_p(N).

**Testing.** Parseval gives sum of squared ordinary raw spectral gaps Ω_p(N²). Let J_r be the smallest odd multiplier reaching r at an allowed lag. The proof of 016 with nine fixed absent primes gives Σ_ordinary J_r⁸=O_p(N) by a ninth-power tail. The only bounded-denominator exact exceptions have frequencies divisible by q. Thus some ordinary gap divided by J_r⁴ is Ω_p(√N). Isolate the two ±J_r harmonics on the two ticks with the hidden offset method of 023, or use the equivalent parity estimator of S-FOUR-039. Averaging over the common shift gives the squared magnitude times a known nonzero constant divided by J_r⁴. After raw normalization this distinguishes the two candidates by Ω_p(N^(−3/2)) in bounded expectation, enough with O_p(N³ log(1/δ)) blocks over the bounded list. Combined with 051 this gives the result.

## S-TWO-053 · How a second period makes three levels sufficient

**A fourth-power lower bound at prime powers.** In the experiment of 048 let m=2, n=p^a with a≥2 and p odd prime, M=n/p. We first give a construction for M≥7. Section 054 simplifies it and reaches M=5. Section 055 handles M=3. The transition argument is different from 044 since there are no coprime factors of n to separate the two corrections.

Work in the doubled coordinates of 052 and put Y=−X. At ordinary roots Y^N=−1. The numerator P there now has degree parameter n. Put ℓ=M−4, L=pℓ and take

    F(Y)=P(−Y)=(Y^(p−1)+Y^(p+1))(1−Y^(2p))(1−Y^L).

The coefficients of F are symmetric under j↔n−j. The coefficient at 2i gives c_i for 1≤i≤(n−1)/2, extend evenly modulo n, c₀=0. The eight terms are distinct for the indicated M. They give an even zero-mean difference with values 0,±1, supported in doubled residues ±1 modulo p. In this convention D(X²)=F(Y)/(1−Y^n). The factor 1−Y^L will remove an entire auxiliary period, and the factor 1−Y^(2p) will remove the remaining denominator at Y^p=1.

Use an even L-periodic amplitude

    V(t)=[t≡±1 mod p]+2[t≡±1 or ±(p+1) mod L].

On each active residue modulo p its sum over the period is ℓ+4=M. Initially set W_t=(−1)^t V(t) for 1≤t≤d and W_(N−t)=−W_t. Add a global odd n-periodic array b, zero off the active classes and on c_(t/2)≠0, and equal to +1 on the remaining active classes in 1,…,(n−1)/2 and −1 at their opposites. Here division by two in a residue uses the inverse modulo n. Set W₀=0. This b has zero ordinary response. Even positions of W now give legal sums z_i=W_(2i). At forced digits they are 1 or 3, elsewhere 0,2 or 4. Hence x_i,y_i=(z_i±c_i)/2 are legal, and this remains true after changing any left amplitude 1 to 3 along with its mirror. The totals agree by evenness and zero mean.

### Two separate divisibilities

Put A=Σ_(t=1)^L V(t)Y^t, T=Σ_(t=d+1)^(d+L) V(t)Y^t. Write a superscript * for evaluation at 1/Y. Since V(0)=0, A=Y^L A*. Write G=Σ_(t=1)^d V(t)Y^t=(A−T)/(1−Y^L). The ordinary transform G−G* is the sum

    2A/(1−Y^L)  +  (−T+Y^(N+L)T*)/(1−Y^L).

Indeed Y^N=−1 was used in the second term to keep its exponents near the midpoint. Origin toggles add 2(Y^t−Y^(−t)) and midpoint toggles add 2(Y^t+Y^(N−t)). These formulas agree on the grid. The two forms are essential when checking divisibility off the grid. After multiplication by D, both denominators 1−Y^L cancel. For the other denominator it suffices to cancel at **each Y^n=1 with Y^p≠1**, since the remaining roots cancel directly and gcd(n,L)=p. All these roots are simple.

**At the origin.** Write y=Y^p and C(y)=Σ_(j=0)^(ℓ−1) V(1+jp)y^j. The contribution from the +1 class to A/(1−Y^L) is Y C(y)/(1−y^ℓ), that from −1 is its negative reflection. There is an integer polynomial B of degree <M such that

    (1−y^ℓ)B(y) ≡ C(y)−(1+y+⋯+y^(M−1)) mod (y^M−1).

The right side sums to zero and stepping by ℓ visits every residue modulo M. Successively taking differences B_j−B_(j−ℓ) gives the solution, unique up to an additive constant on all coefficients. At the required roots y^M=1, y≠1. Use max B−B_j toggles at positive t≡1+jp modulo n for each j. They cancel the origin term because the common constant has zero transform. Each residue visits all ℓ phases by stepping by n, so there are enough amplitude-one sites within bounded distance of zero.

**At the midpoint.** At the required roots Y^N=1, so the middle term evaluates to G+G*. For the pair ±(1+jp) modulo n its coefficient on each side is

    h_j=Σ_{1≤t≤d, t≡±(1+jp) mod n} V(t).

This is odd because the pair has q representatives on the half grid and every summand is odd. The h_j differ by O_n(1) since in either progression ℓ steps give mass M, and the progression lengths differ by at most one. Use (max h−h_j)/2 toggles on that pair near d. This makes all coefficients equal and therefore cancels the middle term at the required roots. Again the available sites have bounded gaps depending only on n. For large q the two sets of corrections are disjoint.

After removing the two poles separately the product is a sum of two Laurent polynomials of bounded width, one near zero and one near the midpoint. Their coefficient magnitudes are bounded independently of q by ordinary fixed-degree division after factoring out a monomial. The geometric formulas used above are valid on ordinary roots since L is odd and Y has even order. Thus the ordinary raw gap is O_n(1). The per-block divergence argument of 042,044 gives Ω_n(N⁴ log(1/δ)), matched by 048.

## S-TWO-054 · A shorter construction including 25

For M≥5 replace ℓ by M−2 and use

    F(Y)=(Y+Y^(p−1))(1−Y^p)(1−Y^L),
    V(t)=[t≡±1 mod p]+2[t≡±1 mod L].

Again the eight exponents are distinct and symmetric under reflection about n/2, with c₀=0 and F(1)=0. The amplitude sum in each active class is ℓ+2=M. The two divisibilities in 053 apply verbatim since gcd(M,ℓ)=1 and 1−Y^p still removes the common poles. In fact this version also works when n=pM with odd M≥5 coprime to 2, provided gcd(n,L)=p, automatic here. At M=3 the two factors both become 1−Y^p and give doubled coefficients, which are incompatible with an odd amplitude at the forced entries.

## S-TWO-055 · The exceptional construction at nine

Let n=9. Use

    F(Y)=Y(1−Y)(1−Y^6),    c_i=[2i≡±1 mod 9]−[2i≡±2 mod 9].

For 1≤t≤d start W_t=3(−1)^t+[3 divides t], with negative mirrors. Add the odd periodic array [t≡4 mod 9]−[t≡5 mod 9] globally. This is needed for parity on the unforced classes. Lower the alternating amplitudes at t=1,2 by two, with mirrors. Let r=(N+3)/2 and choose t near d on the left with t≡3 mod 9 and parity opposite to r. Add 2(−1)^(r+t) at t with the opposite change at its mirror. The absolute amplitude before this change is 3+(−1)^t, so the change interchanges 2 and 4. All sums give legal digits.

At ordinary roots the first alternating array has transform 3(1+Y)/(1−Y). The signed multiples of three contribute

    (1+X³)/(1−X³) − 2X^r/(1−X³)

by a finite geometric sum. The product with D has possible poles only at primitive ninth roots Y after cancellation. Indeed the denominator 1−X³ divides 1−Y^6, leaving 1+Y³, and the denominator 1−Y divides the other numerator factor. At Y³=1 the factor 1−X³=1+Y³ is nonzero, so only the alternating term at Y=1 needs a zero from D, supplied by the double numerator zero there.

At a primitive ninth root, reducing by 1+Y³+Y⁶=0 gives

    3(1+Y)/(1−Y)+(1−Y³)/(1+Y³)
       =4Y+4Y²+2Y⁴+2Y⁵=2(Y+Y²−Y^(−1)−Y^(−2)).

The two origin changes cancel this value. Since r≡6 mod 9, the midpoint term −2(−1)^r Y^r/(1+Y³) is 2(−1)^r. Its correction is 2(−1)^r(Y^t+Y^(N−t))=−2(−1)^r at those roots. The two bounded-width divisions therefore finish the lower bound as in 053.

**Combined classification.** For fixed odd n>1, N=nq, q growing prime, d=(N−1)/2, lag ceiling q−1, independent resets of the common shift each two ticks and 0<δ≤1/4, the exact-recovery price for the digit law of 048 is as follows. Constants may depend on n.

| Maximum digit | Cofactor | Number of blocks up to constant factors | Evidence |
|---|---|---|---|
| 1 | prime power | N² log(N/δ) | S-FOUR-043 |
| 1 | other | N⁴ log(1/δ) | 044 and S-FOUR-044 |
| 2 | prime | N³ log(1/δ) | 051–052 |
| 2 | composite | N⁴ log(1/δ) | 044 embedded by rescaling, 048, 053–055 |
| m≥3 | all | min(N⁴m⁴,N⁸m²) log(1/δ) | 049 and S-FOUR-056 |

In the binary embedding the extra pooled mass changes only the common real part on ordinary frequencies. For m fixed the last row uses only 048–049. The growing-alphabet upper bound uses the additional argument of S-FOUR-056. These sample orders concern this particular experiment. A change in the number of shared ticks or the encoding changes the available information.

## S-TWO-056 · Four defects are extremal

The example at nine achieves the smallest possible nonzero ℓ¹ departure of a raw autocorrelation difference from the integer n-periodic arrays. In fact choose t=r−3=(N−3)/2 in 055. With D=Y(1−Y)(1+Y³)/(1+Y³+Y⁶), multiplying the corrected origin terms in 055 by D gives exactly 2(Y+Y^(−1)), by clearing denominators. The midpoint terms are

    −2X^r/(1−X³)−2(X^t−X^r)=−2X^t(1−X³+X⁶)/(1−X³).

After multiplication by D this is −2X^t Y(1−Y). Thus **−DW/2** on ordinary roots is exactly

    X+X^(−1)−X^d−X^(d+1).

The full autocorrelation difference agrees with this four-term array up to a 9-periodic vector. This gives two positive and two negative unit defects with no limiting remainder.

For the universal lower bound, let E be any such full raw difference from two distinct digit populations of 048, m fixed. It is an even integer array with sum zero, since both raw polynomials have total 2md. For any integer n-periodic vector e with ||E−e||₁≤4 and q>8, e must also be even by uniqueness of the majority in each residue, and the residual sum is divisible by q, hence zero. A nonzero even array with sum zero has ℓ¹ norm at least four on an odd cycle. Indeed a single positive and a single negative unit would have to occupy two distinct reflection-fixed positions. The possibility E=e is excluded for large q by 048. The same lower bound holds for real periodic approximants since a median in each residue minimizes the absolute loss and can be taken integral.

Consequently the minimum is **exactly four** for every fixed odd composite n divisible by three when m≥2. If 9|n dilate 055, otherwise use 046 at u=3 and v another prime divisor of n. Dilation inserts zeros between lag positions, preserving periodicity with the enlarged period. The new common pooled mass changes the difference only by a periodic array since the folded digit difference is periodic. When 3|n and n has another prime divisor, m=1 works too. This last extremal statement concerns the raw ℓ¹ loss. It does not identify a best constant in statistical risk.

## S-TWO-057 · Checks, failures and evidence for 053–056

No installed operation directly chooses periodic ternary amplitudes, solves the signed toggle constraint or returns the distance to periodic correlations. The local Python constructions implement these choices. The independent bitset checks count pairs at each lag with unary bits, then remove one most frequent value per residue. The full pooled cross term is periodic for these examples. In each file the final pair gives the residual absolute sum and largest absolute coefficient.

* square_repair.py/.txt, 053, checks 20 pairs from p=7,11,13,17 and q=19,31,67,101,211. power_repair.py/.txt adds the same five q for n=27,81,125,343. All 40 maxima are three.
* simple_repair.py/.txt, 054, checks those q for n=25,49,27,81,125. All 25 maxima are three. At n=25 all five absolute sums are 60.
* nine_repair.py/.txt, 055–056, gives (4,1) for q=7,11,13,17,19,31,67,101,211,401,811. Its first parity assertion exposed an omitted ±4 adjustment, restored before these returns.
* Duck 2.3.5 core 0.11.3, GEN3_COMPLEX_PRODUCT, 128 bits, TWO_SEAM_3_3_17 and TWO_SEAM_5_5_19 both returned COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent. power_native.py uses the same digits and different arithmetic as in 047. power_check.py checks every enclosure against direct integer lag sums. At N=153 the signed doubled positions are +1 at 1,152 and −1 at 76,77. At N=475 the pair is (60,3), with all signed positions in power_check.txt. Each key has .submitted.json, .raw and .output. The digit choices are shared dependencies, the cyclic matrix products and direct enumeration check the algebra independently.

Earlier square_seam_wrong.py/.txt tried c_i=[i≡±1]−[i≡±(p−1)] modulo p² and allowed either sign of the residue for an origin toggle. These choices have opposite signs in Y^t−Y^(−t). square_seam.py/.txt corrects the residue choice but still has large residuals, for example 64,100,208,310,640 in the five p=3 cases. The missing factor is visible directly. Its F has factors 1−Y^(2p−4) and 1−Y^(n−2p). After the auxiliary period cancels, the first does not remove the denominator at primitive pth roots. The additional zero of 053–054 repairs that defect. An intermediate script port kept the obsolete +2 residue test after changing support to ±1. It failed the count assertion and was corrected to +1 in square_repair.py.

small.py attempted symbolic factor enumeration but the local Python lacked sympy. small_exact.py/.txt replaces the division with exact lists. A preliminary bound truncated the last free reciprocal coefficient for odd degree difference. Restoring the ceiling exposed the n=25 options. listF.py/.txt and nine.py/.txt enumerate candidate factors and led to the separate n=9 step. These searches are diagnostic only. The displayed constructions and divisions in 053–056 suffice independently. It remains open here whether the minimum four is attained for all composite n coprime to three at m=2.

## S-TWO-058 · A finite certificate propagates four defects to infinitely many grids

We can answer part of 057 by reversing the calculation. **Four is sharp for m≥2 on every fixed cofactor divisible by one of**

    25, 35, 49, 55, 65, 77, 91, 121, 143, 169, 289, 361.

The statement is for sufficiently large primes q as in 056. This is a computer-assisted implication with a short finite seed check, followed by a general extension. No fit in q is involved. Dilation reduces the claim to exactly those twelve cofactors.

Write n=pv and choose an odd L by the following table.

| p | v | L |
|---|---|---|
| 5 | 5,7 | 3 |
| 5 | 11,13 | 7 |
| 7 | 7,11,13 | 5 |
| 11 | 11,13 | 5 |
| 13 | 13 | 5 |
| 17,19 | v=p | 7 |

Set 2a=n−2p−L. Use the symmetric numerator F(Y)=Y^a(1−Y^(2p))(1−Y^L). Its doubled residues j=a,a+2p,a+L,n−a have values +1,−1,−1,+1. These are the prescribed c_(j/2) modulo n. Thus D(X²)=F(−X)/(1+X^n) by 052. Seek a legal antisymmetric W and 1≤r<n, 0≤d−h<n with

    F(−X)W(X) − 2(−1)^r(1+X^n)(X^r+X^(−r)−X^h−X^(−h))

having n-periodic coefficients modulo X^N−1. This identity alone gives the four unit defects up to an overall sign by 044 Step 1. Only the certified identity, integrality, digit constraints and repeated middle segment are needed from the search.

**Finite verification.** For each row and each odd Q in [16L+21,20L+21) coprime to L put N=nQ and d=(N−1)/2. The auxiliary Q need not be prime. Divide the target cyclically by (−X)^a, then take prefix sums along step 2p to divide by 1−X^(2p). A nonzero final sum rejects that choice. Divide by 1+X^L by alternating subtraction along step L with wraparound (the starting predecessor is half the output after one circuit from zero). On residue j modulo n, add a constant to W lying in the intersection of the integer intervals

    |c_(j/2)| ≤ (−1)^t W_t ≤ 4−|c_(j/2)|,    t≡j mod n.

Use the smallest such shift on the first half, force W₀=0 and assign opposite shifts to make W antisymmetric, accounting for its prior values on the opposite classes. Test the parity as well. For T=2nL, explicitly test

    W_i=W_(i+T)  for  3n≤i<d−3n−T,     d>10n+2T.

The verifier directly multiplies out the four-term polynomial and checks periodicity at **every** position. See the assertions in min4cert.py, morecert.py and flexcert.py. For n=25,49 use min4cert.txt, columns p,Q,Q mod 4L,d−h, with r=L. For the other ten cases morecert.txt gives p,v,L,Q,Q mod 4L,d−h with r=L. The fifteen failures there are replaced in flexcert.txt, columns p,v,L,Q,r,d−h. Every replacement passes. These 12+92 seeds exhaust all required classes. The first min4cert run also tried n=121,L=9,r=9 unsuccessfully, replaced by L=5. The scripts use direct integer cyclic arithmetic for the missing periodic constrained division operation, with no optional packages. Run Python with assertions enabled. The outputs retain enough parameters to skip search and call trial at each reported h,r.

**Extension.** Insert T entries in the first half between 5n−1 and 5n by duplicating the next T entries, and reflect on the other half with changed sign. This increases Q by 4L. The digit constraints and parity are preserved since T is even and divisible by n. The polynomial identity uses a stencil of width at most n. In the inserted region and within distance n of its two boundaries every stencil already occurred at the same residues in the old periodic interior, by the checked repeat and d>10n+2T. There are no target impulses in this region. The reflected interval has the same property. Near the origin everything remains fixed in signed coordinates. Near the midpoint the pattern shifts by T, including the two target impulses at ±h with h replaced by h+T and their n-translates. The residual therefore remains the same n-periodic array. The enlarged interior again has the checked period T. Iteration reaches every sufficiently large q in the residue class. The seed interval contains each admissible residue mod 4L once, which gives the result.

Earlier min4.py investigated half-series amplitudes and min4cyc.py tested interval feasibility before checking all identities. widecert.py/.txt scanned alternatives at Q=23, where the long repeated segment is not guaranteed. These are diagnostics superseded by the three verifiers. The remaining general question is sharpness outside 056 and this divisibility list.

**Replay of the first insertion.** check_insert.py independently checks complete class coverage with no duplicates. For each seed it reuses trial, performs the indicated insertion, reconstructs c from even exponents, checks all enlarged digits and the repeated interval, then multiplies out the enlarged identity directly using the signed pair formula in 052. check_insert.txt records “104 classes, all enlarged identities and digits passed”. This additional finite check shares the seed constructor. Iterability follows from the stencil argument.

## Reproduction map

Paths below are relative to `GEN7/`. The peer roots are

| Run | Path |
|---|---|
| 115, via review citations only | Run_115/duck_run_20261227T235708Z/peers/ |
| 115R | Run_115R/duck_run_20261229T133912Z/peers/ |
| 116 | Run_116/duck_run_20261228T032906Z/peers/ |
| 116R | Run_116R/duck_run_20261229T053106Z/peers/ |
| 116S | Run_116S/duck_run_20261229T224543Z/peers/ |

Plain local filenames in this chapter are in 116S/TWO. opening.md contains the introductory summary. The companion files are CONNECTIONS.md (dependencies), RESULTS_INDEX.md (finding-level record), UPDATE_INDEX.md (tool changes proposed) and outbox.jsonl (provisional notes including corrections). The final mathematical statements are in this report. For paired parent entries, from the peer directory use `python3 ../../../prep/sources.py show 115R/R-ONE-011 116/ONE-306 116/ONE-355`, substituting the desired IDs. Review IDs give the review peer and one-based row of that peer's REVIEW.tsv. Original proofs and review ledgers have separate locations.

| Original section and REPORT.md line range | Review ID and disposition | Use here |
|---|---|---|
| 115/TWO-01 94–103, TWO-08 183–188, TWO-09 189–198 | 115R/R-ONE-001,008,009 checked | Carry count, edges and marginal kernel, 002–004 |
| 115/TWO-11 199–208 | 115R/R-ONE-011 corrected | Square starts, 002,011,021. Use <2 in place of the false <√2 for sums |
| 115/TWO-13 209–222, TWO-15 233–240, TWO-18 241–256 | 115R/R-ONE-013,015,018 checked | Local diagrams and sampling model, 002–004,021 |
| 116/ONE-338–340 4236–4285 | 116R/R-TWO-066–068 checked | Triangle, density inversion, binary lower bound, 001–006 |
| 116/ONE-342 4296–4314, ONE-344 4319–4336, ONE-345 4337–4342 | 116R/R-THREE-016,050,015 checked | Aliasing, quarter-bin inversion and variance, 005–024 |
| 116/ONE-355 4507 | 116R/R-FOUR-234 context, open | Intermediate lag question addressed by 005–020 |
| 116/ONE-271 3335–3366, ONE-276–278 3417–3475 | 116R/R-TWO-049, R-THREE-069,070,019 checked | Binary symmetry and two-end geometry, 025–037 |
| 116/ONE-281 3504–3522, ONE-283 3531–3540 | 116R/R-THREE-018, R-FOUR-192 checked | Uniform cell bounds and prime intervals, 025–039 |
| 116/ONE-302–305 3816–3869 | 116R/R-TWO-054–057 checked | Folded leading law, prime inversion and finite means, 025–041 |
| 116/ONE-306–307 3870–3886 | 116R/R-TWO-058,059 checked | Leading calibration count and contact moments, 025–041 |

Within 116S, see FOUR/REPORT.md S-FOUR-035 for the pooled digit experiment and the analytic lower bound on the real part, 038–039 for sampling and harmonic estimation, 042–045 for the binary recovery argument, and 054–056 for growing digits and the three-level case at three. The three-level **general prime** upper bound and the prime-power **composite** lower examples are in 052–055 above. In 051 and S-FOUR-055 the cumulative rounding step is shared with 042. Treat those derivations as dependent. For the harmonic filtering shared with 023 see THREE/REPORT.md S-THREE-035. All asymptotic claims here use the hypotheses of their own sections.

### Native record

All fourteen accepted tasks below returned COMPLETED. No admission or return is outstanding. Each was an ordinary calculation, including the reduced-rank comparisons. **control_outcome is absent on every return.** Every submitted payload was compared to the actual native payload. The engine was Duck 2.3.5 core 0.11.3 IRONCLAD-R32. The run binding was GEN7_DUCK campaign 20261229T224543Z, namespace SAM_land, target SHA-256 `834feecc1e44aee8ac03893f1ef9655bc49caa1f9c4c56e07ce6f3f5681dfe45`. The supplied 254-operation menu and MODULAR.md in that version define the matrix calls. Operands originate from the cited carry table or the explicit constructions in this report. No parent calculation was run in place.

| Section | Keys, braces denote alternatives | Operation and precision | Return |
|---|---|---|---|
| 004 | TWO_GRID_{FULL,MARGINS,ALIGNED} | GEN3_COMPLEX_RANK 256 | EXACT_RANK 21,17,11 |
| 009 | TWO_INFO_{9,11} | GEN3_COMPLEX_SOLVE 256 | CERTIFIED_SOLVE, traces in trace.txt |
| 024 | TWO_STEP_{SHORT,AT,TRANSPOSE} | GEN3_COMPLEX_PRODUCT 256 | CERTIFIED_ENCLOSURE, verify_step.txt |
| 031 | TWO_CONTACT_{SAME,OPPOSITE} | GEN3_COMPLEX_PRODUCT 256 | CERTIFIED_ENCLOSURE, verify_contact.txt |
| 047 | TWO_SEAM_{3_5_17,5_7_11} | GEN3_COMPLEX_PRODUCT 128 | CERTIFIED_ENCLOSURE, seam_check.txt |
| 057 | TWO_SEAM_{3_3_17,5_5_19} | GEN3_COMPLEX_PRODUCT 128 | CERTIFIED_ENCLOSURE, power_check.txt |

For rank files drop TWO_GRID_ from the stem. Each stem has .submitted.json and .raw. The four SEAM returns are pointers. Locally retained .output files contain the extracted payloads. audit_returns.py checks the referenced records by SHA-256 and compares the extracted outputs with the local copies. native_ledger.tsv records each key, stem, dimensions, precision, status and hashes of the submitted task, raw return and resolved record. Display-only .return and .full files can be truncated. The ledger covers native calls. Python checks and mathematical arguments are identified separately in each section. No Lean theorem is claimed.

## S-TWO-059 · Reconciliation and scope of the evidence

`python3 -B reconcile.py` replays the local preparation and checking scripts with scratch output inside the peer root, using the retained native records. It adapts the path of 115/TWO/probe.txt in the temporary build.py copy and issues no new native tasks. In reconcile.txt and the identical final replay reconcile_final.txt, **48 of 48 outputs matched byte for byte**, including the fourteen request preparations, four extracted matrix outputs, native ledger and numerical tables. The first harness attempt compared each script's stdout without saving the regenerated table in the temporary folder. It stopped at flexcert.py because morecert.txt was then unavailable. See reconcile_first.txt for matches through that point. The fixed harness writes each table before dependent checks. Replaying a failed construction checks the preserved diagnostic only. The independent arguments and finite evidence are identified above. check_record.py and check_record.txt verify coverage of 59 finding IDs, 14 returned keys and the stated dispositions of the 26 review rows in the reproduction map.

The most useful continuations are specific. In the original histogram model the exact finite optimization gives a small-error asymptotic, and 019 gives the threshold for ordinary order. The rate of divergence when the fourth missing odd prime tends to infinity is still open here. In the binary duration model (036) the open case concerns one continuous reference, two clocks and a general continuous folded unknown. In the digit model the sharp sample orders are in 055. The residual question in 058 concerns the smallest possible integer defect, which can change constants without changing those orders.
