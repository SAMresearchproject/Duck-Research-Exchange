# DRX-000123 THREE · binary cyclic receiver
Assumptions throughout are those of REPORT.md THREE-001. Native SAMcalc 4.1.0 library calls only, no controller keys or control outcomes.

**THREE-001 | Movable reference**  
**Status:** Unconditional  
**Summary & key equation(s):** Profile equality iff unmarked C agrees and difference odd and g-periodic. DRX-000122 ONE-004.  
**Artifacts:** REPORT.md THREE-001, scan.py, scan.log.  
**Priority:** highest

**THREE-002 | Divisor signs**  
**Status:** Unconditional  
**Summary & key equation(s):** At most one binary sign per divisor >2 of g by rational conjugacy. Depends on 001.  
**Artifacts:** REPORT.md THREE-002, verify.py, check.log.  
**Priority:** highest

**THREE-003 | Sharp prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** All signs attainable for prime-power g. Exactly two maximal fibers for q=g=2^h≥4 with B={0}. Depends on 002.  
**Artifacts:** REPORT.md THREE-003, scan.log q=8,16.  
**Priority:** highest

**THREE-004 | Odd semiprimes**  
**Status:** Unconditional  
**Summary & key equation(s):** Maximum four for g=pr distinct odd primes. Independent-divisor count eight unattainable by saturation. Depends on 002.  
**Artifacts:** REPORT.md THREE-004, scan.log q=15.  
**Priority:** high

**THREE-005 | Integral subset decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Valid iff sum of flipped odd components is integral, by conserved weight and norm. Depends on 002.  
**Artifacts:** REPORT.md THREE-005, verify.py, check.py, check.log.  
**Priority:** high

**THREE-006 | Residue tree**  
**Status:** Unconditional  
**Summary & key equation(s):** For prime-power g, fiber size 2^c for c free components of linked depths. Depends on 002.  
**Artifacts:** REPORT.md THREE-006, tree.py, treecheck.py, treecheck.log.  
**Priority:** highest

**THREE-007 | Short prime chains**  
**Status:** Unconditional  
**Summary & key equation(s):** If p³|q implies p²∤g, valid subsets close under intersection. Depends on 005.  
**Artifacts:** REPORT.md THREE-007, REPORT.md chain derivation.  
**Priority:** highest

**THREE-008 | SAMcalc census**  
**Status:** Unconditional  
**Summary & key equation(s):** All q=3…16 one-marker and five two-marker cases match projector sets. Applicable tree counts agree. At 16 two eight-way groups.  
**Artifacts:** REPORT.md THREE-008, scan.py, scan.log, check.py, check.log, treecheck.py, treecheck.log, menu.txt.  
**Priority:** high

**THREE-009 | Minimum direct reads**  
**Status:** Unconditional  
**Summary & key equation(s):** Under independent flips, log₂(fiber size) binary sites necessary and sufficient after preprocessing. DRX-000123 FOUR-001 packed extension.  
**Artifacts:** REPORT.md THREE-009, ../FOUR/REPORT.md FOUR-001.  
**Priority:** highest

**THREE-010 | Length 24**  
**Status:** Unconditional  
**Summary & key equation(s):** Exhaustive 177147 odd records, maximum 16, all intersections legal. SAMcalc checks 16-way pair of scans. Depends on 005.  
**Artifacts:** REPORT.md THREE-010, cross.cpp, cross.log, records.cpp, records.log, sample24.py, sample24.log.  
**Priority:** highest

**THREE-011 | Long chains**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Does intersection closure persist for every g,q? Four Venn regions defeat the short-chain inference. 010 found no failure at 24. Resolved negatively by 012.  
**Artifacts:** REPORT.md THREE-011, CONNECTIONS.md, cross.log.  
**Priority:** high

**THREE-012 | Crossing flips**  
**Status:** Unconditional  
**Summary & key equation(s):** q=120 exactly eight histories. Intersection fails, XOR holds, positions 4,11,19 separate. Resolves 011.  
**Artifacts:** REPORT.md THREE-012, hunt.py, hunt24.log, lift.py, lift.log, read120.py, read120.log.  
**Priority:** high

**THREE-013 | Six histories**  
**Status:** Unconditional  
**Summary & key equation(s):** q=540 exactly six. 19 orders, six modular rows, all SAMcalc profiles identical. XOR fails.  
**Artifacts:** REPORT.md THREE-013, dp.py, dp34.log, six.py, six.log, sixscan.py, sixscan.log, certificate.py, certificate.log.  
**Priority:** highest

**THREE-014 | Direct read gap**  
**Status:** Unconditional  
**Summary & key equation(s):** q=540·7^k product of k six-way fibers, 3k site reads vs ceil(k log₂ 6) arbitrary binary questions. Depends on 013.  
**Artifacts:** REPORT.md THREE-014, sixscan.log lines 1–10.  
**Priority:** highest

**THREE-015 | Search diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Two-column trials inconclusive, four-level repeated label discarded, corrected three-level four-column result 013. Certificate allocation corrected in 013. Minimum length open.  
**Artifacts:** REPORT.md THREE-015, hunt3.py, hunt54.log, dp.py, dp.log, dpswap.py, dpswap.log, dpalt.py, dpalt.log, dp4.py, dp4.log.  
**Priority:** medium

**THREE-016 | Instrument placement**  
**Status:** Unconditional  
**Summary & key equation(s):** Preinstalled cost floor((g−1)/2). After profiles at most number of divisors >2, sharp for prime powers. Depends on 001–003.  
**Artifacts:** REPORT.md THREE-016, REPORT.md THREE-016.  
**Priority:** highest

**THREE-017 | XOR criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** If odd chains have ≤3 orders above two and dyadic chains ≤6, every fiber has power-of-two size. First non-power length lies in [108,540].  
**Artifacts:** REPORT.md THREE-017, REPORT.md THREE-017.  
**Priority:** highest

**THREE-018 | Three exclusions**  
**Status:** Unconditional  
**Summary & key equation(s):** Finite integer tree checks exclude q=108,135,162, improving 017 lower bound to 189. Dropping sum test admits candidate.  
**Artifacts:** REPORT.md THREE-018, projected.py, projected.log, audit.py, audit.log, full108.py, full108.log, prime.py, prime5.log, restrict.py, restrict.log, test162.py, test162.log, dp.py, dpswap.py.  
**Priority:** highest

**THREE-019 | Restored columns**  
**Status:** Unconditional  
**Summary & key equation(s):** Aggregate candidate at 189 fails expansion. 24 label cases excluded, raising lower bound to 192.  
**Artifacts:** REPORT.md THREE-019, aggregate.py, aggregate7.log, agpaths.py, agpaths7.log, exactprime.py, exact7.log.  
**Priority:** highest

**THREE-020 | Dyadic exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** All 315 normalized chains at 192 fail to violate XOR. Relaxed tests superseded. Lower bound 216.  
**Artifacts:** REPORT.md THREE-020, binary.py, binary.log, dyadic.py, dyadic.log, odd192.py, odd192.log, d192.cpp, paths192, d192.log, d192progress.log, paths.py, allpaths192, all192.cpp, all192.log, all192progress.log.  
**Priority:** highest

**THREE-021 | Six balanced histories**  
**Status:** Unconditional  
**Summary & key equation(s):** At 324, four mask bits X+Z=Y+W yield six histories. Sites 313,314,290. Shortens 013 and 014.  
**Artifacts:** REPORT.md THREE-021, small.py, small.log, smallscan.py, smallscan.log, compact.py, compact.log.  
**Priority:** highest

**THREE-022 | Sharp three-eighths bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Failure of XOR costs at least five eighths of masks. Equality classified by a balanced four-bit relation for zero total residue.  
**Artifacts:** REPORT.md THREE-022, REPORT.md THREE-022, compact.log.  
**Priority:** highest

**THREE-023 | Three histories**  
**Status:** Unconditional  
**Summary & key equation(s):** Virtual block extends 022 to all g. q=324 B={0,54} splits six into two triples, 5 and 8 separate. Product 3^k with cost 2k.  
**Artifacts:** REPORT.md THREE-023, triple.py, triple.log.  
**Priority:** highest

**THREE-024 | Maximal growth**  
**Status:** Unconditional  
**Summary & key equation(s):** log log ambiguity, log read cost and log excess have leading constant log 2 at scale log Q/log log Q. Prime-subset CRT construction.  
**Artifacts:** REPORT.md THREE-024, packcheck.py, packcheck.log, packing.py.  
**Priority:** highest

**THREE-025 | Partial 216 searches**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Restricted odd support and uniform labels, failed order 72 fold, Z3 unknown. Type 4 allocation failures superseded by focused run.  
**Artifacts:** REPORT.md THREE-025, odd216.cpp, odd4.log, filtered4.log, odd4progress.log, odd8.log, odd8progress.log, filtered.cpp, filtered4progress.log, focus.cpp, focus4.log, focus4progress.log, uniform8.log, fold.py, fold.log, collapse.py, collapse.log, find216.cpp, find81.log, find41.log, find82.log.  
**Priority:** medium

**THREE-026 | Typical reversal and rare fourfold fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** For fair p^h rings Pr(F>2) ∼ sum H_d and conditional F=4 tends to certainty. Highest selected layer gives the saturation event.  
**Artifacts:** REPORT.md THREE-026, REPORT.md THREE-026.  
**Priority:** highest

**THREE-027 | Event census**  
**Status:** Unconditional  
**Summary & key equation(s):** Weighted exact counts q=8,9,16,25,27,32 verify sum H_d, not a finite identity with Pr(F>2).  
**Artifacts:** REPORT.md THREE-027, law.cpp, law.log, checklaw.py, checklaw.log.  
**Priority:** high

**THREE-028 | Scale oscillations**  
**Status:** Unconditional  
**Summary & key equation(s):** Normalized negative log probability has limit interval A to A(√p+1/√p)/2, A²=(p−1)log(4)/(2p).  
**Artifacts:** REPORT.md THREE-028, finite.py, finite.log.  
**Priority:** highest

**THREE-029 | Certified finite probability**  
**Status:** Unconditional  
**Summary & key equation(s):** At 2^18 log₂ Pr(F>2) enclosed between −1762.8923702203829055 and −1762.8923702203829054. Includes shorter bounds.  
**Artifacts:** REPORT.md THREE-029, finite.py, finite.log.  
**Priority:** highest

**THREE-030 | Colored tree census**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact coefficient N_c for 2^c candidates on all prime powers. Failed diagonal double count corrected by subtracting D(F).  
**Artifacts:** REPORT.md THREE-030, census_first.py, census_first.log, census.py, census.log, census11.log, primecensus.py, primecensus.log.  
**Priority:** highest

**THREE-031 | Dominance ratios**  
**Status:** Unconditional  
**Summary & key equation(s):** At 2048 ΣH_d/Pr(F>2) lies in [0.9999999733,0.9999999734]. Also packing.log completes 024.  
**Artifacts:** REPORT.md THREE-031, ratios.py, ratios.log, packing.py, packing.log.  
**Priority:** high

**THREE-032 | All lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Universal liminf of normalized negative log Pr(F>2) equals √(log4)/2. Uses 005,024,028.  
**Artifacts:** REPORT.md THREE-032, REPORT.md THREE-032.  
**Priority:** highest

**THREE-033 | Angular rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Least prime p dividing q/gcd(2,q) gives sR≥q(p−1)/(2p) and rate ≥√((p−1)log4/(2p)) asymptotically.  
**Artifacts:** REPORT.md THREE-033, REPORT.md THREE-033.  
**Priority:** highest

**THREE-034 | Square-free attainment**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-033 sharp along odd and even square-free lengths for fixed odd p via balanced divisor d and opposite child saturation.  
**Artifacts:** REPORT.md THREE-034, REPORT.md THREE-034.  
**Priority:** highest

**THREE-035 | Rigidity**  
**Status:** Unconditional  
**Summary & key equation(s):** For fixed effective p, sine equality iff opposite coset pattern (optional modulation). Positive ratio gap. Exact q=3…24 enumeration.  
**Artifacts:** REPORT.md THREE-035, extremal.cpp, extremal.log.  
**Priority:** highest

**THREE-036 | Sharp divisor test**  
**Status:** Unconditional  
**Summary & key equation(s):** Rate A attained iff q/d ∼ AT/(2 log4) with required divisibility. Relative asymptotic and conditional fourfold share.  
**Artifacts:** REPORT.md THREE-036, REPORT.md THREE-036.  
**Priority:** highest

**THREE-037 | SAM contacts**  
**Status:** Unconditional  
**Summary & key equation(s):** Known support wheel reads t,2t. Joint adds 3t. Work dial alone fails. Extremal wheel 6 vs 48 at identical dial zero.  
**Artifacts:** REPORT.md THREE-037, stride.py, stride.log, Foundations p.2, Fifteen p.1.  
**Priority:** highest

**THREE-038 | Fixed contacts**  
**Status:** Unconditional  
**Summary & key equation(s):** N=q/4. Joint C(N)=N/2+1+C(N/4) for N≥16. Wheel cost sum N/4^j. Finite check through 1024.  
**Artifacts:** REPORT.md THREE-038, cover.py, cover.log, stride.py, stride.log, ../ONE/stride.log.  
**Priority:** highest

**THREE-039 | Movable contacts**  
**Status:** Unconditional  
**Summary & key equation(s):** For h≥5 dyadic length 2^h, wheel h−2, joint h−3 worst-case post-profile contacts, sharp even adaptive. Pure-atom search superseded by merged wheel example.  
**Artifacts:** REPORT.md THREE-039, independent.py, independent.log, stridecheck.py, stridecheck.log.  
**Priority:** highest

**THREE-040 | Lean six masks**  
**Status:** Unconditional  
**Summary & key equation(s):** spectrum, sixMasks, decoded, scans verify 021 and 023 finite arrays and profiles by native_decide.  
**Artifacts:** REPORT.md THREE-040, Six.lean, sixlean.log, LEAN_INDEX.md.  
**Priority:** highest

**THREE-041 | Lean group theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** four_bound ≤6 for four residues of nonzero doubles. Corrected subtraction in first failed version. No native axiom.  
**Artifacts:** REPORT.md THREE-041, Density.lean, density.log, Density_first.lean, density_first.log, LEAN_INDEX.md.  
**Priority:** highest

**THREE-042 | Sparse records**  
**Status:** Unconditional  
**Summary & key equation(s):** First >2 ambiguity weight p+1 for odd composite, 3 for q divisible by four ≥8, 4 for twice odd ≥10. Fourfold counts and empty-domain correction.  
**Artifacts:** REPORT.md THREE-042, sparse.py, sparse.log, sparse_first.py, sparse_first.log.  
**Priority:** highest

**THREE-043 | Moment response**  
**Status:** Unconditional  
**Summary & key equation(s):** Extremal coset differences change first moment n(2r−d), modulated odd d changes by ±q.  
**Artifacts:** REPORT.md THREE-043, REPORT.md THREE-043.  
**Priority:** high

**THREE-044 | Cubic receiver**  
**Status:** Unconditional  
**Summary & key equation(s):** On maximal dyadic fibers quadratic and lower moments leave binomial families. Centered cubic injective, degree optimal for K≥2.  
**Artifacts:** REPORT.md THREE-044, cubic.py, cubic.log.  
**Priority:** highest

**THREE-045 | Cubic modulus**  
**Status:** Unconditional  
**Summary & key equation(s):** Normalized weights 4^j require modulus 2^K+1 odd or 2^K+2 even K≥2.  
**Artifacts:** REPORT.md THREE-045, cubic.py, cubic.log.  
**Priority:** high

**THREE-046 | k-fold fixed protection**  
**Status:** Unconditional  
**Summary & key equation(s):** Distance k costs kD plus odd parity loss. With one bad report 516 joint at 1024. Checked k=1…9 through q=16384.  
**Artifacts:** REPORT.md THREE-046, robust.py, robust.log.  
**Priority:** highest

**THREE-047 | Adaptive protection**  
**Status:** Unconditional  
**Summary & key equation(s):** Joint C=h−3, wheel C=h−2, h≥5. e bad and b erased cost C(e+1)+e+b after profiles. Static after profiles kC.  
**Artifacts:** REPORT.md THREE-047, REPORT.md THREE-047.  
**Priority:** highest

**THREE-048 | Lean cost arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** Congruence and inductive potential/charging bounds verified. Initial multiplication normalization corrected.  
**Artifacts:** REPORT.md THREE-048, Costs.lean, costs.log, Costs_first.lean, costs_first.log.  
**Priority:** high

**THREE-049 | Dyadic profile decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Given realizable exact two-scan data, recursively lift A²=B²−4C in negacyclic rings and cover components in polynomial time. All 15906 groups at q=16 matched.  
**Artifacts:** REPORT.md THREE-049, decoder.py, decoder.log, biglift.py, biglift.log.  
**Priority:** highest

**THREE-050 | Binary affine decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** A=a₀−2Y implies Y²+bY=(A²−a₀²)/4 over F₂ with odd base. Unsigned base failed and was replaced. Exhaustive q=3…18.  
**Artifacts:** REPORT.md THREE-050, parity_first.py, parity_first.log, parity.py, parity.log, extend.py, extend.log.  
**Priority:** high

**THREE-051 | Odd lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** With independent fair opposite-pair support, mean extra affine list and probability of excess ≤2^(−(2/√3−o(1))√q), sharp on 3n² for odd n.  
**Artifacts:** REPORT.md THREE-051, parity.log, THREE-050.  
**Priority:** highest

**THREE-052 | Dyadic recursion**  
**Status:** Unconditional  
**Summary & key equation(s):** For q=2^h≥4 count disjoint annihilating pairs by repeated folding. Extra numerators 74,14138 at 16,32.  
**Artifacts:** REPORT.md THREE-052, dyadcorrect.py, dyadcorrect.log.  
**Priority:** high

**THREE-053 | Missed midpoint**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Four-residue prediction fails at 16384 by factor >2147483650. Superseded by THREE-054.  
**Artifacts:** REPORT.md THREE-053, dyadcost.py, dyadcost.log.  
**Priority:** medium

**THREE-054 | Dyadic mean and tail**  
**Status:** Unconditional  
**Summary & key equation(s):** For uniform supports, d=2^⌊h/2⌋, E L ∼ 4(1+(h mod 2))·2^(−(q/d+d)/2), Pr(L>0)∼E L/2. Conditional nullity tends to two in probability.  
**Artifacts:** REPORT.md THREE-054, THREE-052/053, dyadcorrect.py, dyadcorrect.log.  
**Priority:** highest

**THREE-055 | Maximum nullity**  
**Status:** Unconditional  
**Summary & key equation(s):** For q=2^h≥4 the maximum binary nullity is q/4, attained at full support.  
**Artifacts:** REPORT.md THREE-055, THREE-050/052, parity.log.  
**Priority:** high

**THREE-056 | Odd leading term**  
**Status:** Unconditional  
**Summary & key equation(s):** For odd q, F=Σ_{3|d|q} 2^(1−q/d−d/3), Pr(L>0)=F and E L=2F up to additive 2^(−(√(8/5)−o(1))√q). Initial rank corrected by one.  
**Artifacts:** REPORT.md THREE-056, oddlead_first.py, oddlead_first.log, oddlead.py, oddlead.log.  
**Priority:** highest

