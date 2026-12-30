**R-TWO-001 | ONE-11 First sixfold visit**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Exact multinomial occupancy via truncated powered series. For iid uniform M=3,9,27,81,243 parents the first median sixfold visit times are 12,27,60,140,333. Review checked. replay/occ crosses half at every listed n. Independently count safe assignments by choosing j≤5 labels for last box and recursing on n−j, yielding the same factorial EGF as occupancy.py. Monotonicity follows by deleting last draw.  
**Artifacts:** REVIEW.tsv:1. ONE/RESULTS_INDEX.md:535 REPORT.md ONE-11, occupancy.py, occupancy.txt, HANDOFFS.md and outbox.jsonl lines 6, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-002 | ONE-12 Sharp gap-dependent sample complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, minimax testing. In ONE-10 with known M, fixed b, k=2b, γ=b·2^(−b−1)/(b(b+1)/2)^b and 0<δ≤min(γ²/4,1/162), sample cost is Θ_b(max(M^(1−1/k)δ^(−2/k),√M/δ)) uniformly as M grows. Independent factorial counts give the upper bound. Diluted and binary mixtures give matching lower bounds. Review checked. REPORT.md:176. Squared centered projection trace M−1 and overlap h of factorial samples give variance ≤(2WV+W²)/M. Bounding λ^−1 and λ^−b by small multiples of δ√M suffices. Using ONE-09 matching to 2b−1, dilution θ costs θ² per χ² and concentrates since Mθ grows. Dense binary likelihood inner product averages to cosh(9λt²/2), hence log product O(Mλ²δ²). Poisson shortages vanish uniformly by diverging budget.  
**Artifacts:** REVIEW.tsv:2. ONE/RESULTS_INDEX.md:541 REPORT.md ONE-09–10, ONE-12, HANDOFFS.md and outbox.jsonl lines 7  
**Priority:** high

**R-TWO-003 | ONE-13 Signed covariance example**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For the two count tables in REPORT.md ONE-13 with rate 3, T_2,T_3 are 56/729,8/729. Reversing the second parent list gives 8/729,−4/729. Local control, no control_outcome returned. Review checked. REPORT.md:216. Falling sums (6,0,2),(6,0,0) give centered numerators 3*40−64,3*36−36 with denominators 9*3^(2r). Reversal replaces dot products by 24,0.  
**Artifacts:** REVIEW.tsv:3. ONE/RESULTS_INDEX.md:1045 REPORT.md ONE-13, batches.py, tree.py, batches.txt, HANDOFFS.md and outbox.jsonl lines 7, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-TWO-004 | ONE-14 Rank test**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For nonempty parents the first b conditional power sums have matrix rank one iff unordered b-child laws coincide. Equal positive counts allow unnormalized powers. SLC EXACT_RANK 1 and 2 for ONE-07 cases. Review checked. replay/TWO_R_TREE_SAME.json and replay/TWO_R_TREE_MIX.json returned EXACT_RANK 1,2. REPORT.md:220. Column one fixes row scaling, then Newton recursion j e_j=sum alternating e_(j-i)p_i fixes the monic root polynomial even for zeros. Distinct third moments give a nonzero two-row minor and two distinct types give rank two.  
**Artifacts:** REVIEW.tsv:4. ONE/RESULTS_INDEX.md:547 REPORT.md ONE-14, tree.py, ranks.py, ONE_TREE_SAME SAME.json SAME.submitted.json SAME.return, ONE_TREE_MIX MIX.json MIX.submitted.json MIX.return, HANDOFFS.md and outbox.jsonl lines 7, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-005 | ONE-15 Probability-point minimax law**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. M known equiprobable parents, fixed b≥2, iid reads, fixed 0<ρ<1/2. Testing common sorted child probabilities against at least ρ fraction of ordered pairs at sorted sup distance ≥ε costs Θ_{b,ρ}(M^(1−1/(2b))/ε²) for error 1/3 uniformly for small ε>0 as M grows. Review checked. REPORT.md:224. ONE-15L at scale √λ gives pair signal ≥constant min(1,(λε²)^b), beating M^−1/2 projection noise by increasing constant. Second moments bounded by b²e even for tiny λ. ONE-09 centered sign mixtures cancel below 2b. Distinct visit subsets orthogonal by unmatched mean-zero label. Jensen lower likelihood exp(−Clh²) tilts Poisson generating series, giving total log χ²-plus-one O(M(λh²)^(2b)). Unlike proportion tends to half.  
**Artifacts:** REVIEW.tsv:5. ONE/RESULTS_INDEX.md:127 REPORT.md ONE-15 and ONE-15L, ONE-09, HANDOFFS.md and outbox.jsonl lines 7  
**Priority:** highest

**R-TWO-006 | ONE-15L Unordered Fourier separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. On uniform [−1,1] the L² difference of two sums of b unit complex exponentials with real frequencies is at least c_b min(1,d^b) for sorted maximum frequency difference d. Review checked. REPORT.md:231. Bounded companion observability Gramian stays positive on compact frequencies including repeated roots by uniqueness. Thus coefficient errors O(norm) and Rouché on merged radius norm^(1/b) disks gives sorted matching. After clustering divergent centers, normalized envelopes uniformly C¹ so pair integrals vanish by parts. Small total norm forces each group small hence equal integer multiplicities by evaluation at zero. Apply bounded result within clusters.  
**Artifacts:** REVIEW.tsv:6. ONE/RESULTS_INDEX.md:553 REPORT.md ONE-15 separation lemma, HANDOFFS.md and outbox.jsonl lines 7  
**Priority:** high

**R-TWO-007 | ONE-16 Exact complex statistic**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For paired parent count tables and rational λ>0, signed convolution and even moments give exact integrated covariance. λ=3 examples give 1/180, 304/8505 under child relabeling, 37/8505 with changed parent order and 0 for constant first batch. Local checks, no control_outcome returned. Review checked. REPORT.md:266. replay/perms.py direct even moments, numerator M dot minus product of totals divided by M² after expanding centering. Matches 304/8505,37/8505,0. Two-row difference x² yields fourth moment divided by 4λ²=1/180.  
**Artifacts:** REVIEW.tsv:7. ONE/RESULTS_INDEX.md:559 REPORT.md ONE-16, tree.py, spectrum.py, spectrum.txt, HANDOFFS.md and outbox.jsonl lines 7, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-008 | ONE-17 Exact permutation test at optimal rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Independent fixed-size or Poisson iid batches and common unordered vectors give exchangeable second rows under uniform parents or within equal-visit strata otherwise. Inclusive upper permutation tail is valid. For M uniform parents, fixed b≥2 and a fixed fraction in (0,1/2) of ordered pairs separated in sorted sup norm by at least small ε, unrestricted calibration with fixed 0<α<1/3 retains its rate for Poisson batches with budget cap. Review checked. REPORT.md:272. Uniform matching of unordered rows conditional on visit strata makes inclusive ranks conservative. Off-row/column sum equals excluded center entry by double centering, yielding Frobenius square over M²(M−1). Markov at nine times expected permutation variance plus ONE-15 alternative concentration and overrun cost gives claimed rate.  
**Artifacts:** REVIEW.tsv:8. ONE/RESULTS_INDEX.md:565 REPORT.md ONE-15–17, spectrum.py, permutation.py, HANDOFFS.md and outbox.jsonl lines 8, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-009 | ONE-18 Compressed exact tail computation**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Multiplicity recursion on the repeated three-row example at λ=3 gives aligned and reversed tails 1/90 and 43/90 for M=6. At M=12 there are 58 final scores. All six M=3 alignments agree with enumeration and a constant table gives one. Local checks, no control_outcome returned. Review checked. REPORT.md:282. Squared mismatch vanishes only on equal types by degree descent, giving 8/720. replay/perms.txt multiplicity recursion with direct rational kernel reproduces reverse 43/90 and 58 distinct twelve-row scores.  
**Artifacts:** REVIEW.tsv:9. ONE/RESULTS_INDEX.md:571 REPORT.md ONE-18, permutation.py, permutation.txt, spectrum.py, tree.py, HANDOFFS.md and outbox.jsonl lines 8, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-010 | ONE-19 Lossless binary event for total variation**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For six iid child visits conditional on one random ternary parent, common e₁,e₂ and comparison row matching those and mean e₃, counts 6,411,33,222 gain exactly 243 Var(e₃), the full equality-law total variation. Enumerated 729 strings per example row. Review checked. REPORT.md:288. Extract product² coefficient by setting e1=e2=0 and roots to cube roots of unity. Power sums vanish except multiples of three. Thus p6=3, 411 gives 30p3=90 after factoring product, 33 gives 10(9−3), 222 gives 90. Remaining 51,42,321 give −6*3,−15*3,−60*3. Positive mass 243.  
**Artifacts:** REVIEW.tsv:10. ONE/RESULTS_INDEX.md:577 REPORT.md ONE-07, ONE-19–20, patterns.py, patterns.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 9–10, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-011 | ONE-67 Negative-entry decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For genuine opposite cyclic readings at radix B≥2 with known total T and odd m≥3 coprime to B−1, fractional inverse by B²−1 trials then ≤T/(B−1)² local repairs. Bounded-height decoding O(m) arithmetic operations for fixed B. Review checked. REPORT.md:814. Difference fraction satisfies B²f=f and period two, hence constant for odd m then zero by gcd. L inverse positive via two geometric inverses. Negative site forces positive correction coordinate, consuming one of ≤T/d units. Nonconstant residual costs ≥d+B by boundary drop, impossible under ONE-66.  
**Artifacts:** REVIEW.tsv:11. ONE/RESULTS_INDEX.md:793 REPORT.md ONE-67, opposite.py, HANDOFFS.md and outbox.jsonl lines 26–27, fibers.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-012 | ONE-68 Opposite-reading checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Exhaustion under mass bound at (B,m)=(3,3),(3,5),(4,5),(2,7) and height bound at (3,5),(2,7). Nine ternary bins give mass-13 collision (91,7293) and height-seven collision (757,2271). Local, no control_outcome returned. Review checked. local/ONE/opposite.out. Exhaustive mass cardinality C(m+B²+B,m) by slack variable, height cardinalities 7^5 and 3^7. First collision forward 10+3·27=91, reverse (10·6561+3·243) mod 19682=7293.  
**Artifacts:** REVIEW.tsv:12. ONE/RESULTS_INDEX.md:799 REPORT.md ONE-68, opposite.py, opposite.txt, tree.py, fibers.py, HANDOFFS.md and outbox.jsonl lines 26–27, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-013 | ONE-69 All opposite-reading height thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Known total and opposite cyclic residues, all m≥3 and B≥2. Complete threshold table in REPORT.md ONE-69, including noncoprime odd lengths and even binary exceptions at 4,8. Review checked. REPORT.md:822. Odd fractional extremes span ≥1 on grid 1/g giving max ≥ceil(g/2)/g. Contiguous complementary runs attain bound for g>1. Integral m≥7 use ++0--00 padded, m=3 scalar action. At five singleton or touching plateaus cost d+2B, binary magnitude two requires four same-sign sites. Even B≥3 first-order difference bounded 2<B forces alternation. Binary fractional height two forces odd runs ≥3 by 5z−2neighbors, equal total lengths by sign, impossible half-length 2,4 only. Alternating ±(B+1) covers exceptions.  
**Artifacts:** REVIEW.tsv:13. ONE/RESULTS_INDEX.md:181 REPORT.md ONE-65–69, limits.py, limits.txt, guess.py, guess.txt, HANDOFFS.md and outbox.jsonl lines 26–27  
**Priority:** highest

**R-TWO-014 | ONE-70 Binary length-eight correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM. Initial height-two proposal for all even binary lengths above four failed at eight, corrected to height three in ONE-69. Local enumeration, no control_outcome returned. Corrected checks through length twelve. Review context. ONE-69 replaces even binary extrapolation at m=8.  
**Artifacts:** REVIEW.tsv:14. ONE/RESULTS_INDEX.md:1081 REPORT.md ONE-70, guess.py, guess.txt, limits.py, limits.txt, HANDOFFS.md and outbox.jsonl lines 26–27  
**Priority:** medium

**R-TWO-015 | ONE-71 Two-carry decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For m≥3 and per-bin height ≤B(B−1), opposite cyclic readings and total give all compatible histograms via B² starting states in O(mB²) digit steps. One known zero bin fixes the starting state even without total. Checked six exhaustive size groups and 100 random ternary cases. Review checked. REPORT.md:853. Carry B propagates zero output around ring, excluded by positive convention. Mod B therefore fixes next reverse carry. Closure telescopes both residues. Zero bin forces outgoing carries zero and double zero residue would next demand B²−1. local/ONE/digits.out six groups and 5×20 matches, sentinel.out checks cap.  
**Artifacts:** REVIEW.tsv:15. ONE/RESULTS_INDEX.md:805 REPORT.md ONE-71, digits.py, digits.txt, sentinel.py, sentinel.txt, opposite.py, fibers.py, HANDOFFS.md and outbox.jsonl lines 28, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-016 | ONE-72 Ordinary opposite bases**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Two integer readings with opposite powers in bases 2≤A≤B and no total recover every length m≥4 word through height A(B−1), sharp. Review checked. REPORT.md:865. Normalizing reverse leaves tail width A(1−B^(1−m)), strictly less than spacing A. Difference polynomial has roots A,1/B and norm AB−A+1 since B≥A.  
**Artifacts:** REVIEW.tsv:16. ONE/RESULTS_INDEX.md:811 REPORT.md ONE-72, signed.py, signed.txt, HANDOFFS.md and outbox.jsonl lines 29–30, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-017 | ONE-73 Three bits per ternary position**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For bases 2≤A≤B, m≥3, alternating reverse signs raise sharp height to AB−2, eight symbols at A=B=3. Prefix decoder uses two positions. Review checked. REPORT.md:873. At H=AB−2 width A+(A−2)/(B−1)<A+1. First difference A forces second ≡−1 mod A above AB−A−1, outside range. B t²−(AB−1)t−A factors (t−A)(Bt+1).  
**Artifacts:** REVIEW.tsv:17. ONE/RESULTS_INDEX.md:817 REPORT.md ONE-73, signed.py, signed.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-018 | ONE-74 Optimal opposite signs**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. At equal integer bases B≥2, m≥7 and arbitrary fixed signs on two opposite readings, six forbidden sign patterns force collision at height B²−1. ONE-73 is optimal. Review checked. REPORT.md:879. Substituting J=B²−1,L=B²−B+1 gives zero after collecting forward and reverse coefficients in each row. Avoiding +-+ forces interior runs ≥2 and ++++ limits them to three. Remaining forbidden joins leave +++--- and +--++- up to complement, both blocked. local/ONE/obstructions.out.  
**Artifacts:** REVIEW.tsv:18. ONE/RESULTS_INDEX.md:823 REPORT.md ONE-74, signed.py, signed.txt, signscan.py, signscan.txt, obstructions.py, obstructions.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-019 | ONE-75 Signed interval correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM. Symmetric absolute tail overestimated interval and failed on binary length six. Exact signed range passed four complete word families for both designs. No control_outcome returned locally. Unequal-base arbitrary sign optimum remains open here. Review context. Signed tail extrema allocate H separately by sign. ONE-76 resolves eventual optimum.  
**Artifacts:** REVIEW.tsv:19. ONE/RESULTS_INDEX.md:1087 REPORT.md ONE-75, wide.py, wide.log, signed.py, signed.txt, signscan.py, signscan.txt, obstructions.py, obstructions.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**R-TWO-020 | ONE-75A Why the signed interval matters**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM, opposite positional decoder. A symmetric absolute bound doubled the tail width and left competing first digits at binary length six. The exact signed interval in ONE-75 fixed the check. No control_outcome returned. Review context. Doubling the width can admit two congruent digits. Use ONE-73.  
**Artifacts:** REVIEW.tsv:20. ONE/RESULTS_INDEX.md:1129 REPORT.md ONE-75A, REPORT.md ONE-75, wide.py, wide.log, signed.py, signed.txt, signscan.py, signscan.txt, obstructions.py, obstructions.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**R-TWO-021 | ONE-76 Eventual optimality for every pair of bases**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Fixed 2≤A≤B, independent fixed signs, opposite integer positional readings. For sufficiently large m optimal contiguous alphabet size AB−1, even with total supplied. At AB some fiber grows exponentially via disjoint collisions. Resolves existence in ONE-75 by Fourier energy. Review checked. REPORT.md:902. Grid density bounded by product of wrap counts under injection. Since r+s=hA+hB+1 exactly one exceeds divisibility cutoff, preventing uniform-digit cancellation. Squared tail losses sum geometrically so Parseval cost grows linearly. Independent block swaps survive any polynomial-size extra readout by pigeonhole.  
**Artifacts:** REVIEW.tsv:21. ONE/RESULTS_INDEX.md:187 REPORT.md ONE-76, fourier.py, fourier.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-TWO-022 | ONE-77 Finite sign cutoffs**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Signed carry enumeration for A=2…10,B=A…2A+10 yields exact first lengths forbidding alphabet AB without total. At (2,3) length eight versus sufficient Fourier bound 511267 at scale 180. Review checked. local/ONE/profiles.out and fourier.out. signscan.py limits carries by strict finite geometric sum <h/(base−1). State includes nonzero flag, zero endings exactly collisions. Prefix collision survives extension, so first empty frontier gives exact cutoff, 8 vs 511267 at 2,3.  
**Artifacts:** REVIEW.tsv:22. ONE/RESULTS_INDEX.md:829 REPORT.md ONE-77, profiles.py, profiles.txt, signscan.py, fourier.py, fourier.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-023 | ONE-78 Full product alphabet in aligned channels**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. At B≥2 relative alternation is necessary and sufficient for B² symbols on same-order signed readings. Any invertible d-column sign frame repeated gives B^d symbols, optimal fixed alphabet for arbitrarily long words. Review checked. REPORT.md:926. Repeated adjacent relative sign kills (B,−1), otherwise parity projection separates base B². Frame inversion isolates d streams. Output volume O(B^(dm)) excludes larger fixed alphabet.  
**Artifacts:** REVIEW.tsv:23. ONE/RESULTS_INDEX.md:835 REPORT.md ONE-78, channels.py, channels.txt, HANDOFFS.md and outbox.jsonl lines 33–34, frames.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-024 | ONE-79 Window classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Same-order fixed signs, m≥d. For d=2…4, integer B≥2 or d=5 odd B≥3, B^d symbols iff every d-window independent and a nonunit normalized determinant forces a periodic suffix after normalizing first signs. Review checked. REPORT.md:932. First replacement determinant kills next d−1 terms, invert normalized minor mod B^d. Singular relation scaled by reversed powers has size ≤B^(d−1) for d≤4 or twice that for d=5. replay/frames verifies exceptional replacement minors strictly smaller than divisor, giving integral collision unless outgoing column repeats, preserving exceptional determinant.  
**Artifacts:** REVIEW.tsv:24. ONE/RESULTS_INDEX.md:841 REPORT.md ONE-79–80, frames.py, frames.txt, channels.py, channels.txt, HANDOFFS.md and outbox.jsonl lines 33–34, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-025 | ONE-80 Full rank collision**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Two consecutive five-column windows at radix three both rank five yet difference (−81,−27,−9,−3,1,1) annihilates all outputs. Finite normalized determinant census d≤5 and 72 length-40 decoding checks. Local checks, no control_outcome returned. Review checked. REPORT.md:950. replay/frames reproduces determinant census by Laplace expansion. Replacement formula at h=B=3 with minors (1,1,1,1,−1) gives displayed vector. local/ONE/channels.out confirms null product and 72 length-40 checks.  
**Artifacts:** REVIEW.tsv:25. ONE/RESULTS_INDEX.md:847 REPORT.md ONE-80, frames.py, frames.txt, channels.py, channels.txt, verifyframe.py, ONE_FRAME_RANK RANK.json RANK.submitted.json RANK.return, ONE_FRAME_AFTER AFTER.json AFTER.submitted.json AFTER.return, HANDOFFS.md and outbox.jsonl lines 33–34, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-026 | ONE-81 Sign schedule transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. ONE-79 normalized ordered sign schedules with full alphabet. Symmetry reduction and equitable refinement give 1,4,3,11,10 states at (d,B)=(3,3),(4,2),(4,3),(5,3),(5,5). Counts v M^(m−d+1)1 for m≥d. Review checked. REPORT.md:965. Normalize oldest column via row flips then residual symmetry is multiset permutation and global bitwise translation. Stable partitions by transition totals preserve every future sum by induction. Nonunit sink continuation unique by 79. local/ONE/schedule.out and schedule.json reproduce sizes.  
**Artifacts:** REVIEW.tsv:26. ONE/RESULTS_INDEX.md:853 REPORT.md ONE-81, schedule.py, schedule.json, schedule.txt, channels.py, frames.py, HANDOFFS.md and outbox.jsonl lines 35, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-027 | ONE-82 Exact schedule recurrences**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For aligned sign schedules of length m≥d with first sign per column positive and full radix-B alphabet of size B^d, four even-radix channels yield 1408·4^(m−4)−16 normalized schedules. Four odd-radix growth near 4.16980, five at radix three near 8.81416 and radix five near 8.89698. All four native recurrences match 30 counts each. Review checked. local/ONE/growth.out. Replayed original M42,43,53,55.return coefficient lists on independently regenerated matrices' sequences for 30 terms. Roots 1 and 4 with first four values imply even formula. Positive vector component ratios sandwich growth by iteration, sink adds geometric prefix sum of same exponential rate.  
**Artifacts:** REVIEW.tsv:27. ONE/RESULTS_INDEX.md:859 REPORT.md ONE-82, schedule.json, char.py, growth.py, growth.txt, ONE115_SCHEDULE_42 M42.json M42.submitted.json M42.return, ONE115_SCHEDULE_43 M43.json M43.submitted.json M43.return, ONE115_SCHEDULE_53 M53.json M53.submitted.json M53.return, ONE115_SCHEDULE_55 M55.json M55.submitted.json M55.return, HANDOFFS.md and outbox.jsonl lines 35, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-028 | ONE-83 Sharp erasure and wrong-channel threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. N≥d aligned sign channels, length m≥d, alphabet B^d, B≥2 for d=2…4, B≥3 for d=5. Optimum maximum agreements max(d−1,ceil(N/2)+[d≥3 and N≡2 mod4]), plus one for d=5,N=7…9. Correct s erasures and e errors iff s+2e below N minus this optimum. Review checked. REPORT.md:997. Singular row subset kills bounded digit difference by 79. Repeated window separates via any spanning survivors. Half agreement forces orthogonality hence four equally sized sign classes for three columns. local/ONE/robust.out covers small exceptions by maximal hyperplanes. Append eight in dimension four, 12/16/20 in five then delete one or add ≤2. Split disagreements gives exact threshold.  
**Artifacts:** REVIEW.tsv:28. ONE/RESULTS_INDEX.md:193 REPORT.md ONE-79, ONE-83, robust.py, robust.txt, frames.py, HANDOFFS.md and outbox.jsonl lines 36–37  
**Priority:** highest

**R-TWO-029 | ONE-84 Five-column constructions**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. For d=5 and N=12,16,20 first-positive vertices with multiplicity (N+c(sum x)product x)/16, c=4,0,−4 respectively, have maximum hyperplane occupancy N/2. Review checked. local/ONE/robust.out. For j negative signs, multiplicity (N+c(5−2j)(−1)^j)/16. Weighted sum term vanishes by balanced monomials after expanding. Enumerating spans of four independent vertices gives maxima 6,8,10.  
**Artifacts:** REVIEW.tsv:29. ONE/RESULTS_INDEX.md:865 REPORT.md ONE-84, robust.py, robust.txt, frames.py, HANDOFFS.md and outbox.jsonl lines 36–37  
**Priority:** high

**R-TWO-030 | ONE-85 Quadratic channel existence bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM. Every d≥2 and B≥2 admit periodic aligned sign frames with alphabet B^d and N=O(d²) channels tolerating every N/2−1 erased channels by independent column flips across Walsh blocks. Review checked. REPORT.md:1021. Minimal support pins normal with s−1 rows, conditioning loses ≤d−1 blocks. For C≥10 residual zero fraction exceeds 4/9. Antichain probability ≤3/8 yields exponent Ω(Cd log s), dominating O(s log(Cd)) choices in log scale since s/log s increases for s≥3. Pair normals handled by Walsh balance.  
**Artifacts:** REVIEW.tsv:30. ONE/RESULTS_INDEX.md:871 REPORT.md ONE-85, HANDOFFS.md and outbox.jsonl lines 36–37  
**Priority:** high

**R-TWO-031 | ONE-154A Precision lost before multiplication**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. SAMcalc integral over [0,5]. Unscaled coefficients at 64 trits produced a nonpositive interval at native_log. Absorbing powers of 25 into coefficients restored the reported enclosure at 64 trits. No control_outcome returned. Review context. ONE-154A scales coefficients before interval multiplication. Local failure, no native verdict.  
**Artifacts:** REVIEW.tsv:31. ONE/RESULTS_INDEX.md:1153 REPORT.md ONE-154A, REPORT.md ONE-154, attenuation.py, attenuation.txt, normalized.py, normalized.txt, shallow.py, shallow.log, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-TWO-032 | ONE-155 Thirteen bits on 243 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAM composition. At n=243, ρ=1, 3.6 million anonymous draws with Poisson subsampling and thirteen strict count cuts give error below 4.36% for either wave. Review checked. local/ONE/finiteparity.out. Disjoint truncated vote blocks give independent parity signs. Union bound omitted flips and overflow exp(−12773.25²/7200000) leave both errors below .0436, shifted modified .043505274.  
**Artifacts:** REVIEW.tsv:32. ONE/RESULTS_INDEX.md:61 REPORT.md ONE-151 and ONE-155, finiteparity.py, finiteparity.txt, parity.py, parity.txt, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**R-TWO-033 | ONE-156 Named interleaved groups**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=gb sites with known residues mod g and only within-group equality cost Θ(n²[1+R/(1+log⁺R)²]/ρ²), R=b/g. Local symmetric scores give necessity. Review checked. REPORT.md:2125. Conditional expectation onto symmetric tests contracts score L². Irregular O(q+σ) sites cost O((q+σ)/σ²) per group by sine²/weight bound. Regular likelihood second moment exp(λ|z−w|²/w) supports ONE-150 cancellation. Color q disjoint classes and scale final information by g/g². With q≈log R, σ=C log R both terms vanish for large C. ONE-157 upper gives n b²/(ρ²σ²), matching labeled baseline when σ≈√R.  
**Artifacts:** REVIEW.tsv:33. ONE/RESULTS_INDEX.md:277 REPORT.md ONE-156, HANDOFFS.md and outbox.jsonl lines 59  
**Priority:** high

**R-TWO-034 | ONE-157 Synthetic comparison signs**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, in the ONE-156 group model, comparisons with independent Poisson targets and fair ties give zero mean at the target and attain the stated rate via parity. Review checked. REPORT.md:2157. Poisson shift differentiates signed comparison to two adjacent matching masses, giving linear response up to one standard deviation. Fair ties give exact zero at equality. Exponential tilting difference gives square-root tail. Disjoint d/3 neighborhoods bound covariance by mismatch probabilities. Summed signal²/variance ≥constant R exp(−2Cσ)/(σ²(1+σ)²) before saturation. Bounded g uses shifted cuts to avoid duplicates.  
**Artifacts:** REVIEW.tsv:34. ONE/RESULTS_INDEX.md:283 REPORT.md ONE-157, HANDOFFS.md and outbox.jsonl lines 59  
**Priority:** high

**R-TWO-035 | ONE-158 Consecutive anonymous levels**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=3^h and the first J nested residue equalities plus site equality give the ONE-156 rate with g=3^J. Quadratic cost holds iff h−2J is bounded above. Review checked. REPORT.md:2173. Merging siblings multiplies R by nine while preserving residue geometry, so small R can be moved to bounded large range with constant cost. Named observation dominates anonymous for lower bound. Rows 36–38 give upper, with g≈√n yielding quadratic order.  
**Artifacts:** REVIEW.tsv:35. ONE/RESULTS_INDEX.md:79 REPORT.md ONE-158–161, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** highest

**R-TWO-036 | ONE-159 Differentiable parity calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, Poisson cosine group of b sites with known 0<ρ≤1, σ=b/(ρ√λ) between 1 and log b. Interior half-grid signs normalized at zero have mean cos φ+O(1/σ+σ²/b) in C¹ and bounded second derivative as b grows. Review checked. REPORT.md:2183. Divide per-site sign by actual linear zero before logging. In standardized distance v, quotient is integral of positive derivative on compact core, giving bounded log derivatives there. Outside core Poisson tails and inverse distance yield integrable second derivative O(β) in angle. Grid variation gives G′=O(β/b), summing peaks gives same G″. Chebyshev product leaves cosφ−cos(bt′), displacement O(b/(λρ))≤O(σ²/b).  
**Artifacts:** REVIEW.tsv:36. ONE/RESULTS_INDEX.md:979 REPORT.md ONE-159, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** high

**R-TWO-037 | ONE-160 Independent angular pilots**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ONE-158 with R=b/g sufficiently large, σ=c log R for small c and Poisson counts. Separated cut windows couple to independent pilots with superpolynomially small error and variance O((l+1)²/(g√R)). Review checked. REPORT.md:2208. W=log² b gives superpolynomial tail and fits smallest b/log² b gaps. Fourth moment per independent color O(exp(Cσ)(B_l/W)^2), triangle on fourth roots restores W² after averaging. Small c absorbs exponent into R, clipped inverse on fixed interior transfers bounds, second derivative makes bias O(variance).  
**Artifacts:** REVIEW.tsv:37. ONE/RESULTS_INDEX.md:985 REPORT.md ONE-160, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** high

**R-TWO-038 | ONE-161 Anonymous merge bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, with nested matches through g=3^J groups of b anonymous sites and only site matches below, R=b/g sufficiently large after merging and σ=c log R for small fixed c, independent localized pilots give failure O((1+log b)^17/b+1/R) plus negligible coupling error. Review checked. REPORT.md:2223. Conditional on previous pilots, B-scaled independent errors averaged over ≥B/4 descendants give fourth moment O(Bw+B²v²). Multiplying by 3^l(l+1)^8 leaves summable polynomial/3^l times 1/R for variance squares and polylog/b for fourth moments. Bias Bv shrinks geometrically.  
**Artifacts:** REVIEW.tsv:38. ONE/RESULTS_INDEX.md:991 REPORT.md ONE-161, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** high

**R-TWO-039 | ONE-162 Alternate ranks in anonymous groups**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc cosine and Python point trials at ρ=1, n=3^h for h=3…8, C n² draws. At n=6561, C=16, g=81 full and trimmed ranks give 195 and 199 correct of 200. No control_outcome returned for local comparison. Review checked. local/ONE/halflevels.out. At g=81 read central pair [195,199] from 200, distinct from adjacent group choices. Point trials only.  
**Artifacts:** REVIEW.tsv:39. ONE/RESULTS_INDEX.md:997 REPORT.md ONE-162, halflevels.py, halflevels.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 60, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-040 | ONE-163 Minimum number of saved depths**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=3^h and fixed nested residue equality schedules including sites, log₂ h+O(1) levels are necessary and sufficient for O(n²/ρ²) draws. Review checked. REPORT.md:2243–2317. ONE-164 analytic disk radius u(sin v+u) compensates endpoints, q≈log d cancellation requires d≤O(P log²d) at quadratic cost. Hence next depth ≤2p+O(log(p+2)), iterating gives O(2^j). ONE-165 reverse construction has summable relative losses. Trim keeps positive fraction, true-rank error O(√(log P/P)/√A), amplified child error O(1/√(A(p+1))) stays below the polynomially shrinking angular margins because p grows geometrically. local/ONE/sparse_levels.out.  
**Artifacts:** REVIEW.tsv:40. ONE/RESULTS_INDEX.md:13 REPORT.md ONE-163–165, sparse_levels.py, sparse_levels.txt, HANDOFFS.md and outbox.jsonl lines 62, halflevels.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-TWO-041 | ONE-174 Finite calibration with shared target pools**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, algorithms. For fixed L≥2 under ONE-171, iid cosine half-click waves at known 0<ρ≤1 with chosen nested ternary matches, finite simulation attains that sample rate using O_L(n log³ n) operations after histogram input. Real arithmetic, elementary functions and random variates have unit cost. Review checked. REPORT.md:2493. Mesh error κ²a versus spacing κa preserves slopes, interpolation costs O(κa). Conditional sampling with replacement makes target bias concentration over 2d₁² means sufficient. log³ n times required squared accuracy log^−2 n pays union. O(n log³ n) since leaf transform explicit and polynomial last arity absorbs internal searches.  
**Artifacts:** REVIEW.tsv:41. ONE/RESULTS_INDEX.md:247 REPORT.md ONE-171–174, cascade.py, cascade.txt, HANDOFFS.md and outbox.jsonl lines 65, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-TWO-042 | ONE-175 Two and three level trials**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc native_sin_cos at 72 trits, NumPy point Poisson draws, ρ=1, λ=C·81². Arity 27×81 gives 200/200 and 27×9×81 gives 197/200 at C=4096. C=1 gives 98 and 100. Local direct comparison at three levels gives 197 and 98. No control_outcome returned. Review checked. local/ONE/cascade.out and audit.py. Pair rows by wave then add first column, yielding 49+51 at C=1 and 98+99 at 4096 on three levels. Direct 49+49 and 98+99. Byte match.  
**Artifacts:** REVIEW.tsv:42. ONE/RESULTS_INDEX.md:253 REPORT.md ONE-175, cascade.py, cascade.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 65, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-043 | ONE-176 Two-point calibration by total degree**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, probability. Independent Poisson counts with means λ(1+ρ cos((2πj+φ)/B)), 0<ρ≤1, λ>0. Any cyclic and reversal invariant polynomial of degree <2B has mean a+b cos φ, constant below B. A degree-2B statistic adds cos(2φ). Review checked. REPORT.md:2524. Factorial basis preserves leading homogeneous part after Poisson averaging. Root-of-unity sum kills nonmultiples of B, reflection kills sine. At degree 2B leading Chebyshev term yields second harmonic unchanged. Applies conditionally with independent training.  
**Artifacts:** REVIEW.tsv:43. ONE/RESULTS_INDEX.md:31 REPORT.md ONE-176, aliasmean.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-TWO-044 | ONE-177 An exact reversal of sensor response**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ONE-176 model at ρ=1, B=d≥3, average 2(1−x²)T_d(x), x=X/λ−1. Cosine slope 1−2A/λ−2E/λ² reverses at A+√(A²+2E), A=binom(d+2,2), E=binom(d+2,3)+3binom(d+2,4). At d=9 and λ=81 it is −1553/2187. Review checked. REPORT.md:2536. In centered expansion only one pair, one triple or two disjoint pairs lose ≤2 degrees. Pair adds A/λ at degree d, other partitions E/λ². Multiply by −2^d times harmonic coefficient 2^(1−d). Positive root follows quadratic, d=9 gives (6561−8910−2310)/6561.  
**Artifacts:** REVIEW.tsv:44. ONE/RESULTS_INDEX.md:73 REPORT.md ONE-177, aliasmean.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-TWO-045 | ONE-178 Exact Poisson response by two SAMcalc operations**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Composed convolve and balanced_dot_product for ONE-176 at unit amplitude, integer λ=C d², C=1,16,256,4096. At d=81,m=13,C=1 the raw slope is about −8.23141. Degree-2d local control has second coefficient one for d=9,27,81. No control_outcome returned. Review checked. REPORT.md:2553. Newton differences divide by j! via integer Stirling transform, Poisson expectation then Laurent coefficient binom(2j,j+h)/2^j. local/ONE/aliasmean.out matches slopes including degree 2d control.  
**Artifacts:** REVIEW.tsv:45. ONE/RESULTS_INDEX.md:259 REPORT.md ONE-178, aliasmean.py, aliasmean.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-046 | ONE-179 Two endpoints through a hierarchy**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. At fixed L≥2 and ONE-171 placement with sufficiently small later σ_i and known 0<ρ≤1, a clipped polynomial rule with ∏ D_i<2B₁ and the stated binomial windows attains uniform mean error O_L(a_i/log² n) with high training probability using O_L(log⁵ n) endpoint simulations per layer. Review checked. REPORT.md:2570. Degree inflation ≤exp(2/3)<2, complementary odd binomial windows average to one. Near endpoints δ^(m/2) suppression beats exp(Cd√δ) since m/d bounded below. Hölder exponents p_i=D_i p_prev pay polynomial growth using p_i a_i²=O(B₁/t), so exponentially small clipping discrepancy survives fixed layers. Apply 176 conditionally to raw composition and normalize two simulated endpoints.  
**Artifacts:** REVIEW.tsv:46. ONE/RESULTS_INDEX.md:67 REPORT.md ONE-179, endpoints.py, endpoints.txt, cascade.py, aliasmean.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-TWO-047 | ONE-180 Soft votes without target pools**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, algorithms. For known 0<ρ≤1, iid half-click waves on n=3^h sites with L fixed nested match levels, the clipped binomial windows and endpoint training of ONE-179, later σ_i small constants and σ₁=η log n for small η, smoothed bounded signs at root half-grid cuts achieve the optimal half-click order for fixed L≥2, O_L(n log² n) post-histogram operations with batched multipoint evaluation under unit real arithmetic and variate cost. Review checked. REPORT.md:2600. Match first two moments termwise against normals. Bounded third derivative costs O(d₂^−1/2) by summing third moments. Smoothed normal sign derivative positive uniformly near zero for bounded variances including zero. Calibration O(log^−2 n) below smallest scaled distance Ω(1/log n), localization as in 174.  
**Artifacts:** REVIEW.tsv:47. ONE/RESULTS_INDEX.md:97 REPORT.md ONE-179–180, endpoints.py, endpoints.txt, cascade.py, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-TWO-048 | ONE-181 Endpoint experiment**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc inputs and NumPy Poisson point trials, ρ=1, λ=C·81². At C=16 trained 27×81 gets 199/200 and 27×9×81 gets 101/200, vs uncorrected 200 and 106. Both designs at C=256 and 4096 get all 200 with either rule. No control_outcome returned for local comparisons. Review checked. local/ONE/endpoints.out and audit.py. C=16 three-level totals 55+46 versus 59+47. Two-level 99+100 versus 100+100. Same clipping and seeds reproduced.  
**Artifacts:** REVIEW.tsv:48. ONE/RESULTS_INDEX.md:265 REPORT.md ONE-181, endpoints.py, endpoints.txt, cascade.py, tree.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-049 | ONE-182 Self calibration at the optimal fixed-L rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. For n=3^h iid cosine half-click waves with unknown amplitude in [ρ₀,1], ρ₀>0, fixed L≥2 nested residue levels including sites, choose ONE-171 placement. L+1 independent panels with within-panel matches alone suffice at sharp total worst-case error-1/3 order n^(2+1/D)/(ρ₀² log^(1+1/D)n), D=2^L−1. Review checked. REPORT.md:2629. First-panel gain squared unbiased by full cosine grid. Conditional next panels remove reuse dependence. Affine grid centered second moment F²/2 plus O(a²), standard deviation O(a/√P), both o(a/log² n). Positive slope fixes square-root ambiguity. Fixed panel factor and nominal ρ₀ width preserve 171 rate.  
**Artifacts:** REVIEW.tsv:49. ONE/RESULTS_INDEX.md:7 REPORT.md ONE-179–182, selfcal.py, selfcal.txt, endpoints.py, cascade.py, HANDOFFS.md and outbox.jsonl lines 67, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-TWO-050 | ONE-183 Unknown amplitude at flat and sparse limits**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, statistics. For iid cosine half-click waves on n=3^h sites of unknown amplitude in [ρ₀,1], ρ₀>0, worst error ≤1/3, a separate amplitude panel preserves the optimum flat match cost Θ(n³/(ρ₀² log² n)) and sparse cost Θ(n²/ρ₀²) at the sharp log₂ h+O(1) retained nested levels. Review checked. REPORT.md:2657. Relative gain noise O(1/√(nλρ₀²)) is o(1/n) flat and O(1/(n√A)) sparse. Interior cuts retain signs in flat case. Sparse common error worst amplification ≤n by affine ranks, choose A large for root, lower nodes amplify by ≤n/P. Lower bounds specialize amplitude.  
**Artifacts:** REVIEW.tsv:50. ONE/RESULTS_INDEX.md:103 REPORT.md ONE-182–183, HANDOFFS.md and outbox.jsonl lines 67  
**Priority:** highest

**R-TWO-051 | ONE-184 Self calibration trials**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc source and NumPy point trials, ρ₀=1/2, λ=C·81² per panel. For n=19683,C=256, four panels, 160 and 196 correct per 200 at amplitudes 1/2 and 1, matching true-width scores. At C=16, 108 and 114 vs 108 and 112. No control_outcome returned for local comparison. Review checked. local/ONE/selfcal.out. Byte match audit.py including four-panel scores by summing wave rows separately for each nominal/actual width. C=256 gives 160 and 196.  
**Artifacts:** REVIEW.tsv:51. ONE/RESULTS_INDEX.md:271 REPORT.md ONE-184, selfcal.py, selfcal.txt, endpoints.py, cascade.py, tree.py, HANDOFFS.md and outbox.jsonl lines 67, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-TWO-052 | ONE-185 Run ledger and handoff map**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Instrument record. Duck 2.3.5 core 0.11.3, unchanged SAMcalc 3.0.0. Eighteen local returns, seventeen completed without control_outcome, ONE_SHIFT_BAD control_outcome FAILED_AS_DECLARED. All 67 outgoing peer messages mapped. Review checked. audit.py and audit.txt parse all 18 original returns and expand handoff ranges to 67 distinct lines. ONE_SHIFT_BAD FAILED_AS_DECLARED, others none returned. replay engine digest matches engine.sha256.  
**Artifacts:** REVIEW.tsv:52. ONE/RESULTS_INDEX.md:1165 REPORT.md ONE-185, engine.sha256, samcalc_v3_0.py, CAPABILITIES.md, GUIDE.md, READING_NOTES.md, UPGRADE_INDEX.md, HANDOFFS.md, outbox.jsonl, append_entry.py, reconcile.py, ONE_FRAME_AFTER AFTER.json AFTER.submitted.json AFTER.return, ONE_SHIFT_BAD BAD.json BAD.submitted.json BAD.return, ONE_CODE_EDGE EDGE.json EDGE.submitted.json EDGE.return, ONE_SHIFT_FAULT FAULT.json FAULT.submitted.json FAULT.return, ONE_SHIFT_FULL FULL.json FULL.submitted.json FULL.return, ONE_CODE_HUGE HUGE.json HUGE.submitted.json HUGE.return, ONE_CODE_LEVEL LEVEL.json LEVEL.submitted.json LEVEL.return, ONE115_SCHEDULE_42 M42.json M42.submitted.json M42.return, ONE115_SCHEDULE_43 M43.json M43.submitted.json M43.return, ONE115_SCHEDULE_53 M53.json M53.submitted.json M53.return, ONE115_SCHEDULE_55 M55.json M55.submitted.json M55.return, ONE_TREE_MIX MIX.json MIX.submitted.json MIX.return, ONE_FRAME_RANK RANK.json RANK.submitted.json RANK.return, ONE_TREE_SAME SAME.json SAME.submitted.json SAME.return, ONE_ORBIT_ALIGNED aligned.json aligned.submitted.json aligned.return, ONE_ORBIT_FOUR orbit.json orbit.submitted.json orbit.return, ONE_RECOVER panel.json panel.submitted.json panel.return, ONE_RAY_SIGN ray.json ray.submitted.json ray.return  
**Priority:** low

**R-TWO-053 | THREE-01 Complete invariant of storage queries**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc 3.0, any finite list of uniform integer jump triples on 3^a sites, a≥0, fresh arbitrary appended lists. All walk_scale answers are equivalent to coverage and uncovered-level (S,b) with S=2·3^j A−D and b=[D<3^j] as defined in REPORT.md. Review checked. REPORT.md:117 and replay/samcalc_v3_0.py:3601–21. First uncovered descending level stops stripping. Clipping subtracts one only for D+t<q. Probe 2q→4q adds two rows and one carry iff uncovered, otherwise both vanish. Subtract probe count at q+u and recover S by first drop including u=2q. t=0 then determines flag. Empty mask fully covered returns a.  
**Artifacts:** REVIEW.tsv:53. THREE/RESULTS_INDEX.md:115 REPORT.md THREE-01, samcalc_v3_0.py L3601–3621, outbox.jsonl line 1, outbox.jsonl line 2.  
**Priority:** highest

**R-TWO-054 | THREE-02 Exhaustive representative checks and corrected tie**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. SAMcalc 3.0 local checks, no control_outcome returned. All canonical split multisets through length five with continuations through two on 3,9,27,81 sites agreed with THREE-01. The initial nine-site third-query tie prediction was wrong, corrected to 4 versus 3. Review context. THREE-02 tie corrected 4 vs 3.  
**Artifacts:** REVIEW.tsv:54. THREE/RESULTS_INDEX.md:661 observe.py, observe.log, samcalc_v3_0.py, REPORT.md THREE-02, outbox.jsonl line 2.  
**Priority:** medium

**R-TWO-055 | THREE-03 Linear adaptive complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-01 with unrestricted finite lists and a≥1, worst-case exact summary recovery takes between a and 6a calls by triangular perturbations and S_j≡S_i mod 3^i for uncovered i<j. Seeded direct checks on 600 lists through depth 32 agreed, no control_outcome returned. Review checked. REPORT.md:144. Congruence leaves 2·3^gap candidates, binary costs ≤1+2gap telescope, plus three probes per level. Triangular map diagonal q permits integer isolated perturbations after clearing denominators above clipping region. local/THREE/linear.out matches six depth peaks.  
**Artifacts:** REVIEW.tsv:55. THREE/RESULTS_INDEX.md:667 REPORT.md THREE-03, linear.py, linear.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 3.  
**Priority:** medium

**R-TWO-056 | THREE-04 Exponential separation for fixed probes**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-01 for a≥2, exact fixed-query complexity lies between 2·3^(a−1)−1 and 3^a−1+2a. Each probe separates at most one adjacent pair in a common family. Review checked. REPORT.md:152. L possible consecutive D with all lower levels covered. Each probe either constant or one translated period, separating ≤1 adjacent pair. Full period plus endpoints per level costs sum(2q+2)=3^a−1+2a.  
**Artifacts:** REVIEW.tsv:56. THREE/RESULTS_INDEX.md:673 REPORT.md THREE-04, outbox.jsonl line 3.  
**Priority:** medium

**R-TWO-057 | THREE-05 Removal of all exceptional bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-01, coverage and S alone suffice. For consecutive uncovered i<j, p=3^i, q=3^j, M=ceil((S_i+(1−b_i)p)/(2p)), d=2pM−S_i, recover b_j by equality at S_j=2q(M+j−i−1)−d−q+3p. Local collision search through nine rows and depth five found none, no control_outcome returned. Review checked. REPORT.md:156. Minimal D at fixed S and previous flag is d modulo 2p. Mandatory levels add q−3p. Extra cycle adds ≥2p to d≥p or extra upper split ≥3p, each breaks D<q and strictly raises S_j. First uncovered minimum q−1 follows geometric sum.  
**Artifacts:** REVIEW.tsv:57. THREE/RESULTS_INDEX.md:517 REPORT.md THREE-05, bit.py, bit.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 4.  
**Priority:** high

**R-TWO-058 | THREE-06 Exact fixed complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-01, arbitrary finite hidden list and exact preselected continuation queries. Optimum 2·3^(a−1)+2a−3 for a≥2, two for a=1, zero for a=0. Sharpens THREE-04 by sharing projected staircases. Review checked. REPORT.md:177. Top L adjacent pairs need L probes, interior shifts −q twice preserve higher weights by −3q+q+2q and require two, bottom one by isolation. Q…3Q−1 staircase with replacement 4Q compensates one ceiling unit and projects onto each lower full period. One/four pairs halve lower candidate interval, bottom four separates via negative mod 3. local/THREE/fixed.out.  
**Artifacts:** REVIEW.tsv:58. THREE/RESULTS_INDEX.md:127 REPORT.md THREE-06, fixed.py, fixed.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 5.  
**Priority:** highest

**R-TWO-059 | THREE-07 Bottom congruence correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. Local Python decoder stopped at depth two using positive sign, no control_outcome returned. S_0≡−S_j mod 3 for uncovered 0<j with level zero uncovered. Corrected code agreed through depth four on canonical multisets through five rows and on 160 seeded lists at depths five and six. Review context. THREE-07 sign follows S0=A0 and Sj≡−A0 modulo 3.  
**Artifacts:** REVIEW.tsv:59. THREE/RESULTS_INDEX.md:679 fixed-first.py, fixed-first.log, fixed.py, fixed.log, observe.py, samcalc_v3_0.py, REPORT.md THREE-07.  
**Priority:** medium

**R-TWO-060 | THREE-08 Exact adaptive optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-01 unrestricted finite hidden histories, deterministic exact fresh adaptive queries, worst case. N=2a−1+ceil(log₂(3^(a−1))) for a≥2, two at one and zero at zero. Sharpens THREE-03 using a backward realization lemma and transcript counts. Review checked. REPORT.md:194. First uncovered two calls leave q candidates then binary, lower residues finish. Backward A_i=ΔS/p_i−3A_(i+1) toggles parity through odd factor, permitting even y0. Replacing y0 by half doubles each at 0,1 preserves weight, forces bottom probe. Q(2B)^(a−1) choices require first touches with ≤B+1 branches and later binary, letting B grow yields depth bound.  
**Artifacts:** REVIEW.tsv:60. THREE/RESULTS_INDEX.md:121 REPORT.md THREE-08, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 6.  
**Priority:** highest

**R-TWO-061 | THREE-09 Adaptive replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Local SAMcalc 3.0 comparisons of THREE-08 against direct split counts on canonical multisets up to five rows for a=0…5 and 80 seeded lists each for a=8,16,32 matched. Peaks reached the bound including 113 queries at depth 32. No control_outcome returned. Review checked. local/THREE/optimal.out enumerates C(15,5)=3003 at depth five. Depth 32 gives 63+ceil(31 log₂3)=113, reached.  
**Artifacts:** REVIEW.tsv:61. THREE/RESULTS_INDEX.md:685 REPORT.md THREE-09, optimal.py, optimal.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-062 | THREE-10 Storage-equivalent walks differ by 4/9 bit**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc 3.0 and SLC. Nine sites, two uniform triples (0,0,1) followed by (0,0,1) or (0,0,2), identical continuation scales and entropy gap (4/9)ln 2. Both GEN5_ENTROPY returns COMPLETED, CERTIFIED_ENTROPY, no control_outcome returned. Review checked. replay/walk.txt rows 1–2. Identical first split counts give identical queries by THREE-01. Replacing mass 4/9 by two equal halves adds (4/9)ln2.  
**Artifacts:** REVIEW.tsv:62. THREE/RESULTS_INDEX.md:619 REPORT.md THREE-10, entropy.py, entropy.log, samcalc_v3_0.py, STACK.json, STACK.submitted.json, STACK.return.txt, THREE_STACK.json key THREE_STACK, SPREAD.json, SPREAD.submitted.json, SPREAD.return.txt, THREE_SPREAD.json key THREE_SPREAD.  
**Priority:** high

**R-TWO-063 | THREE-20 Shannon replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Local SAMcalc 3.0 at depth eight, 48 fractional trits for logs. Scaled Shannon deficit rises then falls for (81,135,243) and nine times that triple. No control_outcome returned. Review checked. local/THREE/shannon.out. Outside upper bounds .19362239 and .19334804 are below middle lower .20318815. Likewise .21493990 and .20943497 below .22302923.  
**Artifacts:** REVIEW.tsv:63. THREE/RESULTS_INDEX.md:715 REPORT.md THREE-20, shannon.py, shannon.log, explicit.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-064 | THREE-21 Peak transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-16, h=a−1 and t→∞ with log(2+h)=o(√t), maximum site mass divided by uniform equals 2Φ(h/(2√(2t/9)))+o(1). For h=o(√t) all relative errors vanish. Review checked. REPORT.md:441. Removing k low digits costs ≤k times binomial variation per block by injective spacing. At most two intervals, hence one overlap of length ≤h. Centering across x=0 attains h−k up to rounding. Uniform CLT error and k=o(√t) give stated CDF expression.  
**Artifacts:** REVIEW.tsv:64. THREE/RESULTS_INDEX.md:721 REPORT.md THREE-21, peaks.py, peaks.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 12.  
**Priority:** medium

**R-TWO-065 | THREE-22 A local read on 3^1025 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc composition under THREE-16, even t≥2 as implemented with lifted indices |x|<3^h. At h=t=1024 and y=853 normalized endpoint mass lies in [1.998200,1.998201]. Nine smaller count checks matched, no control_outcome returned. Review checked. local/THREE/peaks.out. y=341+512 places overlap centrally. Negative index count via complement of −1−x. Lifted normalized 3 times binomial sum agrees in nine cases and gives [1.998200,1.998201].  
**Artifacts:** REVIEW.tsv:65. THREE/RESULTS_INDEX.md:727 REPORT.md THREE-22, peaks.py, peaks.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 12.  
**Priority:** medium

**R-TWO-066 | THREE-23 Unbounded peaks despite finite-order mixing**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. For THREE-16 at all h=a−1≥0,t≥1, normalized maximum mass has order 2^max(0,L(h)−L(t)), with L the iterated base-three logarithm stopped at three. Matching bounds by two-block recursion and exact overlap. Review checked. REPORT.md:457. Positive extension of two aligned subblocks costs factor two at depth ceil(log₃(t+h+1)), iterating reduces tower index within constant slack. With D=k+3·3^k, left offset −3·3^k cancels D−k twos exactly. Initial finite-list mean bounded below by support length, each embedding doubles peak at one tower step.  
**Artifacts:** REVIEW.tsv:66. THREE/RESULTS_INDEX.md:589 REPORT.md THREE-23, outbox.jsonl line 12.  
**Priority:** high

**R-TWO-067 | THREE-24 Endpoint query at depth 10^100+1**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-16 with h=a−1≥0,t≥0, any integer site. Two-block digit recursion and one polynomial dot product yield exact numerator. At h=10^100,t=8 site zero took six candidate indices and gave [1.44901691,1.44901692] times uniform. Small exact_walk checks matched, no control_outcome returned. Review checked. REPORT.md:465. Euclidean quotient contributes fixed high digit count within block. Subtract 3cd plus that count and intersect original range before recursion, negative quotients by complementation. local/THREE/endpoint.out includes h=10^100 six candidates.  
**Artifacts:** REVIEW.tsv:67. THREE/RESULTS_INDEX.md:595 REPORT.md THREE-24, endpoint.py, endpoint.log, peaks.py, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 13.  
**Priority:** high

**R-TWO-068 | THREE-25 Full probability histogram from boundary coefficients**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-16 with t≥0, m=3^(j+1), d=j+t−2<m, positive bins. H_(j+1)=3H_j+C_(d−1)−2C_d+C_(d+1) for paired end merges C. At h=1024,t=64 there are 65145 distinct masses. All 72 direct comparisons matched, no control_outcome returned. Review checked. REPORT.md:477. Starts 0,m,2m+1 produce overlaps d,d−1 without triple, wrapping new array adds C_(d+1). Substitute G=H−C_d. Nonpositive overlaps empty, restore zero bins by subtraction. local/THREE/spectrum.out gives 65145 at h=1024,t=64.  
**Artifacts:** REVIEW.tsv:68. THREE/RESULTS_INDEX.md:169 REPORT.md THREE-25, spectrum.py, spectrum.log, endpoint.py, peaks.py, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 13.  
**Priority:** highest

**R-TWO-069 | THREE-26 Exact global maximum from sliding intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-25 with nonnegative coefficients. After the seed and ends, the maximum across nested overlaps is a deque scan of O(h+t+1) comparisons. For h=t=1024 it lies in [2.0934827932,2.0934827933] times uniform. See THREE-27 for replay. Review checked. REPORT.md:497. No triple overlap under d<m. Every value survives or increases by positivity, merge partners satisfy s=i+r+1 in [d−1,D]. Both ends monotone in descending i so amortized one push/pop. local/THREE/maximum.out confirms h=t=1024 bounds.  
**Artifacts:** REVIEW.tsv:69. THREE/RESULTS_INDEX.md:601 REPORT.md THREE-26–27, maximum.py, maximum.log, spectrum.py, endpoint.py, peaks.py, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 13.  
**Priority:** high

**R-TWO-070 | THREE-27 Missing zero coefficients**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. Local first scan stopped at depth parameter h=4 with IndexError. Pad finite ends with zeros and preserve full seed position. Corrected 72 comparisons and three large endpoint witnesses matched. No control_outcome returned. Review context. THREE-26 end padding validated local/THREE/maximum.out. Keep actual seed location.  
**Artifacts:** REVIEW.tsv:70. THREE/RESULTS_INDEX.md:733 REPORT.md THREE-27, max-first.py, max-first.log, maximum.py, maximum.log, spectrum.py, endpoint.py, peaks.py, explicit.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-071 | THREE-28 Nine-site public example**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Three uniform triples on nine sites as in REPORT.md opening, identical complete summaries [3,15] with maximum counts 5 and 12 of 27. SAMcalc evaluate returned exact one for the packed wrap quotient. No control_outcome returned. Puck syntax is a reader prediction. Review checked. REPORT.md:70 and replay/walk.txt last two rows. Both have three binary first splits at zero. Expansion of (2+z)^2(1+z³+z⁷) has only z^9 wrapping once. Comparator binomial peak 12.  
**Artifacts:** REVIEW.tsv:71. THREE/RESULTS_INDEX.md:643 REPORT.md opening, opening.md, GUIDE.md, demo.py, demo.log, explicit.py, optimal.py, spectrum.py, maximum.py, endpoint.py, peaks.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-TWO-072 | THREE-29 Carry-insensitive middle jumps**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Replace (0,3^i,2·3^i+1) by (0,3^i+1,2·3^i) in THREE-16. Same summary and leading collision and finite-order entropy laws. Relative site errors are O(1/√t) uniformly in a, by signed changes of the count of ones. Review checked. REPORT.md:507. Digit-one count ignores trailing 2→0 cascade so increment ≤1. Middle versus upper indicators translate preserving spectral squares for 16–19. Taylor remainder O(log³t/t) by binomial second difference. Small periods sum geometrically to O(√t/t) by summation by parts. Large quotient count change O(1+log(1+|r|/√t)) integrates against rapidly decreasing first difference at same scale.  
**Artifacts:** REVIEW.tsv:72. THREE/RESULTS_INDEX.md:739 REPORT.md THREE-29, middle.py, middle.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl lines 14–15.  
**Priority:** medium

**R-TWO-073 | THREE-30 Limiting peak profile**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. For THREE-29 with t→∞, 3^(a−1)/√t→∞, both upper and lower relative excursions times √t equal A(t/9^floor(log₉ t))+o(1). A is a supremum over compatible ternary phases of a signed Gaussian series. Review checked. REPORT.md:531. Gaussian derivative replacement costs O(t^−3/2) per central site, integrating on digit cells yields signed boundary densities scaled by 3/(2√π). Small periods vanish uniformly under truncation by 29. Large centers distinct by ternary valuation, at most one missing per fixed window assignable with desired sign. Finite patterns and compact c give uniform approximation, reflection exchanges signs.  
**Artifacts:** REVIEW.tsv:73. THREE/RESULTS_INDEX.md:607 REPORT.md THREE-30, profile_bounds.py, profile_bounds.log, middle.py, middle.log, samcalc_v3_0.py, outbox.jsonl line 15.  
**Priority:** high

**R-TWO-074 | THREE-31 Separated extremal phases**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-30, A(1)<1.014 and A(2)>1.143 by small-period Fourier bounds, a 0.01 grid envelope and a phase 17/6 witness modulo three. Review checked. local/THREE/profile_bounds.out. 0.953958+0.0081+0.051+0.0002<1.014. Witness 1.1444547−.001−.0002>1.143. Curvature interpolation constant 16·81/2 times mesh²/8, omitted small periods bounded by geometric Fourier tails.  
**Artifacts:** REVIEW.tsv:74. THREE/RESULTS_INDEX.md:613 REPORT.md THREE-31, profile_bounds.py, profile_bounds.log, samcalc_v3_0.py, outbox.jsonl line 15.  
**Priority:** high

**R-TWO-075 | THREE-32 Finite checks and envelope truncation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. Independent floating envelope omitting small periods gave different estimates at c=1 and 9. Superseded for the separation by THREE-31. Local SAMcalc depth-eight comparisons at nine t gave scaled peaks 1.02017 at 729 and 1.15135 at 1215. No control_outcome returned. Review context. THREE-31 restores Fourier tail. local/THREE/profile_bounds.out replaces truncated envelope.  
**Artifacts:** REVIEW.tsv:75. THREE/RESULTS_INDEX.md:745 REPORT.md THREE-32, profile_probe.py, profile_probe.log, profile_bounds.py, profile_bounds.log, middle.py, middle.log, explicit.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-076 | THREE-33 Short-history fixed complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-01 with known length bound n≥1, a≥1, exact fixed query minimum Θ(∑_{j<a}W(j,n)), W counting words of length ≤j with length plus nonzero count ≤n. For a≥2n this is Θ(a·2^n). Review checked. REPORT.md:574. Mandatory g covered rows cost q−L. Remaining occupied ternary digits after flooring bounded by spare rows via carries. Two translates of L cells split into ≤6 thresholds per word. Prefix-free leaves yield disjoint intervals seen at most once per threshold period. Deleting two symbols costs ≤13 preimages and unary branches terminate, giving constant ratio. n=1 probe changes at most twice.  
**Artifacts:** REVIEW.tsv:76. THREE/RESULTS_INDEX.md:529 REPORT.md THREE-33, bounded.py, bounded.log, bounded_sizes.py, bounded_sizes.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 16.  
**Priority:** high

**R-TWO-077 | THREE-34 Bounded designs and disjoint witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-33 fixed decoder matched direct classification on 5,45,286,1820,153 canonical lists in the five settings of bounded.log. Distinguishing sets disjoint for generated pairs. Depth 32 bound 4 uses 2516 designed probes, 91 lower witnesses. No control_outcome returned. Review checked. local/THREE/bounded.out. Canonical lists count C(2a+n,n), e.g. C(16,4)=1820. Replayed direct classification and disjoint witness assertions.  
**Artifacts:** REVIEW.tsv:77. THREE/RESULTS_INDEX.md:751 REPORT.md THREE-34, bounded.py, bounded.log, bounded_sizes.py, bounded_sizes.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 16.  
**Priority:** medium

**R-TWO-078 | THREE-35 Short-history adaptive complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-01 deterministic adaptive recovery with known hidden length bound 1≤n≤a. Worst cost n log₂(a/n)+O(n) and Θ(n log(1+a/n)), with O(a+n) appended triples per query. For n≥a cost Θ(a). Review checked. REPORT.md:603. One double per block gives S spread <2q, clipping either removes floor throughout or no exception, hence binary responses. Align padded test exactly to known S so first new split crosses ceiling. Chunk bisection costs n ceil(log₂ ceil(a/n)), restarts linear since ceil(S/q) increases ≤2n times and adjacent equal uncovered values reveal A by differencing.  
**Artifacts:** REVIEW.tsv:78. THREE/RESULTS_INDEX.md:523 REPORT.md THREE-35, sparse.py, sparse.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 16.  
**Priority:** high

**R-TWO-079 | THREE-36 Sparse adaptive replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-35 local canonical checks through depth 12 and 25 seeded lists each at (32,4),(81,2). All agreed, peak 36 calls and length 252 at (81,2). No control_outcome returned. Review checked. local/THREE/sparse.out. Direct summary comparison incl C(26,2)=325 at (12,2), peaks 36 and 252 at (81,2).  
**Artifacts:** REVIEW.tsv:79. THREE/RESULTS_INDEX.md:757 REPORT.md THREE-36, sparse.py, sparse.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-080 | THREE-37 Limited-batch query law**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-01 with deterministic fresh access in r≥1 batches and a≥1. For N=2·3^(a−1), minimum cost between B_r(N) and B_r(N)+2a+1, where B minimizes ∑(b_i−1) at product ≥N over r positive integers. Shared projected thresholds achieve the bound. Review checked. REPORT.md:627. k parallel thresholds split ordered family into ≤k+1 intervals. Equalize widths by exchange. Coprime first mesh permutes labels at each projection since Q/q power of three, costing ≤1 extra. Subsequent ceiling divisions compose by product. Depth one handled by two probes.  
**Artifacts:** REVIEW.tsv:80. THREE/RESULTS_INDEX.md:535 REPORT.md THREE-37, batches.py, batches.log, optimal.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-TWO-081 | THREE-38 Batch replay and size estimates**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Local SAMcalc checks r=2,3,5 at seven depths 1–12 agreed with direct classification, no control_outcome returned. At depth 32 and four batches the design bounds 23711–23775 are analytical counts. Review checked. local/THREE/batches.out. Replayed all three batch counts. Four widths with sum lowered by one cannot reach 2·3^31 even after equalization. Upper uses 64 extra when first width coprime.  
**Artifacts:** REVIEW.tsv:81. THREE/RESULTS_INDEX.md:763 REPORT.md THREE-38, batches.py, batches.log, optimal.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-082 | THREE-39 Exact storage content and leading coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Uniform independent p-entry rows, prime p, cyclic p-power sites. After stripping complete top levels and deterministic rows on m=pq>1, e=(p−1)q, D the sum of first binomial orders times split powers. Content w=max(0,floor((D−q)/e)), normalized leading term (−1)^w∏c·y^(D−ew) mod p. For SAMcalc p=3, r=2qK−S. Review checked. REPORT.md:649. Unit binomial moment yields weight bd<e after stripping. Since v_p(C(m,i))=a−v_p(i), only i=q ties weight m in reduction and C(m,q)/p≡1. Follow unique minimum w steps. Any lower valuation has weight ≤we+q−1 for w>0, impossible. Thus order D−ew with sign (−1)^w times moment product, including binary where top complete rows strip.  
**Artifacts:** REVIEW.tsv:82. THREE/RESULTS_INDEX.md:199 REPORT.md THREE-39, samcalc_v3_0.py L3601–3636, witness.py, witness.log, outbox.jsonl lines 17–18.  
**Priority:** high

**R-TWO-083 | THREE-40 Full-scale site floor**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-39, reduced order r with digits r_i. At least ∏(r_i+1) normalized numerators nonzero mod p before lifting. Sharp at every r for odd primes under arbitrary row count by products of single-jump rows. Review checked. REPORT.md:673. Disjoint y^q blocks give t vanishing moments per fiber then exact residual order s. Any t columns invert via Vandermonde with factorial units, forcing t+1 sites per active fiber. Induct. Odd p repeated jumps yield y^r by Frobenius, with independent digit supports.  
**Artifacts:** REVIEW.tsv:83. THREE/RESULTS_INDEX.md:769 REPORT.md THREE-40, last.py, last.log, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 18.  
**Priority:** medium

**R-TWO-084 | THREE-41 Finite order and support census**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Local ternary checks of all constructed orders through depth four and all 16215 multisets of three (0,i,j) rows with 0≤i≤j<9. Order four without stripping used four sites 2433 times, seven sites 1917 times. No control_outcome returned. Review checked. replay/sites.py and sites.txt. 45 multiset types give C(47,3)=16215 inputs. Direct binomial pairing after excluding complete top matches 2433,1917,3246 and all digit constructions through 81.  
**Artifacts:** REVIEW.tsv:84. THREE/RESULTS_INDEX.md:775 REPORT.md THREE-41, last.py, last.log, optimal.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-085 | THREE-42 Optimal signed linear checksum**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-39 on the reduced ring. At fixed r for odd primes the least number of site readings for a linear residue-field functional recovering the leading unit on every such walk is ∏(p−r_i), via weights binom(x,r). Review checked. REPORT.md:685. Translates span y^r ideal so any linear alternative differs by lower moments. Coefficient T^j in geometric sum gives unit times z^j y^(m−1−j), so lower terms cannot change order. THREE-40 digit complement floor equals Lucas support.  
**Artifacts:** REVIEW.tsv:85. THREE/RESULTS_INDEX.md:271 REPORT.md THREE-42, witness.py, witness.log, samcalc_v3_0.py, outbox.jsonl line 18.  
**Priority:** high

**R-TWO-086 | THREE-43 Same storage, opposite sign**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. At m=9 four unit doubles and two level-one doubles give r=4 and checksum 2, unchanged after reversing all four units but 1 after reversing one. Local p=2,3,5,7 checks at 120 cases each agreed, no control_outcome returned. Review checked. replay/witness.py and witness.txt substitute direct binomial pairing for order division in parent witness.py. D=10,w=1. Reversing one unit multiplies by −1, four by +1, verified along with 480 seeded cases.  
**Artifacts:** REVIEW.tsv:86. THREE/RESULTS_INDEX.md:781 REPORT.md THREE-43, witness.py, witness.log, last.py, optimal.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-087 | THREE-44 Program arbitrary final trits at fixed order**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. On m=3q a power of three, q≤r<m, every residue vector of exact order r is realized by level-zero doubles of the same length D≡r mod 4q, D≥max(r,1+(m−1)(m−r−1)). Every such program has the same continuation summary. Review checked. REPORT.md:705. P−UP0=3(1−U). Removing one row retains w except r=q where residual y^(m−1) annihilates 1−U. Even w fixes initial sign. THREE-45 subgroup needs ≤N−1 strict index gains and exponent divides m, fitting spare D−1 rows. Translation shifts any one triple.  
**Artifacts:** REVIEW.tsv:87. THREE/RESULTS_INDEX.md:187 REPORT.md THREE-44–46, realize.py, realize.log, observe.py, samcalc_v3_0.py, outbox.jsonl lines 19–20.  
**Priority:** high

**R-TWO-088 | THREE-45 Principal-unit spanning lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Over F₃[y]/y^N, 1≤N≤2m/3, m a ternary power, z=1+y. Translation z and (z^a+z^b−2)/y for a≡1,b≡0 mod 3 with exponents in [0,m) generate all principal units. Formal derivative and two coupled series spans. Review checked. REPORT.md:715. Log derivative kernel modulo truncation consists of cubes by earliest nonmultiple degree. With u=y³, shifting s by L changes H by u^(3L−1) mod u^(3L). Thus first and second differences of B triangularly span next blocks. In Δt pair select B combinations u^j,j=1..2L to kill first component, last correction depends only on constant and linear terms so remove using j=2L first even L=1. Δs−Δt fills first block and next via shifted F. Mixed difference isolates second errors starting 2L−2, leaving shifted full pair at L−1. z supplies degree one. Exponent reduction affects degrees ≥m−1≥N.  
**Artifacts:** REVIEW.tsv:88. THREE/RESULTS_INDEX.md:205 REPORT.md THREE-45, units.py, units.log, thin.py, thin.log, realize.py, realize.log.  
**Priority:** high

**R-TWO-089 | THREE-46 Rank and synthesis checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Full and b∈{0,3,6} derivative checks at m=9,27,81,243 lacked only degree one among positive degrees not divisible by three. SAMcalc recovered all 8 and 728 targets under THREE-44 on 3 and 9 sites and 90 seeded targets on 27 sites. No control_outcome returned. Review checked. local/THREE/units.out, thin.out, realize.out. Missing degree one supplied by translation. Counts sum 2·(1+3)=8 and 2·(1+3+9+27+81+243)=728. Replayed exact synthesis against target arrays.  
**Artifacts:** REVIEW.tsv:89. THREE/RESULTS_INDEX.md:787 REPORT.md THREE-46, units.py, units.log, thin.py, thin.log, realize.py, realize.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 20.  
**Priority:** medium

**R-TWO-090 | THREE-47 Adaptive sign and fault thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-44 common class, last-digit-only deterministic adaptive queries. Exact sign recovery needs ∏(3−r_i) sites. With all readings and e substitutions plus s erasures the exact guarantee is 2e+s<∏(r_i+1). Review checked. REPORT.md:761. If zero transcript forces unit functional zero on kernel then it factors through evaluations, violating THREE-42. Otherwise ±kernel witness realizable by THREE-44. Opposite differences cover exact order via ±v, so THREE-40 distance and split disagreements give 2e+s threshold.  
**Artifacts:** REVIEW.tsv:90. THREE/RESULTS_INDEX.md:277 REPORT.md THREE-47, THREE-40, THREE-42 and THREE-44–45, outbox.jsonl line 20.  
**Priority:** high

**R-TWO-091 | THREE-48 Linear-length final-digit programs**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-44, m=3^a, N=m−r, a common multilevel inventory suffices with at most 1+2(N−1−ceil(log₃ N))+2a rows. Derivative elimination and successive cube roots replace repeated factors by one scaled double. General fixed-length lower bound log₃(2·3^(N−1))/(3a). Review checked. REPORT.md:767. Noncube counts n_b−n_(3b) telescope to N−1, remove one translation each layer. Two slots per other generator suffice by derivative elimination then cube root. Weight padding below m by choosing r if D₀<r, otherwise least residue. Order drop case ≥m−b annihilates correction of order b. local/THREE/layered.out.  
**Artifacts:** REVIEW.tsv:91. THREE/RESULTS_INDEX.md:193 REPORT.md THREE-48, layered.py, layered.log, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 21.  
**Priority:** high

**R-TWO-092 | THREE-49 Corrected padding and synthesis replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. First local attempt failed at m=9,r=7 by allowing D<r. Corrected replay passed 8+728 targets at 3 and 9 sites, 72 at 27 sites and four each at 81 and 243 sites. No control_outcome returned. Review context. THREE-48 enforces D≥r, local/THREE/layered.out includes corrected 9,7.  
**Artifacts:** REVIEW.tsv:92. THREE/RESULTS_INDEX.md:793 REPORT.md THREE-49, layer-first.py, layer-first.log, layered.py, layered.log, realize.py, realize.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-093 | THREE-50 Shortest common programs on nine sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Exhaustive arbitrary uniform triple rows on nine sites, fixed summary and length per full order r, all exact-order targets. Minima at r=3,…,8 are 5,3,2,3,2,3. Includes a five-row program for THREE-46. No control_outcome returned. Review checked. local/THREE/small_inventory.out and five.out. Independent triple translations collapse into one final shift. Group complete multiset search by summary including top covers. Depth four best 432<486 at r=3, depth five covered/21 fills. Six first hits give claimed minima.  
**Artifacts:** REVIEW.tsv:93. THREE/RESULTS_INDEX.md:247 REPORT.md THREE-50, small_inventory.py, small_inventory.log, five.py, five.log, diameter.py, layered.py, last.py, optimal.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 22.  
**Priority:** high

**R-TWO-094 | THREE-51 Restoring excluded rows**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. First enumeration omitted deterministic and top-covering rows and found length three for order seven. THREE-50 includes both and gives two. No control_outcome returned. Review context. THREE-50 admits top cover. local/THREE/small_inventory.out order seven length two.  
**Artifacts:** REVIEW.tsv:94. THREE/RESULTS_INDEX.md:799 REPORT.md THREE-51, inventory-first.py, inventory-first.log, small_inventory.py, small_inventory.log, diameter.py, layered.py, last.py, optimal.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-095 | THREE-52 Exact one-level threshold on nine sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Nine sites and exactly r level-zero doubles, 1≤r<9. All order-r vectors occur iff r≥4. At r=3 only 432 of 486 occur. No control_outcome returned. Review checked. local/THREE/short.out. Divide reachable counts by 2·3^(8−r) for r=1…8. At r=3,432/486 and r=4,162/162. Padding with y projects onto every shorter tail.  
**Artifacts:** REVIEW.tsv:95. THREE/RESULTS_INDEX.md:805 REPORT.md THREE-52, short.py, short.log, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-096 | THREE-53 Exact one-level threshold on 27 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. 27 sites, exactly r level-zero doubles, 1≤r<27. All order-r vectors occur iff r≥7. At retained length 20 six factors reach 84459927 of 86093442 translation classes, seven reach all. Local paired products agreed with coordinate addition. No control_outcome returned. Review checked. local/THREE/frontier.out. Factoring units by increasing y degree gives ternary chains under cubing. Translation removes cyclic factor 27 leaving 2·3^19/27. SAMcalc pair checks validate coordinate addition. Six-step 84459927 short, seven reaches 86093442. Identity padding and projection transfer both directions.  
**Artifacts:** REVIEW.tsv:96. THREE/RESULTS_INDEX.md:253 REPORT.md THREE-53, diameter.py, diameter.log, frontier.py, frontier.log, layered.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 22.  
**Priority:** high

**R-TWO-097 | THREE-54 Linear soft and error readout**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-44 programmable class with independent site weights, sum-product or minimum-cost leading-sign readout in O(m) scalar operations. Nine-site order four passed 144 one-error one-erasure checks. Order three exhibited a one-error tie. No control_outcome returned. Review checked. REPORT.md:832. Group by t-th moment after enforcing lower zeros as in THREE-40. Each of 27 assignments contributes once, independent across fibers conditional on moments. Sum or min recursion costs T(m/3)+O(m).  
**Artifacts:** REVIEW.tsv:97. THREE/RESULTS_INDEX.md:259 REPORT.md THREE-54, readout.py, readout.log, fault.py, fault.log, layered.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-TWO-098 | THREE-55 Exact exchangeable reliability order**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under exchangeable reveal subsets for leading moment readout, descending digits maximize and ascending minimize success for a fixed multiset in the moment model. In the programmable range leading digit must be nonzero. At half visibility two designs of equal distance 2n, n=3^b, have complementary success (1−2^(−n))^n and 1−(1−2^(−n))^n. Local checks had no control_outcome returned. Review checked. REPORT.md:840. Vandermonde gives free moment iff missing >t. replay/sites.txt enumerates all 512 subsets per swap reproducing gains, no losses. Substitute success/failure polynomials of preceding subtrees, then monotonicity by pivotal configurations. Exchangeable laws mix uniform sizes.  
**Artifacts:** REVIEW.tsv:98. THREE/RESULTS_INDEX.md:265 REPORT.md THREE-55, readout.py, readout.log, fault.py, fault.log, layered.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 23.  
**Priority:** high

**R-TWO-099 | THREE-56 Rare probability without cancellation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. Under THREE-55 an exact power attempt at b=10 was interrupted, fixed display lost lower digits, and direct scaled subtraction included zero at b=10,20,40,80. At 256 trits the paired recurrence gives [3.432488659403747092,3.432488659403747093] times 10^(−44494891277698689441791964324346237228) at b=80. No control_outcome returned. Review context. THREE-57 keeps exponent separate. local/THREE/compare_rare.out avoids subtracting near one.  
**Artifacts:** REVIEW.tsv:99. THREE/RESULTS_INDEX.md:631 REPORT.md THREE-56, huge-first.py, huge-first.log, fault.py, fault.log, readout.py, layered.py, realize.py, rare.py, rare.log, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-TWO-100 | THREE-57 Native log reference for rare failure**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-56 b=80, reference log x=80 ln 3−3^80 ln 2 with one-sided allowance 10^(−120). SLC exact expression and 512-bit evaluation COMPLETED, no control_outcome returned. Corrected bracket lies within SAMcalc log interval. Review checked. local/THREE/compare_rare.out. For n=3^80 inclusion-exclusion loses relative ≤n2^−n/2. Log loss ≤n2^−n<10^−120, replay confirms bracket contained using retained THREE_RARE80_EVAL.  
**Artifacts:** REVIEW.tsv:100. THREE/RESULTS_INDEX.md:625 REPORT.md THREE-57, rare-task.json, rare-task.submitted.json, rare-view.txt, THREE_RARE80.json key THREE_RARE80, rare-eval.json, rare-eval.submitted.json, rare-eval-view.txt, THREE_RARE80_EVAL.json key THREE_RARE80_EVAL, compare_rare.py, compare_rare.log, rare.py, rare.log, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-TWO-101 | THREE-58 Two choices for the third jump**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. m≥3 a ternary power. Steering rows (0,1+3i,b), b∈{0,3} modulo m, plus translation generate principal units to precision m−1. For m≥27 one fixed b in this format fails already at 2m/3 by dimension. Resolves THREE-46 alphabet question by coupled finite differences. Review checked. REPORT.md:890–928. Shift gives ΔW=−u^(L−1)Y and denominator correction first at 3L−1. In first pair low kernel F_L=−G_(L−1), G_L=0 forces both zero by inherited identities. Repeat on Δ block. Δ² shifts remaining free pair with correction B₀=B₁=0. Second pair high map has one kernel p_L=−s_(L−1), missing relation X_L−V_(L−1) supplied by unshifted span. Unit kernel choice gives next extra 0−(−1). local/THREE/thinbase.out and thinrank5.out verify base. One family plus translation has ≤m/3+1 generators below noncube dimension at m≥27.  
**Artifacts:** REVIEW.tsv:101. THREE/RESULTS_INDEX.md:211 REPORT.md THREE-58, thinbase.py, thinbase.log, thinrank5.py, thinrank5.log, layered.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 24.  
**Priority:** high

**R-TWO-102 | THREE-59 Restricted rank diagnostics and construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. THREE-58 diagnostics at L=3,9,27,81, missing pivots 2 and 2L−1 under equal truncation, filled required coordinates by extended tests. Restricted constructor passed THREE-49 suite. No control_outcome returned. Review checked. local/THREE/thinrank*.out, twofamilies.out, thinbuild.out. Pivot complements before translation [1], additional coordinate closes restricted second-pair deficit. Replayed restricted synthesis through m=243.  
**Artifacts:** REVIEW.tsv:102. THREE/RESULTS_INDEX.md:811 REPORT.md THREE-59, twofamilies.py, twofamilies.log, thinrank.py, thinrank.log, thinrank2.py, thinrank2.log, thinrank3.py, thinrank3.log, thinrank4.py, thinrank4.log, thinrank5.py, thinrank5.log, thinbase.py, thinbase.log, thinbuild.py, thinbuild.log, layered.py, layered.log, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-103 | THREE-109 GTK display unavailable**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM, alternate WebKit screenshot attempt blocked by local display socket binding failure. GTK could not initialize. No control_outcome returned. Review context. GTK initialization diagnostic only. No effect on THREE-110 endpoint model.  
**Artifacts:** REVIEW.tsv:103. THREE/RESULTS_INDEX.md:997 REPORT.md THREE-109, webkit_preview.py, webkit_preview.sh, webkit_preview.log, walk.html.  
**Priority:** low

**R-TWO-104 | THREE-110 Sampling price grows exponentially**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Known pulse.json, fixed unknown message and t extra unit pulses, iid final sites only. Minimum samples for error ≤0.1 per label grow Θ(ρ^(−2t)), ρ²=(5+4cos(2π/9))/9. Pair divergence ∼|C_h−C_g|²ρ^(2t) in terms of first Fourier means. Review checked. REPORT.md:1608. Φ9 divisibility implies equal differences across each lift triple, zero fold forces all zero. Thus nonzero separation at first harmonic. Nearest mean error ≤4/(Nδ²ρ^(2t)). Two conjugate modes and Parseval cancel 9/2 KL factor giving matching binary lower order.  
**Artifacts:** REVIEW.tsv:104. THREE/RESULTS_INDEX.md:421 REPORT.md THREE-110, sampling.py, sampling.log, sampling.json, pulse.json, samcalc_v3_0.py, outbox.jsonl line 44.  
**Priority:** high

**R-TWO-105 | THREE-111 Eighteen closest harmonic pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. For THREE-110, 160-trit SAMcalc intervals and exact cyclotomic reduction find 18 of 29403 pairs at minimum squared separation 0.00002801289476151419… . Next >0.00005986. No control_outcome returned. Review checked. local/THREE/sampling.out. 243 choose two=29403. Reverse cyclic product evaluates squared modulus times 81². Common remainder (378,−81,81,0,135,216) makes all 18 ties exact. Next lower endpoint .00005986798 separates.  
**Artifacts:** REVIEW.tsv:105. THREE/RESULTS_INDEX.md:901 REPORT.md THREE-111, sampling.py, sampling.log, sampling.json, pulse.json, samcalc_v3_0.py.  
**Priority:** medium

**R-TWO-106 | THREE-112 Live relative entropy and finite sample bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-110 comparing -+0-+ to ---00 at t=0,216 gives 0.223054552599256… and 1.4059052776315934·10^(−15) nats. At t=216 at least 1250283137730413 trials required and 28451418908813671 suffice, sharpened in THREE-113. GEN5_RELATIVE_ENTROPY at 256 bits, COMPLETED CERTIFIED_RELATIVE_ENTROPY twice, no control_outcome returned. Review checked. local/THREE/kl_read.out and sampling.out. Data processing to correct-message indicator gives .8 log9 divided by directed KL, rounded upward. Recreated probabilities and read original THREE_KL_0, THREE_KL_216, confirming 1250283137730413 necessary and 28451418908813671 sufficient.  
**Artifacts:** REVIEW.tsv:106. THREE/RESULTS_INDEX.md:511 REPORT.md THREE-112, sampling.py, sampling.log, sampling.json, pulse.json, samcalc_v3_0.py, KL_0.json, KL_0.submitted.json, KL_0.submit, KL_0.view, KL_0.full_view, THREE_KL_0 → THREE_KL_0.json, KL_216.json, KL_216.submitted.json, KL_216.submit, KL_216.view, KL_216.full_view, THREE_KL_216 → THREE_KL_216.json, KL.returns, kl_read.py, kl_read.log, kl_first.py, kl_first.log, outbox.jsonl line 44.  
**Priority:** high

**R-TWO-107 | THREE-113 Within 0.044% of minimax sample size**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-110 at t=216 the least fixed iid endpoint count permitting error ≤10% for each of 243 labels lies in (2666350000000000,2667500000000000]. Randomized or deterministic ordered-sample decisions, all messages as prescribed by pulse.json. Review checked. local/THREE/plane.out. Prior lower .100010343063 and conditional upper .099997867759 straddle .1. Relative gap .00115/2.66635<.00044. Conditional ordering rounds jitter decisions to ≤2/N except one-site samples ≤9 max(p)^N, below margin.  
**Artifacts:** REVIEW.tsv:107. THREE/RESULTS_INDEX.md:85 REPORT.md opening and THREE-113–115, plane.py, plane.log, pulse.json, weights.json, weights.py, weights.log, samcalc_v3_0.py, outbox.jsonl line 45.  
**Priority:** highest

**R-TWO-108 | THREE-114 Jittered count reduction at finite sample size**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-113 at the two interval endpoints, jittered counts differ by total variation <0.000018 per label from a plane of means √(2N)ρ^216 C_h with standard Gaussian noise plus independent ancillaries. Uses μ>2.6·10^14 and relative cell deviation <0.000015. Review checked. REPORT.md:1656. Matrix determinant lemma leaves ninth probability. Third derivative ≤4 on half-mean cells. Nine linear and cubic terms cost (9+12)/√μ plus jitter cross (4+4)/√μ. Chebyshev and jitter squares add 45/μ. Eigenvalue displacement ≤ε+ε² gives TV ≤η/√(1−η). local/THREE/plane.out attenuation implies total <.000018.  
**Artifacts:** REVIEW.tsv:108. THREE/RESULTS_INDEX.md:427 REPORT.md THREE-114, plane.py, plane.log, pulse.json, weights.json, samcalc_v3_0.py, outbox.jsonl line 45.  
**Priority:** high

**R-TWO-109 | THREE-115 Interval decision certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. For THREE-113–114 and specified log weights, positive half-space offsets and normal lengths <1 give angular average error bounded by 8h²/12 plus exp(−18) at h=2π/4096. SAMcalc 84-trit intervals certify minimax error ≥0.100010343063 and ≤0.099997867759 respectively for randomized rules. Ordered-sample derandomization remains inside 0.1. Review checked. REPORT.md:1693. Posterior maximum reduces to halfspaces with radial tail exp(−1/(2s²)). Branch second derivative ≥−48/e²−2/e>−8 so adding 4θ² makes envelope convex. Chord and supporting line errors 8h²/12,8h²/24. Omitted max ≤exp(−18). local/THREE/plane.out regenerated both 4096-point certificates at 84 trits.  
**Artifacts:** REVIEW.tsv:109. THREE/RESULTS_INDEX.md:433 REPORT.md THREE-115, plane.py, plane.log, pulse.json, weights.json, weights.py, weights.log, samcalc_v3_0.py, outbox.jsonl line 45.  
**Priority:** high

**R-TWO-110 | THREE-116 Unit log arguments retained**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. Offline assertion failed because the first parser expected omission of log(1) terms. Corrected exact lists matched and both SAMcalc intervals overlapped native values. No control_outcome returned for this local check or either ordinary native task. Review context. THREE-112 reader retains unit ratios, local/THREE/kl_read.out.  
**Artifacts:** REVIEW.tsv:110. THREE/RESULTS_INDEX.md:907 REPORT.md THREE-116, kl_first.py, kl_first.log, kl_read.py, kl_read.log, KL_0.json, KL_216.json, THREE_KL_0 → THREE_KL_0.json, THREE_KL_216 → THREE_KL_216.json, sampling.py, sampling.json, samcalc_v3_0.py. Submission and display records in THREE-112.  
**Priority:** medium

**R-TWO-111 | THREE-117 Floating design of decision biases**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM exploratory Gaussian-plane computations under THREE-113. At 2.7 quadrillion trials unweighted pairwise union estimate 0.13344, adjusted about 0.10337, angular search about 0.09799. Exact optimizer unknown. Rounded coefficients used as inputs for THREE-115. No control_outcome returned. Review context. Weight design feeds THREE-115, re-evaluated by interval quadrature in local/THREE/plane.out.  
**Artifacts:** REVIEW.tsv:111. THREE/RESULTS_INDEX.md:913 REPORT.md THREE-117, geometry_probe.py, geometry_probe.log, opt_probe.py, opt_probe.log, opt_probe.json, plane_probe.py, plane_probe.log, plane_refine.py, plane_refine.log, weights.py, weights.log, weights.json, pulse.json, plane.py, plane.log.  
**Priority:** medium

**R-TWO-112 | THREE-118 Forced distribution catalogue**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-71 four-step deterministic encodings of all words require summary (covered,16). Up to translation, 87 qualifying multisets produce 51 laws across 27 words, with 12,6,9 orbits having 1,2,3 laws. Thus 108 messages force their laws. No control_outcome returned. Review checked. local/THREE/alternatives.out. Translation collapses four shifts to one, normalized exact order excludes shorter rotation cycles. Distinct law census 12+2·6+3·9=51 across 27 orbits, 12·9=108 forced.  
**Artifacts:** REVIEW.tsv:112. THREE/RESULTS_INDEX.md:439 REPORT.md THREE-118, alternatives.py, alternatives.log, alternatives.json, bright.py, bright.log, forced.json, bright.json, pulse.py, pulse.json, sampling.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 46.  
**Priority:** high

**R-TWO-113 | THREE-138a Reversed edge lookup**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. No control_outcome returned. Local unsorted insertion paired with sorted lookup caused KeyError on pulse before the first line summary. Canonical edge insertion in THREE-138 fixes it. Review context. THREE-139 requires unordered edge keys. local/THREE/choose.out reaches both catalogues.  
**Artifacts:** REVIEW.tsv:113. THREE/RESULTS_INDEX.md:967 REPORT.md THREE-138, angles-error.py, angles-error.log, angles.py, angles.log, pulse.json, samcalc_v3_0.py.  
**Priority:** low

**R-TWO-114 | THREE-139 Best menus for one repeated mask**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-136 choose one deterministic binary mask per experiment according to phase. Minimal counts of common leading ties in angle space modulo π for 1,2,3,4,all choices are 2745,108,90,90,90 on pulse and 2394,72,63,54,54 on bright. Singleton rotations alone leave the count unchanged. Review checked. REPORT.md:2033. Projection ties reduce to ratios after complex conjugation, complement leaves ratio unchanged. local/THREE/choose.out intersects 72 phases. All-menu minima 90,54 lower-bound every smaller menu. Explicit triples/four attain them, exhaustive pairs and bright triples give intermediate counts.  
**Artifacts:** REVIEW.tsv:114. THREE/RESULTS_INDEX.md:373 REPORT.md THREE-139, choose.py, choose.log, angles.py, pulse.json, bright.json, samcalc_v3_0.py, outbox.jsonl line 55.  
**Priority:** high

**R-TWO-115 | THREE-140 Eighteen unavoidable blind angles**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-118 allowing phase-dependent deterministic encoder and one deterministic repeated binary mask, a leading tie is unavoidable exactly at jπ/18 mod π. Forced laws give 504 directions and 1296 phase-mask witnesses. Actual ties at t=0 prevent all-message identification. Maximum distinct leading values on the two unavoidable orbits are 209 and 236 by matching. Review checked. local/THREE/unavoidable.out and match.out. Forced intersections ±ζ^k yield 18 angles under −exp(−2iθ). One assignment per distinct scalar exactly bipartite matching. Four residual orbits reach 243, two obstructed reach 236 and 209. At zero 81 denominator permits at most 82 count values.  
**Artifacts:** REVIEW.tsv:115. THREE/RESULTS_INDEX.md:43 REPORT.md THREE-140, angles.py, choose.py, choose.log, unavoidable.py, unavoidable.log, unavoidable.json, match.py, match.log, match.json, static_mask.py, alternatives.py, alternatives.json, bright.json, forced.json, samcalc_v3_0.py, outbox.jsonl lines 54–55.  
**Priority:** highest

**R-TWO-116 | THREE-141 Two questions suffice for uniform order**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. For THREE-140 known t and 90% success per word, normalized trial counts Nρ^(2t) diverge along approaches to common blind phases. Taking equal groups with singleton questions 0 and 1 on bright attains Θ(ρ^(−2t)) uniformly for large t by the real two-projection bound. Review checked. REPORT.md:2066. Unit projection Gram has eigenvalues 1±cos(2π/9), positive lower edge. Higher modes o(ρ^t) uniformly. A single fixed question per experiment near common tie gives o(ρ^(2t)) Bernoulli divergence for some pair by finite choice. Full-site lower by THREE-110 applied to finite admissible catalogues.  
**Artifacts:** REVIEW.tsv:116. THREE/RESULTS_INDEX.md:379 REPORT.md THREE-141, bright.json, outbox.jsonl lines 54–55.  
**Priority:** high

**R-TWO-117 | THREE-142 Infinite average normalized sampling cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. For any nonempty finite menu of THREE-118 deterministic designs each with one non-silent repeated mask, choose the best for known t. With randomized decoding and ≥90% success per word the upper and lower progression frequencies of Nρ^(2t)>x are asymptotic to (2/π)∑ B(θ)/√x as x→∞ over common blind angles. Mean diverges. One-design constants bounded by twice the THREE-137 slope times normal quantiles at 0.9 and 0.95, lower exact for announced worst pair. Review checked. REPORT.md:2076. At tie, differences equal derivative differences times sin δ exactly. Finite minimum over menus gives excluded angular radii (B±ε)/√x by 143. Irrationality via Φ9 sparse coefficient obstruction at REPORT.md:1993 gives progression uniformity. Two sides per angle divide by π, truncated first moment grows ≥constant √x.  
**Artifacts:** REVIEW.tsv:117. THREE/RESULTS_INDEX.md:55 REPORT.md THREE-142–143 and THREE-114.  
**Priority:** highest

**R-TWO-118 | THREE-143 Threshold recursion for the tail coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, finite normal location decision with common unit variance and success 0.9. Ordered cumulative thresholds c_i=r y_i+Φ^−1(0.9+Φ(c_{i−1}−r y_i)) yield the minimum dilation H via the last tail. B minimizes over designs the maximum H of tied derivative groups. Jitter transfer and equidistribution prove THREE-142. Review checked. REPORT.md:2095. Increasing Gaussian likelihood ratio means left tail spends least next-label probability for fixed current mass. Induct cumulative allocation, strict feasibility above endpoint by decreasing offsets. Jitter comparison of 114 uniform for fixed x, variance tends to one, omitted means √x(ρ₂/ρ)^t vanish. Take progression limit first.  
**Artifacts:** REVIEW.tsv:118. THREE/RESULTS_INDEX.md:385 REPORT.md THREE-143 and THREE-114.  
**Priority:** high

**R-TWO-119 | THREE-144 Fifty orders of magnitude from a second question**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-140 at t=217877684300272972349207900270460 pulses and 90% success per message, any deterministic one-mask design requires Nρ^(2t)>10^58, while bright with singleton masks 0 and 1 used on separate groups attains <10^8. SAMcalc 360-trit continued fractions and GaussianBall power certify angular residual below 10^(−30) on the initial two-trit display. Review checked. local/THREE/recurrence.out. At indicated multiple of 108 angle residual <6.105e−31. Forced tie and |T|≤4 bound gap by 3e−30ρ^t, variance ≥.09 so KL≤1e−58ρ^(2t). Pinsker requires 1.28. Two-coordinate separation >.0008ρ^t gives error ≤2/(4e7·.0008²)<.1.  
**Artifacts:** REVIEW.tsv:119. THREE/RESULTS_INDEX.md:49 REPORT.md THREE-144, recurrence.py, recurrence.log, bright.log, bright.json, unavoidable.json, samcalc_v3_0.py, outbox.jsonl line 56.  
**Priority:** highest

**R-TWO-120 | THREE-145 Quadratic peaks above the ordinary trial scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. In THREE-144's deterministic one-question model infinitely many multiples t of 108 satisfy Nρ^(2t)≥c t² for an absolute c>0 by approximating 108α/π. The corresponding prefix means grow at least linearly along that subsequence. Review checked. REPORT.md:2125. Pigeonhole Q+1 multiples, unbounded denominators by irrationality. At t=108q gap O(ρ^t/t) implies normalized binary cost Ω(t²). One such term forces prefix mean Ω(t).  
**Artifacts:** REVIEW.tsv:120. THREE/RESULTS_INDEX.md:391 REPORT.md THREE-145, outbox.jsonl line 56.  
**Priority:** high

**R-TWO-121 | THREE-146 Exact shared-coin success at the blind angles**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-118 with a shared random design drawn once independently of the word and a single exact scalar, optimal worst-word success for actual t=0 yes probability is 1/18. For the leading coefficient at θ=jπ/18 it is 43/54 for even j and 76/81 for odd j. Sufficient draw counts 36,54,81. Forced-prior maxima are 6/108,86/108,76/81. Review checked. local/THREE/compact.out and verify.out. Prior successes ≤6/108,86/108,76/81 by distinct values on forced subsets. Direct injective assignments cover each orbit respectively 2,43,76 times before uniform nine rotations over 4,6,9 designs.  
**Artifacts:** REVIEW.tsv:121. THREE/RESULTS_INDEX.md:61 REPORT.md THREE-146–147, direct.py, direct.log, direct-actual.json, direct-zero.json, direct-half.json, compact.py, compact.log, lottery.py, lottery.log, match.py, static_mask.py, alternatives.json, angles.py, choose.py, samcalc_v3_0.py, outbox.jsonl line 57.  
**Priority:** highest

**R-TWO-122 | THREE-147 Orbit packing and compact flow certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. In THREE-146 orbit loss counts l give a packing optimum D=max ∑ weights subject to weighted counts ≤1 per orbit. Optimal error 1/(9D). Greedy augmentation prices the columns. Rational mixtures of size 27 per case simplify by integral flow to 4,6,9 base lists before rotation. Two distinct successful odd-phase lists retained. Review checked. REPORT.md:2151. Scaling mixture to unit maximal loss gives 1/(9D), greedy prefix matching optimizes weighted cardinality by summation by parts. local/THREE/verify.py checks 27 rational columns per model and both odd lists independently. compact.out search timed out after upper censuses. direct.out bypassed search with integer flow.  
**Artifacts:** REVIEW.tsv:122. THREE/RESULTS_INDEX.md:415 REPORT.md THREE-147, lottery.py, lottery.log, lottery-actual.json, lottery-zero.json, lottery-half.json, compact.py, compact.log, compact-extra.log, small-actual.json, small-zero.json, small-half.json, direct.py, direct.log, direct-actual.json, direct-zero.json, direct-half.json, match.py, static_mask.py, alternatives.json, angles.py, choose.py, samcalc_v3_0.py.  
**Priority:** high

**R-TWO-123 | THREE-154 Logarithmic price at exact success threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Under THREE-152 at τ=p, x=Nρ^(2t)≥1, the gain of order min(1,δ√x) from scheduled midpoint tests pays for exp(−c x) group mistakes at x=A log(1/δ). A representative-pair overlap ≥c′ exp(−C x) dominates O(δ√x+ρ^t) at sufficiently small logarithmic multiples, proving necessity. Review checked. REPORT.md:2231. Under δ≥ρ^(t/2), smaller modes and jitter negligible versus δ√x. THREE-153 balanced cycles give every hard orbit midpoint gain Ω(min(1,δ√x)) and surplus protects others. At A log(1/δ) group error exponentially small in x. Conversely two representatives distance O(√x) impose overlap Ω(exp(−Cx)), exceeding gain at small logarithmic multiple.  
**Artifacts:** REVIEW.tsv:123. THREE/RESULTS_INDEX.md:409 REPORT.md THREE-154, THREE-114, THREE-143, threshold.log, outbox.jsonl line 59.  
**Priority:** high

**R-TWO-124 | THREE-155 Exact prices for limited rounds**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. For deterministic recovery under THREE-01, the exact finite cost inside THREE-37 for intermediate batch counts and general leading constants at fixed active bound n and rounds R beyond THREE-97–104 remain open. Probe lengths can trade against call count. Review context. THREE-37 leaves additive batch gap after common mesh.  
**Artifacts:** REVIEW.tsv:124. THREE/RESULTS_INDEX.md:931 REPORT.md THREE-155, THREE-37, THREE-97–105, batches.py, batches.log, plateau.py, plateau.log, sparse.log, CAPABILITIES.md.  
**Priority:** medium

**R-TWO-125 | THREE-156 Extremal peak phases and growing orders**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. For the explicit family and scale limits of THREE-17–20 and THREE-30, all maximizers of the limiting peak profile and the extent of uniformity as Rényi order grows with smoothing time remain unresolved. Review context. THREE-30/31 phase supremum remains to optimize beyond separated witnesses.  
**Artifacts:** REVIEW.tsv:125. THREE/RESULTS_INDEX.md:937 REPORT.md THREE-156, THREE-17–20, THREE-30–32, profile_bounds.py, profile_bounds.log, wave.py, wave.log, shannon.py, shannon.log, CAPABILITIES.md.  
**Priority:** medium

**R-TWO-126 | THREE-157 Shortest larger-ring encoders**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Exact minimum length for a common all-plus, common scale signature, full 17-trit encoder on 27 sites with one (0,0,1) pulse remains open, as do general shortest higher-digit programs under THREE-61. THREE-73 proves sufficiency independently. Review context. THREE-53 single-level reachability does not impose common all-plus precursor.  
**Artifacts:** REVIEW.tsv:126. THREE/RESULTS_INDEX.md:649 REPORT.md THREE-157, THREE-61–66, THREE-73, compressed.py, compressed.log, broad.py, broad.log, CAPABILITIES.md.  
**Priority:** high

**R-TWO-127 | THREE-158 Larger display counts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Count of unrestricted normalized one-trit words at 81 sites in the convention of THREE-92 is unresolved. A recurrence for the low-order contribution could avoid large label sets. Review context. THREE-39 fixes order. Counting all low-order orbits at 81 remains open.  
**Artifacts:** REVIEW.tsv:127. THREE/RESULTS_INDEX.md:943 REPORT.md THREE-158, THREE-92–96, allrows.py, allrows.txt, allsets.cpp, allsets.log, totals.py, totals.log, CAPABILITIES.md.  
**Priority:** medium

**R-TWO-128 | THREE-159 Remaining minimax gaps**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. At t=216, 90% success per word, iid samples and THREE-118 four-step conditions, the exact minimax capacity for adaptive partitions and integer minima inside the respective THREE-113,120,122,129,149 brackets remain open. THREE-113 fixes the original catalogue. Review context. THREE-113 fixed catalogue plane bracket leaves integer optimum and adaptive partition question.  
**Artifacts:** REVIEW.tsv:128. THREE/RESULTS_INDEX.md:655 REPORT.md THREE-159, THREE-113,120,122,129,132–135,149, feedback.py, feedback.log, adaptive_price.log, weighted_bound.py, weighted_bound.log, CAPABILITIES.md.  
**Priority:** high

**R-TWO-129 | THREE-160 Finite viewing-angle frequencies**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. For THREE-142's phase on positive-step progressions no explicit finite-prefix tail accuracy was established. The proof in THREE-152 does not address existence of infinitely many distances <ρ^(t/2) from a fixed jπ/18 modulo π. Review context. THREE-142 limits take fixed x first. THREE-144 illustrates finite spikes.  
**Artifacts:** REVIEW.tsv:129. THREE/RESULTS_INDEX.md:949 REPORT.md THREE-160, THREE-142–145, THREE-152–154, recurrence.py, recurrence.log, CAPABILITIES.md.  
**Priority:** medium

**R-TWO-130 | THREE-161 Public reproduction record and upgrade proposals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. SAMcalc 3.0 unmodified. Ten proposals distinguish current calculation routes from potential engine and Duck Essentials changes. Offline demonstration, reading notes and archived native evidence reconciled by file inventory only. No control_outcome returned for local record checks. Review context. THREE-161 proposals linked to THREE-25,42,54,115 implementations.  
**Artifacts:** REVIEW.tsv:130. THREE/RESULTS_INDEX.md:1003 REPORT.md THREE-161, UPGRADE_INDEX.md, GUIDE.md, CAPABILITIES.md, READING_NOTES.md, initial-body.md, opening.md, intro-extra.md, reconcile.py, reconcile.log, SHA256SUMS.txt, outbox.jsonl lines 1–59. Native receipts at THREE-10, THREE-57 and THREE-112.  
**Priority:** low

**R-TWO-131 | F115-128 Independent truncation checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, symbolic dynamics. Under 126 six golden plateau fractions, exact degrees 0..5 through n=2048 at specified lengths. Direct words at 5,8. Local comparison without control_outcome. Review checked. local/FOUR/fixedmiss.out. Symmetric lower inequality qY≥−pN rounds inward. Degree truncation safe since costs nonnegative. Replayed direct n=5,8 and six radii through 2048.  
**Artifacts:** REVIEW.tsv:131. FOUR/RESULTS_INDEX.md:925 REPORT.md F115-128, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, outbox.jsonl line 30 (HANDOFF.md)  
**Priority:** high

**R-TWO-132 | F115-129 All coefficients from greedy bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, symbolic dynamics. At β=1/2+Σ b_i/3^i with binary b starting in one, all shifts ≤b, not eventually all ones, exact log ratio for G_n using f=Σ b_i t^i. Includes both plateau endpoints. Review checked. REPORT.md:853. At designated miss unfinished matching prefix cannot pass since following tail ≤w prefix≤shifted w, finite equality still fails by positive remainder. Strict completions protect internal sites. With switch A and stay S=A−f/(1−f), taking odd switch part of (S±A)^j gives difference. Marked origin contributes n/j with two initial signs canceling parity half, yielding log ratio. Last bit cancels since difference contains t.  
**Artifacts:** REVIEW.tsv:132. FOUR/RESULTS_INDEX.md:103 REPORT.md F115-129, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** highest

**R-TWO-133 | F115-13 Optimal signed block readings**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. For d blocks of k balanced trits, d,k≥1, promote each block in turn, negate earlier blocks and keep the rest in index order. Exact maximum-norm minimum gap L=3^((d−1)k). Review checked. REPORT.md:86. First two changed blocks reinforce in first channel if equal signs, second if opposite. Later digits contribute at most weight minus one. Lone unit gives equality including d=1.  
**Artifacts:** REVIEW.tsv:133. FOUR/RESULTS_INDEX.md:139 REPORT.md F115-13, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 5 (HANDOFF.md), outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**R-TWO-134 | F115-130 Recovering design and algebraic boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, symbolic dynamics. Under 129 one-miss sequence determines b. Bivariate length series rational for eventually periodic b and transcendental otherwise. Extended by 143. Review checked. REPORT.md:865. Switch series A from one miss divided by 2n gives c via (1−t)A/t and hence f. Periodicity makes logarithmic derivative rational. Conversely row 148 plus uniqueness of ternary 0/1 expansion forces periodicity even under algebraicity. Rational B in (1,2) cannot solve periodic digit monic integer equation by rational root test.  
**Artifacts:** REVIEW.tsv:134. FOUR/RESULTS_INDEX.md:493 REPORT.md F115-130, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** highest

**R-TWO-135 | F115-131 Finite greedy spectra**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, symbolic dynamics. All shift-compatible prefix radii checked on all words for n=2..9. Weighted totals for three finite patterns up to length 4096. No local control_outcome. Review checked. local/FOUR/renewal.out. Replayed prefix checks and weighted evaluations to 4096. Positive z=2 bounds result by 6^n, consistent with recorded widths.  
**Artifacts:** REVIEW.tsv:135. FOUR/RESULTS_INDEX.md:931 REPORT.md F115-131, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** high

**R-TWO-136 | F115-132 One cut for arbitrary symmetric radius**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. Signed cyclic readings, n≥1, H=3^(n−1), 0≤R≤floor(3H/2) integer. Reflected trace on a ternary interval partition counts all misses, with one forward cut orbit plus reflection. Review checked. REPORT.md:875. Iteration T^n=3^nx−word fixes x uniquely after reflection. Half-unit cut scaled by N lies strictly in gap since |h+1/2|<N/2. Forward images hit endpoints hence cannot be reflected periodic. Inverse path slope −1/N gives unique interior fixed point.  
**Artifacts:** REVIEW.tsv:136. FOUR/RESULTS_INDEX.md:499 REPORT.md F115-132, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**R-TWO-137 | F115-133 Scalar determinant pair**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. Under 132, G_n=n[t^n]log(Q_−/Q_+), both polynomials from one orbit in O(n) arithmetic operations at fixed z. Special cases at two endpoint cuts. Review checked. REPORT.md:883. Summing full branches then partial is multiplication of indicators I_u I_v=I_min. Central strip indicator I_a+I_a(−y)−1 gives b=4z−1. Shift chain has nilpotent open part. Closing directly adds γW(p±q)t^r, closing via constant adds 2γWc′t^(r+1) only in even sector. Subtract traces via log ratio. Endpoint a=1 counts nonzero leaders, −1 none.  
**Artifacts:** REVIEW.tsv:137. FOUR/RESULTS_INDEX.md:67 REPORT.md F115-133, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**R-TWO-138 | F115-134 Complete radius check**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. Under 132 every word and radius n=1..10 agrees with the scalar determinants, 29525 radii at ten. No local control_outcome. Review checked. local/FOUR/orbit.out and allorbit.out. Absolute readings sorted per word move one bin at a time as radius rises, repeated values process consecutively. At n=10 outer 19684 plus inner 9841 cover all 29525.  
**Artifacts:** REVIEW.tsv:138. FOUR/RESULTS_INDEX.md:937 REPORT.md F115-134, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** high

**R-TWO-139 | F115-135 Fast reflected trace**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. Under 133, parity extraction uses logarithmically many rounds of truncated convolution. At z=0 O(n log n) bits for coefficient arrays per round. Review checked. REPORT.md:919. −tQ′/Q sums trace powers. Even product denominator with constant one preserves requested parity after truncation. At zero each initial orbit product ≤1, bit bound after j rounds O(2^j log n) times O(n/2^j) slots.  
**Artifacts:** REVIEW.tsv:139. FOUR/RESULTS_INDEX.md:505 REPORT.md F115-135, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**R-TWO-140 | F115-136 Extreme readings**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. Uniform independent trits, D=floor(x·3^n/n) for fixed x>0, R=floor(3^n/2)−D. Misses tend to Poisson(2x). Normalized ceiling deficit tends to exponential of rate two. Review checked. REPORT.md:921. Row 141 gives generating functions converging uniformly on compact sets. Coefficients by contour integration and zero probability at u=−1 yield both laws. Floor adjustment is ≤n/3^n.  
**Artifacts:** REVIEW.tsv:140. FOUR/RESULTS_INDEX.md:511 REPORT.md F115-136, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** highest

**R-TWO-141 | F115-137 Second-order rare law**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. Under 136 the PGF at 1+u has relative correction (2xu)²(V−1/2)/n, V=−log₃ n+O_x(1) from explicit interval overlaps, remainder O((log n/n)²) for bounded complex u. Review checked. REPORT.md:923. Two starts at distance <k−1 conflict on next two required trits. Remaining prescribed prefixes cost O(1/n) each. Truncation to l digits changes one site by O(3^−l), touching bounded compatible neighbors at polylog multiplicity. Two close edges cost O(nl²/n³+n²l²/n⁴). One pair after recentering at 1/6 maps to −1/2+3^d s, giving overlap V_d. Geometric remainder beyond l negligible. Binomial independent correction contributes −1/2. Negative unit terms through log₃ n+O(1) give stated scale.  
**Artifacts:** REVIEW.tsv:141. FOUR/RESULTS_INDEX.md:517 REPORT.md F115-137, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** highest

**R-TWO-142 | F115-138 Exact large survival counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. 105 trace comparisons and 24 survival cases through n=65536. For x=1/2 there, probability 0.36782719 approximately. Local check, no control_outcome. Review checked. local/FOUR/orbitfast.out and extreme.out. Newton versus parity tests and normalized exact counts replayed, n=65536 half gives .36782719183654444.  
**Artifacts:** REVIEW.tsv:142. FOUR/RESULTS_INDEX.md:943 REPORT.md F115-138, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** high

**R-TWO-143 | F115-139 Two sparse pattern polynomials**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. Under 132 for D=3^(n−k) below ceiling, 2≤k≤n, z=1+u, Q_−=1+ut^(k−1), Q_+=1−3t−ut^(k−1)(1−t). Review checked. REPORT.md:948. Orbit −1+2·3^(j+1−k) reaches −1/3 at j=k−2. Only terminal (c,p,q,w)=(1,0,1,1) feeds back, v=−1, so Q+=(1−3t)(1−ut^(k−1))−2ut^k. Includes k=2.  
**Artifacts:** REVIEW.tsv:143. FOUR/RESULTS_INDEX.md:523 REPORT.md F115-139, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** highest

**R-TWO-144 | F115-14 Upper bound for every permutation**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. With d permutations of the same 3^(dk) consecutive integer values, d,k≥1, the gap cannot exceed L. Sharp independent integer error radius (L−1)/2. Review checked. REPORT.md:92. Injection at gap>L fills M^d bins. Word at offset L−1 in first bin has neighbor in next with identical other bins, forcing distance ≤L. Odd gap gives radius by rounded midpoint.  
**Artifacts:** REVIEW.tsv:144. FOUR/RESULTS_INDEX.md:175 REPORT.md F115-14, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 5 (HANDOFF.md), outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**R-TWO-145 | F115-140 Every order in the extreme limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. For 139 with n/3^k bounded above and away from zero as k grows, bounded complex u and fixed order J, log series has error O(n k^J 3^(−k(J+1))+k(2/3)^n). Review checked. REPORT.md:952. On radius 1/2 perturbation O(2^−k), so one dominant reciprocal. Substitute 3(1+v), Lagrange inversion for log adds (1+v)^−1/j. On radius 1/k multiplier bounded by constant C, tail bounded by n(C|u|3^−k)^(J+1) k^J. Other powers O(k(2/3)^n) after normalization since n/3^k bounded.  
**Artifacts:** REVIEW.tsv:145. FOUR/RESULTS_INDEX.md:109 REPORT.md F115-140, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** highest

**R-TWO-146 | F115-141 Half-million length exact count**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. 1488 trace checks for 139 through n=32, scale-220 SAMcalc log comparisons at n=3^k for k=3..12. n=531441 residue 224187262 modulo 1000000007. No local control_outcome. Review checked. local/FOUR/rare.out. 3·31·32/2=1488 grid values via general orbit versus short polynomial, 3^12 residue 224187262. Log comparison uses 220-trit run.  
**Artifacts:** REVIEW.tsv:146. FOUR/RESULTS_INDEX.md:949 REPORT.md F115-141, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** high

**R-TWO-147 | F115-142 Native signed log residual**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SLC-assisted arithmetic. Under 141 k=6, z=0, order ten. FOUR_RARE returned EXACT_LOG_EXPRESSION, FOUR_RARE_EVAL returned CERTIFIED_LOG_EVALUATION. SAMcalc interval inside 320-bit SLC interval near −2.625·10^(−17). Review checked. local/FOUR/intersect.out. Replayed rare.out ball divided by 3^scale compared with retained FOUR_RARE_EVAL exact rational endpoints, strict negative overlap and containment widths 1.080e−104 vs 9.259e−96. FOUR_RARE expression retained.  
**Artifacts:** REVIEW.tsv:147. FOUR/RESULTS_INDEX.md:955 REPORT.md F115-142, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt, rare.json, rare.submitted.json, FOUR_RARE.json (key FOUR_RARE), rare_eval.json, rare_eval.submitted.json, FOUR_RARE_EVAL.json (key FOUR_RARE_EVAL), intersect.py, intersect.txt  
**Priority:** high

**R-TWO-148 | F115-143 Recurrence dichotomy for every fraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, enumerative combinatorics. For fixed real 0≤β≤3/2 and symmetric radius floor(β·3^(n−1)), length recurrence with polynomial coefficients in n,z exists iff β rational iff bivariate series rational. Review checked. REPORT.md:966. Remove common z−1 power, differentiate at one. Uniform permutation mean exposes floor sequence with nonzero leading recurrence coefficient, forcing terms killed by shifts at 1,3. Finite shift span passes to first ternary difference. Two recurring windows with same past and different next digit would annihilate nonzero leading polynomial infinitely often. Thus eventual periodicity. Rational converse by row 189 with lower ceiling comparison.  
**Artifacts:** REVIEW.tsv:148. FOUR/RESULTS_INDEX.md:73 REPORT.md F115-143, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, renewal.py, renewal.txt, outbox.jsonl line 33 (HANDOFF.md)  
**Priority:** highest

**R-TWO-149 | F115-144 Offline interactive tables**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. SAMcalc demonstration. SAMcalc readings for every trit word n=3..8, all column permutations checked. Mock document recovery and threshold cases passed. Visual browser preview open after two local Firefox segmentation faults. No control_outcome returned. Review context. F115-144 display follow-up independent of F115-143 algebraicity.  
**Artifacts:** REVIEW.tsv:149. FOUR/RESULTS_INDEX.md:961 REPORT.md F115-144, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, explorer.py, explorer.template, explorer.html, explorer.txt, explorer_check.js, explorer_check.txt, preview/browser.txt, preview/software.txt  
**Priority:** high

**R-TWO-150 | F115-145 Single-turn partitions**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SAMcalc composition, exact interval counting. For arbitrary integer bands in F115-61 place the cut after h at (h+1/2)/3^n. It expires within n steps. O(d+1) cells per phase for d bands. Review checked. REPORT.md:984. Centered map sends half-integer/N to endpoint after n steps. Propagate each discontinuity once per phase then drop, with seam reflection giving contracting negative inverse as in 136.  
**Artifacts:** REVIEW.tsv:150. FOUR/RESULTS_INDEX.md:529 REPORT.md F115-145, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** highest

**R-TWO-151 | F115-182 Depth-two certificate census**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ordered search under lies. Under 178, fixed points on all profiles through m=13 starting at seven. At thirteen 69076021 states, zero-change pass, uniform bonus three. Supplemental C++17, no local control_outcome. Review checked. local/FOUR/game7.out through game12.out freshly compiled game.cpp. replay/profile.txt counts admissible profiles independently, all final sweeps zero change. For 13 inspected game13.cpp reflected implementation and retained game13.txt, same recurrence, 69076021 profiles.  
**Artifacts:** REVIEW.tsv:151. FOUR/RESULTS_INDEX.md:613 REPORT.md F115-182, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** highest

**R-TWO-152 | F115-183 Growth of limiting offset**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ordered search under lies. As ordered m grows, log base golden ratio of m minus O(log log m) ≤ F(0) ≤ ceil(log_(9/8)m). Leading constant unknown. Review checked. REPORT.md:1218. Optimize entropy cost by p=(3−√5)/4, satisfying p(1−p)^2=1/8. Then (1−h₂(p))/(1−3p)=log₂φ. Integer rounding loses O(1), Stirling O(log c), absorbed by 168 logarithmic upper.  
**Artifacts:** REVIEW.tsv:152. FOUR/RESULTS_INDEX.md:1057 REPORT.md F115-183, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** high

**R-TWO-153 | F115-184 Threshold decoder and policy checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ordered search under lies. For n≥1, b≥0, adaptive answers with ≤b lies, first signed reading, 164 and exact policies through seven or 168. Six seeded trials plus four-place guide recovery. Table checks include 50570 transitions at m=7. Local control_outcome absent. Review checked. local/FOUR/bounded.out. Replayed raw offset policies plus six transcripts. Resetting allowances enlarges possible suffixes, preserving correct case. 512/32 spent 1012≤1013.  
**Artifacts:** REVIEW.tsv:153. FOUR/RESULTS_INDEX.md:619 REPORT.md F115-184, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, bounded.py, bounded.txt, GUIDE.md, CAPABILITIES.md, guide_lie.py, guide_lie.txt  
**Priority:** highest

**R-TWO-154 | F115-185 Fourteen alternatives solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ordered search under lies. Under 174 at m=14, b≥1, exact optimum 3b+5. Clipping depth two, 239153465 oriented profiles, sum 38271612 on zero-change sweep. No local control_outcome. Review checked. game14.cpp:15–103 and game14.txt last sweep. Three base-six digits ≤215 fit byte with exact subtraction, 64-bit addresses. replay/profile.txt independently counts 239153465 profiles. Branch derivation in REPORT.md below verifies retained zero-change pass. local/FOUR/lower.out gives 8 at b=1, so 175 matches 3b+5.  
**Artifacts:** REVIEW.tsv:154. FOUR/RESULTS_INDEX.md:625 REPORT.md F115-185, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, outbox.jsonl line 43 (HANDOFF.md)  
**Priority:** highest

**R-TWO-155 | F115-186 Sparse profile storage**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ordered search under lies. Under 174 with D=2, keeping at most two positive relative entries takes 827453637 score bytes at m=15. Local m=9 all-successor comparison matched sum 16161. No control_outcome returned. Review checked. game15.cpp:22–59. Prefix with j highs admits exactly suffix ranks with ≤2−j highs. Distinct offsets partition by prefix. replay/profile.txt gives 827453637 allocated minus profiles with fewer than three nonnegative leaves 818942149.  
**Artifacts:** REVIEW.tsv:155. FOUR/RESULTS_INDEX.md:1063 REPORT.md F115-186, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 44 (HANDOFF.md)  
**Priority:** high

**R-TWO-156 | F115-187 Fifteen alternatives solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, ordered search under lies. For fifteen ordered choices with adaptive binary thresholds and b≥1 arbitrary lies, optimal depth 3b+5. All 818942149 profiles at D=2 give zero changes, uniform bonus three and sum 168591656. No local control_outcome. Review checked. game15.cpp:61–160 and game15.txt final all sweep. Prefix 625 partitions, code≤mirror gives unique pair writer, saturated submask loop covers both moves. Independent count replay/profile.txt. Zero changes on exhaustive sweep and bonus 3 bound depth 3b+5. local/FOUR/lower.out depth 8 plus 175 attains lower.  
**Artifacts:** REVIEW.tsv:156. FOUR/RESULTS_INDEX.md:631 REPORT.md F115-187, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 44 (HANDOFF.md)  
**Priority:** highest

**R-TWO-157 | F115-188 Best first-power design below the size condition**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM, erasure coding. With d=tm signed permutations of d radix-three trits, m=2, t=4 or 5 and t−1 arbitrary erasures, the best minimum surviving sum of absolute differences is open. The grouped minima are 174 and 506 in 78. No local control_outcome. Review context. F115-188 concerns sum distance. F115-36 optimizes maximum distance.  
**Artifacts:** REVIEW.tsv:157. FOUR/RESULTS_INDEX.md:1123 REPORT.md F115-188, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py  
**Priority:** medium

**R-TWO-158 | F115-189 Minimal counting machine**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM, finite automata. For periodic inclusive rational bands with floor endpoints scaled by 3^n on signed cyclic trit readings, 87 gives a finite machine. Minimal state counts for general menus are open. Review context. F115-87 gives finite representation. Weighted minimization remains open.  
**Artifacts:** REVIEW.tsv:158. FOUR/RESULTS_INDEX.md:1129 REPORT.md F115-189, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, alternating.json, samcalc_v3_0.py  
**Priority:** medium

**R-TWO-159 | F115-19 Five-block obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Under 17 the lower orders 1234,0234,4301,0412,1302 have incompatible parity constraints. Appending blocks preserves failure. Minimal d=5 by 20. Review checked. REPORT.md:167. Directed cycles 023,123,124,134,0243 follow first choices restricted to their vertices. Edges each twice, descents 1+1+1+1+2 even contradict five odd equations. replay/latin.py checks all smaller normalized profiles by enumerating complementary edge assignments.  
**Artifacts:** REVIEW.tsv:159. FOUR/RESULTS_INDEX.md:193 REPORT.md F115-19, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 8 (HANDOFF.md)  
**Priority:** highest

**R-TWO-160 | F115-190 Sharp growth of the question overhead**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent Open / Diagnostic. Outside SAM, ordered search under lies. For fixed m≥3 ordered items, adaptive binary thresholds and b lies, c_m is the eventual optimal depth minus 3b. The sharp logarithmic constant as m grows is open under the bounds in 183. Review context. F115-183 leaves leading constant between entropy and geometric bounds.  
**Artifacts:** REVIEW.tsv:160. FOUR/RESULTS_INDEX.md:1135 REPORT.md F115-190, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt  
**Priority:** medium

**R-TWO-161 | F115-29 Affine interval recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Under 28 with integer errors below half gap, ≤4 branches after any positive number of omissions. With complete data the length p prefix chain has ≤p+1 branches. Review checked. REPORT.md:216–227. Intersecting two bands per leader leaves width ≤L−1. Jump t<r scales below H/M, adjacent jump fixes quotient, t=r≥2 occurs internally at most once since three consume >r losses. Final span ≥s−1 isolates integer. For r=0 opposite consecutive difference signs force magnitude ≥H+1 by geometric domination, giving chain with ≤p strict increases.  
**Artifacts:** REVIEW.tsv:161. FOUR/RESULTS_INDEX.md:223 REPORT.md F115-29, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** highest

**R-TWO-162 | F115-30 Wrap correction and provisional bound**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. Outside SAM, error correction. Initial version missed sign after wrap at d=3. Repaired version passed listed corner trials but complete-data cap superseded by 31. No control_outcome returned for local failures. Review context. Wrap negates T after d steps. See F115-31 for complete observations.  
**Artifacts:** REVIEW.tsv:162. FOUR/RESULTS_INDEX.md:1093 REPORT.md F115-30, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, initial.py, initial.txt, prebound.py, prebound.txt, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** medium

**R-TWO-163 | F115-31 Four branch cap counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Complete observations (125,126,44,138,74,143), k=1 reach five active branches. Supersedes 30 with 29. Seeded tests through 250 blocks. No control_outcome for local checks. Review checked. local/FOUR/stress.out. Peak five at fourth update respects p+1 and contradicts complete-data four cap. Replayed seeded sets to 250.  
**Artifacts:** REVIEW.tsv:163. FOUR/RESULTS_INDEX.md:685 REPORT.md F115-31, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, stress.py, stress.txt, prebound.py, prebound.txt, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** high

**R-TWO-164 | F115-32 Signed recovery enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. All nonzero differences and all survivor sets at extreme integer errors for seven d,k cases. 530712 d=6,k=1 recovery trials. No control_outcome returned locally. Review checked. local/FOUR/universal.out. Signs for zero error duplicated, total 3^6(3^6−1)=530712, peak three. All seven sizes pass.  
**Artifacts:** REVIEW.tsv:164. FOUR/RESULTS_INDEX.md:691 REPORT.md F115-32, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** high

**R-TWO-165 | F115-33 Sharp simultaneous fault tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. For signed cyclic readings of d radix M=3^k blocks with s survivors and ≤b arbitrary faulty survivors, sharp worst-case integer good error radius (M^(s−2b−1)−1)/2 for s>2b. Otherwise impossible. Review checked. REPORT.md:238. Intersecting two good sets leaves s−2b coordinates with diameter ≤2e. F115-28 gap exceeds diameter. At next radius integer midpoint fits both on those coordinates, divide leftovers between hypotheses, including empty intersection.  
**Artifacts:** REVIEW.tsv:165. FOUR/RESULTS_INDEX.md:43 REPORT.md F115-33, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** highest

**R-TWO-166 | F115-34 Sparse fault decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. In 33 with b≥2 the b+1 round-robin columns have a clean column, at most two candidates each, O(d(b+1)) integer work. One fault with no erasures uses O(d²) in this implementation. Review checked. REPORT.md:244. Each column skips ≤b at either end, has jumps ≤r+b+1<r+2b and span ≥s−2b−1. Thus F115-29 never splits beyond two starts and b faults miss one column. Verification linear per candidate. One fault without loss tries d omissions.  
**Artifacts:** REVIEW.tsv:166. FOUR/RESULTS_INDEX.md:229 REPORT.md F115-34, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** highest

**R-TWO-167 | F115-35 Four-trit repair and seeded tests**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. In 33 both missing and gross fault demonstrations recover (1,0,−1,1). All admissible b≥1,r tested at listed sizes through d=100. No control_outcome for local tests. Review checked. local/FOUR/quick.out and robust.out. Deviations 4 and 1 on good sets exactly meet gap radii. Seeded d=100 tests cover sum_(b=1..49)(100−2b)=2450 choices.  
**Artifacts:** REVIEW.tsv:167. FOUR/RESULTS_INDEX.md:697 REPORT.md F115-35, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** high

**R-TWO-168 | F115-36 Universal signed trit optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. For any n≥1 trits and d≥1 signed permutation readings, repetitions allowed, simultaneous optimal worst gap for s survivors is 3^floor(n(s−1)/d). Replace s by s−2b for b gross faults when s>2b. Review checked. REPORT.md:250. Count d(t−1)<n(r+1) high slots so a unit difference can avoid all after r deletions. Rows 169–170 attain this since floor(d ceil(n(r+1)/d)/n)≥r+1. Apply 165.  
**Artifacts:** REVIEW.tsv:168. FOUR/RESULTS_INDEX.md:1 REPORT.md F115-36, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, anycode.py, prefix.py, universal.py, rotations.py, outbox.jsonl line 12 (HANDOFF.md), outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**R-TWO-169 | F115-37 Arbitrary width rotation profile**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. For d positive-width blocks the signed cyclic worst gap after retaining s is the minimum product of s−1 consecutive cyclic radices. Balanced widths attain 36 for d≤n. Review checked. REPORT.md:258. Anti-periodic extension. Weak changed leader forces unit and r saturated successors by place costs ≥L, hence predecessor weak zero yet sees unit reinforced by saturated digit. Weak zeros obey exact modular growth over gaps ≤r since PL≤N/3. Larger gap forces s consecutive weak sites whose growth ≥L impossible. Full cycle would require consistent unit signs except one wrap reversal. Unit at start of lowest weight chain attains bound. Floor increments telescope.  
**Artifacts:** REVIEW.tsv:169. FOUR/RESULTS_INDEX.md:235 REPORT.md F115-37, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 12 (HANDOFF.md), outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**R-TWO-170 | F115-38 More readings than digits**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. For d=qn+v, q≥1, 0≤v<n, q copies of signed rotations plus v evenly distributed anti-periodic readings attain 36 via a consecutive strong run in the auxiliary family. Review checked. REPORT.md:262. Weak T jumps <k exact since (3^(k−1)+1)(L−1)<N+1. Thus run k−1. Tight A with weak changed leader forces k via saturation, else T strong subset A strong. One gap k alone gives growth L elsewhere, two imply 2(k−1)≤k. At k=2 isolated units reinforce in one cyclic orientation forcing strong predecessor. k=1 single changed digit suffices. Extra A pays at most one lost auxiliary floor increment.  
**Artifacts:** REVIEW.tsv:170. FOUR/RESULTS_INDEX.md:241 REPORT.md F115-38, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**R-TWO-171 | F115-49 A carry escapes every unit test**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Six equal blocks first permit simultaneous unit-difference success but full erasure failure. At M=3 the fourth threshold falls from 9 to 8. Witness (1−M,−1,1,0,0,0) works for every odd M≥3. Review checked. REPORT.md:312. replay/latin.txt confirms both minima at M=3 by all 728 and 15624 differences. Last three witness magnitudes below M² even at 3. local/FOUR/latintest.out excludes d=4,5, smaller d by 52.  
**Artifacts:** REVIEW.tsv:171. FOUR/RESULTS_INDEX.md:265 REPORT.md F115-49, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**R-TWO-172 | F115-50 Reduced Latin census and two searches**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Normalized unit-success designs at d=4 and 5 (13 and 158) all pass all differences. Two separate d=6 searches yield counterexamples. No local control_outcome. Review checked. local/FOUR/latintest.out, latinsix.out, targeted.out. Normalize by row and column flips preserving absolute differences. Unit counts 13/21 and 158/298 with no full failures. Two separate six searches return failures, direct check replay/latin.txt.  
**Artifacts:** REVIEW.tsv:172. FOUR/RESULTS_INDEX.md:745 REPORT.md F115-50, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**R-TWO-173 | F115-51 Six-block Latin census**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Over 9408 reduced orders, normalized signs as in 50, 89007 signed designs pass unit tests and 86895 are fully optimal. 30 orders have exactly six fully compatible normalized signings, ruling out a purely linear parity description. Review checked. local/FOUR/census.out. Regenerated 9408 reduced squares, unit-compatible count minus disjoint rank deficits 89007−1752−360=86895. Full threshold tested via reduced magnitudes by F115-48.  
**Artifacts:** REVIEW.tsv:173. FOUR/RESULTS_INDEX.md:271 REPORT.md F115-51, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**R-TWO-174 | F115-52 Small-support obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. After all unit tests pass, failure at kth largest threshold in a Latin design requires 3≤support≤k−1 in the reduced alphabet. First three thresholds suffice on unit tests alone. Review checked. REPORT.md:341. Under 48 a maximum must occur among first k in a weak row, requiring starter unit and nonempty tail. If h≥k a weak leader forces k−1 maxima consuming every strong row, so remaining unit leaders all oppose next unit after removing maxima. Contradicts unit compatibility.  
**Artifacts:** REVIEW.tsv:174. FOUR/RESULTS_INDEX.md:277 REPORT.md F115-52, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**R-TWO-175 | F115-53 Parity witness criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. With support and maxima fixed, prescribed weak rows reduce to pair sign constraints. For fixed k the 52 bound gives polynomial work to detect carry failure. Review checked. REPORT.md:345. Divide by threshold. Nonzero prefix must equal ±1 opposed by first tail, since tail absolute <1. Such prefix exactly unit followed by opposing saturated digits by geometric sum. Thus pair constraints suffice, ≤2^(k−2) orientations per support by 52.  
**Artifacts:** REVIEW.tsv:175. FOUR/RESULTS_INDEX.md:751 REPORT.md F115-53, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**R-TWO-176 | F115-54 Suffix swap test**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. At k=d−1, unit-compatible signed Latin designs fail exactly for two rows with identical active suffix sets, swapped ends and matching oriented signs up to overall sign. Review checked. REPORT.md:347. In two weak rows tail is one active position, so supports are full suffixes. Latin property makes starters distinct and each other's last by forced interior saturation. Orientation vectors proportional iff simultaneous solution. Support length at least three by 52.  
**Artifacts:** REVIEW.tsv:176. FOUR/RESULTS_INDEX.md:757 REPORT.md F115-54, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**R-TWO-177 | F115-55 Independent six-block counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Second method matches counts per unit-admitting square, with 1752 terminal failures, 360 rank-four failures and no overlap. No control_outcome returned for local checks. Review checked. local/FOUR/faces.out. Alternative rank-four equations and swapped suffix criterion give 1752+360 with empty intersection. Same square inventory as census, independent failure predicates.  
**Artifacts:** REVIEW.tsv:177. FOUR/RESULTS_INDEX.md:763 REPORT.md F115-55, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**R-TWO-178 | F115-56 Native display truncation**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SLC return handling. FOUR_FOLD display clipped after 12000 characters, FOUR_BAD footer outside JSON. Complete stored returns parsed. FOUR_BAD control_outcome FAILED_AS_DECLARED. Review corrected. audit.txt and REPORT.md:351. Correct saved-display description. FOUR_FOLD.show.txt fails at character 12000, FOUR_BAD.show.txt parses as standalone JSON with no external footer in this artifact. Both complete records parse. FOUR_BAD control_outcome FAILED_AS_DECLARED.  
**Artifacts:** REVIEW.tsv:178. FOUR/RESULTS_INDEX.md:1099 REPORT.md F115-56, FOUR_FOLD.show.txt, FOUR_BAD.show.txt, FOUR_FOLD.json (key FOUR_FOLD), FOUR_BAD.json (key FOUR_BAD), entropy.json, entropy.submitted.json, bad.json, bad.submitted.json  
**Priority:** medium

**R-TWO-179 | F115-57 Fixed survivor precision**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. For signed cyclic readings with maximal surviving gap h, H=M^(d−h), gap in [H(1−M^(−h)),H]. Upper equality iff h=1, unique longest gap or exactly two nonadjacent longest gaps. Review checked. REPORT.md:355. Last digit before longest gap attains upper witness. By 58 predecessor of opposite loses at most H/M^h since next active term if present opposes X. Two adjacent maxima permit opposite then same, three permit all opposite. Isolated pair cannot use same. h=1 by 28.  
**Artifacts:** REVIEW.tsv:179. FOUR/RESULTS_INDEX.md:283 REPORT.md F115-57, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** highest

**R-TWO-180 | F115-58 Three-state gap compression**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, error correction. Under 57 a sub-H witness needs active longest gaps only, with same or opposite orientations and odd opposite count. At most 3^m assignments for m maxima. Review checked. REPORT.md:361. |Z|≤1 by tail<W. Z=1 means leading 0 or 1 giving X=−1 or 2M^(g−1)−1. Tail ≤2(W−1)/M rules out short actives. Anti-periodic sign closure requires odd flips. Same after short overshoots, otherwise intervening inactive maximum or opposite divides tail below H. Require ≥2 active for cancellation.  
**Artifacts:** REVIEW.tsv:180. FOUR/RESULTS_INDEX.md:289 REPORT.md F115-58, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** highest

**R-TWO-181 | F115-79 Six states for every alternating spectrum**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. Even n=2m≥4, signed trit readings, alternating inclusive bands [floor(3^n/12),3^(n−1)] and [−3^(n−2),3^(n−2)]. Reflected sixth-order matrix transfer plus explicit boundary terms gives every mismatch count. Review checked. REPORT.md:463. Inverse branches contract by 9 with cuts fixed modulo one, hence unique reflected itinerary except zero. R=2 mod4 excludes quarter ties. For (0,−1), extension length 15/2 below spacing nine adds one coordinate. Its m windows drop one miss, once to 2m−3 and otherwise to 2m−2. Zero and m positive singletons supply remaining terms. replay/bands.py direct through m=4.  
**Artifacts:** REVIEW.tsv:181. FOUR/RESULTS_INDEX.md:115 REPORT.md F115-79, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**R-TWO-182 | F115-80 Even endpoint correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent Control / Failed-as-declared. Outside SAM, transfer matrices and counting. Initial formula omitted T_i=−floor(H/4). At n=4 first implementation gave two nearest words instead of three. Corrected by 79. Local control_outcome absent. Review context. Missing endpoint shifts one count 3→1 at m=2 as seen by replay/bands.py.  
**Artifacts:** REVIEW.tsv:182. FOUR/RESULTS_INDEX.md:823 REPORT.md F115-80, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** high

**R-TWO-183 | F115-81 Native quartic recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. SLC-assisted arithmetic. Under 79 subtracting a telescoping cost reduces the matrix to T+zK. GEN3_PARAMETRIC_CHARPOLY FOUR_SIX gives x² times a quartic recurrence for transformed nominal mismatch counts starting at m=2. Review checked. REPORT.md:492. Potential cancels even extreme hit and subtracts a forced odd miss at j=5. replay/bands.py determinant by permutations on 7×7 grid certifies bidegree ≤6 identity. Multiply quartic by C² before applying reflected linear form.  
**Artifacts:** REVIEW.tsv:183. FOUR/RESULTS_INDEX.md:337 REPORT.md F115-81, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**R-TWO-184 | F115-82 Full spectrum via parity extraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. Under 79 and 81, convolution parity halving retrieves length m in logarithmically many fixed-degree products with growing integer widths and base 3^(n+1). Review checked. REPORT.md:508. Q(−t) preserves unit denominator constant, kills odd denominator powers so extraction commutes with division after halving. Degree stays bounded and coefficients after corrections ≤3^n.  
**Artifacts:** REVIEW.tsv:184. FOUR/RESULTS_INDEX.md:343 REPORT.md F115-82, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**R-TWO-185 | F115-83 Exact nearest count**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. Under 79 minimum m−1 misses. Number m+u_m for m≥3, u_3,u_4,u_5=1,5,22 and cubic characteristic x³−5x²+3x+3. At m=2 there are three. At n=100000 count has 101532 bits. Review checked. REPORT.md:510. Constant term after shifting comes only from i=5 plus singletons and extra m=2 endpoint. At z=0 remove x³ transient after third power. replay/bands.txt gives seeds after subtracting m and independent linear iteration yields 101532 bits, suffix 444133473677.  
**Artifacts:** REVIEW.tsv:185. FOUR/RESULTS_INDEX.md:349 REPORT.md F115-83, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**R-TWO-186 | F115-84 Exact two moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. Uniform source under 79. Mean 55m/36−11m/(4·9^m). Second raw moment (55m/36)²+1283m/5184+3/128+(−1112m²+546m+253)/(128·9^m). Twelve exact initial checks with recurrence. Review checked. REPORT.md:519. Inclusive widths subtract 11/4 extra hits per pair divided by N. Differentiating shift equation twice annihilates raw sums by (E−9)^3(E−1)^9 including cubic corrections. replay/bands.py exact 12 initial values suffice.  
**Artifacts:** REVIEW.tsv:186. FOUR/RESULTS_INDEX.md:355 REPORT.md F115-84, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**R-TWO-187 | F115-85 Gaussian miss-count limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. Uniform words under 79. Center by 55m/36 and divide by √(1283m/5184) for standard normal limit by analytic simple-root dominance. Review checked. REPORT.md:527. Simple isolated dominant eigenvalue permits uniform analytic remainder via smaller contour. At t=0 amplitude one by normalization. Row 186 gives log growth derivatives by dividing cumulants by m. Third-order remainder after scaling O(m^−1/2) vanishes.  
**Artifacts:** REVIEW.tsv:187. FOUR/RESULTS_INDEX.md:361 REPORT.md F115-85, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**R-TWO-188 | F115-86 Matched full spectra and timing**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. Under 79 six-state and quartic exact vectors agree through measured n=1024, ternary and binary slots through n=4096, mode 3129 there. Single host measurements, no control_outcome locally. Review checked. local/FOUR/compare_spectrum.out through 1024 then timeout. directquartic.py uses SAMcalc six-state seeds then exact coefficient recurrence instead of packing. directquartic.out matches 1024,2048,4096 digests and checks every retained 4096 coefficient, mode 3129. Timings host-specific.  
**Artifacts:** REVIEW.tsv:188. FOUR/RESULTS_INDEX.md:829 REPORT.md F115-86, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, compare_spectrum.py, compare_spectrum.txt, spectrum4096.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** high

**R-TWO-189 | F115-87 Compile a rational band schedule**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. For signed cyclic trit readings, any fixed finite menu of floor endpoints α·3^n, β·3^n with rational α,β has finite prefix and suffix scans. Periodic schedules have rational bivariate generating functions. Review checked. REPORT.md:599. qY−pN≥1−q exactly implements lower floor including ties. Right recursion shifts c→3c−qx and saturation safe by half-range, left update 3v+qx preserves saturation. Unique forward and backward states give one path. Period product geometric series yields rationality.  
**Artifacts:** REVIEW.tsv:189. FOUR/RESULTS_INDEX.md:367 REPORT.md F115-87, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** highest

**R-TWO-190 | F115-88 Three compiled comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. All polynomials for three schedules through length ten agree with interval paths. Alternating 400 pair states and centered 100. No local control_outcome. Review checked. local/FOUR/compilebands.out. Independent interval comparisons through ten, edge counts 3 times product of state counts. Centered n=10 all misses 44 agrees with 99.  
**Artifacts:** REVIEW.tsv:190. FOUR/RESULTS_INDEX.md:835 REPORT.md F115-88, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** high

**R-TWO-191 | F115-99 Alternating all-miss capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent Unconditional. Outside SAM, transfer matrices and counting. In 97 exactly two words miss all bands for odd n≥3, versus 2·2^(n/2)−2n for even n≥2. Review checked. local/FOUR/misses.py restricts centered compiler to miss edges only. Dimension 100 gives order ≤100. Proposed formula annihilated by (E²−1)²(E²−2), so difference annihilated by product of degree 106. Exact equality n=2…108 sufficient independently of F115-89.  
**Artifacts:** REVIEW.tsv:191. FOUR/RESULTS_INDEX.md:403 REPORT.md F115-99, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** highest

**R-TWO-192 | Joint digit cost and erasure ordering**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-44, DQ=m(4/3)^u. Orders 101 and 110 in base three have equal costs but a strict independent erasure advantage for 110 at every interior visibility.  
**Artifacts:** CONNECTIONS.md first section, REVIEW.tsv:82–98, replay/sites.py and replay/sites.txt. No control_outcome returned.  
**Priority:** highest

**R-TWO-193 | Side information lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-76 at fixed A,B and forced block length l requires at least floor(m/l) side bits for injection at alphabet AB.  
**Artifacts:** CONNECTIONS.md second section, REVIEW.tsv:21. No control_outcome returned.  
**Priority:** high

**R-TWO-194 | Computational detours**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local diagnostic failures and repairs. SymPy absent, initial covariance normalization off by M, compact and spectrum timeouts. No control_outcome returned.  
**Artifacts:** REPORT.md final paragraph, replay/bands_initial.py, replay/bands.py, replay/perms.py, local/THREE/verify.out, local/FOUR/directquartic.out, REVIEW.tsv:7,9,121–122,183,188.  
**Priority:** medium

**R-TWO-195 | Remaining synthesis questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Nonexchangeable masks, optimal side rate, catalogue-dependent menus, selected-coefficient periodicity.  
**Artifacts:** CONNECTIONS.md, UPDATE_INDEX.md and REVIEW.tsv:124–130,157–160. No control_outcome returned.  
**Priority:** medium
