Parent scopes from batches. Local derivations in notes. No control_outcome returned.

**R-TWO-001 | Period-eight blindness**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-001 (checked) Period-eight blindness Cyclic switch modulo seven, n≥4. Exactly 16 nonzero bounded invisible differences when 8 divides n, otherwise zero. T²⁴=1 on kernel. REPORT.md L48–55. Product of quadratics gives T⁴+1 since 2−9=−7. Distinct roots divide T²⁴−1. check.py length-eight pairs realize both orbits, seven.log excludes remaining centered triples including ±3 hits.  
**Artifacts:** REVIEW.tsv:L1, notes:L1, ONE/RESULTS_INDEX.md:L4–8 scan.py, faces.json, seven.py, seven.log lines 1–18, REPORT.md “Why eight appears”, outbox.jsonl.  
**Priority:** highest

**R-TWO-002 | Exact fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002 (checked) Exact fibers ONE-001 at n=8k. Eight triples, 4(16^k+36^k)−24 doubles, no larger fibers. Corrects ONE-009. L57–60. check.log census and full span force unique repeated triple lift. Ordered lifts per orbit 8·16^k and 8·36^k count each triple six times.  
**Artifacts:** REVIEW.tsv:L2, notes:L2, ONE/RESULTS_INDEX.md:L10–14 seven.log triple list and lifts, fiber_check.py, fiber_check.log, REPORT.md “The fibers and the extra measurement”.  
**Priority:** highest

**R-TWO-003 | Optimal nonlinear side trit**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-003 (checked) Optimal nonlinear side trit ONE-002. One adaptive raw trit, two fixed adjacent raw trits or one nonlinear symbol from positions 0,2 suffice. No single affine ternary checksum works by B₂−B₃ and B₄=−B₀. L61–65. check.py exhausts nonlinear table. Adjacent B evaluations must alternate ±1 so fourth equals first, incompatible with negation even after folding. Rotated zero defeats one fixed site.  
**Artifacts:** REVIEW.tsv:L3, notes:L3, ONE/RESULTS_INDEX.md:L16–20 seven.py, seven.log final coloring, fiber_check.py, fiber_check.log linear counts, outbox.jsonl.  
**Priority:** highest

**R-TWO-004 | Wheel-only erasure correction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-004 (checked) Wheel-only erasure correction A mod 27 gives (x,y+z) mod 3. Distance three all n≥4, optimal nine-symbol alphabet at n=4. A mod 81 unnecessary. Last-slot sign flip bounds any local mod-54 table by three. L67–75. Successive units recover x,y,z. Any change at i forces slot i and unless neighbors change also i−1,i−2. For two changes both predecessor slots outside support would have to see both, impossible for n≥4. Isolated ± flip changes fourth coefficient by 54. Two survivors need 9²≥81 at n=4.  
**Artifacts:** REVIEW.tsv:L4, notes:L4, ONE/RESULTS_INDEX.md:L22–26 verify.py, verify.log last seven lines, REPORT.md “Error correction”, outbox.jsonl.  
**Priority:** high

**R-TWO-005 | Incorrect triple exclusion**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-009 (context) Incorrect triple exclusion Proposed coordinate cap 6 fails at (−1,−1,1) giving 8. Binary coloring fails. Superseded by ONE-002–003. Squared gaps 0+4+4 refute six and triple forces third color, see check.log.  
**Artifacts:** REVIEW.tsv:L5, notes:L5, ONE/RESULTS_INDEX.md:L52–56 seven_initial.log, outbox.jsonl correction, fiber_check.log.  
**Priority:** high

**R-TWO-006 | Insufficient search filters**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-010 (context) Insufficient search filters Monochrome classes alone insufficient. Independent seventh endpoint count unjustified, removed for ONE-006. Free-distance cap did not settle short periods, replaced by ONE-008. A repeated endpoint is the same variable. Monochrome exclusions need full pair tests and long-cycle costs need short-period verification. See 006/008.  
**Artifacts:** REVIEW.tsv:L6, notes:L6, ONE/RESULTS_INDEX.md:L58–62 classes.py, classes.log, nonlinear.cpp, nonlinear.log, full.log, periods.py, periods.log.  
**Priority:** medium

**R-TWO-007 | Physical implementation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-011 (context) Physical implementation Stability and exact signed residue acquisition under repeated scans remain unmeasured. Compare prepared period-eight pairs with and without ONE-003. L115. Repetition assumes static exact reports. No acquisition measurement inferred.  
**Artifacts:** REVIEW.tsv:L7, notes:L7, ONE/RESULTS_INDEX.md:L64–68 REPORT.md “Evidence and interpretation”.  
**Priority:** medium

**R-TWO-008 | Work-only repair and selector cost**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-012 (checked) Work-only repair and selector cost ONE-002. One extra work residue m=6 suffices but needs six labels without context. Smallest m for three labels is 8. At m=6 exactly four states of g(y₀) permit three labels. L121–129. check.py verifies all 30 ordered mod-six edges, six selector incompatibilities and both coloring tables. 21,28,70 cover smaller competing divisors 2–5,7.  
**Artifacts:** REVIEW.tsv:L8, notes:L8, ONE/RESULTS_INDEX.md:L70–74 REPORT.md “A second receiver”, encoder.py, encoder.log, side.py, side.log, joint.py, joint.log, outbox.jsonl. Independent ONE-008 check in independent.py and independent.log.  
**Priority:** highest

**R-TWO-009 | Sharp probability bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-017 (checked) Sharp probability bounds ONE-016. P<18(2/3)^(n/2) uniform trits or P<12(3/4)^(n/2) for independent fair signs, all m≥3. Both asymptotically attained at m=4,n=4k. L131–144 conditional on 016 histograms. check.py squares both retained exponential lists and verifies finite prefix and negative dominance at cutoff. Dividing leading 36,144 by 81,256 gives squared bases 4/9,9/16.  
**Artifacts:** REVIEW.tsv:L9, notes:L9, ONE/RESULTS_INDEX.md:L100–104 sharp.py, sharp.log, weighted.py, weighted.log, weighted.json, weighted_bound.py, weighted_bound.log, outbox.jsonl.  
**Priority:** highest

**R-TWO-010 | Infinite mechanical transcripts**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-018 (checked) Infinite mechanical transcripts Foundations p.5 ReceiverState.step, all starts on fresh copies. Joint output leaves exactly {0,51,204,255} and {136,187}. Action adds 15 to first class. Trit adds three pairs. Four fixed traces required for each full partition. L146–170. check.py refines successor classes to stability, then tests all start subsets through four. Equality survives every extension by induction, including the five zero-action bytes.  
**Artifacts:** REVIEW.tsv:L10, notes:L10, ONE/RESULTS_INDEX.md:L106–110 machine.py, machine.log, machine.json, distinguish.py, distinguish.log, labels.json, dark.py, dark.log, designs.py, designs.log, designs_initial.log (restricted display corrected), REPORT.md “The running receiver”.  
**Priority:** highest

**R-TWO-011 | Trace and sign frontier**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-019 (checked) Trace and sign frontier ONE-018. Minimum fixed original bits with one unbounded trace are 4,4,5 for joint, action, trit, with two traces 2,3,3. Restricted starts compared. L171. check.log enumerates masks hitting every within-trace XOR, exactly equivalent to fixed sign separation for 32 independent settings and their pairs.  
**Artifacts:** REVIEW.tsv:L11, notes:L11, ONE/RESULTS_INDEX.md:L112–116 augmented.py, augmented.log, augmented_initial.log stopped, single.py, single.log, outbox.jsonl.  
**Priority:** high

**R-TWO-012 | Contact optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-020 (checked) Contact optimum ONE-018. At minimum sign budgets 2,3,2, fixed contacts 4,4,6 and adaptive 3,3,6 in same order. Zero-branch constraint lower bound. L173–175 and adapt_machine.py solve. Duplicate fresh prefix gives known outputs, so progress maximum suffices. All branches charged including silent advances. both/action.log exclude two, replay.log attains three. Fixed cover must hit chosen residual pair, contact.py iterates prefixes in cost order. Zero trit branch needs eight independent constraints including signs.  
**Artifacts:** REVIEW.tsv:L12, notes:L12, ONE/RESULTS_INDEX.md:L118–122 contact.py, contact.log, adapt_machine.py, both.log, action.log, trit.log and corresponding *_tree.json, *_policy.json, replay.py, replay.log. Initial restricted tie ordering corrected to global.  
**Priority:** highest

**R-TWO-013 | Polynomial phase and cyclic switch blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-037 (checked) Polynomial phase and cyclic switch blocks ONE-013, FOUR notes 2809,2826 seconds. Binary labels, independent cyclic characters m≥3 plus polynomial phase. Exact constant-phase census. Linear drift leaves one pair iff m=4,8,16 and 4 divides n. Quadratic removes all. Ternary m≥5 likewise separated by moments through degree two. L356–366 using 013. Repetition multiplies first surviving moment by repeat count. Opposite-column complements give square, nonconstant third column yields 3(2^(n/3)−2) pairs. Pattern 1,−1,−1,1 has second moment −1−4+9=4. Ternary uniqueness of centered lift needs m≥5.  
**Artifacts:** REVIEW.tsv:L13, notes:L13, ONE/RESULTS_INDEX.md:L220–224 REPORT.md “Complete binary census”, moments.py, moments.log, binary.py, binary.log, hidden.py, hidden.log, outbox.jsonl.  
**Priority:** highest

**R-TWO-014 | Pair versus triple**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-038 (checked) Pair versus triple ONE-037 and Beneath p.20 §6.5, one display, m=5, 6|n, phase degree 0, common A. Zero-false-alarm optimum min{(1+2u²)/3,(1+u³)/2}, u=A^(n/3), crossing at (1+√13)/6. L368–374. PSD averaging gives uniform weights. Six times miss difference is −1+4u²−3u³, root (1+√13)/6 besides unity. Requires protected blocks.  
**Artifacts:** REVIEW.tsv:L14, notes:L14, ONE/RESULTS_INDEX.md:L226–230 REPORT.md “Fixed affinity”, allocation.py, allocation.log.  
**Priority:** highest

**R-TWO-015 | Optimal redistribution**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-039 (checked) Optimal redistribution ONE-038 varying independent marks, fixed P=∏A_j. Minimum miss min{(1+2P^(2/3))/3,(1+√P)/(3−√P)}. Transition P=0.28355214224968566… . Six-use example improves click by 0.00438188265… . L376–390. Interior log derivatives force wx constant and unequal roots multiply to 1/2. Split repeated larger root gives negative curvature since x²>1/2. For smaller x increasing x decreases b=P/x through 1/2 with a<b, hence local maximum. Boundary concavity gives equal residual halves. At s=.729 substitution yields .7613386173.  
**Artifacts:** REVIEW.tsv:L15, notes:L15, ONE/RESULTS_INDEX.md:L232–236 REPORT.md “Optimal allocation”, allocation.py, allocation.log, outbox.jsonl.  
**Priority:** highest

**R-TWO-016 | Unknown allocation minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-040 (checked) Unknown allocation minimax ONE-037–039, m5 degree-zero model with only product known. Worst-case optimum (1+P)/2 for 6|n and (5+4P)/9 for odd multiples of three. L392–394. Concentrating marks reduces to two classes. For odd triples each edge avoids one of three placements giving mean (1+2P)/3, hence uniform miss (5+4P)/9. Log simplex convexity bounds every allocation.  
**Artifacts:** REVIEW.tsv:L16, notes:L16, ONE/RESULTS_INDEX.md:L238–242 REPORT.md “If only the product is known”.  
**Priority:** high

**R-TWO-017 | Closeout replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-057 (checked) Closeout replay DRX-000123 ONE-001–056 selected evidence. First staged replay missed joint7.log. Staging corrected for both fault plan inputs. Six data files, ten logs and five Lean reports byte-identical, 28 sparse table checks equal by name. Rechecked byte equality and sorted sparse multiset by inspected closeout_compare.py, local compare. Sorting handles reordered rows but preserves multiplicity. Missing joint7.log repaired alongside action8.log.  
**Artifacts:** REVIEW.tsv:L17, notes:L17, ONE/RESULTS_INDEX.md:L340–344 REPORT.md “Replay and handoff”, closeout_replay.sh, closeout_lean.sh, closeout_compare.py, closeout/missing_input.log, closeout/replay_status.log, closeout/lean_status.log, closeout/compare.log, SHA256SUMS.  
**Priority:** high

**R-TWO-018 | Movable reference**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-001 (checked) Movable reference Profile equality iff unmarked C agrees and difference odd and g-periodic. DRX-000122 ONE-004. THREE REPORT sections numbered throughout. 001 assumes 122 ONE-004. At m=1 subtract w(q−w) from (w+1)(q−w−1) to recover w. Laplacian kernel constants fixed at lag zero. Two odd reflections multiply to translation, including g=2 uniqueness.  
**Artifacts:** REVIEW.tsv:L18, notes:L18, THREE/RESULTS_INDEX.md:L4–8 REPORT.md THREE-001, scan.py, scan.log.  
**Priority:** highest

**R-TWO-019 | Divisor signs**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-002 (checked) Divisor signs At most one binary sign per divisor >2 of g by rational conjugacy. Depends on 001. 002. P_e retains characters with order dividing e. Möbius subtraction isolates d. Equal squares at one primitive root imply equality up to one sign in its field and conjugation carries that sign throughout.  
**Artifacts:** REVIEW.tsv:L19, notes:L19, THREE/RESULTS_INDEX.md:L10–14 REPORT.md THREE-002, verify.py, check.log.  
**Priority:** highest

**R-TWO-020 | Sharp prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-003 (checked) Sharp prime powers All signs attainable for prime-power g. Exactly two maximal fibers for q=g=2^h≥4 with B={0}. Depends on 002. 003. Valuation separates pure waves, markers solve 2b=0. Full dyadic freedom forces disjoint integral supports by independent sign alignment. Inductively only ±quarter classes remain per order. Midpoint distinguishes two weights, including q=4.  
**Artifacts:** REVIEW.tsv:L20, notes:L20, THREE/RESULTS_INDEX.md:L16–20 REPORT.md THREE-003, scan.log q=8,16.  
**Priority:** highest

**R-TWO-021 | Odd semiprimes**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-004 (checked) Odd semiprimes Maximum four for g=pr distinct odd primes. Independent-divisor count eight unattainable by saturation. Depends on 002. 004. Five vertices force an edge in every direction by pigeonhole. Integral row average ±1 saturates all entries and opposite row blocks every nonzero integral column. Row zero allows independent r/pr joint reversal attaining four.  
**Artifacts:** REVIEW.tsv:L21, notes:L21, THREE/RESULTS_INDEX.md:L22–26 REPORT.md THREE-004, scan.log q=15.  
**Priority:** high

**R-TWO-022 | Integral subset decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-005 (checked) Integral subset decoder Valid iff sum of flipped odd components is integral, by conserved weight and norm. Depends on 002. 005. A flip subtracts exactly its odd projection, with zero at markers. Parseval and DC invariance give sum y(y−1)=0, each integral term nonnegative even for negative y.  
**Artifacts:** REVIEW.tsv:L22, notes:L22, THREE/RESULTS_INDEX.md:L28–32 REPORT.md THREE-005, verify.py, check.py, check.log.  
**Priority:** high

**R-TWO-023 | Residue tree**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-006 (checked) Residue tree For prime-power g, fiber size 2^c for c free components of linked depths. Depends on 002. 006. Leaf product uv=0 propagates upward since one child mean factor is constant across siblings. Nonzero parent forces next increment into same part even when cancelling. Frozen tail links remove exactly those degrees.  
**Artifacts:** REVIEW.tsv:L23, notes:L23, THREE/RESULTS_INDEX.md:L34–38 REPORT.md THREE-006, tree.py, treecheck.py, treecheck.log.  
**Priority:** highest

**R-TWO-024 | Short prime chains**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-007 (checked) Short prime chains If p³|q implies p²∤g, valid subsets close under intersection. Depends on 005. 007. Chain projector averages with p-unit denominator. Missing Venn region makes intersection empty, smaller input or sum minus total. Longer chains have ≤2 eligible levels, ensuring nested or disjoint. Primewise integrality gives XOR.  
**Artifacts:** REVIEW.tsv:L24, notes:L24, THREE/RESULTS_INDEX.md:L40–44 REPORT.md THREE-007, REPORT.md chain derivation.  
**Priority:** highest

**R-TWO-025 | SAMcalc census**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-008 (checked) SAMcalc census All q=3…16 one-marker and five two-marker cases match projector sets. Applicable tree counts agree. At 16 two eight-way groups. 008. check.py grouping includes redundant weight by 001. Counted 19 verification lines in parent check.log. At 16, 256+2·15048+4·600+8·2=32768 and 15906 groups independently agree with decoder.log.  
**Artifacts:** REVIEW.tsv:L25, notes:L25, THREE/RESULTS_INDEX.md:L46–50 REPORT.md THREE-008, scan.py, scan.log, check.py, check.log, treecheck.py, treecheck.log, menu.txt.  
**Priority:** high

**R-TWO-026 | Minimum direct reads**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-009 (checked) Minimum direct reads Under independent flips, log₂(fiber size) binary sites necessary and sufficient after preprocessing. DRX-000123 FOUR-001 packed extension. 009. Two independently additive changes at same bit would each need identical nonzero increment, impossible jointly. One site per atom attains binary leaf bound. Packed constant pair needs separate bit.  
**Artifacts:** REVIEW.tsv:L26, notes:L26, THREE/RESULTS_INDEX.md:L52–56 REPORT.md THREE-009, ../FOUR/REPORT.md FOUR-001.  
**Priority:** highest

**R-TWO-027 | Length 24**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-010 (checked) Length 24 Exhaustive 177147 odd records, maximum 16, all intersections legal. SAMcalc checks 16-way pair of scans. Depends on 005. 010. cross.cpp final loop checks intersections safely because b&e≤b and every submask already visited. Oddness reduces integrality to 11 sites and 3^11=177147 records. cross.log max 16, matching sample24 witness.  
**Artifacts:** REVIEW.tsv:L27, notes:L27, THREE/RESULTS_INDEX.md:L58–62 REPORT.md THREE-010, cross.cpp, cross.log, records.cpp, records.log, sample24.py, sample24.log.  
**Priority:** highest

**R-TWO-028 | Long chains**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-011 (context) Long chains Does intersection closure persist for every g,q? Four Venn regions defeat the short-chain inference. 010 found no failure at 24. Resolved negatively by 012. 011. Four populated regions remove empty-region inference. q=24 negative search superseded by masks.log q=120.  
**Artifacts:** REVIEW.tsv:L28, notes:L28, THREE/RESULTS_INDEX.md:L64–68 REPORT.md THREE-011, CONNECTIONS.md, cross.log.  
**Priority:** high

**R-TWO-029 | Crossing flips**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-012 (checked) Crossing flips q=120 exactly eight histories. Intersection fails, XOR holds, positions 4,11,19 separate. Resolves 011. 012. Local masks.py divisor subtraction and entrywise division yield eight at 120, intersection false and XOR true. Read tuples 4,11,19 distinguish eight, meeting depth three.  
**Artifacts:** REVIEW.tsv:L29, notes:L29, THREE/RESULTS_INDEX.md:L70–74 REPORT.md THREE-012, hunt.py, hunt24.log, lift.py, lift.log, read120.py, read120.log.  
**Priority:** high

**R-TWO-030 | XOR criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-017 (checked) XOR criterion If odd chains have ≤3 orders above two and dyadic chains ≤6, every fiber has power-of-two size. First non-power length lies in [108,540]. 017. Two singleton regions among six levels let a half-period shift annihilate higher and double lower, exactly sufficient for XOR. Below 108 only mixed 54 needs checking and both chains lose first order.  
**Artifacts:** REVIEW.tsv:L30, notes:L30, THREE/RESULTS_INDEX.md:L100–104 REPORT.md THREE-017, REPORT.md THREE-017.  
**Priority:** highest

**R-TWO-031 | Three exclusions**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-018 (checked) Three exclusions Finite integer tree checks exclude q=108,135,162, improving 017 lower bound to 189. Dropping sum test admits candidate. 018. Equal child residual sums eliminate the increment, so future joins depend only on totals. Normalize one region by complements and enumerate 3! others. 108/135 opposite difference divisible by 27 would erase offending root. At 162 both types need checking on residue 1, mirror fixes 2. Reviewed completed full108, prime5, test162 logs, using projected filter and total together.  
**Artifacts:** REVIEW.tsv:L31, notes:L31, THREE/RESULTS_INDEX.md:L106–110 REPORT.md THREE-018, projected.py, projected.log, audit.py, audit.log, full108.py, full108.log, prime.py, prime5.log, restrict.py, restrict.log, test162.py, test162.log, dp.py, dpswap.py.  
**Priority:** highest

**R-TWO-032 | Restored columns**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-019 (checked) Restored columns Aggregate candidate at 189 fails expansion. 24 label cases excluded, raising lower bound to 192. 019. exactprime.py split enumerates five ordered leaves by decrement, max norm pruning valid since unit coordinates. Only unrestricted sibling permutations can be dropped. Counted 24 exclusions exact7.log across six orders. Aggregate equality alone misses relative residuals.  
**Artifacts:** REVIEW.tsv:L32, notes:L32, THREE/RESULTS_INDEX.md:L112–116 REPORT.md THREE-019, aggregate.py, aggregate7.log, agpaths.py, agpaths7.log, exactprime.py, exact7.log.  
**Priority:** highest

**R-TWO-033 | Dyadic exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-020 (checked) Dyadic exclusion All 315 normalized chains at 192 fail to violate XOR. Relaxed tests superseded. Lower bound 216. 020. 7!/(2!³·2)=315, confirmed allpaths192 count. all192.cpp sig checks totals and two independent contrasts. Child difference divided by 2^l equals doubled increment. Mirror negation preserves divisibility. Root x[1]%32 sufficient by oddness. Empty all192.log with 527964 nodes supersedes 144-path test.  
**Artifacts:** REVIEW.tsv:L33, notes:L33, THREE/RESULTS_INDEX.md:L118–122 REPORT.md THREE-020, binary.py, binary.log, dyadic.py, dyadic.log, odd192.py, odd192.log, d192.cpp, paths192, d192.log, d192progress.log, paths.py, allpaths192, all192.cpp, all192.log, all192progress.log.  
**Priority:** highest

**R-TWO-034 | Six balanced histories**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-021 (checked) Six balanced histories At 324, four mask bits X+Z=Y+W yield six histories. Sites 313,314,290. Shortens 013 and 014. 021. masks.py rebuilds z from 013 and checks all sites, finding six and six distinct triples. Balance counts 1²+2²+1²=6. Three reads optimal. Lower exclusions leave [216,324].  
**Artifacts:** REVIEW.tsv:L34, notes:L34, THREE/RESULTS_INDEX.md:L124–128 REPORT.md THREE-021, small.py, small.log, smallscan.py, smallscan.log, compact.py, compact.log.  
**Priority:** highest

**R-TWO-035 | Sharp three-eighths bound**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-022 (checked) Sharp three-eighths bound Failure of XOR costs at least five eighths of masks. Equality classified by a balanced four-bit relation for zero total residue. 022. Each Venn residue survives doubling, hence choose four such blocks. Two-bit multiplicities have norm squared ≤6. Equality in translated Cauchy forces coincident double points and common ±offset. Other bits cannot shift target. Mod order 3 weight classes count 5,5,6 and higher orders also require weight two.  
**Artifacts:** REVIEW.tsv:L35, notes:L35, THREE/RESULTS_INDEX.md:L130–134 REPORT.md THREE-022, REPORT.md THREE-022, compact.log.  
**Priority:** highest

**R-TWO-036 | Three histories**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-023 (checked) Three histories Virtual block extends 022 to all g. q=324 B={0,54} splits six into two triples, 5 and 8 separate. Product 3^k with cost 2k. 023. Complement bijection doubles numerator and denominator. Freeze nonzero virtual block to get three. gcd=108 freezes Z only, masks.log confirms both triples. Disjoint scale supports force two worst-branch reads per copy even interleaved.  
**Artifacts:** REVIEW.tsv:L36, notes:L36, THREE/RESULTS_INDEX.md:L136–140 REPORT.md THREE-023, triple.py, triple.log.  
**Priority:** highest

**R-TWO-037 | Maximal growth**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-024 (checked) Maximal growth log log ambiguity, log read cost and log excess have leading constant log 2 at scale log Q/log log Q. Prime-subset CRT construction. 024. Each CRT factor has zero mean, so distinct subset orders cannot mix, and separate P slices force additive 3K site cost. Excess (3−log₂6)K+O(1) shares exponent. Small primes cost O(L/log²L), remaining exponents ≤L/(log L−3log log L), matching lower log K.  
**Artifacts:** REVIEW.tsv:L37, notes:L37, THREE/RESULTS_INDEX.md:L142–146 REPORT.md THREE-024, packcheck.py, packcheck.log, packing.py.  
**Priority:** highest

**R-TWO-038 | SAM contacts**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-037 (checked) SAM contacts Known support wheel reads t,2t. Joint adds 3t. Work dial alone fails. Extremal wheel 6 vs 48 at identical dial zero. 037. Divide wheel difference by six using known support. Reduction mod 3 forces first sign fixed then second, third invisible since 54. Dial parity resolves third only with first two. ±6 gives residues 6,48.  
**Artifacts:** REVIEW.tsv:L38, notes:L38, THREE/RESULTS_INDEX.md:L220–224 REPORT.md THREE-037, stride.py, stride.log, Foundations p.2, Fifteen p.1.  
**Priority:** highest

**R-TWO-039 | Fixed contacts**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-038 (checked) Fixed contacts N=q/4. Joint C(N)=N/2+1+C(N/4) for N≥16. Wheel cost sum N/4^j. Finite check through 1024. 038. Singleton reversal forces each opposite class hit. Alternating levels pack wheel bound. Joint perfect alternation leaves N/4 parent contacts necessary, paying 1+Φ(y) for y≥4. Positive incoming b absorbs floor(b/2) deficit. Recursing 256→64→16→4 gives 129+33+9+3=174.  
**Artifacts:** REVIEW.tsv:L39, notes:L39, THREE/RESULTS_INDEX.md:L226–230 REPORT.md THREE-038, cover.py, cover.log, stride.py, stride.log, ../ONE/stride.log.  
**Priority:** highest

**R-TWO-040 | Movable contacts**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-039 (checked) Movable contacts For h≥5 dyadic length 2^h, wheel h−2, joint h−3 worst-case post-profile contacts, sharp even adaptive. Pure-atom search superseded by merged wheel example. 039. Post-profile each branch must cover every free component. At depth five absent pairings force pure 8 on valuation one or small period on odds, excluding two other disjoint supports via doubling. Sharp joint odd residues map under 3 to ±3,±21,±27, missing others modulo coarser supports. Wheel merged low orders avoid doubling into valuation two.  
**Artifacts:** REVIEW.tsv:L40, notes:L40, THREE/RESULTS_INDEX.md:L232–236 REPORT.md THREE-039, independent.py, independent.log, stridecheck.py, stridecheck.log.  
**Priority:** highest

**R-TWO-041 | Lean six masks**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-040 (checked) Lean six masks spectrum, sixMasks, decoded, scans verify 021 and 023 finite arrays and profiles by native_decide. 040. Six.lean theorem statements and sixlean.log agree on native axioms. masks.py independently verifies mask and read counts. Finite profile equality does not supply general spectral completeness.  
**Artifacts:** REVIEW.tsv:L41, notes:L41, THREE/RESULTS_INDEX.md:L238–242 REPORT.md THREE-040, Six.lean, sixlean.log, LEAN_INDEX.md.  
**Priority:** highest

**R-TWO-042 | Dyadic profile decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-049 (checked) Dyadic profile decoder Given realizable exact two-scan data, recursively lift A²=B²−4C in negacyclic rings and cover components in polynomial time. All 15906 groups at q=16 matched. 049. Squaring E±R recovers both half squares via sum and signed rotation. Integral true root survives and irreducibility bounds choices. Five half-size calls and logarithmic depth keep bit lengths polynomial. decoder.py L81 compares XOR indicators, necessary as signed changes reverse across opposite sites. decoder.log 15906 at 16.  
**Artifacts:** REVIEW.tsv:L42, notes:L42, THREE/RESULTS_INDEX.md:L292–296 REPORT.md THREE-049, decoder.py, decoder.log, biglift.py, biglift.log.  
**Priority:** highest

**R-TWO-043 | Binary affine decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-050 (checked) Binary affine decoder A=a₀−2Y implies Y²+bY=(A²−a₀²)/4 over F₂ with odd base. Unsigned base failed and was replaced. Exhaustive q=3…18. 050. Expanding square gives Y²−a₀Y before reduction, hence linear system by Frobenius. Unsigned base would require asymmetric flips. Exact recheck distinguishes nullity two groups with two vs four histories. extend.log through 18.  
**Artifacts:** REVIEW.tsv:L43, notes:L43, THREE/RESULTS_INDEX.md:L298–302 REPORT.md THREE-050, parity_first.py, parity_first.log, parity.py, parity.log, extend.py, extend.log.  
**Priority:** high

**R-TWO-044 | Odd lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-051 (checked) Odd lengths With independent fair opposite-pair support, mean extra affine list and probability of excess ≤2^(−(2/√3−o(1))√q), sharp on 3n² for odd n. 051. Distinct nonzero restricted columns imply 4rs′≥2m−2r. Interval averaging costs ≤4sr/q rank overlap and 4r consecutive values identify sparse candidates. Large spectra restricted to first r pairs give independent uniform projections by Vandermonde, costing (3/4)^r. AM-GM on sr≥q/3 meets ±n mod 3n with rank ≤2n.  
**Artifacts:** REVIEW.tsv:L44, notes:L44, THREE/RESULTS_INDEX.md:L304–308 REPORT.md THREE-051, parity.log, THREE-050.  
**Priority:** highest

**R-TWO-045 | Dyadic recursion**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-052 (checked) Dyadic recursion For q=2^h≥4 count disjoint annihilating pairs by repeated folding. Extra numerators 74,14138 at 16,32. 052. Folding ordinary pairs gives empty weights A²+B², singleton 2AB and repeated C². Midpoint factor A+B because larger threshold forces repeated v midpoint zero. Exact smaller valuation by threshold subtraction avoids duplication. Remove 2·2^N−1 zero-side cases.  
**Artifacts:** REVIEW.tsv:L45, notes:L45, THREE/RESULTS_INDEX.md:L310–314 REPORT.md THREE-052, dyadcorrect.py, dyadcorrect.log.  
**Priority:** high

**R-TWO-046 | Missed midpoint**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-053 (context) Missed midpoint Four-residue prediction fails at 16384 by factor >2147483650. Superseded by THREE-054. 053. dyadcost.log final ratio lower endpoint 2147483650.000046223402. Whole midpoint maps to shorter zero, leaving shorter midpoint unconstrained. Replaced by 054.  
**Artifacts:** REVIEW.tsv:L46, notes:L46, THREE/RESULTS_INDEX.md:L316–320 REPORT.md THREE-053, dyadcost.py, dyadcost.log.  
**Priority:** medium

**R-TWO-047 | Dyadic mean and tail**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-054 (checked) Dyadic mean and tail For uniform supports, d=2^⌊h/2⌋, E L ∼ 4(1+(h mod 2))·2^(−(q/d+d)/2), Pr(L>0)∼E L/2. Conditional nullity tends to two in probability. 054. Single midpoint costs n/2+d/2−1 giving factor two then two orientations and two periods only for odd h. Tie overlap exponent ≥7d₀/4−2 vs H=3d₀/2. Large d tail decays since log₂(1+2^(−3/2))<1/2. Ordinary one-pair exponent ≥√(3q/2)−O(log q), larger than either H. Unique unordered split gives k=2.  
**Artifacts:** REVIEW.tsv:L47, notes:L47, THREE/RESULTS_INDEX.md:L322–326 REPORT.md THREE-054, THREE-052/053, dyadcorrect.py, dyadcorrect.log.  
**Priority:** highest

**R-TWO-048 | Maximum nullity**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-055 (checked) Maximum nullity For q=2^h≥4 the maximum binary nullity is q/4, attained at full support. 055. Below half valuation, smaller factor valuation must equal ν(b), so solutions in two cosets of dimension ν(b)/2≤q/4−1. Repeated full support attains q/4 including shorter midpoint.  
**Artifacts:** REVIEW.tsv:L48, notes:L48, THREE/RESULTS_INDEX.md:L328–332 REPORT.md THREE-055, THREE-050/052, parity.log.  
**Priority:** high

**R-TWO-049 | Odd leading term**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-056 (checked) Odd leading term For odd q, F=Σ_{3|d|q} 2^(1−q/d−d/3), Pr(L>0)=F and E L=2F up to additive 2^(−(√(8/5)−o(1))√q). Initial rank corrected by one. 056. Folding to period d, translation invariance kills folded ±d/3 coordinate already, saving exactly one constraint. Other one-pair gcd≤d/5 gives sr≥2q/5. Retained distinct periods force ≥2/3 fresh support with O(1) rank overlap, exponent ≥2/√3+2/9>√(8/5). When 3∤q only an additive bound remains.  
**Artifacts:** REVIEW.tsv:L49, notes:L49, THREE/RESULTS_INDEX.md:L334–338 REPORT.md THREE-056, oddlead_first.py, oddlead_first.log, oddlead.py, oddlead.log.  
**Priority:** highest

**R-TWO-050 | Blind adaptive count**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-021 (checked) Blind adaptive count DRX-000123 FOUR-016–019, two-label model of DRX-000095 reading 07. For at most s displays and exact adaptive types without length cap, 2s−1 necessary, 2s sufficient. Eventual separation of finite lists by one type and successive algebraic dimension cuts replace a multiplicity-blind exponential fit. hidden.md 021. A nonzero fixed diagonal after stripping exp(aT) has positive-base exponential polynomial coefficients, eventually nonzero. Zero slope at a=1 contributes only degree zero when all A vanish. Common large t then r separates finite witnesses. Each proper level drops dimension, plus one final query. Regular fibers retain dimension ≥2s−1 minus queries, allowing repeated q outside lower-bound patch.  
**Artifacts:** REVIEW.tsv:L50, notes:L50, FOUR/RESULTS_INDEX.md:L124–128 hidden.md FOUR-021.  
**Priority:** high

**R-TWO-051 | Two displays with length five**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-022 (checked) Two displays with length five With unknown probabilities the panel (2,1),(5,1),(4,2) attains three by a monotone scalar equation. 216 inputs and 166 visible spectra. Superseded in maximum length by FOUR-023. 022. Corrected factor 3 in twin.log model. Y′=(3.5S−Y)/(5.75+X) lies in stated interval. Completing square in Y/X gives derivative ≤S−3Y′+Y′²/2<0. At zero X only v² matters by exchange. 216 cases collapse to 166 spectra.  
**Artifacts:** REVIEW.tsv:L51, notes:L51, FOUR/RESULTS_INDEX.md:L130–134 hidden.md FOUR-022, twin.py, twin.log. Failed factor 2 corrected to 3 and artificial padded mass excluded from division in conditional calculation, twin_first.log and twin_second.log.  
**Priority:** medium

**R-TWO-052 | Simultaneous two-display optima**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-023 (checked) Simultaneous two-display optima FOUR-019,021,022. Unknown law, at most two displays. (3,1),(4,1),(4,2) recover all visible spectra via unique feasible S solving Y²=XW. Both number and length minimal. 023. Eliminating Y gives B−3A=S(X−13/4). At a feasible crossing 4XS+(13/4−X)W/S≥4√3|Y|, strictly dominating 5Y except common zero where displayed factor is strictly negative off S₀. Equal q recovers unordered defects. Count lower 021 and length lower 019 are distinct.  
**Artifacts:** REVIEW.tsv:L52, notes:L52, FOUR/RESULTS_INDEX.md:L136–140 hidden.md FOUR-023.  
**Priority:** highest

**R-TWO-053 | Fixed five impossible for three**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-024 (checked) Fixed five impossible for three FOUR-016. Unknown law, s=3. Through length 20, 100 types yield 160732 distinct derivative hyperplanes. A local minimum contradicts open image for five outputs except one-zero panels, which merge equal q. Six adaptive and seven fixed suffice through length six. Strengthened by FOUR-026. 024. replay/hess.log exactly matches hess.log. 100 choose 3 gives 161700 triples with 160732 primitive normals. Full row span allows identity on centered directions and square increment fills mean defect. Symmetric roots give open chart even at coincidence. Rank-two adaptive branch has only one spare mass so at most one repeated group.  
**Artifacts:** REVIEW.tsv:L53, notes:L53, FOUR/RESULTS_INDEX.md:L142–146 hidden.md FOUR-024, hess.py, hess.log, panels.py, panels.log, witness.json, jac.py, jac.log. Jacobian sign changes for 125 of 126 panels through length six and the final two lengths at s=3,4,5.  
**Priority:** high

**R-TWO-054 | Fixed six obstruction by winding**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033 (checked) Fixed six obstruction by winding FOUR-024,026. For unknown three-display law, length cap six, 77 six-type panels have opposite cubic orientation witnesses, five fail at equal q. Two of 84 remain open, see FOUR-038. 033. Local orientation.py verifies all 77 opposite determinant pairs from cubics.json. Cubic harmonic survives since summing three rotations kills first harmonic. Opposite parameter chord winds ±1, invariant under nonzero homotopy. Five equal-law failures leave 84−77−5=2. Shared minors audited by parent auditcubic.py.  
**Artifacts:** REVIEW.tsv:L54, notes:L54, FOUR/RESULTS_INDEX.md:L196–200 hidden.md FOUR-033, cubic.py, cubic.log, cubics.json, auditcubic.py, auditcubic.log.  
**Priority:** high

**R-TWO-055 | Bernoulli minimax scaling**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-034 (checked) Bernoulli minimax scaling FOUR-025. Fixed known law, multiplicity n, fixed length bound ≥R*, N adaptive fresh miss bits. Expected minimax matching losses Θ(N^(−1/(2n))) for defects and Θ(N^(−1/(4n))) for affinities. Keeping tags gives affinity upper rate N^(−1/4). 034. Under fixed positive known probabilities, bounded length and fresh bits, total affinity ≥(1−Ch^(2n))^N by conditioning even for adaptive choices. h=N^(−1/(2n)) times small constant keeps TV below one. Boundary A=0 converts to √h. Upper follows nearest feasible fit and 025. Tags condition on q_b² event.  
**Artifacts:** REVIEW.tsv:L55, notes:L55, FOUR/RESULTS_INDEX.md:L202–206 hidden.md FOUR-034.  
**Priority:** highest

**R-TWO-056 | Executed Lean inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-035 (checked) Executed Lean inverse FOUR-008 upper implication formalized. For positive q, Bézout witness for b,2c,q, equal centered read19 of periodic binary inputs implies constant difference. Native-decide scope and assumptions in LEAN_INDEX.md. 035. Cyclic19.lean L338–375. Reduce zv mod q to r≥0, then z−r(2c)−zub divisible by q. This gives reachable for periodic differences and recovery19 gives constant. Both constants indeed indistinguishable. cyclic.log includes two native decisions.  
**Artifacts:** REVIEW.tsv:L56, notes:L56, FOUR/RESULTS_INDEX.md:L208–212 ring.md FOUR-035, Cyclic19.lean, cyclic.log, Pilot19.lean, Lean19.log, trace.cpp and trace.log. Earlier failures FOUR-039.  
**Priority:** highest

**R-TWO-057 | Unequal private overlaps**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-036 (checked) Unequal private overlaps FOUR-030–032 and DRX-000123 ONE variable-overlap question. At fixed site product P the minimum over allocations and protected inputs is √P+(1−√P)²/c for c≥2. Complement averaging and the remaining singleton simplex bound. 036. Complement averaging pairs products u,P/u at cost ≥√P. For star simplex unequal interior products give determinant C²(4a−(x_i+x_j)²)<0. Three-interior anchor bound follows from 3−4y>0 and 2y³(1−y)≥0 through 1/√2. Requires c≥4 for simplex comparison, c=2 handled by pair.  
**Artifacts:** REVIEW.tsv:L57, notes:L57, FOUR/RESULTS_INDEX.md:L214–218 drift.md FOUR-036.  
**Priority:** high

**R-TWO-058 | Four marked positions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-037 (context) Four marked positions FOUR-005,008. First surviving denominators 26 on odd and 32 on 4|q layouts after periods through 18. Two and six respective representatives. The six M32 tuples also clear through period 25. The first two clear 26, four deferred. Universal sufficiency open. 037. Finite survival through 25 for six M32 tuples cannot substitute for all periods. Four still deferred at 26.  
**Artifacts:** REVIEW.tsv:L58, notes:L58, FOUR/RESULTS_INDEX.md:L220–224 ring.md FOUR-037, screen.cpp, screen.log, even.log, long.cpp, mitm.inc, odd4.log, k4.log, fourth.cpp, fourth.sh, fourth_*.log.  
**Priority:** medium

**R-TWO-059 | Open fixed designs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-038 (context) Open fixed designs FOUR-033 leaves (3,1) or (4,1) alongside all nontrivial types at lengths 5 and 6. Residual-only apparent collisions near transparent spectra were inconclusive. In 10000 folds per choice both determinant sets stayed positive. Global fixed count six versus seven unresolved. General blind adaptive count gap in FOUR-021 also open beyond the stated special cases. 038. auditcubic.log leaves exactly panels with (3,1) or (4,1) plus all length 5,6 types. Small residual at disappearing defect does not certify distinct exactly equal responses.  
**Artifacts:** REVIEW.tsv:L59, notes:L59, FOUR/RESULTS_INDEX.md:L226–230 hidden.md FOUR-033. folds.py, folds.log, orientscan.py, orientscan.log, tentative.py, tentative.log, pair1.npy, pair2.npy, searchpair.py, searchpair.log, interior.py, interior.log (empty), norm.py, norm_first.log, norm.log, norm1.npy, norm2.npy, boundary.py, boundary.log.  
**Priority:** high

**R-TWO-060 | Lean certificate repairs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-039 (context) Lean certificate repairs Historical trial errors and slow elaboration. Incorrect sheet labels failed edge check. Use ±1 and wrap domain lookup in a structure. Superseded by FOUR-035. No controller declaration. 039. Corrected ±1 sheets checked by edges in cyclic.log. Structure wrapper changes elaboration, not theorem. No engine declaration.  
**Artifacts:** REVIEW.tsv:L60, notes:L60, FOUR/RESULTS_INDEX.md:L232–236 LEAN_INDEX.md trial list and cyclic1.log, pilot19.log, pilot19_final.log, trace.py, assemble.py, boxdom.py.  
**Priority:** medium

**R-TWO-061 | Incomplete congruence routes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-040 (context) Incomplete congruence routes FOUR-008 precursor pair projection and Z3 torus checks (periods 19–90, no collision) replaced by local proof. Four-site box tests reached node caps, homogeneous patches allowed local configurations and did not imply cyclic extension. Restriction to a small index range risked excluding legitimate configurations. Only FOUR-037 finite period screen used for four-site counts. 040. Feasible patches need not tile a cycle. Preserve node caps and restricted index failure separately from the finite denominator screen.  
**Artifacts:** REVIEW.tsv:L61, notes:L61, FOUR/RESULTS_INDEX.md:L238–242 seed.py, seed.log, k3.log, torus.cpp, torus.log, box.cpp and box_*.log, tight.cpp, tight.log, tight2.log, model.cpp, homogeneous.cpp, homogeneous{3,4,5,6,7}.log, imply.cpp, imply.py, imply.log.  
**Priority:** low
