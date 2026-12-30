# TWO · Optimal observation with and without feedback

## Guide to the results

**When can many measurement settings beat one?** In the wrapped clock experiment the answer for fixed schedules is a single sharp switch, even with a cap on the number of axes (§§1–17). Pricing feedback by information instead changes the optimal design. With positive limiting amplitude, every budget strictly between zero and one bit favors an intermediate design over both extremes in the high-precision error exponent. Near zero the gain above flat is exponentially small in the reciprocal budget, with an exact exponent (I1–I7).

**How many messages recover a history when the encoder never sees which measurements were taken?** For the balanced Gaussian carry process the exact answers at seven, eight and nine readings are **255, 513 and 1023**. Signed binary walks inside the carry geometry give a construction, checked against all schedules. A repair after extending a faulty code gives an all-length upper ratio of 129/128 asymptotically. Under uniform inputs, adapting to the encoder’s own earlier bits beats every fixed table in the binary neighbor construction (C1–C15). The decoder and all verification programs are in TWO/carry.

**How to reproduce the main results.** Paths are relative to peer TWO. For the fixed clock switch run `bash replay.sh` and `bash run_switch.sh`. For the exact carry tables run `cd carry`, then `bash certificates.sh` and `python3 -B codec.py`. These verify the retained witnesses directly. Repeating the heuristic searches is optional. For the entropy comparison use the four commands at the end of C14. All mathematical implications for the clock assume the experiment of §1. The new mutual information budget is defined separately in I1. Native inputs and returns are identified in §7 and C13. The local RESULTS_INDEX.md maps TWO identifiers to sections and artifacts.

**Open questions.** The sharp growing-list crossover outside the condition of §13, the general exact blind alphabet past nine, the optimal adaptive stream entropy, and the exact number of axes needed at the optimal sub-bit quantile remain open. The finite offset criterion in C11 decides a restricted family and the support estimates in I7 give bounds.

## Clock experiment

**The optimal fixed instrument switches directly from one direction to equal spacing.** Give it K≥2 allowed axes. At positive limiting amplitude it should repeat a single setting below the switch, then use all K equally spaced axes equally often above it. At the switch those two designs tie and no intermediate design wins. With unlimited axes the second design is uniform. With vanishing limiting amplitude any flat information profile suffices on the high side, and the normalized switch lies between 0.32522396608713519 and 0.32522396608713568. See §§14–16 for the complete solution, including a reproducible enclosure.

**Feedback changes the answer.** If K instead counts possible complete schedules, K≥2, one message after a short pilot attains the entire interactive optimum at every positive transition scale. Select the nearest of K equally spaced sensitive directions, then keep measuring there. The exact TV is the integral in §11. Each additional binary feedback bit asymptotically quarters the remaining deficit. Below the transition, a short list gives one leading unit of fixed-schedule discrimination per message choice, before saturation along the Gaussian curve in §§12–13 under the stated scale conditions.

The mechanism for fixed schedules is a conditional expectation identity (§9). The information profile of the regular array is a conditional mean of the profile of **every** array with at most K axes. Thus the same regular instrument minimizes every convex loss. The wrapped discrimination function changes curvature, so a second comparison (§15) determines where single-direction concentration takes over. The transition scale here is that of 116S/S-THREE-007, where mρ_N²/N² tends to a positive constant. Axes refer to limiting response arguments modulo π. All optimality and uniqueness statements concern limiting designs.


## 1. Setting and statement
 
In the shared orientation clock of 116S/S-THREE-001, choose a uniform bin rotation J once per block. Each rate is fresh and uniform within bin j of mass [1+ρ_N cos(ψ+2πj/N)]/N, ψ=2πJ/N+θ₀. The two laws have θ₀=0 or π/N. Compare half labels at independent uniform phase V and V+kU+δ for rate U. The equality sign has conditional mean ρ_N Re(exp(iψ)A(k,δ)) with A the bin-phase weighted integral of 1−4||kU+δ|| given there. This is the meaning of a setting and of discrimination by total variation below.

Use the limiting fixed-schedule objective of 116S/S-THREE-007–009, Run_116S/duck_run_20261229T224543Z/peers/THREE/REPORT.md, sections with those IDs. In particular the transfer to the original sign experiment uses the packet and pilot arguments there. The deductions below concern the functional itself. Let a=4/π², ρ_N→r in [0,1], mρ_N²/N²→τ>0. Let F(V) be total variation between wrapped normals of variance 1/V centered at 0 and π on the 2π circle, F(0)=0. With uniform phase ψ and any probability ν on axes modulo π put

    f(t)=a² sin²(t)/(1−r²a² cos²(t)),   μ=E f(ψ),
    X(ψ)=∫ f(ψ+t) dν(t)/μ,   s=τμ,   Jν(s)=E F(sX).

Then E X=1. Call X≡1 flat. There is a unique b maximizing F' and a unique c>b satisfying cF'(c)=F(c). For each r there is a number B=B(r) strictly between b and c.

* For 0<s<B every maximum is nonflat. For s>B precisely the flat designs maximize. At B both types maximize.
* For s approaching B from below every maximizer stays a positive sup distance in X from 1.
* For r>0 flat means Haar probability on axes. Every nonflat maximizer at any positive s has finite support. For r=0 flat means zero second circular moment, and all objective values are attainable on two orthogonal axes.
* For each nonflat design the equation Jν(s)=F(s) has exactly one positive root. B is the largest such root.

## 2. Wrapped derivative and shape

The wrapped density decreases on (0,π). Here are details for the product identities used below. For 0<q<1 write D_k=∏_{n=1}^k(1−q^n). Then

    ∑_{j∈Z} q^{j(j−1)/2} z^j
      = D_∞ ∏_{n≥1}(1+z q^{n−1})(1+q^n/z).

Indeed replacing z by qz divides the product by z, fixing all Laurent coefficients from the constant. Selecting k distinct nonnegative exponents gives generating function q^{k(k−1)/2}/D_k by subtracting the staircase and summing successive gaps. Thus the constant is D_∞∑ q^{k²}/D_k²=1 by partitioning integer partitions by their largest upper-left square of side k, leaving two independent partitions with at most k rows after transposing one. All products and series converge locally uniformly off zero.

The wrapped density times 2π has Fourier series ∑ exp(−j²/(2V)) exp(ijt) by the Gaussian integral. Set q=exp(−1/V), z=√q exp(it) above. Each paired factor decreases with t on (0,π), giving the assertion. The density difference therefore has sign cos t. Integrating and differentiating on compact positive V intervals gives

    F(V)=(4/π)∑_{j≥1 odd} (−1)^((j−1)/2) exp(−j²/(2V))/j,
    F'(V)=(2/π)V^{-2} exp(−1/(2V)) ∏_{n≥1}(1−exp(−4n/V))³.

For the second equality differentiate the Laurent identity in z at −1 with q=exp(−4/V), pairing indices −k and k+1. In particular F is smooth and flat to all orders at zero. Its limit at infinity is one by concentration.

Write g=log F'. Then

    Vg'(V)=−2+1/(2V)−3∑_{n≥1} h(4n/V),    h(x)=x/(exp x−1).

Since h strictly decreases, the right side strictly decreases from positive infinity to negative values. Its sole zero b lies in (1/5,1/4), using h(20n)≤40n exp(−20n). Thus F is strictly convex then strictly concave. The function VF'−F starts at zero, rises then falls to −1 (use F'≤2/(πV²)), giving c. The tangent at c majorizes F everywhere since F(V)/V peaks there, with equality only at 0 and c.

## 3. Comparing scales

For any nonflat X divide Jν(s)−F(s) by sF'(s). The result is

    E ∫_1^X F'(st)/F'(s) dt.

It strictly decreases with s. Indeed the logarithmic derivative of the ratio with respect to log s is st g'(st)−s g'(s), negative for t>1 and positive for t<1 where integration reverses. For s≤bμ/a² convexity gives a strict advantage. At c the tangent bound gives strict loss because continuous nonconstant X takes intermediate values on sets of positive measure. This establishes the one-root assertion.

## 4. Why the change is discontinuous

At s=b choose X=1+d cos(2ψ) with d positive and small. This is attainable by a first harmonic density on axes since the first axial harmonic of f is nonzero (see §5). The quadratic term vanishes, odd moments vanish, and the fourth term is positive. Indeed F''''(b)=F'(b)g'''(b)>0. Expanding the logarithm of the product, with A=4nk,

    b⁴g'''(b)=3−4b−3∑_{n,k≥1} exp(−A/b)(A³/b²−6A²/b+6A)/k.

The bracket is positive and ≤25A³. The subtracted sum including 3 is at most 4800∑_{m≥1} m⁴ exp(−16m)<1 by grouping nk=m and using m⁴≤16^{m−1}, exp(16)>10⁶. Hence some root exceeds b.

Probability measures on the compact axis circle are weakly compact and the convolution maps weak convergence to uniform convergence by equicontinuity. Take a sequence of roots approaching their supremum B≤c. Its limiting design along a subsequence cannot be flat because near any s>b all X sufficiently close to 1 lose strictly by strict concavity unless flat. Thus the limit attains the root B, necessarily below c. The same concavity neighborhood gives uniform separation for winners just below B. The comparison in §3 yields the stated phases.

## 5. Finite directions

For r>0 put u=√(1−r²a²), p=(1−u)/(1+u). Geometric series give

    f(t)=r^{-2}[1−u(1+2∑_{n≥1}p^n cos(2nt))],    μ=a²/(1+u).

All nonconstant axial coefficients are nonzero, so uniqueness of Fourier coefficients gives the flat characterization. For r=0 the direct sine square gives X=1−Re(exp(2iψ)∫exp(2it)dν), attainable by splitting weights (1±d)/2 on orthogonal axes with d the moment modulus.

At a maximum, mixing in a point mass at t gives

    H(t)=E F'(sX) f(ψ+t) ≤ ∫H dν,

with equality throughout the support. For r>0 the Fourier decay makes H real analytic. Infinite support would force H constant, hence F'(sX) constant by the nonzero coefficients. The range of X is connected and F' is strictly unimodal, so X is flat. This concludes the finite-support assertion.

## 6. A uniform finite bound and two axes at weak positive signal

There is an absolute finite bound on the number of axes in **every** nonflat maximizing design simultaneously for 0<r≤1 and all s>0. For all sufficiently small positive r the bound is two. Here the bounds concern optimizing measures themselves, including at coexistence.

For s≤b/2, X≤2 gives strict convexity on the whole available range. Jensen applied inside the phase integral selects a single axis, uniquely up to rotation since distinct translates differ. For s≥c only flat designs win. Consider any sequence of nonflat optimizers in the remaining compact parameter strip and extract convergent subsequences in r,s,ν. A flat limit is impossible. For limiting s≤b the flat design loses by §4 and §3. Above b use the concavity neighborhood of §4. Continuity of the objective in all parameters gives optimality at the limit.

Use θ=2ψ and write W=F'(sX). The nonconstant part of H divided by −μ(1−p) is

    ∑_{n≥1} p^{n−1} Re(E[W exp(inθ)] exp(2int)).

If limiting r>0, this series converges along the sequence in every derivative to a nonconstant function analytic in a common strip by §5. The number of stationary points stays bounded. Indeed near each zero of order k of the limiting derivative the kth derivative of that derivative stays nonzero, allowing at most k zeros by Rolle, and away from those neighborhoods uniform convergence excludes zeros.

If r→0, rotate so limiting X=1+d cos θ, d>0. At least one of the first two Fourier coefficients of limiting W is nonzero. Otherwise W−E W is orthogonal to every quadratic in cos θ. As a function of cos θ it has one or two sign changes by strict unimodality, so multiplication by the polynomial with simple roots at those changes gives a strict one-sign integral, impossible. Divide the displayed series by the larger of the first two coefficient magnitudes (including the p weight). This divisor is at least a constant times p, making the tail from n=3 vanish in every derivative. Passing to a subsequence leaves a nonconstant trigonometric polynomial of degree at most two in 2t. Its derivative has at most four zeros counted with multiplicity on the axis circle by multiplying by exp(4it). Rolle as above bounds the eventual stationary count by four, hence the maximum count by two since successive maxima require intervening minima. Both conclusions follow by contradiction along any violating sequence.

## 7. Native evidence and replay

Duck 2.3.5 core 0.11.3, GEN5_LOG_KERNELS_V1, 128 bits. The root capabilities wrapper missed CURRENT_REVISION/capability_menu.py. Ran the installed the archived Python environment/CURRENT_REVISION/capability_menu.py --context Duck directly. No menu operation optimizes the wrapped-TV functional. Sections 1–6 are analytic. For §4, log.json → TWO_LOG_BOUND COMPLETED with exact 6 log 10. eval4.json → TWO_LOG_EVAL4 COMPLETED using the retained expression. Upper bound 293823414555331150052001931013792763711/21267647932558653966460912964485513216 <16. See log.return.json and eval4.return.json under returned.result.output, with filled inputs in matching .submitted.json files. Reproduce with ./native submit in order using fresh keys and updating references. Earlier eval.json, eval2.json, eval3.json were REJECTED at admission with KeyError on result, expression, output respectively. Correct path starts at the full return via returned.result.output.expression. No declared controls. Full JSON copied from native_returns because show --full clips long output.

## 8. Exact finite-axis variance and the price of a finite instrument

Above the transition continuous uniformity wins. How many axes does an instrument need to approach that value? Fix r>0. For K≥1 and any design on at most K axes,

    Var X ≥ v_K = (1−p)² p^{2K−2}/[2(1−p^{2K})].

Equal weights on K equally spaced axes attain equality. For each fixed s>B, if J_K is the best objective under this cap,

    F(s)−J_K(s) ~ −s² F''(s) v_K / 2       (K→∞).

Thus every extra axis asymptotically multiplies the best attainable deficit by p². The regular array achieves this sharp equivalent.

To see the exact variance floor, write ζ_j=exp(2it_j), weights w_j, distinct axes j=1,…,k with k≤K. In the space of analytic series with squared norm the sum of squared coefficient moduli take

    M(z)=∑ w_j/(1−pζ_j z),   B₀(z)=∏ (z−p conjugate(ζ_j))/(1−pζ_j z).

By geometric expansion M represents the weighted evaluation functional at the zeros of B₀. In particular M is orthogonal to B₀. The latter has norm one by unit boundary modulus and Parseval. Since M(0)=1, Cauchy–Schwarz against the constant 1 after removing its projection on B₀ yields

    1 ≤ ‖M‖²(1−|B₀(0)|²)=‖M‖²(1−p^{2k}).

By §5 and Parseval, Var X=(1−p)²(‖M‖²−1)/(2p²). For the regular array the moments vanish except at multiples of K where they have modulus one, attaining the floor.

Compactness gives maximizers for the cap (allow zero weights). The regular arrays converge weakly to Haar, hence the capped values approach F(s). Every limit of capped optimizers is therefore Haar by §5. Thus X→1 uniformly along both families. Taylor expansion with uniform remainder gives loss (−s²F''(s)/2+o(1))Var X for either family. The coefficient is strictly positive by §2 and squeezing yields the equivalent.

## 9. Stronger result — the regular instrument minimizes every convex loss

Continue to assume r>0 as in §8. The variance calculation has a stronger explanation. For **any** design on at most K axes and any continuous convex function Φ,

    E Φ(X_regular,K) ≤ E Φ(X).

For strictly convex Φ equality requires the regular array up to rotation. This gives **exact**, unique optimality for the wrapped objective for every sufficiently large K at each fixed s>B, improving the asymptotic comparison in §8. In fact the result also holds for any fixed K≥2 whenever s times the minimum regular X is at least c.

Use K factors in B₀ from §8, padding with arbitrary extra factors if needed. With Z uniform on the unit circle let Y=B₀(Z), β=B₀(0). Then

    E[M(Z) | Y]=(1−conjugate(β)Y)/(1−|β|²).

Indeed E Y^n=β^n by analytic averaging for n≥1. Also E[M Y^n]=β^n and E[M conjugate(Y)^n]=0 for n≥1 by analytic averaging and evaluation at the zeros respectively. The displayed right side has exactly these mixed moments and mean one, sufficient by density of trigonometric polynomials. The law of conjugate(β)Y depends only on |β|=p^K, again by its moments on a circle. For the regular array the conditional identity holds pointwise with M equal to its right side by geometric summation. Since X=1−(1−p)(Re M−1)/p in the uniform phase representation Z=exp(2iψ), conditional Jensen gives the comparison.

Equality for strict convexity forces equality of the real parts almost everywhere, hence equality of the analytic functions since their constants agree. Padding is impossible by the strict variance floor for fewer axes. Put D(z)=∏(1−ζ_j z) and q=p². Pointwise equality implies

    M(z/p)=[1−q^K D(z/q)/D(z)]/(1−q^K).

For |z|=1 away from poles Re M(z/p)=1/2 by real weights. Taking the conjugate on that circle and using unit ζ_j yields

    q^K D(z/q)+D(qz)=(1+q^K)D(z).

Every intermediate coefficient vanishes because q^{K−j}+q^j−1−q^K≠0 for 0<j<K. Therefore the axes are regular and partial fractions force equal weights.

For s>B the capped maximizing profiles and regular profiles lie eventually in a common interval on which F(sx) is strictly concave by §8. Apply conditional Jensen on that interval. For the separate sufficient condition use the global tangent majorant at each regular value V≥c. It dominates on [b,∞) by strict concavity, and on [0,b] by convexity and F(V)−VF'(V)≥0. Equality except at the contact point can only occur at zero for V=c, which cannot carry positive phase mass. The minimum regular X is 1−(1−p)p^{K−1}/(1−p^K) by summation.

## 10. The price of the last switch

Fix r>0. There is a final transition B_K for every sufficiently large K. Below it the regular K array loses, at it that array ties a separated nonflat design, and above it the regular array uniquely wins up to rotation. More precisely let C be the nonflat maximizers at B and set

    λ=min_{ν∈C} [F'(B)−E X F'(BX)].
    B_K−B ~ [−B² F''(B)/(2λ)] v_K.

The coefficient is finite and positive. Thus the final switch is delayed on exactly the variance scale. There is no intermediate succession of ever denser optimal instruments immediately below the switch. In a fixed neighborhood of B the only competitors needed are the regular array and designs with a bounded number of axes independent of K.

Here are the details. Use distance D=‖X−1‖∞. Choose δ>0 small so that D≤2δ implies strict concavity on the profile range for all scales near B. Nonflat coexistence designs have D>2δ. They form a compact set by §4. The derivative of the normalized comparison in §3 is strictly negative by differentiation under the integral (smoothness at zero), hence λ>0.

Let L(s)=max_{D≥δ} Jν(s), initially without cardinality bound. Maximizers as s→B cluster only in C by compactness. They therefore lie in the interior D>δ near B, so the first variation §5 still applies. Their supports are uniformly bounded by the analytic zero argument of §6, since any sequence approaching B has a subsequence converging to a member of C. Thus on a fixed neighborhood L is exactly attainable for all sufficiently large caps. On D≤δ conditional Jensen selects the regular K array uniquely for large K. Denote its value R_K.

All maximizers for L in a sufficiently small neighborhood have slope at any scale in that neighborhood less than F'(s)−λ/2 by continuity and compactness. Meanwhile R_K'→F' uniformly there. Comparing at two scales using a maximizer at the right endpoint shows L−R_K strictly decreases there for large K. At B it is positive and at any fixed nearby scale above B eventually negative. This gives the unique local crossing. For h↓0,

    L(B+h)=F(B)+(F'(B)−λ)h+o(h),

by testing a minimizer of λ for the lower bound and taking limits of right-hand optimizers for the upper, using uniform first-order Taylor remainders. At the crossing insert h=B_K−B and use the regular-array Taylor estimate from §8 uniformly near B. This yields the asserted equivalent.

To exclude earlier regular wins outside that neighborhood, for s≤b/2 use §6. On the remaining compact interval below B the continuous optimum exceeds F uniformly, and finitely many finite designs suffice to beat F by a common positive margin by weak approximation and a finite open cover. Regular values converge uniformly to F there. Above the neighborhood up to 2c use the same subsequence argument as §8 with varying s, followed by §9. For s≥2c use the global tangent criterion of §9 since the regular minimum tends to one.

## 11. Exact feedback law — one message suffices even against interactive feedback

In the original limiting experiment of §1, constrain the observer to at most K possible complete measurement schedules, K fixed. Settings may depend causally on all earlier outcomes, provided the resulting setting sequences belong to a predeclared list of size K. The receiver retains the full sign record. Independent randomization may be conditioned on with the same cap per seed. This models a fixed budget of feedback transcripts, including interactive branching and shared randomness. For K=1 the answer is the fixed optimum above. For every K≥2 the limiting optimum TV is exactly

    D_K = (2K/π) ∫_0^{π/(2K)} F(T q(sin² x)) dx,
    T=τa²,   h=r²a²,   q(y)=(1−y)/(1−hy).

A single message after a vanishing fraction of measurements attains the entire interactive value. It selects the nearest of K equally spaced sensitive directions. The feedback gap from unrestricted observation is

    F(T)−D_K = T(1−h)F'(T) π²/(12K²) + O_T(K^{-4}).

This expansion follows by Taylor at zero after taking the experiment limit for each K. In particular each additional binary feedback bit asymptotically quarters the remaining loss.

### 11a. Pathwise information and one Gaussian at the end

Use the packet decomposition of 116S/S-THREE-007, with packet length L fixed and local offsets u=2πj or 2πj+π for j=0,…,L−1. Supply packet index to the receiver, with final incomplete packet costing at most L/N. Let I_i be predictable phase information at the base ψ₀ from the actual chosen sign. Define

    A_N=∑ I_i/N²,   V_N=max over listed schedules of ∑ I_i/N².

V_N depends on the packet but is deterministic there, uniformly bounded, and A_N≤V_N on every path. Let Δ_N be the sum of sign scores divided by N. The local log likelihood against u=0 is

    uΔ_N − u² A_N/2 + o_P(1).

Indeed μ_i=ρ_N Re(exp(iψ)A_i) has derivatives bounded by O(ρ_N) and |μ_i| bounded away from one for large N by the span maximum of 116S/S-THREE-002,007. Taylor expansion of log(1+sign·μ_i) has total third remainder O_L(mρ_N/N³) by a crude bound, which could be too large when ρ_N vanishes. Instead expand log(1+sign·δμ_i/(1+sign·μ_i)) in the mean difference. Cubic cost is O_L(mρ_N³/N³), linear replacement by the phase tangent has centered error variance O_L(mρ_N²/N⁴), replacing the squared difference by the squared tangent costs O_L(mρ_N²/N³), and conditional centering of the quadratic costs variance O_L(mρ_N⁴/N⁴). All vanish.

Give the receiver a final independent-noise observation with conditional unit variance and conditional Gaussian mean u√(V_N−A_N). Under the base law denote it by Z. The enlarged log likelihood replaces Δ_N by Δ_N+Z√(V_N−A_N) and A_N by V_N. The enlarged score converges to N(0,V) along every subsequence V_N→V. Indeed

    E₀ exp(itΔ_N+t² A_N/2)=1+o(1)

by telescoping the predictable factors, whose conditional expectations differ from 1 by O_t(ρ_N³/N³+ρ_N⁴/N⁴) and whose partial products are bounded in modulus by exp(t² V_N/2). Integrating Z gives the stated characteristic function limit. The random deficit needs no convergence assumption. Likelihood ratios have uniformly bounded second moments by conditional iteration of 1+O_L(ρ_N²/N²) for the sign factors and the terminal bound exp(u² V_N). Hence the expectation of the absolute difference of the two equally weighted packet likelihood mixtures converges after division by two to their Gaussian TV. This holds also at V=0 with zero TV.

### 11b. From packets to a pointwise envelope

For V>0 the Gaussian observation is u plus N(0,1/V) noise. Its packet TV tends to F(V) as L grows. Reducing modulo 2π gives the lower bound. For the upper bound replace the unwrapped cell index by an independent uniform index in 0,…,L−1. The coupling cost for shift θ=0 or π is bounded by E min(1,|floor((noise+θ)/(2π))|/L), which tends to zero.

Extract a subsequence of the K empirical schedule measures on the compact complex response disk. Their limits have |A|≤a. Information sums converge uniformly as functions of base phase by continuity and uniform denominator bounds. Thus V_N tends uniformly to the maximum of the corresponding limiting information profiles. For fixed L, packet TV approximation for the enlargement is uniform over packets by the subsequence argument in §11a and continuity of finite Gaussian mixture TV in √V (use unit noise and means u√V). Riemann summation then L→∞ by bounded convergence bounds the original TV by the phase average of F of this maximum. Increasing each response modulus to a only increases information, so each profile is bounded by

    T ∫ q(sin²(ψ−t)) dν_j(t),

with t a sensitive direction (phase of zero mean), arbitrary for zero response.

### 11c. Why mixed schedules cannot improve the result

The function q is decreasing and concave. For a schedule whose second angular moment is d exp(2iα), Jensen bounds its normalized profile by q((1−d cos(2ψ−2α))/2). Above q(1/2) this is at most q(sin²(ψ−α)). Thus at any level q(sin² x) with 0<x<π/4, the phase fraction exceeding that level for the maximum of K profiles is at most min(1,2Kx/π). Equally spaced pure directions attain these fractions and already cover every lower level for K≥2 up to null sets. This stochastic domination gives the integral bound. Equality in the envelope requires every d=1 by considering arbitrarily high levels, and equal spacings by considering x increasing to π/(2K). This is a statement about the limiting angular measures after radial enlargement.

### 11d. Attainment

Use the common two-offset pilot of 116S/S-THREE-007 of length floor(m/√N), estimating phase with circular error O_P(N^{-3/4}). Choose the nearest sensitive direction, then repeat its span-one setting with response magnitude tending to a. This gives exactly K possible schedules. The selected phase derivative in magnitude is bounded below by a positive constant times ρ_N with probability tending to one because the nearest distance is at most π/4. From the pilot estimate add the main sample mean minus its predicted mean divided by the predicted phase derivative (divide the entire difference). Taylor bias times N is O_P(N·N^{-3/2}); the centered error times N tends conditionally to Gaussian with variance reciprocal to the selected limiting information by the bounded sign CLT. The information converges in probability to the nearest-axis profile evaluated at the true phase, since a tie gives equal information. Jointly the pilot phase and N times the refined phase modulo 2π converge to uniform coarse phase and conditional wrapped normal centered at 0 or π by Riemann summation. Testing the cosine sign distinguishes these laws with exactly the integrated TV by §2, attaining the upper bound.

## 12. Before the transition — feedback gain and saturation

Use the moderate regime of 116S/S-THREE-026–027 in the same source, writing R₀=aρ_N here to avoid collision with §1. Assume H=mR₀² satisfies H/N→∞ and H/N²→0. Write

    I=max_{t≥0} [Nt−(m/2)log(1+R₀² sinh² t)],    t=argmax,
    A=I(1−R₀²),    G(K,A)=(2K/π)∫_0^{π/(2K)} exp(−A x²) dx.

Thus t∼N/H→0, I∼Ht²/2→∞. Let D(m,K) be optimal TV with K possible complete schedules as in §11, now allowing growing K.

1. For K=o(min(√I,1/t)), D(m,K) ∼ (4/π) exp(−I) K/√(πA).
2. If t√I→0 (equivalently H/N^{3/2}→∞), then **for every sequence K≥1**

       D(m,K) ∼ (4/π) exp(−I) G(K,A).

Thus the gain initially counts messages one for one. Near K of order √I the leading coefficient follows a truncated Gaussian integral. Far above this scale it saturates at the unrestricted coefficient. The exponent uses the exact optimized I throughout.

### 12a. Sparse lists

For any list, split all terminal records by their realized schedule. On each part the record probabilities equal those in that fixed schedule, so summing absolute differences gives at most K times fixed TV. Use S-THREE-027 for the fixed equivalent, giving the first upper bound.

For the lower bounds use the contour identity and tilted estimation of S-THREE-026–027. We recall the needed details. Take R equal to the common attainable strength there for lower bounds and the maximal strength for upper bounds, both R/R₀=1+O(N^{-2}). One may use span-one responses of prescribed argument and independently attenuate signs to the minimum such strength. This does not increase the number of physical schedules. Use the corresponding tilt and exponent within calculations, changing I by o(1) and t by relative o(1) by those sections. Write b=R²sinh² t, E₀=√(1+b). Under phase x continue each sign probability W_s to x−it, let E be the sum of its two moduli, and use the sequential law Q_x with conditional probabilities |W_s|/E. Put

    L=∏ E/E₀,   Φ=∑ arg W_s−Nx.

For a terminal statistic U in [−1,1] the half-difference of means, with appropriate orientation, is

    2 exp(−I_R) ∫ E_Q[L U cos Φ] dx/(2π) + O(exp(−I_R−2Nt)).

This is the first odd frequency pair in the shifted contour identity. Higher pairs are bounded by the geometric series there. The remainder is negligible even on the single-schedule scale.

Use K equally spaced sensitive axes. Take a common two-quadrature pilot with length l=ceil(P/R²), K²≪P≪1/t² (here ≪ denotes little-oh). Under Q_x the divided quadrature means estimate the unit vector with error O_P(P^{-1/2}+t²), uniformly, by the formula for u in S-THREE-026. Route to the nearest axis and retain the oriented branch near zero or π. Repeat that sine setting. The pilot modulus is uniformly 1+o(1) since lb=o(1). Its phase sum is o_P(1) since individual means are O(b^{3/2}) and variances O(b), as in S-THREE-027.

For any selected angle with oriented residual y=O(1/√I), use the clipped inverse of the tilted sine mean to estimate y, reversing signs on the opposite branch. Use U equal to the sign of the cosine of the estimated main phase including the full −Nx term with the known angular offset. The phase error is o_P(1) uniformly here by the tilted inverse calculation in S-THREE-026. In that calculation changing pilot length only changes the missing derivative term by O(lR²t), which after multiplying by the estimation error O_P(1/√H) is o_P(1) since Pt²→0 and t√H→∞. Conditional on the pilot, independent main increments have total variance ∼mb and hence mean absolute cosine 2/π+o(1) by the Fourier estimate of S-THREE-027. The main modulus equals exp(−A y²)+o(1) uniformly here by the ellipse formula.

For sparse lists, on the disjoint neighborhoods of radius C/√I around the axes (mod π), routing and branch selection are correct with probability 1−o(1) uniformly. Outside, even a misrouted path has modulus bounded by the sum of K Gaussian tails exp(−cI dist(x,axis)²), by the same ellipse formula. Their integrated cost is O(K/√I) times a tail tending to zero as C→∞. Integrating gives assertion 1.

### 12b. Dense lists and the lower crossover

By subsequences it remains to treat K≥c₀√I for fixed c₀>0 under t√I→0. Use I≪P≪1/t². Even if the routed axis differs from the nearest, its distance differs by o_P(1/√I), uniformly. The previous main-phase calculation therefore gives the integral G(K,A) with additive o(1) in its coefficient, sufficient since G stays bounded below. No pilot resolution of the individual cell is needed.

### 12c. A compensated phase upper bound

At each x define predictable costs d_i=−2 log(E_i/E₀)≥0 and D=∑d_i. Let D_* be the minimum cost of the listed complete schedules there. We claim uniformly in x and the list that

    E_Q[L |cos Φ|] ≤ (2/π) exp(−D_*/2) + o(1).

For D_* exceeding any large fixed constant the trivial exponential bound suffices, so first keep D_* bounded. Write ξ_i=arg W_s and v_i=E_Q[ξ_i² | past]. Then |ξ_i|=O(√b), conditional mean O(b^{3/2}), and

    v_i=b−d_i+O(b²).

Indeed E_Q cos ξ_i=1/E_i, E_Q sin ξ_i=0 conditionally. Here mb²=O(It²)=o(1). Set U₀=mb−D_*, and add to Φ an independent standard Gaussian times √(D−D_*). Its conditional mean cosine is exp(−(D−D_*)/2) cos Φ. Absolute value and conditional Jensen bound the target by exp(−D_*/2) times the mean absolute cosine of the augmented phase.

For any fixed nonzero integer j, telescope the expectations of

    exp(ij(∑_{i≤l} ξ_i−Nx) − (j²/2)(U₀−∑_{i≤l}v_i))

from l=0 to m. Each conditional multiplier has expectation 1+O_j(b^{3/2}) by Taylor. The preceding modulus is bounded by C_j exp(−j²(m−l)b/2) for bounded D_* by the variance estimate. Summed error is O_j(√b). The initial term vanishes and the terminal expectation differs from the augmented characteristic function by o(1) since the remaining variance is D−D_*+o(1). Thus the augmented phase tends to uniform modulo 2π by trigonometric approximation. Sending the fixed cost cutoff to infinity gives the claim.

### 12d. Cost of the best leaf

For an upper bound increase all response amplitudes to R by the ellipse monotonicity of S-THREE-027. Its formula gives

    d_i ≥ b (1−R²−o(1)) sin²(x−α_i),

uniformly for sensitive directions α_i, using −log(1−z)≥z and E_i≥1. For each schedule the average sine square is (1−d cos(2x−2α))/2 as in §11c. The minimum over schedules is stochastically at least the squared sine distance to the regular K array for K≥2 by the same level-set argument. Consequently the integrated exp(−D_*/2) is at most G(K,A)+o(1) because mb∼2I and regular distances are O(1/√I). Together with §12c and the contour representation this finishes assertion 2.

## 13. Larger range by a feedback tree

The crossover formula of §12 holds under the weaker condition

    t² [1+log min(K,√I)]³ → 0.

This includes every fixed K in the entire moderate regime. Its upper bound (ratio limsup at most one) holds throughout that regime without this condition. The feedback tree below uses only K full schedules despite many rounds. We retain §12 as the simpler one-message construction, which needs its stated scale separation.

### 13a. Upper bound without accumulating variance error

For K=o(√I) use the schedule sum bound of §12a. Otherwise pass to K≥c₀√I. In the upper experiment enlarge responses to R by independent sign attenuation as in 116S/S-THREE-028. Condition on the independent coins and reveal the pre-attenuation signs. Each listed response maps to a full-strength response of the same angle (choose a fixed angle for zero). The number of possible full sequences cannot increase.

Write v₀=(arctan √b)², the phase second moment at alignment. Uniformly

    v₀−v_i = d_i (1+O(b)).

Indeed set z=√b, a₁=R cosh t sin y, where y is the residual angle. Then ξ_s=arctan(−s z cos y/(1+s a₁)). The functions v_i and d_i are analytic even functions of z near zero with bounded angular derivatives through order two uniformly for R cosh t<0.6 (hold R cosh t fixed). The expansion of §12c gives residual v₀−v_i−d_i=O(b²) also in two angular derivatives by Taylor on this compact parameter range. This residual is even about y=0 and π by sign interchange and vanishes there. Thus it is O(b² sin² y), while d_i≥const·b sin² y by §12d.

Use U₀=mv₀−D_* instead in the telescope. The same modulus bound holds with v₀ in place of b since v_i≤v₀. On D≤M for fixed M the terminal variance discrepancy is O(bM). On D>M both terminal exponential factors are bounded by exp(−j²(M/2−D_*)/2) for small b. Send M to infinity for bounded D_*, then remove the D_* cutoff as before. This establishes the upper bound.

### 13b. Balanced routing

It suffices first to treat K=O(√I). Put J=1+ceil(log₂ K). Choose C→∞ with J/√C→0 and t² CJ→0, possible by the hypothesis. Partition the axial circle into K equal cells centered at the desired settings. Organize adjacent cells in a binary tree splitting counts as evenly as possible. Root width is π. At the root use ceil(C/R²) signs in each quadrature for coarse phase including orientation. The Q_x estimate from §12a has error O_P(C^{-1/2}) with tails bounded by const/(C u²) at distance u>0 by Chebyshev and the O(t²) bias (t²√C→0). Use it to choose the first child. For K=1 use it only for orientation.

At every subsequent internal node of width w, repeat the sine setting centered on the node for ceil(C/(R²w²)) signs. Use the tilted inverse on the local branch to route left or right. The branch modulo 2π is determined by the initial estimate and node center, choosing the closer of its two lifts. Except for initial error ≥π/12 the correct lift is selected along a correct path since these widths are ≤2π/3. On |y|≤π/3 the tilted mean derivative is bounded below in magnitude by a constant times R, so the conditional chance of choosing the wrong child at distance u from the split is at most min(1,const·w²/(Cu²)). This follows directly by comparing the observed mean with its value at the split. Use a fixed physical setting at each node, reversing the interpretation of signs for the other lift. The schedule therefore depends only on the final leaf. Fill the remaining slots with its central sine setting. Every path spends O(CK²/R²)=o(m) pilot slots by geometric shrinkage (child width ≤2/3 parent). On a correct path the pilot log modulus loss is O(t²CJ)=o(1) by the ellipse bound at residual at most w/2, including the root at bounded width.

For dense lists K≥c₀√I the integrated probability of any routing error is O(J/√C)=o(1): at each level integrate the conditional bound over each true node, costing O(w/√C), and sum widths. Include the root seam as another boundary. For sparse lists K=o(√I) we need this error averaged on the equal neighborhoods of radius B₀/√I around all leaf centers, B₀ fixed. These lie in their central half-cells eventually. For a node containing n cells, the jth center from either side of the split stays at least const·jw/n from that boundary throughout its neighborhood. The averaged bound is at most

    (2/n)∑_{j=1}^n min(1,const·n²/(Cj²)) = O(1/√C).

This also handles the seam. Thus the relative integrated error on those neighborhoods tends to zero. Outside them the main modulus still has the tail bound of §12a regardless of routing.

### 13c. Keeping the pilot phase

The pilot phase can now be large. Include every observed branch argument in Φ evaluated at the final estimate X from the last batch, using the initial estimate for orientation. On the contributing region with correct routing, X−x=O_P(H^{-1/2}) under Q_x. We detail why estimating the **whole** phase costs o_P(1). For one setting at residual y write ξ_s(y)=arg W_s(y). The Q expectation of its angular derivative at the true angle is

    N/m + O(R² t sin² y).

At y=0 direct differentiation gives R² sinh t cosh t/(1+b)=N/m by tilt stationarity. The expectation is even about multiples of π and its first two angular derivatives are O(R²t) by smoothness, evenness in R and vanishing at t=0. Individual derivatives are O(Rt). Thus the sum minus its predictable means is O_P(√H t) by martingale variance, and the predictable discrepancy on correct paths is O(t(CJ+H/I)) using the width bounds and last residual O(1/√I). After division by √H both tend to zero. This argument bounds failure jointly with correct routing and never conditions the martingale estimate on future success.

The supremum of the absolute second derivative of the total phase is O_P(Ht+√H t). Indeed expand each ξ_s as −sR sinh t cos y plus a remainder O(R²t) in two derivatives. The summed leading sinusoid has two coefficients of that order in probability since the conditional sign means are O(R) and the centered coefficient sums have variance O(Ht²). Taylor gives the claimed phase accuracy. The independent last batch still makes absolute cosine average 2/π+o(1) conditional on a correct pilot history. Therefore §12a–b integration applies with the new routing error bounds.

Finally if K/√I→∞, use only floor(L√I) leaves for any fixed L≥1. The condition still holds. Send L→∞ to obtain coefficient one, matching G→1. Subsequences cover all sequences. This extension leaves open the sharp crossover for growing lists outside the displayed hypothesis. In particular the accumulated loss H^(−λ) of 116S/S-THREE-028 matters for the unrestricted regime when t² log H does not vanish.

## 14. Complete weak-signal solution and certified switch

For r=0 only a single axis wins below B, only flat profiles above B, and exactly those two classes tie at B. In particular **no intermediate imbalance** ever wins. In units s=τa²/2,

    0.32522396608713519 < B(0) < 0.32522396608713568.

This resolves the full maximizing curve left open in 116S/S-THREE-009.

### 14a. Locate the endpoint crossing

Use X=1+d cos θ, d∈[0,1], uniform θ, and u=1/(2s). Write J(d,s)=E F(sX). By §3 the endpoint crossing is unique. Its equation after dropping 4/π is

    ∑_{j positive odd} ε_j [erfc(j√(u/2))−exp(−j²u)]/j = 0,
    ε_j=(−1)^((j−1)/2).

Indeed the average of exp(−v/(1+cos θ)) is erfc(√(v/2)) by substituting tan(θ/2), differentiating in v and integrating back from infinity. At u=1.53 and 1.54 the left side is respectively between −0.000492 and −0.000491, and between 0.000171 and 0.000172. We show that at this crossing every interior choice loses.

### 14b. Derivative at the crossing

Let I_n(z) be the circular average of exp(z cos φ) cos(nφ), R(z)=I_1/I_0. Put A=1−d², a₀=u/A, z=d a₀, z_j=j²z, B_j=R(z_j)−d and W_j=exp(−j²a₀) I_0(z_j). For 0<d<1,

    ∂_d J=(4u/π) A^{-3/2} H(d),    H=∑ ε_j j W_j B_j.

This follows by termwise differentiation and the substitution cos θ=(cos φ−d)/(1−d cos φ) with Jacobian √A/(1−d cos φ). All differentiated series converge locally uniformly. Useful bounds for z>0 are

    1−1/z < z/(1+√(1+z²)) < R(z) < z/(2+z²/(4+z²/6)).

For the lower bound R'=1−R/z−R² by integration by parts. The middle lower function L satisfies 1−L²=2L/z and L'<L/z. It starts below R since R=z/2−z³/16+O(z⁵) and L=z/2−z³/8+O(z⁵), so cannot cross. For the upper use I_{n−1}−I_{n+1}=2n I_n/z by integration by parts, iterating three times and dropping the last positive ratio. Positivity follows by expanding exp(z exp(iφ)/2) and its conjugate factor. Also R(z)<z/2 and R increases by the tilted variance identity.

We have W_j/W_1≤exp(−(j²−1)u/(1+d))≤exp(−0.765(j²−1)). For j≥3 the lower L gives B_j>0 since j²u>2. For d≤0.62, the upper rational bound at u=1.54 gives R(z)/d<0.999 throughout (interval certificate below). The j=3 term is negative and the absolute contribution for j≥5 divided by W_1 d is bounded by

    ∑_{j≥5 odd} 2j³ exp(−0.765(j²−1)) < 0.00001,

using R(z_j)<z_j/2. Hence H<0 there.

At any zero with d≥0.62 differentiate H and use the Riccati equation for R. Dividing A H' by W_1 gives

    u(1+d²)−2
    + ∑_{j≥3 odd} ε_j j (W_j/W_1) [
        u(1+d²)−2 + (j²−1)u (1+d²−d(3+d²)B_j/A) ].

In detail, the derivative of W_j B_j divided by W_j equals
[j²u(1+d²)−2]/A − [z'/z+j²(d z'+a₀')] B_j.
Subtract the common B_j coefficient at j=1 using H=0. The inner parenthesis lies between zero and 0.4 since 1−d−1/z_j<B_j≤1−d, giving lower (1−d)²/(1+d) and upper that quantity plus (3+d²)/(j²u). The leading term exceeds 0.11 and is at most 1.08. The absolute tail is below 0.06 by summing j exp(−0.765(j²−1))[1.08+0.616(j²−1)] (first term below 0.041 and terms from 5 bounded by twice the first such term by ratios). Thus every zero crosses upwards. The equal endpoint values imply exactly one interior stationary point, a minimum, proving the strict comparison at the crossing.

### 14c. Transfer to every scale

For d₂>d₁, [J(d₂,s)−J(d₁,s)]/(sF'(s)) strictly decreases in s. In §3 couple the two profiles by the same cosine. The integration interval is on one side of 1, with orientation given by that side, so the same strict derivative comparison applies. Compare to d₂=1 below the switch and d₁=0 above it.

### 14d. Replay

No installed native wrapped-TV optimizer or complementary-error-function operation is needed. Run

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=../../../../../samcalc3_4 python3 weak.py > weak.log

from TWO. SAMcalc 3.4.0 samcalc_v3_4.py SHA256 e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52. The script orchestrates native_pi, native_exp and TernaryBall at 240 trits. For j≤7 it encloses the integrated exponential series for erf by consecutive partial sums ending at n=189 and 190, alternating with decreasing tail there. For j≥9 use erfc(x)≤exp(−x²) by shifting the Gaussian integral and bound the geometric tail by 4 exp(−81u/2). All 42 bisection signs exclude zero. The final s enclosure is [0.3252239660871351947,0.3252239660871356758]. An independent exact rational check bounds the continued fraction divided by d on 385 intervals of width 0.001 in d² through 0.385 by separately bounding positive numerator and denominator factors. A preliminary floating-point comparison of only the first harmonic (erfc minus exponential) suggested the bracket 1.53–1.54 with differences about −0.000423 and 0.000237. The full series above replaces it.

## 15. Complete fixed-design solution at every signal strength

**For every r∈[0,1], the entire optimization reduces to comparing two explicit values.** Write P for a single-axis profile and let s=τμ. Then

    max Jν(s) = max{ F(s), E F(sP) }.
    P(θ)=1+(1−p)(cos θ+p)/(1+2p cos θ+p²),  θ uniform.

Only a single axis up to rotation wins below B(r), precisely the flat profiles above it, and exactly those two classes at equality. The switch is the unique positive solution E F(BP)=F(B), with 1.50<1/(2B)<1.54. This sharpens §§5–6 and answers TWO-008. The two proofs overlap at r=0, providing distinct checks. In §10 the minimum defining λ now reduces to the single-axis slope.

### 15a. Every mixture crosses the pure law only once

Use θ twice the phase and rotate axes to place the maximum at θ=0. Then P=(a²/μ) q(sin²(θ/2)) with q,h as in §11. Every X is a probability mixture of translates of P. In units y=μP/a² the absolute angular speed is

    v(y)=(1−hy)√(y(1−y))/√(1−h).

Indeed z=sin²(θ/2)=(1−y)/(1−hy) and |dz/dθ|=√(z(1−z)). Substitution into |dy/dz|=(1−hy)²/(1−h) yields the displayed speed. This corrects an earlier denominator 1−h in place of √(1−h). The change is a positive constant for each fixed h.

It is concave: after multiplying its second derivative by 4√(1−h)[y(1−y)]^{3/2} the result is −(1−hy)−4h(1−2y)y(1−y)<0 since h<0.17. Thus the similarly scaled X obeys |y'|≤v(y) by Jensen. On any interval inside its range it spends at least the time spent there by P: travel from the minimum to maximum and back costs at least twice the integral of 1/v on that interval by the chain rule. Hence on its range its CDF minus the pure CDF is nondecreasing, negative on the lower outside portion and positive on the upper. This also holds for constant X as a jump. Any nonsingle mixture has strictly interior extrema because translates have unique extrema.

Consequently for any nonsingle design, E F(sP)−E F(sX) divided by sF'(s x₀) strictly decreases with s, where x₀ is any CDF crossing. Integrate F'(sx)/F'(s x₀) against the CDF difference in x as in §3. Thus a loss to pure at u=1/(2s)=1.50 persists for u≥1.50. A loss to flat at u=1.54 persists for u≤1.54 by §3. It suffices to place the pure-flat tie inside these endpoints and show every other nonflat design loses to one of these two at its corresponding endpoint.

### 15b. Quantities for the certificate

Put G(x)=πF(x/(2u))/4=∑ ε_j exp(−j²u/x)/j, G(0)=0. Derivatives below are in x. Use 0≤p≤0.046 from §5 and 0≤x≤2. On this range at either endpoint u,

    |G'|≤0.37,    |G''|≤1.2.

Indeed with v=j²u/x the absolute derivative contributions are v² exp(−v)/(j³u) and v³|v−2| exp(−v)/(j⁵u²). For the first derivative use maximum at 2 for j=1 and v≥6.75 for j≥3 (v² exp(−v)≤0.054 there). For the second the extrema are 3±√3 with maximum below 2.56. Sum the odd tails by first term and integral. Let A_n(Y)=E[G'(Y) cos(nθ)]. The enclosed estimates used below are

* E G(P)−G(1)<0 at 1.50 and >0 at 1.54.
* At 1.50, A₁(P)>0.0345, A₂(P)<0 and A₃(P)>0.
* At 1.54, G(0.5)−G(1)+G'(1)/2<0 and, for Y=1+D cos θ, 0.45≤D≤0.87,

      E G(Y)−G(1)+0.046|A₂(Y)|+0.046²|A₃(Y)| < −0.0013.

Section 15e supplies the finite computation and uniform error bounds.

### 15c. Small and intermediate first moments

Rotate so that m_n=∫exp(int)dν(t) in doubled angles has m₁=d≥0. Put D=(1−p)d. Then

    X=1+(1−p)∑_{n≥1}(−p)^{n−1} Re(m_n exp(inθ))=Y+Z,
    |Z|≤p,    E Z²≤p²/[2(1−p²)].

Use u=1.54. If D≤0.45 then X≥0.504. The tangent at 1 strictly dominates G on [0.5,2] except at 1, by the endpoint check and the single change of convexity at 2ub<1. This gives strict loss for nonflat X. For 0.45≤D≤0.87 expand at Y. Sine terms integrate to zero and |m_n|≤1. By §15b the advantage over flat is at most

    −0.0013 + 0.37 p³/(1−p) + 0.3 p²/(1−p²) < 0.

### 15d. Near a single direction

For d≥0.87 take u=1.50 and expand at P. Set l=(1−p)(1−d). The identity |1−m_n|≤n²(1−d) follows by expanding z^n−1−n(z−1) on the unit circle as (z−1)² times a sum with coefficient total n(n−1)/2, then taking expectations. Thus

    |X−P| ≤ l (|cos θ|+0.21)

since ∑_{n≥2} n²p^{n−1}<0.21. In the linear term the n=2 and 3 terms are nonpositive by §15b. The remaining tail costs at most 0.37 l ∑_{n≥4} n²p^{n−1}<0.0007 l. On cos θ≥0 both X and P exceed 0.95, so G is concave there. On the other half use the global second derivative bound. Hence

    E[G(X)−G(P)] ≤ (−0.0345+0.0007) l
        + 0.6 l² (1/4+0.42/π+0.21²/2) < 0

for 0<l≤0.13. Since D≤d the cases cover every nonsingle design. This completes the argument given the numerical enclosures.

### 15e. Reproducible enclosure details

Run `bash replay.sh` from TWO. The second script all_axes.py uses the same SAMcalc version and source hash as §14d, at 80 trits. It builds certified exponential and cosine tables then performs the quadrature sums and inequalities by integer arithmetic. all_axes.log contains decimal summaries of rational comparisons. The installed menu has no operation for this wrapped profile integral. Preliminary NumPy checks in explore.py and check_low.py guided interval choices only. Both scripts use the second definition of X (the first unused expression is superseded). The certified script uses the formula of §15.

Here are explicit allowances for moving from the script's inequalities to §15b.

1. Nodes. Store midpoints' cosines and function samples as integers divided by 10¹⁰ with enclosure radius 2·10⁻¹⁰ checked at conversion. Use j=1,3,5,7; the remaining terms and first derivatives cost below 10⁻¹⁸ by v≥0.75j². At x<0.04 replace both by zero (errors below 10⁻¹² by v>37.5). Grid spacing 1/2000 in x gives linear interpolation error ≤1.2/(8·2000²) for G and nearest-node error ≤1.2/4000 for G'. The formulas for P,Y from the rounded cosine and integer division incur x error below 10⁻⁸ since |∂P/∂cos θ|<2. The double and triple cosine polynomials have error below 10⁻⁸ too. Total nodal allowances 10⁻⁷ for G and 0.00031 for each derivative integrand suffice.
2. Average on [0,π] at 4096 midpoints. Both profiles have first and second angular derivatives bounded by 1.1 and 1.3 respectively from the geometric series. Thus G composed with either has second derivative bounded by 2 and average midpoint error ≤2π²/(24·4096²). Derivative integrands through harmonic three have Lipschitz constant ≤1.2·1.1+3·0.37, giving average error below 0.00047 by multiplying by π/(4·4096).
3. Endpoint arrays use p=j/2000 for 0≤j≤92. Absolute first and second p derivatives of P are bounded by 3 and 6 by differentiating (1−p) times the geometric series. Hence the second derivative of its G average is below 14 in modulus and linear interpolation costs at most 14/(8·2000²). Each A_n costs at most 1.2·3/4000 at nearest p. The script checks endpoint differences <−0.001 and >0.00016 respectively and at 1.50 the bounds A₁>0.0365, A₂<−0.06 and A₃>0.018 on the grid. These margins cover all stated allowances.
4. For Y use D=j/500, 225≤j≤435. Linear interpolation of the G average costs ≤1.2/(8·500²), and of A_n at most 1.2/500 by Lipschitz continuity. Absolute values of interpolants are bounded by interpolation of absolute values. The grid upper bound −0.0015 therefore gives the claimed −0.0013 including all errors. At 0.5 the computed tangent difference is below −0.0025, safely within the stated nodal allowances.

## 16. Exact solution for every finite axis cap

For each K≥2 and r>0 **only two instruments ever win** among fixed schedules using at most K axes. Use one axis up to the unique switch B_K and equal weights on K equally spaced axes above it. At the switch precisely these classes tie. This replaces the eventual restrictions of §§9–10. For r=0 the answer is §14 since two axes can realize every imbalance. At r>0 the switches satisfy B₂>B₃>…>B and §10 gives their exact leading shift.

Write R for the regular K profile in this section. Equivalently in law, with z=p^K and θ uniform,

    R=1−(1−p)p^{K−1}(cos θ−z)/(1−2z cos θ+z²).

Hence |R−1|≤0.046, Var R≤0.00106 by §8. At u=1.50 the pure loss to flat in G units exceeds 0.00099 by §15e, while the regular loss is at most 0.6 Var R<0.00064. At 1.54 pure beats flat and regular loses to flat by concavity. By §15a there is exactly one crossing between regular and pure, inside this bracket.

For u≥1.54 pure wins by §15. For u≤0.95 the tangent criterion §9 applies since c<1/2 and min R≥0.954. Indeed at s=1/2 the sign of F(s)−sF'(s) is positive by the alternating series ∑ ε_j(1/j−j) exp(−j²) starting effectively at j=3. For the intervening interval normalize losses by G'(1).

* The regular loss is below 0.00085 in normalized units. On [0.954,1.046] the ratio |G''(x)|/G'(1) is below 1.6. To check, put v=u/x∈[0.908,1.615] (lower endpoint rounded down). Bound by

      exp(u−v) x^{-3} [ |v−2| + ∑_{j≥3 odd} j |j²v−2| exp(−(j²−1)v) ]
          / [1−∑_{j≥3 odd} j exp(−(j²−1)u)].

  The leading factor is below 1.24, the tail in brackets below 0.034 and denominator above 0.997. Apply Taylor and the variance bound.
* For D between 0.45 and 0.87 the loss at u=1.54 is above 0.0006 before normalization by §15c. Dividing by G'(1)≤0.37 gives more than 0.0016. The normalized loss can only grow as u decreases by §3. For d≥0.87 use §15d when u≥1.50 to compare directly with pure. For u≤1.50 use the pure loss bound at 1.50 and the same normalized comparison to flat.
* For D≤0.45 we have X≥0.5. At u=1.54 the tangent at x₀=0.954 dominates G on [0.5,2]. The left endpoint difference G(0.5)−G(x₀)+0.454G'(x₀) is below −0.00016 before rounding allowance by the last check in all_axes.py and all_axes.log. Both nodes are exact table locations with individual errors below 10⁻⁸ by §15e (no interpolation). The rest follows from single inflection. For smaller u this tangent domination persists: subtract the tangent and divide by G'(x₀), then integrate G'(x)/G'(x₀)−1 from x₀ as in §3. The result decreases as u decreases. Every tangent at a regular value ≥x₀ also dominates by strict concavity above x₀. Conditional expectation in §9 therefore selects the regular array uniquely.

The intervals cover all possibilities and equality cases. At B_K the regular K array is beaten at cap K+1 by the regular K+1 array: condition on the padded Blaschke product and use strict concavity in their common near-flat interval with §9 uniqueness. Thus B_{K+1}<B_K. Strict B_K>B follows from the equality classes of §15.

For direct evaluation of the pure side there is an additional simplification. Write w=√(1−r²a²). Then 1/P=(1+w² tan²(θ/2))/(1+w), so

    E exp(−v/P)=exp(−v(1−w)) erfc(w√(v/(1+w))).

This follows from the same integral as §14a and works at every positive v. Substitution of v=j²u gives a rapidly convergent single series for the pure profile.

## 17. Which way does stronger signal move the switch?

The normalized switch B_K increases strictly with r, yet the switch in the experiment's own scale τ decreases strictly with r. This holds for every K≥2 and the unlimited case. Here B_∞=B, w=√(1−r²a²), u=1/(2B_K) and τ_K=(1+w)/(2a²u).

Write D(u,w)=E G(P)−E G(R), with G from §15, and R=1 for unlimited axes. On the whole rectangle 0.914≤w≤1, 1.50≤u≤1.54 one has

    −0.025 < ∂_w D < −0.003,    0.041 < ∂_u D < 0.091.

Consequently 0<du/dw<0.61<u/(1+w), giving the two opposite monotonicities by implicit differentiation. The endpoint r=0 is included by continuity.

### 17a. Uniform derivative enclosure

First take R=1. Use the pure transform H(v,w) in §16, v=j²u, A=exp(−v/(1+w)) √(v/(π(1+w))). Before the ε_j/j factor the two derivatives of H−exp(−v) are

    vH−A(2+w)/(1+w),
    [(w−1)vH−wA+v exp(−v)]/u.

The grid in switches.py uses steps 0.001 in both variables with j=1,3,5. Omitted derivative tails are below 10⁻¹² since H≤exp(−v/(1+w)) and v≥73.5 there (bound either unweighted expression by 4v exp(−v/2) and sum after dividing by j). The script checks −0.0156 to −0.0124 and 0.0615 to 0.070 respectively.

For interpolation |P_w|≤1.65 and |P_ww|≤3.55 by the p derivative bounds of §15e and |p_w|≤0.55, |p_ww|≤0.58. Thus |D_ww|≤4.6, |D_uw|≤3.05, |D_uu|≤4.27 in the unlimited case, using §15b and G_u=−xG'(x)/u, G_uu=(x²G''+2xG')/u². Nearest grid errors are below 0.00383 and 0.00367.

For finite K, ‖R−1‖₂≤0.0326 and ‖R_w‖₂≤0.42. For the latter the n-th cosine amplitude of R−1 in §16 is −(1−p)p^{nK−1}. After differentiation the sum of absolute amplitudes is bounded by 0.55∑_{n≥1}[(2n−1)p^{2n−2}+p^{2n−1}]<0.59 by K≥2. Apply Parseval. On [0.954,1.046] the §15b formula gives |G''|≤0.32 since 1.43≤u/x≤1.615. The w derivative correction is bounded by 0.32·0.0326·0.42 by centering G' and Cauchy–Schwarz. The u derivative correction is bounded by (0.37+1.046·0.32)·0.0326/1.5 using the Lipschitz bound for G_u. Combining gives the displayed inequalities.

### 17b. Numerical consequences and replay

Run `bash run_switch.sh` from TWO with the §14d SAMcalc build. switches.py uses 144 trits. derivative.log checks 3567 pairs of grid nodes. switches.log rows give 4r, cap (0 for unlimited), lower and upper s, then lower and upper τ. Selected rounded switches follow.

| r | K | s | τ |
|---|---|---|---|
| 0 | unlimited | 0.3252239660871354 | 3.959971364877637 |
| 1/4 | unlimited | 0.3254489025830458 | 3.952513707301815 |
| 1/2 | unlimited | 0.3261355109417598 | 3.929876187840247 |
| 3/4 | unlimited | 0.3273214307042365 | 3.891220501842277 |
| 1 | unlimited | 0.3290778601579559 | 3.834982009644603 |
| 1 | 2 | 0.3293276959490939 | 3.837893526584453 |
| 1 | 3 | 0.3290783616574924 | 3.834987853980955 |
| 1 | 4 | 0.3290778611657456 | 3.834982021389105 |

At full amplitude the third axis cuts the excess switch scale from about 0.00291 to 0.00000584. At r=0 the more precise interval here refines §14.

The pure-side erfc integral is evaluated by the alternating expansion through indices 179 and 180 with decreasing tails there. For roots the omitted j≥9 pure terms contribute below 10⁻²⁵ since v/(1+w)≥60.75. Regular terms j≥7 contribute below 10⁻²⁸ since u/R≥1.43. For regular K use the 64-node periodic trapezoidal rule: on |Im θ|≤1 the rational expression in §16 satisfies |R−1|<0.08 using |cos θ|≤cosh 1. Thus Re(1/R)>0 and the retained sum has modulus below 2. Shifting the Fourier integral to either boundary bounds the alias error by 4/(exp(64)−1)<10⁻²⁶. The flat value is evaluated directly. Each of 56 bisection steps checks separation above 10⁻²³ from zero including interval arithmetic before allowing those truncations. Decimal bounds are outward. Close switches can occupy overlapping rounded intervals at high K. Their strict order follows from §16.

# Schedule-blind carry observation

## C1. Seven readings now need exactly 255 messages

The encoder sees the seven input pairs but never learns which component of the observation the decoder kept. Eight bits suffice even if the observer chooses its next sensor using the readings. The previous interval was 255 to 259 messages (116S/S-THREE-033,046–047). The construction here attains **255**. The core discovery is a pair of independent signed binary walks inside the ternary carry process. They solve the densest simultaneous constraints in one step. The rest admits a finite extension verified against every schedule.

Sources below are relative to Run_116S/duck_run_20261229T224543Z/peers. Use ONE/REPORT.md §§S-ONE-004,035 and THREE/REPORT.md §§S-THREE-033,046–047. The model is zero starting carry c and balanced trits x,y. Set z=c+(3−4i)(x+iy)/5. Write X+iY for its balanced residues modulo three and replace c by (z−X−iY)/3. The two sensor choices keep (x,Y) and (y,X). For each n let B(n) count the least messages needed to recover the complete input for every schedule and every input. A fixed schedule lower bound applies directly. Checking all fixed schedules also covers adaptive choices, because any observed transcript determines the particular sequence of sensors used.

## C2. Two independent walks

Let C=(3−i)c=a+ib. Multiplication gives

    3C' = C + (1−3i)(x+iy) − (3−i)(X+iY).

Thus Y=bal(a+x), X=−bal(b+y). With h=(a+x−Y)/3, k=(b+y+X)/3,

    a'=h+y−X,    b'=k−x−Y.

On the subset with h=k=0 throughout, C has even coordinates in {−2,0,2}. Each input updates just one coordinate, crossing from a to b' or b to a'. The maps are b'=−a−2x and a'=b+2y. From coordinate zero all three successors are possible, and from ±2 only zero, each by a unique input. Follow the two strands across alternating coordinates and divide by two. The result is an independent pair of signed strings in {−1,0,1} with no adjacent nonzero symbols. The number of strings of length l is

    M_l=M_{l−1}+2M_{l−2}=(2^{l+2}−(−1)^l)/3,    M₀=1, M₁=3.

One sensor reveals an entire edge of one strand (the old coordinate is recovered from the corresponding input and output, then the new one is determined). Holding the other strand arbitrary with this revealed strand fixed gives M_l different prefixes of length l with an identical alternating record. At the last observation follow the same revealed strand once more, using a fixed input on that strand. The hidden input has three choices, so B(l+1)≥3M_l. For l=6 this is 255. Revealing the all-zero strand gives the alternating lower fiber in the parent runs.

## C3. A simultaneous coloring of the square

For strings U,V as above form the color

    ∑_{j=1}^l 2^{j−1}(U_j+V_j) mod M_l.

Individual string ranks run bijectively from −(M_l−1)/2 to (M_l−1)/2. For example separate strings by their last digit. The middle interval is the length l−1 interval. The two others are the length l−2 interval shifted by ±2^{l−1}, adjacent since M_{l−1}+M_{l−2}=2^l. Thus this is a Latin square.

For any pair of confusable histories in the square, each step has a common sensor reading. Differences between U and its competitor and differences between V and its competitor can occur neither at the same index nor at adjacent indices across strands, since each step exposes both endpoints of one strand edge. Construct two single strings by copying U and its competitor at indices where they differ, V and its competitor where they differ, and zero in both elsewhere. Both obey nonadjacency. Their rank difference is exactly the difference of colors before reduction, so equality of colors forces identical prefixes. This works for every length. The next observation is unnecessary for separation within this square.

## C4. Extension and independent verification at length six

The full graph on six-pair prefixes has an edge for distinct prefixes if each step permits at least one common reading and at the end a seventh common reading remains possible. Use digit 3(x+1)+y+1 in arrival order, first most significant. The supplied carry transition table is copied from THREE/blind/transition.txt. State coordinates are from ONE/blind.txt. The installed menu has no coloring operation with these constraints. The computation is an integer combinatorial construction with an independent direct integer verifier.

In TWO/carry run

    python3 rank.py 6
    python3 build.py
    g++ -O3 -march=native lattice.cpp -o lat
    ./lat 6 85 234 2000000 lat85 0 2>lat85.log
    python3 pack.py
    g++ -O3 cert.cpp -o cert
    ./cert code255 255

The seed lattice6 has 7225 entries. The search adapts the inspected THREE/blind/f86.cpp, via start.cpp and build.py. It uses inversion i↔531440−i with color c↔−c modulo 85. The center takes zero. The 265720 representative vertices have 25255380 edge orbits between distinct noncentral orbits. Restrictions involving the center or a vertex's own inverse are enforced by excluding zero there. Freeze the Latin square, order the rest by degree plus four times initial saturation, greedily minimize conflict count with randomized ties, then apply tabu updates to unseeded conflicting vertices. No vertex initially had all colors blocked by the square. lat85.log starts at 407 conflicting edge orbits after greedy completion and reaches zero after 44130 updates. The artifact suffices even if another compiler orders ties differently.

The final message is 3 times the prefix color plus (x+y) mod 3 of the last pair. pack.py expands to the three possible labels in code255. The independently implemented verifier THREE/blind/cert.cpp, copied unchanged, recomputes all 531441 prefixes by propagating integer coordinates of 5c. It groups by each of 64 six-reading schedules and transcript, and rejects any repeated label with overlapping possible seventh readings under either sensor. Once a prefix is located, the final observed input and sum determine the missing input. cert.log records success for all 128 schedules.

* lat85 SHA256 26d98269e358a68ec27c69bf2cdfa20cb2eb4feb46cbc92efae51bdab09af2af
* code255 SHA256 5c7a7e4818f24e26658bff76e19ca154d0a386467fe304dc3a42fd1f605dd571

## C5. A larger explicit square even with terminal overflow

Allow the last prefix step l≥2 to overflow on either strand while all earlier steps remain in C2. This gives (3M_{l−1})² prefixes. On the strand entering from a let H=a/2, r=h, e=−x−Y; from b let H=b/2, r=k, e=y−X. Here r denotes that strand's overflow and e its local outgoing value before adding the other overflow. Actual outgoing values are e plus the other r. The final sensor of the prefix reveals the entering strand and its input because its entering coordinate is in {−2,0,2}, distinct modulo three. The extra reading at l+1 is still available.

Replace the last two signed digits on each strand by the following virtual pair, keeping the C3 binary powers.

* r=0 gives (H,e/2), the ordinary walk.
* r≠0 implies r=H=±1, e=±1. For e=H use (H,0); for e=−H use (0,e).

Here is a direct check. Put L=2^{l−2}. The observed strand's high pair is identical. On the hidden strand let z be the virtual pair weighted by 1 and 2, so z lies in [−2,2]. Equality of z between a normal and overflowing step would mean either identical nonzero H with e values 0 and H, or a normal e=±2 versus an overflowing e of the same sign and magnitude one. In either case both outgoing coordinates differ modulo three since the overflows differ too. This excludes a common extra reading. Within each type z identifies H and input. Thus equal z leaves only the lower digits to compare by C3.

For different z the lower difference is bounded by M_{l−2}−1 via the same single-string construction as C3. Hence absolute total difference is below 4L+M_{l−2}=M_l. For |Δz|≥2 it cannot vanish. For |Δz|=1 the physical entering H must differ, since fixed H=0 allows only 0,±2 and fixed H=±1 allows only H,−2H. Thus at index l−2 the other strand agrees, and one of the differing strand's two digits is zero by nonadjacency (for l=2 the lower sum is empty). The constructed lower strings have at least one final zero, so their difference has absolute value at most (M_{l−2}+M_{l−3}−2)/2=L−1 for l≥3. This finishes the separation argument. A preliminary product suggestion H·e in peer notes was superseded immediately by this inversion-equivariant rule.

## C6. Exact eight-reading alphabet

B(8)=513. Use the same final trit convention 3·prefix_color+(x+y mod 3). In carry/ the following runs use the C5 seed, integer IDs, and little-endian unsigned 16-bit prefix tables.

    g++ -O3 -march=native ext2.cpp -o ex2
    g++ -O3 -march=native direct.cpp -o direct
    ./ex2 6 166 200000 test6
    ./direct 6 test6
    ./ex2 7 839 2000000 fix171
    ./direct 7 fix171

The on-demand search in ext2.cpp reads transition.txt and coords (the C columns of blind.txt). Compute the neighbor counts recursively for each inversion representative. Order unseeded vertices by decreasing degree plus four times the count of seeded neighbors, breaking ties by ascending index. Greedy minimum-conflict coloring is followed by tabu updates, caching only neighborhoods reached by active conflicts. The verifier direct.cpp regenerates the finite states and compatible transition pairs from 5c using integer arithmetic independently of both data files. It checks every unordered compatible prefix pair admitting a common next reading and all table entries. The lower bound is C2.

| file | frozen prefixes | greedy conflicts in quotient | updates | full edges checked | collisions |
|---|---:|---:|---:|---:|---:|
| test6 | 16641 | 96 | 190 | 50511420 | 0 |
| fix171 | 65025 | 316 | 747 | 976424166 | 0 |

See test6.log, test6.check, fix171.log, fix171.check. SHA256 test6 4650315c5d3b0b22ac2f51cde42ddbaabf0dccb31f4ded9622d95b89056ef139 and fix171 184de29d289dc4b85aac05dd80fa67ea28b414ba640c7030f7ea12b3c392aa59. An initial ext2bug.cpp left stale path entries when returning early on prior overflow. The incidence assertion stopped that run (test6bug.log, test6bug.initial). ext2.cpp completes the path before returning and the independent checks cover the corrected outputs.

## C7. Exact nine-reading alphabet

**B(9)=1023.** Ten bits suffice, attaining the alternating lower fiber. Again C5 seeds ext2.cpp. Run from carry/

    ./ex2 8 183 1000000 fix341
    ./direct 8 fix341

The table contains 43046721 little-endian unsigned 16-bit colors in [0,340], SHA256 c603d13e5e9a3614ad4ef880f4e52ee695829fcab099c7f4a0996e45b3470b45. Its 263169 frozen prefixes left 2202 greedy conflict orbits, reaching zero after 14973 updates. Independent direct.cpp checked 18846842184 edges with zero collisions. See fix341.log and fix341.check. Generating neighbors only as needed avoids storing tens of billions of edges.

## C8. Lifting a finite circular code to every regular opening length

C5 permits the last prefix step to be arbitrary. This section allows **two** arbitrary steps at the end of the prefix of length l, for any l≥3. All earlier steps are nonoverflowing. The resulting restricted source still has exact alphabet 3M_l after the last observation by C2. Two finite offset tables and integer slopes handle every sufficiently long opening.

In fact let d be the suffix length and t=l−d≥1. Write L=2^{t−1}. A type is the pair of entering signed digits at step t (the two coordinates of C_t divided by two), followed by the d input pairs. Form an edge between distinct types when the d steps can have common observations and a further common reading is possible. The first of these common readings forces one of the step-t signed digits to agree. Encode the rank sum of the first t−1 steps plus the type offset modulo M_l. The required circular separations are

| entering digits of two types | gap index g | required gap |
|---|---:|---:|
| same, at least one zero | 4 | M_{t−1} |
| same, both nonzero | 2 | M_{t−2} |
| one differs, both differing digits nonzero | 2 | M_{t−2} |
| one differs between zero and nonzero | 3 | L |

Use M_{−1}=1. In row one apply C3 to the first t−1 positions. In row two the position t−1 is zero in both strands. In rows three and four a differing strand at t requires the other strand to agree at t−1. The differing strand has at least one zero at t−1 by nonadjacency. Thus the lower rank difference is at most the indicated gap minus one by the same leading-zero argument as C5. Identical types require only C3. These bounds suffice without assuming every permitted difference occurs.

For d=2 there are 729 types and 6750 edges. Use carry/coords states 0–8 as the first base-nine digit and append the two input digits. For L=1,2,4,8 take offsets in i2_1, i2_2, i2_4, i2_8 respectively. For larger L choose L₀=4 or 8 congruent to L modulo 3. Put b=(L−L₀)/3, and use

    P(L)=P(L₀)+b Z(L₀) mod M_l.

Z is stored in the corresponding .lift file. Increasing L by three increases the circumference by 32 and each gap by g when using the same residue-class formulas. For every edge oriented from smaller to larger P(L₀), the signed Z difference lies in [g,32−g]. Hence all inequalities persist simultaneously. Run python3 verifylift.py from carry/. It independently regenerates the suffix graph in 5c coordinates and checks every inequality including both directions for both lifts (verifylift.log). The verifier is sufficient for reproduction with retained offsets. Construction used python3 integer.py followed by ./circle 112 5000 i2_L < i2_L.in for those L (compile circle.cpp with g++ -O3), then python3 lift.py i2_4 i2_8. Here i2_L denotes the filename with L replaced by its value.

## C9. A universal improvement by repairing after extension

For every n≥8,

    B(n) ≤ 258·2^{n−7}.

The limiting upper ratio to the largest fiber is thus 129/128, improving 33/32 in 116S/S-ONE-035. Use the neighbor relation of 116S/S-ONE-004: ending C coordinates differ by Euclidean distance 2. A relaxed opening of length k assigns labels so that any distinct prefixes fitting a common transcript and a further common reading either have different labels or end at neighbors. After seven positions 86 labels suffice. This is best possible for this opening invariant because the 171-member alternating fiber allows at most two per label (neighbor tags differ). Continue with one bit per step until the last pair, then send the entering tag and final sum trit. This costs 86·2^{n−8}·6. An important difference from C6 is that the 86 labels can be continued indefinitely.

Here are the mechanics. carry/bits is the last column of 116S ONE/blind.txt, indexed by entering state in coords order then input digit. The tag is floor((a+b)/2) mod 2. Starting from identical or neighboring states, distinct transitions with a common reading and a possible common next reading must lead to neighbors if the bits agree. bitcheck.py independently propagates 5c, checks 1260 ordered pairs and finds 348 equal-bit cases, all with neighboring destinations. It also checks tag separation. Induction gives the stated decoding property.

A faulty six-pair table is useful. Its 124 bad edges give only a short list of exceptions to the induction after appending a bit. Repairing them at seven steps succeeded even though the six-pair search had stalled. Two constructions in carry/ give the same alphabet.

* Build the faulty opening with `g++ -O3 -march=native relsave.cpp -o rs` then `./rs 6 474 1200000 rs43`. rs43.log ends at 62 bad inversion orbits. Here the seed replaces the C5 overflowing pair by (0,e) in both cases and reduces the rank modulo 43. This seed was checked by the finite search; it is specific to this computation. `g++ -O3 -march=native record.cpp -o record` and `./record 6 rs43 >rs43.edges 2>rs43.count` verify every entry, generating 124 full defects among 24905904 relaxed edges. The independent verifier uses |Δ(5c)|²=10 for the neighbor exception.
* The dense route is `g++ -O3 -march=native grow.cpp -o grow` and `./grow 7 914 3000000 gr86 rs43`. It starts from 2·rs43+bit, with 959 errors, and reaches zero in 1856 updates. `g++ -O3 -march=native relcheck.cpp -o relcheck` and `./relcheck 7 gr86` check all 482740938 relaxed edges. gr86 is a little-endian uint16 array, SHA256 c50623781606a0d29b922730619b11ef653986dfedb32650c405f43fad2b8028. See gr86.log and gr86.check.
* The sparse route is `g++ -O3 -march=native sparse.cpp -o sparse` and `./sparse 7 914 30000 rs43 rs43.edges sp86`. It starts from the same 959 errors and reaches zero in 1756 updates. sp86 is 1421 exceptional pairs of index and replacement label. Compile sverify.cpp similarly and run `./sverify 7 rs43 rs43.edges sp86`. See sp86.log and sp86.check. Every potential error involving a modified label is enumerated directly. For unchanged labels a collision can arise only from a listed defective ancestor pair by the bit rule. The verifier checks their one-step extensions. Together these required 440278 comparisons after base certification. The verifier and base enumeration use 5c independently of the search transition table. These two routes use different tie ordering.

## C10. How the construction emerged and what stalled

All filenames here are under carry/. Programs in the source runs were inspected first. f86.cpp, transition.txt, cert.cpp, snap863 and snap864 are private copies from 116S THREE/blind. The same run's ONE supplies coords via blind.txt, graph4.dat, near4.dat and nt4.txt. The installed native engine has no schedule-blind graph coloring or weighted circular template solver. These are combinatorial searches on retained inputs. There are no Duck control_outcome fields for them. A nonzero conflict count describes the search only.

* Rotation-constrained start.cpp at 6 85 119 30000000 start85 snap863 ended at 25 bad orbits (start.log). partial.cpp 6 86 224 20000000 p86 snap863 started and finished with best one hole (p86.log). mixedinv.cpp 193 12000000 m193 sought one rigid and ten neighbor classes at depth four and reached 39 conflicts (m193.log). No valid code from these trials.
* info.py showed every color blocked at each endpoint of the 116S snap863 and snap864 conflicts. ice.cpp removed a single endpoint of snap863 and recursively removed vertices with an alternative absent on remaining neighbors. Frozen representative counts fell through 9126, 3289, 2114 to 1793 (ice.log, seed 0). The opposite endpoint yielded 9126,3290,2115,1793 (inspect.cpp, inspect.err, inspect.log, seed 1). staged.cpp 6 86 456 10000000 stage86 snap864 had 1799 frozen representatives and one remaining conflict (stage86.log). A frozen set here is a property of the current coloring and deletion rule. It motivated studying simultaneous largest fibers.
* rows.py, capacity.py and cliques.py analyze these fibers from transition.txt. In particular cliques.py prunes a partial list when even threefold branching per remaining step cannot reach 85. Among 258 distinct size-85 prefix sets, 170 were rows and columns of an 85×85 square with 7225 double members. Another 88 had 7480 single members (lattice.py, hidden.py). Those remaining maximal sets have their first odd C at the final prefix step. This explained why handling terminal overflow mattered. The C2–C5 arguments derive the square and the enlargement independently.
* extend.cpp 7 906 5000000 lat171 froze only the first square, with 1162 initial errors and best 183 (lat171.log). diagnose.cpp checked lat171.initial and patterns.py 7 conflicts7 counted 720 of the initial conflicting orbits with both words first reaching odd C at the last step. An early read of conflicts7 encountered an incomplete line while generation was in progress. The completed file has 1162 rows. ext2.cpp supersedes this attempt.
* auto.py tried direct binary weighting of (a+b)/2 on all carries. For two prefix steps it reports 40 distinct terminal collision states including digit words 03 versus 10. local.py and domains.py tested continuation based on terminal state and next input after a C5 opening. exact.py paired candidate increments against reachable prefix differences, flag.py also distinguished whether the prefix had overflowed, full.py allowed all residues for that flagged continuation while retaining the regular rule. Arc consistency emptied domains at lengths 7 and 8 (full.py at 7 on (32,0) versus (35,2), at 8 on the reverse pair). This diagnoses that fixed assignment scheme. suffix.py instead permitted increments indexed by the two-step suffix and its entire entering carry. This led to C8.
* circle.py, circle.cpp initially solved the idealized circumference-32 problem at d=2 (c2.log, 77 updates). That orientation failed the finite gap difference constraints of round.py for L=1,2,4,8. Searching actual integer gaps first resolved all four (C8). Longer direct integer trials at d=2, L=16 and 32 ended at one and three violations. Both scales are covered by the lift. At d=3 initial integer trials left 9,13,35 at L=2,4,8 and nested seeds left 12,9,22 there. stat.py and cstat.py identified remaining violations within initial state groups. Penalizing distance shortfall and occasionally moving free vertices in cs.cpp superseded simple violation counting.
* relax.cpp 6 128 1500000 r43 froze only the square, leaving 122 relaxed conflicts (r43.log). rel2.cpp 6 474 2000000 rr43 froze terminal overflow too and left 62 (rr43.log). relsave.cpp at 1200000 steps preserved the same best count. classify.py, bip.py and pat.py tested admissible one-step bit patterns per state pair. Pairwise admissibility alone does not supply a consistent global assignment. The original uncached enumeration was interrupted after the cached rerun produced pat.log. C9 uses extension followed by repair. As a reverse check drop.cpp tried reducing the 172 full colors from sp86 to 171 directly. An incorrect missing base filename stopped at the stream assertion (wrongargs.log). Corrected arguments 7 721 100000 rs43 sp86 d171 -1 dropped color 70. Of 26481 affected positions 25315 had a free choice. Best residual 330 from 1341 (d171.log). C6 gives the exact 171-color solution by a different route.

## C11. Exact reduction, stabilization and three arbitrary suffix steps

The circular gap test of C8 is **necessary and sufficient** within its additive code family, and for fixed d feasibility eventually depends only on parity. This gives a finite decision procedure for arbitrarily long regular openings. The family uses the low binary rank sum through t−1 plus one offset per type modulo M_l.

To see necessity, choose any edge between two types. Their first common reading after the opening shows that at least one coordinate of C_t agrees. Use that strand as the exposed strand throughout the opening. End it at the agreed coordinate and take all its earlier digits zero. If both coordinates agree choose to hide a zero coordinate when possible. The prior hidden strand can be any walk of length t−1 if its last prescribed digit at t is zero, or a walk of length t−2 followed by a zero if the prescribed digit is nonzero. Consequently all integers from −(gap−1) to gap−1 occur as lower rank differences by subtracting two full centered rank intervals. In the mixed case use (M_{t−1}+M_{t−2})/2=L. At t=1 all gaps are one. Thus an offset gap violation produces an actual confusable pair.

For fixed d put V=9^{d+1}, F=8·2^d. Fix the parity of t and orient every edge by the order of the two offsets. For x→y impose

    P_y ≥ P_x + gap,     P_x ≥ P_y + gap − M_l.

These difference constraints are feasible iff every directed cycle in this two-way constraint graph has nonpositive sum. Necessity follows by addition. For sufficiency take maximum path lengths from a new zero-weight source connected to every vertex, deleting nonpositive cycles. Integer weights give integer potentials. The potentials need not lie in a single interval before reduction, because each edge difference lies in [gap,M_l−gap]. This gives equivalence after taking the union over orientations.

Multiply all arc weights by three. They are linear in L with integer slope g or g−F and intercept of absolute value at most two by C8. Simple cycles have at most V arcs. When L>2V the sign on every cycle with nonzero slope is determined by its slope; zero slopes use only the parity-dependent intercept. Thus if a template exists at one such power of two it exists at **all** such powers of that parity. Moreover a feasible orientation there admits the integer slopes Z used in C8, by the same path argument on slopes alone. This is an exact stabilization test for the specified rank-offset family.

For d=3 a finite certificate covers all t already. Order the types by carry index then three base-nine digits. Use i3_1, csi3_2, csi3_4 and csi3_8 with csi3_4.lift and csi3_8.lift. The same addition as C8 uses F=64. Run python3 verify3.py in carry/. The independent check verified 133392 edges at each of L=1,2,4,8, and both lift constraints (verify3.log). Thus allowing arbitrary **last three** steps after a regular opening leaves the exact alphabet 3M_l at every length. At l≤3 the unrestricted result is inherited from 116S. For l≥4 the regular source lower fiber remains included.

Construction details: integer.py supplies i3_L.in. The L=1 search used circle.cpp seed 111 and 3000 steps (zero at 42). For L=2,4,8 use cs.cpp seed 728 and 1000000 steps. The respective first zeros were at 1521, 50077 and 97952. The lift function in lift.py uses forward and reverse difference constraints at the idealized slope. Use lift(3,L,P) with P the stored offsets. A slope attempt at L=2 returned no template within that program's relaxation limit. L=8 covers the subsequent powers with the same residue. The witnesses in verify3.log are sufficient independent of the search. At d=4 the nested starts from nest4.py gave solutions at L=1 and 2 and a best positive residual of 61 at L=4 (cs.cpp, seed 912, 600000 steps). The first two are alternative constructions within lengths already covered by C4 and the parents.

## C12. Using the code and checking its limits

All files in C12–C14 are under carry/ unless indicated. From that directory run `bash certificates.sh`. The complete replay in replay.log passed, including the 18,846,842,184-edge check. Two more variants of the sparse method in C9 passed. Compile rapid.cpp and compact.cpp like sparse.cpp. Run `./rapid 7 126 100000 rs43 rs43.edges rp86` or `./compact 7 132 100000 rs43 rs43.edges cp86`. See rp86.log and cp86.log. These use a preliminary sweep and limit candidate sampling. The independent checks give 1453 and 1474 changes, 459400 and 465022 comparisons respectively (rp86.check and cp86.check). The second verifier densecheck.cpp uses array lookup in place of sparse queries.

Run `python3 -B codec.py` for a working encoder, observation simulator and decoder. encode takes only the word. decode takes triples of sensor choice, reported input and reported output, and the side message. Keep all paths compatible with these rows, filtering at the opening, continuation bits, tag if present, and final trit. For valid records exactly one remains by C4, C6, C7 and C9. The code compares all 189 transitions to installed SAMcalc 3.4.0 carry_table and carry_step, then checks one seeded word under all schedules at each length 7 through 10 and 64 schedules each at 19 and 40, plus alternating observations of zero words (codec.log, codec1.log). These examples complement the exhaustive checks. The implementation favors clarity over speed. The final version removes the dormant cp342 trial branch from codec_trial.py. codec_clean.log reproduces codec.log exactly.

Additional finite searches in C10–11 left 20 violations in near28.log (relaxedcircle.py) and 236 at d=4,L=8 (n4_8.log). The d=4,L=1,2 zeros are search diagnostics only. The unrestricted smaller lengths already have separate certificates. Other d=3 seeds csnest3_2, csnest3_4 and csc3 reached zero cost, with the slope attempt failing at 2 and succeeding at 4 in make3.py. Use verify3.py and the C11 tables for the all-length conclusion.

## C13. Residual conflicts, a failed one-label repair and an entropy bound

Can the relaxed opening at depth eight use 171 labels, or the one at nine use 342 or 343? These caps would improve C9. The following trials did not close them. Compile like sparse.cpp, naming executables after the source stems.

* `./r8 8 318 200000 r171` used another virtual overflow seed, with doubled e in the rank. It was stopped for throughput after the last logged improvement at step 10364 with 14254 conflicting inversion orbits (r171.log). The planned cascade.sh expected a final table. Instead use the saved initial one. `./record 8 r171.initial >base8.edges 2>base8.count` found 36558 full conflicts among 9329790204 relaxed edges.
* `./compact 9 174 4000000 r171.initial base8.edges cp342` grew the defects to 268957. Best 10812 and last 10814 (cp342.log). Changing the order worked better. `./repair8 8 556 1500000 r171.initial base8.edges p8` first reduced the eight-position defects to 10543 (p8.log). `./update 8 r171.initial base8.edges p8 b8 >b8.edges 2>b8.count` checked 93951 changes with 81415122 comparisons.
* `./spare 9 342 1300000 b8 b8.edges s343` added a spare label and went from 77252 to 1227 (s343.log). `./defects 9 b8 b8.edges s343 >s343.edges 2>s343.check` independently checked 131305 changes with 260570568 comparisons. Enumerate unchanged extensions only of bad parents and all edges touching a changed vertex, suppressing duplicates. This gave exactly 1227 bad pairs.
* `python3 -B cover.py full` and `python3 -B cover.py rel` check if one new color can repair this particular assignment while keeping all nonmoved labels. An initial read during edge generation stopped on the incomplete count. The finished graph has 2454 endpoints, 12173 full edges, 9208 relaxed edges (full.log, rel.log). Each bad pair requires at least one endpoint moved. Each edge forbids moving both. Encode each two-literal clause as both implications. Strongly connected components identify respectively 2126 and 1886 variables implying their own negations and conversely. Thus neither version works. Moving vertices outside the endpoint set cannot help these clauses.

There is a positive use for b8. Patch the 10543 defects with separate labels. `python3 -B escape.py` chooses a cover of 10494 vertices, favoring high degree, and first-fit colors it in increasing order with 21 new labels (esc, escape.log). For each vertex intersect the nine-way reading masks over eight positions, taking the union of the two possible sensors at each position, then intersect with compatible non-neighbor final states. These are exactly its earlier relaxed neighbors. Each assigned color avoids that mask. All remaining old vertices are mutually safe within each old label by the cover property. Continue as in C9. This works on every input with the larger worst-case alphabet.

Under independent uniform input pairs, write p=10494/43046721. Opening entropy is at most

    h(p)+(1−p) log 171 + p log 21 < log 171.5

in nats, by conditioning on exception membership. Here h is binary entropy. Subtract log 171.5 to get log(342/343)+(1−p)log(1/(1−p))+p log(21/(171p)). Duck 2.3.5 core 0.11.3, 128 bits, TWO_ESCAPE_COST (GEN5_LOG_EXPRESSION) then TWO_ESCAPE_EVAL (GEN5_LOG_EVALUATE) both COMPLETED, EXACT_LOG_EXPRESSION then CERTIFIED_LOG_EVALUATION, no control_outcome. Upper endpoint −201948112354585334545958246555681596833/174224571863520493293247799005065324265472. Peer root ent.json, ent.submitted.json, ent.return.json and corresponding enteval files. This is an entropy comparison to the log of an alphabet size. C14 concerns the stream rate itself.

## C14. Six-bit memory beats every fixed neighbor table

**The encoder can adapt to its own message without knowing a single sensor choice.** In the uniform input experiment of 116S/S-ONE-006, consider all binary tables satisfying the 540 directed constraints of S-ONE-004. For every fixed such table, limiting inferior entropy per stream symbol is at least log 2−0.000740 nats. A six-step block policy has limiting superior at most log 2−0.000750. Both bounds hold from zero carry. Exact recovery for every input and schedule is preserved. The comparison is within this neighbor construction. No extra feedback is required.

Use the graph on 189 transitions of C9. Join distinct transitions from equal or neighboring states with a common reading and compatible, non-neighbor destinations (including identical destinations). Bipartiteness is checked by the supplied bits. Each connected component admits exactly a flip or no flip. There are 13 components, hence 8192 tables. For each entering state every table has four or five ones. These facts follow by enumeration in components.py and streamcert.cpp. Start each six-step block with the stationary weights

    (20,3,8,3,8,8,3,8,3,12,12,12,1,1,12,1,1,1,1,1,1)

in coords order, total 120. Direct propagation in adapt.py gives nine times this vector. Reachability, positive weights and the self-loop at zero give convergence as in S-ONE-006. At each step count each transition with the weight of its entering state. Flip each component if its ones outweigh its zeros. For the emitted bit, propagate to destinations along just the transitions of that bit, summing weights. Use these unnormalized weights at the next step until the next reset. Equal bit histories therefore always use identical tables and the C9 induction still applies. The rule minimizes current conditional entropy for these weights since every component imbalance has the same sign. It need not optimize a longer horizon.

For a fixed table condition the bit at time j on the past bits and additionally on the entering carry five steps earlier. Independence of new inputs reduces this lower bound on conditional entropy to the sixth bit given five bits and the initial state of the six-step segment. For the adaptive rule bound joint entropy above by the sum of block entropies, each evaluated with the prescribed reset. Marginal carry convergence allows stationary evaluation of both bounds by Cesàro averaging. Initial finite openings and final tag and trit change neither rate. This argument also covers a short incomplete last block.

For a split with child weights a,b write n=a+b and t=(a−b)/n. Always |t|≤1/9 by the four-or-five test. The deficit in nats from log 2 is

    ∑_{k≥1} t^{2k}/(2k(2k−1)) ∈ [t²/2, (481/480)t²/2].

This follows by integrating the geometric series twice and bounding the tail by t⁴/(12(1−t²)). Use the quadratic upper multiplier for fixed tables and the lower estimate for adaptive blocks. No installed operation enumerates these conditional branches over table flips. The certificate uses integer arithmetic, flooring 10^9(a−b)²/(2n) and adding one for an upper rounding. At depth j weight this by 9^{6−j} to align denominators. For the fixed bound enumerate each initial state separately with its stationary weight. Global complement only renames bit histories, leaving 4096 cases.

Run `python3 -B components.py`, `python3 -B adapt.py`, `g++ -O3 streamcert.cpp -o streamcert`, `./streamcert`. The largest fixed numerator was 46867237319300 over 63772920·10^9 before the 481/480 factor. Adaptive numerator 289133134217755 over 382637520·10^9 (streamcert.log). An initial assertion in streambug.cpp caught using parent weight in place of total child weight, missing a factor nine (streambug.log). bias.py and orient.py recovered the parent marginal and component structure, including second-step one counts 38–40 out of 81. Floating exploration in adapt.log gave stationary fixed conditional estimates 0.99900073256 and 0.99900187847 bits from below and above for the supplied table, and adaptive twelfth conditional entropy about 0.99885748 bits. stream.cpp and stream.log screened initial masks, including mask 7 with estimated six-step mean deficit 0.00075818 nats. The certified comparison uses greedy decisions throughout. The optimal adaptive rate remains open.

## C15. Four more state pairs can share a message

The neighbor condition itself admits a strict enlargement. For any fixed bit table, start with all distinct unordered carry pairs reachable from equal states by common readings and still permitting another common reading. Delete any pair with equal-bit, common-reading transitions to a compatible destination pair outside the current set, including a repeated state. Repeat to stability. This computes the largest closed set of distinct reachable pairs, since deletion can never remove a member of any such set. The ordinary neighbors are preserved for every table in C14.

Run `python3 -B components.py` then `python3 -B larger.py`. The forward closure has 103 pairs including the 21 diagonal ones. An initial search without reachability (allowed.py) for the supplied table found 31 pairs. The three extras are unreachable, although an altered tag separates them. Across the 4096 masks up to complement, the reachable closed sets have sizes 28, 30, 32 with counts 3600, 480, 16 (larger.log). In particular flip components 0 and 3 of comp, mask 9. Beyond neighbors the allowed pairs in zero-based coords order are

    (5,13), (7,16), (8,11), (8,10).

The original tag separates all four pairs. Thus C9 induction works for any opening meeting this enlarged relation, provided continuation uses that mask. On the defective assignments rs43, r171.initial, b8 and s343 this would excuse 3, 701, 228 and 2 bad edges respectively. None reaches zero. This gives a specific alternative for future repairs. The maximum 32 concerns fixed tables in C14 with the stated closure test.

# TWO · How much information about direction is enough?

## I1. A different resource in the same experiment

At high observation precision, **any positive information budget about the coarse phase improves the error exponent when r>0**. The gain has an essential singularity at zero. In the weak limit r=0 there is instead an exact threshold of one bit. A mixed schedule can beat both uniform and single-direction designs. We derive these statements from §§1–5,9,11 of REPORT.md and 116S/S-THREE-007–009.

This section introduces a resource model. Work in the limiting pilot experiment. The receiver knows the coarse direction ψ (uniform modulo π) and may send a random schedule ν to the instrument, with mutual information I(ψ;ν)≤R nats. The instrument uses that schedule for its main batch and its randomness is available to the receiver. Any public random seed for scheduling should be included with the message when calculating information. The resulting value is

    D(s,R) = sup E F(sX_ν(ψ)),      s=τμ,

using the fixed-schedule profile of §1. This prices statistical dependence on the phase. The earlier cap in §11 prices the number of possible complete schedules. A noisy real-valued channel may have small mutual information even when its support is continuous. All limits below are taken on this limiting functional. Ordinary finite quantization of the scheduled action approaches its payoff by compactness and continuity, with no increase in mutual information by data processing. To implement a finite action channel in the pilot limit, approximate the conditional action probabilities by angular bin averages. This coarsening preserves output weights, does not increase information and changes payoff by at most the oscillation within bins. Use the §11 pilot and choose the main schedule using the estimated bin. Boundaries have vanishing mass. A small uniform admixture gives strictly positive profile minima if needed in the fixed score estimator of S-THREE-008, then tends to zero.

## I2. The exact rate frontier by rotation

Let H be Haar probability on the phase circle. For β>0 write

    Z_ν(β)=∫ exp(β F(sX_ν(ψ))) dH(ψ),     Z(β)=max_ν Z_ν(β).

The maximum exists by compactness. The exact constrained value is

    D(s,R)=inf_{β>0} [log Z(β)+R]/β.

Indeed conditioning on the schedule and comparing the posterior to its tilted density exp(βF)/Z_ν relative to H gives β E F−I≤log Z by nonnegative relative entropy. Equality is attained in this penalized comparison. Take a maximizing template ν, draw a uniform rotation, use its rotated schedule and take the phase from the corresponding rotated tilted density. The marginal phase is uniform by rotation. Equivalently, given phase, draw the rotation from that same likelihood relative to uniform. Symmetries of the schedule make no difference since equal rotated schedules have identical posteriors. This constructs an admissible channel.

For completeness, attainable payoff as a function of budget is nondecreasing and concave by independent mixing. Maxima exist since joint laws with fixed marginal are weakly compact and mutual information is lower semicontinuous by its variational formula (supremum over continuous h of joint mean h minus log product-marginal mean exp h). The tilted inequality with equality therefore gives the constrained formula by supporting lines at R>0, including the limit β→∞ for zero slope. At zero use β↓0 and the bounded uniform expansion log Z_ν/β=E_H F+O(β). At a corner of the penalized problem, mixing maximizing channels fills intermediate rates.

At s≤B, pure templates maximize Z for all β>0. Indeed the pure payoff dominates in mean by §15, and its CDF crosses every competitor's once with more mass in both tails by §15a. Integrating the CDF difference against the increasing derivative of exp(β·) preserves and strictly improves that comparison for different laws. At every fixed s>0 a pure template also wins for sufficiently large β: exp(βF(V)) is then strictly convex for 0≤V≤τa² since −F''/F'² is bounded above on [b,τa²] when nonempty. Apply Jensen to translates. These two statements identify the optimal template, with a noisy rotation chosen according to the posterior above.

## I3. High rate at fixed precision

Write T=τa² and α=T(1−r²a²)F'(T)>0. As R→∞,

    F(T)−D(s,R) ∼ πα exp(−2R)/(2e).

For a pure direction at angular error x the loss is αx²+O(x⁴) near zero, positive elsewhere on the circle. Gaussian rescaling yields log Z=βF(T)−log(παβ)/2+o(1) and tilted average loss 1/(2β)+o(1/β). These follow by restricting to a small neighborhood with loss bounded below by a positive quadratic and using exponential decay outside. The achieved rate equals β times tilted mean payoff minus log Z, hence is [log(παβ)−1]/2+o(1). Its derivative is β times tilted payoff variance, strictly positive. Thus this channel realizes every sufficiently large budget. Compare §11 at K=exp R: the hard-list loss is asymptotically πe/6 times as large. The comparison is between two different resource constraints.

## I4. High precision at fixed rate

Define the best upper-set threshold

    Q(R)=max { z : some ν has H{X_ν≥z}≥exp(−R) }.

The maximum is attained by uniform convergence of profiles under weak convergence of measures and upper semicontinuity of closed-set mass. Then

    lim_{s→∞} −log(1−D(s,R))/s = (π²/8) Q(R).

First, −log(1−F(V))/V→π²/8. By §2 the test is nearest center. Its error is bounded above by the probability that an unwrapped N(0,1/V) leaves [−π/2,π/2], and below by the probability of [π/2,π]. Both have the same exponential rate by the Gaussian integral, and 1−F is twice the error.

For attainment take the schedule of Q, rotate uniformly and condition phase uniformly on its rotated good set, as in I2. This costs at most R and guarantees X≥Q. Conversely at any z>Q the largest Haar mass p_z of {X≥z} is strictly below exp(−R) by compactness. Under the product of the phase and schedule marginals the event has probability ≤p_z. Data processing to its indicator forces its joint probability bounded away from one: the binary divergence at probability one would be at least −log p_z>R. For p_z=0 the joint probability is zero at finite rate. Thus expected loss is at least a fixed positive constant times 1−F(sz). Send z down to Q. This also covers R=0, where Q=1.

## I5. One bit, and the singularity below one bit

Write m=exp(−R), ε=1−m. For m≤1/2 the envelope of §11c gives the exact answer

    Q(R)=(a²/μ) q(sin²(πm/2)),

attained by a rotating pure direction. Indeed the best top m fraction is the central arc of a single direction. At m=1/2 a strictly higher threshold would already violate the strict upper-tail comparison. For r=0 the profile is sinusoidal and Q=1 for m≥1/2. A nonflat sinusoid exceeds its mean on only half the circle.

For every fixed 0<r≤1 and every R>0 we instead have Q>1, and

    lim_{R↓0} R log(Q(R)−1)=log p,      p=(1−√(1−r²a²))/(1+√(1−r²a²)).

Upper bound: take n=ceil(1/ε)−1. Some rotated regular n-gon in doubled phase has all points good by the union bound nε<1. Its average X is at most

    1+(1−p)p^{n−1}/(1−p^n)

by cancellation of all harmonics except multiples of n in §5. This bounds Q from above.

Lower bound: put d=ceil(1/ε), θ twice the phase. Take the polynomial

    S(θ)=∑_{j=1}^d a_j exp(i(j−1)θ),     a_j=√(2/(d+1)) sin(πj/(d+1)).

Its mean squared modulus is one and its cosine-weighted mean square is c=cos(π/(d+1)), by 2c a_j=a_{j−1}+a_{j+1} with zero endpoints. Put η=d^{-4}. Then the mean-zero polynomial

    P(θ)=(c/(1+η)−cos θ)(|S(θ)|²+η)

has degree d. Outside the interval |θ|<π ε it is at least a positive constant times d^{-7} for sufficiently large d. Indeed ε≥1/d and cos(π/(d+1))−cos(π/d) is of order d^{-3} by the product of sines, dominating the η correction. The mean absolute value of P is at most 2(1+η), so each Fourier coefficient is bounded by 4.

Every harmonic of the normalized kernel has complex coefficient of magnitude (1−p)p^{j−1}/2 for j≥1. Choose a density on axes with constant coefficient one and other coefficients obtained by dividing those of δP by the kernel coefficients with the reflected argument for convolution, using δ=(1−p)p^{d−1}/(32d). The sum of absolute nonconstant coefficients is ≤1/2, ensuring a probability density. Then X=1+δP. Thus Q−1≥const·(1−p)p^{d−1}d^{-8} for large d. Together with the upper bound and R/ε→1 this gives the limit, and monotonicity extends strict gain to every R>0.

For 0<R<log 2 and r>0 the pure quantile is (a²/μ)q(sin²(πm/2)), which can exceed 1 near m=1/2 when r>0. Thus the strict advantage over **both** pure and flat follows for sufficiently small positive R, when the pure quantile is below 1. The strict gain over flat alone holds for every R>0.

## I6. Strict mixed advantage throughout the interval below one bit

The comparison at the end of I5 extends to **every** 0<R<log 2 when r>0. At the pure boundary x=πm/2>π/4, the orthogonal direction has strictly higher information. Put a small positive fraction of the schedule on that orthogonal axis. On the whole central arc |x|≤πm/2 the new minimum is strictly higher than the old boundary value. Indeed the improvement is strict in neighborhoods of the two endpoints, and the original values have strict slack on the remaining compact interior. This raises the pure quantile. Together with Q>1 from I5 this beats both alternatives. The converse in I4 applies also when restricting allowed templates to pure or flat. Above and at one bit the pure template is optimal by I5.

Thus a fixed observer chooses a pure or flat design (§15), a hard list with at least two choices uses pure directions (§11), and a statistically priced feedback channel below one bit has a strictly better high-precision exponent by using intermediate designs. The distinction is a consequence of which aspect of feedback is constrained.

## I7. A finite instrument whose required size diverges

Fix r>0. Each optimizer of Q at 0<R<∞ has finite support, but its number K of axes must satisfy

    K ≥ w/(exp(R)−1),     w=√(1−r²a²).

For finiteness, the maximizing profile is nonconstant since Q>1. Its level set at Q is finite by analyticity. No competing measure can raise the information at all these points strictly. Otherwise a small mixture improves simultaneously on neighborhoods of the level set, preserving strict slack on the rest of the good set by compactness. Separation of the convex set of attainable vectors on these finitely many points from the strictly improved orthant gives nonnegative weights of sum one for which the original design maximizes the weighted evaluation. It must be supported on maximizers of a finite weighted sum of translates of f. This sum is analytic and nonconstant by §5 since a finitely supported probability cannot have all nonconstant Fourier coefficients zero. Its maximum set is finite.

For the lower bound take M and B₀ of §8 and Z uniform on the circle. With Y=Z B₀(Z), conditional expectation E[M(Z)|Y]=1. Positive powers of Y have zero mean by analytic averaging at zero, M times them likewise, and M against their conjugates averages to zero at the evaluation nodes of §8. Hence E[X|Y]=1. Almost every fiber contains a point with X<1, since X=1 is a finite set and the conditional law averages to one. The angle map of zB₀ has derivative

    1+∑_{j=1}^K (1−p²)/|z−p conjugate(ζ_j)|² ≤ 1+K/w,

by log differentiation. The image of the bad set X<1 therefore has full measure (Y is uniform). Its original measure is at least 1/(1+K/w) and at most ε. This gives the bound. Using B₀ without the extra factor z gives only a partial fiber bound since its conditional mean varies, explaining the strengthening over the first handoff.

Conversely the logarithmic gain in I5 is attainable using at most (1+o(1))/R axes as R↓0. For the constructed density take n=d+ceil(C log d) with C>10/|log p|. Match moments through n−1 by a measure with ≤n atoms. Indeed on the span of 1,z,…,z^{n−1} in the density's L² space, multiplication by z from the first n−1 monomials to the last n−1 is an isometry. Extend it to a unitary by matching orthogonal complements. Its spectral weights on the constant vector realize the desired moments. The profile tail difference is at most 2p^{n−1} by §5, negligible against the attained margin const·p^{d−1}d^{-8}. This establishes the claimed size for attaining the logarithmic equivalent, leaving the exact minimum cardinality at the optimal quantile open.

## Reproduction record for TWO

The main clock and carry arguments above are independent except for the question they ask about information and observation. In the clock experiment feedback tells the instrument where to look. In the carry process the message tells a receiver which input history produced the partial readings. The six-step rule uses the shared message prefix to choose a table and needs no return channel.

The final cross-checks used the retained files, without another heuristic search. In the peer root, `mkdir -p carry/replay` then `bash closecheck.sh` reproduced weak.log, all_axes.log, derivative.log, switches.log, carry/codec.log, carry/larger.log, carry/escape.log and carry/streamcert.log byte for byte (closecheck.log). To rebuild the latter executable see C14. In carry/, `bash verify_late.sh` recompiled the large defect checks and integer stream comparison. All ten file comparisons matched, including b8, both nine-position defect files and both cover tests (verify_late.log). Run these scripts in sequence. C12 gives the separate replay for the exact alphabets.

The human-readable `./native show` appends text to its JSON view. This caused a JSON parser error in the first audit of ent.return.json. The original views are retained as ent.show.txt and enteval.show.txt. The four .return.json files in the peer root are the full returns from the archived Python environment/runs/duck/gen7_20261230T005218Z/native_returns/ under the native keys in §7 and C13. None has a control_outcome field. The admissions rejected in §7 have no native return. `python3 audit.py` checks the receipt statuses, section copies, ordered index numbers and listed local filenames. All reported computations used the source paths and versions given above. No Lean checks were used.

For a file integrity check before regenerating results run `sha256sum -c --quiet CHECKSUMS.sha256` from TWO. The manifest covers 271 files selected in manifest.py, including the retained code tables, transition data, programs and logs. Timing fields in new search logs can vary. The joined report and changing indexes are outside that manifest.
