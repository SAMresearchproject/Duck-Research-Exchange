**FOUR-001 | Binary price of grouped distances**  
**Status:** Unconditional  
**Summary & key equation(s):** 120 original observation design. For m groups of r, rational distances 0≤d≤D, fractional binary length equals maximum of representative and full pair-count ratios. Balanced orbit interpolation attains both regimes.  
**Artifacts:** REPORT.md §FOUR-001, outbox.jsonl  
**Priority:** high

**FOUR-002 | Six sources and fifteen exact designs**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-001. SAMcalc 3.5.0 gives six to three to one classes at budgets 2,4 for length 12. Uniform middle entropy log 3. All 15 scaled designs match at threshold neighbors. Exact-distance length differs from merger price in FOUR-004.  
**Artifacts:** REPORT.md §FOUR-002, paired.py, paired.log, entropy.json, entropy.submitted.json, entropy.return FOUR_MID3 CERTIFIED_ENTROPY  
**Priority:** high

**FOUR-003 | Arbitrary regular hierarchy**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-001 to rational decreasing first-difference distances. L=max Sⱼ/floor(Nⱼ²/4) via tight block ends and flexible child recursion.  
**Artifacts:** REPORT.md §FOUR-003, outbox.jsonl  
**Priority:** highest

**FOUR-004 | Exact puncturing gain**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-003 at D=2b. Every binary view needs ≥ceil(L)−1 via parity. Integral exact attainment of L gives optimum L−1, including 11 for 120/FOUR-002. Scaling t gives tL+O(1) via indicator remainder. 60 puncture checks.  
**Artifacts:** REPORT.md §FOUR-004, paired.py, paired.log, outbox.jsonl  
**Priority:** highest

**FOUR-005 | Repeated anchor bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-003,004 irregular extension. For r leaves and an anchor use a=2 floor(r−(r−1)d/(2D))+1−r anchor copies. Two adjacent column weights attain the count bound. Ordinary subsets miss 25/3 at r=5,d=4,D=6. Disjoint zeros attain D+b for d=2b,D≥(r−1)b.  
**Artifacts:** REPORT.md §FOUR-005, anchor.py, anchor.log, outbox.jsonl  
**Priority:** high

**FOUR-006 | Rank gap closed by partial orbit**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-005. Twenty leaves and anchor at budgets 3,5 need 14. Length 13 forces rank 20 in 14 dimensions. Period-five orbit fails by divisibility, partial orbit gives 21,2,2,1 classes.  
**Artifacts:** REPORT.md §FOUR-006, anchor.py, anchor.log, gram.json, gram.submitted.json, gram.return FOUR_GRAM20 EXACT_RANK 20, outbox.jsonl  
**Priority:** highest

**FOUR-007 | Sharp capacities and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-004,006. At merger times 3,5, maximum leaf counts are 4,14,42,113 for lengths 12–15. Upper bounds via parity and pair packing. First triple-only argument at length 15 insufficient (0.8 block loss per four-set), superseded by six pair charges losing two blocks. Last capacity requires an empty zero set after parity extension and anchor normalization.  
**Artifacts:** REPORT.md §FOUR-007, outbox.jsonl, attainment FOUR-008  
**Priority:** highest

**FOUR-008 | Translation construction and descendants**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-007 attained by seven six-set orbits covering the nonzero-XOR four-sets once, plus empty set. 696 point, pair and triple descendants. 697 SAMcalc designs at four budgets each. Earlier 42-block solution by direct triple cover, 14-block cyclic alternative using differences 1 through 6 from {0,1,4,6} mod 14 (antipodal difference absent, intersection graph complete minus matching).  
**Artifacts:** REPORT.md §FOUR-008, caps.py, caps.log, lift.py, lift.log, outbox.jsonl  
**Priority:** highest

**FOUR-009 | Seven records recover 114 identities**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-008. Any double puncture at budget two gives class sizes 1,56,57 determined by anchor and omitted XOR. Seven star records centered at 0 with endpoints 1,2,3,4,5,6,8 recover all 114, six insufficient. Fifteen restore normalized rows by weight. Initial joint tuple TypeError corrected with label records.  
**Artifacts:** REPORT.md §FOUR-009, erase.py, erase.log, outbox.jsonl  
**Priority:** highest

**FOUR-010 | Exact star criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-009. Among 12870 eight-point sets, 840 zero-sum nonhyperplanes and 1920 transversals of their own nonzero XOR work. Weight 6,8,10 difference supports number 448,30,336. Four character profiles separate success and failure.  
**Artifacts:** REPORT.md §FOUR-010, probes.py, probes.log, outbox.jsonl  
**Priority:** highest

**FOUR-011 | Robust records of records**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-009,010. Additional b=0,1,2 whole-label substitutions cost 7,11,14 queries even adaptively. Nested distances 1,3,5. Fourteen labels recover all 114 at radius two. Omit endpoint 1 at radii 3–5 gives 113+1, so iterating does not reproduce the original split.  
**Artifacts:** REPORT.md §FOUR-011, outer.py, outer.log, outbox.jsonl  
**Priority:** highest

**FOUR-012 | Fixed star price for all fault budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-011. d=6k+r=2b+1 gives 15k+(6,11,14) for r=(1,3,5), except b=0 needs 7. Signed residual inequalities and finite enumeration of 3003,5005,3003,27132 cases. 105 six-point hitting sets. SAMcalc checks b=0…9.  
**Artifacts:** REPORT.md §FOUR-012, outer.py, outer.log, residue.py, residue.log, outbox.jsonl  
**Priority:** highest

**FOUR-013 | Adaptive price beyond two**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-011,012. Centered question resolved by FOUR-014. Arbitrary pairs resolved at three by FOUR-015, b=4 by FOUR-016, asymptotic FOUR-017–018. Exact unrestricted additive optimum from b=5 remains open.  
**Artifacts:** REPORT.md §FOUR-012  
**Priority:** high

**FOUR-014 | Exact adaptive centered price**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves centered 120/FOUR-013. For b≥2 cost 5b+4 by five singleton leaves, discrepancy packing and sum of residuals plus one per leaf. b=4 finite finish on 32400 histories. 13 and 14 star openings fail total 18 at b=3.  
**Artifacts:** REPORT.md §FOUR-014 and Finite evidence, adapt.py, adapt.log, depth.py, depth.log, outbox.jsonl  
**Priority:** highest

**FOUR-015 | Moving centers at three faults**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-013 unrestricted b=3 optimum 17. Fourteen star readings followed by parity splits on disjoint discrepancies. 16031 histories. Fifteen-star opening fails unrestricted b=4 total 20 at 7, successor FOUR-016 solves b=4.  
**Artifacts:** REPORT.md §FOUR-015, adapt.py, adapt.log, depth.py, depth.log, outbox.jsonl  
**Priority:** highest

**FOUR-016 | Four faults exactly twenty**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-015. Fourteen star opening succeeds with six adaptive arbitrary pairs across all 16369 consistent histories. Fifteen fails via 17>16 demand. Shorter opening exploratory batch interrupted after first result.  
**Artifacts:** REPORT.md §FOUR-016, depth.py, runs.log, run.sh  
**Priority:** highest

**FOUR-017 | Adaptive slope three**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-009,010,014. Centered, arbitrary fixed and arbitrary adaptive leading slopes 5,4,3. Fixed lower 4b+2 from 448 cuts, each probe hits 224. Distance census 5488 at 60, 840 at 64. Balanced query for every distribution with atoms ≤1/3 via majority triangles and center radii. Triple exponential weights give 3b+O(√b). Exact additive gap for b≥5 open.  
**Artifacts:** REPORT.md §FOUR-017, split.py, split.log, outbox.jsonl  
**Priority:** highest

**FOUR-018 | Bounded adaptive excess**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes growing remainder in 120/FOUR-017. For all pair parities on 3–113 projective binary words of length 16 at minimum distance ≥6, 3b+2≤adaptive cost≤3b+3824. Triple weights q=299/300, single balanced pair, inconsistent triangle or all pairs. Exact chord tests at 123 cases, seven earlier denominators fail sufficient bound. Duck confirms 234136 q^3703<1. Initial evaluation reference rejected, corrected.  
**Artifacts:** REPORT.md §FOUR-018, block.py, block.log, additive.json, additive.submitted.json, additive.return FOUR_TRIPLE_CEIL EXACT_LOG_EXPRESSION, eval.json, eval.submitted.json FOUR_TRIPLE_SIGN REJECTED KeyError('result'), eval2.json, eval2.submitted.json, eval2.admission, eval2.return FOUR_TRIPLE_SIGN2 CERTIFIED_LOG_EVALUATION NEGATIVE, outbox.jsonl  
**Priority:** highest

**FOUR-019 | Universal adaptive price of a binary table**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-014,017,018. Fixed separating deterministic binary table, unit-cost repeatable queries, identity target. W=max Σwᵢ on [0,1] with smaller side mass ≤1 at each test. W(b+1)−1≤C(b)≤W(b+1)−1+O_table(1) for n≥3. Rational minimax blocks and capped vertex weights.  
**Artifacts:** REPORT.md §FOUR-019, universal.md, outbox.jsonl  
**Priority:** highest

**FOUR-020 | Half-integral price and 19 policies**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-019. Pair membership W=max(3,n/2), n≥4. Singleton W=n. 19 SAMcalc optimal policies verified on five tables.  
**Artifacts:** REPORT.md §FOUR-020, universal.md, fractional.py, fractional.log, policy_{n}_{r}_{b}.pkl.gz per row and budget  
**Priority:** high

**FOUR-021 | Exact pair membership conjecture**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-020. Finite pair rows match ceil(W(b+1)). Resolved for general n≥5 and all residuals in FOUR-022.  
**Artifacts:** REPORT.md §FOUR-020, fractional.log  
**Priority:** high

**FOUR-022 | Pair-membership residual price**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves 120/FOUR-021. Two or more live identities, n≥3. Exact max(ceil(S/2),T−1,3R for ≥5 leaders), S total lives, T top three sum, R maximum. Ask two leaders when ≥4 live. 396 optimal residual policies verified, 36 large ties.  
**Artifacts:** REPORT.md §FOUR-022, lives.md, residual.py, residual.log, residual.pkl.gz, outbox.jsonl  
**Priority:** highest

**FOUR-023 | Uniform residual observation law**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-019 to any integer life vector with at least two live rows. H=max feasible x·r. H−1≤cost≤H+K_table. Smooth H using large bounded positive integer offsets and use finite minimax blocks on nearby vertices.  
**Artifacts:** REPORT.md §FOUR-023, lives.md, outbox.jsonl  
**Priority:** highest

**FOUR-024 | Two-way policy scaling**  
**Status:** Unconditional  
**Summary & key equation(s):** Generalizes 120/FOUR-019,023 to leading-price existence and bounded excess for arbitrary separated properties, finite alphabets and positive costs. Along any integer profile tC(r)−(t−1)B≤C(tr)≤tC(r)+(t−1)A with A=Σc(a−1), B=Σc. Φ=lim C(tr)/t, Φ−A≤C≤Φ+B. Replaces 018 estimate by 3b+123.  
**Artifacts:** REPORT.md §FOUR-024, scaling.md, outbox.jsonl  
**Priority:** highest

**FOUR-025 | Weighted and ternary checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-024. 32 exact cost comparisons on four tables, two profiles, t=1…4. One-sensor two-source example attains upper scaling inequality.  
**Artifacts:** REPORT.md §FOUR-025, scaling.md, scale.py, scale.log, scale.pkl.gz  
**Priority:** high

**FOUR-026 | Three-site residual solution**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-045 related fresh singleton model. Unequal prices and arbitrary lives. P=ax+b(y+z−1), h=c−b, d=b−a. Exact price P−max(F,U−h(z−1)) via capped one-dimensional savings minimum in trio.md. 61440 independent checks and 4375 SAMcalc optimal policies.  
**Artifacts:** REPORT.md §FOUR-026, trio.md, exact3.py, exact3.log, exact3.pkl.gz, recur.py, outbox.jsonl  
**Priority:** highest

**FOUR-027 | Interior breakpoint and corrected routes**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Prior candidate lower bound misses 7 versus 6, persistence misses savings 1 versus 0, endpoint variant predicts 44 versus exact 45 at (5,8,12),(3,4,1). Corrected by 120/FOUR-026. No native control declared.  
**Artifacts:** REPORT.md §FOUR-027, trio.md, trio.py, trio.log, debt.py, debt.log, break.log, outbox.jsonl  
**Priority:** high

**FOUR-028 | Sharp price of pooling lives**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-026 and 024. Leading three-singleton price Φ=P−max(F,G) nonconvex exactly for a<b and c<a+b. Supremum of Φ(r+s)/(Φ(r)+Φ(s)) then 1+1/[b/(f+h)+b/j+h/g]≤5/4. Sharp at (1,2,2).  
**Artifacts:** REPORT.md §FOUR-028, mixing.md, mixing.py, mixing.log, outbox.jsonl  
**Priority:** highest

**FOUR-029 | Convex envelope and finite checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-028. Best convex lower price P−F−min(g(x−F/a),jy) on strictly positive profiles by two-piece allocation. 95 exact boundary limits and 16 finite SAMcalc policies.  
**Artifacts:** REPORT.md §FOUR-029, mixing.md, mixing.py, mixing.log, mixing.pkl.gz  
**Priority:** high

**FOUR-030 | Universal order of residual histories**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-023,024. For positive lives universal adaptive dominance across all priced separating identity tables iff all pair sums ordered. Correct the first k disagreements toward the one increased source. 486 SAMcalc policies, 6561 comparisons.  
**Artifacts:** REPORT.md §FOUR-030, order.md, shift.py, shift.log, shift.pkl.gz, outbox.jsonl  
**Priority:** highest

**FOUR-031 | Repair prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-030. Cheapest fixed multiset guaranteeing entry into the pair-sum reuse region is a pair multicover with demands (sᵢ+sⱼ−rᵢ−rⱼ)₊.  
**Artifacts:** REPORT.md §FOUR-031, order.md, outbox.jsonl  
**Priority:** high

**FOUR-032 | Rotation across repeated negative replies**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-030 and 120/ONE-049,054,055. Under smaller-state induction, one-life i with strict negative branch admits a costliest-first rotation via m−1 shifts and relabeling. Nonstrict negative branch resolved in FOUR-033.  
**Artifacts:** REPORT.md §FOUR-032, outbox.jsonl, ../ONE/REPORT.md §§ONE-049,054,055  
**Priority:** high

**FOUR-033 | Costliest first or omitted**  
**Status:** Unconditional  
**Summary & key equation(s):** Completes 120/FOUR-032, ONE-054 using ONE-049. The long sites x>t have sum price below the penultimate price. A two-site contest followed by their star costs at least the disputed term.  
**Artifacts:** REPORT.md §FOUR-033, jumps.md, ../ONE/REPORT.md §ONE-049, outbox.jsonl  
**Priority:** highest

**FOUR-034 | Integer interval price engine**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-033. H(t)=min(A(t),max(D(t),H(t+1))) reduced to comparisons of endpoint lines. Segment count bounded for fixed n independently of life sizes.  
**Artifacts:** REPORT.md §FOUR-034, jumps.md, jump.py, outbox.jsonl  
**Priority:** highest

**FOUR-035 | Jump controls and scale**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-034. Right endpoint tie error 6 vs 5, premature U truncation 4 vs 5, corrected. 9673 SAMcalc plans and 691 independent comparisons matched. 10,30,60-site examples through 10^100 lives yielded 9,25,53 segments.  
**Artifacts:** REPORT.md §FOUR-035, jump_initial.py, jump_tie.py, jump.py, jumpcheck.py, jump.log, jump.pkl.gz, jumpstress.py, jumpstress.log, huge.py, huge.log  
**Priority:** high

**FOUR-036 | Eventual residual periodicity**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-034,024. For fixed rational singleton prices, integer lives r, C(kr) eventually kΦ(r) plus a periodic term with rational slope Φ.  
**Artifacts:** REPORT.md §FOUR-036, jump.py  
**Priority:** high

**FOUR-037 | Transient alternating increments**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-036. 2400 trials constant increments over 200–203. Price steps 121,122 alternating then 123 for (5,8,10,19) at scaled (8,5,4,1). Transient behavior resolved by FOUR-039.  
**Artifacts:** REPORT.md §FOUR-037, periods.py, periods.log, transient.py, transient.log, outbox.jsonl  
**Priority:** high

**FOUR-038 | Discrete rise lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-034 and 120/ONE-059…062. For integer prices total C, minimum lives ≥D+C+n, 1≤Q<C, simultaneous depletion gives Q+V(1)≤max(V(0),M_Q−D). Prefix induction with L=p+1 lookahead.  
**Artifacts:** REPORT.md §FOUR-038, late.md, late.py, late.log, ../ONE/envelope.md, outbox.jsonl  
**Priority:** highest

**FOUR-039 | Eventual exact affine law**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-038 resolves 037 and strengthens 036. Only zero, terminal baseline and Q+C+n steps before each depletion needed. Thus integer rays of weighted singleton prices have eventual constant correction. 18554 step checks and 960 table comparisons. Endpoint-only shortcut gives 107 instead of 112 confirmed by SAMcalc.  
**Artifacts:** REPORT.md §FOUR-039, late.md, late.py, late.log, endpoint.py, endpoint.log, endpoint_check.py, endpoint_check.log, outbox.jsonl  
**Priority:** highest

**FOUR-040 | Full identity for the cost of the anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/THREE-035. Unit probes name a member of the covered set, otherwise reply zero. Uniform lives R. Exact adaptive τ(R)+R−1 and fixed τ(2R−1) for integer multicover τ.  
**Artifacts:** REPORT.md §FOUR-040, names.md, ../THREE/REPORT.md §THREE-035, outbox.jsonl  
**Priority:** highest

**FOUR-041 | All positive integer periods**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-040. d disjoint groups with d+1 points, questions missing one. Excess d ceil(R/d)−R over (d+2)R−1 has minimal period d.  
**Artifacts:** REPORT.md §FOUR-041, names.md, names.py, names.log  
**Priority:** high

**FOUR-042 | Four-answer chains**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-040. Chain multicover Tₘ=sum first m terms of u₀=R,uⱼ₊₁=R−floor(uⱼ/2). Denominator and least correction period 2^(m−1).  
**Artifacts:** REPORT.md §FOUR-042, names.md, names.py, names.log, outbox.jsonl  
**Priority:** highest

**FOUR-043 | Exponential period with integer slope**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-042. Three chains m,m,m−1, 6m−4 sources. C=(2m+1)R−1+Eₘ, Eₘ=sum parities through u_{m−2}. Adaptive and fixed periods 2^(m−1),2^(m−2), binomial counts.  
**Artifacts:** REPORT.md §FOUR-043, names.md, combo.py, combo.log, bill.py, bill.log  
**Priority:** highest

**FOUR-044 | Negabinary reconstruction from prices**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-043. R ≡ 3 Σ eⱼ(−2)^j mod 2^(m−1). All nested correction columns necessary for reconstruction.  
**Artifacts:** REPORT.md §FOUR-044, names.md, bill.py, bill.log, outbox.jsonl  
**Priority:** highest

**FOUR-045 | Period evidence and search limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-040…044. 17 adaptive plus 10 combined SAMcalc plans verified. Arithmetic through m=16 and minimal sets at m=8. Fixed and adaptive m=3,R=3 hit 80000-state cap. Resolved by FOUR-046.  
**Artifacts:** REPORT.md §FOUR-045, names.py, names.log, names.pkl.gz, combo.py, combo.log, combo.pkl.gz, bill.py, bill.log  
**Priority:** high

**FOUR-046 | Compile and verify the cover**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-045. 189 reachable states resolve limited case at adaptive cost 21 and fixed 32. At m=4,5 prices 27,42 and 33,53. All six SAMcalc checks True.  
**Artifacts:** REPORT.md §FOUR-046, compiler.md, compile_names.py, compiled.log, compiled.pkl.gz  
**Priority:** highest

**FOUR-047 | Sharp binary guard compilation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-040 and 120/THREE-035. Hypergraph rank d plus h≥d−1 singleton guards and anchor. Exact binary identity cost τ(R)+(h+1)R−1 via d min(R,u)≤u+(d−1)R. Full core plus singleton example costs max(d+1,h+2)R−1, correcting initial d guard choice.  
**Artifacts:** REPORT.md §FOUR-047, binary.md, outbox.jsonl, binary.py, binary.log  
**Priority:** highest

**FOUR-048 | Periodic adaptive versus affine fixed**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047,043. Three copies per point with two private tags and eight guards yield τ(R)+9R−1 adaptive and (2N+8)(2R−1) fixed. Binary adaptive correction period 2^(m−1).  
**Artifacts:** REPORT.md §FOUR-048, binary.md, dual.py, dual.log, outbox.jsonl  
**Priority:** highest

**FOUR-049 | Affine adaptive versus periodic fixed**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-043. t-bit addresses with blank and incidence rows. Adaptive (t+2)R−1 and fixed t(2R−1)+τ(2R−1). Binary fixed period 2^(m−2).  
**Artifacts:** REPORT.md §FOUR-049, binary.md, dual.py, dual.log, outbox.jsonl  
**Priority:** highest

**FOUR-050 | Binary strategy verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047…049. Nine chain policies plus three direct searches, 36 guard tests and 20 dual-table verifications. m=8,R=3 price pairs 75/470 and 23/114.  
**Artifacts:** REPORT.md §FOUR-050, binary.md, coverlib.py, binary.py, binary.log, binary.pkl.gz, dual.py, dual.log, dual.pkl.gz  
**Priority:** high

**FOUR-051 | Any specified period with logarithmic size**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047,041, THREE-035. For any d≥2, k=ceil log₂d, ≤6k+6 rows and ≤4k+3 columns. Complementary constraints force τ=2R+1[d∤R], hence adaptive binary cost (h+3)R−1+1[d∤R]. Replaces preliminary one-sided addition-chain idea via symmetric equations.  
**Artifacts:** REPORT.md §FOUR-051, divisor.md, divisor.py, outbox.jsonl  
**Priority:** highest

**FOUR-052 | Billion-period certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-051. 10 verified SAMcalc policies, 8255 short cover checks. d=1000000007 uses 186 rows and 123 sensors, R=2 has cost 128. Exact compressed counts through 10^100 d+1.  
**Artifacts:** REPORT.md §FOUR-052, divisor.md, divisor.py, divisor.log, divisor.pkl.gz, large.py, large.log, coverlib.py  
**Priority:** high

**FOUR-053 | Exact characterization of multicover corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047,051. Integer δ above integer fractional slope is realizable iff nonnegative subadditive, zero at 0 and some d>0. Finite product of all j-subset rows with Aj+δ(j) columns per group. Every assignment in {1,2} on nonzero residues works.  
**Artifacts:** REPORT.md §FOUR-053, patterns.md, patterns.py, outbox.jsonl  
**Priority:** highest

**FOUR-054 | Full policy tests for prescribed corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-053. Six verified binary policies including 1062053 reachable states at 540 identities, R=3. RecursionError on first pass resolved at depth setting 5000. 510 finite residue patterns checked for four cycles.  
**Artifacts:** REPORT.md §FOUR-054, patterns.md, patterns.py, patterns.log, patterns.pkl.gz, coverlib.py  
**Priority:** high

**FOUR-055 | Odd-demand correction characterization**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-049,053. Exactly the nonnegative rational-valued f with f(D)+cD integral for some rational c, ternary subadditivity and f(D+d)≤f(D) for some even positive d occur above the fractional fixed slope. Full-demand version extends 053 by congruence.  
**Artifacts:** REPORT.md §FOUR-055, joint.md  
**Priority:** highest

**FOUR-056 | Independently prescribe the two strategies**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047–049,053,055. A single binary table realizes any admitted multicover correction g and fixed correction f as aR−1+g(R), βD+f(D), with output slopes.  
**Artifacts:** REPORT.md §FOUR-056, joint.md, peer post in outbox.jsonl  
**Priority:** highest

**FOUR-057 | Six phases of a shared table**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-056. 22 identities and 20 sensors realize ceil(21R/2)−1 and ceil(43D/3). All twelve SAMcalc 3.5.0 verifications True at R=1..6.  
**Artifacts:** REPORT.md §FOUR-057, jointcheck.md, joint.py, coverlib.py, joint.log, joint.pkl.gz  
**Priority:** high

**FOUR-058 | Polynomial realization of arbitrary corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-053,055. A=B/k>2M, B even, with M maximum correction and Aj+δ(j) integral. Single swaps around B cyclic base rows force a disjoint tight pair under any putative underbid. Replaces the Cartesian construction with polynomially many rows.  
**Artifacts:** REPORT.md §FOUR-058, sparse.md, outbox.jsonl  
**Priority:** highest

**FOUR-059 | Cyclic comparison compression**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-058. At most B+(B/2)Σ(2j+kδ(j)) rows suffice through directed comparisons and charging missing incidences. Alternative all swaps variant only needs A≥max(2,1+M) with arbitrary B.  
**Artifacts:** REPORT.md §FOUR-059, sparse.md  
**Priority:** highest

**FOUR-060 | From 516 digits to 5345 rows**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-059. Exact sizes for p=9,31 and two rational slopes. Six exhaustive exclusions and four verified guarded policies. Frozen set run left no measurements, replaced by integer masks.  
**Artifacts:** REPORT.md §FOUR-060, sparsecheck.md, sparse.py, sparse.log, sparsecheck.py, sparsecheck.log, sparsecheck.pkl.gz  
**Priority:** high

**FOUR-061 | Binary generator layers**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-051,058. For integer corrections paired layers with exact weight recurrences realize period p one-or-two patterns in O(p log p) rows and sensors. Improved by FOUR-062.  
**Artifacts:** REPORT.md §FOUR-061, layers.md, outbox.jsonl  
**Priority:** high

**FOUR-062 | Shared binary recurrences**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-061. Using K=ceil(log₂ max J) common entries for all generator weights reduces the period p size to O(p) rows and sensors.  
**Artifacts:** REPORT.md §FOUR-062, layers.md  
**Priority:** highest

**FOUR-063 | Optimal binary storage by compatibility**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-062,047. Four tightness layers and two extras realize τ(R)=4R+δ(R) for any prescribed one-or-two nonzero residues and zero at multiples of p. O(√p) rows and columns. Worst-case Ω(p) binary entries by counting.  
**Artifacts:** REPORT.md §FOUR-063, square.md, square.py  
**Priority:** highest

**FOUR-064 | Joint optimal order**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-056,063. Independent p−1 adaptive bits and q fixed bits at p,q≥2 in Θ(p+q) worst-case binary entries with O(√p+√q) dimensions.  
**Artifacts:** REPORT.md §FOUR-064, square.md, outbox.jsonl  
**Priority:** highest

**FOUR-065 | Compatibility tests**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-063. 8192 exact cover witnesses, three SAMcalc 3.5.0 full verified policies, 1009-phase example with 420 core rows and 306 sensors.  
**Artifacts:** REPORT.md §FOUR-065, squarecheck.md, square.py, square.log, square.pkl.gz  
**Priority:** high

**FOUR-066 | Three levels still take linear storage**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-063. For subadditive periodic δ with δ(0)=0 and other charges 1..3, τ(R)=6R+δ(R) in O(√p) rows and columns via matching at most two pairs.  
**Artifacts:** hall.md and REPORT.md §FOUR-066  
**Priority:** high

**FOUR-067 | Individual comparisons fail at four levels**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000120 FOUR-066. p=100 first attempt violates its own inequality. Corrected p=400 charge-one residues {2,3,26,66}, R=91, eight layers admit 731 instead of 732. Repair in FOUR-068. Mathematical counterexample with no native control request.  
**Artifacts:** hall.md and REPORT.md §FOUR-067, hallfix.md  
**Priority:** high

**FOUR-068 | Color refinement for bounded charges**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-062,066,067. For fixed M≥2 and subadditive positive nonzero-residue charges ≤M, τ(R)=2MR+δ(R) with O_M(√p log(2p)) rows and columns. Injective coloring on active digits suffices.  
**Artifacts:** hall.md and REPORT.md §FOUR-068, hallfix.md  
**Priority:** high

**FOUR-069 | Removing the logarithm**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000120 FOUR-068. Can O_M(√p) dimensions suffice at every fixed M≥4?  
**Artifacts:** hall.md and REPORT.md end of §FOUR-068  
**Priority:** medium

**FOUR-070 | Universal palette obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-068,069. At M=4, p=m², universal palettes must have T>m/20 or product ≥m/100, requiring Ω(m log m) explicit B columns. Strengthened in FOUR-072.  
**Artifacts:** REPORT.md §FOUR-070, colorbound.md  
**Priority:** high

**FOUR-071 | Sharp charge ratio for individual neighbor tests**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-066,067. Positive charges l..M with M≤3l suffice for O_M(√p) dimensions by individual comparisons. At M=3l+1 the capped scaled counterexample fails.  
**Artifacts:** REPORT.md §FOUR-071, colorbound.md  
**Priority:** high

**FOUR-072 | One pattern forces the logarithm for rectangular palettes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-070. Sidon low labels force Ω(√p log p) full rectangular B columns for some p=m² patterns even with adaptive palette choice. See FOUR-073 for alternate representation.  
**Artifacts:** REPORT.md §FOUR-072, colorbound.md, outbox.jsonl  
**Priority:** high

**FOUR-073 | Isolating the cheap indecomposable residues**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-066,071,072. For positive subadditive periodic charges bounded by M, use O_M(√p+|I|) dimensions with I the nonsplitting positive residues below M/3 in charge. FOUR-072 family now has O(√p) dimensions.  
**Artifacts:** REPORT.md §FOUR-073, colorbound.md  
**Priority:** high

**FOUR-074 | Fork-sum price law**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-067. For eight-layer individual comparisons the exact saving from 8R+δ(R) is one when δ(R)=4 and R∈U+V+pℕ, zero otherwise.  
**Artifacts:** REPORT.md §FOUR-074, fork.md  
**Priority:** high

**FOUR-075 | First square-radix transient**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-074. First square-radix failure p=14, S={3,6,8,11}, R=21 costs 171 vs 172. At R=7 no saving. Radix controls for p=14 and 400.  
**Artifacts:** REPORT.md §FOUR-075, fork.md, forkcheck.py, forkcheck.log  
**Priority:** high

**FOUR-076 | Simultaneous radix obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-074. For large p every predetermined list of ≤p^(1/9) radices within factor two of √p fails on one common pattern by independent fork choices. Any fixed exponent below 1/8 works.  
**Artifacts:** REPORT.md §FOUR-076, fork.md  
**Priority:** high

**FOUR-077 | Every balanced radix fails on one dense pattern**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-074,076. For all sufficiently large p one linear-size charge-one set defeats the uncolored eight-layer digit method simultaneously at all 1000≤m≤p/(log p)^4. Geometric intervals and separated centers prevent the fork weights from being three-term sums.  
**Artifacts:** REPORT.md §FOUR-077, bands.md, outbox.jsonl  
**Priority:** highest

**FOUR-078 | Arithmetic progression compilation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-053,062,077. If exact sums of J constant-price progressions of maximum size P₀ generate the bounded correction, prices and correction ≤M, realize 2MR+δ(R) in O_M(J log(2P₀)) rows and sensors. FOUR-077 takes O(log² p).  
**Artifacts:** REPORT.md §FOUR-078, bands.md  
**Priority:** highest

**FOUR-079 | Share bits across progression purchases**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-078. Split each interval into two possibly overlapping binary-length blocks. Share optional bits across all eligible bases of each step. O_M(J+(D+1)log(2P₀)) dimensions with D distinct nonsingleton steps. FOUR-077 now O(log p).  
**Artifacts:** REPORT.md §FOUR-079, bands.md  
**Priority:** highest

**FOUR-080 | Exact onset and maximal delay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-078,079. Free p, positive charges at sizes 1..p−1, fallback M per residue. Lexicographic minimum size Tᵣ at optimal modular cost gives onset max(0,1+max Tᵣ−p). Worst max Tᵣ=max(1,min(p−1,M−1))(p−1).  
**Artifacts:** REPORT.md §FOUR-080, onset.md, outbox.jsonl  
**Priority:** highest

**FOUR-081 | Wrapped versus ordinary progressions**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-075,079,080. Ordinary p=14 menu first missed cyclic target, onset 14. Four additional generators restore it. Threshold sharing, 300 exact cover checks and six True SAMcalc 3.5.0 verified policies including mixed step-three menu.  
**Artifacts:** REPORT.md §FOUR-081, onset.md, progression.py, progression-first.log, progression.log, progression.pkl.gz  
**Priority:** high

**FOUR-082 | Sharp transient profile**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-080. Sorted exceptional counts q_(i)≤max(0,min(i,M−1)−1). For M≥p total ≤(p−1)(p−2)/2 with equality forcing all optimal sizes to be prefixes of repeated p−1.  
**Artifacts:** REPORT.md §FOUR-082, onset.md  
**Priority:** high

**FOUR-083 | Hidden residue in the fixed bill**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-049,079. q+1 equal dimension tables O(log q), common affine adaptive price, fixed (t+4)D+1 plus an optional indicator b≡j mod q.  
**Artifacts:** REPORT.md §FOUR-083, oracle.md  
**Priority:** highest

**FOUR-084 | Exact randomized identification and decision**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-083. q exact price queries. Error ε<1/2 needs ceil(q(1−2ε)/(1−ε)) for affineness, ceil((1−ε)(q+1)−1) for identification.  
**Artifacts:** REPORT.md §FOUR-084, oracle.md, outbox.jsonl  
**Priority:** high

**FOUR-085 | One exceptional quote ever**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-083,084. Adding size 2q+2j+1 at charge one removes every exception except b=j. Same bounds even given common infinite tail.  
**Artifacts:** REPORT.md §FOUR-085, oracle.md  
**Priority:** highest

**FOUR-086 | Finite horizon for fixed prices**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-055. At n≥2, r=binom(n,2), H=r^ceil(r/2), L=(2^n+1)H. For some d≤H, F(D+d)=F(D)+αd for D≥(d−1)L via integral cone decomposition.  
**Artifacts:** REPORT.md §FOUR-086, oracle.md  
**Priority:** highest

**FOUR-087 | Doubly exponential price learning**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-084–086. Worst-case quote count to decide fixed affineness or learn the fixed bill with fixed truthful price ≤S is 2^(2^Θ(S)), even with adaptive quotes and any fixed error below 1/2.  
**Artifacts:** REPORT.md §FOUR-087, oracle.md, outbox.jsonl  
**Priority:** highest

**FOUR-088 | Isolated quote tests**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-085. 40 SAMcalc 3.5.0 fixed verifications at q=4, plus 48 direct compressed attainment checks at q=65536,2^64.  
**Artifacts:** REPORT.md §FOUR-088, oracle.md, oraclecheck.py, progression.py, oraclecheck.pkl.gz, oraclecheck.log  
**Priority:** high

**FOUR-089 | Improved determinant and support bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-086. Binary differences modulo two give Cramer cancellation by 2^max(0,s−n). Minimum support k has 2^k≤(k+1)^(r+1). Use B and L=KB from horizon.md in the horizon law.  
**Artifacts:** REPORT.md §FOUR-089, horizon.md  
**Priority:** high

**FOUR-090 | Two-window affine test**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-087,089. First B budgets and T..T+B certify affineness, T=KB². Double log complexity between S−O(1) and 2S+log₂ S+O(1).  
**Artifacts:** REPORT.md §FOUR-090, horizon.md  
**Priority:** highest

**FOUR-091 | Finding the first permanent budget**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-085,090. At most 2B+1+B ceil(log₂(T+1)) quotes determine least eventual difference period and first permanent budget.  
**Artifacts:** REPORT.md §FOUR-091, horizon.md, outbox.jsonl  
**Priority:** high

**FOUR-092 | Learning staircase prices**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-086,091. Supplied optimal clearing demand d gives O(d(1+r log(2+T))) quotes via monotonicity per class and support rounding. A tail period alone can fail.  
**Artifacts:** REPORT.md §FOUR-092, horizon.md  
**Priority:** high

**FOUR-093 | Sharp even-demand bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-055. For odd correction f, even v admits the full congruent interval from max forward difference to minimum pair split. All lower bounds together, all upper bounds on a finite prefix. Fixed erasure bill F(2b+e+1), adaptive A(b)+e for nonconstant targets.  
**Artifacts:** REPORT.md §FOUR-093, even.md  
**Priority:** highest

**FOUR-094 | Classification of hidden clearing demands**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-093. Possible zero sets are additive monoids containing a positive member, with prescribed odd zeros and even shifts of maximal forward difference zero.  
**Artifacts:** REPORT.md §FOUR-094, even.md, outbox.jsonl  
**Priority:** high

**FOUR-095 | An invisible record readable by erasure**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-049,062,093. q bits invisible in both ordinary bills and exactly q quotes to learn by one erasure. O(log q) identities, O(q) sensors, improved by FOUR-097.  
**Artifacts:** REPORT.md §FOUR-095, even.md  
**Priority:** highest

**FOUR-096 | Hidden entropy bound**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-095. At truthful fixed bound S, largest hidden log₂ family size is 2^(2^Θ(S)) bits by bipartition counting and construction.  
**Artifacts:** REPORT.md §FOUR-096, even.md, outbox.jsonl  
**Priority:** highest

**FOUR-097 | Rectangular storage frontier**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-063,095. Equality only on low and recurrence entries gives O(m) identities and O(q/m) sensors for log q≤m≤√q, hence linear storage with logarithmically many identities.  
**Artifacts:** REPORT.md §FOUR-097, even.md, rectangle.py  
**Priority:** highest

**FOUR-098 | Opposite erasure records**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-097. 3076 tables and 28672 core checks. Records 1011/0100 with 256 identities and 57 sensors. Ten SAMcalc verified schedules, twenty full distance checks.  
**Artifacts:** REPORT.md §FOUR-098, even.md, rectangle.py, rectangle.log, rectangle.pkl.gz  
**Priority:** high

**FOUR-099 | Logarithmic sensor count at linear storage**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-062,063,095,097. Dual bit choices and mismatch comparisons encode q corrections with O(m) sensors and O(q/m) identities for log q≤m≤√q. Completes storage aspect ratios with FOUR-097.  
**Artifacts:** REPORT.md §FOUR-099, dualbits.md, outbox.jsonl  
**Priority:** highest

**FOUR-100 | Guard bound from truthful depth**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-047. For core truthful depth ≤L, L≥1, and degree d, h≥min(d−1,2L−1) suffices by majority with residual lives ≤min(u,R).  
**Artifacts:** REPORT.md §FOUR-100, compactguard.md  
**Priority:** high

**FOUR-101 | Enforcing the fixed price with duplicate sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-048,100. For m columns and τ(R)≥2R duplicate columns plus all-ones and missing-bit rows give A=τ(R)+4mR−1 and fixed (6m−1)(2R−1).  
**Artifacts:** REPORT.md §FOUR-101, compactguard.md  
**Priority:** high

**FOUR-102 | Three independent price records**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-056,093,097,099–101. q bits each in adaptive, ordinary fixed and one-erasure fixed prices simultaneously in Θ(q) entries with either dimension as small as O(log q). Exact 2q joint price queries to recover all three.  
**Artifacts:** REPORT.md §FOUR-102, compactguard.md, outbox.jsonl  
**Priority:** highest

**FOUR-103 | Sharp depth-based guard count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-047,100. h≥min(d−1,L) suffices by charging dissent only once. Depth L alone can require L. Disjoint blocks need maximum block depth.  
**Artifacts:** REPORT.md §FOUR-103, cheapguard.md  
**Priority:** highest

**FOUR-104 | Three-record guarded replay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-099–103. 14832 checks. X=10,Y=01,Z=11 recovered on tables with 234 then 117 guards. Four adaptive and four ordinary fixed verifications True, eight distance checks.  
**Artifacts:** REPORT.md §FOUR-104, cheapguard.md, threeprice.py, threeprice.log, threeprice.pkl.gz, threeprice-original.log, threeprice-original.pkl.gz  
**Priority:** high

**FOUR-105 | Forcing bits grouped by a truthful cover**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-048,103. For n≥2 rows assigned to c covering groups use P=c(ceil(log₂(n+1))+2) tags and P guards. A=τ(R)+(P+1)R−1, fixed 2P(D+e).  
**Artifacts:** REPORT.md §FOUR-105, cheapguard.md  
**Priority:** highest

**FOUR-106 | Independent records at doubly logarithmic initial cost**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-096,097,102,103,105. Simultaneous q-bit strings with O(log log q) truthful prices and O(q) entries. Adaptive bills alone can require doubly exponential queries in truthful price S even given every fixed price.  
**Artifacts:** REPORT.md §FOUR-106, cheapguard.md  
**Priority:** highest

**FOUR-107 | Unstopped score game**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-019,023, ONE-089 motivation. With T top-three sum, iterate P U=1+min max U(x−D) from T. Supremum equals lim_R(V(R·1+x)+1−3R), with exact eventual equality when finite.  
**Artifacts:** REPORT.md §FOUR-107, offset.md  
**Priority:** highest

**FOUR-108 | Computable stabilization at slope three**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-024,107. Finite iff W=3. U∞−T coordinatewise decreasing in normalized gaps yields finite sublevel bases. Truncated gap supersolution verification and matching finite horizons terminate to determine the exact intercept and onset at any fixed offset.  
**Artifacts:** REPORT.md §FOUR-108, offset.md, outbox.jsonl  
**Priority:** highest

**FOUR-109 | Finite clipped score search**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-107,108. Clip normalized scores to ±C, maximize Bellman updates over representatives at radius C+1. Stable upper array is a supersolution, and sufficiently large C attains exact limiting values at W=3.  
**Artifacts:** REPORT.md §FOUR-109, clipped.md, lattice.py  
**Priority:** highest

**FOUR-110 | Exact full-menu binary bills through twelve**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-109, ONE-089. At 3≤n≤12 all-subsets V=ceil(log₂ n)+3b by radius-one certificate and pruning. Radius one upper excess 3 for n=13..16, improved in FOUR-111. Eight SAMcalc verified controls.  
**Artifacts:** REPORT.md §FOUR-110, clipped.md, lattice.py, lattice.log, lattice.pkl.gz, latticecheck.py, latticecheck.log, latticecheck.pkl.gz  
**Priority:** high

**FOUR-111 | Radius two resolves the next four sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-110. n=13..16 stabilize in five iterations with excess two, so price ceil(log₂ n)+3b for 3≤n≤16. At n=29..32 one error forces at least nine, exceeding the formula.  
**Artifacts:** REPORT.md §FOUR-111, clipped.md, latticetwo.py, latticetwo.log, latticetwo.pkl.gz  
**Priority:** highest

**FOUR-112 | Single-representative score certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-109. Monotone defects on a clipped sorted lattice with one verified cut per state lift to a global top-three supersolution.  
**Artifacts:** REPORT.md §FOUR-112, clamp.md, clamp.cpp, clampcheck.py  
**Priority:** highest

**FOUR-113 | Exact all-subset binary price through 64**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-110–112. All b≥1 costs 3b+K with K=2,3,4,5,6,7 on successive intervals starting at 3 and ending 4,8,16,28,50,64. n=51 first split requires 259>256.  
**Artifacts:** REPORT.md §FOUR-113, clamp.md, c28.2, c50.3, c64.2, corresponding .log, verify50.log, clampcheck.log  
**Priority:** highest

**FOUR-114 | Radius and transcript controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000120 FOUR-109–113. Radius one stalls in 35 sweeps at six sizes; radius two exceeds cap at 80,100. Radius three verifies 49,50,51 with defects 4,4,5. Finite histogram controls attain 28 through b=3 and 50 through b=2. Local controls without native control task.  
**Artifacts:** REPORT.md §FOUR-114, clamp.md, latticemore.py, latticemore.log, c*.2.log, c49.3, verify49.log, c51.3, c51.3.log, verify51.log, finitevolume.py, finitevolume.log  
**Priority:** high

**FOUR-115 | Golden-ratio window**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-107, TWO-038 tilt. Full binary K=sup_b(V_n(b)−3b) lies between log_φ n−½log_φ log_φ n−O(1) and log_φ n+O(1) by tilted volume and zero-pair stack correction.  
**Artifacts:** REPORT.md §FOUR-115, golden.md  
**Priority:** high

**FOUR-116 | Binary moving-front problem**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000120 FOUR-115, TWO-038. Warmup reaches A_j≤φ^j for n≤c√K φ^K. Permanent leader controller with the two stated inequalities would sharpen K to the lower window. Resolved by FOUR-117.  
**Artifacts:** REPORT.md §FOUR-116, golden.md  
**Priority:** highest

**FOUR-117 | Sharp unrestricted binary asymptotic capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-115,116,107 and TWO-038. Capacity at 3b+K for every b is Θ(√K φ^K). No-adjacent-ones words with at most (2j−k)/3 ones allocate rivals of a leader at −k. Resolves FOUR-116.  
**Artifacts:** REPORT.md §FOUR-117, fibonacci.md, golden.md, outbox.jsonl  
**Priority:** highest

**FOUR-118 | Color the initial one**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-117. Counting an initial one twice preserves the recurrence and improves ordinary capacities to 2,4,5,8,12,19,…  
**Artifacts:** REPORT.md §FOUR-118, fibonacci.md  
**Priority:** high

**FOUR-119 | Capacity calculations and additional exact bills**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-113,117,118. 84168 inequality checks per version. Colored K=7,8 certify 65,128. Exact 7+3b at n=65, 8+3b at 90..128 for b≥2. K=256 finite ratios 0.47474 and 0.65608.  
**Artifacts:** REPORT.md §FOUR-119, fibonacci.md, fibcheck.py, fibcheck.log, fibplus.py, fibplus.log  
**Priority:** high

**FOUR-120 | Sharp binary capacity constant**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-115–119. With p=φ^(−2)/2 and C=(1−φ^(−3))√(2πp(1−p)/(1−3p)), N(K)~C√K φ^K, attaining the minimum transcript bound asymptotically. Moving heat plus integer Fibonacci reserve.  
**Artifacts:** REPORT.md §FOUR-120, sharp.md, outbox.jsonl  
**Priority:** highest

**FOUR-121 | Relative error approach**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-120. Relative error O(√(log K/K)) via logistic leader factor and tilted away-from-mean estimate.  
**Artifacts:** REPORT.md §FOUR-121, sharp.md  
**Priority:** highest

**FOUR-122 | Relative error O(log K/K)**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-120,121 with TWO notes at 6238 and 6273. Interpolating the word capacities and tilted heat permits a logarithmic threshold strip. N(K)=C√Kφ^K(1+O(log K/K)).  
**Artifacts:** REPORT.md §FOUR-122, interpolate.md, outbox.jsonl  
**Priority:** highest

**FOUR-123 | Single-budget transition**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-110,120–122. With u=max(0,pK/v−b)=O(√K), ratio N(K,b)/(C√Kφ^K)=exp(v³u²/(2Kp(1−p)))·(1+O(log K/√K)). Flat side relative O(log K/K).  
**Artifacts:** REPORT.md §FOUR-123, critical.md, outbox.jsonl  
**Priority:** highest

**FOUR-124 | Transcript efficiency on the whole approach from below**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-122,123 and TWO notes 6450,6469. For b≤pK/v with difference o(K), N(K,b) asymptotically attains the transcript bound. Use a moving logistic center and cut the heat at k>j/3.  
**Artifacts:** REPORT.md §FOUR-124, moderate.md  
**Priority:** highest

**FOUR-125 | Minimum tilt removes the window split**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-124,122 and TWO note 6484. For η=max(1/K,(pK/v−b)/K)→0 from b≤pK/v, the relative error to the exact transcript bound is O(η log(1/η)).  
**Artifacts:** REPORT.md §FOUR-125, moderate.md  
**Priority:** highest

**FOUR-126 | Constant-factor efficiency away from criticality**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-120,124. For every fixed ζ>0, N(K,b) is at least c_ζ times the transcript bound when b/(K+3b)≤p−ζ. Restrict thresholds to j≤s−1 for s questions left and change attenuation at z=1/7.  
**Artifacts:** REPORT.md §FOUR-126, global.md  
**Priority:** highest

**FOUR-127 | Universal bounded price error**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-110,122,125,126. K₀ least K with all transcript bounds at j≤b permitting n gives V_n(b)=3b+K₀+O(1) uniformly n≥3. Error ≤1 eventually for K₀→∞ and liminf b/(K₀+3b)≥p.  
**Artifacts:** REPORT.md §FOUR-127, global.md  
**Priority:** highest

**FOUR-128 | Exact leading volume at vanishing error fraction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-117,126,127. As z=b/(K+3b)→0 the ratio N(K,b)/S(K,b) tends to one. Stop with L=floor(½log₂(1/z)) questions left. Solve positive-error rows by permanent controller, fit zero-error rows into unused leaves.  
**Artifacts:** REPORT.md §FOUR-128, sparseerrors.md  
**Priority:** highest

**FOUR-129 | Sparse residual finishing lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-126,128. With L questions and n_d≤C₁2^L w^d+L³ rows at each remaining allowance 1≤d≤L/10, all solvable when Lw≤c₀(C₁) and L sufficiently large.  
**Artifacts:** REPORT.md §FOUR-129, exactsparse.md  
**Priority:** highest

**FOUR-130 | Exact through square-root error counts**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-129,128 and TWO note 6805. For all large T and 1≤b≤c√T the exact capacity equals the sphere floor or one less, determined by the prefix slack gcd recursion. A one-row slack induction improves the preliminary three-row estimate.  
**Artifacts:** REPORT.md §FOUR-130, exactsparse.md, ../TWO/poiss.py testmenu, outbox.jsonl  
**Priority:** highest

**FOUR-131 | Prefix arithmetic checks**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-130. b=1..10, T=max(30,6b)..1000, all cases pass the residue test at sphere floor or predecessor. Arithmetic checks only.  
**Artifacts:** REPORT.md §FOUR-131, exactsparse.md, residues.py, residues.log  
**Priority:** high

**FOUR-132 | Exact capacity over a linear range of errors**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-128,130. For large T and 1≤b≤2^−45 T, binary all-subsets capacity equals the sphere floor or one less by the same prefix recursion. Reserved balls, population padding and averaging replace the square-root constraint. Includes every b=o(T).  
**Artifacts:** REPORT.md §FOUR-132, checkpoint.md, exactsparse.md, outbox.jsonl  
**Priority:** highest

**FOUR-133 | Translation of protected balls**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-130,132. For large T and 1≤b≤T/4097 the binary prefix criterion is exact. Common random translation reduces padding to 3% of the class-specific deviation allowance. Strengthened by FOUR-134.  
**Artifacts:** REPORT.md §FOUR-133, translate.md  
**Priority:** high

**FOUR-134 | Finite exact binary capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-128,130,133,135. Every T≥1025b, b≥1. Capacity A−[2^T−AW<2m₁(A)] for unrestricted binary subsets. Affine rounding allowance (s−10d+10)/4 and geometric padding leave at most three maximal rows to reserve. Extends FOUR-130,132,133.  
**Artifacts:** REPORT.md §FOUR-134, explicit.md, exactsparse.md, sharpen.py, sharpen.log, outbox.jsonl  
**Priority:** highest

**FOUR-135 | Rational bounds at small horizons**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-134. At s=30 normalized base sum <73/100. At s=40 through 210 by tens translation bound <12/1000.  
**Artifacts:** REPORT.md §FOUR-135, explicit.md, sharpen.py, sharpen.log  
**Priority:** high

**FOUR-136 | Prefix information as a population residue**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-130,134. For T≥2b+1 the forward slack correction L_b is a weighted bit sum. Its ordered digits through depth j encode n modulo 2^p_j exactly, p_j=max_{t≤j}(t−v₂(H_t/G_t)), H_t=W−2^tV(T−t,b−t).  
**Artifacts:** REPORT.md §FOUR-136, bitprefix.md, digits.py  
**Priority:** highest

**FOUR-137 | Exact full-information density**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136. p_b=b iff G₁/G_b odd. Density in T equals 2^−popcount(b) plus 1/(2b) for powers of two.  
**Artifacts:** REPORT.md §FOUR-137, bitprefix.md, digitcheck.py, digitcheck.log  
**Priority:** high

**FOUR-138 | Every b admits a one-bit family**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136. For k=b+2 floor(log₂ b)+4, T≡2b+1 mod 2^k, T≥2b+1, p_b=1 by central binomial symmetry.  
**Artifacts:** REPORT.md §FOUR-138, bitprefix.md, outbox.jsonl  
**Priority:** highest

**FOUR-139 | Alternating one-bit family**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136,138. Same k, T≥2b+1, odd b, T≡−1 mod 2^k implies p_b=1 via integer-valued polynomial sums.  
**Artifacts:** REPORT.md §FOUR-139, bitprefix.md, digits.py, digitcheck.log, outbox.jsonl  
**Priority:** high

**FOUR-140 | Information checks**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136–139. At b=12 all 12 bit counts occur among T=12300..12363. Test agreement at six populations each for b=1..12 and T=1025b..1025b+63.  
**Artifacts:** REPORT.md §FOUR-140, bitprefix.md, digitcheck.py, digitcheck.log, residues.py  
**Priority:** high

**FOUR-141 | Consecutive binomial gcd ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136. G_t/G_{t+1}=(T−t)/gcd(T−t,lcm(b−t+1..b)) by prime-power counting. Running diagonal gcd gives O(b) integer operations.  
**Artifacts:** REPORT.md §FOUR-141, collision.md, merges.py fast, ratios.py, ratios.log, outbox.jsonl  
**Priority:** highest

**FOUR-142 | Necessary terminal collision conditions**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136,141. At last q_j>a=v₂(n−n′), equal sums for distinct strings require d=v₂(G_j/G_{j+1})=q_j, b−j≥a+1 and 2^(d+floor(log₂ j))≤T−j. Sum plus floor(log₂ T) low bits suffices. Least period 2^p_b.  
**Artifacts:** REPORT.md §FOUR-142, collision.md  
**Priority:** high

**FOUR-143 | Intermediate bit loss and recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136. T=151,b=15,n=1,3. L₈ differs, L₉ and L₁₀ coincide, L₁₁ differs.  
**Artifacts:** REPORT.md §FOUR-143, collision.md, ratios.log, ratios.py  
**Priority:** high

**FOUR-144 | Does terminal compression lose any bit?**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000120 FOUR-140–143. No terminal collision at b=2..219, T=1025b+1..1025b+1024. Only 3 triples pass magnitude filter there. Parallel 2b range has 253 candidates. General terminal injectivity open.  
**Artifacts:** REPORT.md §FOUR-144, collision.md, merges.py, merges.log, tailsearch.py, tailsearch.log, ratios.py, ratios.log  
**Priority:** high

**FOUR-145 | Binary precision in the sphere volume**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136,137. h=2^r≤b<2h. On classes s=(T−1) mod 2h containing the bits of b−h, v₂(ΔW)=v₂(ΔT)−r. p_b=b for s≥h, else max(s+1,b−v₂W). All counts b−h+1..b occur.  
**Artifacts:** REPORT.md §FOUR-145, spectrum.md, spectrum.py  
**Priority:** highest

**FOUR-146 | Complete power-of-two information spectrum**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-138,145. For b a power of two, density of p_b≤k equals k/(b·2^(b−k)), 1≤k≤b. Least period b·2^(b−1) with one parity-only class. Mean loss 1−2/b+2^(1−b)/b.  
**Artifacts:** REPORT.md §FOUR-146, spectrum.md, outbox.jsonl  
**Priority:** highest

**FOUR-147 | Spectrum enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-145–146. Eligible formula comparisons through b=64. Double-period cumulative counts k·2^k at b=1,2,4,8,16.  
**Artifacts:** REPORT.md §FOUR-147, spectrum.md, spectrum.py, spectrum.log  
**Priority:** high

**FOUR-148 | Polynomial compression of all information histories**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136,141. For each b, histories (p₁,…,p_b) over T have exact density distribution computable in polynomial bit time with ≤1+(b+v₂b!)(b−1+b(b−1)/2) residue classes. Normalize by B_t and subdivide by reduced polynomial root multiplicities.  
**Artifacts:** REPORT.md §FOUR-148, atlas.md, atlas.py  
**Priority:** highest

**FOUR-149 | Mean loss at most the digit sum**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-137,148. h greatest power of two ≤b. Average b−p_b ≤popcount(b)−1/h from mean capped valuation of a monic polynomial bounded by degree.  
**Artifacts:** REPORT.md §FOUR-149, atlas.md, outbox.jsonl  
**Priority:** highest

**FOUR-150 | Exact distribution runs through b=70**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-146,148–149. Every count realized b≤70. For b=64, 6189 leaves and 2017 profiles over terminal period 2^69. Mean loss at 27 and 46 differs from popcount(b)−2/h.  
**Artifacts:** REPORT.md §FOUR-150, atlas.md, atlas.py, atlas.log, atlas70.log  
**Priority:** high

**FOUR-151 | Constructing every prefix information count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-138,139,145,150,152,153. All counts for every odd b, every b≤1048575 and all but O(log B) budgets b≤B. Perturb x₀=2b+1 or −1 by M with v₂M=A−d−p when h>2r+2max(1,d). At −1 odd b derivative valuation equals 2v₂((b+1)/2).  
**Artifacts:** REPORT.md §FOUR-151, reach.md, atlas70.log, derivative.log, outbox.jsonl  
**Priority:** highest

**FOUR-152 | Geometric separation of exceptional budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-151. D_b=4D_{b−1}+binom(2b,b)/(2b). The difference at gap l divided by the central binomial has numerator of O(l log(2b/l)) bits. High valuations at both endpoints force l=Ω(b).  
**Artifacts:** REPORT.md §FOUR-152, reach.md  
**Priority:** highest

**FOUR-153 | Exact derivative residues and corrected threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-151–152. Through b=1048575 maximum derivative valuation 38. Last-term prediction fails e.g. b=18,34. Replaced preliminary d<b/4 note with FOUR-151 inequality to cover perturbation precision.  
**Artifacts:** REPORT.md §FOUR-153, reach.md, derivative.py, derivative.log, outbox.jsonl  
**Priority:** high

**FOUR-154 | Full attainability for even budgets**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000120 FOUR-150–153. Are any bit counts absent for even b>1048575? Only O(log B) possible exceptions through B by FOUR-152.  
**Artifacts:** REPORT.md §FOUR-154, reach.md  
**Priority:** high

**FOUR-155 | Information loss coupled to carries**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136,141,149. F=b−p_b, Z=v₂ binom(T−1,b). Mean absolute difference O(2^−v₂b). Mean F lies between popcount(b)−ε_b and popcount(b)−1/h with explicit ε_b in carries.md.  
**Artifacts:** REPORT.md §FOUR-155, carries.md, outbox.jsonl  
**Priority:** highest

**FOUR-156 | Fixed odd part limit**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-155. For b=2^k m fixed m, F converges in total variation at O(2^−k) to the carry count for adding m to random bits. Extended by FOUR-159.  
**Artifacts:** REPORT.md §FOUR-156, carries.md  
**Priority:** high

**FOUR-157 | Gaussian limit for many runs**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-155. R one-runs, R≤σ²=Var Z≤4R. If R→∞ then (F−popcount(b))/σ tends to standard normal by active-step martingale. Otherwise bounded R gives tight centered laws.  
**Artifacts:** REPORT.md §FOUR-157, carries.md, outbox.jsonl  
**Priority:** highest

**FOUR-158 | Local correction by the volume ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-155. F=v₂W with probability 1−O(1/b). Y=v₂(W/binom(T−1,b)) has E|Y|≤2, determined up to error probability O(1/k) by k low bits of T,b.  
**Artifacts:** REPORT.md §FOUR-158, limits.md  
**Priority:** highest

**FOUR-159 | Independent contributions across a zero gap**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-156,158. b=l+2^k m, 0≤l<2^k, m≥1. Total variation from independent sum v₂W(T,l)+Z_m is O(1/k+l/2^k+1/b).  
**Artifacts:** REPORT.md §FOUR-159, limits.md, outbox.jsonl  
**Priority:** high

**FOUR-160 | Exact convolution distances**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-146,148,159. For l=0,m=1 distance 1/(2b) for k≥1. At l=3,m=1, k=3→4 increases from 855/8192 to 57/512.  
**Artifacts:** REPORT.md §FOUR-160, limits.md, convolution.py, convolution.log, atlas.py  
**Priority:** high

**FOUR-161 | Bounded-run subsequence laws**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-157,158. Group fixed-distance bit changes along b→∞ with bounded runs. Independent centered borrow contributions plus origin valuation describe all subsequential limits in total variation along fixed patterns.  
**Artifacts:** REPORT.md §FOUR-161, limits.md  
**Priority:** highest

**FOUR-162 | All-ones limit**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-161. At b=2^k−1, F−k tends in total variation to J+v₂(Σ2^j/(T−j)), J independent geometric on nonnegative integers and T uniform in binary residues.  
**Artifacts:** REPORT.md §FOUR-162, limits.md  
**Priority:** high

**FOUR-163 | Succinct exact capacity computation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-134,136,141. Compute sphere debit in poly(b,log T) using R=2^T mod (2^b W). At b=2, T=2507 even floor fails by 3636, T=2920 odd floor passes by 36.  
**Artifacts:** REPORT.md §FOUR-163, implementation.md, capacity.py, residues.py, capacity.log  
**Priority:** highest

**FOUR-164 | Exact large capacities and survey**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-163. 30000 lengths across six b ranges. At T=10^100+5,b=32 sphere debit one, floor mod 2^32 equals 1475586873.  
**Artifacts:** REPORT.md §FOUR-164, implementation.md, capacity.log, capacity.py  
**Priority:** high

**FOUR-165 | Rank implementation bound**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-130,134. Membership and decoding in poly(T)·2^O(b) via ordered classes, prefix modular cuts and explicit final strategy at max(30,10b).  
**Artifacts:** REPORT.md §FOUR-165, implementation.md, outbox.jsonl  
**Priority:** highest

**FOUR-166 | Verified two-error paths**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-163,165. At T≥2050 finish at 12 questions by 3V(12,4)+9V(12,2)=3093. All 126 rank paths at T=2050,2507,2920 recovered.  
**Artifacts:** REPORT.md §FOUR-166, implementation.md, ranks.py, ranks.log  
**Priority:** highest

**FOUR-167 | Lean arithmetic reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-136,163. Under row divisibility, compatible Trace and positive terminal scale balance, reduced numerator debit iff root threshold exceeds slack. Seven Lean theorems including DRX120Four.reduced_trace.  
**Artifacts:** REPORT.md §FOUR-167, Lemma.lean, Lemma.log, Reduction.initial.lean, Reduction.initial.log, Trace.initial.lean, Trace.initial.log, Query.lean, Query.log  
**Priority:** high

**FOUR-168 | Closeout replay of retained evidence**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-020,022,025,050,081,113–114,134–167. 15205 SAMcalc verify calls passed from 23 policy collections. All 43 compressed archives passed gzip integrity. 13 recalculated outputs matched saved logs byte for byte.  
**Artifacts:** REPORT.md §FOUR-168, replay.sh, replay.log, replay_plans.py, replay_plans.log, replay_more.py, replay_more.log, replay_remaining.py, replay_remaining.log, reconcile.py, reconcile.log, evidence_manifest.py, EVIDENCE.sha256  
**Priority:** high
