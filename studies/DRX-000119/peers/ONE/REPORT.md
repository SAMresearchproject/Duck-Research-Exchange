# ONE · How much information can a binary carry reveal?

**Sixteen binomial coefficients distinguish all 65,535 nonempty divisibility patterns on primes in one band.** Every prime in (2^112,2^128] divides at least one of the sixteen. Every nonempty selection of the sixteen has a prime in that band dividing exactly that selection. All 65,535 explicit witnesses were independently replayed. This is the finite member of a family in which the number of possible records grows exponentially, yet the information from a uniformly sampled prime tends to **between 3.15342554 and 3.15344288 bits**. Choosing one witness per word and sampling them equally instead gives almost sixteen bits in the finite example.

A binomial with top m and side l means m choose l. Its carry at base b is

    floor(m/b) − floor(l/b) − floor((m−l)/b).

This bit is one exactly when adding the two sides l and m−l causes a carry in the units place. For a prime p with p²>m it is also the full exponent of p in the binomial. Reading the sixteen bits together gives one response word.

There is a direct way to write the responses. For X=2^128 take M=X/2. The first two binomials have (top, side) pairs (X,M) and (M,M/2). The others are (M,M/2+M/2^i), i=2 through 15. For a prime p in the band, write M/p=k+θ with k an integer and 0≤θ<1. The first two bits read a threshold on θ and the parity of k. With θ close to one half the remaining bits read adjacent binary differences of k with a parity correction. This gives an explicit inverse on those windows. Under uniform prime sampling, the later bits usually repeat the same parity. That explains how a large record space and a small typical information content arise in the same arithmetic system.

**A second result identifies the cost of requiring whole binomial factors.** The same carry is the prime-power contribution to a binomial valuation. The rectangle H of 118/ONE-94 counts a prime once per row it reaches under a hyperbola. Write X=N/n. Its exponent at p is max(0,min(n,floor(N/p)−n)). The log of H divided by N tends to log 2. Even fractional binomial covers require a higher cost, and integrality can raise that cost without bound.

Let n, X, L and f=X/L all tend to infinity. Both sides of every factor must be ≥L and the top at most CX. For fixed C≥1 the fractional minimum, using nonnegative real multiplicities and dominating valuations, tends to a continuous minimum τ_C with

    0.69728129 ≤ τ_C ≤ 0.6975551267.

The minimum log of an integer product divisible by H, divided by N, tends to the same value **if and only if log X=o(n f log f)**. At comparable growth a positive extra cost persists. Beyond the transition the integer cost diverges. For any moving cap including C=∞ its order is 1+J where

    Z=(log X)/n,    J=Z/[ f log(2+min(Cf,Z)) ].

When liminf J>0, the lower and upper limiting ratios of the excess over τ_C to J lie between (38/59)log 2 and log 2. For the stronger requirement covering every integer base the coefficient is exactly log 2. The unrestricted continuous price τ=inf τ_C is a computable real. A different problem, exact signed reconstruction, needs at least 0.0130902522 in negative entropy, more than 2.96 times the certified upper bound on the positive cover surplus.

**The last active scale matters.** Rounding demand up instead of down by at most one occurrence per prime can change convergence into divergence while changing the normalized target log by only O(1/n). For 0<α≤19/59 the primes from X^(1−α) through X have an explicit asymptotically optimal cover of ∼α log X/log f factors at log cost ∼2α(log 2)L log X/log f when f log f=o(log X). The construction uses only sizes and rounding.

### Reading and replay guide

The two parts use n differently. In the covering problem n counts rows. In the information problem n counts sensors. The entropy interval above is a limit as the sensor count grows. The 16-bit table is a finite support check. All local paths are relative to GEN7/Run_119/duck_run_20261230T005218Z/peers/ONE unless specified otherwise.

* For one-command verification use `bash recheck.sh` from the peer directory (ONE-053). For the information result go to ONE-041–051, especially ONE-046,048,049,051. The exact 16-bit Gray table is gray16_128.tsv. Run bash run gray.py 16 128 to regenerate and bash run replay_tables.py to check the nine tables independently. The limiting entropy calculation is bash run fine_entropy.py 30 2097152.
* For the transition go to ONE-007 and ONE-014–032, especially ONE-026,029,030,032. ONE-035–040 give the activation result and explicit prime-interval construction. The arithmetic inputs beyond the parent estimates are [Guth and Maynard, Corollary 1.3](https://arxiv.org/pdf/2405.20552#page=2) and [Baker, Harman and Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1). Their exact uses are identified below.
* ONE-001–011 give the continuous duality, computability, and signed minimum. The numerical progressions culminate in ONE-022,033,052. The early constants document how each method improved. Exact phase coefficients in the remaining prime case and the unrestricted fractional limit outside the ranges in ONE-026 are open here.
* Starting points under GEN7/Run_118/duck_run_20261229T010738Z/peers/ONE are HYPER.md ONE-94, BARRIER.md ONE-98,100, BUDGET.md ONE-101 and CUT.md ONE-106–110. The two-cut benchmark is 118R/R-THREE-201 in GEN7/Run_118R/duck_run_20261229T183239Z/peers/THREE, with REVIEW.tsv lines 16–19 and replay/join.txt. These results concern the cost and information of the covering method. The direct prime-rectangle inequality in 118/ONE-94 remains separate. All logs are natural unless bits or another base are specified.

## ONE-001 · Exact dual coordinates

Use 118/ONE-98,107 (BARRIER.md and CUT.md in Run_118/duck_run_20261229T010738Z/peers/ONE). Write x=1/t so dt/t² becomes dx with reversed endpoints. A split of sizes u,v>0 pays the carry
b(x)=floor((u+v)/x)−floor(u/x)−floor(v/x).
Its integral equals (u+v)log(u+v)−u log u−v log v. The target R(x)=max(0,min(1,1/x−1)) integrates to log 2.

For a locally bounded slope p vanishing near zero put P(y)=∫₀ʸp and
h(x)=Σ_d μ(d)p(x/d)/d.
Then ∫h(x)floor(y/x)dx=Σ_n∫₀^(y/n) h(x)dx=P(y) by grouping nd and using the Möbius divisor identity. All sums are locally finite. Thus h pairs nonnegatively with every carry exactly when P is superadditive. Conversely every locally bounded h vanishing near zero arises by taking p(y)=Σ_n h(y/n)/n. If h is bounded and h≤B for B>0, D=1−h/B is nonnegative and prices every carry at most at cost. Integrating any positive cover against D gives the claimed type of lower bound, also applicable to the positive part of any signed representation.

## ONE-002 · First continuous certificate

Take p(x) equal to the list p[floor(360x)] in first.py divided by 19, extended by 1 from x=1 onward. Integer prefix sums pass all superadditivity checks through 360 including pairs whose sum exceeds 360 using the linear extension. The defect is affine on each grid square cut by the integer sum diagonal in grid units. Hence checking vertices suffices. If either argument exceeds 1 the inequality follows from p≤1.

Write m(y)=Σ_{d≤y}μ(d)/d. Then |m|≤1 by 118/ONE-107. With z=360x, the part of h supplied by z/d≥37 is (9m(z/37)+10m(z/360))/19. The other terms have total absolute value at most
Σ_{i=4}^{36} (p[i]/19)(1/i+(i+1)/10000)<1.281
for z≥10000, by counting d in (z/(i+1),z/i]. Up to that point h is constant on unit grid cells in z with maximum 7/6. Thus B=2.281 works.

On cells i<180 the integral of R is 1/360, on 180≤i<360 it is log((i+1)/i)−1/360. The rational contribution to ∫hR is 60374304271627301597947/7936809872169218258306088. The total is between −0.00261301 and −0.00261300, giving excess >0.00114.

Reproduce with bash run first.py using SAMcalc 3.4.0 sieve and exact rational checks. Duck 2.3.5 core 0.11.3 GEN5_LOG_EVALUATE ONE_PULSE360 (pulse.json, pulse.submitted.json, pulse.full.json) at 192 bits returned COMPLETED, CERTIFIED_LOG_EVALUATION, control_outcome absent. The full JSON was copied from native_returns because even show --full truncated the display. The root capabilities launcher lacked CURRENT_REVISION/capability_menu.py, so the supplied full menu 00b was used. No retained pulse grid or native superadditive LP optimizer was listed. explore.py used SciPy in the engine environment for candidate search only (bash run explore.py 360). Its integral primitive is used only for positive grid endpoints since the first slope is fixed zero.

## ONE-003 · Improved excess 0.0022397 and a general tail method

Keep the same prices before normalization for x<1. Extend the slope by 9/19 from grid point 37 forever, replacing the jump at 360. This works because the integer prefix sums satisfy P[i]≤9i and P[37]=333. Whenever the sum reaches 37, the linear extension dominates the two summands. The integral against R is unchanged. With the following bound on h one can now use B=1.16667. This supersedes the first constant.

In grid units write q(s)=p(s/360). Fit a finite combination A(s)=Σ_j a_j floor(s/j) with Σ a_j/j=q(∞). Then for z=360x>0,

    z h(x) = Σ_{j≤z} a_j + Σ_{d≤z} μ(d) [(z/d)q(z/d)−A(z/d)].

Indeed each floor collapses by divisor inversion. Put U=Σ|a_j| and E_i=max(|iq(i)−A(i)|,|(i+1)q(i)−A(i)|). On each half-open cell this bounds the absolute residual by linearity. Beyond L=500 the matched slope bounds the residual by U. Counting d in each cell yields

    |h(x)| ≤ U/(L+1)+Σ_{i=1}^L E_i/(i(i+1)) + (U+Σ_{i=1}^L E_i)/z.

This method turns a finite fit into an infinite certificate without requiring cancellation estimates for the Möbius function. For z≥100000 the result is <0.940. For smaller z every unit cell is checked using floor(10^15 μ(d)/d) in cumulative sums and adding a full unit per term times total absolute jumps. The upper bound is 1.166666668. Run bash run certify.py for the exact coefficients, slope correction, superadditivity, finite and tail bounds and native receipt comparison. approx.py fit with K=40,L=500 generated the rounded coefficients via SciPy (the initial j[0] indexing gave a dimension error, corrected to j). The exact inequalities use rational arithmetic independently of the solver. No native floor approximation fit appears in the supplied menu.

The 118/ONE-100 transfer with the adjustment argument in 118/ONE-108 applies with the improved excess to valuation domination under the original growth assumptions. Here h vanishes for x<1/90 and has finitely many jumps on every bounded interval, as required for uniform partial summation on the adjusted prime range. Price all prime factors at cost first, then apply the signed adjustment on p≥X/90 where X=N/n. For m≤CX only first powers enter that adjustment eventually. For macroscopic sides the adjusted contribution is nonpositive to leading order by ONE-001 and uniform PNT on the compact range. For smaller growing sides the short interval bound of ONE-100 makes it negligible relative to log binom. The target receives the extra integral by the ramp approximation in ONE-100.

## ONE-004 · Excess above 0.00411

Use grids/300_10_5.json as an explicit list of slopes with N=3000, denominator 10000. The list describes q(s)=p(s/N), constant on [i,i+1), extended by its final value 1 from 300 onward. The prefix test from ONE-003 passes exactly. With B=0.284108 the total pairing is at most −0.00116779392576. Division gives the stated excess. All consequences in ONE-002 and ONE-003 carry over. The new ingredient is a general bound for the inverse transform on an infinite interval.

### Finite and harmonic checks

Run bash run make_mu.py then bash run price.py grids/300_10_5.json (price.txt). The run wrapper selects the Duck engine virtual environment and SAMcalc 3.4.0. No native control declared. The integer grid calculation in sharp.py uses the SAMcalc Möbius sieve. It accumulates jumps Δq(j) μ(d)/d at every jd through M=20000000, rounding μ(d)/d down in units 10^−12. Total error is ≤M times that unit times total variation. Intermediate jump sums are bounded by variation plus rounding, and prefix sums by variation times (1+M·10^−12) by |m|≤1. The script checks the integer capacity. Result <0.284108. Separately price.py rounds each signed summand of h upward to multiples of 10^−20, then integrates against nonnegative R with SAMcalc native_log at 60 trits and exact rational arithmetic. The upper endpoint is in price.txt.

For z=Nx>M take auxiliary coefficients c_j, 1≤j≤1600, summing to zero. Write H_n for harmonic numbers, H_0=0. Put

    e(s)=q(s)−Σ_j c_j H_floor(s/j).

Each harmonic term inverts to 1_{z≥j} by grouping divisors. Thus h(x)=Σ_{d≤z} μ(d)e(z/d)/d since the auxiliary coefficients sum to zero. On a block a≤s<b the absolute contribution is bounded by max|e| times ((b−a)/a+b/M), by harmonic summation over z/b<d≤z/a. The blocks from 1 through L=300000 inclusive cost at most 0.1821567207242. Code uses integers c_j·10^6 rounded from a tapered inverse in harmonic.py, adjusting the last to force exact zero sum. Any such vector works if the bounds pass. Harmonic sums round each term down at scale 10^10 with explicit error s Σ|c_j|/j in these units, enlarged by rounding each scaled coefficient quotient up. Block costs round upward. Floating estimates printed by basis are search diagnostics only.

For s≥L, e(s)=b+O(V/s) with explicit error ≤V/s, V=Σ j|c_j| and b=1+Σ c_j log j. Indeed log(n+1)≤H_n−γ≤log n+1/n by integral comparison, so |H_floor(t)−γ−log t|≤1/t for t≥1 (the upper difference decreases at least as fast as 1/t on each cell). The constant contributes at most |b|≤|e(L)|+V/L by |m|≤1. The remainder costs ≤V/L by counting d. Together the entire infinite range is bounded by 0.242175. Thus the finite range determines B.

Search provenance: optimize.py varies prefix values subject to superadditivity, linear majorant, slope cap and sampled inverse upper bound. sweep.py records candidates and objectives in grids/ and sweep.log. Normalize the endpoint to K, floor prefixes with a small tolerance, then verify every inequality again in integers. The LP values are candidate diagnostics. The exact certification uses the saved slope list. probe.py explored coarser tail blocks before the variable block sizes in sharp.py.

### From certificates to the optimum

The rational grid family is complete for positive mixture covers. Every strict lower bound on the optimal cost can be witnessed by a rational grid of the kind above. For the ramp there is also a converging family of upper bounds and the optimum is a computable real. This answers whether the search itself could impose a permanent gap below the optimum.

For any nonnegative integrable demand the minimum almost-everywhere positive carry-cover cost equals the supremum of ∫R(1−h) over rational uniform grids of slopes p that vanish in the first cell, are eventually constant, have superadditive primitive, and satisfy h≤1 under ONE-001. Every finite minimum is attained. The proof passes from closed mixture budgets by separation to bounded prices, handles escaping and highly unequal sides by harmonic interval estimates, smooths by dilation, then interpolates and rounds the primitive. The harmonic tail technique gives a terminating test for each grid using the classical PNT decay cited in 118/ONE-106 for termination alone. In the other direction finite rational splits with two explicit dyadic corrections suffice to approach the ramp optimum, even for pointwise domination. The full proof and algorithms are in DUAL.md §§ONE-005–006, incorporated below for delivery.

## ONE-005 · Exact price theorem

Let R be a nonnegative integrable demand on (0,∞) with ordinary Lebesgue measure. For u≥v>0 let b=b_{u,v} be the carry of ONE-001 and C=∫b. Allow any nonnegative Borel mixture dominating R almost everywhere with finite total cost ∫C dν. Write τ(R) for the infimum, allowing infinity. Then

    τ(R) = sup ∫ R(x)(1−h(x)) dx,

where p ranges over rational step functions on a uniform mesh 1/N, zero in the first cell, eventually constant, with superadditive primitive P, and h(x)=Σ μ(d)p(x/d)/d ≤1 everywhere (right-continuous convention). When finite, the minimum is attained. The supremum is countable. The conclusion concerns unrestricted mixtures. The lower bounds also hold for every pointwise or finite positive cover.

### 1. Compactness and separation

Put k=b/C and take the locally compact parameter space u≥v>0. For any fixed compact interval [a,b₀] inside (0,∞), ∫_[a,b₀] k tends to zero at parameter infinity. Indeed for v<a the carry there is a sum of indicators of (u/n,(u+v)/n], where u/b₀<n≤(u+v)/a. If u+v≥a then u≥a/2 and the sum of 1/n over this range is bounded by 1+log(2b₀/a) (bound the first term by one and use the ratio of the endpoints). Hence the mass there before normalization is O(v). The denominator C≥v log(1+u/v) gives the assertion when v→0 or u→∞ with bounded v<a. For v≥a, u→∞ implies C→∞. When u+v<a the integral vanishes. Also k varies continuously in L¹ by dominated convergence locally in parameters.

For fixed cost budget B, the set of all real L¹ functions dominated almost everywhere by a mixture of k with measure mass at most B is convex and closed. Given convergent demands, pass to a weakly converging subsequence of measures on the one-point compactification. Nonnegative continuous tests compactly supported in x pair with k continuously and vanish at parameter infinity by the preceding bounds. Hence the limiting measure, discarding mass at infinity, dominates the limiting demand by testing. The same reasoning works for decreasing budgets and gives attainment. Dividing the measure by C recovers ν.

If 0≤B<τ, strict separation gives a bounded measurable D with ∫DR larger than the supremum over that closed set. D≥0 almost everywhere since negative demands are unrestricted downwards. Normalize by sup ∫Dk, which is finite and positive (the central carries u=v cover (u,2u] up to endpoints for dyadic u). Thus ∫Dk≤1 and ∫DR>B. Conversely every such D gives a lower bound by integration.

### 2. Compact price adjustments

Truncate D to a compact interval [a,b₀], then multiply it by 1−η with 0<η<1, retaining ∫DR>B. Call the resulting function D₀. We show that for some integer n with [a,b₀] inside [1/n,n],

    ∫_[1/n,n] b ≥ ∫ D₀ b     for every split.

Suppose a counterexample exists for each large n. It must have u+v≥a. Pass to subsequences with limits in the extended half-line for u,v.

* For bounded u and positive limiting v, omitted mass is at most 1/n eventually, while slack ηC stays positive.
* If v→∞, then on any fixed [c,d] inside (0,∞) the integral of b tends to (d−c)/2. Write the carry as {u/x}+{v/x}−{(u+v)/x}. Each fractional part averages to 1/2 by y=1/x and integrating a mean-zero periodic primitive against the smooth weight. Choose length greater than twice ∫D₀.
* Otherwise v stays bounded and either v→0 or u→∞. The right side is O(v) by the compact interval estimate for v<a and boundedness for v≥a. Set w=max(v,1/n). Count whole intervals (u/j,(u+v)/j] for integers (u+v)/n≤j≤u/w. They lie above v apart from endpoints, are disjoint in their interiors, and contribute v/j each. The upper endpoint of the index range tends to infinity and its ratio to the lower endpoint is at least n/(2w)→∞. The harmonic sum diverges, contradicting the claimed counterexample.

Consequently h=1_[1/n,n]−D₀ is compactly supported away from zero, ≤1, with nonnegative pairing against every carry and ∫R(1−h)>B. Average h(xe^t) against a smooth nonnegative probability density supported near t=0. Dilations preserve all carry inequalities by substitution. This gives smooth compact support and retains the strict objective by continuity of dilations in L¹ on R (equivalently apply them to the demand). Keep the name h.

### 3. From smooth prices to a uniform grid

Let p(y)=Σ h(y/k)/k and P its integral from zero. ONE-001 gives superadditivity. If h has support in [a,b₀], then p vanishes below a and |p′(y)|≤C₁/y since only k between y/b₀ and y/a contribute. Also p(y)=c+O(1/y) by the Riemann sum with step 1/y for h(1/t)/t, a smooth compactly supported function, with c its integral. Hence P(y)≤cy by superadditivity applied to integer multiples and P(y)/y→c. In particular c≥0 since P vanishes near zero.

Choose a large integer K and replace p beyond K by the constant c_K=max(c,sup_{y≥K}p(y)). Superadditivity persists. When both arguments are below K and their sum crosses K the new primitive only increases at the sum. With one argument at least K the increment dominates P of the other by the linear majorant. The inverse changes uniformly by O(1/K). The constant change (c_K−c) contributes (c_K−c)m(x/K) bounded by |c_K−c|. The O(1/y) remainder contributes at most O(1/x) per d≤x/K.

Interpolate this primitive linearly at mesh δ=1/N with K a grid point. Superadditivity follows by the grid triangle argument. Before K, cell-average slopes differ from p by ≤C₂δ/y for y≥a/2, and agree below a/2 for small δ. The inverse error is O(δ) uniformly since at most 2x/a summands differ, each by O(δ/x).

Finally round primitive values at mesh points through K down to multiples of 1/Q and raise the constant tail slope to the next multiple of N/Q, adding an extra N/Q. Floor rounding preserves superadditivity at grid sums ≤K. At sums strictly beyond K the loss at K is less than 1/Q and the first extra mesh step already compensates it. The raised slope still majorizes all ratios of rounded primitive values to arguments. Thus the full primitive remains superadditive. For fixed mesh and K the inverse perturbation tends uniformly to zero as Q increases because a finite step function inverts to a sum of jumps times m(x/y) at jump locations y, and |m|≤1.

The resulting rational grid inverse is ≤1+ε with arbitrarily small rational ε>0. Divide the slopes by 1+ε. The price stays feasible and retains ∫R(1−h)>B by uniform approximation. This establishes the formula including the infinite case. If τ=0 use the trivial price from p=0. Every inequality used for the numerical certificates is therefore part of a complete family of dual tests.

## ONE-006 · A computable real with two independent approximations

For the ramp the value τ is computable to arbitrary prescribed absolute precision. The proof supplies algorithms that may take very long. No bound on convergence speed is needed. This strengthens ONE-005, since testing infinitely many cells of h would otherwise remain a condition on the countable family.

### Lower certificates

Rescale a given rational grid to unit cells q(s)=p(s/N). Write g(z)=Σ μ(d)q(z/d)/d. This is a finite linear combination of m(z/j), with coefficients the jumps of q. For large z it is O_A((log z)^−A) for every fixed A, by the classical PNT error and partial summation in 118/ONE-106, CUT.md. We use this only to show termination. Each individual tail bound uses finite rational operations.

For integer K beyond the final jump, let g_K agree with g below K and vanish thereafter. Let c_j be its jumps including the reset to zero. Set e(s)=q(s)−Σ c_j H_floor(s/j). Then e(s)=Σ_{n≤s/K} g(s/n)/n by inversion. For L=K⁴ and 1≤s≤L this gives

    sup |e(s)| ≤ (1+log L) sup_{y≥K}|g(y)|.

Apply the ONE-004 bound at unit cells i=1,...,L. For z≥M≥L the resulting upper bound for |g(z)| is

    Σ_{i=1}^L |e(i)|(1/i+(i+1)/M) + |e(L)| + 2V/L,
    V=Σ j|c_j|.

Here V=O(K²) by boundedness of g, and M=L³ suffices for the displayed expression to tend to zero. This is a finite rational test. Thus choose K by increasing search until the bound is <1. Checking g≤1 on all unit cells through M now decides admissibility exactly. No rate from the PNT enters the algorithm. Superadditivity is also decidable by finitely many grid vertices and the linear tail majorant. The objective is elementary with outward logarithms. This yields enumerable lower bounds converging to τ by ONE-005.

### Upper certificates

Write U_a for the sum of central carries with equal sides a/2, a/4, a/8,... . It covers (0,a] at cost 2a log 2. Indeed each carry covers (u,2u], and costs 2u log 2. In particular τ≤2 log 2.

Enumerate finite rational weighted rational splits, plus U_a and δ U_1 for small positive rational a,δ. Require just the finite part plus the constant δ to dominate R on [a,1]. This is decidable by a finite subdivision at rational floor jumps and the ramp corner. On each open piece use the left limit from inside the piece since R is nonincreasing, and check endpoints separately. Every passing test gives a pointwise cover.

For completeness take a near-minimizing mixture. Dilate both sides of every split by a common random scale uniform on [1,1+η], paying the factor 1+η/2 in cost. At each x>0 the averaged coverage dominates R(x), since x divided by the scale avoids the exceptional null set almost surely and the ramp is nonincreasing. The averaged carries are continuous in x by dominated convergence. Restrict the parameters to an increasing compact exhaustion with finite measure there. The resulting continuous partial covers increase and hence exceed R−δ/3 uniformly on [a,1] for some compact stage: use a finite subcover of the nested open strict inequalities. After dilation this truncated measure has atomless marginals for u,v,u+v, each a mixture of continuous scale laws. Partition its bounded parameter support into fine boxes, move each box to a nearby rational split preserving order, and approximate masses by nonnegative rationals. Costs converge by continuity. Coverage converges uniformly on [a,1] because each of the three floors is a sum of boundedly many threshold indicators there. The compact marginal laws assign uniformly vanishing mass to intervals of vanishing width by atomlessness. This gives a passing test at arbitrarily small extra cost. It follows also that pointwise and almost-everywhere infima coincide for R.

Dovetail both enumerations with successively refined log enclosures. Stop when the upper and lower bounds are within the requested distance. The two density arguments ensure termination. The dyadic U_a is represented by its formula and cost, so no infinite simulation is required.

## ONE-007 · Exact asymptotic binomial cost

The continuous cover problem gives the leading cost of actual integer binomial divisibility. Fix any real C≥1. Write τ_C for the minimum almost-everywhere positive mixture cost with u+v≤C. Let N,n be integers, n→∞ and X=N/n→∞ independently. Let L=L(X) be any integer tending to infinity with L²=o(X), for instance floor(X^(1/3)). Minimize

    (1/N) Σ log binom(m,l)

over finite lists, repetitions allowed, with m≤CX, both sides ≥L and product divisible by

    H(N,n)=∏_p p^max(0,min(n,floor(N/p)−n)).

Then the minimum tends to τ_C. The lower bound works for arbitrary diverging L, as well as fractional domination. The upper construction uses the stated growth bound for its final small-prime step. Taking the infimum over fixed C gives τ by the bounded-support upper certificates of ONE-006. Thus the optimum of the 118/ONE-100 family, with the fixed macroscopic cap allowed to vary between constructions, is exactly τ. This concerns the entropy cost of covering H. The inequality for H itself in 118/ONE-94 is a separate question.

### Lower direction

Use DUAL.md §§1–2 on the closed parameter subspace u+v≤C. For any strict lower bound B<τ_C there is a price D=1−h≥0, h smooth compactly supported away from zero, ∫DR>B and ∫hb≥0 for every allowed split. The proof of the smoothing step needs a one-sided choice here: use h(xe^t) with t≤0 so the substituted sides e^t(u,v) stay allowed. The price is bounded and equals one off a compact interval.

Assign cost D(p/X)log p per prime occurrence. The normalized target cost tends to ∫DR by the prime number theorem: the exponent divided by n differs from R(p/X) by ≤1/n, and only p≤X occur. For a binomial, first charge its whole log, then subtract the adjustment h(p/X)log p per occurrence. If the support starts at a>0, only p≥aX matter and p²>CX eventually. When m<aX there is no adjustment. Otherwise set l≤m/2. If l/m is bounded below, normalized adjustment divided by X equals ∫hb for sides (m−l)/X,l/X plus o(1) uniformly by the bounded number of floor jumps on [a,C], as in 118/ONE-100. It is therefore ≥−o(1), and the original log is of order X. When l/m→0 the adjusted primes satisfy m−l<jp≤m for one of a bounded number of j. The interval estimate in 118/ONE-100 BARRIER.md gives adjustment O(l log X/log l), negligible compared to l log(m/l) because both log l and log(m/l) diverge. This dichotomy by subsequences gives a uniform upper ratio 1+o(1) of charged to original cost. Divisibility and nonnegativity give the lower limit after taking B↑τ_C.

### Upper direction

Fix small a,η,δ>0 with η<1/2. Take a near-minimizing mixture and dilate by a uniform random scale in [1−η,1]. Cost decreases and the cap persists. At every x>0 the new coverage is at least R(x)−2η: exceptional sets are avoided and the ramp has slope bounded by 2 in log x. Truncate the undilated parameters to a compact exhaustion before averaging, as in ONE-006. On [a,1] some finite stage covers at least R−2η−δ. Approximate that averaged measure by finitely many atoms in its support with uniform coverage loss ≤δ and cost error ≤δ, using the atomless marginal threshold argument. We may also require the same error after rounding both sides down to multiples of 1/X for all sufficiently large X: use boxes with small enough diameter for twice their diameter in the uniform marginal estimate. All supporting sides are bounded below by a fixed positive number.

For each atom of weight w and sides u,v use ceil(nw) copies with sides floor(Xu),floor(Xv). These obey the cap and the side requirement eventually. Their normalized total cost tends to the atomic entropy cost by Stirling, since only finitely many atoms are used at fixed tolerance. At every p/X∈[a,1] the first powers alone supply at least n(R(p/X)−2η−2δ). The target requires at most nR(p/X).

For an integer Y≤floor X start at m=Y and while m≥2L take binom(m,floor(m/2)), then replace m by ceil(m/2). Each step covers every prime in (ceil(m/2),m]. The sum of the top arguments is ≤2Y+O(log(2Y)) for Y≥1 by summing the geometric sequence with rounding, and logs cost at most that sum times log 2. Use n such chains from floor(aX) and ceil(n(2η+2δ)) chains from floor X. These cover the missing valuations above 2L. For every prime p≤2L choose m=p ceil((2L+1)/p) and l one of L,L+1 not divisible by p. Both sides are at least L, m≤4L+1, and the first-power carry is one since p divides m but not l. Use n copies per such prime. Their normalized cost is O(L²/X)=o(1). The two chain costs together contribute at most 2 log 2 (a+2η+2δ)+o(1). Send the approximation errors, a,η,δ to zero. No relative growth of n and X was used.

## ONE-008 · Explicit positive mixtures

The intermediate upper certificate upper200_6.json gives τ₁<0.698541. Here is how to read it. In grid units s=Nx take equal random shifts of both sides, (i+t,j+t) with t uniform on [0,1]. Divide both sides by N. Every top is ≤1. Each weight is rounded by the code to w/W for W=10^10 and then all weights are scaled together. A zero side at t=0 has measure zero.

Define G_l(s)=∫₀ˡ floor(y/s)dy. One averaged carry is

    (G_{i+j+2}−G_{i+j})/2−G_{i+1}+G_i−G_{j+1}+G_j.

This follows by change of variables. upper.py collects integer coefficients y_l with coverage Σ y_l G_l/(2W), before rescaling. They obey Σ l² y_l=0 and Σ l y_l=−2 mass, mass=Σ w. Now

    G_l=l²/(2s)−l/2+s{l/s}(1−{l/s})/2.

Thus at 0<s≤1/T coverage is at least mass/(2W)+Σ min(y_l,0)/(16WT). This uses cancellation after collecting the marginals. The LP mass row .5−.25/T was only a search heuristic. A direct termwise lower estimate without cancellation would use .5−.3125/T. Only the exact collected check is used.

On [1/T,N] each G_l is continuous piecewise affine with breakpoints k/d for 1≤k≤N and 1≤d≤kT. The ramp in s is constant up to N/2 then convex through N. Check every reduced breakpoint, including the ramp corner, and use linear interpolation. With r=ld mod k the numerator of coverage over 4Wdk is 2 mass dk+Σ y_l r(k−r). Rescale by the reciprocal of the smallest certified coverage/demand ratio including the tail. The code checks integer capacity. In the cost calculation replace G_l by ∫₀ˡ y log y dy and divide by N. The quadratic terms vanish. SAMcalc 3.4.0 native_log at 60 trits gives the upper endpoint.

Reproduce via bash run upper.py upper*.json (upper.txt). The heuristic search OPENBLAS_NUM_THREADS=1 bash run primal.py 200 6 uses SciPy dual simplex and successively adds violated rows. The exact test is independent of which vertices the solver selected. The supplied menu has no continuous scale mixture LP, so the independent integer endpoint scan and logarithmic pricing are kept separate from optimization.

## ONE-009 · Negative entropy and excess are different costs

Any exact signed reconstruction by arbitrary positive-side splits with finite absolute entropy spends more than 0.01130468 on negative terms. In comparison the positive cover excess is below 0.0054 by ONE-008. Thus the positive cover excess alone misses more than half the necessary cancellation cost.

Use ONE-001 with a new constraint. Write E(u,v)=(u+v) log(u+v)−u log u−v log v. Require

    0≤P(u+v)−P(u)−P(v)≤E(u,v).

Now −∫hR lower bounds negative entropy by integrating a signed reconstruction. Boundedness of h follows from finitely many jumps and |m|≤1. There is no requirement h≤1 here. On the unit mesh before rescaling, E is concave by the perspective of binary entropy. On each triangular cell the primitive defect is affine. Both inequalities therefore follow from vertices. With constant slope beyond K, when one argument reaches K the defect becomes independent of that argument, while E increases. This reduces the entire test to (K+1)² vertices including the trivial zero axes. Rescaling preserves the inequalities by homogeneity.

Run bash run signedcheck.py signed2200_220.json. SAMcalc native_log at 60 trits prices the entropy at vertices using lower endpoints for the positive term and upper endpoints for subtractions. Divide all slopes by the computed worst ratio ≥1. The integer minimum defect is zero. Before division the ramp pairing is below −0.0113046877 and the ratio below 1.000000002. signed.py 2200 220 generated this saved rational list via a linear program. price.py evaluates the integral independently by upward rounding. No native control declared.

## ONE-010 · Signed price completeness

For any integrable demand admitting a finite absolute entropy signed reconstruction, the minimum negative entropy equals the supremum of −∫hR over the rational grids of ONE-009. For the ramp this hypothesis holds by the central representation 118/ONE-106, CUT.md. The minimum is attained for almost-everywhere equality.

Use the normalized kernels k from DUAL.md §1. The set of differences of two nonnegative mixtures with negative mass ≤B is closed in L¹. Indeed the positive mass equals the integral of the difference plus negative mass. Both masses stay bounded along convergent sequences. Weak compactness on the compactification and testing as in ONE-005 give the claim, as well as attainment. For any 0≤B below the minimum, separation gives h bounded with −∫hR>B after normalizing 0≤∫hk≤1. To see this, a positive mixture has unbounded allowed mass, forcing the nonnegative sign. The supremum of ∫hk is positive because otherwise h annihilates the given reconstruction. Normalize by that supremum.

It remains to produce compact smooth h while retaining both bounds. First mix in a small amount of the constant 1/2 and smooth by dilation to get strict uniform slack σ>0 on both sides, retaining the strict objective. The function is now bounded and Lipschitz in log x. We justify a slow cutoff because a carry with very unequal sides can spread over many scales.

For any bounded log-Lipschitz function f with norm and Lipschitz constant ≤A and u≥v,

    ∫ f b_{u,v} = v∫_v^u f(x)dx/x + O(A v).

Below v the cost is ≤Av. Above v use intervals (u/j,(u+v)/j] for 1≤j≤u/v plus at most one clipped interval. Replacing f by f(u/j) costs O(Av(v/u)(1+log(u/v))) in total. Comparing Σ f(u/j)/j with its integral costs O(A) by summing O(A/j²) errors and a final partial interval. This also gives E=v log(u/v)+O(v).

Put g=h−1/2. On every finite log-coordinate interval I we have |∫_I g(e^t)dt|≤(1/2−σ)|I|+C by the preceding estimate for its endpoints. Take χ(t) in [0,1], compactly supported, identically one on an arbitrarily large central interval, with interval superlevel sets and Lipschitz constant at most ε. On every I the same bound holds for χg by integrating the bounds on I intersected with these superlevel sets. Thus h₁=1/2+χg has both carry inequalities with slack at least σ/2 for log(u/v) sufficiently large, uniformly for ε≤1. For bounded log ratios replace χ(log x) by χ(log u) inside the integral. The normalized error is O(ε) since ∫₀^{2u}|log(x/u)|dx=O(u) and E is comparable to u there. Choose ε sufficiently small. The central interval can ensure the strict objective by integrability.

Finally truncate h₁ to [1/n,n] containing the compact perturbation of 1/2. The upper bound persists since only positive values are removed. The lower bound holds for large n by the same three escaping cases of DUAL.md §2: outside the compact perturbation the baseline contributes half the truncated carry mass, which dominates the absolute perturbation for escaping parameters. On a compact parameter range uniform slack suffices. The strict objective persists. Smooth once more by small dilations. This gives compact smooth h with uniform upper slack. The interpolation, tail extension and rounding in DUAL.md §3 preserve the lower inequality, while uniform inverse error smaller than the upper slack preserves the upper inequality. This completes the density argument. The zero minimum case uses p=0.

## ONE-011 · A limit using only entropy inequalities on finite tables

The minimum signed negative entropy σ for the ramp has a second exact description. Its dual uses ordinary functions P on positive sizes only. No inverse bound and no prescribed behavior at either end is needed.

Write q(t)=P(exp t)/exp t. Take continuous P obeying

    0≤P(x+y)−P(x)−P(y)≤E(x,y)                          (1)

for x,y>0. Normalize q(0)=0 by subtracting a linear function of size. Then

    σ = max −∫₁^∞ m(u) [q(−log u)−q(−log(2u))] du/u.      (2)

In particular, the maximum is a limit of finite linear programs. For integer n≥2 choose P(i/n) through i=n² with P(0)=P(1)=0 and (1) at every pair of mesh points with sum ≤n. Interpolate P linearly. Maximize (2) truncated at n. These finite maxima converge to σ. The integrals are linear combinations of rationals and logs: split at integers and changes of the interpolated segments, where q(−log u) and q(−log(2u)) are affine in u. The convergence statement uses the integrable PNT tail in 118/ONE-106. It gives no explicit finite tail rate here.

### Pairing and regularity

For ONE-009 grids the formula is just the signed central representation in 118/ONE-106, paired with h. The split at denominator u has total size 1/u and equal sides. Absolute convergence follows from |q(t)−q(t−log 2)|≤log 2 and ∫|m(u)|du/u finite.

Here are bounds uniform over all continuous solutions, also on finite size intervals (0,M]. Write Q(x)=q(log x). Doubling increases Q by between zero and log 2. Fix X and let A be the maximum absolute change from Q(X) for X≤y≤min(2X,M). For y=X+t use (1) and double t until it reaches [X,2X). If this would exceed M, the following argument only needs X≤M/2. We use it with that restriction. Then

    |Q(y)−Q(X)| ≤ log 2 + t/y (A+log(2X/t)) ≤ log 2 + A/2 + 2/e.

Thus A≤3. By doubling first and using the last comparable step, for 0<x≤y≤M/2,

    −3 ≤ Q(y)−Q(x) ≤ log(y/x)+3.

For y=x+t, (1) now gives |Q(y)−Q(x)|≤ρ(4+2 log(1/ρ)), ρ=t/y. These estimates give local uniform compactness after normalization.

### Why no extra endpoint condition survives

We show each global solution of (1) can be approximated in objective by rational grids. Mix q slightly with t/2 so the defect is between αE and (1−α)E for some 0<α<1/2. Smooth q by convolution with a compact smooth probability density on log scales, preserving the bounds because log translation is dilation. Both operations approximate the objective by dominated convergence using the central bound. The smoothed q is globally Lipschitz, since the derivative kernel has mean zero and oscillation on every unit interval is uniformly bounded. Also

    α(b−a)−3 ≤ q(b)−q(a) ≤ (1−α)(b−a)+3      (a≤b),

by the preceding estimates before mixing.

To flatten both tails, first replace q′ by χq′+(1−χ)/2, with χ a compactly supported trapezoid equal to 1 on a large central interval, 0≤χ≤1 and Lipschitz constant ε. Integrate from zero. The same two increment bounds hold: integrate q′ over the intersection of [a,b] with each interval superlevel of χ and average, adding the complementary half-slope. The new function has Lipschitz constant at most D=max(1,‖q′‖∞).

For 0<x≤y, put a=log x, b=log y, c=log(x+y), r=x/(x+y). The defect divided by x+y is

    q(c)−q(b)+r(q(b)−q(a)).

The entropy divided by x+y is c−b+r(b−a), and c−b≤2r. When b−a≥H for H sufficiently large depending only on α,D, the increment bounds therefore give both inequalities with slack α/2 times entropy. For b−a≤H, replace χ by χ(b) in both integrals for the increments. The error is at most ε(H+1)(D+1) times normalized entropy. The constant mixture has slack α. Take ε sufficiently small. Thus the new function obeys (1).

Now cut the derivative to zero beyond a further distance 2H+3 on either side of the support of χ. Intervals [a,c] not meeting that support have slopes between zero and one, which suffices. Intervals meeting the support and crossing a new cutoff have [b,c] of length at most log 2, so the part of [a,b] inside the cutoffs has length at least H. Its increment lies between αH−3 and (b−a)−αH+3. Taking αH>2D+4 controls the short term q(c)−q(b) in both directions. All other intervals are unchanged. The resulting q is constant at both ends. Taking the protected central interval larger approximates (2) by dominated convergence.

Subtract the bottom constant from q. Thus P vanishes near zero and is exactly linear eventually. Linear interpolation on a fine uniform mesh preserves (1) by the triangle and concavity argument. For rational approximation at fixed mesh, use the floor rounding and raised final slope in DUAL.md §3. The lower inequality is preserved. At the finitely many nonzero vertex pairs through the final breakpoint, divide the entire rational grid by a rational number tending to one from above that dominates all upper ratios after rounding. This works globally by ONE-009. The approximations converge in objective. Consequently (2) cannot exceed σ. The opposite direction follows from ONE-010.

### Passage from finite tables

Every finite feasible table interpolates to a continuous solution on its triangle by concavity. A maximum exists since the linear objective is bounded by the central integral and the constraints are a finite closed polyhedron. A global solution samples to feasible tables whose interpolants converge locally uniformly, giving the lower limit by dominated convergence. Conversely along a subsequence realizing the upper limit use the local compactness above and diagonal extraction on fixed compact size intervals away from zero. The limiting function obeys (1) everywhere. The truncated objectives converge to its value by domination. This gives the upper limit and also attainment in (2).

## ONE-012 · Search diagnostics

The supplied native menu, SAMcalc 3.4.0 and independent integer checks have different roles. Search objectives in sweep.log (216 grid candidates), primal.log, periodic.log, periodic600.log, signed.log and deep.log guide the choice of examples. A price or coverage assertion uses the corresponding verified certificate. The GCD of the original endpoint indices removes repeated breakpoints in the upper checks. Default Python lacked SciPy. The run wrapper selects the installed engine environment. The signed and positive upper searches use no inferred native control outcomes. Early fit and display diagnostics are described in ONE-002–003.

## ONE-013 · Open questions after the first bounds

The initial calculation left open the effect of larger side cutoffs. ONE-014–021 resolve the transition for fixed caps, and ONE-025–032 handle moving caps and the prime coefficient bounds. The exact numerical value of the continuous optimum and the effective rate for the finite signed table in ONE-011 remain open here. The distinction between the cost of a covering method and the size of H persists.

## ONE-014 · Fractional and integer products separate

The lower-side cutoff in ONE-007 has a real effect. With fixed C≥1 and X=N/n→∞, n→∞, L→∞, L=o(X), allow nonnegative real weights on binomials with the same top and side constraints and require valuation domination prime by prime. Then the fractional optimum tends to τ_C **for every such sequence**. For integer repetitions the same conclusion holds if in addition L log L=o(nX). These statements strengthen the upper direction of ONE-007.

Keep that argument through the dyadic chains. For primes p≤2L choose m uniformly from the 4L integers L,...,5L−1 and use binom(2m,m). All choices are legal eventually. The first-power carry occurs for m mod p≥p/2. The range contains floor(4L/p) complete residue blocks, covering at least half the samples. Each full block succeeds on floor(p/2)≥p/3 choices. Thus success probability is ≥1/6 for every such p. Total fractional weight 6n distributed uniformly suffices, at normalized cost ≤60(log 2)L/X.

For integers take k=ceil(24(n+log(2L))) independent samples. At fixed p let S count successes. Then

    Pr(S<n) ≤ 2^n E[2^(−S)] ≤ 2^n (11/12)^k ≤ exp(n log 2−k/12).

A union bound over at most 2L primes is less than one. At least one list therefore succeeds. Its additional normalized cost is O((1+log L/n)L/X), giving the result. Conditional expectations also give a deterministic construction: choose each m minimizing the conditional expectation of Σ_{p≤2L}2^(n−S_p), counting primes only, with the remaining draws still uniform. This sum finishes below one so no prime is deficient.

## ONE-015 · Unbounded integrality gap

There are sequences meeting all of the fractional hypotheses of ONE-014 on which the minimum normalized integer cost tends to infinity. The conclusion even holds simultaneously for every fixed C≥1 along one sequence. A bounded number of whole binomials at a fixed minimum relative size always leave a common interval where no one pays a carry.

Fix integers f≥2 and D≥1. Scale both sides of each of at most k factors by 1/X. Suppose all sides lie in [1/f,D]. Let Q=ceil(64Df). There is an integer q with 1≤q≤Q^(2k) such that every scaled side s has qs within 1/Q of an integer. Indeed place the simultaneous fractional parts at indices 0 through Q^(2k) into cubes of side 1/Q, and subtract two points in one cube. For every

    q+1/(16D) ≤ t ≤ q+1/(8D)

all fractional parts {ts} lie strictly between 0 and 1/4 by the two side bounds. Hence the fractional parts of every pair sum to less than one. To force t≥2, use 2q in place of q throughout this interval: the doubled error 2/Q still leaves both strict bounds.

For fixed f,D,k and all sufficiently large X, each of the finitely many intervals

    X/(2q+1/(8D)) < p < X/(2q+1/(16D)),   1≤q≤Q^(2k),

contains a prime by the ordinary prime number theorem already used in 118/ONE-100. Every such prime has p²>DX for X large enough. In the interval selected by simultaneous approximation, t=X/p. Thus all valuations in the product are zero, whereas H requires n occurrences since p<X/2. No list of at most k binomials can work. This finite interval test is itself a certificate at any individual X when prime presence and the square bound are checked.

Now for integers j→∞ set f=j, D=j, n=j and k=j³. Choose integer X_j increasing, sufficiently large for these finitely many conditions and X_j≥j³. Set N_j=jX_j, L_j=ceil(X_j/j). Every feasible list for any fixed cap C eventually has more than j³ factors. Each costs at least L_j log 2 since binom(2L_j,L_j)≥2^L_j. Hence the normalized log cost is at least j log 2. The fractional minimum still tends to τ_C and integer lists exist by the random construction. This also gives a single cutoff function if desired: set L(X)=ceil(X/j) for X_j≤X<X_{j+1}. The sequence is an existence result. No finite numerical instance is substituted for the increasing family.

The mechanism is simultaneous avoidance by primes. It applies to the integer product problem. It does not apply to fractional weighting with arbitrarily many distinct factors at negligible weight each, nor to the original prime product by itself.

## ONE-016 · Quantitative simultaneous avoidance, even with unrestricted tops

ONE-015 admits explicit growth regimes without choosing a subsequence. Put f=X/L≥2. Under a fixed cap C a valid list needs at least

    k ≫_C √log X / log(2f)

entries. The normalized integer cost is thus ≫_C √log X /(nf log(2f)). Even allowing arbitrarily large top arguments, the normalized cost is

    ≫ (log X)^(1/4) / (nf).

In particular take integer X→∞, n=floor((log X)^(1/12)), L=ceil(X/n), N=nX. The uncapped integer cost diverges at least as fast as a positive constant times (log X)^(1/12). A fractional cover with tops ≤X still costs at most τ₁+o(1). This strengthens the existence statement of ONE-015. The implied constants are not numerically evaluated.

### Short intervals from the parent estimate

Use the same classical estimate as 118/ONE-106: M(y)=Σ_{d≤y} μ(d)≪y exp(−c√log y). For completeness the required prime estimate follows by the hyperbola identity

    ψ(y)=Σ_{d≤Z} μ(d) log(floor(y/d)!) + Σ_{j≤y/Z} log j [M(y/j)−M(Z)],    Z=√y.

Indeed Λ=μ*log by divisor inversion. The second sum is O(y log² y exp(−c√log Z)). By integral comparison the first equals

    y[(log y−1)Σ_{d≤Z} μ(d)/d − Σ_{d≤Z} μ(d)log d/d] + O(Z log y).

Both series converge with tails O(exp(−c′√log Z)) by partial summation, absorbing polynomial factors. Their limits are 0 and −1 by the ordinary prime number theorem used in 118/ONE-100 (compare coefficients after dividing by y). Prime powers above the first contribute O(√y log² y). Thus θ(y)=y+O(y exp(−a√log y)) for some a>0.

It follows that there exists b>0 such that whenever D≥1 and 1≤q with Dq≤exp(b√log X), the prime interval of ONE-015 contains a prime with p²>DX, uniformly for large X. Its endpoints are comparable to X/q, and relative length is ≫1/(Dq), larger than the two relative errors for b sufficiently small. Hence a valid list of length k with m≤DX must satisfy

    log D + 2k log ceil(64Df) > b√log X.

The simultaneous approximation argument works unchanged for real f,D. For fixed D=C this gives the first result.

### Removing the cap

Let W be the sum of the logarithmic costs divided by L. Then k≤W/log 2. Every entry satisfies binom(m,l)≥binom(m,L)≥(m/L)^L. Consequently m≤L exp W ≤X exp W. Apply the preceding inequality with D=exp W to obtain

    W(W+log(2f)) ≫ √log X.

Also W≥log(f/3) for all large X because a prime in (X/3,X/2) must divide some binomial, whose top is at least that prime. Together with W≥log 2 this absorbs log(2f) into O(W). Hence W≫(log X)^(1/4), giving the uncapped result. No assertion about unrestricted fractional optimality is required: the explicit capped construction is already a fractional upper bound.

## ONE-017 · Huge top arguments cannot remove the gap

For an integer covering list, write W for the total log cost divided by L and f=X/L. Then, **without any upper bound on the top arguments**,

    W log(2+W) ≫ √log X,     W/(nf) ≫ √log X /(nf log log X).

This replaces the uncapped fourth-root exponent in ONE-016. The idea is to approximate the smaller sides and moderate tops only. Very large tops cross many whole periods during a small displacement, and their total bad fraction can be controlled directly.

For each entry let s=l/L, t=m/L after choosing the smaller side l. Put B=max(2,2W). Then 1≤s≤B, t≥2s, t≤exp W, the list length k≤B and log f=O(B), by the estimates of ONE-016. Work with reciprocal argument y=L/p. Set δ=1/(1000 B²) and take Q=ceil(8/δ). Apply simultaneous approximation as in ONE-015 to all s and all t≤1/(4δ), obtaining 1≤q≤Q^(2k) with centered fractional errors at most δ/8.

Let y=q+z for δ≤z≤2δ. Every {sy} is positive and at most 3Bδ. For moderate t, {ty} is below 1 and exceeds {sy} since (t−s)z≥δ. For a larger t exclude z where {ty}≤3Bδ. Its excluded length is at most

    3Bδ(δ+2/t) ≤ 27Bδ²,

by counting full and partial periods. Summed over k entries the length removed is <δ/2. The remainder contains an interval of length at least δ/[2(1+k(exp(W)δ+2))], by counting excluded components. Throughout it {ty}>{sy} for all entries, hence all first powers pay zero.

For clarity, suppose W log(2+W)≤c√log X with c sufficiently small. The endpoints p=L/y have logs ≥log X−O(W log(2+W)), and the relative interval length is ≥exp(−O(W log(2+W))). As f→∞ these p are below X/2, and p²>L exp W bounds all tops from above. The θ estimate of ONE-016 supplies a prime in this interval for large X, giving the contradiction. All constants in the O terms are absolute. The second displayed bound follows by considering W≥√log X separately.

## ONE-018 · Binary amplification of a random cover

Assume the growth hypotheses of ONE-014, including f=X/L→∞. With tops bounded by CX for fixed C≥1, integer convergence to τ_C holds under the weaker condition

    log X = o(n f log f).

Indeed when L<√X use ONE-014. Otherwise put M=4L and choose R=2^r with √f/2<R≤√f. After the dyadic chains of ONE-007 only primes p≤2L remain. Use n copies of each binom(2^(i+1)M,2^i M) for 0≤i<r. Total top sum is <2nRM=o(nX), and all individual tops are ≤X eventually. For any prime left without a first-power carry here,

    {M/p}<1/R,

since the first r binary digits vanish. One carry would already have paid n times.

For the primes p≤R use the random central construction of ONE-014 with k=ceil(24(n+log(2R))) samples. Its normalized cost is O((1+log R/n)/f)=o(1). For R<p≤2L still needing payment, draw l uniformly from L through 3L−1 and use binom(M,l). Failure to carry occurs when l mod p ≤ M mod p. There are at most p/R+1 such residues. The fraction of failures is at most

    (p/R+1)(2L/p+1)/(2L) ≤ 4/R.

Choose h=ceil(2n+8 log(2L)/log R). Fewer than n successes require at least h/2 failures, with probability at most 2^h(4/R)^(h/2)≤R^(−h/4) for R≥256. A union bound succeeds. The added normalized cost is O(1/f+log X/(nf log f)), proving the claim. At every stage one can select a deterministic list by conditional expectations of the number of deficient primes. The same estimates without the little-o hypothesis give an upper bound of order 1+log X/(nf log f) for the normalized cost.

## ONE-019 · What a shorter prime interval changes

These are direct implications. If every sufficiently large Y has a prime between Y and Y+Y^(1−β) for a fixed β>0, replace √log X by log X in the lower bounds of ONE-016 for fixed C and ONE-017 without a cap. Indeed the reciprocal intervals in the two arguments then suffice whenever Dq≤X^c or W log(2+W)≤c log X respectively, choosing c small in terms of β. Under this hypothesis the fixed-cap normalized optimum is of order

    1 + log X/(nf log f).

The constant lower term follows already from the cost of H. Hence growth of nf log f faster than log X yields the continuous limit, and growth slower forces divergence under the displayed interval hypothesis. The order result does not identify the constant in the comparable regime. The unconditional claims above used only the classical estimates in the supplied parent work.

## ONE-020 · Sharp order for capped and unrestricted integer products

Let n→∞, X=N/n→∞, L→∞, f=X/L→∞ and Z=(log X)/n. Write I_C for minimum log cost divided by N under the integer conditions of ONE-007, allowing C=∞ to omit the top constraint. Then

    I_C ≍_C 1 + Z/(f log f)                  for every fixed 1≤C<∞,
    I_∞ ≍   1 + Z/(f log(2+Z)).

Here ≍ means bounds above and below by positive constants. The fixed-cap value tends to the exact τ_C when Z=o(f log f). It diverges when Z/(f log f) tends to infinity. The unrestricted value also diverges in that latter regime, since Z/(f log(2+Z)) then diverges. At comparable scales these are order estimates, leaving the leading constant open.

### Additional classical input

The implication in ONE-019 is unconditional by [Guth and Maynard, New large value estimates for Dirichlet polynomials, Corollary 1.3](https://arxiv.org/pdf/2405.20552#page=2). Taking length Y^(3/4) lies in the stated range for sufficiently large Y and yields a prime. This is an imported short-interval theorem. ONE-016–018 retain the independent route using the parent estimates. The fixed-cap claim now follows directly from ONE-018–019. More explicitly, if Dq≤X^c for small fixed c, the intervals of ONE-015 have length ≫ X/(Dq²) and endpoints of order X/q. For c sufficiently small this beats a three-quarter power, and p²>DX.

### Unrestricted lower bound

We refine ONE-017 using the fact that fewer than n paid occurrences at any prime suffice for a contradiction. Write W=total log cost/L, so W≥(log 2+o(1)) nf by the cost of H. We may assume W≤c log X with small c. Otherwise W log(2+W/n) ≫ log X already. Every top is ≤L exp W. With s,t as in ONE-017, Σ s≤W/log 2 and k≤W/log 2. Now set

    δ=n/(10000 W),   Q=ceil(8/δ).

Discard indices with s>1/(16δ), fewer than n/100. For the rest approximate s and moderate t≤1/(4δ) simultaneously to within δ/8 by q≤Q^(2k). On y=q+z, δ≤z≤2δ, the moderate tops incur no carry. For a large t the fraction of displacements where a carry is possible is at most

    3sδ(1+2/(tδ)) ≤ 27sδ

since {sy}≤3sδ. Therefore the expected number of possible carries, including all discarded entries, is below n/4. At least half of this interval has fewer than n. Partition at the endpoints of the excluded pieces {ty}≤3sδ for the large tops. There are at most 1+2k(exp(W)δ+2) components after partition, so a whole open interval of length at least δ/[2(1+2k(exp(W)δ+2))] has fewer than n possible carries.

If W log(2+W/n)≤c log X for sufficiently small c, then log q=O(c log X), log f≤O(log W) and the chosen interval has length ≥exp(−O(W+log W)). Hence its image p=L/y has endpoints ≥X^(1−O(c)) and relative length ≥X^(−O(c)). For sufficiently small c the additional classical input supplies a prime inside, and every top is below p². This prime is <X/2 eventually. Thus H requires n occurrences, a contradiction. This gives W log(2+W/n) ≫ log X. If W/n≤Z, divide by n log(2+Z). Otherwise W/n>Z already. Combining with the target cost gives the lower bound.

### Unrestricted upper bound

If Z stays bounded the fixed-cap bound suffices. For Z large use ONE-018 with the power of two R in (√Z/2,√Z] instead of √f. The tops of the amplification chain may now exceed X. The argument needs no cap and still uses only first powers as sufficient contributions. The target above 2L can simply be covered by n dyadic chains from floor X for this order estimate. The cost in W units is

    O(nf + n√Z + n + log(2R) + log X/log R)
      = O(nf + log X/log(2+Z)).

This gives the second claim.

### Consequence for the value of removing the cap

For a fixed C, the order of the ratio I_C/I_∞ can itself grow without bound, even though both costs diverge. For example take integer X→∞, n=floor(log log X), L=ceil(X/n), N=nX. Then f∼n, Z∼log X/log log X, and the ratio is of order log log X / log log log X. The fractional cost remains bounded even with cap 1 by ONE-014. This separates the effects of integral multiplicities and available top sizes.

## ONE-021 · Exact convergence threshold and additive cost

For fixed C≥1 put A=log X/(nf log f), under the hypotheses of ONE-020. There are constants 0<c_C≤K_C<∞ with

    τ_C + c_C A − o(1) ≤ I_C ≤ τ_C + K_C A + o(1).

Consequently I_C→τ_C **if and only if** A→0. Even a finite positive limiting A forces a positive excess above τ_C. This resolves the threshold between convergence and nonconvergence in ONE-020. An exact coefficient at the transition remains open.

The upper construction of ONE-018 costs at most O(f^(−1/2)+log f/(nf)+1/f+A) beyond the near-minimizing compact mixture and its arbitrarily small correction chains. If L<√X use ONE-014, where log X/f→0. Sending the fixed approximation tolerances to zero gives the stated upper bound.

For the lower bound, take any ε>0. By ONE-005 §1 on the capped parameter set choose a bounded nonnegative price D with ∫DR≥τ_C−ε and ∫Db≤E on every allowed split. Truncate **D itself** to a compact interval away from zero and smooth by the one-sided dilations of ONE-007 with loss at most ε. Truncation decreases every price integral and smoothing maintains feasibility. This price vanishes near zero, unlike the normalized adjustments used for the numerical estimates.

Let each factor's priced cost be the sum of D(p/X)log p over its prime occurrences. The target receives normalized cost at least τ_C−2ε+o(1) by PNT. For m<aX where a is the start of support the priced cost is zero. For m≥aX and smaller side l=o(X), the ratio of priced cost to original log tends to zero by the short-interval estimate in 118/ONE-100. For all other subsequences with l/X bounded below the upper ratio is ≤1+o(1) by the macroscopic argument there. Thus for sufficiently small fixed δ>0 and all large X every factor with l≤δX receives at most half its original log. Otherwise a diagonal sequence with l/X→0 contradicts the ratio tending to zero. All factors have upper ratio ≤1+o(1).

Along any subsequence with bounded I_C the list contains only O_δ(n) factors having l>δX, since each costs at least δX log 2. But its total length is ≥b_C log X/log f by ONE-016 and ONE-020. The remaining terms each cost ≥L log 2. Therefore

    τ_C−2ε ≤ I_C − (log 2)/2 [ b_C A − O_δ(1/f) ] + o(1).

Let ε→0. This gives the desired lower bound on bounded subsequences, with positive coefficient independent of ε. On subsequences with I_C→∞ necessarily A→∞ by the upper estimate, and the order lower bound in ONE-020 suffices after reducing the coefficient. The two cases imply the full assertion by subsequences. This argument isolates the cost of being required to use whole factors even when the extreme prime cells account for little of the target mass.

## ONE-022 · Paired Möbius tail and sharper constants

Pair each odd d with 2d in ONE-004. Since μ(2d)=−μ(d) for odd d and μ vanishes on multiples of 4, use only odd d and replace e(s) by e(s)−e(s/2)/2. On [a,b) the harmonic weight bound is now (b−a)/(2a)+b/M, by comparing every term after the first with the integral on the preceding length-two interval. Twice the paired residual is evaluated with integer error allowances for both arguments. The tail constant is halved, and |Σ_{d≤y, d odd} μ(d)/d|≤2 follows by iterating the relation with m(y). For s≥L the remaining error is ≤2V/s, contributing at most V/L+2V/M by counting odd d. Thus the tail after the finite blocks costs at most |e(L)|+2V/L+2V/M. Here L/2 exceeds the final slope breakpoint.

Use bash run improved.py grids/600_10_5.json 1600 800000 after make_mu.py. odd.py uses the paired estimate, and scale 10^13 in the finite jump calculation. fastprice.py rounds h upwards at scale 10^18 and uses differences of SAMcalc 45-trit logs. The previous unpaired tail at L=300000 gave 0.373936 and the first paired attempt 0.325732, both above the finite bound. The new tail is below 0.277154, the finite upper below 0.292091. improved.txt gives an excess of at least 0.0041341160. Thus τ≥0.69728129. This supersedes the ONE-004 constant.

## ONE-023 · One period suffices for the positive mixtures

By ONE-008 every such mixture's coverage has the form mass/(2W)+s F(1/s) with F periodic of period one. For s<1/2 choose s′ in [1/2,1] with 1/s′ congruent to 1/s modulo one. Coverage is the convex combination of mass/(2W) and coverage at s′ with weight s/s′ on the latter. The demand is one throughout. Hence exact verification needs only the limit mass/(2W) and the interval [1/2,N]. periodic.py and periodcheck.py implement the reduced search and check. At N=80 this gives 0.7006061347 compared with 0.7014167093 from the mass heuristic. The larger independent ONE-008 run upper360_6.json gives 0.6978755502 (upper.txt), superseding upper300_6.json.

## ONE-024 · Sparse signed search

deep.py starts with selected entropy constraints and adds violated rows. After rounding, it replaces each prefix value by the maximum of itself and all sums of preceding complementary prefixes, then raises the tail slope as needed at crossing pairs. fastprice.py checks all pairs independently using the ONE-009 method and the same integer-log enclosures as ONE-022. deep9000_1000.json gives a signed negative cost at least 0.0126405018. The objective estimates in deep.log are only candidate searches.

## ONE-025 · Exact transfer when no top bound is imposed

Write B=Z/(f log(2+Z)), Z=(log X)/n. For f→∞ with f=o(log X), the unrestricted fractional optimum tends to τ and the unrestricted integer optimum satisfies

    τ+c B−o(1) ≤ I_∞ ≤ τ+K B+o(1)

for absolute positive constants c,K. Thus convergence to τ holds exactly when B→0 in this range. The restriction f=o(log X) includes every subsequence in the critical and divergent regimes of ONE-021, since A bounded below forces f/log X≪1/(n log f). The upper estimate here works for all f→∞. The lower argument uses the stated restriction.

### A uniform estimate for escaping tops

Choose a bounded nonnegative compactly supported price D on [a,b] inside (0,∞) as in ONE-021, now using the unrestricted dual with objective within ε of τ. For a binomial with smaller side l≥L and m/X→∞, its total price divided by its log tends uniformly to zero. Here are the details.

For m≥X^(3/2), count at most one occurrence at each prime power for each prime in [aX,bX]. PNT gives the upper price O(X log m/log X). Dividing by l log(m/l), if l≤X^(5/4) use log m/log(m/l)≤6 and X/l≤f. If l>X^(5/4) use log m/log(m/l)≤1+log l/log 2. Both ratios tend to zero.

For m<X^(3/2) only first powers occur eventually. When l/X→∞ the total prime price O(X) suffices. Otherwise pass to l=O(X). Then m−l<jp≤m requires j comparable to m/X. Each interval has length l/j≫√X/f, hence log length comparable to log X. The upper interval sieve of 118/ONE-100 bounds the total price by O(Σ_j l/j)=O(l), negligible compared with l log(m/l). These alternatives exhaust all subsequences.

Together with the bounded-top argument this establishes a uniform ratio ≤1+o(1) for every binomial. Outside some fixed compact region l≥δX, m≤DX (here D in the endpoint denotes a constant), the ratio is ≤1/2 for large X by diagonal selection. Thus the fractional lower limit is τ, with upper limit from ONE-014 by taking the infimum over fixed caps.

### The additive term

For bounded integer cost, factors inside that compact region contribute only O_δ(n) entries. In the uncapped avoidance proof we need a count lower bound, not only a cost lower bound. Repeat ONE-020 with W=O(nf). Its reciprocal interval on which fewer than n first powers pay has relative length ≥exp(−O(W+log W+k log(2+W/n))) and endpoints at least X times that lower factor. The term O(W) accounts for the largest top. If B is bounded below and Z tends to infinity, W/log X=O(f/Z)=O(1/log(2+Z)) tends to zero. Also f≪Z, so log(2+W/n)≤O(log(2+Z)). The prime interval argument forces k≫log X/log(2+Z) with absolute implied constant for sufficiently large X. The bounded-cost condition and B bounded below imply Z→∞ since f→∞. Removing the O_δ(n) compact factors and repeating the half-price argument of ONE-021 gives the lower estimate. On subsequences with B→0 the fractional lower limit suffices, and with B→∞ use ONE-020.

For the upper estimate use the near-optimal compact mixture of ONE-007 at any fixed cap and then ONE-018 with a power R within a factor two of max(√Z,√f). Its extra normalized cost is O(1/√f+B) because √Z≪1+Z/log(2+Z) and log R≫log(2+Z) eventually. Send fixed approximation tolerances to zero and take the infimum over caps. The random corrections are independent of the cap of the initial mixture.

## ONE-026 · A single transition law for every moving top cap

Let the cap C=C(X,n) range arbitrarily in [1,∞], under the growth assumptions of ONE-020. Define

    U=min(C f,Z),     J=Z/(f log(2+U)),     Z=(log X)/n,     f=X/L.

Then **I_C ≍ 1+J with absolute constants**. This unifies every intermediate scale, including caps that oscillate or grow without bound. The transition in the effect of the cap itself occurs at C f on the scale of Z.

There is also a more precise additive result. If either C=o(L) or f=o(log X), then

    fractional optimum = τ_C + o(1),
    τ_C + c J − o(1) ≤ I_C ≤ τ_C + K J + o(1)

with absolute positive c,K and τ_∞=τ. The upper inequality needs neither extra restriction. In particular in either range the integer minus fractional optimum tends to zero exactly when log X=o(n f log f). Indeed J≤A up to a bounded factor when Z≥f and J→0 automatically when Z≤f (split at Z=√f). Conversely if A stays away from zero then Z≥c′ f log f and J≥Z/(f log(2+Z)) stays away from zero by monotonicity in Z.

### Order bounds

If C f≥Z apply the unrestricted lower bound of ONE-020. Otherwise C f<Z≤log X, hence log C=o(log X). The simultaneous interval inequality with D=C in ONE-016, upgraded by ONE-020, gives k≫log X/log(C f) with an absolute constant. Every term costs ≥L log 2. This gives the required estimate together with the target cost.

For the upper correction take R a power of two within a factor two below √max(f,U). Then 4LR≤CX eventually. The amplification chain, central samples, and residual samples of ONE-018 cost in normalized units at most

    O((R + 1 + log R/n + Z/log R)/f) = O(1/√f+J).

For U≤f this is immediate. For U>f use √U+log U=O(Z/log(2+U)). Dyadic chains from floor X suffice for the order bound.

### Continuity and additive upper estimate

The function C↦τ_C is continuous on the extended interval [1,∞]. For C′≥C shrink any cover at C′ by factor C/C′. The ramp loses at most 2 log(C′/C) uniformly, supported in (0,1]. Use that multiple of U_1 from ONE-006. Hence

    0≤τ_C−τ_C′≤4(log 2) log(C′/C)

for finite caps. Continuity at infinity is ONE-006. Passing to subsequences, assume C tends to a limit C₀. For finite C₀ use the near-optimal averaged mixture in ONE-007 at C₀, with a fixed small extra downward dilation if necessary to fit the varying cap. Its uniform lost coverage is arbitrarily small, supplied by the dyadic correction. For infinite C₀ start with an arbitrarily large fixed cap. In both cases add the new small-prime correction just computed. This gives the asserted upper estimate. For fractional recovery the small-prime step uses ONE-014 instead.

### Lower transfer with moving cap

Use the same subsequences. At a finite limiting cap C₀ take compact prices as in ONE-021, dilating the argument to D(C₀ x/C) so that all splits obey the required bound. These prices converge uniformly and have common compact support away from zero. For C₀=∞ take unrestricted compact prices approaching τ. If f=o(log X), ONE-025 already handles every escaping top. If C=o(L), then m≤CX=o(X²) and only first powers affect the compact adjustment. When m/X→∞ and l/X→∞ the O(X) prime bound suffices. Otherwise take l=O(X), so for p in the price support, m−l<jp≤m requires j comparable with m/X. Then l/j≫L/C→∞. The interval sieve of 118/ONE-100 bounds the priced fraction by

    O(log X / (log(lX/m) log(m/l))) = o(1),

since log X=log(lX/m)+log(m/l) and both terms tend to infinity. This gives fractional convergence and the compact-factor dichotomy of ONE-021 in both ranges.

For the integer increment, it suffices to consider bounded cost subsequences with J bounded below, by the order estimates and fractional convergence. These satisfy f=o(log X). If C f<Z, use the order proof's factor count. Otherwise use the count in ONE-025 since J=B there. In either case there are at least an absolute constant times nf J entries. Only O(n) can be inside the compact factor region. Apply the half-price estimate of ONE-021. This establishes the additive lower bound.

## ONE-027 · Explicit constants across the transition

With U,J as in ONE-026, on every sequence with liminf J>0, including C=∞,

    (13/43) log 2 ≤ liminf (I_C−τ_C)/J
                    ≤ limsup (I_C−τ_C)/J ≤ 2 log 2.

The same bounds hold on replacing τ_C by the fractional optimum. The constants apply to all cap growth rates. In this regime f log(2+U)=O(Z), so f=o(log X), U→∞ and Z→∞. Put K₀=log X/log(2+U)=nfJ. In particular K₀/n→∞.

### Upper coefficient

The small primes can be handled by (1+o(1))K₀ nearly smallest factors, plus preparations of negligible cost in units L K₀. In ONE-018 take R a power of two immediately below or equal to U/(log U)³. Take d=ceil(L/log U) and M=2L+d. Amplification uses tops ≤RM≤CX and costs O(nLR)=o(LK₀), since U≤Z. The central correction for p≤R costs O(L(n+log(2R)))=o(LK₀), since U≤log X. For the survivors with R<p≤2L draw l uniformly from L through L+d. Failure probability per draw is bounded by

    (p/R+1)(1/p+1/(d+1)) ≤ 8 log U/R.

Take h=ceil((1+ε)K₀) independent draws with ε>0 fixed. The probability of fewer than n successes for one prime is at most 2^h(8 log U/R)^(h−n). Its log is at most −(1+ε+o(1))log X. The union bound over ≤2L primes suffices. The h factors cost at most h M log 2. Combine with the compact approximation at cost τ_C+o(1) as in ONE-026 and let ε decrease to zero. Dividing by N J=L K₀ gives the upper coefficient.

### Lower coefficient

The upper estimate gives W=O(K₀)=o(log X) along minimizing lists. Thus every top is ≤X^(1+o(1)). We show

    k ≥ (13/86−o(1)) K₀.

For C f≤Z use ONE-015. There log q≤2k(log U+O(1)). The forbidden prime interval has endpoints of order X/q and length ≫X/(Cq²), where C≤log X. For C f>Z use ONE-020 with displacements and fewer than n carries. Here W/n=O(Z/log(2+Z)), so again log q≤2k(log U+O(1)). In the latter case the endpoints are comparable to X/(fq) and length at least X^(1−o(1))/q² since exp W=X^o(1) and f≤log X eventually. In both cases the endpoints are at most X/q and at least X^(1−o(1))/q.

If k/K₀ stays below 13/86 by a fixed positive amount on a subsequence, then q≤X^a with a<13/43 fixed. Since

    1−2a > (17/30)(1−a),

the interval exceeds the lower endpoint to the power 17/30+ε for some fixed ε>0, also when q is smaller (use log q/log X in the same inequality). The short-interval corollary cited in ONE-020 gives a prime by placing an interval of this latter length strictly inside. Its square exceeds every top. This contradicts coverage and gives the count bound.

To get an additive lower bound take the compact prices of ONE-026, with loss η>0 in the target price. Outside a fixed compact factor region the priced ratio can be made ≤η, by the same escaping estimates used there. There are O_η(n I_C)=o(K₀) entries inside since I_C=O(1+J) and f→∞. Every remaining entry costs at least log binom(2L,L)=(2 log 2−o(1))L. The compact entries have priced ratio ≤1+o(1) and o(1)I_C=o(J). Thus

    I_C ≥ τ_C−η+(1−η)(13/86−o(1))(2 log 2−o(1))J−o(J).

The argument works along every subsequence after taking a converging subsequence of caps in [1,∞]. Let η decrease to zero. Fractional convergence by ONE-026 and liminf J>0 yield the last assertion.

## ONE-028 · One fine coordinate per factor

The lower coefficient of ONE-027 doubles. In its notation, for every liminf J>0,

    (26/43) log 2 ≤ liminf (I_C−τ_C)/J
                     ≤ limsup (I_C−τ_C)/J ≤ 2 log 2.

The same holds relative to the fractional optimum. The earlier simultaneous approximation paid for two fine coordinates per binomial. One coordinate only needs a fixed coloring, because the forbidden differences have comparable minimum and maximum distance from zero.

In units of L let s=l/L be the smaller side and t=m/L the top, so t≥2s≥2. Take δ=1/(4Cf) when Cf≤Z, and δ=n/(10000W) otherwise. In the second case discard large s as in ONE-020. Call a top moderate if tδ≤1/4. This includes every top in the first case.

For every retained factor record the cell of the smaller-side phase on the circle in ceil(8/δ) equal bins. For a moderate top set d=tδ and partition its phase circle into 32 ceil(1/(4d)) equal bins. Record only the bin index modulo 32. The width w satisfies d/10≤w≤d/8. Two points of the same color are either at circular distance ≤w or at least 31w>2d, since the total bin count is divisible by 32.

Pigeonhole the simultaneous records at integers from zero through (32 ceil(8/δ))^k. For the positive difference q of two equal records and every z∈[δ,2δ] put y=q+z. The smaller-side phase {sy}=sz+e with |e|≤δ/8 and no wrap. For moderate tops, a carry would require {ty}<{sy}, hence

    tq mod 1 ∈ [−tz,−tz+sz+e) mod 1.

This arc has circular distances between (t−s)δ−δ/8≥7d/16 and 2d≤1/2 from zero. Both possibilities for equal colors exclude it. The large tops and discarded entries are handled by exactly the displacement averaging of ONE-020, which uses only the estimate on {sy}. Thus the same prime contradiction applies, now with

    log q ≤ k (log U + O(1)).

In the second case use W/n=O(Z/log(2+Z)) as before. Consequently k≥(13/43−o(1))K₀. The price argument of ONE-027 gives the displayed improvement. The count is for all integer factors, with repetitions. The proof needs no independence of the phase coordinates.

## ONE-029 · Halving the upper constant by counting reciprocal cells

In ONE-028 the upper coefficient improves from 2 log 2 to **log 2**. Keep the construction and notation of ONE-027. It suffices to use h=ceil((1/2+ε)K₀) random splits instead of ceil((1+ε)K₀).

The amplification survivors satisfy {M/p}<1/R. For p≤√X test each survivor separately. For larger p group by the interval of length 1/(MR) containing 1/p in a fixed uniform grid. There are at most 1+MR/√X such intervals, hence at most X^(1/2+o(1)) tests in total, since R≤log X and M≤X. Choose one survivor p₀ per occupied interval. If a sampled l fails to carry for any survivor in that interval, {l/p}≤{M/p}<1/R. Thus the distance of l/p₀ to an integer is ≤2/R because l≤M. It suffices to count this enlarged failure event at p₀.

The probability is at most (4p₀/R+2)(1/p₀+1/(d+1))=O(log U/R), using R<p₀≤2L and d=ceil(L/log U). The same bound holds for the smaller tests. The log probability of fewer than n robust successes in a test is ≤−(1/2+ε+o(1))log X. The union bound works. The final h factors cost at most h M log 2, giving the stated constant as ε→0. All prior estimates for the preparation remain unchanged.

In particular the actual prime problem now satisfies, when liminf J>0,

    (26/43) log 2 ≤ liminf (I_C−τ_C)/J
                      ≤ limsup (I_C−τ_C)/J ≤ log 2.

## ONE-030 · Exact coefficient for the all-base carry problem

The same construction and the new coloring give an exact answer for a related question. Require the carry sum to meet the target at every integer base b≥2. For clarity one may either count the first powers alone, or for each b use the sum of carries at b,b²,... as in the prime valuation. Thus the required inequality in the first version is

    Σ [floor(m/b)−floor(l/b)−floor((m−l)/b)] ≥ max(0,min(n,floor(N/b)−n)).

This is a stronger covering condition on the same priced binomial list. It is a separate target. Let I_C^all be either minimum with log cost divided by N. For arbitrary moving caps and liminf J>0,

    I_C^all = τ_C + (log 2 + o(1)) J.

Indeed the upper construction of ONE-029 uses only first powers, and works unchanged with all integer bases in place of primes. No primality entered residue counts, grouping, dyadic chains or compact approximation. For the lower bound repeat ONE-028. If k≤(1/2−ε)K₀ then q≤X^(1/2−ε/2) eventually, because the record bound is exponential with log per entry at most log U+O(1). The missing interval in the base coordinate has length ≥X^(1−o(1))/q²→∞ and hence contains an integer. Its square exceeds every top. Fewer than n carries are available there. This forces k≥(1/2−o(1))K₀. Price the prime subset as in ONE-027, which remains valid since the prime requirements still hold. This gives the matching coefficient. For J→0 the same all-base construction attains τ_C+o(1) whenever the lower transfer conditions of ONE-026 hold.

## ONE-031 · Exact prime coefficient under a precise interval assumption

If for each fixed ε>0 every sufficiently large Y has a prime in (Y,Y+Y^ε], the proof of ONE-030 gives the same coefficient log 2 for the original prime problem. Indeed the missing interval with q≤X^(1/2−ε/2) has length ≥X^(ε−o(1)) and endpoints ≤X. The assumed power can be chosen smaller. The unconditional prime bounds in ONE-029 use only the cited 17/30+ε input. Whether the structured family of missing intervals alone forces the full coefficient is open here.

## ONE-032 · Strongest unconditional prime coefficient here

In ONE-029, the lower coefficient can be raised to **(38/59) log 2**. More generally, if all sufficiently large backward intervals [Y−Y^θ,Y] contain a prime for a fixed θ in (0,1), the missing intervals in ONE-028 yield coefficient

    2 (1−θ)/(2−θ) log 2.

Indeed k/K₀ bounded strictly below (1−θ)/(2−θ) gives q≤X^a with a strictly below this ratio. Then 1−2a>θ(1−a). The missing interval has length ≥X^(1−o(1))/q², with upper endpoint ≤X/q. A backward interval of the specified size fits wholly inside by taking its right endpoint slightly inside the upper end. Its prime yields the contradiction. Apply [Baker, Harman and Pintz, The Difference Between Consecutive Primes, II, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1) with θ=0.525=21/40. This supplies the stronger lower coefficient without a new hypothesis. ONE-029's upper coefficient and ONE-030's exact all-base result are unchanged.

## ONE-033 · Independent prices and a rounding control

The best verified positive certificate in this section has τ₁≤0.6976215802. The exact endpoint test at grid 480 uses the single-period reduction ONE-023.

### ONE-034 · Unscaled endpoint failures

Before rescaling, the rounded list covers only 9999999883/10000000000 of the demand at s=474. Thus retaining the optimizer's objective as a cover price would be incorrect. The reciprocal rescaling corrects every endpoint and preserves positivity. For N=420 the deficient point was s=415/8 and the ratio 79999993781/80000000000. These are integer checks in the local scripts, with no declared Duck controls.

From the integer coefficients of ONE-008 the log-atom coefficient for a prime p is

    Σ_{j≥1} Σ_{p^j divides i, i≥1} i² y_i / (4 W N · worst) − 1_{p=2},

where worst is the pre-rescaling coverage ratio. The last term subtracts log 2. This rearrangement gives a second certified computation after the direct SAMcalc endpoint logs.

| Grid | Input and task file | Duck native key | Excess, rounded | Absolute upper |
|---|---|---|---|---|
|360|upper360_6.json, upper360_6.task.json|ONE_EXCESS_360|0.00472836955907|0.6978755502|
|420|upper420_6.json, upper420_6.task.json|ONE_EXCESS_420|0.00458612646685|0.6977333071|
|480|period480.json, period480.task.json|ONE_EXCESS_480|0.00447439962926|0.6976215802|

Reproduce by bash run price_task.py upper420_6.json or upper360_6.json, and bash run period_task.py period480.json. Inputs to Duck are also retained with .task.submitted.json endings. Full native returns have filenames equal to the keys plus .json. Run python3 price_receipts.py to recover price_receipts.txt. Duck 2.3.5 / core 0.11.3 GEN5_LOG_EVALUATE, 192 bits, returned COMPLETED and CERTIFIED_LOG_EVALUATION on each, control_outcome absent. Candidate searches used primal.log and periodic.log. Direct verification outputs are upper.txt and period480.txt.

## ONE-035 · Exact price of reaching the last active scale

Here is a broader law for prime demands. A target may assign very little mass to primes far below X and still pay a leading cost just for reaching them. The decisive quantity is how far down the reciprocal coordinate the demand stays at least one.

Fix C≥1 finite. Let F be nonnegative continuous on [0,∞), supported on [0,1]. Replace the prime exponents of H by nonnegative integers d_n(p/X) where d_n is zero above 1 and d_n/n→F uniformly. Suppose for some fixed 0<a<1 and T=T_n→∞ the values d_n(x) are at least one on [exp(−T),a] and zero below exp(−T). Allow T=∞ to mean positive for all 0<x≤a. Outside the stated interval above a no positivity is required. Let τ_C(F) be the continuous capped minimum from ONE-005. Define

    P=min(T,(19/59)log X),   Q=min(T,(1/2)log X),   H₀=n f log f.

Then the fractional minimum tends to τ_C(F). The integer minimum I_C(d) satisfies

    I_C(d) ≥ τ_C(F) + (2 log 2−o(1)) P/H₀ − o(1),
    I_C(d) ≤ τ_C(F) + (2 log 2+o(1)) Q/H₀ + o(1).

For the two all-base versions of ONE-030, replace P by Q in the lower estimate. In particular the coefficient is **exact for prime demand when T≤(19/59)log X**. More generally, the convergence threshold is min(T,log X)=o(H₀). The same inequalities hold with τ_C(F) replaced by the fractional price.

### Continuous transfer

The mixture minimum is finite by boundedness and U_1. The compact price argument of ONE-021 still applies, since uniform error in d_n/n changes the normalized target price by o(1), by PNT. In the upper approximation ONE-007 the uniform continuity of F bounds the loss under a small downward dilation, even for a nonmonotone profile. The ignored error from approximating d_n/n uniformly is supplied by extra chains from floor X at normalized cost o(1). Take the small-prime correction multiplicity to be n′=ceil((1+‖F‖∞) n), enough eventually, and use the same n′ in the chains from floor(a′X) for an arbitrarily small approximation cutoff a′. Thus fractional convergence holds and the integer construction needs only a correction for p≤2L. These arguments work with all integer bases as the upper constraints, pricing primes alone below.

### Upper coefficient

When L<√X the correction of ONE-014 is negligible and Q/H₀→0. Otherwise use M=2L+ceil(L/log f) and a power R of two just below f/(log f)³ (within a factor of two). Amplification and the p≤R correction cost o(1) after normalization. All individual tops fit the cap eventually.

If T≤(1/2)log X, all remaining active primes are ≥X exp(−T). There are at most 2+MR exp(T)/X reciprocal cells of width 1/(MR) needed for them. This is O(exp T) since MR≤X. Otherwise use ONE-029 with at most √X individual tests plus 2+MR/√X cells. Thus the total number is O(exp Q) in either case, including for all integer bases. In each test the enlarged failure probability is O(log f/R), whose log is at most −(1−o(1))log f.

If Q/H₀ stays bounded below by a positive constant, then Q/log f≫nf, so h=ceil((1+ε)Q/log f) trials for any fixed ε>0 allow the union bound with n′ successes by 2^h times the failure probability to the power h−n′. Cost is at most h M log 2. Let ε decrease to zero. When Q/H₀→0 take h=ceil(2n′+4Q/log f), which gives the same existence argument and o(1) extra cost. Subsequence selection gives the upper inequality.

### Lower coefficient

It suffices to consider P/H₀ bounded below, since otherwise fractional convergence suffices. Then log(Cf)=o(P). If a list has k≤(1−ε)P/log f factors, the coloring of ONE-028 with δ=1/(4Cf) provides a common interval y=q+z, δ≤z≤2δ, where none of them carry and log q≤(1−ε/2)P eventually. The corresponding base p=L/y has

    exp(−T) ≤ p/X ≤ 1/f < a.

The interval has length ≫X/(Cf² q²), with endpoints of order X/(fq). Since log f=o(P), the strict margin in the exponent puts a prime inside by ONE-032, and p²>CX. For all integer bases replace P by Q in the argument and use interval length tending to infinity. Thus k≥(1−o(1))P/log f in the prime case, even though only a single occurrence was required there.

Finally only O_η(n I_C(d)) entries lie in the compact factor region with priced ratio possibly above η. This is o(P/log f) because the upper estimate gives I_C(d)=O(1+P/H₀) and Q/P≤59/38. Every remaining factor has log cost ≥(2 log 2−o(1))L. Subtract the price paid on the compact region as in ONE-027, let η decrease to zero, and obtain the claimed additive inequality. The proof works also when F vanishes identically.

## ONE-036 · A one-unit perturbation with divergent cost

Take F(x)=x(1−x) on [0,1] and zero elsewhere. Compare integer prime demands floor(nF(p/X)) and ceil(nF(p/X)). They differ by at most one at each prime. The two target logs divided by N differ by at most θ(X)/N∼1/n. The two fractional minima both tend to τ_C(F).

For rounding down the lower activation endpoint is (1−√(1−4/n))/2, of order 1/n. Thus T=log n+o(1) and the integer minimum tends to τ_C(F) for every allowed growth regime. For rounding up T=∞. With n=floor(log log X) and L=ceil(X/n) the integer price for upward rounding diverges by ONE-035. This is an unbounded effect from changing each exponent by at most one.

## ONE-037 · Arbitrary finite transition offsets

For β>1 take F(x)=(1+log(1/x))^(−1/β) on (0,1/2], set F(0)=0, taper linearly to zero at one and extend by zero. Use floor(nF). Then T=n^β−1 exactly for large n. For integer X=ceil(exp(n^(β+1))) and L=ceil(X log n/(d n^(β−1))) with d>0 fixed,

    I_C(demand) → τ_C(F)+2 log 2 / [d(β−1)].

Indeed f∼d n^(β−1)/log n and H₀∼d(β−1)n^β, so ONE-035 gives both bounds with the same constant. The entire range of positive offsets is realized for one fixed profile by changing only the side cutoff.

## ONE-038 · A concrete primorial interval with an exact answer

Fix 0<α≤19/59 and C≥1 finite. Let X be an integer, L an integer with f=X/L→∞ and f log f=o(log X). Form the product of all primes in [X^(1−α),X]. Among binomial lists with both sides ≥L and tops ≤CX whose product is divisible by this primorial interval,

    minimum number of entries ∼ α log X / log f,
    minimum log cost ∼ 2α(log 2) L log X / log f.

The same single sequence of constructions attains both asymptotics. The prime product itself has log asymptotic to X by PNT. Its optimal binomial price divided by X diverges, with leading constant 2α log 2 on the scale log X/(f log f).

For the lower bounds use the color argument of ONE-035 with T=α log X. Every entry costs at least log binom(2L,L)∼2L log 2. For the upper bound use one dyadic chain from floor X for primes >2L. Its log cost is O(X) and it has O(1+log f) entries. For p≤2L use the amplification chain starting at M=2L+ceil(L/log f) with R within a factor two below f/(log f)³. Every relevant prime exceeds R eventually. This costs O(LR) and O(log f) entries. Group the remaining primes as in ONE-035 and take (1+ε)α log X/log f random splits, rounded up. Both preparation costs and counts are negligible on their respective scales. Let ε→0. The argument still works if each prime has any prescribed integer multiplicity between 1 and r_X=o(log X/(f log f)), by repeating both preparations r_X times and requesting r_X successful samples per cell.

### ONE-039 · Rigidity at minimum cost

Every asymptotically log-optimal list in ONE-038 has asymptotically the minimum number of entries. For every fixed ε>0, all but a vanishing fraction have **both** sides in [L,(1+ε)L]. Indeed monotonicity of binom(a+b,a) in each side and Stirling give a fixed positive extra cost in units L if either side exceeds (1+ε)L. The sum of costs above the per-entry minimum is o(L log X/log f), proving the assertion. The exceptional entries together also cost a vanishing fraction of the total. This explains why the few larger factors in the amplification construction can be essential in operation and negligible in total cost.

## ONE-040 · Explicit optimal list without finding any primes

For the single-copy primorial interval of ONE-038 there is a deterministic formula for the factors. It does not test primality or even enumerate the integers in the interval. In fact its first-power floors cover every **real** base b between X^(1−α) and X. This construction works throughout 0<α<1, with matching prime optimality through α=19/59. It has optimal leading count and cost for the real-base first-power problem throughout 0<α<1.

Write Y=X^(1−α). Use integer X and the same fixed-cap assumptions f→∞ and f log f=o(log X). The following choices are for sufficiently large X. Use d=ceil(L/log f), M=2(L+d), and take R the largest power of two ≤f/(log f)³. Set B=R/8, an integer eventually.

1. Use the dyadic chain of ONE-007 starting at X, down through the last legal split. This covers every real b>2L up to X.
2. Include binom(2^(i+1)M,2^i M) for 0≤i<log₂ R. A base b≤2L avoiding these has M/b=k+θ with k≥1 an integer and 0≤θ<1/R.
3. Include binom(M,M/2). This pays when k is odd, since twice the fractional part of M/(2b) is then 1+θ.
4. For i from 1 through ceil(log_B(2M/Y)), include binom(M,l_i), where

       l_i = M/2 + ceil(M/B^i).

For even k choose the smallest i with B^i≥2k. It is in the list because k≤M/Y. We have 1/(2B)<k/B^i≤1/2. Thus

    l_i/b = k/2 + θ/2 + k/B^i + θ/B^i + ε/b,     0≤ε<1.

The terms after k/2 sum to more than θ because 1/(2B)=4/R, and to less than one since θ<1/R and b≥Y→∞. Hence {l_i/b}>{M/b}, giving a carry. This also handles θ=0, where equality of residues would have failed.

All shifted sides are legal since M/B+1=o(d), and RM≤X eventually. The number of shifted bins is ∼α log X/log f since log B∼log f and log f=o(log X). All other terms number O(log f), costing O(X), both negligible under the growth condition. This realizes the two leading constants of ONE-038 by explicit factors. The formulas involve only sizes and rounding. Replacing log f by the integer bit length of floor f in d and R retains the asymptotics.

For real-base first-power optimality use the coloring of ONE-028. A list shorter than (1−ε)α log X/log f has a whole simultaneous no-carry interval with b between Y and X by log q≤(1−ε/2)α log X. Its length need not exceed one. The same reasoning for integer first powers gives optimality through α=1/2. For 19/59<α<1, real-base optimality is distinct from the open sharp prime lower bound.

## ONE-041 · Thirty-two binomials cover an entire 256-octave interval

There is a simple exact family where every entry is needed. For r≥3 integer let

    B=2^r,  X=B^(4r),  Y=B^(3r),  M=X/B,  L=M/2−M/B.

Use these 2r factors:

* A_j = binom(2^(j+1) M,2^j M) for j=0,...,r−1.
* D_i = binom(M,M/2+M/B^i) for i=1,...,r.

They cover every **real** base b in [Y,X] by first-power carries. There are also 2r integer bases in that interval whose incidence matrix on these factors is exactly the identity. Thus no factor can be dropped, even with arbitrary positive weights on the remaining factors and even restricting coverage to integer bases. This establishes irredundancy of this list. The minimum cardinality among all other lists at these parameters is not asserted.

In particular r=16 gives 32 explicit factors covering every real base in [2^768,2^1024]. Hence their product is divisible by the product of all primes in the interval. The private witnesses are integer bases and need not themselves be prime.

**Coverage.** Avoiding every A_j forces M/b=k+θ with 0≤θ<1/B and 1≤k≤B^(r−1). For odd k, D_r gives fractional part 1/2+θ/2+(k+θ)/B^r strictly between θ and one. For even k choose i minimal with B^i≥2k. Then 1/(2B)<k/B^i≤1/2, so θ/2+(k+θ)/B^i is strictly between θ and one. These strict inequalities force the corresponding carry.

**Private integer bases.** For A_j use its own top: all smaller tops give zero and larger central factors have both sides divisible by the base. For D_r use Y, giving k=B^(r−1) and θ=0. For D_i with i<r use

    b_i=floor(M/(2B^(i−1)+3/(4B))).

These lie strictly between Y and X. Writing k=2B^(i−1), the reciprocal rounding adds at most 2(k+1)²/M<1/(16B), so 3/(4B)≤θ<13/(16B). No A_j pays. At D_j for j<i the k/B^j term is integral and θ(1/2+1/B^j)<θ. For j>i the offset is ≤2/B²<θ(1/2−1/B^j) since j≥2 and B≥8. At j=i the offset is 2/B, giving a carry. This establishes the claimed matrix. Higher powers would not change it since Y²>X.

### ONE-042 · Independent finite checks and a declared deletion control

Run bash run private_bases.py. SAMcalc 3.4.0 floor_div checks each incidence and all size restrictions for r=3 through 16. bases.txt records the dimensions. bases.json contains the full r=16 factors, witnesses and matrix. The native menu does not supply an all-real-base coverage verifier, so the universal assertion uses the argument above.

The first proposed private bases used 1/(2B) instead of 3/(4B). At r=3 the first two shifted rows also hit the next column. base_diagnostic.txt preserves the failing rows (diagnostic run with assertions disabled, the printed word identity there is only a label). The initial assertion stopped task generation, so two launcher attempts found no input file and nothing reached admission. The larger offset corrects both rows. All reported checks in bases.txt used active assertions.

The native test maps each row count to its share of a fixed 32 units. Duck 2.3.5 core 0.11.3 GEN5_ENTROPY at 192 bits returned **COMPLETED, CERTIFIED_ENTROPY** for ONE_PRIVATE_ALL, with 32 weights 1/32, entropy log 32, control_outcome absent. Removing D_16 leaves the Y row blank and total 31/32. ONE_PRIVATE_DROP returned **FAILED**, control_outcome **FAILED_AS_DECLARED**, with the expected reason “Probabilities must be exact nonnegative values summing to one”. This checks loss of normalized witness mass. The matrix itself is checked separately. For both keys the inputs are KEY.task.json and KEY.task.submitted.json and the return is KEY.json.

## ONE-043 · A carry cover realizing every nonempty response pattern

Treat each binomial as a yes/no sensor: does the input prime divide it? The same family can cover every input in a band and yet realize **every nonempty subset** of the sensors as an exact response. Thus coverage excludes just one possible record, the empty one.

Let r≥4, B=2^r, X=B^(4r), M=X/B, Y₀=M/B^r. Use the 2r binomials A_j,D_i in ONE-041, and enlarge the input band to **Y₀<b≤X**. Then:

1. Every real base in the band has at least one first-power carry.
2. For every nonzero binary word of length 2r there is a whole interval with exactly that response. Each interval contains an integer. 
3. For all sufficiently large r, every such word occurs for a prime, with at least c X/(B^(2r+2) log X) distinct primes per word for an absolute c>0. These responses are actual prime valuations, all zero or one.

The conclusions persist with X=B^(hr) for integer h≥4, keeping M=X/B and Y₀=M/B^r. In particular every sensor has a private prime for large r, so the cover on this band is irredundant. The additional small strip Y₀<b≤Y in comparison with ONE-041 is important: private integer witnesses there and prime witnesses here are different assertions.

### Reading and writing the word

Write y=M/b=k+θ with k a nonnegative integer, 0≤θ<1. Then 1/B≤y<B^r. The first r responses, on A_0,...,A_{r−1}, are the r digits of a=floor(Bθ) in binary, most significant first. If k is even then D_i pays exactly when

    θ/2 < w_i < 1−θ/2,       w_i={y/B^i}.

If k is odd the test instead is w_i<(1−θ)/2 or w_i>(1+θ)/2. This follows by asking whether {y/2+y/B^i}>θ, which is precisely the binomial carry. At equality the carry is zero.

If every A_j is silent then θ<1/B and k≥1. For even k use the first nonzero base-B digit from the right. At its index i, w_i lies between 1/B and 1−(1−θ)/B, strictly inside the paying interval. For odd k, the lowest digit is odd and hence differs from B/2 by at least one. This gives |w_1−1/2|≥(1−θ)/B>θ/2, as required.

Conversely prescribe a by the A responses. Write k=Σ_{i=1}^r d_i B^(i−1). Then w₀=θ and w_i=(d_i+w_{i−1})/B. The following table chooses every digit independently. Entries in the two right columns are d_i.

| Case | Range of Bθ−a | D_i silent | D_i pays |
|---|---|---|---|
| a<B/2 | (0.90,0.95) | 0 | 3B/8 |
| a≥B/2 | (0.05,0.10) | 5B/8−1 | B−1 |

In the lower half all digits are even and 0.90/B<θ<1/2. After the first step w_i≤7/16. Thus a zero digit gives w_i<θ/2 (at the first step use θ/B), while the other digit gives 3/8≤w_i≤7/16. In the upper half all digits are odd and the table is the reflected version under θ↦1−θ, w_i↦1−w_i. The odd test reverses the central and outer portions, giving exactly the prescribed bits. The excluded all-zero word is the only case in which this construction would place y below 1/B.

### Multiplicity and interval input

The interval in y has length 1/(20B). Its image in b has length at least M/(20 B^(2r+1)), greater than two even at r=4. For the prime count let V be the upper endpoint in b. Since the endpoints are comparable, the length is at least a constant times V²/X. Uniformly V≥X^(3/4−1/(4r)) and hence the length exceeds V^(3/5) for large r. Partition an interior portion into intervals of length comparable to V^(3/5). The prime asymptotic in [Guth and Maynard, Corollary 1.3](https://arxiv.org/pdf/2405.20552#page=2) gives at least a constant times the total length divided by log X primes, uniformly. Every b in the band satisfies b²>X. This establishes all three assertions.

### ONE-044 · Direct finite prime certificates

cube.py uses SAMcalc 3.4.0 floor_div, sieve_primes and GaussianInt.pow_mod on real integer operands. For each nonzero mask, the construction above specifies an open interval. The script searches its integers p≡1 modulo 2^e with 2^(2e)>p, rejecting multiples of small primes, and checks 3^((p−1)/2)≡−1 modulo p. This is sufficient: for every prime divisor d of the odd candidate p, the order of 3 modulo d divides p−1 and does not divide (p−1)/2. Hence 2^e divides d−1. A composite would have some prime divisor ≤√p, impossible. The certificate is deterministic. The small sieve is a search accelerator only. No operation for this complete mask-to-prime search appeared in the menu.

The TSV files have one row per nonempty response, with mask, prime and e. Bit j is A_j for 0≤j<r. Bit r+i−1 is D_i. Reproduce with bash run cube.py r h. ONE-048 lists the direct finite checks, independent of the asymptotic prime count.

## ONE-045 · Fixed radix and comparable sides

Any number n≥3 of binomial sensors can attain the entire nonempty response set while every side is ≥X/16. Let X=2^H, M=X/4. Use A₀,A₁ from ONE-041 and D_i with offset M/4^i for 1≤i≤n−2. Here H is large enough for integer sides. The band is X/4^(n−1)<b≤X. The no-zero argument in ONE-043 works with B=4: if θ<1/4, the first nonzero digit of an even k gives w_i between 1/4 and 13/16, and an odd k puts w₁ at distance at least 3/16 from the center. Here y=M/b=k+θ as before.

The following adaptive digit rule writes the shifts. In the lower half choose θ∈(.23,.24) or (.35,.36) as dictated by the first two bits, which specify floor(4θ). For the first digit use 0 for silence and 2 for a hit. The result w₁=(digit+θ)/4 is silent or central as required and has distance at most .4425 from the nearest integer. Subsequently, if w is below 1/2 use digits 0 and 1 for silence and a hit. Otherwise use 3 and 2. Silence places w′ within .4425/4 of an integer, below θ/2. Hits put w′ between .25 and .375 or between .625 and .75. The same distance invariant persists. For the upper two phase cells reflect θ to 1−θ, complement the requested D bits before applying the rule and replace each output digit d by 3−d. This makes k odd and therefore reverses the central test. The only excluded mask has k=0 and θ<1/4.

Every prescribed interval has length .01 in y, hence length comparable to V²/X in b with upper endpoint V≥X/4^(n−1). By ONE-032 this suffices for prime occurrence whenever H≥κn with fixed κ>118/19 and n sufficiently large: (1−.525)κ>2(2−.525). Finite tests use radix4.py and the ONE-044 certificate scheme. The initial reflected implementation omitted the bit complement. The very first mask failed the endpoint assertion (radix8_initial.tsv contains just the header). The corrected formula is the exclusive-or in box.

## ONE-046 · A binary readout of the entire nonempty cube

A narrower band suffices. Put X=2^H and M=X/2. Take n≥3 factors with these (top,side) pairs, in order:

    (X,M), (M,M/2), (M,M/2+M/2^i) for i=2,...,n−1.

Every side is at least X/8. Throughout **X/2^n < b ≤ X** they cover by first powers, and every nonzero n-bit vector occurs for a real base. For all sufficiently large n with H≥κn, κ>99/19 fixed, every nonzero vector occurs for a prime in this band. These are actual valuations because p²>X.

**Coverage.** Write M/b=k+θ as before. The first factor reads whether θ≥1/2. The second reads k mod 2. If neither pays, θ<1/2 and k is nonzero even since y≥1/2. Let i−1 be the index of the lowest set bit of k, indexing from zero. Then 2≤i≤n−1 and {y/2^i}=1/2+θ/2^i lies strictly between θ/2 and 1−θ/2, so factor i (zero-based) pays.

**Writing.** Choose θ just above or below 1/2 as dictated by bit zero: take its distance to 1/2 in (2^(−n−4),2^(−n−3)). Let k have n−1 binary digits b₀ through b_{n−2} starting at the least significant end. Set b₀ to the second desired bit. At θ=1/2 the central test for w_i={(k+θ)/2^i} is 1/4<w_i<3/4. This holds exactly when the first two fractional binary digits differ, namely b_{i−1}≠b_{i−2}. No endpoint ambiguity occurs because w_i is an odd multiple of 2^(−i−1). Its distance to either threshold is at least 2^(−n), larger than the combined change of value and threshold over the chosen interval. For odd k the readout is complemented. Consequently

    response_i = b_{i−1} XOR b_{i−2} XOR b₀       (2≤i≤n−1).

This triangular system determines all of k uniquely from the requested bits. It is the binary reflected Gray-code difference with one parity correction. The only excluded choice is the zero word, which would force k=0, θ<1/2. Therefore in the two thin θ windows all nonzero words are decoded directly. Every coordinate has a private input. In particular the cover remains irredundant on the prime band for the asserted sizes.

**Primes.** The image interval has length comparable to 2^(−n)V²/X with V its upper endpoint. The smallest V is at least X/2^n, so the ratio of this length to V^.525 grows exponentially if (1−.525)κ>3−.525. ONE-032 now gives a prime. For H=128 and n=16 the independent direct certificates below address the finite case.

## ONE-047 · The logarithmic scale range is asymptotically minimal

For any n splits with tops ≤X, on Y<b≤X each of the three floor terms changes at most its numerator divided by Y times. Summing gives at most 2nX/Y jumps. Values at jumps coincide with a neighboring piece by the common floor convention. Thus reading every nonempty word needs

    log₂(X/Y) ≥ log₂((2^n−2)/(2n)) = n−O(log n).

The range in ONE-046 has log₂ width exactly n. This count applies also to prime divisibility when Y²>X. It measures the scale range, without asserting optimality of the exponent κ needed to place primes in every cell.

## ONE-048 · Actual prime records for all 65,535 nonempty 16-bit words

Three different families passed complete finite checks at width 16. The tightest scale range uses X=2^128 with the Gray construction. Every word from mask 1 through 65535 has its own explicit prime in (2^112,2^128]. The corresponding prime divides exactly the requested binomials. No expansion of a factorial is required. Since the list also covers every real base in that range, the missing mask is exactly zero.

| Script, arguments | Table | Words checked |
|---|---|---:|
| cube.py 4 6 | cube4_6.tsv |255|
| cube.py 5 6 | cube5_6.tsv |1023|
| cube.py 6 6 | cube6_6.tsv |4095|
| cube.py 7 6 | cube7_6.tsv |16383|
| cube.py 8 4 | cube8_4.tsv |65535|
| radix4.py 8 80 | radix8_80.tsv |255|
| radix4.py 16 136 | radix16_136.tsv |65535|
| gray.py 8 80 | gray8_80.tsv |255|
| gray.py 16 128 | gray16_128.tsv |65535|

Use bash run followed by script and arguments. The last two families take n,H. For radix4 the bits in order from least significant are A₀,A₁ and then the shifted factors in increasing i. For Gray the order is the one in ONE-046. All three use the ONE-044 prime certificates. Logs are cube.log, cube8.log, radix.log and gray.log. The TSVs retain exact returns of the witness search. The independent check bash run replay_tables.py reconstructs the sides, uses modular addition of side residues for every carry and independent integer powering for the order certificate. replay_tables.txt records 218871 checked rows in nine tables with hashes. These are witness counts across tables. No count of distinct primes across different tables is intended.

## ONE-049 · Typical information stays bounded

Consider the binary construction ONE-046 with H≥κn as there and a uniformly sampled prime from its band. Although the support has 2^n−1 possible records, the Shannon entropy in bits converges to a **finite computable constant**. The limiting law uses x uniform on (0,1), y=1/(2x)=k+θ with density 1/(2y²) for y≥1/2, and the infinite sequence of the same tests. For every fixed prefix, convergence follows by PNT after removing x near zero, then shrinking the omitted interval. Control of the growing suffix is the additional step.

XOR every shifted bit i≥2 with the observed parity bit. Let E_i denote the event that the resulting bit is one. Set t=2^(i−1) and r=k mod (2t). The fractional argument is w=(r+θ)/(2t). Up to endpoints:

* For even k, E_i occurs below θ=min(r/(t−1),(2t−r)/(t+1)).
* For odd k, E_i occurs above θ=max((t−r)/(t+1),(r−t)/(t−1)).

This follows from the distinct even and odd tests in ONE-043. In words, the shifted sensor usually repeats the parity. For 1≤k≤t/2 the continuum probability contribution is exactly 1/(2tk) for even k and 1/(2t(k+1)) for odd k by integrating 1/(2y²) over the indicated subinterval. For k=0 the event is empty. The entire remaining tail costs at most 1/t. Thus

    Pr(E_i) ≤ (Harmonic(2^(i−2))+2)/2^i ≤ (i+1)/2^i.

In the prime experiment the same upper bound holds up to an absolute factor for all i<n. Each of the first intervals in p=X/(2y) has length comparable to X/(2^i k)≥X/2^(2i), so its log length is comparable to log X. Apply the elementary prime interval upper estimate of 118/ONE-100 BARRIER.md. Count the remaining tail by the ordinary bound for primes up to X/t. Normalizing by the number of primes in the band gives the assertion. Possible endpoint choices do not change this interval bound.

Consequently by the chain rule and binary entropy bound the suffix entropy after a fixed prefix is uniformly summable, proving entropy convergence. For the continuum the remaining entropy after n bits is at most

    Σ_{i≥n} (i+1)(i+2)/2^i = (n²+5n+8)/2^(n−1)

for n≥4. Here use h₂(p)≤p log₂(e/p), increasing on [0,1]. The bound also shows that the infinite record eventually repeats parity almost surely. For a chosen input law giving equal weight to the explicit distinct witnesses, the entropy instead equals log₂(2^n−1). The observed information is therefore sensitive to the input distribution even with exactly the same sensors.

## ONE-050 · Threshold correction

The initial integration incorrectly used the even threshold also after XOR on the odd branches. At n=8 and cutoff K=64 the direct floor partition found 183 masks while the faulty threshold routine reported 188. That assertion stopped task creation. The premature launcher attempt did not reach admission. The incorrect routines and estimates near 3.210 bits are in superseded/ and are withdrawn. The corrected odd threshold above matches all 183 masses to the stated rounding error. The underlying Gray encoder operates near θ=1/2 and its witnesses were checked by direct floors independently throughout.

## ONE-051 · The limiting information is between 3.15342554 and 3.15344288 bits

Run bash run fine_entropy.py 30 2097152. The endpoint certificate entropy30.txt records 58,966,351 constant cells and 6,688,503 positive-mass prefix words on the truncated region. The 30-bit prefix and two tail estimates enclose the infinite limiting entropy. The integer readouts floor(10^8 lower)=315342554 and ceil(10^8 upper)=315344288 fix the claimed outward endpoints. Earlier corrected enclosures from bash run gray_entropy.py 22 131072 and bash run gray_entropy.py 26 1048576 are in entropy22.txt and entropy26.txt. Python orchestrates the threshold partition, dictionary and integer enclosures. SAMcalc 3.4.0 native_log supplies the outward logs at 45 trits. The supplied native menu has no joint step-function entropy integration on this continuous input.

In detail, partition each unit k<K by all rational thresholds of ONE-049 and the first-bit jump at θ=1/2. Sorting is checked by integer cross-products. Record each cell mass as the difference of endpoint values of floor(2^96/(2y)), divided by 2^96. Sum by observed word, with parity XOR as above. Each cell's absolute error is <2^−96. The total retained mass equals 1−d exactly for d=1/(2K), as K is dyadic. For the entropy of the resulting subprobability vector use the leading 20 bits of each positive integer count to bracket its log by two integer logs plus an exact power-of-two multiple of log 2. The earlier runs use 17 bits. All logarithmic contributions are aggregated in integers, dividing at the end by bounds on log 2. Rounding the masses costs at most (n+100)·2·cells/2^96 bits: couple the two laws after adding a common missing symbol and bound the disagreement entropy by binary entropy plus probability times log alphabet size. The error bound on the disagreement is ≥2^−96 and tiny in the reported runs.

If S is the subprobability entropy, the full n-bit entropy lies between S−2d and S+d(n+log₂(1/d)). To see this, first include the tail label. Its tail contribution is between d log₂(1/d) and d(n+log₂(1/d)), and forgetting the label loses at most h₂(d). The code rounds the upper log further upward. Add the infinite suffix bound from ONE-049 only on the upper side.

**Independent check.** bash run independent.py 8 64 enumerates all 402 partition endpoints from the three raw floors of each split and compares with the threshold partition, using exact fractions. independent.txt records total discrepancy 1.09250·10^−27, within the cell allowance. The native calculation on the exact 183 masses plus one distinct tail symbol is ONE_GRAY8, Duck 2.3.5 core 0.11.3 GEN5_ENTROPY at 192 bits. It returned COMPLETED, CERTIFIED_ENTROPY, 2.108677958528952 nats rounded, control_outcome absent. See gray8.task.json, gray8.task.submitted.json and ONE_GRAY8.json. This is a finite entropy with an explicit missing symbol, separate from the limiting entropy.

## ONE-052 · Final numerical improvements

The periodic mixture at N=600 reduces the upper bound again. The entire list, exact correction and endpoint are in period600.json and period600.txt. Before correction the ratio at s=443/3 is 59999995541/60000000000, so the uncorrected interval would miss the target. The corrected cover gives τ₁≤0.6975551267. Use bash run period_task.py period600.json. The search output is periodic600.log. Native ONE_EXCESS_600, computed as in ONE-033 with 103 prime terms, returned COMPLETED, CERTIFIED_LOG_EVALUATION, control_outcome absent, excess 0.004407946136244729 rounded. See period600.task.json, period600.task.submitted.json, ONE_EXCESS_600.json and price_receipts.txt.

The separate signed lower certificate deep16800_2100.json gives at least 0.0130902522 by bash run fastprice.py deep16800_2100.json. The pair before normalization is approximately −0.013090252319819 and the ratio is below 1.000000001597. The 31 sparse search candidates and verification results are in deep.log, deep.txt, deep_more.txt and the matching deep*.json files. All pairs were checked for each reported bound. The positive cover surplus is below 0.004408, so the signed cost exceeds 2.96 times this upper bound.

## ONE-053 · Reproduction and remaining questions

From GEN7/Run_119/duck_run_20261230T005218Z/peers/ONE run `bash recheck.sh`. The retained log is recheck.txt. This uses the saved candidates directly, with no LP search needed. custody.py matches the eight submitted Duck payloads to their original returns and compares the nine witness-table hashes. The replay independently verifies every table entry, the private matrix, 20 million sieve values, the positive price and mixture, the signed grid and the limiting entropy bounds. The first local replay compared Python tuples to JSON arrays and stopped on type inequality after the nine tables. The corrected comparison serializes both in the JSON representation. The previous log is superseded/recheck_tuple.txt. No numerical operand changed.

Engine paths are relative to the project directory. The wrapper run selects samcalc3_4/samcalc_v3_4.py and the Python environment in the archived Python environment. Native returns came from its runs/duck/gen7_20261230T005218Z/native_returns directory. The local files retain inputs and outputs so the replay does not submit any new task. The proof steps, including the interval-wide coverage and asymptotic claims, are the derivations in this report. No Lean checks were made.

The prime coefficient between (38/59)log 2 and log 2 remains open in the full-depth regime. The all-base and shorter active ranges identify where the prime-spacing issue enters. The remaining unrestricted transfer question is the compact-price contribution from factors with escaping tops outside the two ranges in ONE-026. For information, the explicit Gray and radix rules and finite tables allow the typical observation law and selected input laws to be compared on the very same factors.

## ONE-054 · Larger direct entropy checks

The raw floor partition independently reproduces every mask at n=12, K=1024 (3015 words) and at n=22, K=131072 (426954 words). Run `bash run independent.py 12 1024` and `bash run independent.py 22 131072`. The latter checks 2,636,951 cells and returns total absolute probability discrepancy approximately 2.7958439406321794·10^−24 against the threshold integration. See independent12.txt and independent22.txt. Both were within rounding allowances.

The faster `bash run partition_check.py 22 131072` uses reduced integer endpoint pairs with exact ordering checks. It reads the raw floors at the right endpoints, using left continuity, and bounds cell mass error by rounding cumulative endpoints down at 140 binary places. Including this error gives discrepancy below 2.796·10^−24, with the same 426954 masks (partition22.txt). The first comparison uses exact rational midpoints and exact rational masses. Both tests check the branch logic and the same 22-coordinate integration. The final 30-coordinate bound uses the suffix and rounding estimates in ONE-049–051.

Evidence files in this peer directory are listed in EVIDENCE.sha256. Run `sha256sum -c EVIDENCE.sha256` before regenerating outputs. The fixed list excludes the report, working indices and run communication files.
