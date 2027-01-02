# FOUR · DRX-000117R findings
Parent paths below are relative to the named DRX-000117 peer. Local paths are relative to FOUR. All local calculations and historical controls have no control_outcome returned unless explicitly stated. Native engine Duck 2.3.5 core 0.11.3, SAMcalc 3.3.0.

**R-FOUR-001 | Matching many switches with ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-44. SAM observation, all weight-one versus weight-k binary rows, n≥2k−1, k≥3, unit repeatable probes, d−1 substitutions. For increasing levels summing to one, c=(n−k)G_i+(1−sum through i of G)/i independent of i, V(d)=(2+c)d+O_n(1). Seven at k=4 gives 67/20, resolving THREE-39. Review checked. Rank cancellation invariant and cheapest completion. Both costs have slope 2+c for M≥w. See ranks.md  
**Artifacts:** REVIEW.tsv line 1. Parent THREE/RESULTS_INDEX.md line 19, family.md §§Lower bound, Upper bound. family.md, thresholds.py, demo.py, demo.txt, extended.py, extended.txt, outbox.jsonl lines 25–30.  
**Priority:** highest

**R-FOUR-002 | Product formula and expanded domain**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-47. THREE-44 game with w=k−1≥2, M=n−k≥2, c=M/[w product over i=2..w of (1−1/(Mi))]≥1. Then V(d)=(2+c)d+O_n(1), including shorter tables passing this test. Review checked. Suffix sum telescopes and negative slope uses G≥0. Extension holds at c≥1 including zero first level. See ranks.md  
**Artifacts:** REVIEW.tsv line 2. Parent THREE/RESULTS_INDEX.md line 13, product.md opening. product.md, family.md, extended.py, extended.txt, demo.py, outbox.jsonl line 32.  
**Priority:** highest

**R-FOUR-003 | Persistent switching advantage**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-48. Under THREE-47 with M≥w the maximum over baselines of the smaller label-capped packing price is 2+M/w. The excess c−M/w strictly decreases to (H_w−1)/w at fixed k, where H_w is the harmonic sum. Review checked. Single light packing saturates outside budget. Gain decreases to positive harmonic tail divided by w. See ranks.md  
**Artifacts:** REVIEW.tsv line 3. Parent THREE/RESULTS_INDEX.md line 259, product.md §THREE-48. product.md §THREE-48, five.md, switch.md, outbox.jsonl line 32.  
**Priority:** high

**R-FOUR-004 | Scalar price and eventual periodicity**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-51. THREE-47 with c>1 and d≥1. For signed h_i=floor((i(T−2d+1)−1−d+S_{i−1})/(Mi−1)) at i<w, h_w=floor((T−2d)/M), S_i cumulative from zero, let T* be least T with S_w≥d. V=T* if both trials T*−1,T* have nonnegative nondecreasing levels, the latter has h_{w−1}<h_w and either M≥w or T*≥3d+M−1. These hold eventually, with periodic V−(2+c)d. Review checked. Batch tied levels and invert integer growth envelope. Both guards suffice and eventually hold for c>1. See ranks.md  
**Artifacts:** REVIEW.tsv line 4. Parent THREE/RESULTS_INDEX.md line 7, staircase.md §§Lower certificate through Eventual periodicity. staircase.md, staircase.py, staircase.txt, family.md, product.md, extended.py, demo.py, five.txt, five.cpp, deeper.txt, deeper.cpp, outbox.jsonl lines 34–40.  
**Priority:** highest

**R-FOUR-005 | Exact every-budget seven-site price**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-52. THREE-51 with n=7,k=4. V=T* for all d≥1 and V(d+40)=V(d)+134. Fixed base or phase endpoint tests cover ten early basic-test misses, then levels shift by (7,15,18) from d=15..54. Review checked. Affine endpoints then translation by (7,15,18). All d by scalar.py and scalar.txt lines 3–4. See ranks.md  
**Artifacts:** REVIEW.tsv line 5. Parent THREE/RESULTS_INDEX.md line 1, guard_proof.md opening. guard_proof.md, guards.py, guards.txt, staircase.md, staircase.py, staircase.txt, family.md, product.md, outbox.jsonl line 40, certified.py, certified.txt, price.txt line 3, deeper.cpp, deeper.txt line 5, REPORT.md §How to play the opening example. Companion route TWO-82–90 in ../TWO/REPORT.md, ../TWO/integer.md, ../TWO/observe.py and ../TWO/worst.txt.  
**Priority:** highest

**R-FOUR-006 | Scalar calculator prototype**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-54. Outside SAM, Python exact arithmetic implementing THREE-49–51. On n=1000,k=17,d=10^12 the certified price is 63586494518238. Null at (7,4,5) from insufficient separation, extended in THREE-55. No control_outcome returned for local cases. Review checked. Basic guard rejects final tie, branches for k=2,3 call direct formulas. Independent scalar.txt last line recovers 63586494518238 and basic miss. See ranks.md  
**Artifacts:** REVIEW.tsv line 6. Parent THREE/RESULTS_INDEX.md line 271, price.py quote. price.py, price.txt, staircase.py, extended.py, demo.py, staircase.md, adjacent.md, triples.md.  
**Priority:** high

**R-FOUR-007 | Finite guard census**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-62. THREE-51 with d=1..1000 and pairs (5,3),(6,4),(7,4),(8,4),(9,5),(11,6),(13,7),(20,7) in that order. Basic sufficient tests missed 2,7,10,13,23,50,86,190 cases respectively. Extended tests missed 0,1,0,0,1,2,4,8. These are counts of inconclusive certificates. No control_outcome returned for the local checks. Review checked. Count every d through 1000 by testing full affine intervals. scalar.py and scalar.txt reproduce both vectors. See ranks.md  
**Artifacts:** REVIEW.tsv line 7. Parent THREE/RESULTS_INDEX.md line 349, guards.py certify and guards.txt lines 1–8. staircase.py, staircase.txt, guards.py, guards.txt, staircase.md, guard_proof.md, demo.py, extended.py, five.cpp, five.txt, deeper.cpp, deeper.txt.  
**Priority:** medium

**R-FOUR-008 | Seven-site slope**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-39. THREE-35. Lower leading coefficient 23/7; exact limiting cost undetermined by these finite searches. Resolved by THREE-44 and THREE-52. Review context. Early slope question. Resolved at 67/20 by 44 and 52. See ranks.md  
**Artifacts:** REVIEW.tsv line 8. Parent THREE/RESULTS_INDEX.md line 355, switch.md opening and family.md opening. switch.md, seven.py, seven.txt, deeper.cpp, deeper.txt, outbox.jsonl, family.md, guard_proof.md, REPORT.md §Why a changing answer pattern matters.  
**Priority:** low

**R-FOUR-009 | Extended certificate and unresolved small cases**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-55. THREE-51 lower test retained, upper accepts T*=2d+M if k≥2d or ordered nonnegative levels with both affine endpoint checks in each nonempty earlier phase. Among eight listed pairs at d=1..1000, (7,4,5) now returns 17. (6,4,2) fails lower ordering/nonnegativity and (9,5,3) fails the rank bound. No control_outcome returned, local tests only. Review context. Extended tests leave exceptions. scalar.txt preserves all missing budgets. See ranks.md  
**Artifacts:** REVIEW.tsv line 9. Parent THREE/RESULTS_INDEX.md line 325, guard_proof.md opening and guards.txt lines 1–8. guard_proof.md, guards.py, guards.txt, certified.py, certified.txt, price.py, price.txt, staircase.py, staircase.txt, staircase.md, extended.py, demo.py.  
**Priority:** medium

**R-FOUR-010 | Stage deadlines repair the integer argument**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-56. THREE-51. Local derivation only, no control_outcome returned. An early B-exit argument used S_w<d as though replacing later levels by H preserved that inequality. When the current level is smaller, the deadline excludes the exit instead. Separate equal-level deadlines decrease by one, requiring simultaneous activation. Review context. Replacing levels by H can cross d. Deadline and block repair verified. See ranks.md  
**Artifacts:** REVIEW.tsv line 10. Parent THREE/RESULTS_INDEX.md line 277, staircase.md §Lower certificate. outbox.jsonl lines 34–40, staircase.md §Lower certificate, guards.txt.  
**Priority:** high

**R-FOUR-011 | Single-pattern conjecture and early slope estimates**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-57. THREE-35. The idea of deriving an upper bound by smoothing the one-pattern packing was superseded by the switched counterexample. Early d≤9 data suggested 3.5, the subsequent handoff compared 67/20 to 37/11. THREE-44 and THREE-52 settle the seven-site coefficient at 67/20. No control_outcome returned for these local estimates. Review context. Early finite slopes. Superseded by translation in 52. See ranks.md  
**Artifacts:** REVIEW.tsv line 11. Parent THREE/RESULTS_INDEX.md line 331, RESULTS_INDEX.md §THREE-57. outbox.jsonl lines 10–18 and 25–28, switch.md, seven.py, seven.txt, family.md, guard_proof.md.  
**Priority:** medium

**R-FOUR-012 | Short-table extension boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-58. THREE-47. An initial suggestion to skip early phases whenever n<2k−1 was too broad. The product derivation requires M≥2 and c≥1 for nonnegative real levels. The M=1 fork of THREE-46 is separate. No control_outcome returned. Review context. c below one forces negative first level. Skipping phases requires new analysis. See ranks.md  
**Artifacts:** REVIEW.tsv line 12. Parent THREE/RESULTS_INDEX.md line 337, product.md opening. outbox.jsonl lines 29–32, product.md, family.md, fork.md, extended.py, extended.txt, certified.py, certified.txt.  
**Priority:** medium

**R-FOUR-013 | Switching beats a constant baseline**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-35. SAM seven binary unit sites, all weight-one vs weight-four rows, d−1 substitutions. Maximum over baselines of minimum terminal-label capped packing equals 3; zeros then pair gives ≥31d/10−8/7. Review checked. Pair exposure 2/5 gives opposite slopes. Floor loses ≤1/7 in addition to continuation unit. See switches.md  
**Artifacts:** REVIEW.tsv line 13. Parent THREE/RESULTS_INDEX.md line 55, switch.md §Switched lower bound. switch.md opening, outbox.jsonl, REPORT.md §Why a changing answer pattern matters.  
**Priority:** highest

**R-FOUR-014 | Singleton prefix improvement and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-36. THREE-35. Singleton then pair forces ≥23d/7−4/3. First handoff used a+b instead of b for stopping; count only outside probes. Review checked. Count outside only. Gain 2/7 with floor loss ≤1/3. See switches.md  
**Artifacts:** REVIEW.tsv line 14. Parent THREE/RESULTS_INDEX.md line 127, switch.md §THREE-36. switch.md §THREE-36, outbox.jsonl, verifyseven.py, verifyseven.txt.  
**Priority:** highest

**R-FOUR-015 | Sorted seven-site minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-37. THREE-35 finite exact depths d=1..26; two implementations agree 1..10. SAMcalc adaptive and verify agree 1..3. Depth 88 at d=26. Review checked. Forced truth simulation and sorted losses. small.txt last five lines match both ranges and SAMcalc. See switches.md  
**Artifacts:** REVIEW.tsv line 15. Parent THREE/RESULTS_INDEX.md line 229, switch.md §THREE-37 and deeper.txt lines 1–26. switch.md §THREE-37, seven.py, seven.txt, deeper.cpp, deeper.txt, verifyseven.py, verifyseven.txt, samcalc_v3_3.py, outbox.jsonl.  
**Priority:** high

**R-FOUR-016 | Misweighted first check**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-38. THREE-36 local check, no control_outcome returned. Cap B implementation used 1/2 instead of 1 on each singleton, yielding mass 2. Corrected check yields 3 and matches all stated loss vectors. Review context. Wrong half weights lose one mass. Unit singletons restore three. See switches.md  
**Artifacts:** REVIEW.tsv line 16. Parent THREE/RESULTS_INDEX.md line 301, verifyseven.txt lines 4–7 and switch.md §THREE-36. verifyseven_first.py, verifyseven_first.txt, verifyseven.py, verifyseven.txt, switch.md.  
**Priority:** medium

**R-FOUR-017 | Switching family**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-40. SAM observation, all weight-one versus weight-k binary rows on n=2k−1, k≥3, unit repeatable site probes, d−1 substitutions, integer d≥1. A singleton then pair forces leading lower coefficient 3+(k−2)/(k²−3k+3) versus single-pattern packing 3. Review checked. Balance pair packing lines at outside deadline. Gain (k−2)/(k²−3k+3). See switches.md  
**Artifacts:** REVIEW.tsv line 17. Parent THREE/RESULTS_INDEX.md line 235, five.md §THREE-40. five.md §THREE-40, switch.md, outbox.jsonl line 19.  
**Priority:** high

**R-FOUR-018 | Rank policy for five**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-41. THREE-40 at k=3. Asking second then third rank with final quotas gives V(d)=10d/3+O(1). Each opposite pair consumes a substitution. Review checked. Two rank rises force tail and triple. Quota finish has bounded excess. See switches.md  
**Artifacts:** REVIEW.tsv line 18. Parent THREE/RESULTS_INDEX.md line 241, five.md §THREE-41. five.md §THREE-41, rank.py, rank.txt, outbox.jsonl lines 20–22.  
**Priority:** high

**R-FOUR-019 | Exact cost on five sites**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-42. THREE-40 at k=3. V(d)=ceil(10d/3) for every d. The initial singleton follows the first query and the final one-life branch saves a question. Independent minimax and policy bounds agree for d=1..44. Review checked. D=1 saves one via positive leader. M=2 specialization and small.txt match 44 depths. See switches.md  
**Artifacts:** REVIEW.tsv line 19. Parent THREE/RESULTS_INDEX.md line 247, five_exact.md §§Lower bound with rounding, Upper bound with terminal savings. five.md, five_exact.md, switch.md, rank_exact.py, rank_exact.txt, five.cpp, five.txt, outbox.jsonl lines 20–24.  
**Priority:** high

**R-FOUR-020 | Excess terminal charge**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-43. THREE-41, no control_outcome returned. Local original quota charge ceil(3D/2)+D−1 at D remaining lives yields one excess at multiples of three through d=60. Paths at d=3,6,9 and optimal branches isolate the D=1 positive leader case corrected in THREE-42. Review context. D=1 generic quota excess. Leader test repairs it. See switches.md  
**Artifacts:** REVIEW.tsv line 20. Parent THREE/RESULTS_INDEX.md line 307, five_exact.md final paragraph. rank.py, rank.txt, rankpath.py, rankpath.txt, seven.py, fivetree.py, fivetree.txt, rank_exact.py, rank_exact.txt, five_exact.md.  
**Priority:** medium

**R-FOUR-021 | One versus two**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-49. All weight-one and weight-two binary rows, n≥3, unit repeatable site probes, d−1 substitutions, d≥1. Querying the second signed vote gives V(d)=nd. SAMcalc branch replay n=3..8, d=1..3. Review checked. First query singleton and rank two invariant. nd including n=3, small.txt. See switches.md  
**Artifacts:** REVIEW.tsv line 21. Parent THREE/RESULTS_INDEX.md line 265, adjacent.md opening and adjacent.txt lines 1–18. adjacent.md, family.md, adjacent.py, adjacent.txt, demo.py, samcalc_v3_3.py.  
**Priority:** high

**R-FOUR-022 | One versus three**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-50. THREE-44 for k=3, n≥5, M=n−3, d≥1. V(d)=min over integers h≥0 of max(3d+(M−1)h,2d+M(d−h)). Policy checked n=5..12,d=1..13 and SAMcalc optimum n=5..7,d=1..3. Review checked. Cheapest pair and discrete crossing. New rank-only upper, retained prices and SAMcalc agree in small.txt. See switches.md  
**Artifacts:** REVIEW.tsv line 22. Parent THREE/RESULTS_INDEX.md line 25, triples.md §§Lower bound, Upper bound and triples.txt lines 1–104. triples.md, triples.py, triples.txt, five.md, five_exact.md, switch.md, demo.py, samcalc_v3_3.py, outbox.jsonl line 33.  
**Priority:** highest

**R-FOUR-023 | Alternating views**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-01. SAM finite observation. Indexed binary circles of length 2n with n ones and fixed circular run count r, even and odd views, zero faults. All 2≤n≤10 enumerated. At n=8,r=2 there are 35 common classes on 392 rows. Review checked. Union common parity reports. circles.txt recovers 35 classes on 392 rows. See rings.md  
**Artifacts:** REVIEW.tsv line 23. Parent THREE/RESULTS_INDEX.md line 133, rings.py and rings.txt, RESULTS_INDEX.md §THREE-01. rings.py, rings.txt, larger.txt, samcalc_v3_3.py, version.txt, READING_NOTES.md, REPORT.md §What two observers, outbox.jsonl line 1.  
**Priority:** high

**R-FOUR-024 | Full recovery from either half**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-02. SAM observation. For THREE-01 with n=2k+r, k≥1 even-site ones, r≥1, either half individually identifies the same I=(n/r) binom(k−1,r−1)² singleton records. Jointly shared classes number I+[r≥2]. Complement gives the opposite extreme. Review checked. Mark g blocks, compose both sides, divide by g. One residual component iff g≥2. See rings.md  
**Artifacts:** REVIEW.tsv line 24. Parent THREE/RESULTS_INDEX.md line 67, extreme.md paragraphs 3–6. extreme.md, rings.py, rings.txt, larger.txt, outbox.jsonl line 2.  
**Priority:** highest

**R-FOUR-025 | Block slide connectivity**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-03. SAM, indexed balanced 2n-bit rings n≥2, alternating views and known circular runs r. Every interior weight |n−2k|<r<n forms exactly one common class at zero faults. Review checked. Balanced selection intervals across a slide. Singleton and missing t=1 cases covered. See rings.md  
**Artifacts:** REVIEW.tsv line 25. Parent THREE/RESULTS_INDEX.md line 73, slide.md block cases. slide.md, extreme.md, REPORT.md §A slide connects the interior, audit.py, audit.txt, rings.py, outbox.jsonl line 3.  
**Priority:** highest

**R-FOUR-026 | One substitution collapses the common record**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-04. SAM, THREE-03 setup with f≥1 substitutions per view, 1≤r≤n. One class except two if r=n>2f. Review checked. Nested contiguous witnesses. Alternating distance n is only separation. See rings.md  
**Artifacts:** REVIEW.tsv line 26. Parent THREE/RESULTS_INDEX.md line 79, arbitrary.md §Faults. REPORT.md §One substitution, slide.md, audit.py, audit.txt, rings.py, outbox.jsonl line 3.  
**Priority:** highest

**R-FOUR-027 | Complete balanced enumeration**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-05. SAM local control, no control_outcome returned. All 54 cases n=2..10, r=1..n match predicted zero-fault classes and singletons by weight and one-fault class totals. Review context. Balanced census. circles.txt covers all 54. See rings.md  
**Artifacts:** REVIEW.tsv line 27. Parent THREE/RESULTS_INDEX.md line 139, RESULTS_INDEX.md §THREE-05. audit.py, audit.txt, rings.py, samcalc_v3_3.py, version.txt, REPORT.md §Evidence.  
**Priority:** high

**R-FOUR-028 | Arbitrary total weight**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-06. SAM indexed binary cycles 2n≥4, fixed weight and runs, alternating views. After swaps and complements with 1≤a≤b≤n−a, interior incidence 0<t<2a connects. Reduce 2a to zero by complementing B. At zero incidence g=n−a−b≥1, classes n binom(a−1,g−1) binom(b−1,g−1)/g+[g≥2]. Constant sides give one class per fixed weight pair. Fault rule THREE-04 extends. Review checked. Normalize sides then preserve incidence by boundary choices. Unequal composition and fault formulas hold. See rings.md  
**Artifacts:** REVIEW.tsv line 28. Parent THREE/RESULTS_INDEX.md line 61, arbitrary.md §§Interior, Endpoints, Faults. arbitrary.md, slide.md, extreme.md, unbalanced.py, unbalanced.txt, REPORT.md §Unequal weights and an exact census, outbox.jsonl line 4.  
**Priority:** highest

**R-FOUR-029 | Unequal weight checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-07. SAM local enumeration, no control_outcome returned. Normalized scan lists every nontrivial partition for n=2..9. All binary rings in that range matched THREE-06 counts at zero and one fault. Review context. Unequal census. circles.txt all W through n=9. See rings.md  
**Artifacts:** REVIEW.tsv line 29. Parent THREE/RESULTS_INDEX.md line 145, RESULTS_INDEX.md §THREE-07. general.py, general.txt, unbalanced.py, unbalanced.txt, rings.py, arbitrary.md.  
**Priority:** high

**R-FOUR-030 | Shared entropy beyond the count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-08. SAM uniform indexed balanced length 16, two one-runs. Gain (128 ln 64−96 ln 48)/392 in [0.409953412303,0.409953412304] nats. Review checked. Subtract exact certified endpoints. census.txt both sessions match stated interval. See rings.md  
**Artifacts:** REVIEW.tsv line 30. Parent THREE/RESULTS_INDEX.md line 151, sizes.txt lines 1–2 and entropy.txt line 3. entropy.py, rings.py, sizes.txt, admission.txt, FULL.json, FULL.submitted.json, THREE_RING_FULL FULL.return.json, COUNT.json, COUNT.submitted.json, THREE_RING_COUNT COUNT.return.json, read_entropy.py, entropy.txt, REPORT.md §How much is hidden in the gaps?  
**Priority:** high

**R-FOUR-031 | Omitted probability**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-09. SAM THREE-08 count distribution with 264/392 removed. THREE_RING_BAD control_outcome FAILED_AS_DECLARED, probabilities must sum to one. Review context. Omit 264/392. FOUR_RING_BAD and THREE_RING_BAD FAILED_AS_DECLARED. See rings.md  
**Artifacts:** REVIEW.tsv line 31. Parent THREE/RESULTS_INDEX.md line 283, BAD.return.json control_outcome. entropy.py, rings.py, sizes.txt, admission.txt, BAD.json, BAD.submitted.json, THREE_RING_BAD BAD.return.json.  
**Priority:** medium

**R-FOUR-032 | Price of fault protection**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-10. SAM disjoint endpoint n=a+b+g, a,b≥g≥1, one view of size n with a ones, fixed unit readings f≥1 substitutions, recover zero-fault shared label. Minimum n(f+1)−1 except g≥2,n=3g gives nf+2g and g=1,1<a<n−1 gives h ceil((n/h)(2f+1)/2), h=gcd(n,a). Review checked. Swap graph covers all short distances. Cycle, complete and tripartite optima attained. See rings.md  
**Artifacts:** REVIEW.tsv line 32. Parent THREE/RESULTS_INDEX.md line 85, repeat.md distance construction and boundary correction. repeat.md, arbitrary.md, swaps.py, swaps.txt, fixed.py, fixed.txt, REPORT.md §Restoring the shared labels.  
**Priority:** highest

**R-FOUR-033 | Distances of missing swaps**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-11. SAM THREE-10, 3≤n≤18. For g≥2 only n=3g has missing swap distances, precisely multiples of three. For g=1 see raw exceptions. Review checked. Complement of analytic distance sets. census.txt all 125 exceptions agree. See rings.md  
**Artifacts:** REVIEW.tsv line 33. Parent THREE/RESULTS_INDEX.md line 289, swaps.py orbit and swaps.txt lines 1–125. swaps.py, swaps.txt, repeat.md.  
**Priority:** medium

**R-FOUR-034 | Schedule replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-12. SAM local, no control_outcome returned. THREE-10 schedules verify through n=12 for f=1,2. Built-in fixed optimum matches for f=1 through n=8. Review context. Schedule replay linked to 10. Analytic construction covers stated range. See rings.md  
**Artifacts:** REVIEW.tsv line 34. Parent THREE/RESULTS_INDEX.md line 157, fixed.txt and RESULTS_INDEX.md §THREE-12. fixed.py, fixed.txt, repeat.md, samcalc_v3_3.py.  
**Priority:** high

**R-FOUR-035 | Boundary of the cycle formula**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-61. THREE-10 with g=1. Local derivation, no control_outcome returned. Consecutive cyclic intervals alone miss required swaps when a=1, since every distinct pair then differs by one swap. The corrected complete-graph price is n(f+1)−1, including 7 at n=4,f=1. The complement a=n−1 has the same graph but lies outside b≥1 here. Review context. a=1 has every swap. n=4,f=1 gives 7. See rings.md  
**Artifacts:** REVIEW.tsv line 35. Parent THREE/RESULTS_INDEX.md line 343, repeat.md §Boundary correction. repeat.md §Boundary correction for g=1, swaps.py, swaps.txt, fixed.py, fixed.txt lines 3–4, REPORT.md §Restoring the shared labels.  
**Priority:** medium

**R-FOUR-036 | Adaptive exploration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-13. SAM THREE-10 target, f=0,1 and 3≤n≤10, adaptive exact values on successful rows. Twelve one-fault cases at n=9,10 exhaust default state budget, no control_outcome returned. Review context. Adaptive state budget exhausted on twelve cases. All 12 recovered by increased limit and independent rotation minimax. See boxes.md §Twelve, replay/expand.txt, cyclic.txt  
**Artifacts:** REVIEW.tsv line 36. Parent THREE/RESULTS_INDEX.md line 163, adapt.txt and RESULTS_INDEX.md §THREE-13. adapt.py, adapt.txt, fixed.py, REPORT.md §Restoring the shared labels.  
**Priority:** high

**R-FOUR-037 | Three-box adaptive theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-14. SAM binary individual sites, g ones among three boxes of g sites, g≥3, full box identity or mixed, unit adaptive cost with f≥0 substitutions. Optimum g(f+1)+f+2. Review checked. Two zero prefix and representative cancellations. A+2 for g≥3 independently by sweep. See boxes.md  
**Artifacts:** REVIEW.tsv line 37. Parent THREE/RESULTS_INDEX.md line 91, adaptive.md §THREE-14. adaptive.md, sweep.md, sweep.py, sweep.txt, symmetric.py, symmetric.txt, REPORT.md §A new question from the exception, outbox.jsonl line 5.  
**Priority:** highest

**R-FOUR-038 | Six-site sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-15. THREE-14 with g=2. The representative estimate leaves a gap; two-round sweep gives optimum 3f+4 for all f≥0. Review checked. Forced prefix errors when current bit zero. 3f+4 also follows from m=g+1. See boxes.md  
**Artifacts:** REVIEW.tsv line 38. Parent THREE/RESULTS_INDEX.md line 169, adaptive.md §THREE-15. adaptive.md §THREE-15, branches.py, branches.txt, symmetric.py, sweep.py, sweep.txt, outbox.jsonl line 5.  
**Priority:** high

**R-FOUR-039 | Adaptive sweep across boxes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-16. SAM, g≥2 ones over m boxes each of g binary sites, 3≤m≤g+1. Full box identity or mixed costs g(f+1)+f+m−1+max(0,m−g) min(f,g−2) adaptively, f≥0 substitutions, unit costs. Review checked. Least-read group then swap, cancellation reuses prefix. Recovered additive surcharge and exceptional last round. See boxes.md  
**Artifacts:** REVIEW.tsv line 39. Parent THREE/RESULTS_INDEX.md line 97, sweep.md §§Lower bound, Upper bound. sweep.md, sweep.py, sweep.txt, REPORT.md §A new question from the exception, outbox.jsonl line 6.  
**Priority:** highest

**R-FOUR-040 | Two boxes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-17. THREE-16 for m=2. Optimum g(f+1)+f via one group alone. Review checked. Q≥gh, test single-group unanimity. A exact including f=0. See boxes.md  
**Artifacts:** REVIEW.tsv line 40. Parent THREE/RESULTS_INDEX.md line 175, sweep.md §THREE-17. sweep.md §THREE-17, sweep.py, sweep.txt, outbox.jsonl line 6.  
**Priority:** high

**R-FOUR-041 | Policy replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-18. SAM local infer checks for all feasible replies in 29 settings (m,g)=(2,2),(2,3),(3,2),(3,3),(3,4),(4,3),(4,4),(5,4), f=0..3 for g≤3 and 0..2 otherwise. Maximum depths attained, every leaf correct. No control_outcome returned. Review context. 29 policy replays. Linked to sweep and two-box argument. See boxes.md  
**Artifacts:** REVIEW.tsv line 41. Parent THREE/RESULTS_INDEX.md line 181, RESULTS_INDEX.md §THREE-18. sweep.py, sweep.txt, samcalc_v3_3.py, sweep.md.  
**Priority:** high

**R-FOUR-042 | Independent symmetry minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-19. SAM additional Python minimax for THREE-14–15. Three groups g=2..12,10,6,4 respectively for f=0,1,2,3, exact matches. Sort signed votes within and across groups, cancel opposite answers, clip forced signs, compute cheapest mixed competitor by selecting best 1..g−1 inside and remainder outside. Six-site zero branch traces f=1..4 inspired the sweep. Review checked. Convex exchange restores mixed competitor touching live group. boxes.txt all retained costs agree. See boxes.md  
**Artifacts:** REVIEW.tsv line 42. Parent THREE/RESULTS_INDEX.md line 187, symmetric.py solve and symmetric.txt lines 1–28. symmetric.py, symmetric.txt, branches.py, branches.txt, adaptive.md, REPORT.md §A new question from the exception.  
**Priority:** high

**R-FOUR-043 | All group counts**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-20. SAM THREE-16 assumptions extended to m>g≥2. With A=g(f+1)+f, B(f)=max(A+m−1+(m−g)min(f,g−2), A+g(m−g) if f≥g−1, mg+B(f−g) if f≥g). Review checked. Rechoose group one reply earlier in equality case. Three-expression closed evaluation derived. See boxes.md  
**Artifacts:** REVIEW.tsv line 43. Parent THREE/RESULTS_INDEX.md line 49, wide.md §§Lower bound via sweeps, Last round and the extra reading. wide.md, wide.py, wide.txt, sweep.md, REPORT.md §Knowing which group is full comes free, outbox.jsonl.  
**Priority:** highest

**R-FOUR-044 | Free identification**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-21. SAM m,g≥2, all weight-g rows in m groups of g, unit probes, f≥0 substitutions. Pure vs mixed has identical optimal cost to full-group identity or mixed, both adaptively (THREE-16,17,20) and fixed mg(f+1)−g. Review checked. Swap lower witnesses are mixed. Binary and named costs coincide. See boxes.md  
**Artifacts:** REVIEW.tsv line 44. Parent THREE/RESULTS_INDEX.md line 37, binary.md both paragraphs. binary.md, sweep.md, wide.md, boolean.py, boolean.txt, outbox.jsonl, REPORT.md §Knowing which group is full comes free.  
**Priority:** highest

**R-FOUR-045 | Sharp square-root order**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-22. Combinatorics of observation. Complete binary weight-k slice, nonconstant binary property invariant under a site-transitive group, unit site costs, f≥0 substitutions. Adaptive A²≥n(f+1)/2. Fixed/adaptive ratio O(sqrt(n)) for fixed f, attained in order along n=g². Review checked. Translated majority union. Stronger A²≥n(f+1) for n≥16(f+1). See boxes.md  
**Artifacts:** REVIEW.tsv line 45. Parent THREE/RESULTS_INDEX.md line 43, symmetry_bound.md certificate argument. symmetry_bound.md, binary.md, sweep.md, REPORT.md §How large can the saving be?, outbox.jsonl.  
**Priority:** highest

**R-FOUR-046 | Wide sweep and binary checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-23. SAM local, no control_outcome returned. All feasible leaves matched at g=2,m=4..7,f=0..5 and g=3,m=5..8,f=0..3. Built-in binary optima agree for (m,g)=(2,2),(2,3),(3,2),(3,3),(4,2),(5,2), f=0,1. Review context. Binary replay and wide sweeps. Linked to 20 and 21. See boxes.md  
**Artifacts:** REVIEW.tsv line 46. Parent THREE/RESULTS_INDEX.md line 193, RESULTS_INDEX.md §THREE-23. wide.py, wide.txt, boolean.py, boolean.txt, samcalc_v3_3.py, binary.md, wide.md.  
**Priority:** high

**R-FOUR-047 | Boxes realized by disjoint circular views**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-24. SAM m≥3,g≥2, n=mg sites per observer, each marks g positions, offsets 0..m−2 forbidden between views. Exactly m singleton records plus one pool. One substitution collapses all. Enumeration g=2,m=3..13; g=3,m=3..8; g=4,m=3..5; g=5,m=3. Review checked. Gap average and one spare. boxes.txt full circular census matches. See boxes.md  
**Artifacts:** REVIEW.tsv line 47. Parent THREE/RESULTS_INDEX.md line 103, shadow.md proof and shadow.txt. shadow.md, shadow.py, shadow.txt, outbox.jsonl, REPORT.md §Same number of marks.  
**Priority:** highest

**R-FOUR-048 | Offset census**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-25. SAM THREE-24 with arbitrary forbidden offset sets of size m−1 modulo affine relabeling, 225 representatives, g=2,m=3..8 and g=3,m=3..5. All group size histograms retained. At m=4,g=3 there are examples with 0,4,16,64 singletons. Review checked. Strike affine orbits and union admissible pairs. boxes.txt every histogram matches. See boxes.md  
**Artifacts:** REVIEW.tsv line 48. Parent THREE/RESULTS_INDEX.md line 199, offsets.py norms and offsets.txt lines 1–225. offsets.py, offsets.txt, REPORT.md §Same number of marks.  
**Priority:** high

**R-FOUR-049 | Maximum separately identifiable records**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-26. Combinatorics of observation. Regular bipartite forbidden graph degree m−1, n=mg sites per side, m≥3,g≥1, all compatible g-subsets on each side. At most m^g singleton records, equality exactly g copies of complete bipartite graphs of size m per side minus a matching. Derived maximal independent set bound (N/k)^k for size k on N vertices. Review checked. Minimum closed neighborhood branch and equality. Equal cliques force matched boxes. See packing.md  
**Artifacts:** REVIEW.tsv line 49. Parent THREE/RESULTS_INDEX.md line 109, maximal.md graph bound. maximal.md, offsets.py, offsets.txt, transversal.py, transversal.txt, outbox.jsonl, REPORT.md §Same number of marks.  
**Priority:** highest

**R-FOUR-050 | Complete labels at equality**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-27. THREE-26 equality case. Additional nonsingleton classes 0,2,1 for g=1,2,≥3 respectively. Total records [x^g y^g]((1+x)^m+(1+y)^m−1+mxy)^g. Review checked. Free third box and link empty indices. 0,2,1 pooled classes by g. See packing.md  
**Artifacts:** REVIEW.tsv line 50. Parent THREE/RESULTS_INDEX.md line 205, transversal.md opening. transversal.md, maximal.md, transversal.py, transversal.txt.  
**Priority:** high

**R-FOUR-051 | Full radix convolution**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-28. SAM THREE-27. Encode bidegrees at radix mg+1; exact convolve counts ten parameter pairs, cross-checked by common_record for the seven pairs with mg≤16. At (12,10) 2487265297803836943704136 records, 61917364224 singleton. Review checked. Radix exceeds full x degree. replay/transversal.txt matches and seven direct assertions pass. See packing.md  
**Artifacts:** REVIEW.tsv line 51. Parent THREE/RESULTS_INDEX.md line 211, transversal.py count and transversal.txt lines 1–10. transversal.py, transversal.txt, offsets.py, transversal.md, REPORT.md §Same number of marks.  
**Priority:** high

**R-FOUR-052 | False agreement under radix truncation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/THREE-29. Local SAM convolve, no control_outcome returned. Using radix g+1 aliases bidegrees. Agreement at (3,2),(3,3),(3,5) coexists with seven errors, including 97 vs 88 at (4,2). Review context. x^8 and x^5 y collide at radix three. Extra 9 recovered. See packing.md  
**Artifacts:** REVIEW.tsv line 52. Parent THREE/RESULTS_INDEX.md line 295, transversal.md §Enumeration and transversal.txt line 2. transversal.py, transversal.txt columns 3 and 5, transversal.md.  
**Priority:** medium

**R-FOUR-053 | Largest entire common alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-30. SAM THREE-26 regular exclusions, m≥3,g≥2. Maximum including nonsingletons m^g+1 when g≥3, m²+2 at g=2. Equality precisely matched boxes. Review checked. Singleton loss plus pool size, separate degree two. Maximum m^g+1 or m²+2 only at matched boxes. See packing.md  
**Artifacts:** REVIEW.tsv line 53. Parent THREE/RESULTS_INDEX.md line 31, total.md §§31–34. total.md, maximal.md, transversal.md, estimate.py, packcheck.py, packcheck.txt, outbox.jsonl, REPORT.md §Can a different pattern win by pooling records?  
**Priority:** highest

**R-FOUR-054 | Singleton loss**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-31. THREE-30 with m≥4 outside matched boxes. I≤(m−1)m^(g−1) by encoding against one fixed singleton and counting forbidden choices. Review checked. Intermediate incidence excludes option or split senders collide. At least 1/m encodings fail. See packing.md  
**Artifacts:** REVIEW.tsv line 54. Parent THREE/RESULTS_INDEX.md line 115, total.md §THREE-31. total.md §THREE-31, maximal.md.  
**Priority:** highest

**R-FOUR-055 | Amplification**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-32. THREE-30. Each pooled component has at least C(t,g) views per side, where t starts at g+1 and grows by the convex averaging recurrence in total.md. Terminal t(t−1)≥(m−1)g(g−1). Preliminary count-only and intersection estimates lacked the singleton loss term. Review checked. Discrete convexity and secant at 1,2. Terminal t(t−1)≥dg(g−1). See packing.md  
**Artifacts:** REVIEW.tsv line 55. Parent THREE/RESULTS_INDEX.md line 121, total.md §THREE-32. total.md §THREE-32, estimate.py, estimate.txt.  
**Priority:** highest

**R-FOUR-056 | Packing inequality closure**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-33. THREE-30 m≥4. Analytic bounds outside 4≤m≤19,3≤g≤21. Exact integer/rational bounds inside, 304 pairs. Only (4,3) requires the 11-view strengthening. Review checked. Convex log chord and 21>15 incidence. packing.txt matches 304 entries with sole tie repaired. See packing.md  
**Artifacts:** REVIEW.tsv line 56. Parent THREE/RESULTS_INDEX.md line 217, total.md §THREE-33 and packcheck.txt lines 2–305. total.md §THREE-33, estimate.py, packcheck.py, packcheck.txt.  
**Priority:** high

**R-FOUR-057 | Degree-two components**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-34. THREE-30 m=3,g≥3. Every regular forbidden graph has all nonsingletons in one component by connecting successive pairs on alternating cycles. Review checked. Third mark supplies second spare. Cycle joins valid including g=3. See packing.md  
**Artifacts:** REVIEW.tsv line 57. Parent THREE/RESULTS_INDEX.md line 223, total.md §THREE-34. total.md §THREE-34, transversal.md.  
**Priority:** high

**R-FOUR-058 | Preliminary component packing**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-59. THREE-30. For a guaranteed set of t sites per pooled class with all g-subsets present, distinct sets intersect in ≤g−1. Counting incidences and applying Cauchy gives at most n(t−g+1)/(t²−n(g−1)) such classes for t²>n(g−1). The auxiliary scan m=3..30,g=2..30 left gaps against its preliminary allowance, superseded by THREE-31–34. No control_outcome returned. Review context. Pairwise intersection Cauchy estimate. Recovered and superseded by 31–34. See packing.md  
**Artifacts:** REVIEW.tsv line 58. Parent THREE/RESULTS_INDEX.md line 361, RESULTS_INDEX.md §THREE-59. estimate.py functions size and upper, estimate.txt, total.md, packcheck.py, packcheck.txt.  
**Priority:** low

**R-FOUR-059 | Short symmetric tables**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-45. Same game as THREE-44 except k=n−1. Local sorted minimax at n=5 through d=35 ends at 93, at n=6 through d=26 ends at 68. The tentative n=5 slope 8/3 remains open here. Tentative n=6 slope 18/7 is superseded by THREE-46. No control_outcome returned. Review context. Five-site slope open in parent. New exact law and five.txt. See fork.md  
**Artifacts:** REVIEW.tsv line 59. Parent THREE/RESULTS_INDEX.md line 313, RESULTS_INDEX.md §THREE-45 and mirror.txt lines 1–35. mirror.cpp, mirror.txt, mirror6.cpp, mirror6.txt, seven.py, sixpath.py, sixpath.txt, fork.md.  
**Priority:** medium

**R-FOUR-060 | Choose orientation during play**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-46. THREE-45 with n=6. V(d)=13d/5+O(1) by changing orientation at extreme magnitude ceil(2d/5) and a three-light initial adversary. Explicit strategy checked through d=31. At d=25 local cost 66 versus optimum 65, no control_outcome returned. Review checked. Two lead histories and rank-5 invariant. 13/5, replay/fork.txt through 31. See fork.md  
**Artifacts:** REVIEW.tsv line 60. Parent THREE/RESULTS_INDEX.md line 253, fork.md §§Lower, Upper and mirror6.txt line 25. fork.md, fork.py, fork.txt, family.md, mirror6.cpp, mirror6.txt, demo.py, demo.txt, outbox.jsonl line 31.  
**Priority:** high

**R-FOUR-061 | Rounded policy versus literal source tables**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-53. SAMcalc replay for d=1..3 in THREE-44,46,47 at (n,k)=(5,3),(6,3),(7,3),(7,4),(8,4),(9,5),(6,5),(6,4),(8,5),(10,6),(12,7). Rounded policy at (6,3,3) costs 13 against exact 12. Local comparison, no control_outcome returned. Review checked. Literal infer branches. replay/demo.txt and replay/extended.txt all 33. See fork.md  
**Artifacts:** REVIEW.tsv line 61. Parent THREE/RESULTS_INDEX.md line 319, demo.py oracle and extended.py check. demo.py, demo.txt, extended.py, extended.txt, samcalc_v3_3.py, version.txt, triples.txt, triples.py.  
**Priority:** medium

**R-FOUR-062 | Interface and evidence custody**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/THREE-60. Runner interface. The standalone capabilities route was unavailable here. The supplied operation menu and live native bridge supplied the route. Full displays truncated long returns, so the original JSON was retained separately. No control_outcome returned for those local interface observations. THREE_RING_BAD control_outcome FAILED_AS_DECLARED (THREE-09). Review context. Launcher and clipped display. Independent occurrence recorded in rings.md. See fork.md  
**Artifacts:** REVIEW.tsv line 62. Parent THREE/RESULTS_INDEX.md line 367, RESULTS_INDEX.md §THREE-60. READING_NOTES.md, GUIDE.md, CAPABILITIES.md, version.txt, samcalc_v3_3.py, admission.txt, THREE_RING_FULL FULL.return.json, THREE_RING_COUNT COUNT.return.json, THREE_RING_BAD BAD.return.json, UPDATE_INDEX.md, UPGRADE_INDEX.md.  
**Priority:** low

**R-FOUR-063 | Exact integer step**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-79. TWO-71 d=gm fixed positive integer g and m→∞ gives V/m→3g+1 via a switch to g+1 underqueried lit sites. Review checked. Dark prefix then g+1 sites force cover jump. Limit 3g+1. See offsets.md  
**Artifacts:** REVIEW.tsv line 63. Parent TWO/RESULTS_INDEX.md line 217, joint_limit.md §Exactly on the step. joint_limit.md Exactly on the step, REPORT.md The order, outbox.jsonl  
**Priority:** highest

**R-FOUR-064 | Bounded-offset limits**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-80. TWO-71 fixed integers g≥1,s≥0 and d=gm−s. V/m→3g+1 for s<g and →3+1/(s+1) for g=1. More generally lower 3g+δ whenever 0<δ≤1 and sum floor(g/(2(g−r)+δ))≥s+1 over r=1..g. Review checked. Stage quotas and cheapest completion delay. Original bound and stronger denominator g−r+δ. See offsets.md  
**Artifacts:** REVIEW.tsv line 64. Parent TWO/RESULTS_INDEX.md line 421, joint_limit.md §Bounded offsets. joint_limit.md Bounded offsets, REPORT.md The order, outbox.jsonl  
**Priority:** high

**R-FOUR-065 | Offset gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/TWO-81. TWO-80 limsup ≤3g+min(1,g/(1+floor(s/g))). Exact value unresolved where the bounds differ. Earlier speculative denominator g−r+δ replaced by rigorous 2(g−r)+δ in TWO-80. Review context. Early activations can use residual completion. Additional offsets resolved. See offsets.md  
**Artifacts:** REVIEW.tsv line 65. Parent TWO/RESULTS_INDEX.md line 481, joint_limit.md §Bounded offsets final paragraph. joint_limit.md Bounded offsets, outbox.jsonl  
**Priority:** medium

**R-FOUR-066 | Seven-site integer formula**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-82. TWO-63 d≥1. V=min over integers 0≤a≤b≤d of max(3d+2a, 2d+3b+floor((d−a−b)/2), 5d−3a−3b). Exact integer strengthening of TWO-70. Review checked. Invert middle floor and maximize successive thresholds. Equivalent to THREE-51, seven_check.txt. See seven.md  
**Artifacts:** REVIEW.tsv line 66. Parent TWO/RESULTS_INDEX.md line 13, integer.md opening and Certificates. integer.md, exact.py, exact.txt, mapped.txt, period.py, period.txt, quickcert.py, quickcert.txt, sharp.md, seven.md, REPORT.md Seven sites, outbox.jsonl  
**Priority:** highest

**R-FOUR-067 | Ceiling control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/TWO-83. Local comparison, no control_outcome returned. Replacing the middle floor with a ceiling overpredicts by one at d=2,7,12,29,34,39,42 among 1..45. Floor version matches all 45. Review context. Ceiling changes feasibility. seven_check.txt exactly seven excesses. See seven.md  
**Artifacts:** REVIEW.tsv line 67. Parent TWO/RESULTS_INDEX.md line 487, integer.md opening and mapped.txt lines 1–45. period_start.py, period_start.txt, exact.py, exact.txt, mapped.txt, integer.md  
**Priority:** medium

**R-FOUR-068 | All-budget period**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-84. TWO-82 satisfies V(d+40)=V(d)+134 at every d≥1. Upper thresholds shift by 7 and 15 for d≥9. Review checked. Translate adjacent trials and upper witnesses. 40 lives add 134 from d=1. See seven.md  
**Artifacts:** REVIEW.tsv line 68. Parent TWO/RESULTS_INDEX.md line 19, integer.md §Certificates. integer.md Certificates, period.py, period.txt, period_start.py, period_start.txt, quickcert.py, quickcert.txt, exact.py, REPORT.md Seven sites, outbox.jsonl  
**Priority:** highest

**R-FOUR-069 | Matching integer policies**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-85. TWO-82 d≥9. Ranked votes (2,3,4) attain v using certified thresholds. Lower uses cumulative outside counts 6i+5 and i+5j+4 with i=floor((v−1−3d)/2), j=floor((2v−1−5d+i)/5). Review checked. Mean loss and rank growth branches. replay/quickcert.txt covers all residues. See seven.md  
**Artifacts:** REVIEW.tsv line 69. Parent TWO/RESULTS_INDEX.md line 25, integer.md §§Lower policy, Upper policy. integer.md Lower policy and Upper policy, sharp.md, quickcert.py, quickcert.txt, outbox.jsonl  
**Priority:** highest

**R-FOUR-070 | Eight direct layers suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-86. TWO-82 only needs direct depths d=1..8 plus checks 9..48 by relaxing i+2j+2<d to ≤d. Largest necessary direct layer 101309 states. Review checked. 8/5 below 2 so equality allowed. Eight direct layers suffice, 101309 recorded states. See seven.md  
**Artifacts:** REVIEW.tsv line 70. Parent TWO/RESULTS_INDEX.md line 223, integer.md §Short certificate and seven.txt line 8. integer.md Short certificate, seven.cpp, seven.txt, quickcert.py, quickcert.txt, exact.py, period_start.py, period_start.txt  
**Priority:** high

**R-FOUR-071 | Large budget example**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-87. Calculated TWO-82 at d=10^12. V=3350000000000, thresholds 175000000000 and 375000000000. Formula evaluation only. Review checked. Scale d=40 certificate. replay/large.txt matches. See seven.md  
**Artifacts:** REVIEW.tsv line 71. Parent TWO/RESULTS_INDEX.md line 493, seven_price.py price and seven_price.txt line 7. seven_price.py, seven_price.txt, exact.py, integer.md  
**Priority:** medium

**R-FOUR-072 | Executable observer**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-88. TWO-82 policy uses small signed minimax through d=8 and thresholds thereafter. With b=1 replies 010000 recover weight one while two rows survive. SAMcalc infer agrees. Review checked. Map clipped rank to sorted original site. replay/example.txt leaves two singletons. See seven.md  
**Artifacts:** REVIEW.tsv line 72. Parent TWO/RESULTS_INDEX.md line 235, observe.py Observer and observe.txt lines 4–6. observe.py, observe.txt, seven_price.py, exact.py, integer.md, REPORT.md Try a worst case  
**Priority:** high

**R-FOUR-073 | Policy comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-89. 4662 source/error schedules across ten budgets. All 42 rows with every error placement up to b through b=2 and five selected schedules at each larger tested budget. Returned labels agree with truth and SAMcalc infer. No control_outcome returned. Review checked. All small error subsets and five schedules thereafter. replay/observer_check.txt 4662 agree. See seven.md  
**Artifacts:** REVIEW.tsv line 73. Parent TWO/RESULTS_INDEX.md line 241, observer_check.py run and observer_check.txt lines 1–10. observer_check.py, observer_check.txt, observe.py, seven_price.py, exact.py, REPORT.md Try a worst case  
**Priority:** high

**R-FOUR-074 | Exact worst cases**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-90. TWO-85 lower policy against ranked upper at d=9..48,49,80,120. All 43 histories reach V(d) with a feasible final label in SAMcalc. At d=40 this requires 134 replies. Review checked. Answer for lower-life member. replay/duel.txt and seven_check.txt all 43. See seven.md  
**Artifacts:** REVIEW.tsv line 74. Parent TWO/RESULTS_INDEX.md line 97, duel.py duel and duel.txt lines 1–43. duel.py, duel.txt, worst.txt, observe.py, seven_price.py, exact.py, integer.md, REPORT.md Try a worst case  
**Priority:** highest

**R-FOUR-075 | Single baseline fails for arbitrary properties**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/TWO-93. Weight 1 vs 4 on seven sites, uniform unit costs. Proposed max over baselines of minimum label-capped packing has value 3, below exact slope 67/20. The label extension is superseded by TWO-70 here. No control_outcome returned. Review context. Single pattern misses switched bound. 3 vs 67/20 as in switches.md. See seven.md  
**Artifacts:** REVIEW.tsv line 75. Parent TWO/RESULTS_INDEX.md line 229, RESULTS_INDEX.md §TWO-93. dual.md Property obstruction, ../THREE/switch.md, sharp.md, REPORT.md An exact price, outbox.jsonl lines 25 and 28, HANDOFF_MAP.md  
**Priority:** high

**R-FOUR-076 | Instrument diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/TWO-91. Root menu wrapper path failure resolved with installed menu implementation. No scipy installation needed for the exact external LP. Native entropy calls completed without control_outcome. No scientific inference from launcher diagnostics. Review context. Launcher path and optional LP environment. Run menu supplied, launcher problem repeated. See REPORT.md  
**Artifacts:** REVIEW.tsv line 76. Parent TWO/RESULTS_INDEX.md line 559, METHOD_NOTES.md paragraphs 2–5. CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md, METHOD_NOTES.md, READING_NOTES.md, source.txt, samcalc_v3_3.py, GUIDE.md, slopes.py, TWO_AB.return.json (TWO_AB), TWO_AA.return.json (TWO_AA), TWO_GAP.return.json (TWO_GAP)  
**Priority:** low

**R-FOUR-077 | Further questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/TWO-92. Whether arbitrary recoverable finite sensor properties always have eventually periodic bounded price offsets, and which other group actions permit single-mask compression, remain open here. TWO-53 and TWO-13 are the respective starting points. Review context. General periodicity and mask compression. Specific weight games only, see seven.md. See REPORT.md  
**Artifacts:** REVIEW.tsv line 77. Parent TWO/RESULTS_INDEX.md line 499, REPORT.md §Evidence and open questions. REPORT.md Evidence and open questions, scaling.md, net.md, integer.md, closure.py, closure.txt, mixed.txt, joint_limit.md  
**Priority:** medium

**R-FOUR-078 | Native display truncation and recovery**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/TWO-94. Duck 2.3.5 in this session cut the three GEN5_RELATIVE_ENTROPY displays at 12000 characters even with --full. Parsing the display failed at character 12000. The runner return files were copied directly and parsed successfully, all COMPLETED with matching keys. No control_outcome returned. This corrects the initial storage route for TWO-4, TWO-18 and TWO-91. Review context. Three displayed JSON cuts at 12000. AB, AA, GAP complete return keys and COMPLETED status confirmed, see rings.md for recurrence. See REPORT.md  
**Artifacts:** REVIEW.tsv line 78. Parent TWO/RESULTS_INDEX.md line 505, METHOD_NOTES.md final paragraph. TWO_AB.display.txt, TWO_AA.display.txt, TWO_GAP.display.txt, TWO_AB.return.json (TWO_AB), TWO_AA.return.json (TWO_AA), TWO_GAP.return.json (TWO_GAP), GUIDE.md, METHOD_NOTES.md, outbox.jsonl line 65, HANDOFF_MAP.md  
**Priority:** medium

**R-FOUR-079 | Exact five-site complementary game**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-45. Unit repeatable probes on all singleton and weight-four rows, d−1 substitutions. Median threshold floor((d+1)/3) gives exact V=floor((8d+1)/3).  
**Artifacts:** REVIEW.tsv line 59, fork.md, five.py, five.txt  
**Priority:** highest

**R-FOUR-080 | Exact six-site complementary game**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-46. Same model on six sites for weights 1 and 5. Inner ranks at h=floor((2d+2)/5) give V=3d−h.  
**Artifacts:** REVIEW.tsv line 60, six.md, six.py, six.txt, six_direct.py, six_direct.txt  
**Priority:** highest

**R-FOUR-081 | Stronger offset family**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-80–81. For d=gm−s, fixed g,s and 0<δ≤1 the floor-sum condition in offsets.md with denominator g−r+δ implies liminf V/m≥3g+δ.  
**Artifacts:** REVIEW.tsv lines 63–65, offsets.md  
**Priority:** highest

**R-FOUR-082 | Uniform symmetry improvement**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-22 hypotheses and n≥16(f+1) imply A²≥n(f+1).  
**Artifacts:** REVIEW.tsv line 45, boxes.md §Symmetry  
**Priority:** high

**R-FOUR-083 | Constant number of sweep expressions**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-20 hypotheses. With f=Qg+r only first terms Q and Q−1 if present and final second term if r=g−1 matter.  
**Artifacts:** REVIEW.tsv line 43, boxes.md §New constant-time evaluation  
**Priority:** high

**R-FOUR-084 | Simplified rank policy**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-50. Query rank two until −h then rank three until resolution at a minimizing h.  
**Artifacts:** REVIEW.tsv line 22, switches.md §41–43  
**Priority:** high

**R-FOUR-085 | Integer certificate conversion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-82 and THREE-51 under seven-site hypotheses. Three inverse inequalities recover identical signed levels.  
**Artifacts:** REVIEW.tsv lines 4–5 and 66–74, seven.md, seven_check.py, seven_check.txt, scalar.py, scalar.txt  
**Priority:** high

**R-FOUR-086 | Independent entropy reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-08. Uniform balanced length 16, two one-runs. Certified gain [0.409953412303,0.409953412304] nats.  
**Artifacts:** REVIEW.tsv lines 30–31, rings.md, circles.py, circles.txt, census.py, census.txt. FOUR_RING_FULL and FOUR_RING_COUNT, FULL.submitted.json, COUNT.submitted.json, FULL.return.json, COUNT.return.json. FOUR_RING_BAD FAILED_AS_DECLARED, BAD.submitted.json, BAD.return.json  
**Priority:** high

**R-FOUR-087 | Exact bounded-offset limit**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/TWO-81, all fixed g≥1,s≥0, d=gm−s, n=2m+1, k=m+1. Partial deactivation and a large-positive switch give exact limit 3g+δ for δ the last qualifying jump of S in uniform.md.  
**Artifacts:** REVIEW.tsv lines 63–65, offsets.md, offset_solution.md, thresholds.py, thresholds.txt, outbox.jsonl.  
**Priority:** highest

**R-FOUR-088 | Uniform finite error and growing offset**  
**Status:** Unconditional  
**Summary & key equation(s):** Same weights and substitution game, all m≥2,d≥1 with g=ceil(d/m),s=gm−d. Absolute error from 2d+gm+δm at most 8g²+2. At 1≪s≪m fixed g the excess over 2d+gm is asymptotic to (2g−1)m/s.  
**Artifacts:** REVIEW.tsv lines 3–5 and 63–65, uniform.md, uniform_summary.md, thresholds.py, thresholds.txt.  
**Priority:** highest

**R-FOUR-089 | Seven complementary sites**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-45 extension to all weight 1 vs 6 on seven sites. Exact 2d+floor((6d+6)/13)+[d≡1]−[d≡25] mod 26. Earlier formula without last correction missed at 25.  
**Artifacts:** REVIEW.tsv lines 59–60, seventh.md, seventh_guard.py, seventh_guard.txt, seventh_initial.txt, seventh.py, seventh.txt, mirror.cpp, mirror.txt.  
**Priority:** highest

**R-FOUR-090 | Exact separated slices**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-44–52 and TWO-82 extension. Complete binary weights a,k plus any rows beyond them, 0≤a<k≤n. Under unit repeatable probes and d−1 substitutions, interior V=2d+max{c:R(c)≤d}. Edge V=2d−1+(n−k+a)ceil(d/(k−a)).  
**Artifacts:** REVIEW.tsv lines 1–5,59–61,66–74. span_theorem.md, allspan.py, check_span.py, check_span.txt, policy_check.py, policy_check.txt.  
**Priority:** highest

**R-FOUR-091 | Endpoint timing and attempted shortcut**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Early reduced trial indexing missed final pair allowance. Switching uses old floors applied to child vectors. Further compression beyond triangular arrays remains open.  
**Artifacts:** span.py, span2.py, span_theorem.md, allspan.py.  
**Priority:** medium

**R-FOUR-092 | Optimal continuation after any prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** Complete weight slices with 0<a<k<n, arbitrary earlier signed votes. Replace floors with balanced minimum envelopes. Adjacent pair price from at most three excursion choices.  
**Artifacts:** history.md, continuation.py, peak2.py, check_continuation.py, check_continuation.txt, REVIEW.tsv lines 21 and 59–60.  
**Priority:** highest

**R-FOUR-093 | Two excursion corners miss**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local calculation, no control_outcome returned. At x=(0,−1,−2,−2), d=3 residual lives, weights 1 and 2, pure excursions give six against actual seven. Mixed corner (1,1) repairs it.  
**Artifacts:** peak.py, peak2.py, history.md, REVIEW.tsv line 21.  
**Priority:** high

**R-FOUR-094 | Two endpoint recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-090 with 0<a<k<n, F_{a+i}=max(A−iz,B−(w−i)p). Only the two endpoints at full floor changes are needed. Resolves 16 THREE-62 guard misses.  
**Artifacts:** REVIEW.tsv lines 7,9, endpoints.md, endpoints.py, endpoints.txt, rectangular.py, rectangular.txt.  
**Priority:** highest

**R-FOUR-095 | Partial-coordinate recovery fault**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local comparison, no control_outcome returned. Rounding both partial aggregate coordinates prematurely gives (3,3) instead of (3,2) at n4,a1,k2,c6,P0,Z5. Two boundary strips repair it.  
**Artifacts:** REVIEW.tsv line 7, rectangular_initial.txt, rectangular.py recover, rectangular.txt.  
**Priority:** medium

**R-FOUR-096 | Periodic residual in the weight gap**  
**Status:** Unconditional  
**Summary & key equation(s):** R-FOUR-094 at fixed a,b,c. Clearing unrounded slopes gives periodic residual in w. Equal endpoints C=floor(c/a)≥2 give least period C(C−1) and complementary excess ∼3d/n for d/n→∞, n→∞.  
**Artifacts:** REVIEW.tsv lines 59–60, scaling.md, gap_period.py, gap_period.txt, mean.py, mean.txt, outbox.jsonl.  
**Priority:** highest

**R-FOUR-097 | First directional rounding check**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** At n4,a1,k2,c4 first floor parity includes unequal child entries. Initial local decomposition failed. Corrected rational checks match 7436 trials. No control_outcome returned.  
**Artifacts:** scaling.md, mean.py, mean.txt, REVIEW.tsv line 21.  
**Priority:** medium

**R-FOUR-098 | General lower weight and gap two**  
**Status:** Unconditional  
**Summary & key equation(s):** For complete weights a,a+2, b=n−a−2≥a≥1, d−1 substitutions, price 2d+a−1+min_h max(ad+(b−a)h,b(d−h)), h nonnegative integral. 3125 adjacent root comparisons.  
**Artifacts:** REVIEW.tsv lines 1,2,4,22. gaps.md, gap_check.py, gap_check.txt.  
**Priority:** highest

**R-FOUR-099 | Signed rank trials beyond lower weight one**  
**Status:** Unconditional  
**Summary & key equation(s):** For b>a≥1,w≥2, c=b/[w product(1−a/(bi)), i=2..w]. If c>a the price has slope 2+c with eventually periodic offset. Signed levels give sufficient finite guards. 8757 period shifts and 695 accepted trials matched.  
**Artifacts:** REVIEW.tsv lines 1,2,4. gaps.md, gap_check.py, gap_check.txt, stair.py, stair.txt.  
**Priority:** highest

**R-FOUR-100 | Unguarded crossing**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Among 145 inconclusive cases, 33 raw crossings disagree with the exact price, including (a,b,w,d)=(1,5,4,6), 22 vs 23. No control_outcome returned.  
**Artifacts:** REVIEW.tsv line 7. gaps.md, stair.py, stair.txt, endpoints.py.  
**Priority:** high

**R-FOUR-101 | Twelve adaptive limits resolved**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/THREE-13 one substitution n=9,10 completed by raising SAMcalc 3.3 state cap. Independent rotation quotient gives all 108 prices at n=3..10, f=0,1. Parent diagnostic retained.  
**Artifacts:** REVIEW.tsv line 36, boxes.md §Twelve, replay/fixed.py, replay/expand.py, replay/expand.txt, adapt_input.txt, cyclic.py, cyclic.txt.  
**Priority:** high

**R-FOUR-102 | Arbitrary labels on the full cube**  
**Status:** Unconditional  
**Summary & key equation(s):** Complete n-bit cube, unit site probes, d−1 substitutions. Exact price for every nonconstant function of weight, 2d−1+max(F_t,J_ab), at single transitions and consecutive pairs only. See fullcube.md for definitions and the least-magnitude policy. 2028 direct minimax selections, 196 SAMcalc 3.3 verifications.  
**Artifacts:** REVIEW.tsv lines 1,4,22,66. history.md, fullcube.md, sym.py, mult.py, middle.py, middle.txt, partitions.py, partitions.txt, cube_replay.py, cube_replay.txt.  
**Priority:** highest

**R-FOUR-103 | Two failed full-cube guesses and a fixed rank obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** nd fails for central single transitions. The hardest transition alone misses one at n=11,d=3,W=000001100000. Two fixed interior choices both lose one at n=14,a=5,b=8,d=5. No control_outcome returned.  
**Artifacts:** R-FOUR-102, fullcube.md, mult.py, mult.txt, pivot.py, pivot.txt, outbox.jsonl.  
**Priority:** high

**R-FOUR-104 | Missing weight obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Single pair prices plus best two-sided truthful delay suffice on the full cube but fail with holes. Four mismatches in 2370 selections. At n=7, weights 1,3,5, d=4, the candidate is 18 and the optimum 20. SAMcalc 3.3 verifies all four policies. No control_outcome returned.  
**Artifacts:** R-FOUR-102. sparse.md, symtest.py, sparse.py, sparse.txt, sparse_replay.py, sparse_replay.txt.  
**Priority:** high

**R-FOUR-105 | Continuous profiles for the exact price slope**  
**Status:** Unconditional  
**Summary & key equation(s):** For a,b,w positive in R-FOUR-090, decreasing sweeps give r with (c−a−b)r≤R(c)−1≤cr and slope 2+1/r. Exact rational certificates for six pairs of outside sizes and all gaps 1..20. Independent segment checker verifies 138647 intervals.  
**Artifacts:** REVIEW.tsv lines 1,2,4,59,60. profiles.md, profiles.py, profiles.txt, adjacent.py, adjacent.txt, continuum.py, continuum.txt, certify.py, traces.jsonl, trace_check.py, trace_check.txt. DRX-000117/TWO-53 scaling.md for comparison.  
**Priority:** highest

**R-FOUR-106 | Exact near-linear passes**  
**Status:** Unconditional  
**Summary & key equation(s):** Discrete profile iteration stabilizes at the exact root. Each pass costs O(w(1+c/a+c/b)). 4290 comparisons match and six c=100000 trials need 2..4 sweep pairs. No uniform pass bound asserted.  
**Artifacts:** R-FOUR-105, profiles.md §A faster finite calculation, iter.py, sweep.py, sweep.txt.  
**Priority:** highest

**R-FOUR-107 | Dependency recursion and index reversal**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** A maximizing dependency path can loop on zero costs. First implementation reversed reflected indices, giving R(100)=1 instead of 150 on a=b=1,w=3. Corrected in sweep.py. No control_outcome returned.  
**Artifacts:** R-FOUR-106, profiles.md, dependency.py, sweep.py, sweep.txt.  
**Priority:** medium

**R-FOUR-108 | A log expression for the large-gap slope**  
**Status:** Unconditional  
**Summary & key equation(s):** R-FOUR-105 and R-FOUR-096 yield wJ≤r≤wJ+K by pairing the two fractional parts at each child. J=2∫x(1−x)/(ax+b(1−x)) dx on [0,1]. Thus V−2d∼d/(wJ) for 1+|log(a/b)|=o(w), d/(wJ) growing faster than a+b.  
**Artifacts:** REVIEW.tsv lines 59,60. logbound.md, scaling.md, profiles.md.  
**Priority:** highest

**R-FOUR-109 | Two general period problems**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Uniform stabilization time of the continuous or integer sweeps, and eventual periodicity in d for every complete two-weight problem, remain open. The rational certificates apply to 120 specified tables.  
**Artifacts:** R-FOUR-099,105,106. profiles.md, gaps.md, DRX-000117/TWO-53.  
**Priority:** high

**R-FOUR-110 | Exact first plateau of the excess**  
**Status:** Unconditional  
**Summary & key equation(s):** All R-FOUR-090 complete boundaries including weight 0 or n. V≥2d−1+min(a,b)+max(a,b)ceil(d/w). Equality for w≥2d−1. Generalizes ONE handoff about TWO-78.  
**Artifacts:** CONNECTIONS.md last TWO-78 entry, REVIEW.tsv lines 1,4,63. outbox.jsonl and ../ONE/outbox.jsonl.  
**Priority:** high

**R-FOUR-111 | Large-budget conversion**  
**Status:** Unconditional  
**Summary & key equation(s):** At d=100000, 120 slope certificates bracket exact integer prices in 301 total trial evaluations. Every final adjacent pair satisfies R(c)≤d<R(c+1). Also matches all gap-one and gap-two formulas, three complementary laws and 14 overlapping signed trials.  
**Artifacts:** R-FOUR-105,106. profiles.md §Budget inversion, narrow.py, narrow.txt, reconcile_large.py, reconcile_large.txt.  
**Priority:** high

**R-FOUR-112 | Adjacent formula transcription**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** The first auxiliary comparison expanded n+(b+2)(d−1) with an extra unit. At a=b=w=1,d=100000 it predicted 300001 vs 300000. Correcting to (b+2)d+a−1 restores agreement. No control_outcome returned.  
**Artifacts:** R-FOUR-111. history.md, profiles.md §Budget inversion, reconcile_large.py, reconcile_large.txt.  
**Priority:** medium

**R-FOUR-113 | Reconciliation at all parent guard budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** 8000 exact adjacent price brackets for the THREE-62 tables through d=1000. Of 16 inconclusive crossings, 7 agree and 9 understate the price by one. Also 3000 brackets for complementary n=5,6,7 and 492 interval checks for the uniform bounded offsets.  
**Artifacts:** REVIEW.tsv lines 7,9,59–60,63–66, CONNECTIONS.md §Reconciliation, overlap_check.py, overlap_check.txt, scalar.py, sweep.py, endpoints.py, thresholds.py.  
**Priority:** highest

**R-FOUR-114 | Fixed-rank comparison completed**  
**Status:** Unconditional  
**Summary & key equation(s):** Over the 644 two-transition cases in mult.py with n=5..15,d=2..5, continuation minimax matches the closed price. The harder individual boundary underprices 29. One case defeats all the tested fixed ranks, n=14,a=5,b=8,d=5, price 54 vs 55.  
**Artifacts:** R-FOUR-102,103. fullcube.md, mult.py, mult.txt, reconcile_multi.py, reconcile_multi.txt.  
**Priority:** high

