**F115-36 | Universal signed trit optimum**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For any n≥1 trits and d≥1 signed permutation readings, repetitions allowed, simultaneous optimal worst gap for s survivors is 3^floor(n(s−1)/d). Replace s by s−2b for b gross faults when s>2b.   
**Artifacts:** REPORT.md F115-36, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, anycode.py, prefix.py, universal.py, rotations.py, outbox.jsonl line 12 (HANDOFF.md), outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-174 | Exact ordered game for all lie budgets**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Adaptive binary thresholds, fresh integer allowance b≥1. Optimal worst depths 3b+2 for m=3..4, 3b+3 for m=5..7, 3b+4 for m=8..12, 3b+5 for m=13..15 by 185 and 187. No lies costs ceil(log₂ m).   
**Artifacts:** REPORT.md F115-174, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** highest

**F115-176 | Exact limiting offsets**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For any fixed integer vector x on m≥3 ordered items, T(x+b)=3b+F(x) eventually. Keep negatives, start at top three sum plus two, iterate the two-sided threshold recurrence.   
**Artifacts:** REPORT.md F115-176, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-177 | Finite clipping theorem**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 176, F minus top-three bound is antitone in distances from third largest on every marked order region. Finite minimal elements guarantee a common clipping depth.   
**Artifacts:** REPORT.md F115-177, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-159 | Noisy adaptive thresholds**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Any strictly positive prior on ordered trit words. Independent flip η in (0,1/2), target posterior error δ in (0,1/2), integer K≥2. Retain all prefix masses. Mean query bound (H/C+D/c)/(1−K^(−2)) and mean expansions ≤nK with constants in 159.   
**Artifacts:** REPORT.md F115-159, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** highest

**F115-168 | Pivot and two flanks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For any m≥2 ordered items and b≥0 lies, keep every weight (8/9)^(3e) even beyond budget, split nearest half. Worst comparisons ≤3b+ceil(log_(9/8) m).   
**Artifacts:** REPORT.md F115-168, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, outbox.jsonl line 40 (HANDOFF.md)  
**Priority:** highest

**F115-28 | Universal erasure optimum**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Keep leader and wrapped digits positive, negate those between. Worst gap after r arbitrary omissions is M^(d−r−1) for every 0≤r<d with M=3^k. Optimal among signed block permutations.   
**Artifacts:** REPORT.md F115-28, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** highest

**F115-33 | Sharp simultaneous fault tolerance**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed cyclic readings of d radix M=3^k blocks with s survivors and ≤b arbitrary faulty survivors, sharp worst-case integer good error radius (M^(s−2b−1)−1)/2 for s>2b. Otherwise impossible.   
**Artifacts:** REPORT.md F115-33, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** highest

**F115-156 | Retain unresolved prefixes**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Any positive n-trit posterior in signed reading order with child masses. For integer K≥2 and noiseless threshold replies mean queries ≤(H_bits+2)/(1−1/K²), mean expansions ≤nK.   
**Artifacts:** REPORT.md F115-156, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, samcalc_v3_0.py, outbox.jsonl line 36 (HANDOFF.md)  
**Priority:** highest

**F115-115 | Inverse design of a growth rate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 114 every 1<λ<2 occurs at β=B=1/2+Σ b_i/3^i for greedy base-λ expansion b of one. Continuous monotone rate with endpoint limits 1,2.   
**Artifacts:** REPORT.md F115-115, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**F115-126 | Every fixed miss and switch count**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 125, j≥1 fixed, count asymptotic to λ^n n^j L^j ((S+A)^j−(S−A)^j)/j! with switch and stay weights from the renewal distribution. Odd powers of A distinguish switches.   
**Artifacts:** REPORT.md F115-126, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, outbox.jsonl line 30 (HANDOFF.md)  
**Priority:** highest

**F115-133 | Scalar determinant pair**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 132, G_n=n[t^n]log(Q_−/Q_+), both polynomials from one orbit in O(n) arithmetic operations at fixed z. Special cases at two endpoint cuts.   
**Artifacts:** REPORT.md F115-133, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**F115-143 | Recurrence dichotomy for every fraction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. For fixed real 0≤β≤3/2 and symmetric radius floor(β·3^(n−1)), length recurrence with polynomial coefficients in n,z exists iff β rational iff bivariate series rational.   
**Artifacts:** REPORT.md F115-143, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, renewal.py, renewal.txt, outbox.jsonl line 33 (HANDOFF.md)  
**Priority:** highest

**F115-149 | Posterior experiment selection**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Uniform trits, one binary test per site from four rational bands, independent 3/4 accurate reports all yes. Two weighted passes give every prospective band mass and trit marginal. Nearest half maximizes one-step binary information.   
**Artifacts:** REPORT.md F115-149, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-60 | Count every explanation**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Signed readings with individual integer bands, omitted sites allowed. Four-trit gross example gives counts 0,1,0,6,74 by number of misses.   
**Artifacts:** REPORT.md F115-60, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-69 | Carry detection by bounded sums**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. For arbitrary integer combinations of equal-length balanced trit words, signed cyclic channel totals all fit the original width iff every raw column fits. Four-trit example detects hidden −2.   
**Artifacts:** REPORT.md F115-69, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**F115-76 | Grouped erasure theorem**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. d=tm balanced radix M blocks, t,m≥2, t−1 erasures. For p≥1 with Q=M^p≥h=d−t the sharp minimum surviving power sum is Q^h+t Σ Q^j over h−m+1..h−1. Grouped construction also attains max norm M^h.   
**Artifacts:** REPORT.md F115-76, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** highest

**F115-129 | All coefficients from greedy bits**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. At β=1/2+Σ b_i/3^i with binary b starting in one, all shifts ≤b, not eventually all ones, exact log ratio for G_n using f=Σ b_i t^i. Includes both plateau endpoints.   
**Artifacts:** REPORT.md F115-129, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** highest

**F115-140 | Every order in the extreme limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. For 139 with n/3^k bounded above and away from zero as k grows, bounded complex u and fixed order J, log series has error O(n k^J 3^(−k(J+1))+k(2/3)^n).   
**Artifacts:** REPORT.md F115-140, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** highest

**F115-79 | Six states for every alternating spectrum**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Even n=2m≥4, signed trit readings, alternating inclusive bands [floor(3^n/12),3^(n−1)] and [−3^(n−2),3^(n−2)]. Reflected sixth-order matrix transfer plus explicit boundary terms gives every mismatch count.   
**Artifacts:** REPORT.md F115-79, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-97 | Rare misses at symbolic length**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Centered [floor(−3^n/4),floor(3^n/4)] at every signed channel. For fixed j≥1 exactly j misses have polynomial count of degree 2j at n≥j+5, leading 2^(j+1)/(2j)!.   
**Artifacts:** REPORT.md F115-97, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** highest

**F115-146 | Near-rational compression**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For 145 round nearby cuts to a fixed even q grid under integer tolerance T≥0. With u unmoved interior cuts, O(q+u) cells per layer. Repair changed words and aligned exclusions exactly.   
**Artifacts:** REPORT.md F115-146, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** highest

**F115-03 | Endpoint inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Known n≥1, balanced trits, unit endpoint pulse. D=3^(n−1)X+Y determines every digit via centered remainder.   
**Artifacts:** REPORT.md F115-03, fold.py, fold.txt, outbox.jsonl, GUIDE.md, samcalc_v3_0.py, outbox.jsonl line 3 (HANDOFF.md)  
**Priority:** highest

**F115-13 | Optimal signed block readings**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d blocks of k balanced trits, d,k≥1, promote each block in turn, negate earlier blocks and keep the rest in index order. Exact maximum-norm minimum gap L=3^((d−1)k).   
**Artifacts:** REPORT.md F115-13, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 5 (HANDOFF.md), outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**F115-04 | Interior pulse inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For a known n-trit word length and unit pulse at j the product difference recovers exactly mirror sums and unpaired trits. Outer sum is determined by residue mod 3 and size.   
**Artifacts:** REPORT.md F115-04, fold.py, fold.txt, samcalc_v3_0.py  
**Priority:** highest

**F115-06 | Sharp separation**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For the same balanced trit model m=min(j,n−1−j), h=n−2m−1. Minimum nonzero gap is 3^m times 2 if h≤1 and 4 otherwise.   
**Artifacts:** REPORT.md F115-06, fold.py, fold.txt, samcalc_v3_0.py  
**Priority:** highest

**F115-09 | Endpoint optimality**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For n≥2, equal absolute error and unit pulses, the endpoint pair attains the same maximum-norm distances as all sites.   
**Artifacts:** REPORT.md F115-09, dual.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 4 (HANDOFF.md)  
**Priority:** highest

**F115-10 | Sharp endpoint pair distance**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Unit pulses at both endpoints of a balanced word of length n≥4 give exact maximum-norm minimum distance 4(3^(n−1)+1). Lengths two and three give 4 and 30.   
**Artifacts:** REPORT.md F115-10, dual.py, dual.txt, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 4 (HANDOFF.md)  
**Priority:** highest

**F115-11 | Six candidate recovery**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For model 09, errors strictly below half minimum distance permit recovery from six consecutive integer candidates.   
**Artifacts:** REPORT.md F115-11, dual.py, dual.txt, fold.py, samcalc_v3_0.py, outbox.jsonl line 4 (HANDOFF.md)  
**Priority:** highest

**F115-14 | Upper bound for every permutation**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. With d permutations of the same 3^(dk) consecutive integer values, d,k≥1, the gap cannot exceed L. Sharp independent integer error radius (L−1)/2.   
**Artifacts:** REPORT.md F115-14, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 5 (HANDOFF.md), outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**F115-15 | Quadratic decoder**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For 13 with integer errors of magnitude at most (L−1)/2, eliminating both diagonals of the first ambiguous pair one corner each fixes at least one block per pass. O(d²) integer operations.   
**Artifacts:** REPORT.md F115-15, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**F115-17 | Exact cycle criterion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed permutations of d equal balanced trit blocks, one positive leader each after normalization, optimal spacing iff every first-other cycle on every subset has product of negated signs −1.   
**Artifacts:** REPORT.md F115-17, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 7 (HANDOFF.md)  
**Priority:** highest

**F115-19 | Five-block obstruction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 17 the lower orders 1234,0234,4301,0412,1302 have incompatible parity constraints. Appending blocks preserves failure. Minimal d=5 by 20.   
**Artifacts:** REPORT.md F115-19, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 8 (HANDOFF.md)  
**Priority:** highest

**F115-21 | Optimal unequal trit partition**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For n balanced trits and 1≤d≤n signed digit permutations, exact optimal spacing 3^(n−ceil(n/d)).   
**Artifacts:** REPORT.md F115-21, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** highest

**F115-22 | Mixed radices**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d independent centered blocks with odd radices ≥3, optimal signed whole-block order distance is product of radices divided by maximum radix, quadratic recovery below half distance.   
**Artifacts:** REPORT.md F115-22, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** highest

**F115-24 | Sharp simultaneous erasure law**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d≥2 cyclic readings of d blocks radix M=3^k, k≥1, worst gap after r=1..d−1 erasures is M^(d−r−1), optimal among signed block orders.   
**Artifacts:** REPORT.md F115-24, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** highest

**F115-25 | Recover from surviving rotations**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For 24 and integer errors strictly under half gap, centered jumps after largest gap recover first error by rounding in O(d) block updates.   
**Artifacts:** REPORT.md F115-25, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** highest

**F115-29 | Affine interval recovery**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 28 with integer errors below half gap, ≤4 branches after any positive number of omissions. With complete data the length p prefix chain has ≤p+1 branches.   
**Artifacts:** REPORT.md F115-29, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** highest

**F115-34 | Sparse fault decoder**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. In 33 with b≥2 the b+1 round-robin columns have a clean column, at most two candidates each, O(d(b+1)) integer work. One fault with no erasures uses O(d²) in this implementation.   
**Artifacts:** REPORT.md F115-34, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** highest

**F115-37 | Arbitrary width rotation profile**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d positive-width blocks the signed cyclic worst gap after retaining s is the minimum product of s−1 consecutive cyclic radices. Balanced widths attain 36 for d≤n.   
**Artifacts:** REPORT.md F115-37, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 12 (HANDOFF.md), outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-38 | More readings than digits**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d=qn+v, q≥1, 0≤v<n, q copies of signed rotations plus v evenly distributed anti-periodic readings attain 36 via a consecutive strong run in the auxiliary family.   
**Artifacts:** REPORT.md F115-38, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-41 | Polynomial decoder for all channel counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 36, known n, s>2b and integer errors below half adjusted gap, affine jumps and bounded omissions suffice. Baseline small-K search superseded by 43.   
**Artifacts:** REPORT.md F115-41, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, baseline.txt, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-43 | Linear prefix list**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 36 with d>n, c=r+2b<d and 2≤K=ceil(n(c+1)/d)≤5, only O(n) trit prefixes survive each depth under signed-copy interval filtering. Replaces one search regime of 41.   
**Artifacts:** REPORT.md F115-43, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, prefixcheck.py, prefixcheck.txt, samcalc_v3_0.py  
**Priority:** highest

**F115-48 | Five-symbol reduction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed equal block readings in odd radix M≥3 all-threshold failure has a witness over 0,±1,±(M−1) and transfers between radices.   
**Artifacts:** REPORT.md F115-48, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-49 | A carry escapes every unit test**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Six equal blocks first permit simultaneous unit-difference success but full erasure failure. At M=3 the fourth threshold falls from 9 to 8. Witness (1−M,−1,1,0,0,0) works for every odd M≥3.   
**Artifacts:** REPORT.md F115-49, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-51 | Six-block Latin census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Over 9408 reduced orders, normalized signs as in 50, 89007 signed designs pass unit tests and 86895 are fully optimal. 30 orders have exactly six fully compatible normalized signings, ruling out a purely linear parity description.   
**Artifacts:** REPORT.md F115-51, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-52 | Small-support obstruction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. After all unit tests pass, failure at kth largest threshold in a Latin design requires 3≤support≤k−1 in the reduced alphabet. First three thresholds suffice on unit tests alone.   
**Artifacts:** REPORT.md F115-52, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-57 | Fixed survivor precision**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed cyclic readings with maximal surviving gap h, H=M^(d−h), gap in [H(1−M^(−h)),H]. Upper equality iff h=1, unique longest gap or exactly two nonadjacent longest gaps.   
**Artifacts:** REPORT.md F115-57, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** highest

**F115-58 | Three-state gap compression**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 57 a sub-H witness needs active longest gaps only, with same or opposite orientations and odd opposite count. At most 3^m assignments for m maxima.   
**Artifacts:** REPORT.md F115-58, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** highest

**F115-61 | Band inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. For F115-36 signed orders an inclusive integer reading band maps to at most three anti-periodic coordinate intervals per observation.   
**Artifacts:** REPORT.md F115-61, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-62 | Reflected paths**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. On n balanced trits, interval tests in anti-periodic coordinates give a bijection between words and reflected paths after two turns of half-integer cut refinement.   
**Artifacts:** REPORT.md F115-62, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-63 | One packed mismatch polynomial**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Under 62, d signed observations, z=3^(n+1) separates all mismatch counts in O(n(n+d)^2) integer updates. Minimum-cost paths give nearest words.   
**Artifacts:** REPORT.md F115-63, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-66 | All ambiguous pairs**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Signed single-trit rotations and individual distance thresholds admit exact unordered pair counting by reflected paths weighted by 3−|x| per difference digit x.   
**Artifacts:** REPORT.md F115-66, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 18 (HANDOFF.md)  
**Priority:** highest

**F115-67 | Polynomial mask distance**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. For 57 the grouped difference graph decides a candidate gap in O(p² log(p+1)) integer operations for p survivors. Binary search takes O(dk) decisions.   
**Artifacts:** REPORT.md F115-67, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 16 (HANDOFF.md)  
**Priority:** highest

**F115-70 | Sharp reading count and amplitude bounds**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. F115-17 designs with odd M, H=M^(d−1), J=(H−1)/(M−1) and nonzero integer vector of peak v give reading peak between vH−(v−1)J and v(H+J). Minimum d signed range tests.   
**Artifacts:** REPORT.md F115-70, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**F115-71 | Exact compatible-pair counts**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. F115-17 ternary designs have (7^d−3^d)/2 unordered distinct compatible pairs at half range, 2d·3^(d−1) at first contact H.   
**Artifacts:** REPORT.md F115-71, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**F115-81 | Native quartic recurrence**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Under 79 subtracting a telescoping cost reduces the matrix to T+zK. GEN3_PARAMETRIC_CHARPOLY FOUR_SIX gives x² times a quartic recurrence for transformed nominal mismatch counts starting at m=2.   
**Artifacts:** REPORT.md F115-81, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-82 | Full spectrum via parity extraction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 79 and 81, convolution parity halving retrieves length m in logarithmically many fixed-degree products with growing integer widths and base 3^(n+1).   
**Artifacts:** REPORT.md F115-82, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-83 | Exact nearest count**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 79 minimum m−1 misses. Number m+u_m for m≥3, u_3,u_4,u_5=1,5,22 and cubic characteristic x³−5x²+3x+3. At m=2 there are three. At n=100000 count has 101532 bits.   
**Artifacts:** REPORT.md F115-83, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-84 | Exact two moments**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Uniform source under 79. Mean 55m/36−11m/(4·9^m). Second raw moment (55m/36)²+1283m/5184+3/128+(−1112m²+546m+253)/(128·9^m). Twelve exact initial checks with recurrence.   
**Artifacts:** REPORT.md F115-84, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-85 | Gaussian miss-count limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Uniform words under 79. Center by 55m/36 and divide by √(1283m/5184) for standard normal limit by analytic simple-root dominance.   
**Artifacts:** REPORT.md F115-85, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-87 | Compile a rational band schedule**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For signed cyclic trit readings, any fixed finite menu of floor endpoints α·3^n, β·3^n with rational α,β has finite prefix and suffix scans. Periodic schedules have rational bivariate generating functions.   
**Artifacts:** REPORT.md F115-87, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** highest

**F115-89 | One-point polynomial recurrence certificate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Given period transfer dimension D, check D consecutive residuals at one integer radix above an explicit coefficient bound. Exact centered recurrence order seven from offset two, 100 checks with 112-trit slots.   
**Artifacts:** REPORT.md F115-89, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** highest

**F115-91 | Ternary staircase near first contact**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. n trits H=3^(n−1), δ integer from 0 to floor(3^(n−1−floor(n/3))/2). Exactly 1+2nC(δ) words fit signed cyclic radius H+δ, where C counts 0/1 ternary integers through δ.   
**Artifacts:** REPORT.md F115-91, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** highest

**F115-92 | Full cyclic mismatch law**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For 1≤p≤n at radius H+floor(3^(n−p)/2), gap ≥p separates accepted switches. Polynomial 1+P_n(2+z,1−z)−P_n(2−z,z−1), P_n Newton sums of x^p−a x^(p−1)−b.   
**Artifacts:** REPORT.md F115-92, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** highest

**F115-96 | Arbitrary threshold crossover**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For 0≤δ≤floor(H/2), μ=n C(δ)/2^n→λ finite, count divided by 2^n tends to 2 sinh λ with explicit error. Uniform accepted word switch count at positive λ tends to odd-conditioned Poisson.   
**Artifacts:** REPORT.md F115-96, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt  
**Priority:** highest

**F115-98 | Entire crossover for rare misses**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. In 97 F_n(z/n²) converges locally uniformly to 2 cosh(√(2z))−1.   
**Artifacts:** REPORT.md F115-98, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** highest

**F115-99 | Alternating all-miss capacity**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. In 97 exactly two words miss all bands for odd n≥3, versus 2·2^(n/2)−2n for even n≥2.   
**Artifacts:** REPORT.md F115-99, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** highest

**F115-101 | Alternating recurrence certificate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For the repeated pair in 79 the compiled dimension 400 certifies an order-seven recurrence from pair offset two using 822-trit slots and 400 residuals.   
**Artifacts:** REPORT.md F115-101, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, alternating.json, samcalc_v3_0.py  
**Priority:** highest

**F115-102 | One-miss staircase**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Signed cyclic readings, n≥2 trits H=3^(n−1), floor(H/2)≤R≤floor(5H/6). Exactly 2n words per allowed run length. Length one always works, l≥2 enters at 2H/3+(3^(l−2)−1)/2.   
**Artifacts:** REPORT.md F115-102, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 26 (HANDOFF.md)  
**Priority:** highest

**F115-103 | Fibonacci miss counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2, 1≤g<n at R=H−ceil(H/(2·3^g)) one miss gives 2n times the number of compositions of spans 0..n−1 with parts ≤g.   
**Artifacts:** REPORT.md F115-103, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 26 (HANDOFF.md)  
**Priority:** highest

**F115-104 | Complementary Newton sums**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 103 all miss counts follow 1+P_n(2+z,z−1)−P_n(2−z,z−1) with root exponent g+1 as in 92.   
**Artifacts:** REPORT.md F115-104, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** highest

**F115-107 | Sparse run formula**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2 at R=2H/3 or plus floor(±H/(2·3^(g+1))) with 1≤g≤n−2, formula via log ratio of two sparse polynomials gives j misses using arithmetic count bounded in j alone.   
**Artifacts:** REPORT.md F115-107, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** highest

**F115-108 | Two distinct scaling powers**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 107 with g/n tending to α in (0,1), fixed j≥1, powers n^(2j) above and n^(2j−1) below have explicit simplex constants. Exact center has lower power.   
**Artifacts:** REPORT.md F115-108, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** highest

**F115-111 | Exact suffix counter**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For signed cyclic n≥2 trits, H=3^(n−1), floor(H/2)≤R<H, count one miss by binary-trit ceiling, suffix failure links and wrapped comparison in O(n²) transitions.   
**Artifacts:** REPORT.md F115-111, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt  
**Priority:** highest

**F115-113 | Four fixed-miss regimes**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For signed cyclic n trits H=3^(n−1) R=floor(βH), fixed j≥1, counts have powers j, 2j−1, 2j on [1/2,2/3), {2/3}, (2/3,5/6], then exponential to β<1.   
**Artifacts:** REPORT.md F115-113, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**F115-114 | Common exponential rate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 113 with 5/6≤β<1 nth roots converge to λ where Σ λ^(−i)=1 over zero positions of the least infinite binary word with every ternary suffix ≥1−β.   
**Artifacts:** REPORT.md F115-114, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**F115-116 | Every plateau endpoint**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 115 plateau iff greedy expansion terminates. Left endpoint repeats last-one-lowered block. Golden ratio on [7/8,17/18], rate locally constant outside a null set.   
**Artifacts:** REPORT.md F115-116, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** highest

**F115-120 | Exact renewal at design point**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 115, at B the one-miss count is 2n times the count of compositions of totals ≤n−1 with parts in the one positions of b. Finite greedy test by strict suffix order.   
**Artifacts:** REPORT.md F115-120, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** highest

**F115-121 | Finite count anywhere on a plateau**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 116 with final one at m use 120 and replace the final m-block contribution by prefix rank at cap 1/2+3^m(β−B).   
**Artifacts:** REPORT.md F115-121, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** highest

**F115-122 | Second staircase in the leading factor**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 121, ρ=1/λ, M=Σ d b_d ρ^d. Count divided by 2nλ^n tends to (1−ρ^m+ρ^m F(cap))/((λ−1)M) for explicit independent renewal-block distribution F. Nonterminating designs have numerator one.   
**Artifacts:** REPORT.md F115-122, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** highest

**F115-127 | Rare misses with positional limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 126, λ^(−n)G_n(z/n) tends locally uniformly to exp(L(S+A)z)−exp(L(S−A)z). Positive real z gives independent Poisson stays and odd-conditioned switches. Uniform positions at fixed j.   
**Artifacts:** REPORT.md F115-127, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, outbox.jsonl line 30 (HANDOFF.md)  
**Priority:** highest

**F115-130 | Recovering design and algebraic boundary**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 129 one-miss sequence determines b. Bivariate length series rational for eventually periodic b and transcendental otherwise. Extended by 143.   
**Artifacts:** REPORT.md F115-130, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** highest

**F115-132 | One cut for arbitrary symmetric radius**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Signed cyclic readings, n≥1, H=3^(n−1), 0≤R≤floor(3H/2) integer. Reflected trace on a ternary interval partition counts all misses, with one forward cut orbit plus reflection.   
**Artifacts:** REPORT.md F115-132, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**F115-135 | Fast reflected trace**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 133, parity extraction uses logarithmically many rounds of truncated convolution. At z=0 O(n log n) bits for coefficient arrays per round.   
**Artifacts:** REPORT.md F115-135, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**F115-136 | Extreme readings**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Uniform independent trits, D=floor(x·3^n/n) for fixed x>0, R=floor(3^n/2)−D. Misses tend to Poisson(2x). Normalized ceiling deficit tends to exponential of rate two.   
**Artifacts:** REPORT.md F115-136, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** highest

**F115-137 | Second-order rare law**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 136 the PGF at 1+u has relative correction (2xu)²(V−1/2)/n, V=−log₃ n+O_x(1) from explicit interval overlaps, remainder O((log n/n)²) for bounded complex u.   
**Artifacts:** REPORT.md F115-137, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** highest

**F115-139 | Two sparse pattern polynomials**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 132 for D=3^(n−k) below ceiling, 2≤k≤n, z=1+u, Q_−=1+ut^(k−1), Q_+=1−3t−ut^(k−1)(1−t).   
**Artifacts:** REPORT.md F115-139, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** highest

**F115-145 | Single-turn partitions**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For arbitrary integer bands in F115-61 place the cut after h at (h+1/2)/3^n. It expires within n steps. O(d+1) cells per phase for d bands.   
**Artifacts:** REPORT.md F115-145, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** highest

**F115-147 | Orbit repairs**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For 146 with a schedule of period p dividing n and bounded tests per site, shifted scores update at only p sites, O(n) site updates per candidate orbit.   
**Artifacts:** REPORT.md F115-147, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, compact.py, make_compact.py, compactcheck.py, compactcheck.txt, compare_spectrum.txt, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** highest

**F115-150 | Exact weighted unranking**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 149, rank in [0,Z) selects a word and entire weight interval using continuation dot products in O(n) operations for fixed compiler. Uniform rank samples the posterior.   
**Artifacts:** REPORT.md F115-150, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-152 | Full posterior entropy from two logs**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Under 151 n=512 H=log Z−E[h]log 3 with h fit count. FOUR_POST GEN5_LOG_EVALUATE returned CERTIFIED_LOG_EVALUATION near 494.507275 nats. Interval intersects SAMcalc.   
**Artifacts:** REPORT.md F115-152, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-153 | A near-fair threshold**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 151, ordering the first signed reading gives the best adjustable threshold on that reading by one weighted rank. At n=512 probability differs from half by ≤2^(−697).   
**Artifacts:** REPORT.md F115-153, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-154 | Implicit adaptive decision tree**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 149 with adaptive noiseless threshold access to the first reading the ordered midpoint code needs <H_bits+2 queries on average. Exact comparisons every path through six with schedule 151. No local control_outcome.   
**Artifacts:** REPORT.md F115-154, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-160 | Information potential**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 159, expected gain in Φ=−Σ p_i log₂(1−p_i) at singleton splits is at least c p², c=(1−2η)²/(2 ln 2). Bayesian martingale crossing bounds expected work.   
**Artifacts:** REPORT.md F115-160, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** highest

**F115-161 | Two-sided expected query bounds**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 159, mean at least (H−h₂(δ)−δ log₂(3^n−1))/C. For schedule 151 n=512 η=1/4 δ=.01 K=32 optimum between 3736.86 and 3829.61.   
**Artifacts:** REPORT.md F115-161, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** highest

**F115-164 | Bounded lies to a short list**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. N≥2 ordered items, integer b≥0 false replies. At sphere bound t (least with NΣ_{j≤b}binom(t,j)≤2^t), binomial median leaves ≤1+floor((2b+1)binom(2b,b)/4^b) items.   
**Artifacts:** REPORT.md F115-164, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** highest

**F115-165 | Compressed contradiction history**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164, live intervals number ≤2b+1. Count threshold comparisons and split weighted lengths on intervals rather than enumerating N items.   
**Artifacts:** REPORT.md F115-165, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** highest

**F115-169 | Exact triples and quadruples**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For thresholds on three items with nonnegative remaining allowances a,b,c worst optimum is a+b+c+2. Four fresh equal allowances b need exactly 3b+2.   
**Artifacts:** REPORT.md F115-169, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt  
**Priority:** highest

**F115-170 | Information bound plus controlled overhead**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164, general upper bound t+3b+O(log(b+1)) for b>0. At N=3^512,b=8 guarantee ≤901, lower bound 875.   
**Artifacts:** REPORT.md F115-170, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** highest

**F115-175 | Adding one costs at least three**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For ordered m≥3 and nonnegative integer allowance vector a, minimax T(a+1)≥T(a)+3 by restriction after first comparison.   
**Artifacts:** REPORT.md F115-175, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-178 | Finite upper certificate always exists**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 176–177 iterate worst transitions for all profiles clipped about the third largest. Saturated representatives suffice by monotonicity. Parallel lower iteration and increasing clipping depths compute F exactly.   
**Artifacts:** REPORT.md F115-178, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-182 | Depth-two certificate census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 178, fixed points on all profiles through m=13 starting at seven. At thirteen 69076021 states, zero-change pass, uniform bonus three. Supplemental C++17, no local control_outcome.   
**Artifacts:** REPORT.md F115-182, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** highest

**F115-184 | Threshold decoder and policy checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For n≥1, b≥0, adaptive answers with ≤b lies, first signed reading, 164 and exact policies through seven or 168. Six seeded trials plus four-place guide recovery. Table checks include 50570 transitions at m=7. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-184, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, bounded.py, bounded.txt, GUIDE.md, CAPABILITIES.md, guide_lie.py, guide_lie.txt  
**Priority:** highest

**F115-185 | Fourteen alternatives solved**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 174 at m=14, b≥1, exact optimum 3b+5. Clipping depth two, 239153465 oriented profiles, sum 38271612 on zero-change sweep. No local control_outcome.   
**Artifacts:** REPORT.md F115-185, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, outbox.jsonl line 43 (HANDOFF.md)  
**Priority:** highest

**F115-187 | Fifteen alternatives solved**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For fifteen ordered choices with adaptive binary thresholds and b≥1 arbitrary lies, optimal depth 3b+5. All 818942149 profiles at D=2 give zero changes, uniform bonus three and sum 168591656. No local control_outcome.   
**Artifacts:** REPORT.md F115-187, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 44 (HANDOFF.md)  
**Priority:** highest

**F115-01 | Full correlation inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Finite real Laurent signals, known unit pulse. Before/after aperiodic correlations recover signal up to reflection relative to pulse via O²=E²−A.   
**Artifacts:** REPORT.md F115-01, outbox.jsonl, outbox.jsonl line 1 (HANDOFF.md)  
**Priority:** high

**F115-05 | Exact ambiguity and information**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Same n,j model as 04. Each sum b contributes 3−|b| choices. Under iid uniform trits mean loss is m(4 ln 2+3 ln 3)/9. GEN5_ENTROPY FOUR_FOLD returned CERTIFIED_ENTROPY.   
**Artifacts:** REPORT.md F115-05, entropy.json, entropy.submitted.json, FOUR_FOLD.json (key FOUR_FOLD), fold.py, fold.txt, samcalc_v3_0.py  
**Priority:** high

**F115-16 | Signed block checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All differences and word/error corners for listed d,k through d=8 at k=1, plus 400 seeded trials through d=100. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-16, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, check_channels.py, channels.txt  
**Priority:** high

**F115-18 | Count sign choices**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For orders in 17, pair signs must be skew. Consistent parity system of rank r after pair reduction gives 2^(d(d−1)/2−r) normalized signings.   
**Artifacts:** REPORT.md F115-18, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 7 (HANDOFF.md)  
**Priority:** high

**F115-20 | Complete census through five**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 17 all order profiles work through d=4. At five 24480 of 24^5 fail. Direct trit enumeration at d=2,3 gives 2,56 signed designs. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-20, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 8 (HANDOFF.md)  
**Priority:** high

**F115-23 | Unequal partition checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Seven cases listed in mixed.txt. At n=7,d=4 gap 243 and 34992 corner recoveries. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-23, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** high

**F115-26 | Cyclic erasure checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For each case listed in rotations.txt all differences and all nonempty proper survivor sets at all error corners. At d=6,k=1 484056 recoveries. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-26, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** high

**F115-27 | Ordinary rotation cost**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. In 24 without erasures the sharp gap is (M^d−1)/(M+1) for even d and M^(d−1)−(M^(d−2)+1)/(M+1) for odd d.   
**Artifacts:** REPORT.md F115-27, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** high

**F115-31 | Four branch cap counterexample**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Complete observations (125,126,44,138,74,143), k=1 reach five active branches. Supersedes 30 with 29. Seeded tests through 250 blocks. No control_outcome for local checks.   
**Artifacts:** REPORT.md F115-31, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, stress.py, stress.txt, prebound.py, prebound.txt, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** high

**F115-32 | Signed recovery enumeration**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All nonzero differences and all survivor sets at extreme integer errors for seven d,k cases. 530712 d=6,k=1 recovery trials. No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-32, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** high

**F115-35 | Four-trit repair and seeded tests**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. In 33 both missing and gross fault demonstrations recover (1,0,−1,1). All admissible b≥1,r tested at listed sizes through d=100. No control_outcome for local tests.   
**Artifacts:** REPORT.md F115-35, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** high

**F115-39 | Failed repetition shortcuts**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, error correction. Strong signed readings need not be consecutive at n=4. Empty block extension matches cases n≤6,d≤2n+1 but misses n=3,d=12 at difference (1,−1,1). Local control_outcome absent.   
**Artifacts:** REPORT.md F115-39, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** high

**F115-40 | Run length and finite lookup checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All differences through n=6 tested for auxiliary run lengths and selected profiles. All words and survivor sets at alternating extreme errors for (n,d)=(5,3),(3,5). No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-40, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** high

**F115-42 | Seeded recovery sweep**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Known n, sampled erasures and replacements through n=100,d=120 at promised limits. Both versions recovered all sampled words. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-42, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, anytest.py, anytest.txt, baseline.txt, samcalc_v3_0.py  
**Priority:** high

**F115-44 | Prefix implementation and comparison**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Seeded n=3 through 150 overcomplete trials under 43. Peak nine active prefixes at n=150,d=151 in 32 trials. Direct baseline comparison through n=17. No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-44, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, prefixcheck.py, prefixcheck.txt, anytest.py, anytest.txt, baseline.txt, samcalc_v3_0.py  
**Priority:** high

**F115-45 | Exhaustive baseline mixed faults**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All words and admissible combinations of signed extremes, erasures and zero replacements for ten n,d cases including 8594910 trials at 6,7. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-45, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, anycorners.py, anycorners.txt, samcalc_v3_0.py  
**Priority:** high

**F115-46 | Balanced ranks alone fail**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Full simultaneous optimality forces Latin orders. Latin plus optimal complete-data spacing first fails at four blocks. Third threshold 3 falls to 2. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-46, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** high

**F115-47 | All unit tests by induced cycles**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed Latin block readings M≥3, group symbols by identical row sets through rank k−1. The normalized kth-row cycles of each class decide every unit-difference threshold.   
**Artifacts:** REPORT.md F115-47, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-50 | Reduced Latin census and two searches**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Normalized unit-success designs at d=4 and 5 (13 and 158) all pass all differences. Two separate d=6 searches yield counterexamples. No local control_outcome.   
**Artifacts:** REPORT.md F115-50, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-53 | Parity witness criterion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. With support and maxima fixed, prescribed weak rows reduce to pair sign constraints. For fixed k the 52 bound gives polynomial work to detect carry failure.   
**Artifacts:** REPORT.md F115-53, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-54 | Suffix swap test**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. At k=d−1, unit-compatible signed Latin designs fail exactly for two rows with identical active suffix sets, swapped ends and matching oriented signs up to overall sign.   
**Artifacts:** REPORT.md F115-54, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-55 | Independent six-block counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Second method matches counts per unit-admitting square, with 1752 terminal failures, 360 rank-four failures and no overlap. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-55, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-59 | Mask checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Every cyclic survivor mask up to rotation for d=2..8,k=1 and 2..4,k=2 matched direct signed dot products. Seven of 35 classes below H at eight trits. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-59, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** high

**F115-65 | Exact 96-trit histogram**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Alternating experiment in 79. Graph count at 96 trits with 959 cells at peak accounts for every word. All 372 short cases matched direct lookup. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-65, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** high

**F115-68 | Graph comparisons**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Every ordered gap composition of totals 2..11 at k=1,2 matched 58. Random threshold pair counts through n=5 matched explicit pairs. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-68, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 16 (HANDOFF.md)  
**Priority:** high

**F115-72 | Carry checks**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. Raw columns through d=6,M=3 and d=4,M=9 with v≤floor(M/2)+2. Pair counts through ten at half range and even lengths 4..12 at H. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-72, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** high

**F115-73 | Erased Latin power sums**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. For simultaneous equal-block design and p≥1, sharp surviving pth power sum Σ M^(pj) for j=0..d−r−1. Full-data bound by averaging. Four trits after one loss improve from 91 to 99 squared via 76.   
**Artifacts:** REPORT.md F115-73, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**F115-74 | Four-trit sign search**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. For stated four rows of unsigned weights, 336 of 512 normalized signings achieved 99 surviving squared distance. Direct SAMcalc check on winner. No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-74, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**F115-75 | Lower rank imbalance**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, erasure coding. At six trits nonrotated lower ranks gave 6885 against intended 8181, corrected by cyclic balance. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-75, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**F115-77 | Grouped distance checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. All nonzero differences up to sign for eight t,m,k cases. At t=3,m=3,k=1 observed squared gap 728271. No local control_outcome.   
**Artifacts:** REPORT.md F115-77, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** high

**F115-78 | First-power controls**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, erasure coding. Outside 76 for M=3,m=2,p=1, t=4 yields 174 vs 189, t=5 yields 506 vs 648. Optimality there open. No control_outcome for local comparisons.   
**Artifacts:** REPORT.md F115-78, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** high

**F115-80 | Even endpoint correction**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Initial formula omitted T_i=−floor(H/4). At n=4 first implementation gave two nearest words instead of three. Corrected by 79. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-80, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** high

**F115-86 | Matched full spectra and timing**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 79 six-state and quartic exact vectors agree through measured n=1024, ternary and binary slots through n=4096, mode 3129 there. Single host measurements, no control_outcome locally.   
**Artifacts:** REPORT.md F115-86, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, compare_spectrum.py, compare_spectrum.txt, spectrum4096.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** high

**F115-88 | Three compiled comparisons**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. All polynomials for three schedules through length ten agree with interval paths. Alternating 400 pair states and centered 100. No local control_outcome.   
**Artifacts:** REPORT.md F115-88, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** high

**F115-90 | Odd switches**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For nonzero trit words with anti-periodic wrap each support and odd subset of switches admits two orientations. Only switches can exceed radius H.   
**Artifacts:** REPORT.md F115-90, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-93 | Exact zero-miss counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 92 odd-index binomial sum in report gives exact count. For fixed p growth factor is unique positive root >2 of x^p−2x^(p−1)−1.   
**Artifacts:** REPORT.md F115-93, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-94 | Critical gap limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 92 with n/2^p→λ finite, acceptance count divided by 2^n tends to 2 sinh λ.   
**Artifacts:** REPORT.md F115-94, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-95 | Contact checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. All words through n=9 at every 92 threshold and every 91 δ. Critical ratios through n=8192. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-95, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-100 | Twelve misses at length ten to the hundred**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 97, j≤12 checked through n=40. At n=10^100,j=12 count has 7907 bits, residue 797760695 mod 1000000007. No local control_outcome.   
**Artifacts:** REPORT.md F115-100, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** high

**F115-105 | Critical penultimate rule**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2, R=2H/3 misses equal run ends plus penultimate sites seeing an opposite next run within their remaining tail.   
**Artifacts:** REPORT.md F115-105, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** high

**F115-106 | Run census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Every ternary word n=2..10 matched 102 through 105 at all stated radii and g. Local checks, no control_outcome returned.   
**Artifacts:** REPORT.md F115-106, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** high

**F115-110 | Sparse run comparisons**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. 81 length-radius cases n=2..10 checked exhaustively. At n=10^100,g=n/4,j=8 plus side count has 5270 bits. Local comparison, no control_outcome returned.   
**Artifacts:** REPORT.md F115-110, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** high

**F115-112 | Tie census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 111, all words and radii through n=9 matched. Ties needed for 2021 of 3281 radii at n=9. Local check, no control_outcome returned.   
**Artifacts:** REPORT.md F115-112, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt  
**Priority:** high

**F115-117 | Logarithmic onset**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 114 at β=5/6+3^(−k), integer k≥3, λ^(k−1)(λ−1)=1. As β approaches 5/6 from above λ−1 is asymptotic to log(k)/k for k=floor(log₃(1/(β−5/6))).   
**Artifacts:** REPORT.md F115-117, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** high

**F115-119 | Exact growth enclosures**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Rational trial rates strictly between 1 and 2 and rational fractions, 48 bisections. Five designs, ten fractions and ten onset cases. Golden bracket width 2^(−48).   
**Artifacts:** REPORT.md F115-119, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** high

**F115-123 | Golden factors**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 122 for b=11 at β=7/8,9/10,11/12,17/18 the CDF values are 0,ρ²,ρ,1.   
**Artifacts:** REPORT.md F115-123, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** high

**F115-124 | Plateau checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. 2646 finite greedy and twelve infinite design cases matched the suffix counter. Four golden counts have 6957 bits at n=10000. Local checks, no control_outcome.   
**Artifacts:** REPORT.md F115-124, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** high

**F115-125 | Renewal fraction identity**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 5/6<β<1 and rate λ from 114, random renewal fraction X from 122 including infinite allowed sets has Pr(X<1−β)=2−λ.   
**Artifacts:** REPORT.md F115-125, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl  
**Priority:** high

**F115-128 | Independent truncation checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 126 six golden plateau fractions, exact degrees 0..5 through n=2048 at specified lengths. Direct words at 5,8. Local comparison without control_outcome.   
**Artifacts:** REPORT.md F115-128, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, outbox.jsonl line 30 (HANDOFF.md)  
**Priority:** high

**F115-131 | Finite greedy spectra**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. All shift-compatible prefix radii checked on all words for n=2..9. Weighted totals for three finite patterns up to length 4096. No local control_outcome.   
**Artifacts:** REPORT.md F115-131, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** high

**F115-134 | Complete radius check**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 132 every word and radius n=1..10 agrees with the scalar determinants, 29525 radii at ten. No local control_outcome.   
**Artifacts:** REPORT.md F115-134, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** high

**F115-138 | Exact large survival counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. 105 trace comparisons and 24 survival cases through n=65536. For x=1/2 there, probability 0.36782719 approximately. Local check, no control_outcome.   
**Artifacts:** REPORT.md F115-138, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** high

**F115-141 | Half-million length exact count**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. 1488 trace checks for 139 through n=32, scale-220 SAMcalc log comparisons at n=3^k for k=3..12. n=531441 residue 224187262 modulo 1000000007. No local control_outcome.   
**Artifacts:** REPORT.md F115-141, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** high

**F115-142 | Native signed log residual**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Under 141 k=6, z=0, order ten. FOUR_RARE returned EXACT_LOG_EXPRESSION, FOUR_RARE_EVAL returned CERTIFIED_LOG_EVALUATION. SAMcalc interval inside 320-bit SLC interval near −2.625·10^(−17).   
**Artifacts:** REPORT.md F115-142, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt, rare.json, rare.submitted.json, FOUR_RARE.json (key FOUR_RARE), rare_eval.json, rare_eval.submitted.json, FOUR_RARE_EVAL.json (key FOUR_RARE_EVAL), intersect.py, intersect.txt  
**Priority:** high

**F115-144 | Offline interactive tables**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** SAMcalc demonstration. SAMcalc readings for every trit word n=3..8, all column permutations checked. Mock document recovery and threshold cases passed. Visual browser preview open after two local Firefox segmentation faults. No control_outcome returned.   
**Artifacts:** REPORT.md F115-144, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, explorer.py, explorer.template, explorer.html, explorer.txt, explorer_check.js, explorer_check.txt, preview/browser.txt, preview/software.txt  
**Priority:** high

**F115-148 | Matched compressed polynomials**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. Each method matched 1488 small comparisons and four retained full spectra through 96. At n=96 peak nine cells and 97 candidates in three orbits for compact, 0.027 seconds locally. No control_outcome returned.   
**Artifacts:** REPORT.md F115-148, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, compact.py, make_compact.py, compactcheck.py, compactcheck.txt, compare_spectrum.txt, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** high

**F115-151 | Posterior checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Schedule of 149 using (bit_count(i+1)+floor(i/7)) mod 4, all words through n=8 compared, n=512 best among 2048 true binary probes at index 347 item 3, yes probability 0.5001644992. No local control_outcome.   
**Artifacts:** REPORT.md F115-151, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** high

**F115-155 | 512-trit decision transcript**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 154 for the ordinary weighted median from 151, one exact recovery used 699 threshold questions at depth 700, 167.33 seconds after setup.   
**Artifacts:** REPORT.md F115-155, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, samcalc_v3_0.py, outbox.jsonl line 36 (HANDOFF.md)  
**Priority:** high

**F115-157 | Compressed decision transcripts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 151 and 156 full trees through seven trits at K=2,4,8,32. At K=32 the 512-trit target of 155 used 699 questions, 2256 expansions in 1.64 seconds after setup. No local control_outcome.   
**Artifacts:** REPORT.md F115-157, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, samcalc_v3_0.py, outbox.jsonl line 36 (HANDOFF.md)  
**Priority:** high

**F115-158 | Short offline route**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc demonstration. The staged Python tour combines exact signed recovery, polynomial counts, rate design, posterior masses and sparse extreme counting. At n=4 hand inversion fixes a,c,d by range and b by 29−9b, with one fault and unit error. Total posterior weight 575, first-reading threshold −1 yes mass 248.   
**Artifacts:** REPORT.md F115-158, UPGRADE_INDEX.md, handoffs.py, HANDOFF.md, index.py, reconcile.py, reconcile.txt, READING_NOTES.md, publiclead.md, tour.py, tour.txt, GUIDE.md, CAPABILITIES.md, compact.py, ledger.py, rare.py, orbitfast.py, allorbit.py, onemiss.py, staircase.py, critical.py, grouped.py, quartic.py, FOUR_SIX.json (key FOUR_SIX), sixstate.py, questions.py, posterior.py, compilebands.py, robust.py, sparse.py, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl  
**Priority:** high

**F115-162 | Noisy 512-trit transcript**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 161 seed 115, 4106 replies with 1073 errors, 6276 prefix expansions, 8.99 seconds after setup, correct decision at posterior ≈.99159647.   
**Artifacts:** REPORT.md F115-162, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** high

**F115-163 | Incorrect high-confidence decisions**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 161 at n=1..6, 1570 tests, all checked masses agree but eight wrong guesses. Seed 836 n=1 returned −1 at 729/733 instead of zero. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-163, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** high

**F115-166 | Pair potential closing**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164 on m survivors, nearest half with 2^(−contradictions) contracts the distinct pair mass by 3/4 or better. At m=4,b=8 this yields 45 extra comparisons.   
**Artifacts:** REPORT.md F115-166, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** high

**F115-167 | Intermediate cubic bound**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164, nearest-half geometric weights r^e for 0<r<1 contract piecewise cubic-root potential by factor ≤(2+r)/3. Gives 3b+O(√(b log b)) extra questions at m=O(√b).   
**Artifacts:** REPORT.md F115-167, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, outbox.jsonl line 39 (HANDOFF.md)  
**Priority:** high

**F115-171 | Worst-branch and local path checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Binomial stage plus 166, all reply paths through five trits b=0..3. At n=512 b=8 local maximal-weight path ended at 875 with one admissible integer. No local control_outcome.   
**Artifacts:** REPORT.md F115-171, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt  
**Priority:** high

**F115-172 | Short game and contraction checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. All length-six exponent vectors in 0..5, both choices and four ratios checked for 167. Optimal five-item depth 3b+3 for b=0..10 by finite search. No local control_outcome.   
**Artifacts:** REPORT.md F115-172, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt  
**Priority:** high

**F115-173 | Pivot checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 168 six list sizes through 12 all branches b=0..3. At m=26 b=512 one selected path used 1037 versus 1564 guaranteed. No local control_outcome.   
**Artifacts:** REPORT.md F115-173, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** high

**F115-179 | One-lie lower table**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Exhaustive threshold recursion at m=3..15, b=1 gives depths 5,5,6,6,6,7,7,7,7,7,8,8,8. No local control_outcome.   
**Artifacts:** REPORT.md F115-179, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** high

**F115-180 | Span shortcut failed**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Single bonus step at span four fails at m=8 on triples (0,1,2),(2,3,6). Candidate 3b+ceil(log₂ m) too small at m=8,b=1. No local control_outcome.   
**Artifacts:** REPORT.md F115-180, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** high

**F115-181 | Depth-one diagnostic**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Clipping at one gives uniform bonus one through m=7, three at eight, and failed to settle after forty iterations at nine and ten. Longer depth-one behavior open. Depth two resolves the upper task in 182. No local control_outcome.   
**Artifacts:** REPORT.md F115-181, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** high

**F115-183 | Growth of limiting offset**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. As ordered m grows, log base golden ratio of m minus O(log log m) ≤ F(0) ≤ ceil(log_(9/8)m). Leading constant unknown.   
**Artifacts:** REPORT.md F115-183, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** high

**F115-186 | Sparse profile storage**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 174 with D=2, keeping at most two positive relative entries takes 827453637 score bytes at m=15. Local m=9 all-successor comparison matched sum 16161. No control_outcome returned.   
**Artifacts:** REPORT.md F115-186, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 44 (HANDOFF.md)  
**Priority:** high

**F115-02 | Redundant quadratic**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For endpoint model 03 roots X,Y/3^(n−1) coincide whenever second is integral. Keeping baseline is unnecessary.   
**Artifacts:** REPORT.md F115-02, outbox.jsonl, outbox.jsonl line 2 (HANDOFF.md)  
**Priority:** medium

**F115-07 | Finite enumeration**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Every balanced word at every pulse for n=1 through 8 decoded to the predicted signature with predicted fiber counts. At n=8,j=3 gap 54. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-07, fold.py, fold.txt, mapping.txt, samcalc_v3_0.py  
**Priority:** medium

**F115-08 | Normalization control**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** SLC-assisted arithmetic. Pair probabilities totaling 8/9 returned control_outcome FAILED_AS_DECLARED for FOUR_BAD.   
**Artifacts:** REPORT.md F115-08, bad.json, bad.submitted.json, FOUR_BAD.json (key FOUR_BAD)  
**Priority:** medium

**F115-12 | Two-probe checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. All differences and all word/error corners one integer inside half-distance for n=2..7, witness checks at 8,81,1000. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-12, dual.py, dual.txt, fold.py, samcalc_v3_0.py  
**Priority:** medium

**F115-30 | Wrap correction and provisional bound**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, error correction. Initial version missed sign after wrap at d=3. Repaired version passed listed corner trials but complete-data cap superseded by 31. No control_outcome returned for local failures.   
**Artifacts:** REPORT.md F115-30, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, initial.py, initial.txt, prebound.py, prebound.txt, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** medium

**F115-56 | Native display truncation**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC return handling. FOUR_FOLD display clipped after 12000 characters, FOUR_BAD footer outside JSON. Complete stored returns parsed. FOUR_BAD control_outcome FAILED_AS_DECLARED.   
**Artifacts:** REPORT.md F115-56, FOUR_FOLD.show.txt, FOUR_BAD.show.txt, FOUR_FOLD.json (key FOUR_FOLD), FOUR_BAD.json (key FOUR_BAD), entropy.json, entropy.submitted.json, bad.json, bad.submitted.json  
**Priority:** medium

**F115-64 | Insufficient cut refinement**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. One turn retained only five paths for n=2 with no tests. Corrected by 62. Local assertion returned no control_outcome.   
**Artifacts:** REPORT.md F115-64, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, ledger_initial.py, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** medium

**F115-109 | Missing sign factor**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Local initial plus prediction 7500 vs 15000 for n=100,g=25,j=1. Corrected prefactor 4/(2j)! in 108. No control_outcome returned.   
**Artifacts:** REPORT.md F115-109, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** medium

**F115-118 | Slow endpoint test**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. At β=5/6 strict bracket comparison waited for second greedy one and was interrupted. Replaced with inclusive comparisons in 119. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-118, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** medium

**F115-188 | Best first-power design below the size condition**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, erasure coding. With d=tm signed permutations of d radix-three trits, m=2, t=4 or 5 and t−1 arbitrary erasures, the best minimum surviving sum of absolute differences is open. The grouped minima are 174 and 506 in 78. No local control_outcome.   
**Artifacts:** REPORT.md F115-188, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py  
**Priority:** medium

**F115-189 | Minimal counting machine**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, finite automata. For periodic inclusive rational bands with floor endpoints scaled by 3^n on signed cyclic trit readings, 87 gives a finite machine. Minimal state counts for general menus are open.   
**Artifacts:** REPORT.md F115-189, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, alternating.json, samcalc_v3_0.py  
**Priority:** medium

**F115-190 | Sharp growth of the question overhead**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For fixed m≥3 ordered items, adaptive binary thresholds and b lies, c_m is the eventual optimal depth minus 3b. The sharp logarithmic constant as m grows is open under the bounds in 183.   
**Artifacts:** REPORT.md F115-190, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt  
**Priority:** medium

**F115-191 | Large-list question gap**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For 3^512 ordered readings, adaptive binary thresholds and at most eight lies, the optimum lies in [875,901] by 170. The guaranteed improvement from retaining the exact residual budgets is unresolved.   
**Artifacts:** REPORT.md F115-191, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** medium

