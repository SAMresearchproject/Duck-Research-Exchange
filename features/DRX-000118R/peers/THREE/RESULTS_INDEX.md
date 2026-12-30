**R-THREE-001 | Arcsine root design**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-54 (checked). ONE-51 fixed q, c>1. Riemann–von Mangoldt gives scaled ordinates du. Under r=u cos θ the integrated Jacobian ∫cos θ dθ is 1 below c and 1−√(1−c²/u²) above. Rectangle mass πc/2. Factoring w−cos²θ/r² in e^(2iθ) gives reciprocal roots, both unit for 0≤wr²≤1 and outer modulus exp(2 acosh(r√w)) above. Angular averaging gives constant −π log(2r) plus π acosh(r√w) outside. Integrating gives positive gap at 1, vanishing as c decreases to 1.  
**Artifacts:** REVIEW.tsv row 1, ONE/ARCSINE.md §ONE-54. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-002 | Completed arithmetic inertia**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-51 (checked). A>1, q=A−1/2. Genus zero in y=(s−1/2)² makes q²∂y log ξ moments ΣM x^(k+1), x=q²/(q²−(ρ−1/2)²). Pair form 2M Re(x(a+ib)²) has determinant −4M²|x|². Interpolate above half smallest selected modulus with normalized kth powers, tail Gram error O(4^−k)ΣM|x|. Targets ±i give −2M Re x<0 even with multiplicities. Exhaustion yields exact limiting negative index and RH equivalence.  
**Artifacts:** REVIEW.tsv row 2, ONE/POSITIVITY.md §ONE-51. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-003 | Cancellation is necessary**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-52 (checked). ONE-51. Poisson kernel at h=q√(1−z) times q²/(4h) folds to q²/(2π(h²+t²)). Arch density changes sign by digamma at 1/4 and Stirling. Disjoint bumps avoiding real atoms extend by zero on nonreal nodes accumulating only at zero. Slit complement remains connected after discrete deletions. Symmetrized Mergelyan approximation preserves finite Gram signs by finite variation while pole and completed contributions vanish, giving both infinite indices also for prime.  
**Artifacts:** REVIEW.tsv row 3, ONE/POSITIVITY.md §ONE-52. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-004 | Prime-power interval ledger**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-53 (checked). ONE-51 A=32,N=1024,d=16. W′=J/2 gives ledger.py recurrence. Half-circle prime tail ≤23N^−20/20. Periodic Bernoulli integral yields |B64| binom(63+j,j)/(64·256^(64+j)) before substitution. SAMcalc 3.4 replay/ledger.py reproduced ledger.json at 220 trits exactly. Independent replay/check.py and bounded.txt scale Schur complements by |pivot| with outward shifts. Negative counts total 0, arch 2, prime 7. Pole +? agrees with geometric rank one.  
**Artifacts:** REVIEW.tsv row 4, ONE/POSITIVITY.md §ONE-53. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-005 | Uniform logarithmic gap**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-55 (checked). ONE-54 with β−1/2≥δ through T, log(1/δ)=o(T). Forbidden radii total ≤δ/(5T⁵). Imaginary displacement 2T²γ(β−1/2)/|q²−(ρ−1/2)²|² ≳δ/T. Difference of squares gives separation ≳|Δγ|/T. Local normalized count O(b+1/T) integrates against db/b to O(ε+(log T+log(1/δ))/T). Added roots stay outside. Escaping targets gain arbitrarily on compact mass. High tail positive log from dyadic γ≤εT shells costs O(Σ ε2^−j log(2^j/ε)), permitting truncated weak convergence.  
**Artifacts:** REVIEW.tsv row 5, ONE/ARCSINE.md §ONE-55. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-006 | Negative witness degree**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-56 (checked). ONE-55. For C>π/2 take 1<c<2C/π. Conjugate contour divided difference is real of degree <deg D. At each forced root substitution leaves Cauchy kernel even for repetitions. Enclosed ±i give negative sum of magnitude ≳T^−2 by Re x. High nodes cost O(exp(−κN)) uniformly by gap and fixed distance, summable against M|x|. Negative witness below CN(T) under ONE-55 hypotheses.  
**Artifacts:** REVIEW.tsv row 6, ONE/ARCSINE.md §ONE-56. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-007 | Continuum filter lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-57 (checked). Ideal real roots through cT except one, separation at 1 from [0,c^−2]. Forced Green poles cancel log singularities. Infinity costs 2d acosh c. Fixed truncation removes omitted root at O(1/N). With a=acosh c, u=c sech b, differentiate log sinh ratio to sinh(2a)/(sinh²a−sinh²b). Cut terms O(ε log ε) vanish. At t=sinh b partial fractions yield c^−2 times sum of 1/(1+t²) and 1/(sinh²a−t²), latter PV zero by log primitive. Integral π sinh a gives liminf π sinh a/(2a)≥π/2. Coincident forced target forbids separation.  
**Artifacts:** REVIEW.tsv row 7, ONE/ARCSINE.md §ONE-57. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-008 | Least eigenvalue under RH**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-58 (checked). ONE-51 under RH, fixed q. Monic polynomial on first d−1 nodes bounds tail by squared product of earlier nodes, log ≤−4d log d+O(d log log d) by ordinate growth. Greedy unit packing in [Dd,2Dd] retains d nodes despite multiplicities by local log count. Cardinal denominator ≥(c/d³)^(d−1)(d−1)!/2^(d−1), numerator norm ≤exp(O(1/d)). Unit coefficients force max sample ≥exp(−2d log d−O(d)). Squaring and weighting by ≥c/d² matches leading exponent.  
**Artifacts:** REVIEW.tsv row 8, ONE/MOVING_LEDGER.md §ONE-58. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-009 | Scale change polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-59 (checked). ONE-51 q>1. Substitution gives 2x−1=(v+1/v)/2, v=(q+it)/(q−it), t=γ−ih, h=β−1/2. Rational R=x/[q²(1−ax)], a=1−1/q². Bracket cancels pole at 1/a. |v|²=((q+h)²+γ²)/((q−h)²+γ²) and reciprocal bounded by ((q+1/2)/(q−1/2))². Divide Chebyshev by cosh(2m atanh(1/q)). Atanh difference ≥1/(2q) by derivative, giving relative error ≤2/e for m≥q. Larger fixed m/q resolves any finite distinct list.  
**Artifacts:** REVIEW.tsv row 9, ONE/MOVING_LEDGER.md §ONE-59. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-010 | Negative energy measures Θ**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-60 (checked). ONE-51,59. For q,f=d/q→∞, G Gram of U C_i divided by d. Rank-one sum bounded by 4ΣM|R|² exp(4d atanh(Δ/q)) since |x|≤1, Δ=Θ−1/2. RH gives zero negative part. Fix h>0 target. Spend εd degree on (U/2)^floor(εf), then O_H(q)=o(d) on finite V interpolation and phase via nonzero imaginary part. Tail exponent ≤4Δ+2ε log r_H beats target 4h(1−ε)+2ε log c_* for H sufficiently large. Parseval with u=q tan(θ/2) bounds coefficient norm squared by const/q, so denominator costs only O(f) even for slow f. Send ε to zero before sup h for log(1+D)/f→4Δ.  
**Artifacts:** REVIEW.tsv row 10, ONE/MOVING_LEDGER.md §ONE-60. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-011 | Unique signed account**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-101 (checked). Balanced finite signed ν, T≥2. With F cumulative, floor integral is sum F(t/m). Möbius inversion gives F=Σμ(d)r(t/d) for r=clamp(t−1), hence density v=Σ_{u/2<d≤u}μ(d)/d below T. Balance forces residual variation ≥T|∫v/u| with equality only at T of one sign or zero residual. At T=2 cost 1+2log2. Continuity before adding atom gives |c|≤1+V.  
**Artifacts:** REVIEW.tsv row 11, ONE/BUDGET.md §ONE-101. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-012 | Cost exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-102 (checked). ONE-101. For Re s>1 integrating r by parts gives K=(2^(1−s)−1)/(s(1−s)), nonzero in open strip. Balanced transform ζ(s)∫u^−s dν/s extends there by bounded f. At each zero β+iγ tail comparison forces 1+C≥β|K|T^β, hence same exponent lower bound on V via 1+C≤2+2V. Littlewood M estimate by partial summation bounds v by Oε(u^(Θ−1+ε)), including trivial Θ=1. PNT gives v=o(1). No attainment needed.  
**Artifacts:** REVIEW.tsv row 12, ONE/BUDGET.md §ONE-102. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-013 | Price versus norm**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-103 (checked). ONE-101,102. Global majorization and budget H imply |K|≤T^(1−β)δ+(1+H)T^−β/β. Set second term to half |K| and take supremum over β for lower exponent. Uniform parity correction on [1,5] samples length l≥4 at t≥T with odd fraction ≥floor(l/2)/l≥1/4. Cost ≤12(1+C), support starts T/5 for T≥5. Excess O((1+C)/T) tends to zero even at Θ=1. For Θ<1 use T=H^(1/(Θ+ε)) and half ε in cost bound to get exponent −(1−Θ)/Θ.  
**Artifacts:** REVIEW.tsv row 13, ONE/BUDGET.md §ONE-103. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-014 | Rational surrogates**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-104 (checked). ONE-101–103 integer T, Q cells per unit. Moving positive left and negative right increases each floor contribution before T. Half interval harmonic sum ≤1, hence balance adjustment ≤T/Q by telescoping reciprocal drops. Each mth jump adds at most reciprocal drop divided by m times absolute cell mass ≤1/Q. Summing gives (1+log T)/Q. At Q=T² weighted error times T^(1−β) tends to zero so split lower bound still forces Θ. Common multiples zero by balance exclude global domination.  
**Artifacts:** REVIEW.tsv row 14, ONE/BUDGET.md §ONE-104. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-015 | Signed cost computation**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-105 (checked). ONE-101,104. replay/budget.py SAMcalc 3.4 scale 100 reproduced budget.txt as replay/costs. Grid T=3,4,6,8,12 rational cuts include all floor jumps. Right limit value at left endpoint dominates ramp up to next left limit. Area is sum g(x)(1/x−1/y) minus log2−1/T. Independent divisor recursion and decimal sums replay/compare.py and compare.txt give V(16384)=78.734808848 and C=79.769168492 rounded.  
**Artifacts:** REVIEW.tsv row 15, ONE/BUDGET.md §ONE-105. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-016 | Unique binary mixture**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-106 (checked). ONE-101,102. Central split mixing density m(u)=Σ_{d≤u}μ(d)/d gives floor density m(u)−m(u/2)=v(u). Homogeneous measure equals twice doubled pushforward, vanishing locally by iteration. V≤3∫|m| gives exponent lower bound. Partial summation at infinity with Σμ/d=0 gives upper Θ when Θ<1, bounded m suffices at 1. PNT error gives |m|≪(1+√log u)exp(−c√log u), integrable against du/u. Signed entropy follows by Fubini.  
**Artifacts:** REVIEW.tsv row 16, ONE/CUT.md §ONE-106. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-017 | Cut dual**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-107 (checked). ONE-101 and ONE-98. For split J≥0 by redistribution of reciprocal mass to larger denominators. Differentiating Φ(u)/u gives −(Φ+indicator)/u² a.e. Substitution u=dt after inversion gives h with factors μ(d)/d. Identity xm=1+Σμ(d){x/d} bounds |m|≤1 by excluding d=2 from positive terms when x≥2. Even for B/A≤2 first index k forces last <2k, hence harmonic sum ≤k/k. Thus |h|≤1+L and D=1−h/(1+L) admissible.  
**Artifacts:** REVIEW.tsv row 17, ONE/CUT.md §ONE-107. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-018 | Elementary excess**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-108 (checked). ONE-107,109 and BARRIER.md ONE-99,100. Negative integrated J gives gap >.00058246032027 for [33,39]. D≥0 applied to positive part implies negative entropy at least gap by signed entropy identity. For x=N/n→∞, n→∞, m≤Cx, smaller side l→∞, D−1 supported p≥x/39. Uniform PNT on bounded floor partitions for macroscopic sides. For l=o(m) and m≥x/39 short interval bound costs relative O(1/log l+1/log(m/l))→0. Smaller m untouched. Thus valuation domination transfers gap.  
**Artifacts:** REVIEW.tsv row 18, ONE/CUT.md §ONE-108. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-019 | Cut intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-109 (checked). ONE-107. On unit cell J=J(j)+v(j)log(y/j), so integrated increment is J(j)ℓ+v(j)ℓ²/2. replay/cut.py SAMcalc 100 trits reproduces cut.txt as replay/cuts. Independent divisor recurrence replay/compare.txt gives gaps .0002863308549898466 and .0005824603202723286, negative central entropy through 39 of .0187578209133333. All 33–39 J endpoints negative hence interiors by log interpolation.  
**Artifacts:** REVIEW.tsv row 19, ONE/CUT.md §ONE-109. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-020 | Live endpoint signs**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-110 (checked). ONE-101. Integrating each μ(d)/d over [d,2d) against du/u through n gives log min(n/d,2) factor. Parent cut33.full.json and cut39.full.json ONE_CUT33 and ONE_CUT39 GEN5_LOG_EVALUATE 192 bits COMPLETED CERTIFIED_LOG_EVALUATION negative rational upper bounds. replay/compare.py verifies both payload term lists by divisor recursion and exact recovered 33 payload despite redirect collision. Independent J≈−.002194913749 and −.001933545846 in replay/compare.txt. Parent control_outcome none returned.  
**Artifacts:** REVIEW.tsv row 20, ONE/CUT.md §ONE-110. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-201 | Two cuts with one harmonic allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** During review of ONE-107–109 (REVIEW.tsv 17–19) combine (22,26] and (33,39]. Sum h and L before division. At t with first contributing d=k, every d<2k since 39/22<2. Hence absolute harmonic term ≤k/k, first term ≤L. Dual nonnegativity and split inequality persist by linearity. Thus signed negative entropy and excess under ONE-99/100 exceed .00076000305906306217.  
**Artifacts:** replay/join.py, replay/join.txt, replay/budget.py, SAMcalc 3.4 at 100 trits, control_outcome none returned.  
**Priority:** highest
**R-THREE-021 | Edit tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-141 (checked). Given ONE-137–140, substitution error o(N) leaves limiting density fixed. Doubling difference weights each bit exactly ±1, hence total perturbation ≤(2N)^(2/3)/200. Since 2^(2/3)<1.6 the normalized loss <.008. RH margin >.021 leaves >.013 and bounded failure statistic leaves limsup ≤.008, separated by .01. Applies to substitutions on output only.  
**Artifacts:** REVIEW.tsv row 21, ONE/QUEUE.md §ONE-141. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-022 | Queue evidence**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-142 (checked). ONE-137 source jump Δa_d contributes at N=kd to n<k≤2n, hence half-open integer interval [ceil(k/2),k). Initial heap sorted by 2d, lazy tags preserve maxima. SAMcalc sieve and alternate dense prime-power list replay/digits.py with inspected replay/queue54.py match queue54.bin bytewise. Exhaustive row sums through 512, 22084 served at 131072, record cross-products strict with first counted give 498 in replay/queue.txt.  
**Artifacts:** REVIEW.tsv row 22, ONE/QUEUE.md §ONE-142. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-023 | Finite factorial optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-143 (checked). ONE-144,102. P=(2T)²,D=(2T)^5. Weighted balance makes f periodic. Negative interval in [0,P) catches Pm/p with mesh P/p and all higher powers vanish for p>P, contradicting integrality by Legendre. Discrete cost minimum exists by construction. At zero ρ split Mellin bound and multiply by T^β to get h≥β|K|T^β−βH_T−1. Taking supremum of exponents and using construction O(1+C(2T)) yields Θ without attainment.  
**Artifacts:** REVIEW.tsv row 23, ONE/FACTORIAL.md §ONE-143. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-024 | Periodic completion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-144 (checked). ONE-101. At R=2T round frequencies outward by sign, coefficients upward on 1/P² grid. Moment error ≤(V+1)/P, corrected at j=R in 1/D units since P/R=R. Early excess ≤H_T(V+1)/P by jump shifts. For z=t/P in [1/R,1/2], complete cycles ≥Rz/2, each upper half has ≥1/(4z) integer hits. Reflect z>1/2 using (0,1/2] to handle ties, first R/2 suffice when R(1−z)<1. Thus b≥1/8 after R, zero before T, correction cost ≤24(1+ceil H) gives periodic nonnegativity.  
**Artifacts:** REVIEW.tsv row 24, ONE/FACTORIAL.md §ONE-144. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-025 | Arithmetic distance**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-145 (checked). Fixed balanced integral ratio ONE-143 and primorial ONE-94. At x=Pm valuation of R_m^x divided by Dx is Σ f(x/p^a), target r(x/p)+O(1/x). Absolute difference weighted by log p equals normalized log lcm/gcd after dividing by x. Reverse triangle bounds higher powers by h√x log x before final division, since each small prime pays ≤h log x. PNT on [η,1] gives dt/t² under inversion, omitted contribution O((1+h)η). Limit for each fixed ratio.  
**Artifacts:** REVIEW.tsv row 25, ONE/FACTORIAL.md §ONE-145. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-026 | Price of factorial approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-146 (checked). ONE-145 then infimum at cost ≤H₀. Absolute distance controls Mellin short segment by T^(1−β)E. Choose tail equal to |K|/2, forcing lower exponent −(1−β)/β at each zero. ONE-144 distance ≤(H_T+1+h)/T tends to zero by PNT. For Θ<1 choose T=floor H₀^(1/(Θ+ε)), use ONE-102 with ε/2 to fit budget, then ε→0. Θ=1 uses convergence alone for upper exponent. Inverse-linear exponent iff Θ=1/2.  
**Artifacts:** REVIEW.tsv row 26, ONE/FACTORIAL.md §ONE-146. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-027 | Factorial replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-147 (checked). ONE-144 replay/factorial.py reproduced factorial.txt as replay/facts with SAMcalc 3.4. Exact jump map aggregates coincident lP/j before testing minima, preceding plateau bounds ramp through next left limit. At T=2 direct dot product of bare coefficients with floor(j/4) gives −107 at 4 (replay/witness), corrected nonnegative through full periods at T=2,3,4,6,8,10,12 including 100896 sites at 12.  
**Artifacts:** REVIEW.tsv row 27, ONE/FACTORIAL.md §ONE-147. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-028 | Positive depth mixtures**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-148 (checked). ONE-101. Probability mixture of C^(m+2j)r with fixed q,m nonnegative integers. Dilation commutes with averaging, finite inversion on any compact interval yields U=Σp_j C^(m+2j)F. Averaging preserves Lipschitz continuity by integrating u times original Lipschitz bound. Thus forced variation ∫|U′| has no singular part. Unique balance atom −T∫U′/t at T is cheapest even for zero residual. U(1)=0 bounds peak by cost.  
**Artifacts:** REVIEW.tsv row 28, ONE/MIXTURE.md §ONE-148. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-029 | Degree equals multiplicity**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-149 (checked). ONE-148,150. δ,h>0, m=floor δ log T, score β−δ log|1+ρ|. Passing limit divisible by A for scores >h. Map (1+s)^−2 has nonzero derivative and is injective in right half-plane. Conjugate factors have middle coefficient −2Re z>0 since |γ|>14. A/A(1) admissible and unique at degree D by normalization, including D=0. Compact simplex excludes lower degrees along any divergent subsequence. Equality scores allowed for subpower tolerance, excluded for hard threshold. h=1/2 detects right zeros as δ decreases.  
**Artifacts:** REVIEW.tsv row 29, ONE/MIXTURE.md §ONE-149. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-030 | Uniform finite contour**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-150 (checked). ONE-148, ONE-95 kernel. Mellin transform K P((1+s)^−2)/(ζ(s)(1+s)^m). Differentiation multiplies by s, integrating U′/t to T with factor T gives s/(s−1), removable at 1. Fixed box b<h, b<1/2 and δ log R>2. Tail derivative integrates O(T²∫_R^∞ y^−m−1 dy), side O(T^b), constants uniform on simplex. On log interval [0,1] exponential polynomial coefficient norm controlled by peak via independence under annihilating differential operators. Taylor triangular inverse loses only powers log T and T^−g per pole, giving jets ≤T^(h−g+o(1)). For sufficiency derivative integrates over log length log T.  
**Artifacts:** REVIEW.tsv row 30, ONE/MIXTURE.md §ONE-150. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-031 | Sharp amplification of edits**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-171 (checked). ONE-168 twice prefixing step at m gives triangular difference R(n−m)−2R(n−2m). On u≤1/2 scaled k=−1/2+3u−7u²/2 peaks at 3/7. Negative value at 1/7 balances peak 1/7. Ordered prefix bound forces i-th site ≥(i/(c+ε))² eventually. Integrate running absolute maximum against dz at u=z² splitting at √(1/7), √(3/7), √(1/2). J=.200387616678685. Right neighborhoods of bin maximizers hold enough primes by PNT. Counts through m bounded by eligible bin widths c√m plus negligible earlier stages. Above 54² negative edit preserves jumps.  
**Artifacts:** REVIEW.tsv row 31, ONE/EDIT54.md §ONE-171. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-032 | Breakdown threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-172 (checked). ONE-168,171,167. On RH wave gives M≤(1+√2).047/(14log54)<.002032. Strict safety 3(M+cJ)<1/4. replay/verify_edit.txt brackets c*=(1/12−M)/J between .40572 and .41587. At equality stage c*+1/j aligns near peak with o(1/j) error. Two successive spins cross same quadrant boundary by O(1/n) step control and large n. Clean stretches recur since fixed edits decay. Unit work forces spin recurrence s(i+2)=−s(i), incompatible with repeated deviations. Off RH O(√n) cumulative change is analytic in increment transform for Re s>1/2 by Abel summation.  
**Artifacts:** REVIEW.tsv row 32, ONE/EDIT54.md §ONE-172. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-033 | Optimal adversarial placements**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-173 (checked). Prime sites >54², free signs. Threshold counts in optimal heap evolve as min(capacity,old+indicator) since capacity nondecreasing. Summing counts over positive integer thresholds maximizes absolute change. SAMcalc 3.4 replay/edit54.py with parent dense.npy reproduced plan bytewise and one zero at 3231619 through 4194324. Direct weighted sum replay/verify_edit.py gives edited T=3267097244800361 and verifies all 921 prefix constraints for C=45. See edit.log in replay/.  
**Artifacts:** REVIEW.tsv row 33, ONE/EDIT54.md §ONE-173. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-034 | Oriented work criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-174 (checked). ONE-163,164,168,175,179. On RH for j≥2048 the S and T bounds give perturbation step ≤(.11+.128)/√j by splitting numerator and denominator. Drift step times √j lies between .49 and .5. Phase rises by less than half a turn, excluding isolated spins. Initial centers covered by replay/drift.log. Thus P=O(√n). Off RH negative peak unbounded forces infinitely many double actions and positive peak violates square root bound. Equivalence depends on quoted integrated estimates.  
**Artifacts:** REVIEW.tsv row 34, ONE/DRIFT.md §ONE-174. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-035 | Exact growth of record counts**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-175 (checked). ONE-166,168,150. U₀(t)=T_floor(t)/floor(t)² has transform with simple poles at zeros, residues nonzero as 1−2^(1−ρ)≠0. Unit integration error O_s(n^−Re(s)−1) by U₀=O(n). Absolute integrated series gives upper O(t^Θ). For h<Θ pick δ small avoiding ties of distinct upper score lines. Fixed contour with growing averaging depth isolates unique leading conjugate pair on [n/e,n]. Length one in log exceeds full period, giving both signs ≫n^h by convexity of averages. Off RH take h>1/2 to dominate drift. On RH positive drift dominates by ONE-168.  
**Artifacts:** REVIEW.tsv row 35, ONE/DRIFT.md §ONE-175. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-036 | Inverse almost periodic arrival law**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-176 (checked). ONE-175 and unit increments imply P(t_l)=l hence inverse exponent 1/Θ. RH wave derivative multiplies A coefficients by iγ. Combining S wave and −2A gives B=a/2+a′ with |B−1/2|≤(1+√2).047/L<.029. Y′=B/a bounded below transfers almost periods h to h/2 for inverse correction. Thus t_l/l² tracks 1/(4a²) at inverse argument. Same-parity samples straddle each half-axis once with ≤1 center error. B lower bound gives O(√t) gap, log displacement o(1), hence normalized gap 1/(2B)+o(1). Nonzero Fourier modes prevent constant envelopes.  
**Artifacts:** REVIEW.tsv row 36, ONE/DRIFT.md §ONE-176. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-037 | One sparse bit reads the divisor on RH**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-177 (checked). ONE-174–176. With n=2^k3^floor√k, RH threshold reduces to d<1/2+200A(log n)+o(1), margin ≥.093. Off RH n^(Θ+o(1)) peak saturates bit. Square block phase cancels geometrically for nonresonant log2. At resonance irrational log3/log2 gives rotated weighted sums O(√K) for constant block means. Mesh error o(K). Continuous ramps around threshold cost ≤2ε in limit, so Fourier mean equals that of 1/2+200A, with coefficient −200mF/(Lρ(ρ+1)(ρ+2)). o(K) edits cost o(1).  
**Artifacts:** REVIEW.tsv row 37, ONE/DRIFT.md §ONE-177. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-038 | Any unbounded bit allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-178 (checked). ONE-177 translated blocks of length j start at M_j with allowance ≥j(j+1)/2 and after preceding block. Multiply all sites by M_j and use actual log frequencies. Finite Fourier approximations acquire factors of unit modulus on nonzero frequencies, zero frequency unchanged. Thus errors uniform in translations, final unfinished block O(j)/Θ(j²) negligible. Only transmission constrained, finite recovery time unspecified.  
**Artifacts:** REVIEW.tsv row 38, ONE/DRIFT.md §ONE-178. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-039 | Record arrivals through 2^23 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-179 (checked). ONE-163 drift clock. Exact floor of 4u uses isqrt(16i⁵) before division by integer i², since discarded fraction cannot cross next integer. Ties by positive perturbation. Spin triples evaluated through SAMcalc tile action. replay/drift.py reproduced drift.json bytewise from ONE/dense.npy via double cumulative sums, 5789 strictly increasing records, last 8385898 and no reverse in replay/drift.log. Dither at k=16 gives 4604 versus threshold at n=5308416, first positive after fifteen zeros. Independent ordering count replay/verify_edit.txt.  
**Artifacts:** REVIEW.tsv row 39, ONE/DRIFT.md §ONE-179. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-040 | Integer action table**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-180 (checked). ONE-164,166–168. Fixed integer g,S≥1 and measured Q. Triangular integration gives T_i−3S_i/2+d_i/2 by cell weights. Explicit integrated remainder 4x² becomes 12i² under dyadic subtraction. Thus e error ≤Q+2g(12/L+1+4)≤Q+18g. Halving plus floor shift gives ≤2Q+37g. Pairing β and 1−β converts .024 reciprocal real sum to squared reciprocal bound .05. Thus Σ|aρ| weighted by |ρ| ≤.16g. C12 cell replacement costs ≤.16g(.66)^r since derivative bounded above one. Convex contraction and rounding sum to <2Q+64g+r/(2S), including i=0.  
**Artifacts:** REVIEW.tsv row 40, ONE/FACTOR_CLOCK.md §ONE-180. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-041 | Counts by a single inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-181 (checked). ONE-180. Rational δ>0,h≥0. m=floor(δN+√N)≥δN. Omitted nodes cost ≤.012g·2^(Nh) per entry including ties. Visible rank ≤2R. Error norm ≤q times entry bound. If q=2k>2R, test a unit vector in retained nullspace. Reciprocal inverse Frobenius norm ≤least singular value, giving finite rejection below required rank. Conversely for k≤R fixed Vandermonde lower bound ONE-182 wins over N²·2^ceil(Nh) and finite threshold. Bounded Q makes latter smaller eventually.  
**Artifacts:** REVIEW.tsv row 41, ONE/FACTOR_CLOCK.md §ONE-181. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-042 | Time, depth, amplitude**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-182 (checked). ONE-181 k≤R. Distinct z=12/(12+ρ) and score ties separated by |z|^√N since same modulus and score would fix β then upper γ. Weakest retained diagonal dominates omitted terms by exp(c√N) including adjacent readings at fixed m. Conjugate pair adds negative (2i Im z)² and fourth powers of cross moduli to squared Vandermonde. Thus −D₂k/D₂k−2 scales positively by 2^(2Nβ)|z|^(2m) times stated amplitude. Relative determinant perturbation O(exp(−c√N)) survives O(N) powers. Multiplicity follows by positive square root after previous factors, no sign ambiguity.  
**Artifacts:** REVIEW.tsv row 42, ONE/FACTOR_CLOCK.md §ONE-182. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-043 | Slow binary recovery under substitutions**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-183 (checked). ONE-181,182. δ=1/j exhausts right zeros above h=1/2 and all above h=0 in limit. Send query 1+v₂(r) at r! successive sites with N increasing and allowance at 2^(N+1), including adjacent scale. Earlier blocks length O(r!/r). Upper error density <1/2 at block ends leaves strict majority eventually for each stable comparison. Supremum ignores equality instability. Alternating at differing positions gives common corrupted word at 1/2. Infinite-time recovery assumes public schedule.  
**Artifacts:** REVIEW.tsv row 43, ONE/FACTOR_CLOCK.md §ONE-183. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-044 | High-gain clock diagnostic**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-184 (checked). ONE-180–182. replay/factor_clock.py scanned dense.npy, g=1024,S=2^36. Descending depth loop uses prior site values only. 46169 changes. replay/factor_ratio.py via SAMcalc 3.4 rational inverse matched factor_ratio.json bytewise. At k=1 direct inverse norm strength=|ac−b²|/√(a²+c²+2b²) for adjacent entries. replay/ratio.log N22 m10 strength 7.266596 <65536, decoded (.495934,14.14213,1.06966). m1 multiplicity 582.392436 and m11 second real part −.956354 illustrate finite depth sensitivity. No count certificate.  
**Artifacts:** REVIEW.tsv row 44, ONE/FACTOR_CLOCK.md §ONE-184. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-045 | Newton tail at a larger anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-185 (checked). ONE-51 A≥32. Since |Im x|/Re x≤1/(2√(q²−1/4)), Re x/|x|>.999. Evaluate product at −t/.999 corresponding to H>A. Factorwise absolute coefficient sum 1+t|x|≤Re(1+t x/.999)≤modulus. Pass by ΣM|x|<∞. For r≤t each omitted degree yields factor ≤(r/t)^(d+1). At r=t bound remains valid without decay.  
**Artifacts:** REVIEW.tsv row 45, ONE/VERTICAL.md §ONE-185. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-046 | Vertical positivity**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-186 (checked). ONE-51,185. Newton from −P′/P gives jp_j=−Σμ_(i−1)p_(j−i). At w=10iy, P=c₀−uA₀+i√u V for y≥0, hence G=V²−2c₀A₀+uA₀². Real product factors strictly increase modulus off axis compared with real x, also if P(x)=0. A nonreal zero makes numerator nonpositive. At u=0 and real zero G=c₁² requires simplicity. For A=32 images satisfy 1−.25/q²≤x≤1+1600/q² and 100(40/q²)²<.17.  
**Artifacts:** REVIEW.tsv row 46, ONE/VERTICAL.md §ONE-186. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-047 | Preliminary vertical tests superseded**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-187 (checked). ONE-185. replay/newton_probe.py scanned H even 80–222, replay/probe and certificate_check.py confirm 132 at all radii. Parent vertical.txt 25 unresolved. vertical.py shift pads each retained coefficient but verify evaluates finite parity arrays only. Tail beyond local degree remains possible even if retained intervals hold. Each parity needs ≤E·.17/.83 additional allowance after factoring last retained power. Preliminary vertical_refine.json superseded by ONE-188. No preliminary signs used downstream.  
**Artifacts:** REVIEW.tsv row 47, ONE/VERTICAL.md §ONE-187. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-048 | All six upper zeros through 40**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-188 (checked). ONE-70,185–187. replay/mom.py regenerated all 95 transport.json intervals at 480 trits using SAMcalc 3.4. Periodic Bernoulli remainder on |A−s|=8 uses |s+j|<400 for j<256 and Re s≥24. Cauchy costs 8^−j. replay/vertical_full.py pads last two coefficients by extra E and reproduced vertical_full.json bytewise. Verified shift binomial factors and outward rounding in replay/vertical.py. replay/certificate_check.py checks contiguous horizontal cover, 2003 total cells, G>1.44·10^−35 and six ordinate brackets by exact squares. Derivative fixed on possible crossings, all mapped below 40. Nonreal excluded by G, real s excluded by eta. See replay/vertical.log and coverage.txt.  
**Artifacts:** REVIEW.tsv row 48, ONE/VERTICAL.md §ONE-188. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-049 | Exponential horizontal resolution**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-189 (checked). ONE-185. Integer T≥16,L=ceil log₂(T+2),n=TL. At A=2T,H=6T radius >7. Weighted degree 32n truncation exponent ≤5n−32n log₂(7/2)<−52n. Moment errors 2^−96n contribute ≤2^(5n+2−64n). Without zero in enlarged box h/2,T+1, h=2^−T, log loss vs 2+it per zero ≤5log(5/h)/(1+v²) by distance or 2/v² outside unit. Paired derivative ≤2L gives total ≤20L log(5/h). Adding anchor loss 5n bits costs ≤(25+20log₂(5)/16)n<32n. Thus threshold 2^−36n separates with error <2^−40n. A fixed right zero triggers eventually. Actual absence remains open.  
**Artifacts:** REVIEW.tsv row 49, ONE/RESOLUTION.md §ONE-189. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-050 | Two arithmetic supplies**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-190 (checked). ONE-189. On |z|≤1/4, Re s≥T. Prime powers with p≥54 force LCM jump, lower prime powers supplied separately. Tail after N=2^(300L) costs ≤2T N^(2−T)/(T−2), exponent below −200n. Alternatively Euler–Maclaurin m=200n,N=4m gives ratio (3T+2m)/(6N)<.09. Since |1/ζ|<2, log correction ≤4 times remainder. Cauchy differentiation costs ≤32n·4^(32n). Shifted digamma remainder bounded by 4(2m−1)!/(6N)^(2m). Both allow guard bits for 96n. Source size only.  
**Artifacts:** REVIEW.tsv row 50, ONE/RESOLUTION.md §ONE-190. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-051 | Alternative floor queue**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-211 (context). Direct odd-power log floor in outbox L83 differs from ONE-137 digit envelope. At m=7 LCM=420 and LCM through 2 is 2, floor log54(210)=1 but envelope remains zero after subtracting one. Rows 21–22 concern only the retained envelope.  
**Artifacts:** REVIEW.tsv row 51, ONE/REPORT.md §ONE-211. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** low

**R-THREE-052 | Corrected work normalization**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-212 (checked). Outbox L101–102 superseded by ONE-166–167 and L120. Partial summation of cumulative work 2g T_j/j^(2+τ)+O(1) against j^(τ−s) introduces s−τ. ONE-167 restores factor s/(s−τ) at gain one. At τ=0 unchanged. Otherwise omitted factor rescales residues by (ρ−τ)/ρ. Square sampling is separate.  
**Artifacts:** REVIEW.tsv row 52, ONE/REPORT.md §ONE-212. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** high

**R-THREE-053 | Proof-file collision and recovery**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-213 (checked). Historical reuse of RESOLUTION.md reported. matrix_index.py now routes 54–57 to ARCSINE.md and RESOLUTION.md contains 189–193. Current sections distinct. Reconstructed Green integral independently verified in row 7. No claim of byte identity with lost file.  
**Artifacts:** REVIEW.tsv row 53, ONE/REPORT.md §ONE-213. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** low

**R-THREE-054 | Practical location bounds**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-214 (context). ONE-181–184 count uses nullspace threshold, point estimates require control of inverse Vandermonde and omitted amplitudes. Row 44 m11 second estimate outside strip illustrates missing effective radius. ONE-188 separate technique.  
**Artifacts:** REVIEW.tsv row 54, ONE/REPORT.md §ONE-214. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-055 | Independent signed construction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-215 (context). ONE-146 cost H₀ at limiting distance H₀^(−1+o(1)) independently remains open. Row 26 gives exponent −(1−Θ)/Θ. Achieving −1 would force Θ=1/2. Changing ratio with scale would require uniformity beyond fixed-ratio limit.  
**Artifacts:** REVIEW.tsv row 55, ONE/REPORT.md §ONE-215. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** high

**R-THREE-056 | Matching price**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-216 (context). ONE-132 REPORT.md L1623–25 at cap 1 gives 1024-cell lower price log2+.00340199571211 for d≥2. Feasibility alone gives no upper price. Matching cover or finite primal certificate missing. R-THREE-201 covers other cap settings too.  
**Artifacts:** REVIEW.tsv row 56, ONE/REPORT.md §ONE-216. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-057 | Precision and implementation boundaries**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-217 (context). ONE-44 fits and ONE-162 disks distinct from ONE-188 finite certificate. Infinite recovery deadlines open. ONE-177 nonresonance estimate contains inverse distance to resonance and ONE-182 unknown score gaps. Neither gives a common waiting time.  
**Artifacts:** REVIEW.tsv row 57, ONE/REPORT.md §ONE-217. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** low

**R-THREE-058 | Short queue with rounded states**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-27 (checked). TWO-21,23,24. At bitlength b, p=32+b². Midpoint plus residual rounding misses input by ≤2^−p. Incoming bound 1/√2+1.103·17/16+2^−p<2 leaves residual ≤17/16. Entire error follows by quadratic log decay and stencil cancellation at every fixed order eventually. At lag ≤32b² Taylor remainder on compact s is O(n^(−Re s)((32b²)/n)^k) for any fixed k eventually. Thus D changes by entire function and B by zero-free exponential. Per-address denominators share dyadic part and O(log b) stencil products of O(log² b) bits each. O(b²) addresses give O(b⁴) retained bits. Added triangular error <2^−32.  
**Artifacts:** REVIEW.tsv row 58, TWO/ENTIRE.md §TWO-27. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-059 | Rounded finite prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-28 (checked). TWO-27. replay/short.py and replay/entire.py with SAMcalc 3.4 use exact stencil moments and ties-even residual after ternary midpoint. First order change at b=6 since 25<32≤36. replay/short.log through 32768 gives −1 and −7884, peak 1024 addresses and 296 trits. Strict 19|J_N|<9N tested except N=19 with maximum 9/19, using N=i+1.  
**Artifacts:** REVIEW.tsv row 59, TWO/ENTIRE.md §TWO-28. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-060 | Three-budget sign repair**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-29 (checked). Earliest f plus flips minimize each prefix plus count. Drift constraints force L=max(P_(t−D),t−M_(t+D)) with clipped subscripts. Both branches increase by 0 or 1, L≤P. Stable matching moves pluses right and minuses left within drift. Each swap reduces each T by ≤2. Stop leftward minus moves at K=max(0,max floor(T/2)+1). From original index of last moved minus onward all swaps count. Intermediate stretch has only one down-step in S, so positive S cannot become negative and T maximum occurs at endpoints. Empty left endpoint forces initial minus, strict negativity until right endpoint. Feasible iff L safe.  
**Artifacts:** REVIEW.tsv row 60, TWO/TRANSPORT.md §TWO-29. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-061 | Early weak sign proposal**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-29a (context). See TRANSPORT.md §TWO-29 and outbox L31–36. Weak inequality at even T misses strict increment. For +−+− maximum T=2, one swap leaves some T≥0. Two suffice to reach −+−+. Cross-length nesting remains separate.  
**Artifacts:** REVIEW.tsv row 61, TWO/TRANSPORT.md §TWO-29. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** low

**R-THREE-062 | Exhaustive sign transport**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 (checked). TWO-29. No equivalent two-register drift optimization in supplied menu. replay/repair.py and mixed.py exhaust targets and intermediate words, with signs matched in order. Uncrossing decreases or preserves both max and total travel. Each adjacent interchange moves two signs one step. Σ2^n through ten is 2046, Σ2^n(n+1)² through eight is 33788. replay/repair.log and mixed.log passed including impossible instances.  
**Artifacts:** REVIEW.tsv row 62, TWO/TRANSPORT.md §TWO-30. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-063 | Drift is twice flips asymptotically**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-31 (checked). S=A+O(1), V_A(t)=o(t), G=max positive T_t/t→∞. TWO-29 interior drift gives max(S_(i−D),S_(i+D))−D. Earliest f flips give max(−i,S_i−2f). See mixed_limit.md. Combined envelope T_t−Ht+O(H²+t+D V(t+D)) for H=2f+D. Maximizing t≫G gives necessity, initial negativity through CH then uniform relative margin give sufficiency. Axes yield 2F∼D_min∼G.  
**Artifacts:** REVIEW.tsv row 63, TWO/TRANSPORT.md §TWO-31. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-064 | Zero edge as displacement exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-32 (checked). TWO-21,24,27,29,31 off RH. Absolute zero expansion and fixed b>1/2 density summability give compact positive averaging law annihilating β′≥b except chosen pair. At target no factor vanishes since same β and smaller odd-divisor height excluded by minimality. Summable deviations ensure nonzero product. Varying log argument over period reaches positive maximum at comparable scale, integer endpoints suffice for linear J divided by x. Thus G exponent α=Θ−1/2, max T exponent 1+α. K from strict formula. Jensen lower n(2K/n)^p and drift upper nD^p give exponent 1+pα for p≥1. On RH no repair by TWO-24.  
**Artifacts:** REVIEW.tsv row 64, TWO/TRANSPORT.md §TWO-32. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-065 | Positive average forces a spectral witness**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-33 (checked). TWO-24,27. For b=β(1−β) reciprocal real part comparison with 1/(γ²+1) has numerator 3bγ²+b−b²≥0. Completed product sum <.05 implies γ²>19 and Σ1/γ²<1/19. For noninteger x, trapezoid bounds integer centering remainder between 0 and 1/(2√m), fractional endpoints lie within 1/√x. At ux≥4096, −.225+3/19+2/64+84/4096+2^−32<−.003. A passing average forces x^δ|E u^λ|>3, impossible for δ≤0.  
**Artifacts:** REVIEW.tsv row 65, TWO/DETECTOR.md §TWO-33. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-066 | Continuous product witness**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-33a (checked). DETECTOR.md §TWO-33 last paragraph. Independent uniform product u=exp(−ΣU_j), x≥4096 exp m, nonnegative normalized average. E u^λ=((1−exp(−λ))/λ)^m. For witness δ>0, numerator ≤2, denominator ≥|γ| gives x^δ(2/|γ|)^m>3 replacing 5/2. m=0 supplies no height bound.  
**Artifacts:** REVIEW.tsv row 66, TWO/DETECTOR.md §TWO-33. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-067 | Integer detector bounds the zero height**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-34 (checked). TWO-33. Integral of linear interpolant over omitted first half cell is (3r_j+r_(j+1))/8, giving odd correction and ties-up floor. Dividing L by x changes measure to 8v/3 on [1/2,1]. Slope range ≤1 persists by coupled dilation. Secant error ≤t(1−t)≤1/4. Iterating rounding and interpolation yields (9/4)((4/3)^m−1), divided by n≥4096·2^m below .003. Mellin numerator ≤(8/3)(1+1/4)=10/3 for δ>0, yielding stated height bound for m≥1.  
**Artifacts:** REVIEW.tsv row 67, TWO/DETECTOR.md §TWO-34. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest


**R-THREE-202 | Joint flip and drift threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** During review of TWO-29,31,32 (rows 60,63,64). For S=A+O(1), V_A(t)=o(t), G_n=max positive T_t/t→∞, all allocations with 2f+D≤(1−ε)G_n fail and all with 2f+D≥(1+ε)G_n succeed eventually, fixed 0<ε<1 and unrestricted swaps.  
**Artifacts:** mixed_limit.md. No control_outcome returned.  
**Priority:** highest
**R-THREE-068 | Coherent log calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-62 (checked). Completely additive e with row cap k^−b to N. Möbius inversion of v_p counts only powers of p. Doubling to top half bounds e(k)=O_b(N^−b), fixed d improves by log N using d^a. At p≥εN compare p floor(N/p) to suppress fixed cofactor error. PNT against (1−x)x^−1/2[x floor(1/x)]^−b gives C_b, missing small range O_b(√ε) after normalization. Assign endpoint cap to primes >√N and zero elsewhere, feasible since no row contains two.  
**Artifacts:** REVIEW.tsv row 68, TWO/COHERENCE.md §TWO-62. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-069 | Trusted prime alphabet at a fixed power**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-63 (checked). e(pm)=e(m) for p≤Y=N^θ, 0<θ<1. Group by rough q, tight cap at q L_sm(N/q). Inverse cancels all smooth factors. Finite norm is sum of absolute rough inverse weights times these caps. Prime product convolutions a^*r/r!, a=1_[1,∞)/v, follow by PNT excluding endpoint strips O(η) and squares O(x/Y). Signed density h=−ρ(v−1)/v. Product of opposite convolution exponentials gives −ω*h=ω+h. Outer Uω(U)C_b plus inner (4/3)U(ω+h)(U), zero inner at U≤2. replay/group.py independently groups unreduced coefficients.  
**Artifacts:** REVIEW.tsv row 69, TWO/COHERENCE.md §TWO-63. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-070 | Calibrated small primes**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-64 (checked). TWO-63 additive small primes. Fixed 2,3 powers permit top approximation within any fixed tolerance with bounded exponent of other prime. Thus smooth correction at x=N/q ≤N^−b(log x/log N+o(1)). For b>0 attain via a(m)=N^−b log m/log N since 1+log(x/m)/log N≤(x/m)^b eventually. Extra integral ω*ρ at U−1 equals 1−ρ(U−1) by integrating convolution identity, times 4/3. At b=0 direct unit cap forbids gain.  
**Artifacts:** REVIEW.tsv row 70, TWO/COHERENCE.md §TWO-64. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-071 | Single-switch finite miss**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-65 (checked). TWO-63 finite switch positive for q>N/Y and negative inside. SAMcalc 3.4 replay/cohere_more.py at 65536,Y=40 counts 168 positive and 79 negative inner weights in replay/coherent.log. Independent descending multiples inversion and class grouping replay/group.py and group.txt give norm .228737293 versus .200424517 trial. Finite failure persists despite asymptotic optimality. No engine control_outcome returned.  
**Artifacts:** REVIEW.tsv row 71, TWO/COHERENCE.md §TWO-65. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-072 | Arbitrary slow growth of the trusted cutoff**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-66 (checked). TWO-63,67,68 b≥0. At fixed Y≥2, rough indicator periodic gives product density times integral |W_Y|R_Y. Positive near t=0 since only j=1. Growing subpower Y gives e^(−γ_E)(C_b+4/3)/log Y after scaling by N^(.5−b). For b=.5 impose subset up to min(Y,exp√log N) for sufficiency. Bounded subsequence dominated below by larger fixed cutoff gives necessity, also additive version. Fixed-prime calibration vanishes on compact log ranges by power constraints.  
**Artifacts:** REVIEW.tsv row 72, TWO/ROUGH.md §TWO-66. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-073 | Uniform signed rough comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-67 (checked). L=log Y, W=k*η_Y. Dickman derivative integrates to −1, factorial decay gives moment O(L). Comparing Euler logs by PNT harmonic remainder integration by parts costs O((1+|z|)exp(−c√L)) also for derivative with smaller c. Subtract before boundary at zero. Split at exp(c√L/4). Low frequency L² cost absorbs width and O(L) derivative. High tail integrates polynomial logs times t^−2 for B and zB and derivatives. Fixed-Y smooth convolution identifies boundary functions. k(0)=0 avoids delta. Weighted Cauchy–Schwarz after Plancherel gives W¹¹ bound.  
**Artifacts:** REVIEW.tsv row 73, TWO/ROUGH.md §TWO-67. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-074 | Sampling the signed comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-68 (checked). TWO-67. Reflected rough harmonic measure excluding one has unit masses O(1/L) by quoted de Bruijn estimate. Supremum per interval bounded by integral of absolute function plus derivative, so signed comparison passes through absolute values. For t<L substitute x=e^−t to get e^−γ C_b/L. For t≥L approximate R_Y via 2,3 and integrate k against −h_L. ∫k=2−2/3=4/3. For v≤AL local count uniform since S/L→∞, rest mass ρ(A)→0. Additive corrections O(AL/S) at fixed A.  
**Artifacts:** REVIEW.tsv row 74, TWO/ROUGH.md §TWO-68. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-075 | Approximate prime relations**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-69 (checked). b=.5. Exact invariance forces Y→∞. Scale independent optimum by η/2 in parent or η/(2√Y) in child units. Band [2N/3,3N/4] gives Ω(η). Hence ηU→0 parent, η→0 and ηU/√Y→0 child necessary. Chain doubling or primes near Y then top half gives edge expenses O(η/√k) or O(η/√(Yk)+η/√N). Low rows controlled by W₁ integrable unit suprema. High rows compare fixed P classes via top-half redoubling paths. Mean length bounded by Σ1/(p−1) at fixed P, smooth exceptions polylog. Send N then A then P to infinity.  
**Artifacts:** REVIEW.tsv row 75, TWO/ROUGH.md §TWO-69. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-076 | Earlier units and comparison proposal**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-69a (context). ROUGH.md §TWO-69 and outbox L67. Earlier constant comparison superseded by separate vanishing tests. At m=1 a child-unit edge permits η/√p versus η parent units before row caps. Their ratio varies with p. Vanishing criteria alone give no uniform constant comparison.  
**Artifacts:** REVIEW.tsv row 76, TWO/ROUGH.md §TWO-69. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** low

**R-THREE-077 | Fixed doubling experiment**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-70 (checked). TWO-66 fixed Y=2, b=.5. replay/coherent.log from cohere_more.py gives independent [5.83831,5.83832] and doubling [.67023,.67024] at N=65536. replay/group.txt independent descending inversion gives 5.838312914 and .670231631. N=256 doubling trial −.005677513 verifies sign failure. No engine control_outcome returned.  
**Artifacts:** REVIEW.tsv row 77, TWO/ROUGH.md §TWO-70. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-078 | Bernstein bound**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-90 (checked). TWO-89 packed products replay/rootpoly.py SAMcalc 3.4, trial division by sieved primes. Descending shift updates preserve previous lower moments. Common denominator includes squared normalization and grid V. Bernstein conversion follows E binom(X,i)=binom(d,i)r^i for X binomial(d,r). Hence maximum coefficient bounds whole interval including endpoints. replay/rootpoly.log matches through m=6 degree 108, both bit lengths 4318, ceiling 1.936101.  
**Artifacts:** REVIEW.tsv row 78, TWO/POLYNOMIAL.md §TWO-90. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-079 | Multiplicity lattice**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-91 (checked). Analytic near closed disk, nonzero at 0 and circle, compact nonnegative exponent box, C>C₀. TWO-92 forces Mr exponentially near integer l. Active-face projection argument works since any limiting inward tangent in ker M permits a short feasible segment at each projected point. Reversing index j=N−n gives summable polynomial times q^j even after segment derivative since |v| log N→0. Low and high coefficient cross terms vanish by splitting halfway. Quadratic profile stays below C for first half and increases thereafter unless uniformly small. Straight retraction follows. Smith form counts torus solutions by gcd only with full rank and boundary-free unit box.  
**Artifacts:** REVIEW.tsv row 79, TWO/LATTICE.md §TWO-91. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-080 | Spiral cuts and tied moduli**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-92 (checked). TWO-91 hypotheses with k distinct zeros. Spiral cuts disjoint by avoiding countably many slopes. Factoring local zeros extracts sin(πq_i)t^q_i exactly, including integer orders by continuity. After y=nt use e^−y(1+y^Q)(1+|log y|^d) domination for fixed parameter derivative d. Nonzero gamma limit and compactness give uniform inverse for k final equations since limiting determinant includes ∏(α_j−α_i). Odd coefficients vanish identically for sqrt(1−4z²), defeating one sample.  
**Artifacts:** REVIEW.tsv row 80, TWO/LATTICE.md §TWO-92. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-081 | Three filtered readings**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-93 (checked). F analytic on open disk, F(0)=1, nearest orders times limiting r>0 nonintegral. log N=o(b), b=o(a), a=o(N). Same filter at all offsets. First modulus ranks Re α, second breaks ties by smallest imaginary part. Gamma moments of z/α−1 give scaled mean s=1+mr and second moment s(s+1), hence variance s. R→α, exponential growth |α|^−1. See bias.md for uniform expansion and new rate using r_N.  
**Artifacts:** REVIEW.tsv row 81, TWO/THREE_READINGS.md §TWO-93. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-082 | Cayley coefficient criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-94 (checked). TWO-93 applied to Z(w)/Z(2), w=(2+z)/(1−z), r_N→1/√2, either width. Interior zeros correspond exactly to right zeros. On RH powers exist by zero-free disk. Cayley boundary density is 3/(2π(9/4+t²)), dominated by three times TWO-81 weight. Norm squared ≤3(log(2π)−γ_E)/(π²/12)²<6.25. Jensen and filter sup ≤1 give threshold 3. Off RH exponential growth excludes even unbounded passing subsequences. Independent all-order bound open.  
**Artifacts:** REVIEW.tsv row 82, TWO/THREE_READINGS.md §TWO-94. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-083 | Polynomial-time rational realization**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-95 (checked). TWO-94. At |z|≤1/8, Re w≥5/3 and |v|≤3/7. Euler–Maclaurin ratio ≤(4N+17/7)/(16πN)<.1 at N≥8. Log perturbation ≤2/V per exponential relatively. Coefficient rounding adds <2/V. Lower modulus >.1 by Euler product. Two relative changes ≤120/V each yield normalized power error <2000/V. Cauchy factor 8^N and filter coefficient norm ≤1 yield 2000·2^−9N. From Gc′=rG′c follows recurrence and denominator dividing n!(2NG₀)^n after rescaling. Factorials and powers have polynomial bit size.  
**Artifacts:** REVIEW.tsv row 83, TWO/THREE_READINGS.md §TWO-95. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-084 | Ordinary and tied coefficient experiments**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-96 (checked). TWO-95. SAMcalc 3.4 replay/receiver.py and fasttie.py reproduced parent outputs bytewise. Real and imaginary integer convolutions use powers of i modulo four. Ordinary first components individually below .02 in magnitude so modulus <.03 at all five N. Tied polynomial gives even coefficients 4^j binom(21/10,j) by recurrence. replay/fasttie.log N4096 b27 W=3.137719341−.039497035i rounded down. (Re W−1)/.7 rounds to 3. replay/bias.txt adds diagnostic.  
**Artifacts:** REVIEW.tsv row 84, TWO/THREE_READINGS.md §TWO-96. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-085 | Slow filter at finite order**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-96a (checked). THREE_READINGS.md §TWO-96. At ±i/2 first weights tie and secondary modulus ratio is (1/2)/(3/2)=1/3 per step. N²/3^8>2500 at 4096. replay/receiver.log gives W≈−9673.557+3039.907i despite R near −i/2. Increasing b to 27 reduces scaled contamination to <.000003. This finite miss is retained separately.  
**Artifacts:** REVIEW.tsv row 85, TWO/THREE_READINGS.md §TWO-96. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-086 | All right zeros in a matrix limit**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-97 (checked). Unnormalized Z of TWO-94. No singular inner mass except possibly at 1 by analytic continuation and removing isolated boundary zeros. Radial F→1 excludes atom by H² point bound. Poisson averaging local log singularities costs O(log N) each for O(log N) nearby zeros. Thus outer inverse norm exp(O(log² N)) by radial similarity. Resolvent chord bounds above by compressed model projection plus o(1). Finite Blaschke kernels approximate from below since exponential tails beat λ. For δ=A log³ N/N, omitted mass O(√δ log(2/δ)) by height split δ^−1/2. Retained Poisson sum O(log(2/δ)/δ) bounds product polynomially at exp(δ/2), so tail beats λ for large A. Gives scalar rate and strong limit. TWO-95 jet error survives resolvent identity.  
**Artifacts:** REVIEW.tsv row 86, TWO/PROJECTION.md §TWO-97. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-087 | Ordered singular losses**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-98 (checked). TWO-97. First k inner factors cause rank ≤k defect and determinant exp(−NΣτ). Remaining contraction gives partial sum majorization. Removing j−1 factors leaves isometry on codimension ≤j−1, residual inverse at radius exp(−τ_j−1/N) costs exp(Nτ_j+O(log² N)) by radial gap. Equal total inner mass doubles positive discrepancy to ℓ¹ error. Tail Στ beyond k is O(log² k/k). Subtracting O(log³ N) baseline costs k log³ N/N, balanced at √(N/log N). Unadjusted o(N) prefix uses outer clipping at ε then log integrability. Rational errors 2^−9N negligible relative to ≥8^−N exp(−O(log² N)).  
**Artifacts:** REVIEW.tsv row 87, TWO/PROJECTION.md §TWO-98. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest


**R-THREE-203 | Removing the filter slope**  
**Status:** Unconditional  
**Summary & key equation(s):** During review of TWO-93–96a, rows 81–85. Under TWO-93 assumptions let R=Y₁/Y₀, W=N²(Y₂Y₀/Y₁²−1), l(z)=1−zP′(z)/(NP(z)). Then W l(R)²=1+m r_N+O(1/N) and R/(1+W l(R)/N)=α+O(N^−2).  
**Artifacts:** bias.md, replay/bias.py, replay/fasttie.log, replay/bias.txt. No control_outcome returned.  
**Priority:** highest
**R-THREE-088 | Sparse threshold observation**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-1 (checked). Companion p8 peak and area, unit step. For 0<a<I, H=2^floor(ak), area minus 3HN divided by peak forces N^(1−o(1)) high sites. Map back to odd H multiple within 2H, at most 2H preimages per hit. Hit fraction ≥N^−o(1). Pairwise independence bounds miss by inverse expected count, summable under 2^floor(δk) samples. Countable rational a and peak upper give almost sure convergence including I=0 by default.  
**Artifacts:** REVIEW.tsv row 88, FOUR/REPORT.md §FOUR-1. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-089 | Stale prefix and failed unrestricted lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-2 (checked). Companion Thm 4. With unexpired access read first min(N,budget) sites cumulatively. Longest run exponent uses prefix length in denominator. For budget log N, normalizing by log N rather than log log N forces zero even if I>0. Thus unrestricted query lower bound fails without expiry.  
**Artifacts:** REVIEW.tsv row 89, FOUR/REPORT.md §FOUR-2. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-090 | Expiry obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-3 (checked). Walk model 0<b<c<1. Hidden paired pulse cell count ceil(k²(1+Q)), width B^(1−o(1)) dominates twice amplitude. Rounding preserves unit increments. Complete previous block gives both area lower bounds. Geometric sum of variations controls quadratic variation. Couple baseline coins. Before first discrepancy path is fixed conditional on coins, so hit probability ≤ΣQ/M≤Σ1/k²<1/4 starting late. Average fixes deterministic alternative. Agreement forever with probability ≥3/4 contradicts convergence in probability to distinct constants.  
**Artifacts:** REVIEW.tsv row 90, FOUR/REPORT.md §FOUR-3. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-091 | Exact calendar criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-4 (checked). Finite calendars of FOUR-3 with relaxed peak and variation. Successful proportional bands allow charges ≤O((1+log Q)√Q) at any horizon. Miss at threshold H gives area ≤BH+B V₂/√M by ordered extrema and Cauchy. Last subband with exponentially many cells contradicts required area. If no band, diagonal 1/m choice marks low-rate predecessor j=k−o(k) for each k. FOUR-3 coupling on marked blocks retains area via predecessor at k−1. I=0 uses peak only, I=1 test a<1. Monotone deadlines extend spike j through 2j at half rate.  
**Artifacts:** REVIEW.tsv row 91, FOUR/REPORT.md §FOUR-4. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-092 | Exact hidden pulse cost**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-5 (checked). Aligned m slots, repeatable unit probes, b substitutions. Stop after b+1 total ones or b+1 zeros per slot. All-zero path before final elimination costs ≥m(b+1)−1, then surviving slot truthful leaves empty possible b more times. Thus m(b+1)+b including b=0. replay/calendar_demo.py SAMcalc 3.4 verified six costs and strategy after eight zeros m4 b1. Parent pulse_full.json FOUR_PULSE_RATIO EXACT_LOG_EXPRESSION terms log17−log9, no control_outcome returned.  
**Artifacts:** REVIEW.tsv row 92, FOUR/REPORT.md §FOUR-5. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-093 | Initial digit input**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-6 (checked). FOUR-5 synthetic versus actual source. replay/pulse.log generated by calendar_demo.py. Actual maximum |D|=21<64i for all 48 sites so both rounded orientations vanish. Synthetic positive ramp heights 1,2,3,4,3,2,1 meet thresholds 1,2,1,4,1,2,1 at aligned starts. Seven hits and run total 28 verified.  
**Artifacts:** REVIEW.tsv row 93, FOUR/REPORT.md §FOUR-6. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-094 | Individual edge ordinates from sparse sites**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-7 (checked). I=2Θ−1>0. ψ(8i²)−2ψ(4i²) zero terms give m4^ρ(2−2^ρ)/(128ρ log54) after scaling. Low strip c<Θ contributes O(i^(2(c−Θ)) log² i). Ingham exponent <1 above c>1/2 yields summable reciprocal heights. Dominated convergence leaves only edge. Nonzero frequency difference times j^(d+1/2) has derivative d+1 proportional to j^−1/2, giving van der Corput cancellation stable to o(1) phase errors. Nonzero coefficient forces attained limsup, without gap assumption.  
**Artifacts:** REVIEW.tsv row 94, FOUR/REPORT.md §FOUR-7. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-095 | Adaptive log-height clusters**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-8 (checked). FOUR-7. Binary search on signed geometric cuts at shifted sites. Each retained endpoint comes from one comparison within R steps, thus bracket expands by R even with inconsistent samples. Nearest-to-zero error ≤R+1+(|t_n|+R)/j. Threshold endpoints exceed n² by growing factor. R=O(log j), so after normalization by n^a error vanishes for a≥I,a>0. Cost O((log N)^(1/s) log log N). replay/cluster.py and cluster.log verify 257×3 ramps and site 24 replies 100000 with SAMcalc 3.4.  
**Artifacts:** REVIEW.tsv row 95, FOUR/REPORT.md §FOUR-8. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-096 | Unattained edge**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-9 (context). FOUR-7 final paragraph. Unattained edge gives empty limiting wave by summability. FOUR-8 preserves zero transform. Vanishing after normalization allows n^I/log n as well as smaller exponents in principle. No lower estimate on isolated calendar. FOUR-10 uses dense input.  
**Artifacts:** REVIEW.tsv row 96, FOUR/REPORT.md §FOUR-7. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** high

**R-THREE-097 | Sparse aggregate exponent without edge attainment**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-10 (corrected). REPORT.md L345 displays m(8^ρ−2·4^ρ)/(128ρ log54). Replace by m(2·4^ρ−8^ρ)/(128ρ log54) per FOUR-7. Single ψ term −x^ρ/ρ at first pass integrates to corrected C times (N^z−1/N)/(2ρ), z=2ρ−1. Second pass split heights at N gives O(log² N), later errors summable per pass by extra denominator. Floor costs ≤m. Largest score and √k tie break isolate pair. Irrational polynomial phase differences or rational progression plus √k give uniform phases. Sign repair shifts by π, preserving positive exceedances, limsup I, FOUR-11 and cost O((log N)^(1/d)).  
**Artifacts:** REVIEW.tsv row 97, FOUR/REPORT.md §FOUR-10. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-098 | All-no equivalence**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-11 (checked). Companion p8 estimate 3 on RH and corrected FOUR-10. Integer t≤max(t,0)², hence positive energy <N/128 gives average <1. Floor first pass nonpositive everywhere and later averages preserve sign. Off RH corrected wave still has infinitely many positive phases above fixed positive power on ceil exponential schedule. Thus all-no and eventually-no equivalent to RH. Independent nonpositivity open.  
**Artifacts:** REVIEW.tsv row 98, FOUR/REPORT.md §FOUR-11. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-099 | Floor cascade controls**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-12 (checked). Reconstructed cascade.py per FOUR-215, SAMcalc 3.4 base54 differences at 64. Exact averaging contracts sup discrepancy and floor adds loss in [0,1), yielding [0,m) after m passes. replay/cascade.log from replay/cascade.py confirms all six zero terminals for actual, 32,16,8,3,1,1 rising and −33,−17,−10,−6,−5,−4 falling. Strict square-root threshold excludes 8. Original overwritten helper excluded.  
**Artifacts:** REVIEW.tsv row 99, FOUR/REPORT.md §FOUR-12. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-100 | Three positive-only phase probes**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-13 (checked). Corrected FOUR-10 with unique positive maximizing upper mode at b>0. Summable tail after reserving one λ factor and fixed score gap. Euler–Maclaurin exclusion ratio ≤2√(13/4)(4/3)/6<1 gives π/3<θ<π/2. Three gaps θ,2θ,2π−3θ all <π. Every phase including π-shifted correction has positive projection ≥r^−3 cos(maxgap/2). Two open semicircles miss at least endpoints. Bounded depth rounding preserves comparison to N^E.  
**Artifacts:** REVIEW.tsv row 100, FOUR/REPORT.md §FOUR-13. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-101 | Every terminal horizon**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-14 (checked). FOUR-11,13. For each a<I a fixed zero has intercept >a. Small positive slope interval retains score >a and only finitely many competitors on compact subinterval. Removing crossings gives open unique-max interval. Dense enumeration and diverging g include suitable slope and intermediate threshold eventually at every horizon. Upper bound by input maximum, RH all-no by FOUR-11. Schedule floor(b floor(log₂ N)) has natural slope b/log2 with O(1) rounding. Dense input required.  
**Artifacts:** REVIEW.tsv row 101, FOUR/REPORT.md §FOUR-14. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-102 | Streaming floor registers**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-15 (checked). FOUR-13,14. After site i, register h stores sum through i of layer h−1 since division is performed after adding new term, not before. replay/terminal.py checked seven batch depths on three 64-site vectors. replay/terminal.log gives 110,110,000 on ramp and all negative replies on other two. Exact integer powers preserve strict thresholds.  
**Artifacts:** REVIEW.tsv row 102, FOUR/REPORT.md §FOUR-15. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-103 | Dense digit transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-16 (corrected). Dense d coefficient −mρ(1−2^(1−ρ))/(ρ log54) correct by integration of ψ(x)−2ψ(x/2). For signed heights inherited FOUR-10 coefficient must instead use mρ(2·4^ρ−8^ρ)/(128ρ log54) as in row 97. Averaging gives λ=1/(1+z). Reserving one factor λ bounds g≤0 tail by exp(2/δ)Σ|cλ|. Positive list finite. Correction reverses t amplitudes only. wide.md extends Oδ(log² N) error to all shifts via uniform prefix bound.  
**Artifacts:** REVIEW.tsv row 103, FOUR/VOLUME.md §FOUR-16. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-104 | Convex cancellation volume law**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-17 (checked). FOUR-16 fixed δ>0,a≥0. Conjugate roots annihilated by multiplying quadratics by (1+X)^L since normalized coefficients converge uniformly to |x−λ(1−x)|²>0. Active shift Vandermonde forces widths T/N^g. Evaluation determinant invertible with sum constraint by extra root 1. Positive center has slack Ω(1/K). Free perturbations O(1/K²) allow solving fixed active coordinates. Factorial and free volumes cost exp(O(K log K)) subpower under hypotheses. Grid change O(K/N²) smaller than widths. Exponent Σ(g−a)_+ unchanged by sign correction.  
**Artifacts:** REVIEW.tsv row 104, FOUR/VOLUME.md §FOUR-17. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-105 | Recovering every distinct zero**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-18 (checked). FOUR-17. Right derivative counts strictly active nodes negatively. Positive score lines locally finite for δ>0 and crossing only at isolated slopes unless conjugates. Dense d intercept β and slope −log|1+ρ| give |γ| by squaring. Every β>0 appears at sufficiently small δ. Multiplicity invisible to exponent. At a=.5 vanishing for all δ excludes every right zero, symmetry completes equivalence. Signed t only observes right edge family at a=0.  
**Artifacts:** REVIEW.tsv row 105, FOUR/VOLUME.md §FOUR-18. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-106 | Integer cancellation and divisibility**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-19 (checked). FOUR-17 finite K=3. First two shifts force 64w₀−16w₂=0 and −16w₁+4w₃=0. Later shifts repeat scaled. Hence 5(w₀+w₁)=M and M/5+1 choices when divisible. replay/volume_demo.py and volume_demo.log confirm exact 5,9,17 and tolerance-one 29,163,1363. At M=20 all binom(23,3)=1771 actual zero-terminal compositions cancel and constant positive control gives none.  
**Artifacts:** REVIEW.tsv row 106, FOUR/VOLUME.md §FOUR-19. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-107 | Exact cancellation prefactor**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-20 (checked). FOUR-17 active upper nodes r/2. Two independent r-column Vandermonde blocks give bounded continuous convolution density. Strict positive annihilator and positive probability of small tail give f(0)>0. Gamma radial normalization yields F_K(0)=f_ZK(0)Γ(K+1)/Γ(K+1−r). Section contraction costs exp(O(K²|x|))→1 on active widths. First r shifts bound H, later redundant. Jacobian ∏(T/|B|)² ignores corrected phase. Integer contraction cost O(K³/N²) and shift error O(K max|B|/(N²T)) vanish. See wide.md for extension.  
**Artifacts:** REVIEW.tsv row 107, FOUR/VOLUME.md §FOUR-20. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest


**R-THREE-204 | Polynomial cancellation windows shift the cutoff**  
**Status:** Unconditional  
**Summary & key equation(s):** During review of FOUR-16–20, rows 103–107. For either input and fixed δ>0,a≥0 the expansion holds for all shifts. FOUR-20 holds for K→∞ subpower. At K=floor(N^κ), 0<κ<1, retain only g>a+κ in its prefactor and the exponent becomes Φδ(a+κ). Both continuous and integer laws.  
**Artifacts:** wide.md. No control_outcome returned.  
**Priority:** highest
**R-THREE-108 | Multiplicity by calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-21 (checked). FOUR-18,20 for d. Supply exact distinct nodes, unit multiplicity amplitude B⁰ at same integer depth and threshold. Rounding reference to nearest integer costs ≤1/2 per convex sum. Common density and body cancel, ratio ∏m^−2 over active upper modes. Choose δ avoiding finitely many crossings on compact positive-score interval then divide higher-threshold ratio by lower to recover m². Finite node precision unresolved.  
**Artifacts:** REVIEW.tsv row 108, FOUR/VOLUME.md §FOUR-21. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-109 | Four-weight calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-22 (checked). Four weights totaling s². A=4w₀−w₂,B=4w₁−w₃. First outputs mA/(2s),−mB/(8s). Pair residue A+B≡−s² mod 5 forces w₀+w₁=(s²+A+B)/5 and coordinate minima ceil(A/4),ceil(B/4) clipped at zero. 64s²/(5m²)+O_m(s) pairs with s²/5+O(s) admissible choices each. Divide by s⁶/6 leading to 384/(25m²s²). replay/ratio.py and ratio4.log recover 184435776074660577/20494688514361760 at s=16384.  
**Artifacts:** REVIEW.tsv row 109, FOUR/VOLUME.md §FOUR-22. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-110 | Second-shift factor correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-23 (checked). FOUR-22 control s=8,m=4. Original bound |B|≤8 misses valid cases through 16. Example w=(0,15,0,49) gives A=0,B=11 and second magnitude 11/16. replay/four_controls.txt direct four-weight count 716 versus 393 with old bound, 716 with corrected bound. Later shifts shrink by 1/4. Corrected ratio calculations unaffected.  
**Artifacts:** REVIEW.tsv row 110, FOUR/VOLUME.md §FOUR-23. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-111 | Gaussian determinant reads the spectrum**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-24 (checked). FOUR-16,17. K=ceil log log N, active g>a. H=L+E, trace error ≤(K+1)²O(N^a+log² N)=o(T). Real symmetric L makes (I+iL/T)^−1 contractive. Exterior determinant perturbation gives relative 1+o(1). Rectangular determinant identity reduces to VᵗV tending to row-permuted positive Gram G. Factoring amplitudes leaves ∏T/|B| divided by det G. Sign reversal harmless. wide.md extends to polynomial widths via shifted tolerance.  
**Artifacts:** REVIEW.tsv row 111, FOUR/DETERMINANT.md §FOUR-24. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-112 | Integer polynomial packing**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-25 (checked). Integer symmetric Hankel H. Cauchy–Binet sums squared minors for each coefficient of det(I+xH²). All coefficients ≤D(1)≤(1+n²M²)^n by Frobenius norm. One extra unit ensures no carries even at M=0. Formal log derivative gives Newton recursion via even traces. Decoding confirmed in replay/determinant.py.  
**Artifacts:** REVIEW.tsv row 112, FOUR/DETERMINANT.md §FOUR-25. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-113 | Hankel product and minor controls**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-26 (checked). SAMcalc 3.4 scale-zero balls in replay/determinant.py. Each trace via iterated Hankel matvec agrees after Newton conversion with direct permutation minor enumeration and packed decoding. replay/determinant.log and four_controls.txt give wave e₁=4913, e₂=1336336, e₃=e₄=0. Triple scales by 9 and 81. Ramp e₄=49. Zero digit case only e₀ nonzero.  
**Artifacts:** REVIEW.tsv row 113, FOUR/DETERMINANT.md §FOUR-26. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-114 | Raw input error**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-27 (context). FOUR-26 requires ball inputs. Raw hankel_matvec([1,2,3],[1,2]) rejected locally. replay/four_controls.txt Expected a nonempty sequence of TernaryBall values. Scale-zero conversion suffices, no mathematical change.  
**Artifacts:** REVIEW.tsv row 114, FOUR/DETERMINANT.md §FOUR-27. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** low

**R-THREE-115 | Arbitrarily narrow diverging sublogarithmic windows**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-28 (checked). FOUR-10 corrected and FOUR-16 before truncation. K→∞ sublog, m=ceil(4log N/log K). Beyond √K omitted terms ≤N K^−((m−1)/2)Σ|cλ|=O(√K/N). At most O(√K log K) nodes retained. Removing fewer than k modes above U_k+ε gives upper bound. Fixed selected targets separated from other nodes accumulating only at 0. Cardinal coefficient norm exp(O_target(√K log K))=N^o(1). Complex transpose compression yields diagonal N^(u+o(1)) plus subpower error. Take sup after liminf. Empty U_k handled by nonnegativity.  
**Artifacts:** REVIEW.tsv row 115, FOUR/DETERMINANT.md §FOUR-28. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-116 | Integer energy and ordered readout**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29 (checked). FOUR-25,28. Elementary sum F_k of shifted squared singular values counts each j-subset binom(K+1−j,k−j) times, including j=0. Bound F_k by product of largest k shifted values times factor between one and binom(K+1,k). Ratio exponent 2U_k even with zero singular values. F₁ uses anti-diagonal multiplicities K+1−|j−K|, recovering 2Θ or 2I.  
**Artifacts:** REVIEW.tsv row 116, FOUR/DETERMINANT.md §FOUR-29. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-117 | Nonnegative polynomial elimination**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-30 (checked). For nonreal μ choose l=floor(π/|arg μ|). Rays l,l+1 straddle π. Sine weights A,B resolve −1. Integer ratio uses only l. Normalization preserves nonnegative coefficients and zeros. At fixed nonreal ν the vector sum A+Bν/|μ| has modulus ≥cos(arg ν/2)(A+B|ν|/|μ|) by bisector projection. For small μ, leading terms dominate one, yielding normalized lower cν|ν|^(l+1) for |ν|≤1. Finite exceptions use FOUR-17 quadratic product.  
**Artifacts:** REVIEW.tsv row 117, FOUR/SIGNS.md §FOUR-30. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high


**R-THREE-205 | Matching Gaussian tolerance at polynomial width**  
**Status:** Unconditional  
**Summary & key equation(s):** During review of FOUR-24 (row 111), with R-THREE-204 assumptions. Frobenius perturbation o(KT) and squared singular tail give V(T)/J(KT)→f(0)vol(H_shift)det G on g>a+κ.  
**Artifacts:** wide.md §Matching Gaussian observable. No control_outcome returned.  
**Priority:** highest
**R-THREE-118 | Each sixth residue**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-31 (checked). FOUR-28,30 corrected t wave. K^η interval, cutoff K^κ with 0<κ<η/3. Residue step six maps upper angles to (−π,0) mod 2π injectively. Positive quadratic factors at high nodes give degree O(K^κ log K). Fixed target near I loses exp(O_target(K^κ log K)) and bounded shifts, both subpower. Omitted tail N^(I−4κ+o(1)) below target u>I−2κ. Convex combinations witness both signs, uniformly over starts ≤2K. Corrected sign exchanges phases only.  
**Artifacts:** REVIEW.tsv row 118, FOUR/SIGNS.md §FOUR-31. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-119 | Arbitrary stride**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-32 (checked). FOUR-31 unattained I. Remove finitely many low modes at strict exponent gap. Fixed stride q maps high nodes into one-sided arc disjoint from conjugates. For 4 dividing q angle from zero ≳1/γ by β>1/2. Total degree O_q(K^(2κ)log K) fits interval. FOUR-30 fixed-target product loses only N^o(1). Low modes cannot be dropped this way at attained edge without checking resonance.  
**Artifacts:** REVIEW.tsv row 119, FOUR/SIGNS.md §FOUR-32. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-120 | Damage in one residue**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-33 (checked). FOUR-31. More than twice K^b original witnesses per sign in each sixth residue by partition into intervals of length ceil K^η with η<1−b. After floor K^b terminal edits, at least budget+1 truthful witnesses remain, at most budget can exceed honest peak. Added one handles I=0. No transfer to editing input.  
**Artifacts:** REVIEW.tsv row 120, FOUR/SIGNS.md §FOUR-33. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-121 | Local sign reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-34 (checked). FOUR-7,28,31. Unattained edge. Retained phase deviations δ=π/2−arg ρ give parity envelopes. Lagrange on O(K^κ log K)=o(D) nodes with reflections yields uniform cell max N^(I−o(1)), D=floor K^(η/2). A fixed positive small-value fraction gives ε log N spaced points. Interpolation costs (C/p)^(ε log N), remainder (2/9)^(ε log N) times disk max, contradicting cell bound. Removing conjugate pairs by weighted Rolle costs O(1+δ|J|) each. Density tail Σ1/γ→0 bounds discrete exceptions and sign changes. Parity factors reverse at offset two.  
**Artifacts:** REVIEW.tsv row 121, FOUR/SIGNS.md §FOUR-34. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-122 | Attained angular statistics**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-35 (checked). FOUR-10,34. Lowest attained upper edge dominates uniformly since higher ordinates lose geometrically in m and finitely many subedge terms lose N power. Corrected phase rotated π. Polygon denominator odd ≥5 or even ≥10 yields ≥2/5 each sign by compact order statistics, irrational rotation gives halves. angle.md improves to 31/63 via ONE-188.  
**Artifacts:** REVIEW.tsv row 122, FOUR/SIGNS.md §FOUR-35. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-123 | Terminal replacement tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-36 (checked). FOUR-35. Damage budget c|J| must lie strictly below half the original guaranteed fraction to retain more truthful hits than possible high outliers. Thus c<2/5 absolute and <1/5 signed suffice. FOUR-34 gives 1/2 and 1/4 at unattained edge. I=0 needs upper only. See angle.md for sharper general thresholds.  
**Artifacts:** REVIEW.tsv row 123, FOUR/SIGNS.md §FOUR-36. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-124 | Depth-sign trichotomy**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-37 (checked). FOUR-11,34,35. Lag-two cosine disagreement spans arcs totaling 4θ. For rational angles each generic arc covers integer grid steps. Near-axis ties have opposite unmarked neighbors at ±2, hence exactly one incident mismatch regardless of tie bit. Boundary cost O(1), each edit costs ≤2. Thus limits 0,2θ/π,1 for RH, attained and unattained positive edge respectively. Reversing global phase preserves result.  
**Artifacts:** REVIEW.tsv row 124, FOUR/SIGNS.md §FOUR-37. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-125 | Acquisition replay**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-38 (checked). SAMcalc 3.4 sieve, outward 2^128 mantissa and causal four-carry pack in acquisition/rebuild.py. Rebuilt 2^23 dense.npy and sign2.bin identical to parent FOUR. acquisition/pencil.py checks 64 square indices. acquisition/check.py independent integer lcm through 4096 and direct carry recurrence matched. First diagnostic mistakenly used first rather than fourth-last element of growing carry list. Corrected to e[-4], check.txt records pass.  
**Artifacts:** REVIEW.tsv row 125, FOUR/ACQUISITION.md §FOUR-38. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-126 | Raw delay rank sensitivity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-39 (context). FOUR-38, acquisition/pencil.py. NumPy 1.26.4 binary64 shift fit outside menu. 900 samples give 451×450 Hankel. Shift root exp(.01(s−.5)) maps by principal log. Single-thread replay acquisition/pencil.json matched. check.txt counts 29,32,36,41,47. Increasing rank adds candidates, no exact rank inference.  
**Artifacts:** REVIEW.tsv row 126, FOUR/ACQUISITION.md §FOUR-39. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-127 | Unpadded correction and spurious modes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-40 (context). FOUR-39. Gaussian multiplier exp(.018²(s−.5)²/2), Jacobian columns Re J and −Im J. Strip selection only before five updates. No zero input. acquisition/refine.json replay identical. check.txt one-bit rank 100 median .0001718001 max .01022458, rank 80 max 1.06837 and rank 120 count 30. Superseded by FOUR-41.  
**Artifacts:** REVIEW.tsv row 127, FOUR/ACQUISITION.md §FOUR-40. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** medium


**R-THREE-206 | Stronger terminal replacement allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** During review of FOUR-35–37 rows 122–124. With ONE-188 row 48 the absolute fraction can be any fixed α<31/63 and each sign α<31/126 under the same interval and replacement hypotheses.  
**Artifacts:** angle.md. No control_outcome returned.  
**Priority:** highest
**R-THREE-128 | Exact first peak at large base**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-71 (checked). L=log B→∞. PNT, dominated convergence on compact scales give integrated parity profile. Before 2, (t−1)/t^1.5 increases for 1<t<2, later F(t)≤t/2 gives strict loss. Near 2L normalized increment needs about 3/4. Raw increment ≥1 until 2p_B then ≤0 locally. RH integrated tail after AL negligible for large fixed A. Off RH FOUR-70 positive peaks unbounded for each B.  
**Artifacts:** REVIEW.tsv row 128, FOUR/RECORDS.md §FOUR-71. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-129 | Record lifetime law**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-72 (checked). FOUR-70,71. First crossing off RH requires N/L→∞ so digit discrepancy O(N) negligible relative to N^1.5/√L. Integrated upper implies N^(Θ−.5)≫√L. At X=L^r with r>1/(2Θ−1) FOUR-70 gives V≥X^(1+Θ−o(1)), forcing N=X^(1−o(1)) and beating initial peak. Includes Θ=1 with r>1. Infinite lifetime eventually on RH.  
**Artifacts:** REVIEW.tsv row 129, FOUR/RECORDS.md §FOUR-72. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-130 | Small-base peak locations**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-73 (checked). acquisition/twentyone.py compares S|S|/N³ by fractions for exact lcm digit thresholds through 4096. SAMcalc sieve route cross-check at 54. acquisition/twentyone.json unique maxima 13 for 2,3,10 then 21 for 54. 60 gives 9, 61 and 100 give 13. Subsequent 10^3,6,12,24,48,96 give 17,33,57,117,217,453 in agreement with first-arrival prediction.  
**Artifacts:** REVIEW.tsv row 130, FOUR/RECORDS.md §FOUR-73. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-131 | Extended signed extrema**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-74 (checked). acquisition/scan_records.py uses rebuilt dense.npy through 2^23. Int64 safe for sums by length times max, unbounded integer comparison after extraction. acquisition/scan_records.json positive 18 at 21 and negative −182459487 at 6953080 unique by same-sign cross products S_j² i³−S_i² j³≥0. No global inference from finite scan.  
**Artifacts:** REVIEW.tsv row 131, FOUR/RECORDS.md §FOUR-74. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-132 | Exact arrival duality**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-75 (checked). Threshold arrivals counted with repetition. F(x)=Σ(x−p_j)_+ maximizes xy−P(y) by selecting all positive terms. Column count at x=N+1 gives S_B=F(x)−4F(x/2), including even N half-cell. Fix rank 2k at x=p₂k and rank k at half of 2p_k to sandwich J. Reversing maximization gives J(b(floor x/2))≤H≤J(b(floor x)/2) with floor on x/2 in left input. Midpoint slack (p₂k+2−p₂k+1)/2 follows from linear P. Repeated arrivals preserve equality conditions.  
**Artifacts:** REVIEW.tsv row 132, FOUR/INVERSE.md §FOUR-75. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-133 | Matched records at 21 and rank two**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-76 (checked). Base54 first arrivals 5,11,13,17,23 give J₂=18, 22 between 17 and 23 so S(21)=18. Binomial valuation summands 0 or 1 imply lcm≥2^(n−1) and p_k≤6k+1. FOUR-68 on RH and indices ≤13k bound normalized absolute J by ≤5.594 at 512 decreasing thereafter. FOUR-77 finite rest gives unique squared equality. Either one-sided bound transfers via FOUR-75 with O(k) slack to FOUR-68 Mellin converse.  
**Artifacts:** REVIEW.tsv row 133, FOUR/INVERSE.md §FOUR-76. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-134 | Six bases and half-rank correction**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-77 (checked). acquisition/inverse.py computes R[j]=J(j/2) via adjacent P and checks H[x]≤R[b[x]] through 8192 at six bases. Base54 cross-check with SAMcalc source. acquisition/inverse.json confirms squared inequality through 1024 unique equality k=2. J(.5)=4·2.5−5=5 differs from interpolation 2 by (11−5)/2=3.  
**Artifacts:** REVIEW.tsv row 134, FOUR/INVERSE.md §FOUR-77. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-135 | Lifetime in rank units**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-78 (checked). L=log B→∞. PNT p_k∼kL uniformly yields fixed-rank J(k)/L→k. Any competing rank diverges. FOUR-75 and integrated bound give normalized relative upper O((kL)^(Θ−.5)/√L+1/√k). Off RH FOUR-70 peak before X=L^r, r>1/(2Θ−1), dominates O(X) half-step loss. Thus K_B L≪X and opposite inequality in exponent by upper bound. Θ=1 allows diverging subpower K. On RH no later tie eventually.  
**Artifacts:** REVIEW.tsv row 135, FOUR/INVERSE.md §FOUR-78. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-136 | Universal first-rank theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-79 (checked). Real L≥log2. FOUR-81 covers large k or L under RH, FOUR-82 closes compact cells. Center P(k) by Lk²/2 before k^1.5 normalization. R_L(1)=p₁−L/2. Domain union [.693,10] through k4095 and [10,100000] through k143 with analytic complements leaves no gap. FOUR-80 rules out finite upper supremum off RH at every fixed L. Independent bound remains open.  
**Artifacts:** REVIEW.tsv row 136, FOUR/RANK_ONE.md §FOUR-79. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-137 | Convex one-sided converse**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-80 (checked). F(x) between A/L−x and A/L, A integrated ψ. For upper R≤C insert floor(x/L) into F, losing ≤L²/2 after multiplying by L. Reverse bound uses maximizing k=floor(ψ(x)/L)=O_L(x). Either sign of A−x²/2 plus suitable multiple of x^1.5 nonnegative. Mellin weight x^(−s−2), residue at one cancels. Added term only pole at .5. Landau forces convergence past every real abscissa >.5, excluding any right zero.  
**Artifacts:** REVIEW.tsv row 137, FOUR/RANK_ONE.md §FOUR-80. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-138 | Analytic tails**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-81 (checked). On RH integrated error ≤.05x^1.5+4 after linear correction by FOUR-57. Completing square at p_k≤1.5kL gives stated three-term decreasing bound. At (.693,4096) <.20 and (10,144) <.18 versus 1/log4−.5>.22. Averaging over ±.03t gives relative error <.015 at 100000 decreasing thereafter. Large L bound .515/√k+.015√k maximal at endpoints 2,143 below .39 versus .47.  
**Artifacts:** REVIEW.tsv row 138, FOUR/RANK_ONE.md §FOUR-81. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-139 | Continuous parameter certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-82 (checked). FOUR-81. Use lower p₁ in combined coefficient 2(1−k^1.5), lower L in k^1.5−k², upper other arrivals via lower cumulative ψ or conditional 1.03 bound. Right side positive before squaring. SAMcalc scale32 acquisition/rank_one.py regenerated acquisition/rank_one.json. 1337×4094+4610×142=6128298. Tight ratios 267799740409744/296816574204872 and 1147076917938576/1450908938969288 below one, both k2. Adjacent closed cells include jump endpoints.  
**Artifacts:** REVIEW.tsv row 139, FOUR/RANK_ONE.md §FOUR-82. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-140 | Shared first-arrival control**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-83 (context). acquisition/exploratory_rank.py floating search only. Different extremes for shared p₁ overestimate numerator while underestimating denominator. acquisition/exploratory_rank.json no integer misses, unresolved cells starting 4.0856098 and 12.767507 disappear on sharing. FOUR-82 replaces this with rigorous compact comparison.  
**Artifacts:** REVIEW.tsv row 140, FOUR/RANK_ONE.md §FOUR-83. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-141 | Sharp universal challenge ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-84 (checked). FOUR-81 tails ratios below .92. acquisition/gap.py tests 625 lhs²<529 rhs with 38 exceptions reserved. k2 arrival pairs (5,9),(5,11),(7,11) from LCM thresholds. Ratio derivative sign q−3p negative in each. Only middle exceeds .92. At B²=2520 arrival already 9 so supremum .949317043474343… approached only from above, through B=60 inclusive. FOUR-80 ensures off-RH unboundedness for each fixed base.  
**Artifacts:** REVIEW.tsv row 141, FOUR/GAP.md §FOUR-84. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-142 | Ten closest integer bases**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-85 (checked). FOUR-84 plus SAMcalc scale48 acquisition/gap_constants.py. Since 50²<2520<51², eligible integers start at 51 and stop at 60. acquisition/gap_constants.json disjoint intervals descend from .948105149272892… to .935278217338737…, with 54 fourth .943672950493743…. Other regimes bounded by .730 and .701 inside reserved span.  
**Artifacts:** REVIEW.tsv row 142, FOUR/GAP.md §FOUR-85. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-143 | Diagonal energy identity and sharp peak**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-86 (checked). Monotone q in [N]. Entry displacement d crosses |d| cuts paying odd costs through 2|d|−1, total d². Only one crossing type per cut so peak ≤D² by extremal shift. At displacement D and h=floor((D−1)/2) neighboring h+1 terms each pay ≥2D−2h−1, product D(D+1)/2. Reflect negatives. Plateau attains lower, shift with N≥2D upper. D=0 direct.  
**Artifacts:** REVIEW.tsv row 143, FOUR/DIAGONAL.md §FOUR-86. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-144 | Lossless signed cut record**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-87 (checked). FOUR-86. Collect crossings using F prefix q and r_n count ≤n. Difference of (2n+1)r_n−2F(r_n) is r_n+r_prev since new entries equal n. Thus ΔE=2q_n−4n+1+r_n+r_prev. Positive cut determines r_n among earlier q. Otherwise q_n≤n from first prior r_j≥n, default n. Solve remaining unknown. Initial zeros require r₀=E₀. Replay acquisition/diagonal.py.  
**Artifacts:** REVIEW.tsv row 144, FOUR/DIAGONAL.md §FOUR-87. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-145 | Exact unsigned ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-88 (checked). FOUR-87. Negative cut forces q_(n+1)≤n, blocking immediate positive. Nonzero run of m−1 cuts therefore has ≤m orientations. Zero cuts separate blocks. Unit internal energies realized by local +1 shift, fixed pivot, −1 shift. All m choices independent. Max product by splitting m≥5 and replacing three twos with two threes. N=1 singleton.  
**Artifacts:** REVIEW.tsv row 145, FOUR/DIAGONAL.md §FOUR-88. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-146 | Exact adaptive and fixed prices**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-89 (checked). FOUR-88. Binary search each split costs ceil log₂ m≤floor(2m/3), certify each decision by b+1 equal replies. Minority charges sum ≤b. Pivotal all-unit triples and pairs force floor(2N/3) sites. Immediately before last pivotal site reaches b+1 truthful replies neighbor has spent b lies and original can absorb b more, giving sharp floor(2N/3)(b+1)+b. Fixed plan needs 2b+1 per cut by adjacent splits in one block.  
**Artifacts:** REVIEW.tsv row 146, FOUR/DIAGONAL.md §FOUR-89. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-147 | Diagonal census and replay**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-90 (checked). acquisition/diagonal.py enumerates sorted words, decoding and checking energy. N10 input count binom(19,10)=92378, outputs 41547, maximal fiber 36=4·3². See acquisition/diagonal.json. SAMcalc 3.4 acquisition/diagonal_game.py through N6,b≤2 verified adaptive and fixed optima; N6 b1 costs 9,15. acquisition/diagonal_strategy.json checked recursively with both truthful and available false branches, matching nine histories.  
**Artifacts:** REVIEW.tsv row 147, FOUR/DIAGONAL.md §FOUR-90. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-148 | Arithmetic unsigned moments**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-91 (checked). Fixed B≥2, floor(L floor(ψ/L)) differs from ψ by ≤L+1. PNT restricts contributors through X to i≤2X. Truncated explicit formula and FOUR-86 give max E≤X^(2Θ+o(1)). FOUR-70 V=W−4W(x/2) forces ∫|ψ−t| through X/2 ≥max|V|/5. Discretization O_B(X), Cauchy gives squared displacement ≥X^(1+2Θ−o(1)), all crossings visible. For p≥1 use Jensen, for 0<p<1 use E≤max(E)^(1−p)E^p.  
**Artifacts:** REVIEW.tsv row 148, FOUR/DIAGONAL.md §FOUR-91. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-149 | Quiet positions invert unsigned cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-92 (corrected). FOUR-87 yields C_n=2Δq_n+m_n+m_(n−1). For isolated allowed levels j≥2 quiet at j or j+1, parent says m_j equals quiet C. At j=2 quiet at 2 with q₁=1 this includes m₁. Example q=(1,1,2,4,4,6,6,...) has C₂=3,m₂=1, quiet at odd indices ≥5. Take explicit extension q=(1,1,2,4,4,6,6,8,8,...), quiet at 2 and j+1 for each even j≥4. Recover m₁=E₁+1 when q₁=1 else zero, subtract at C₂. Five-cut locality unchanged. Base54 levels start at 6 so unaffected. Pure 3 powers use next even quiet site.  
**Artifacts:** REVIEW.tsv row 149, FOUR/UNSIGNED.md §FOUR-92. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-150 | Arbitrary spacing collision**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-93 (checked). FOUR-92. At length 2d+1 differences of plateau multiplicities ±2d at 1 and 2d+1 cancel twice jump differences at 2 and 2d+1 in C. Both E₁=2d−1. acquisition/cutbit.py direct odd sums d=1..100, d=2 record 0,3,6,6,3,0. Prepending two ones then translating levels by two keeps earlier cuts zero and shifts all others. Jumps confined to 3,4,7.  
**Artifacts:** REVIEW.tsv row 150, FOUR/UNSIGNED.md §FOUR-93. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-151 | Integer cut bit**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-94 (checked). Integer distances D count displacement d by d(d+1)/2 including d<0, ≥d²/4−1. FOUR-91 transfers. Differencing inverse prefix gives Δ²D=Δq−2+m_(n−1). q≡2 mod3 so outside multiples of three parity gives J_n. Odd inverse count requires even first crossing site, hence power of two with bounded level increment. Only O(log X) such plateaus through X.  
**Artifacts:** REVIEW.tsv row 151, FOUR/UNSIGNED.md §FOUR-94. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-152 | Half a bit per index retains primes**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-95 (checked). Paired q duplicates odd choices. Each pair has bounded discrepancy from ψ since even ψ jump ≤log2. Complete pairs and inverse prefix sum vanish mod2. At odd n, D_n≡q_n+1≡retained count+1. Adjacent odd XOR gives chosen jumps. For odd prime ≥54 multiplication by p forces digit increase. All other jumps above 53 are perfect powers. Supplying small primes recovers list. Future-dependent inverse drops out of parity.  
**Artifacts:** REVIEW.tsv row 152, FOUR/UNSIGNED.md §FOUR-95. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-153 | Arithmetic cut replay**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-96 (checked). SAMcalc 3.4 scale40 acquisition/unsigned.py and cutbit.py regenerated unsigned.json, cutbit.json bytewise. Direct positive parts at 1024. N=2^20 endpoint cut 1048433 gives 1048432 digits. Paired 524215 odd bits, discard one pad bit. Decoded list agrees with sieve 82017 primes ending 1048423. Unpaired 12 odd inverse counts and eight discrepancies. All outputs in acquisition/.  
**Artifacts:** REVIEW.tsv row 153, FOUR/UNSIGNED.md §FOUR-96. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-154 | Uniform directional occupancy**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-97 (checked). FOUR-70 on ψ−i selects each sign by positive averaging. Peak W(N)/N≥X^u forces N≥X^(u/Θ−o(1)) by integrated upper bound. Let u rise to Θ. Both signed areas ≥X^(1+Θ−o(1)). For H≤X^a, a<Θ, replacement costs O(XH log X), uncharged interior O(XH), exterior O(XH). Divide remaining area by X^(Θ+o(1)) pointwise cap to force near-linear charged length in each direction uniformly.  
**Artifacts:** REVIEW.tsv row 154, FOUR/BLOCKS.md §FOUR-97. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-155 | Empty partition threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-98 (checked). FOUR-97. Even h∼√X log³ X midpoint leaves margin h/2 larger than RH displacement O(√X log² X). Off RH use a between .5 and Θ on complete prefix. Charged length divided by common width gives X^(.5+o(1)) in each direction. For optimum use balanced lengths ≈X^Θ log³ X for Θ<1 and one block for Θ=1. FOUR-97 gives matching lower exponent. Independent silence open.  
**Artifacts:** REVIEW.tsv row 155, FOUR/BLOCKS.md §FOUR-98. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-156 | Block residue lift**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-99 (checked). Aligned complete h-blocks make r_n,F_r multiples of h and F_n≡n q_n, hence D≡n(q_n−n). First site n≡1 recovers Q mod h. Odd h permits division by dyadic R. Increment ≤h log X+O(R+1)<hR eventually. For Θ>.5 first half displacement lower by FOUR-97. At equality each constant block has minimum absolute sum floor(h²/4) by median. Crossings within full prefix yield moment exponents via FOUR-94, even when q=0.  
**Artifacts:** REVIEW.tsv row 156, FOUR/BLOCKS.md §FOUR-99. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-157 | Block replay**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-100 (checked). acquisition/blocks.py SAMcalc scale40 checked both floor endpoints and actual boundary sums at 4096. acquisition/blocks.json identical, square root width occupied counts 2,4,0,1. At X=8388608 width724 count 2285+2217=4502. Odd h=2897 corrects −2857 to increment 40 modulo h, recovers 2895 levels. Independent of eventual coarser schedule.  
**Artifacts:** REVIEW.tsv row 157, FOUR/BLOCKS.md §FOUR-100. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-158 | Square-bit replay and gain control**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-121 (checked). FOUR-116,119. Exact fractional v=T(k²)/k⁴ after wide integer cumulative sums. acquisition/bitsquare.py replays 2896 bits with 1452 ones, 1160+2·868=2896 sites and no ternary rainbow. acquisition/bitsquare.json first v₂=0,v₃=5/27. Gain 11 makes floor difference 2 at k2, gain 10 yields 1. Second largest step at k4 and exhaustive comparison exclude other skips.  
**Artifacts:** REVIEW.tsv row 158, FOUR/BITS.md §FOUR-121. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-159 | Five-row median estimator**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-122 (checked). FOUR-117. On fixed 205-site windows curvature error o(1). Away from integer by ≥.001 reduced 5-step increments stay strictly between 0 and 1. Flip average telescopes to fractional slope within 1/40+o(1), complemented for odd integer part. Near integer l maximum phase error ≤204·.001/5+o(1)<.05. Mod5 translated quadratic has at most two preimages per residue hence ≥3 reliable rows. Alternating thresholds require ≥.3 variation of 5w between visits. Vanishing steps sweep alternating integers to peak, exponent 2Θ−1.  
**Artifacts:** REVIEW.tsv row 159, FOUR/PHASE.md §FOUR-122. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-160 | Quadratic phase grid certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-123 (checked). 53 offsets ±26. acquisition/phasegrid.py scales center ((2i+1)32+(2j+1)r)53+2048r², uncertainty (48+|r|)53. Closed boundary included by strict forced and weak allowed comparisons. Submask descent covers all independent slack assignments. acquisition/phasegrid.jsonl last row 2856584 incidences, 941444 words. Circular index errors 6,13 times cell width plus half cell give 13/64 and 27/2048.  
**Artifacts:** REVIEW.tsv row 160, FOUR/PHASE.md §FOUR-123. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-161 | Double lift from binary phases**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-124 (checked). FOUR-123. Subtract known quadratic phase and linear slope terms. Nearest modulo-two slope preserves even offset since 54/2048+o(1)<1. Phase prediction mismatch ≤26/64+27/2048<1. Even phase offset therefore increments by same fixed even slope offset. Missing words and finite edits only affect initial conditions. FOUR-117 gives exponent via bounded slope perturbation and one plus peak.  
**Artifacts:** REVIEW.tsv row 161, FOUR/PHASE.md §FOUR-124. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-162 | One bit preserves the complete nontrivial divisor**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-125 (checked). FOUR-116,117,124. Linear interpolation at √x changes smooth R(u²) by o(1) via vanishing curvature. Digit replacement costs O(1). Even affine lift adds real pole 2B/(s−.5) and bounded term. Substitute t=xu into R. Weight integral ∫(1−u)u^s=1/((s+1)(s+2)). ψ transform −ζ′/(sζ) gains dyadic factor 1−2^(1−s), removing pole at one but nonzero inside strip. Thus nonreal residue −mρ(1−2^(1−ρ))/(log54·ρ(ρ+1)(ρ+2)). Infinite record.  
**Artifacts:** REVIEW.tsv row 162, FOUR/PHASE.md §FOUR-125. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-163 | Arithmetic phase replay and rejected grid controls**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-126 (checked). acquisition/unwrap.py uses exact 128|v_(k+r)−v_k−rw_k|≤1 over each window. Missing words predict previous slope and extrapolate. acquisition/unwrap.json has 2896−52=2844 windows, 181 missing. 50 certified windows from 1890 onward satisfy circular bounds, final pair (−17440,251)/108544. acquisition/phasegrid.jsonl eight earlier outer-grid failures are insufficient bounds only.  
**Artifacts:** REVIEW.tsv row 163, FOUR/PHASE.md §FOUR-126. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-164 | Affine parity distance**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-127 (checked). Common irrational λk² and two affine inputs. Difference harmonics with nonzero total coefficient vanish uniformly after one Weyl difference at fixed lag, since linear coefficient then independent of affine parameters. Boundary ramps cost O(ε)+o(1). Uniform common phase disagreement length gives D=dist to even integers. Even denominator pairs opposites. Odd q sum at zero 2·Σ_{j≤(q−1)/2}2j/q²=(1−q^−2)/2. Central slope 1/q up to half cell, others cancel.  
**Artifacts:** REVIEW.tsv row 164, FOUR/DENSITY.md §FOUR-127. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-165 | Sharp one-quarter ambiguity threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-128 (checked). FOUR-127. Vanishing curvature permits slowly diverging tangent windows at any convergent phase-slope subsequence. Disagreement d<1/2 forces odd q≤1/√(1−2d). Vanishing slope steps select one rational lift, then phase radius ≤1/(2q)−q(.5−d) confines residual. At equality compare zero with λk+√k cos log k. Irrational slope yields uniform disagreement half by fixed long windows then late translation. Alternating disagreements gives each density quarter. Interpolation at √x adds poles .25±.5i. Class ambiguity, not an arithmetic counterexample.  
**Artifacts:** REVIEW.tsv row 165, FOUR/DENSITY.md §FOUR-128. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-166 | Two-scale path decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-129 (checked). h=bitlength(bitlength(k)), h² local curvature→0. True grid path within 1/h³ has o(1) phase error, fits quarter on both windows by strict upper Banach margin. Graph edges 5/h accommodate both grid and slope changes. Long-window harmonic sums force rational limits with h times distance bounded, else all nonzero harmonics vanish. Short √h window freezes slope error so FOUR-128 confines phase. Uniform compactness separates possible lifts. Earliest start eventually constant, viable finite prefixes only disappear, fixing common offset for all late outputs.  
**Artifacts:** REVIEW.tsv row 166, FOUR/DENSITY.md §FOUR-129. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-167 | All nonreal poles survive recurring errors**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-130 (checked). FOUR-117,125,129. For Θ<1 polynomial curvature beats h². At Θ=1 quoted PNT remainder for dyadic cancellation beats all iterated log powers and persists under integration. Recovered affine slope 2p/q adds real pole only, bounded interpolation discrepancy holomorphic on Re s>0. Nonreal residues unchanged. Bounded slope shift leaves maximum exponent with added one. Requires upper Banach errors <1/4.  
**Artifacts:** REVIEW.tsv row 167, FOUR/DENSITY.md §FOUR-130. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-168 | Paired feedback arithmetic clock**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-161 (checked). FOUR-155,119 use signs on integer parity q with v sampled at odd nodes. Two flips or two holds return the initial endpoint and give Z=8, opposite increments switch it and give 12. acquisition/edgeclock.py.  
**Artifacts:** REVIEW.tsv row 168, FOUR/PAIRCLOCK.md §FOUR-161. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-169 | Stability and exact inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-162 (checked). If ΔU→0 then the feedback traps R and signed E. Two signs initialize exact inverse. At both equality thresholds the hold residual lies in [-3.5,.5]. Enlarging by 1/8, the worst signed E changes in the three branches are −19/8,−1/2,−3/8 respectively. Inverse tested in acquisition/pairclock.py.  
**Artifacts:** REVIEW.tsv row 169, FOUR/PAIRCLOCK.md §FOUR-162. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-170 | RH iff even circuits eventually periodic**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-163 (checked). FOUR-116,117,120,162. RH forces all holds. Off RH sweep P bands with passage length at least constant/η. With |R| bounded the two move counts telescope to bounded difference per band, holds drift ≥1/2. Near 4l both signs force return to l, yielding unbounded silent runs even at p=1 by η=o(1). Independent upper bound open.  
**Artifacts:** REVIEW.tsv row 170, FOUR/PAIRCLOCK.md §FOUR-163. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-171 | Unsigned circuit retains full divisor**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-164 (checked). FOUR-117,125,162. Interpolate decoded cumulative state at odd u then put u=√x. Spacing 2 costs ≤sup|second derivative|/2. Bounded error is holomorphic after Mellin in Re s>0. Integrating (1−u)u^s gives reciprocal (s+1)(s+2), dyadic factor nonzero in strip. q differs from U/2 by bounded error.  
**Artifacts:** REVIEW.tsv row 171, FOUR/PAIRCLOCK.md §FOUR-164. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-172 | Activity in the complementary observations**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-165 (checked). On RH use FOUR-157,162 and alternating runs to force positive lower density in both odd classes. Run of like σ loses ≥17/27 each step from ≤37/27. Conversely every alternating segment contributes at most one to sums, whose max is Ω(J) via compact phase returns on a fixed logarithmic interval. Periodic transitions force convergent mean.  
**Artifacts:** REVIEW.tsv row 172, FOUR/PAIRCLOCK.md §FOUR-165. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-173 | Paired action replay and rounding controls**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-166 (corrected). Finite feedback replay matches pairclock.json, but rough operand scale is 100 in pairclock.py test list, 1000 in prose. acquisition/pairclock.py and mill.py give peaks 374712/25 and 4819/100 respectively. At k=3 the floored roots already differ. Keep 100 for original peak. Late 41269/10000 and 0,2,620 even defects unchanged.  
**Artifacts:** REVIEW.tsv row 173, FOUR/PAIRCLOCK.md §FOUR-166. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-174 | No adjacent pulses**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-167 (checked). FOUR-156,163. On RH parity arrivals track z with increments <1/2 and late upper 131/405. Off RH subtract integer ramp in each sweep band. Three late steps gain <1 and fifteen gain >1. First positions 3,8 by acquisition/pulsegap.json. In length n at most n/20+1 changes spoil at most 3 times that many constant quadruples, forcing 11 at full exponent.  
**Artifacts:** REVIEW.tsv row 174, FOUR/GAPCLOCK.md §FOUR-167. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-175 | Bias identifies complementary actions**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-168 (checked). On RH biased feedback has no −− and B_j is nearest parity j to z_{j−1}. For σ positive subtract one from E in [0,3/2), for negative add one to E in (−1,0). Thus 2(H_j−H_{j−2})=2+σ_j+σ_{j+1} including j=1 by convention. Same signs must be ++.  
**Artifacts:** REVIEW.tsv row 175, FOUR/GAPCLOCK.md §FOUR-168. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-176 | Exact critical spectrum after sparse edits**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-169 (checked). FOUR-165,168. Centered count equals v_{2J+1}+O(1) on RH. Partial summation leaves factor (1+2it), dilation contributes 2^(1+2it), matching the stated residue multiplier. Absolute tail uniform before averaging. Edits e(n)=o(n) cost sum e(n)/n²=o(log J), ordinary means follow distinct trace returns.  
**Artifacts:** REVIEW.tsv row 176, FOUR/GAPCLOCK.md §FOUR-169. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-177 | Pulse controls and file padding**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-170 (checked). Paired comparison truncated at true length 1446, rational arrival positions tested independently. acquisition/bias.py and pulsegap.py reproduced both JSON files including 8 unbiased misses, 289 direct events and 1,474 adjacent counts respectively for gains 3,60. Last gap endpoint 3+25·3+236·5+27·7=1447.  
**Artifacts:** REVIEW.tsv row 177, FOUR/GAPCLOCK.md §FOUR-170. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-178 | Exact envelope comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-201 (checked). Compare broken linear envelope areas against phase-sliced masses on Farey cells. acquisition/peaks.py, mixture.py with reduced balance.py import reproduced peaks.json, 498 words at 16. Midpoint exact by linear widths between cut crossings. If right height b<0 triangle fraction is a/(a−b).  
**Artifacts:** REVIEW.tsv row 178, FOUR/PEAKS.md §FOUR-201. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-179 | Sparse double lift**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-202 (checked). FOUR-117,125,186. H=ℓ³ makes H² sup|Δw| vanish. Double circular lift retains affine 2A+2Bk. Taking log power 7 suffices. Forecast slope quantization costs H·2^−b≤1/64, below half period. At √x affine drift adds only a real pole in Re s>0. Sampling misses o(1) variation so flag iff off RH.  
**Artifacts:** REVIEW.tsv row 179, FOUR/CYCLE.md §FOUR-202. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-180 | Designed rotation law**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-203 (checked). FOUR-175,186,191. Farey symmetric rounding resets each cycle. Triangular slope sweep has uniform law over eventual flag interval. Opposite raw pairs sum to 1, including ties by smaller denominator. Across joins raw variation O_G(ℓ^−2) precludes straddling fixed rationals. Integrating positive part 1−3a gives 1/6 on full range, zero centrally. FAREYWORD.md crossing count scales as 2c n³/π².  
**Artifacts:** REVIEW.tsv row 180, FOUR/CYCLE.md §FOUR-203. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-181 | Pilot recovery below half interval error**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-204 (checked). FOUR-202,203. Pilot flat buffers isolate one-sided perturbations and majority corrects late labels below 1/2 upper Banach density. Integer pilot total 3D±2. For even i<D floors differ by one and odd by zero, so D−2 alternating complementary positions. Splitting disagreements alternately costs ≤n/2+1 on every length n, showing sharpness.  
**Artifacts:** REVIEW.tsv row 181, FOUR/CYCLE.md §FOUR-204. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-182 | Pilot and lift controls**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-205 (checked). H=ℓ³ gives packet count ratio O(log ℓ/ℓ). Early value lift slips compatible with affine tail. acquisition/cycle.py and pilot.py reproduced six JSON/binary payload and lift files plus cycle.json and pilot.json. At k through 2854 peaks 5.999974 and 8.000069. 2466 checks per gain including exact ties.  
**Artifacts:** REVIEW.tsv row 182, FOUR/CYCLE.md §FOUR-205. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-183 | Near-complementary cycles**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-206 (checked). FOUR-203. Short gaps between integer ties force a constant rounded rational by capture. Average denominator ≤L, raw variation L/(2m)<1/(2LD). Without strict straddle all must equal average. Summing O(q+m/D) through L gives O(D^1.5), long gaps O(m/L). Agreements adjacent to ties only.  
**Artifacts:** REVIEW.tsv row 183, FOUR/EPOCHS.md §FOUR-206. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** high

**R-THREE-184 | Full messages at fixed rotation law**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-207 (checked). FOUR-202,203,206. Epoch ending at 2^(e²) dominates prefix. Nearest orientation decodes each bit in limit. Prior share O(2^(1−2e)) absorbs any fixed margin below half. Each odd multiple of 2^(i−1) revisits bit i. Alternating split of disagreements gives sharpness, no finite stopping guarantee.  
**Artifacts:** REVIEW.tsv row 184, FOUR/EPOCHS.md §FOUR-207. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-185 | Orientation distances**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-208 (checked). Compare complementary cycle templates at eight doubling levels, both public ranges. acquisition/epochs.py and epochs.json match. At ℓ=128 central 368 and full 122 agreements out of 65792, finite noncomplementarity retained.  
**Artifacts:** REVIEW.tsv row 185, FOUR/EPOCHS.md §FOUR-208. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-186 | Independent arithmetic estimate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-209 (context). FOUR-68,187 and proof_insert.md give implications only for eventual integer bound or one fixed balanced word power saving along unbounded indices. Off RH full exponent defeats each fixed saving, and signed S grows beyond N^1.5 along extrema. Rows for FOUR-68, scan_records.json give finite scale. Both independent estimates open.  
**Artifacts:** REVIEW.tsv row 186, FOUR/REPORT.md §FOUR-209. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** highest

**R-THREE-187 | Original resonance recurrence**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-210 (context). GAPWORD.md FOUR-172 necessary width allows equality in original half-gain record. For 37, first gap demands 1−3a≤2a, second 7a−1≤2a, forcing a=.2 exactly, likewise 73. No strict neighborhood. FOUR-177,180 change input.  
**Artifacts:** REVIEW.tsv row 187, FOUR/REPORT.md §FOUR-210. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-188 | Preliminary factorial capture**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-211 (checked). FOUR-180 precursor. Maximal factorial d!≤√j eventually includes each fixed denominator. Uniform capture radius ≥1/(2√j) dominates O(log² j/j) even across grid transitions. Error ≤1/(2d!) gives o(J) by Cesàro. Same guard keeps initial slopes legal. Superseded by bounded denominator rule.  
**Artifacts:** REVIEW.tsv row 188, FOUR/REPORT.md §FOUR-211. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-189 | Unsigned saturation precursor**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-212 (checked). FOUR-157,186,189. Unsigned saturation Lipschitz on real line, raw RH bound (5/27)/(1+5/27)=5/32. Zero beats any candidate >1/2 there, so two steps sum ≤1. Off RH sweeps through every interior slope with arbitrarily long residence, allowing irrational finite cover for each feasible word. PNT variation supplies capture. FOUR-185 restores signed information.  
**Artifacts:** REVIEW.tsv row 189, FOUR/REPORT.md §FOUR-212. Parent status Unconditional. Local control_outcome none returned.  
**Priority:** medium

**R-THREE-190 | Native expanded display truncation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-213 (checked). Parent FOUR_PULSE_RATIO at 128 bits, GEN5_LOG_EXPRESSION of log17−log9 completed. Display truncated, no control_outcome returned. FOUR/pulse_full_view.txt footer cuts at 12000 mid hash. Parsed 16769-byte pulse_full.json status COMPLETED, no verdict key. Historical control concerns console only.  
**Artifacts:** REVIEW.tsv row 190, FOUR/REPORT.md L277 and pulse_full_view.txt footer. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** low

**R-THREE-191 | Staged engine and menu provenance**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-214 (context). Staged 3.4.0 module and operation menu used after historical missing launcher module. sha256sum parent ../../reading/03_samcalc_v3_4.py and samcalc_v3_4.py both e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52. Launcher failure context only.  
**Artifacts:** REVIEW.tsv row 191, FOUR/REPORT.md §FOUR-214. Parent status Open / Diagnostic. Local control_outcome none returned.  
**Priority:** low

**R-THREE-192 | Repaired collision between two cascade experiments**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-215 (checked). FOUR-12 reconstructed cascade.py after FOUR-103–104 collision. Signed floor division preserved. replay/{terminal,volume_demo,determinant}.log and cascade.log byte matched parent JSON. acquisition/octave.py evaluate(15) equalled first 14 retained rows including every depth. No inference of overwritten bytes.  
**Artifacts:** REVIEW.tsv row 192, FOUR/REPORT.md §FOUR-215. Parent status Control / Failed-as-declared. Local control_outcome none returned.  
**Priority:** low

**R-THREE-207 | Pilot-free decoding of four cycle states**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-203,204,206. Public cycle boundaries, ℓ→∞. Two intrinsic intervals x=i/ℓ in [1.7,1.8],[2.1,2.2] recover orientation and central/full range eventually under substitutions of upper Banach density <1/2. Independent arbitrary states allowed.  
**Artifacts:** twins.md, twins.py, twins.csv. Python rational check, no native control_outcome returned. Shared via ./post.  
**Priority:** highest

**R-THREE-208 | Uniform signed ramp estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** For 1/8≤c≤1/2, m=64+ℓ², i≤m, rounded excess differs from ci²/(2m) by ≤3/2. Complete Farey gaps cancel under midpoint rounding.  
**Artifacts:** amplitude.md §208, amplitude_check.py, amplitude.csv. No control_outcome returned.  
**Priority:** high

**R-THREE-209 | Amplitude payload at fixed limiting law**  
**Status:** Unconditional  
**Summary & key equation(s):** R-THREE-207,208. Amplitudes c₀−a r³/m with integer 0≤a≤m/r⁴ and r=bit_length(ℓ) give log₂ m−O(log log m) bits per cycle, corrected eventually at upper Banach density below half.  
**Artifacts:** amplitude.md §209, shared via ./post. No control_outcome returned.  
**Priority:** highest

**R-THREE-210 | Additional phase coordinate**  
**Status:** Unconditional  
**Summary & key equation(s):** R-THREE-209 fixed positive orientation, c₀ fixed, θ grid spacing r/ℓ. Payload 3 log₂ ℓ−O(log log ℓ). Fixed lengths eventually balanced even at phase resets. Extra smoothing sections optional, superseded by seam lemma.  
**Artifacts:** amplitude.md §210, amplitude_check.py and amplitude_check.txt, gapresearch.txt (unsuccessful simple packing bound). No control_outcome returned.  
**Priority:** high

**R-THREE-211 | Finite terminal obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** For floor(v+dither) mod 2, even Δv→0 nondecreasing signals admit no universal finite terminal reconstruction modulo affine plus bounded under Banach zero errors. Fixed-height ramps become sparse errors at each temporary stage.  
**Artifacts:** diagonal.md §211, handoff ./post. No control_outcome returned.  
**Priority:** highest

**R-THREE-212 | Sharp envelope obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** R-THREE-211 defeats any prescribed o(n) envelope. Velocity bursts of odd duration give convex Δ²v→0 counterexamples at any prescribed o(n²) envelope. Each terminal block test cancels arbitrary affine offsets.  
**Artifacts:** diagonal.md §212. No control_outcome returned.  
**Priority:** high

**R-THREE-213 | Every sufficiently large fixed scale works**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-127–129 with λ=√2, Δ²v→0, upper Banach faults <1/4. For each sufficiently large fixed h the two-window graph gives Y_h(k)=v_k+affine+error ≤1 eventually, with onset depending on h.  
**Artifacts:** limits.md §213, analytic argument. No control_outcome returned.  
**Priority:** highest

**R-THREE-214 | Rate-free reconstruction with two limits**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-THREE-213 hypotheses, equivalence of Y_h modulo affine plus bounded is ∃B∀T finite LP feasibility. Least majority representative stabilizes to least member of the cofinite class.  
**Artifacts:** limits.md §214. One-limit question raised there resolved by R-THREE-215. No control_outcome returned.  
**Priority:** highest

**R-THREE-215 | Two limits necessary**  
**Status:** Unconditional  
**Summary & key equation(s):** For any fixed dither, even Banach zero errors obstruct a single pointwise limit of finite data rules with affine plus bounded output error on the R-THREE-211 class. Also for the two prescribed envelope classes of R-THREE-212. With R-THREE-214, exact depth two on the rate-free √2 channel.  
**Artifacts:** one_limit.md, handoff ./post. Uses Baire category on an explicit countable product. No control_outcome returned.  
**Priority:** highest

**R-THREE-216 | Recurring substitutions in finite rational chirps**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-123–125. Δ²v→0, ≤3 substitutions in every sufficiently late 53-window, or 30 in 251 at corresponding dither k²/p, gives exact affine-plus-bounded reconstruction. More budgets in masks.md.  
**Artifacts:** profile.cpp, profile{31,43,53,61,97,127,191,251}.txt, fine{53,127,251}.txt, hamming.py, hamming.txt. Preliminary coupled_explore.cpp inadequate for mixed adjacent errors, masked.cpp and masked.txt superseded by profile. No control_outcome returned.  
**Priority:** highest

**R-THREE-217 | Known local error margin replaces a curvature rate**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-129 and R-THREE-213. For known length M, ≤(1/4−ε)M substitutions per sufficiently late M-block and known rational ε>0, finite exhaustive certificate search terminates for a fixed scale h. No effective onset required.  
**Artifacts:** masks.md §217. No control_outcome returned.  
**Priority:** high

**R-THREE-218 | Every periodic dither admits odd multiplier ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** On Δ²v→0 signals with arbitrary fixed periodic offsets modulo two, a suitable odd m>1 gives v and mv indistinguishable with upper Banach faults strictly below 1/4. Even residues at 1/4±i/2 can differ.  
**Artifacts:** reflection.md §218. No control_outcome returned.  
**Priority:** highest

**R-THREE-219 | Exact reflected pair costs**  
**Status:** Unconditional  
**Summary & key equation(s):** For dither k²/p compare v and C−v. Split cost min_s Σ_r dist(r²−s,pℤ)/p². At p=53, 632/2809; at 251, 14997/63001.  
**Artifacts:** reflection.md §219, periodic.py and periodic.txt. No control_outcome returned.  
**Priority:** high

**R-THREE-220 | Exact rational denominator classification and bad loops**  
**Status:** Unconditional  
**Summary & key equation(s):** floor(v_k+a k²/p) mod 2, reduced a/p. Universal reconstruction modulo affine plus bounded on Δ²v→0 exactly for p=5 or p≥7 using R-THREE-221–222. Opposite winding gives noiseless collisions for 1,2,3,4,6.  
**Artifacts:** denominator.md, denominator_checks.py and denominator_checks.txt. Preliminary p=3 split ambiguity periodic_notes.md superseded by exact loops. Exploratory smallfreq.py, testfreq.py, testfreq.txt, winding.py, winding.txt, loop.py, loop46.py led to short.py and short.txt. No complete frequency search is assumed. No control_outcome returned.  
**Priority:** highest

**R-THREE-221 | Concordant increments**  
**Status:** Unconditional  
**Summary & key equation(s):** For good denominators every real slope pair has a strictly concordant increment at h=1 or 2. Otherwise 1≤(2gcd(p,2)+gcd(p,4))/p. Equality p=8 eliminated exactly.  
**Artifacts:** denominator.md §221, denominator_checks.py, denominator_checks.txt. No control_outcome returned.  
**Priority:** highest

**R-THREE-222 | Finite decoder by phase exclusions**  
**Status:** Unconditional  
**Summary & key equation(s):** Rational compatible off-diagonal tangents, concordance and compactness give finite separated patches. Within one patch a fixed rational drift has a forbidden phase interval. Three copies tolerate one substitution per sufficiently late L-window for some fixed L.  
**Artifacts:** denominator.md §222. period_profile.cpp and shortperiod.txt test the stronger direct mask bound at length 61, slack 1/128 and denominators 2–31. Failures at 5,7,8 show why single-window nearest-lift tests alone were insufficient. No control_outcome returned.  
**Priority:** highest

**R-THREE-223 | Exact criterion for every periodic dither**  
**Status:** Unconditional  
**Summary & key equation(s):** Periodic modulo two d. Every rational slope pair has a strict concordance iff universal reconstruction is possible on Δ²v→0. Negative case via order refinement of signed antipodal events. Positive case by R-THREE-222. Rational tables decidable.  
**Artifacts:** general.md, denominator.md. Shared via ./post. No control_outcome returned.  
**Priority:** highest

**R-THREE-224 | Bounded periodic decision**  
**Status:** Unconditional  
**Summary & key equation(s):** For a failing rational pair on a nonaffine periodic table, orders m,n of Pb,Pc modulo two agree, and m≤max(2,1/μ) for μ in table.md. For m>2, P(b+c) even.  
**Artifacts:** table.md §224, shared via ./post. No control_outcome returned.  
**Priority:** highest

**R-THREE-225 | Modular interval compression**  
**Status:** Unconditional  
**Summary & key equation(s):** Only P-smooth m>2 need testing after orders one and two. Each base pair tests a length |S| interval against a grid of spacing gcd(m,2)/m.  
**Artifacts:** table.md §225, tables.py direct comparison and tables.txt. No control_outcome returned.  
**Priority:** high

**R-THREE-226 | Minimum dither period four**  
**Status:** Unconditional  
**Summary & key equation(s):** Period three would require three adjacent cyclic differences in separate open thirds, impossible by their integer sum. (0,0,0,1/3) succeeds.  
**Artifacts:** binary.md §226, tables.py and tables.txt. No control_outcome returned.  
**Priority:** highest

**R-THREE-227 | Exact classification for two offsets**  
**Status:** Unconditional  
**Summary & key equation(s):** Least period P and label distance δ modulo one. Pass iff P≥4, δ>1/P, excluding δ=1/2 at P=4 and complementary P=6.  
**Artifacts:** binary.md §227, binary.py and binary.txt. Integer lag tests on all exceptional cells. No control_outcome returned.  
**Priority:** highest

**R-THREE-228 | Positivity of Banach error tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** R-THREE-223 criterion also decides positive upper Banach tolerance β. At ε=r/(1000W) long affine disagreement sweeps translated exclusions, permitting one-radius experts. Two limits suffice, finite with supplied schedule.  
**Artifacts:** banach.md, general.md, limits.md. No control_outcome returned.  
**Priority:** highest

**R-THREE-229 | Universal periodic loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Every period P has β≤1/4−1/(π²√P), by choosing a linear correction to reflected input via Parseval.  
**Artifacts:** asymptotic.md §229, shared via ./post. No control_outcome returned.  
**Priority:** highest

**R-THREE-230 | Compulsory mismatch transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** If uniform long affine compulsory disagreement at fixed slack ≥mean D−E−o(1), β≥1/4−E/2. Two scales, fixed experts or supplied schedule.  
**Artifacts:** asymptotic.md §230. No control_outcome returned.  
**Priority:** high

**R-THREE-231 | Quadratic loss exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Dither a(r²/P−r), gcd(a,P)=1, deficit from 1/4 exactly P^(−1/2+o(1)) by smoothed Fourier comparison and R-THREE-229.  
**Artifacts:** asymptotic.md §231. No control_outcome returned.  
**Priority:** highest

**R-THREE-232 | Rational table construction**  
**Status:** Unconditional  
**Summary & key equation(s):** A rational grid of period P realizes deficit O(√(log P/P)) via six-power union bound and conditional expectation.  
**Artifacts:** asymptotic.md §232. No control_outcome returned.  
**Priority:** high

**R-THREE-233 | Concrete 24 percent guarantee**  
**Status:** Unconditional  
**Summary & key equation(s):** P=119300 first period passing natural-log R-THREE-232 estimate for β≥.24, K=2362. Full table not generated.  
**Artifacts:** asymptotic.md §233, period_cert/{119250,119300}{,eval}.{json,submitted.json,view}. GEN5_LOG_EXPRESSION THREE_PERIOD_119250 and THREE_PERIOD_119300 returned EXACT_LOG_EXPRESSION, GEN5_LOG_EVALUATE THREE_PERIOD_119250_EVAL and THREE_PERIOD_119300_EVAL returned CERTIFIED_LOG_EVALUATION POSITIVE and NEGATIVE respectively. Duck 2.3.5 core 0.11.3, 192 bits. No control_outcome returned.  
**Priority:** high

**R-THREE-234 | Metric characterization**  
**Status:** Unconditional  
**Summary & key equation(s):** Failure iff D(d_i−d_k+l(i−k)/P)≤D(j(i−k)/P) for some l,j and all i,k, D=distance to integers. Only orders 1,2 are needed. Supersedes longer search of R-THREE-224–225.  
**Artifacts:** lipschitz.md §234. No control_outcome returned.  
**Priority:** highest

**R-THREE-235 | Quadratic-time exact suitability test**  
**Status:** Unconditional  
**Summary & key equation(s):** At least increment period R normalize drift and test unit lags h. Failure iff one lag places every normalized difference within 1/R of a single R-grid point.  
**Artifacts:** lipschitz.md §235, metric.py and metric.txt cross-comparing to tables.py. No control_outcome returned.  
**Priority:** highest

**R-THREE-236 | Failure volume of continuous random tables**  
**Status:** Unconditional  
**Summary & key equation(s):** Independent uniform offsets modulo one, repeated P sites. Failure probability ∼Pφ(P)/2 · (2/P)^(P−1) √(6/(πP)) by a cyclic sum constraint and exponentially small intersections.  
**Artifacts:** volume_random.md, handoff ./post. No control_outcome returned.  
**Priority:** high

**R-THREE-237 | Finite-grid period collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** For D equally spaced offsets mod one, any failing table has least increment period R≤2D sharp. Preliminary offset period cap 2D² sharpened in R-THREE-239.  
**Artifacts:** finite_grid.md §237. No control_outcome returned.  
**Priority:** highest

**R-THREE-238 | Exact counts on fixed alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive increment counts b_D(R,s) give failure probability D^(1−P) times a bounded periodic function of P. Only constant words fail for prime P>2D.  
**Artifacts:** finite_grid.md §238, histogram.py and histogram.txt, D=2,3,4 and P≤8 direct comparisons. No control_outcome returned.  
**Priority:** high

**R-THREE-239 | Largest bad offset period**  
**Status:** Unconditional  
**Summary & key equation(s):** Largest failing least period modulo one is D(2D−1). D zero steps then D−1 steps of 1/D repeated attains it. Equality R=2D for increments forces no drift.  
**Artifacts:** finite_grid.md §239. No control_outcome returned.  
**Priority:** highest

**R-THREE-240 | Short denominator derivation**  
**Status:** Unconditional  
**Summary & key equation(s):** Reduced quadratic offsets have increment period R=p/gcd(p,2). All unit-lag displacements cover an R-grid, too wide for failure at R≥4. This rederives R-THREE-220 directly.  
**Artifacts:** margin.md §240 and lipschitz.md §235. No control_outcome returned.  
**Priority:** highest

**R-THREE-241 | Exact distance to the failure set**  
**Status:** Unconditional  
**Summary & key equation(s):** Periodic calibration perturbations measured modulo one. Integer difference constraints decide whether some failed table is within η of a rational period-P design. Real lifts suffice after absorbing any unit winding.  
**Artifacts:** margin.md §241, margin.py. No control_outcome returned.  
**Priority:** high

**R-THREE-242 | Quadratic calibration distance approaches one half**  
**Status:** Unconditional  
**Summary & key equation(s):** Reduced quadratic period P. The nearest failed table has distance ≥1/2−O(P^−1/4(Σ_{u|P} u^−1/2)^1/2) by periodic tent functions and complete quadratic lag sums.  
**Artifacts:** margin.md §242, shared via ./post. No control_outcome returned.  
**Priority:** highest

**R-THREE-243 | Calibration controls**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact distance 1/24 for (0,0,0,1/3), 1/10 for the period-five half offset. Quadratic checks p=2 through 18 with nearest failed witnesses.  
**Artifacts:** margin.md §243, margin.py, margin.txt, metric.py. No control_outcome returned.  
**Priority:** high

**R-THREE-244 | Cubic projection improves the universal period loss**  
**Status:** Unconditional  
**Summary & key equation(s):** 1/4−β(d)≥9(1−√gcd(3,P)/27)/(16π√P) by first/third harmonic projections and Parseval. Supersedes R-THREE-229 constant. Hence 24% requires P≥282.  
**Artifacts:** asymptotic.md §244. No control_outcome returned.  
**Priority:** high

**R-THREE-245 | Independent exact classification controls**  
**Status:** Unconditional  
**Summary & key equation(s):** The increment metric implementation and direct finite sign tests agree on 12882 normalized tables. Checked the classifications on 6858 reduced quadratic and 48180 binary-label inputs. Three nearest-failure radii matched direct breakpoint-grid searches.  
**Artifacts:** crosscheck.py, crosscheck.txt. Python independent integer checks. No control_outcome returned.  
**Priority:** high

**R-THREE-246 | Independent outer mask audit**  
**Status:** Unconditional  
**Summary & key equation(s):** All eleven R-THREE-216 cutoff triples matched by independent signed endpoint floors with no common shift symmetry reduction. At p=251, A=64,B=2048,E=30, 14490752 eligible unordered pairs with diagonal among 8590000128.  
**Artifacts:** masks.md final section, mask_audit.cpp and mask_audit.txt, g++ 13.3.0 C++17 OpenMP 3 threads. No control_outcome returned.  
**Priority:** high

