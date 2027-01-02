# DRX-000120 THREE

**THREE-001 | Fixed versus switching pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Public reconstruction on all q-ary n-blocks, fixed pair merger, max(q,2^n) ≤ messages ≤ 2^max(n,ceil(log2 q)). Free switching costs q^n. Five finite examples in REPORT §001, parity gives two classes. Uniform three-bit cube entropy 3 log 2.  
**Artifacts:** REPORT.md §THREE-001, check.py, check.log, entropy.json, entropy.submitted.json, entropy.log, THREE_CUBE8 COMPLETED CERTIFIED_ENTROPY, no control declaration.  
**Priority:** high

**THREE-002 | Two switches at even lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/THREE-001. Four-symbol direction or pair observers, even n≥2, exact n+2 bits by adjacent field checks and one global sum.  
**Artifacts:** REPORT.md §THREE-002, switch.py, switch.log, outbox.jsonl.  
**Priority:** highest

**THREE-003 | First failure and resulting common classes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-002 at three switches leaves 4^(n/2+1) classes. For n=4,6 observed 64,256. Two repeated difference pairs generate kernel.  
**Artifacts:** REPORT.md §THREE-003, switch.py, switch.log. Local negative checks, no native control.  
**Priority:** high

**THREE-004 | One switch via overlapping kernels**  
**Status:** Unconditional  
**Summary & key equation(s):** Four-symbol model of 120/THREE-002. Exact n+1 bits for n≥3 and 2n otherwise. Nonzero XOR differences need three nonzero runs after deleting zeros. Lengths 3–6 checked.  
**Artifacts:** REPORT.md §THREE-004, overlap.py, overlap.log, outbox.jsonl.  
**Priority:** highest

**THREE-005 | Coset representative error**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Undeclared local implementation fault. Larger representatives broke XOR closure. False length-four negative superseded by smaller representatives and 120/THREE-004.  
**Artifacts:** REPORT.md §THREE-005, base.py, base.log, corrected.py, corrected.log, search.py, search.log, outbox.jsonl. No native control.  
**Priority:** medium

**THREE-006 | Nonlinear obstruction at five**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-004 run test at two switches, directions only. Maximum same-color size 5 by exhaustive enumeration, 205–256 messages hence 8 bits.  
**Artifacts:** REPORT.md §THREE-006, search.py, search.log.  
**Priority:** high

**THREE-007 | Remaining counts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Exact message counts left between bounds in 120/THREE-001,006 and two-switch odd n≥7.  
**Artifacts:** REPORT.md §§THREE-001,006.  
**Priority:** medium

**THREE-008 | Sharp four-switch excess**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-002,003 four-symbol models. Excess above n is log₂ n+O(√log n) by exceptional positions and equal-norm weights. At s changes lower factor Σ binom(n,j)/2^j through floor(s/4), dropping denominator for directions.  
**Artifacts:** REPORT.md and switches.md §THREE-008, weights.py, weights.log, outbox.jsonl.  
**Priority:** highest

**THREE-009 | Three changes with local pair messages**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-008 upper works at three changes. Given all h local checks a further h+1 labels are necessary by single-pair modifications. THREE-122 removes those checks.  
**Artifacts:** switches.md §THREE-009.  
**Priority:** high

**THREE-010 | Arithmetic weights and fifth change**  
**Status:** Unconditional  
**Summary & key equation(s):** Counterexamples to arithmetic weights at four changes and selected digit layer at five. Six-pair layer passes four changes, with 0,12,24,0 ordered candidates by support size.  
**Artifacts:** switches.md §THREE-010, weights.py, weights.log, no native control.  
**Priority:** high

**THREE-011 | Logarithmic growth**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-008 plus greedy fiber coloring gives Θ_s(log n) excess for every fixed s≥4.  
**Artifacts:** switches.md §THREE-011.  
**Priority:** high

**THREE-012 | Switch constants**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-122 settles bounded excess at three. Its best additive constant and the leading constants for s>4 remain open in 128.  
**Artifacts:** switches.md §§THREE-009,011.  
**Priority:** high

**THREE-013 | Schedules select public encoders**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-008. For fixed s, O_s(log n) n-bit linear encoders suffice by random restrictions.  
**Artifacts:** feedback.md and REPORT.md §THREE-013, outbox.jsonl.  
**Priority:** high

**THREE-014 | Five encoders**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-013. Through two switches five pair products suffice at even n, ten at odd n.  
**Artifacts:** feedback.md and REPORT.md §THREE-014, outbox.jsonl.  
**Priority:** medium

**THREE-015 | Fixed partition feedback threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-014. h common consecutive blocks require h≤2·3^K for s≥3 by failed-direction vectors. Matching logarithmic menus for bounded size cap ≥2.  
**Artifacts:** feedback.md and REPORT.md §THREE-015, outbox.jsonl.  
**Priority:** highest

**THREE-016 | Exact covering array equivalence**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-015. Two-symbol local maps accepting all constant directions reduce to two slopes. K rows must cover every pattern on min(s,h) columns. Eight transversals, two partitions.  
**Artifacts:** feedback.md and REPORT.md §THREE-016, outbox.jsonl, menu.py, menu.log.  
**Priority:** highest

**THREE-017 | Exact two-switch menu**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-016 at h≥2. First K≥4 with h≤binom(K−1,floor(K/2)−1). Capacities 3,4,10,15,35 for K=4..8. All 153,297 schedules at first two sizes covered.  
**Artifacts:** feedback.md and REPORT.md §THREE-017, outbox.jsonl, menu.py, menu.log.  
**Priority:** high

**THREE-018 | Single-symbol feedback**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-015 singleton blocks. K=Θ_s(n^floor(s/2)) by alternating marker zones and cuts.  
**Artifacts:** feedback.md and REPORT.md §THREE-018, outbox.jsonl.  
**Priority:** high

**THREE-019 | Flexible partitions**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-015,016. At most 16 encoders through three switches. At four or more n≤2(1+K(b−1))3^K even for arbitrary varying disjoint groups of size ≤b.  
**Artifacts:** feedback.md and REPORT.md §THREE-019, outbox.jsonl.  
**Priority:** highest

**THREE-020 | One parity covers seven switches**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-019 with global parity. K_s(n)≤64 at s≤7. Uniform pair slope leaves at most one singular pair, corrected without its position. n=1–5 checked fully, n=8–10 plan counts 6561,18915,50601.  
**Artifacts:** threshold.md §§Model,020,Evidence, threshold.py, threshold.log, outbox.jsonl.  
**Priority:** highest

**THREE-021 | Eight changes force unbounded feedback**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-020 unrestricted deterministic menus. Ramsey reduction at B,C,B,C isolated gives c₁=0 and c₂≤1. Two sixteen-word counts contradict. Independent all-pattern enumeration retains mask alternatives.  
**Artifacts:** threshold.md §021 and Evidence, threshold.py, threshold.log, templates.py, templates.log, outbox.jsonl.  
**Priority:** highest

**THREE-022 | Two singular pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-020 through 11 changes. Group pairs, choose differing binary level of singular groups and orient couplings there. Total parity closes the remaining singularity.  
**Artifacts:** levels.md §022, hierarchy.py, hierarchy.log, outbox.jsonl.  
**Priority:** highest

**THREE-023 | Restrict the level family**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-022 needs at most binom(s+2,2) relevant levels. Random separating subsets give O_s(log log n) menu. Direct single-level variant: 5832,21870,65610,225045 two-singular selections n=9–12. Expanded even-only sample to eight SAMcalc checks.  
**Artifacts:** levels.md §023, hierarchy.py, hierarchy.log.  
**Priority:** highest

**THREE-024 | Linear order determined**  
**Status:** Unconditional  
**Summary & key equation(s):** For s≥8 binary affine menus require Ω(log log n) encoders by homogeneous quadruple determinant obstruction. Matches 120/THREE-023 through 11.  
**Artifacts:** levels.md §024, outbox.jsonl.  
**Priority:** highest

**THREE-025 | Unrestricted growth**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-108 resolves affine and nonlinear growth through eleven. 116 improves twelve through fifteen. Precise growth above eleven remains open.  
**Artifacts:** threshold.md §021, levels.md.  
**Priority:** high

**THREE-026 | One bit for one switch**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-020 exact K₁(n)=2 by simultaneous pair and triple codes. Triple case graph search also gives a three-map all-schedule cover.  
**Artifacts:** first.md, smallmenu.py, smallmenu.log.  
**Priority:** high

**THREE-027 | Encoder transversals**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-021. Exact n-bit response equivalent to one 2^n-word fiber projecting bijectively, via translates.  
**Artifacts:** small.md.  
**Priority:** highest

**THREE-028 | Two-encoder obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-027. Every candidate fiber forbids differences zero at a free position and hidden elsewhere. n=4 distance-three enumeration gives 432 sets, 216 masks, no cover.  
**Artifacts:** small.md, mds.py, mds.log.  
**Priority:** high

**THREE-029 | Two changes through length six**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-028. K₂ sequence 2,2,3,3,3,3. n=6 exhausts 10816 sets with 929 masks. Affine n=7 has 38322 candidates, 36267 masks, no pair. Even n upper three. n=5 joint rescue covers 14 missing schedules.  
**Artifacts:** small.md, enumerate.cpp, enumerate.log, enum6.log, twoline.cpp, twoline.log, twoline7.log, smallverify.py, smallverify.log.  
**Priority:** highest

**THREE-030 | Odd construction obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-029. Seeded then exhaustive graph search failed for 30 pentad requirements. Restricting to 600 product masks at five also fails. Replaced by joint third graph normalized at one missing schedule.  
**Artifacts:** small.md, pentad.py, pentad.log, pentad_exact.py, pentad_exact.log, odd.py, odd.log, odd2.py, odd2.log.  
**Priority:** medium

**THREE-031 | Larger two-switch prices**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-029 beyond six. THREE-109 gives the uniform upper three. Preliminary first-fiber runs replaced by complete through six.  
**Artifacts:** small.md, fiber.cpp, fiber.log, fiberpart, enumerate.part, enumerate.cpp.  
**Priority:** medium

**THREE-032 | Unit prices and arbitrary alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-019,023,024. Full identity, positive lives. H−1≤C≤H+m, H maximum weighted lives over weights in [0,1] with each query allowing charge ≤1.  
**Artifacts:** lives.md, ../FOUR/REPORT.md §§019,023,024, outbox.jsonl.  
**Priority:** highest

**THREE-033 | Quadratic query rule**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-032. At scale t maximize x·(u+3√t 1)−√t||x||² over convex hull. Query charges ≥1, penalty loss ≤n/(4√t). Downward simulation closes gap. Supersedes exponential pair sketch.  
**Artifacts:** lives.md, outbox.jsonl.  
**Priority:** highest

**THREE-034 | Isolation after a partition**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-032. If no injective query and each answer group has simultaneous global isolator, exact 2(b+1). Candidate overhead resolved. 27 verified plans.  
**Artifacts:** lives.md, critical.py, critical.log, critical.pkl.gz.  
**Priority:** high

**THREE-035 | Single exceptional source**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit property price τ+r_s−1 with demand multicover τ against exceptional row. Related 120/ONE star tests, derived directly.  
**Artifacts:** cert.md, outbox.jsonl.  
**Priority:** high

**THREE-036 | Certificate margin verification**  
**Status:** Unconditional  
**Summary & key equation(s):** Entire finite sensor table, arbitrary target and prices. Cost ≤sum prices+b times maximum certificate sum plus its largest price inside multiplier. Uses off-table certificates.  
**Artifacts:** cert.md, outbox.jsonl.  
**Priority:** highest

**THREE-037 | Exact Hamming threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-036. Unit cost n+b(1+max(k,n−k+1)). 33 optimal plans verified.  
**Artifacts:** cert.md, threshprice.py, threshprice.log, threshprice.pkl.gz.  
**Priority:** highest

**THREE-038 | Exact price from weight bands**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/THREE-037 to all symmetric functions. For each constant band [l,u], l>0, R=b+1, price contribution b+lR+max(n−l,R+(n−u−1)ceil(R/(u−l+1))) when u<n, else b+lR+n−l. Maximum over both orientations.  
**Artifacts:** symmetric.md §038, formula.py, formula.log.  
**Priority:** highest

**THREE-039 | Constructive strategy**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-038 achievable by initial pass then smallest active margin. Sorted gaps and sum of minorities determine accessible weights.  
**Artifacts:** symmetric.md §039, greedy.py rule 0.  
**Priority:** highest

**THREE-040 | Two peaks force stability**  
**Status:** Unconditional  
**Summary & key equation(s):** In nontrivial band geometry of 120/THREE-039, peaks summing to at most b+2 give sensitivity bound. Above it no tie can occur between first peak attainments, later peak on pivotal side.  
**Artifacts:** symmetric.md §040.  
**Priority:** highest

**THREE-041 | Reduction at the later peak**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-040 leaves only p single-flip alternatives to an intact group. Total ≤N+pR+b−(p−1)d.  
**Artifacts:** symmetric.md §041.  
**Priority:** highest

**THREE-042 | Orbit search and ordering failures**  
**Status:** Unconditional  
**Summary & key equation(s):** 33 SAMcalc comparisons, selected optimal recurrences, 78 completed wider scans before timeout, 5375 rule-zero/formula comparisons and 900 randomized checks. Nearest-boundary ordering fails n=7,b=3 at 26 vs 25. Replaced by 120/THREE-039.  
**Artifacts:** symmetric.md §042. symmetric.py, census.py, wider.py, greedy.py, trial.py, formula.py and matching .log files. No native controls.  
**Priority:** high

**THREE-043 | Weighted thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-037,120/ONE-001. Nonextreme threshold weighted price ≥S+b max over most expensive suffixes of length ≤max(k,n−k+1) of sum plus smallest. Exact at one fault. Fixed-location lower sketch corrected to place ones last outside suffix.  
**Artifacts:** majority.md §043, outbox.jsonl, weightcheck.py, weightcheck.log, weightcheck.pkl.gz.  
**Priority:** high

**THREE-044 | Switching obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-043 majority three, a≤p≤c. In addition to baseline B need min over t=0..R of max(c(2R−1)+a+pt, cR+(2a+p)R−a−(2a−p)t). Missing-a predecessor corrected.  
**Artifacts:** majority.md §044, comparemaj.py, comparemaj.log, comparemaj2.py, comparemaj2.log, outbox.jsonl.  
**Priority:** highest

**THREE-045 | Fractional slope on three bits**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-035,044. Prices (1,1,2), exact 4R+floor((R−1)/2). Opposite cheap margins determine timing of expensive verification.  
**Artifacts:** majority.md §045, maj.cpp, maj.in, maj.log, majority_actions.cpp, majority_actions.log, pricegrid.cpp, pricegrid.log. Replacement action grid in 131.  
**Priority:** highest

**THREE-046 | Weighted tests and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-043 strict in 21 of 366 SAMcalc plans. Initial majority candidate failed 633 times. Corrected 120/THREE-044 matches all 4004 cases. Full identity price attains B when p≥2a or c≥2a+p.  
**Artifacts:** majority.md §§046–047, same files as 043–045, no native controls.  
**Priority:** high

**THREE-047 | All weighted majorities of three**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** General attainment of 120/THREE-044. Resolved by 120/THREE-048–053.  
**Artifacts:** majority.md §047.  
**Priority:** high

**THREE-048 | Exact adaptive price of weighted majority**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-044 lower attained for every triple 0<a≤p≤c, closing 120/THREE-047. Price min-max in weighted.md §048, quotient form 053.  
**Artifacts:** weighted.md §§048–052, majority.md §044, ../ONE/REPORT.md §§001,049, outbox.jsonl.  
**Priority:** highest

**THREE-049 | Safe commitment**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-048. Matched-pair reserve U, excess F, two terminal inequalities D,E≤0 pay for resolving z and then residual OR or AND.  
**Artifacts:** weighted.md §049, invariant.py, invariant.log.  
**Priority:** high

**THREE-050 | Preparing the expensive bit**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-049. Read z until fixed or W<c. Inequality (5) retained through all updates, by 12 nonnegative polynomial expansions.  
**Artifacts:** weighted.md §050, poly.py, poly.log, algh.py, algh.log.  
**Priority:** high

**THREE-051 | Mixed cheap leaders**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-049,050. Safe transitions via (1)–(6), roles exchanged at z tie.  
**Artifacts:** weighted.md §051, invariant.py, invariant.log, algebra.py, algebra.log, algb.py, algb.log.  
**Priority:** high

**THREE-052 | Opposing leaders and implementation corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-051 completed via negative-margin excursion. Fixed-z evaluator corrected after seven script variants. 3000 seeded checks, explicit invariants on 2743 cases.  
**Artifacts:** weighted.md §052 and Search history, react.py, react2.py through react8.py with matching .log files, randommaj.py, randommaj.log, invariant.py, invariant.log. No native control.  
**Priority:** highest

**THREE-053 | Arbitrary exact period in three binary sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-048. For p<2a,c<2a+p write b(c−p)=2aq+r. Price a+p+c+b(2p+c)+(2a−p)q+(r−p)₊. Prices (d,d,d+2) realize every d≥2 with slope 3d+3. Corrected additive baseline error, matches 5915 recurrence checks and 40 retained plans.  
**Artifacts:** modulus.md, closed0.py, closed0.log, closed.py, closed.log, weightcheck.pkl.gz, maj.cpp.  
**Priority:** highest

**THREE-054 | Formal checks of obstruction and price algebra**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-021 template impossibility under the two count equations, 050 twelve polynomial inequalities, 053 integer contest minimization. Intermediate strictness error fixed by q≠b for b>0.  
**Artifacts:** LEAN_INDEX.md, Lemma.lean, Lemma.log, Quotient.lean, Quotient.initial.log, Quotient.log, makepoly.py, Poly.lean, Poly.log.  
**Priority:** high

**THREE-055 | Recovering costs from bills**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-053. For positive sorted integer prices, S,s,t,λ recover every nonaffine triple by the three branches in quotes.md. Affines agree iff S,s agree. Among prices through 60, S,s,λ leave 59 ambiguous groups. At S=92 three pairs have disjoint joint allowance requirements for a common extra observation given the slope.  
**Artifacts:** quotes.md §055, inverse.py, decoder.py, disjoint.py and matching logs.  
**Priority:** highest

**THREE-056 | Packing two statistics into one quote**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-055. Query at 0 then L±1 for L>16S³ divisible by 1 through 2S. V_(L+1)=Lλ+V₁ identifies λ by rational spacing.  
**Artifacts:** quotes.md §056.  
**Priority:** highest

**THREE-057 | Fixed lists fail**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-055. Two nonlinear triples and one affine triple agree through B for every B via a≥6B+10.  
**Artifacts:** quotes.md §057.  
**Priority:** high

**THREE-058 | A finite obstruction to two adaptive quotes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-053,055,056. Thirteen pairs cover all residue pairs mod 12. Scaling aligns the first answer, forcing a second collision even on nonaffine triples. Initial mixed cover at 4, corrected missing import, smaller trials and 144 SAMcalc witnesses included.  
**Artifacts:** quotes.md §058, universal.py, nonlinear.py, cover12.py and matching logs.  
**Priority:** highest

**THREE-059 | Sharp multiplicity of slope ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-055. For real positive sorted nonaffine triples with given S,s,λ at most three solutions. Two R roots exclude all L roots. Attained by S=92,s=12. Integer branch scans through S=400 and dyadic comparison through S=550.  
**Artifacts:** count.md §059, fibers.py, triples.py and .log files.  
**Priority:** high

**THREE-060 | Four quotes with cubic maximum budget**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-059,056. Use budget 16S³+1 for λ, then product of at most three 2a values minus one for t. Positive integer prices.  
**Artifacts:** count.md §060.  
**Priority:** high

**THREE-061 | Failed common multiple for cross pairs**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-059. P=2s(S−s)(S−2s) handles same-branch ambiguity for s>0 but P−1 fails at S=706,s=56. S=184,λ=213 has no separator through 500. Among totals through 500 with fixed S,s, b≤15 suffices within slopes. Three-quote polynomial height open.  
**Artifacts:** count.md §061, groupscan.py, ambig.py, cross.py, cross2.py, matching logs. Local diagnostics, no native control.  
**Priority:** medium

**THREE-062 | One last query for a finite list**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-055,053. Fixed S,s, finite nonaffine list over reals, approach simultaneous recurrence then step back one to separate all t at shared slope.  
**Artifacts:** real.md §062.  
**Priority:** high

**THREE-063 | Finite real reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-062,059. First positive dyadic F_b leaves at most three candidates. Exact real arithmetic and comparisons. Three attained at S=15,s=2. 7344 checks, SAMcalc separation by budget 3 in that example.  
**Artifacts:** real.md §063, dyadic.py, dyadic.log.  
**Priority:** highest

**THREE-064 | Finite stopping boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-057,063. Affine bills over reals certifiable iff S≤5s. Nonaffine query count unbounded even over rationals. Corrects initial overbroad affine statement in peer note.  
**Artifacts:** real.md §064, peer clarification via ./post.  
**Priority:** high

**THREE-065 | Interval interpretation at departure**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-063. For positive real sorted prices F_n is the length of [0,nk] in intervals of length j after gaps h. At first m with F_m>0, F_m=min(j,mk−h). At m=3 R ambiguity resolved by F₄.  
**Artifacts:** horizon.md §065, classify.py, classify.log.  
**Priority:** high

**THREE-066 | Two more steps after departure**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-065. With S,s,m,F_m equal and m≥3, two further quotes distinguish all distinct bills. Sharp at (10,13,31),(11,19,24). Cross-branch case also holds at m=2.  
**Artifacts:** horizon.md §066, classify.log.  
**Priority:** highest

**THREE-067 | Unique longest post-departure tie**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-066. At m=2 equal outputs through 5 imply for distinct triples the scaled pair (23,42,72),(25,44,68), splitting at 7.  
**Artifacts:** horizon.md §067, ll.py, ll.log, horizon.log.  
**Priority:** high

**THREE-068 | Sharp prefix horizons**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-065–067. Positive integers of sum S. Allowance through floor((2S+2)/5) suffices and is necessary at every S≥52. Through floor((S+6)/5) under nonaffine promise, attained for S=5d−1,d≥2.  
**Artifacts:** horizon.md §068, horizon.py, horizon.log (small totals).  
**Priority:** highest

**THREE-069 | Affine placeholder corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-068. Formal placeholder line in prefix scan may lack a realizing triple. Initial threshold 35 fails at S=36. Actual SAMcalc minimum endpoints through S=100 put final failure at 51. Local diagnostic.  
**Artifacts:** horizon.md §069, prefix.py, prefixnon.py, horizon0.py, horizon.py and matching logs.  
**Priority:** medium

**THREE-070 | Price of learning the price under f false quotes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-053,056,058. With known integer sum bound N≥197, fixed schedule needs exactly 6f+3. Three pairs differing on disjoint residues mod 3 force 2f+1 each.  
**Artifacts:** robust.md §070, mod3.py, mod3.log, SAMcalc fixed verified f=0…8.  
**Priority:** highest

**THREE-071 | Unique mod-three exception**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-070. Distinct integer bills agreeing on residues 0,1 mod 3 must be (33,60,104),(39,66,92) scaled by a common positive integer. Sampled minimum defects pin down J and rotation, discriminants 313,265 exclude cross pairs.  
**Artifacts:** robust.md §071, mod3.py, mod3.log.  
**Priority:** high

**THREE-072 | Adaptive quote bounds**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-036,070. Proved 3f+2 lower via parity star and 4f+3 upper via three-coordinate verification for known N≥197. Exact general count open.  
**Artifacts:** robust.md §072, starquote.py, starquote.log.  
**Priority:** high

**THREE-073 | Finite mask searches missed the third obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-070 supersedes fractional cost 2 from restricted period samples with prices ≤42. Other trials include affine placeholder, known-slope fibers, 80% agreements and disjoint alternatives. No native controls.  
**Artifacts:** robust.md §073, starquote.py, starfib.py, fibsep.py, largesep.py, agree.py, robust.py, quotelp.py, quotelp2.py and corresponding logs.  
**Priority:** medium

**THREE-074 | Hidden conic and exchange symmetry**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-053. J=2a−p,K=(2a+p−c)/2 give S=7a−2(J+K), z=λ−S=a−JK/a. The conic (7) controls joint fibers and gives a real continuum at S=28,z=4 distinguishable at V₁.  
**Artifacts:** orbit.md §074, Conic.lean.  
**Priority:** highest

**THREE-075 | Uniform bound on slope multiplicity**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-074. Integer S≤N. Primitive representations split into O(τ(|H|)) classes after summing over square divisors, with O(log N) members each. log₂ M(N)≤(4+o(1)) log N/log log N.  
**Artifacts:** orbit.md §075 equation (7), Conic.lean classUnit.  
**Priority:** highest

**THREE-076 | Independent small perturbations**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-074. For fixed 0<η<1, find Ω_η(B^η) integers n in [B,2B) with private primes >B^η on n²−33. All subset products of their ratios are distinct.  
**Artifacts:** orbit.md §076, Conic.lean generator and normMul.  
**Priority:** high

**THREE-077 | Sharp information order**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-074–076. For integer prices, log₂ M(N)=Θ(log N/log log N), normalized liminf ≥1/2. λ=8S/7 common, V₁ alone separates construction. Leading constant resolved by THREE-084.  
**Artifacts:** orbit.md §077.  
**Priority:** highest

**THREE-078 | 12 bits in one quote**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-077. 4096-row SAMcalc quote plan with 282-bit S and common λ. Minimal sets ((1,),).  
**Artifacts:** orbit.md §078, orbit.py, orbit.log.  
**Priority:** high

**THREE-079 | Conic Lean checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-074–076. Five Lean theorems checking the transform, norm law, generator and class unit after divisibility.  
**Artifacts:** REPORT.md §079, Conic.lean, Conic.log, LEAN_INDEX.md.  
**Priority:** high

**THREE-080 | Difference labels sharpen the entropy upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-075. Difference norm divisible by d². Prime-power labels modulo divisor F of H truncated near N² distinguish each dyadic bin. At most 2L/G+O(L/G²) bits for L=log N,G=log L.  
**Artifacts:** sharp.md §080.  
**Priority:** highest

**THREE-081 | Supply of small primes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-076,080. For quadratic character mod 33, summatory convolution with one yields twice the sum log p/p over positive-character primes up to x equal to log x+O(1). Hence k usable primes of size O(k log k).  
**Artifacts:** sharp.md §081.  
**Priority:** high

**THREE-082 | Conjugate products**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-081. A norm ≤1089p by two-coordinate pigeonhole. Conjugation choices retain 2^k distinct signatures even after unit normalization.  
**Artifacts:** sharp.md §082.  
**Priority:** high

**THREE-083 | One product supplies the public parameter**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-074,082. Unit 23+4√33 and bounded recentering. Match the two base norms 1024, taking S,z from one product, X,Y from each product. S=O(√Q).  
**Artifacts:** sharp.md §083.  
**Priority:** highest

**THREE-084 | Exact leading maximum information loss**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-080–083. log₂ M(N)=2L/G+O(L/G²), resolving THREE-077 leading constant question. Lower attained to this order by V₁ alone.  
**Artifacts:** sharp.md §084 and equation (8).  
**Priority:** highest

**THREE-085 | Shorter-height example**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-083. 262144 signature checks and 3953 bills at one 80-bit S separated by V₁ with SAMcalc.  
**Artifacts:** sharp.md §085, sharp.py, sharp.log.  
**Priority:** high

**THREE-086 | Exact ratio range**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-074. Every rational λ/S strictly between 1 and 6/5 admits interior rational data with V₁ varying monotonically on an arc. No nonaffine bills outside this range.  
**Artifacts:** ratio.md §086.  
**Priority:** high

**THREE-087 | Two factors in the norm bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-080,086. For λ/S denominator q, g=gcd(S,q), u=S/g, the bound in bits is [(log₂ 3) log u+2 log g]/G+O(L/G²).  
**Artifacts:** ratio.md §087.  
**Priority:** high

**THREE-088 | Hidden information at a fixed ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-082,086,087. Three choices per squared generator and bounded rational recentering give log₂ M_ratio=(log₂ 3)L/G+O_ratio(L/G²) for any fixed rational ratio in the open interval.  
**Artifacts:** ratio.md §088 equation (9).  
**Priority:** highest

**THREE-089 | Uniform denominator interpolation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-083,087,088. For 6≤h≤N, denominator ≤h, maximum bits [(log₂ 3)log(N/h)+2log h]/G+O(L/G²). Binary choices determine the ratio, ternary choices preserve it.  
**Artifacts:** ratio.md §089 equation (10).  
**Priority:** highest

**THREE-090 | Two finite ratio examples**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-088,089. SAMcalc distinguishes 2638 bills at fixed 8/7 and 3727 at a mixed ratio by V₁.  
**Artifacts:** ratio.md §090, ternary.py, ternary.log, sharp.py.  
**Priority:** high

**THREE-091 | Exact symmetric gap formula**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-038. Unit weights, all binary words, arbitrary target of Hamming weight. Equation (12) removes dominated gaps. Eventual bill by 4n³, slope from one distant quote after public parameters.  
**Artifacts:** gaps.md §091, gaps.py, gaps.log.  
**Priority:** highest

**THREE-092 | Few potential tied gaps**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-080,091. q divides h, h−1 divides qC. Labels gcd(h−1,F) with M/F≤q bound log count by (log 2+o(1)) log n/log log n. Gives period and eventual bill count upper bounds.  
**Artifacts:** gaps.md §092.  
**Priority:** highest

**THREE-093 | Recovering the eventual bill**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-092. Large tied candidates have isolated budgets via congruence and union bound. Small candidates have only trivial ties. At most one query per candidate after public parameters for large C.  
**Artifacts:** gaps.md §093.  
**Priority:** highest

**THREE-094 | Programming a symmetric target**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-091. Separated pairs of cuts with prescribed h−1 dividing C have slope one above baseline. For the stated size, spacing and nondivisibility hypotheses each budget h reads its bit. Exact period lcm of selected lengths.  
**Artifacts:** gaps.md §094, readbits.py.  
**Priority:** highest

**THREE-095 | Sharp growth of periods, capacities and query counts**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-081,092–094,096. Random separated divisors u and multiplier M give private primes for h=Mu+1. log log P, log Q and log log K all asymptotic to (log 2)log n/log log n.  
**Artifacts:** gaps.md §095 and equation (11).  
**Priority:** highest

**THREE-096 | Exact robust retrieval of stored bits**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-094,035. For k selectable gaps and f false quotes, costs k(f+1)+f adaptive and k(2f+1) fixed even with arbitrary named budgets.  
**Artifacts:** gaps.md §096, readbits.log.  
**Priority:** high

**THREE-097 | Gap compression checks and 1002-digit cycle**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-091–096. All 22396 comparisons pass. 18 and 286 visible lengths with 25- and 1002-digit periods. Verified SAMcalc 4-gap quote plans at f≤2.  
**Artifacts:** gaps.md §097, gaps.py, gaps.log, readbits.py, readbits.log, formula.py.  
**Priority:** high

**THREE-098 | Packing all positive-slope gaps**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-091. At most O(n^(1/3)) gap parameters needed by disjoint interval spacing. Entire symmetric price dictionary uses O(n^(1/3) log n) bits per member.  
**Artifacts:** transient.md §098.  
**Priority:** high

**THREE-099 | An independent transient array**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-091,096,098. Independent digits at k=Θ(n^(1/3)) budgets with H=Θ(n^(1/3)) choices per position. Bills identical outside those positions. Exact k(f+1)+f adaptive and k(2f+1) fixed under f false quotes.  
**Artifacts:** transient.md §099 equation (13), transient.py.  
**Priority:** highest

**THREE-100 | A single hidden transient needs square-root search**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-099. d=100H², H=floor(√(n/500)). A single insertion differs only at named h. Hence Ω(√n) adaptive quotes even with common eventual law.  
**Artifacts:** transient.md §100, transient.py.  
**Priority:** highest

**THREE-101 | Transient retrieval checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-099,100. Five sizes checked. 27-row SAMcalc tables with verified adaptive and fixed bills (3,3),(7,9),(11,15).  
**Artifacts:** transient.md §101, transient.py, transient.log.  
**Priority:** high

**THREE-102 | Last transient bound by two periods**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-091. Last deviation budget b either below d(√d+1) or below dmk for competing lengths m,k≤√d+1.  
**Artifacts:** onset.md §102.  
**Priority:** high

**THREE-103 | A forced first correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-102. Near-extremal rates force |mB−tA|=1, a(a+b₀+c)≥1 in normalized limits. Last transient at most X⁴−(1−o(1))X^(7/2) for X=√(n/2).  
**Artifacts:** onset.md §103.  
**Priority:** highest

**THREE-104 | One unit of excess after a quadratic delay**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-103. Four cuts with m=k+t, t=s²+s−1,k≡s+1 mod t give excess exactly one at (d−k)mk−Ak under the size and gap hypotheses.  
**Artifacts:** onset.md §104, onset.py, onset.log.  
**Priority:** high

**THREE-105 | Exact second-term asymptotic**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-104. Tiny positive second differences after subtracting 3s² place t∼√X for every large n. T(n)=X⁴−(1+o(1))X^(7/2), improving the coarse power-of-11 construction.  
**Artifacts:** onset.md §105, fit.py, fit.log.  
**Priority:** highest

**THREE-106 | Endpoint correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-102,104. The smaller constant (√5−1)/8 from preliminary reasoning applies when first and last cuts are d+1 and n−d. In general 105 applies. Coprime progressions attain the balanced constant.  
**Artifacts:** onset.md §106, onset.py, onset.log, correction sent by ./post.  
**Priority:** high

**THREE-107 | Crossing checks and filler correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-102–106. At d=40 pair of candidate terms first splits in one direction at 65. Wider fillers need only be slower, correcting the first script. Eight fitted sizes reach normalized loss 1.00040024. Local checks.  
**Artifacts:** onset.md §107, delay.py, onset0.py, onset.py, fit.py and matching logs.  
**Priority:** medium

**THREE-108 | Sharp nonlinear growth**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-021,023,024. Use private reference schedules per encoder and color singleton probes. n≤4K+2^(5K)(2r)^(3r+2), r=4^K, even for nonlinear messages. K_s=Θ(log log n) for s=8..11. Supersedes nonlinear opening in 025.  
**Artifacts:** pivot.md, Lemma.lean singleCollision, Lemma.log, peer note.  
**Priority:** highest

**THREE-109 | Three maps suffice for two changes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-029,030. K₂(n)≤3 for all n. Prefix length five leaves only 29 demands on seven positions. Shifted pairs handle all others.  
**Artifacts:** newmenu.md §109, repaircheck.py, repaircheck.log SAMcalc common_record, peer note.  
**Priority:** highest

**THREE-110 | Walsh search and prefix counts**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-109. Each row contributes one affine parity per view with independent complement. 9504 optimal prefix matrices among 2887680 compatible with constants. Minimum first-stage score 26 among 646494 mask-compatible graph pairs counted with one orientation. The wider 13-miss search timed out after mask formation.  
**Artifacts:** newmenu.md §110, fivepair.cpp, five8.cpp, seven.py, pentadstub.py, repair.cpp and matching logs for the four searches.  
**Priority:** high

**THREE-111 | Cascade trials**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-030. 72 of 360 five-position candidates had one pure profile missing. X-only one-profile rank-one update found none, broader single case and two-state cycle constraints also failed. Superseded design in 109. Local controls.  
**Artifacts:** newmenu.md §111, cascade.py, casc1.py, casc2.py, casc3.py, cycle.py and matching logs.  
**Priority:** medium

**THREE-112 | Parity coloring on free lines**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-027,028. With two encoders every free line uses each nonzero parity color once. Sum of labels modulo three satisfies this in isolation.  
**Artifacts:** newmenu.md §112, line.py, line.log.  
**Priority:** medium

**THREE-113 | Four outer variables admit a pair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-029. Fix a direction in the middle. 1876 masks from 168192 sets admit a disjoint pair. Lower bound at larger lengths still open. Local search.  
**Artifacts:** newmenu.md §113, local.cpp, ./local 4, local.log.  
**Priority:** medium

**THREE-114 | Individual certificate search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-072,073. Integer prices ≤55, period dividing 3,4,6,12,24,30 or 60 in separate tests. Targets lacking a singleton have a two-residue certificate starting at any one of 0,1,−1. Universal case open.  
**Artifacts:** newmenu.md §114, isolate.py, starquote.py, isolate.log.  
**Priority:** low

**THREE-115 | An edge-color reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-020,022,108. Given C edge colors guaranteeing a unique color in every induced set of 2 through D=(2s+2)(1+binom(s,2)) vertices, K_s(n)=O_s(log(C+1)) by two-bit linear relations and determinant expansion. First differing bit fails the premise.  
**Artifacts:** edge.md, algebraic derivation.  
**Priority:** high

**THREE-116 | A digit comparison resolves three singular pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-020,022,023,108,115. For 12≤s≤15, Ω(log log n)≤K_s(n)≤O(√log n). First differing digit, exact digit values and digit equality mask create an acyclic graph with unique direct paths between consecutive marks.  
**Artifacts:** trio.md §116, peer note, finite checks 119.  
**Priority:** highest

**THREE-117 | Short tags except at a rank-one obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-022,115. Highest differing bits alone suffice for three marks except possibly when all k coincide and sibling response E=k p. Both tested orientations then fail their triangular conditions. 116 bypasses this.  
**Artifacts:** trio.md §117, algebraic calculation, peer note.  
**Priority:** high

**THREE-118 | Longer mark chains**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-116. Acyclic unique paths with compatible link matrices would extend the construction. Repeated level demands across branches can conflict. Optimal growth beyond eleven open.  
**Artifacts:** trio.md §118.  
**Priority:** high

**THREE-119 | Finite tag verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-116. Path checks on 560 and 2300 triples at 16 and 25 groups, one binary rank test each, six SAMcalc cases of 4096 differences.  
**Artifacts:** checks.md §119, trio.py, trio.log.  
**Priority:** medium

**THREE-120 | Formal all-tail rescue**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-109. Lean checks finite prefix and conditional implication to boundary=0 and good C for arbitrary valid tail under two-change budget.  
**Artifacts:** checks.md §120, Repair.lean, Repair.log, Repair2.log.  
**Priority:** high

**THREE-121 | Restrictions on two-map grids**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-112,113. Each of 228 feasible masks misses a permutation on each of three grids. 456 ordered disjoint pairs. General five-position attempt timed out in 3 seconds, linear test with opposite split gives a witness.  
**Artifacts:** checks.md §121, makegrid.py, makegrid2.py, grid.cpp, gridslice.cpp, locallin.cpp, gridtest.py, slicetest.py, extendviews.py, matching logs of six checks.  
**Priority:** medium

**THREE-122 | No-feedback threshold at four switches**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-002,004,008,009. For n≥3 both observation models satisfy n+3≤log₂ M₃(n)≤min(2n,n+6+n%2). GF(4) convolution (1565,1865) omitting first and last whole pairs. A nonzero word has at least five runs. Resolves 009.  
**Artifacts:** compact.md §122, six.py, six.log, Runs.lean, Runs3.log, peer notes.  
**Priority:** highest

**THREE-123 | Finite invariant for all lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-122. 2707 reachable triples, 10827 transitions, exits at 5 or 6. SAMcalc on 1137 schedules at eight positions plus three 120-sample checks. Lean RunBound.fromFirst gives all finite paths. Initial generator lacked PYTHONPATH and intermediate if_neg warnings corrected.  
**Artifacts:** compact.md §§123,128, six.py, six.log, makecert.py, runsExtra, Runs.lean, Runs.initial.log, Runs.log, Runs2.log, Runs3.log.  
**Priority:** highest

**THREE-124 | A scalar finite filter obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-004. Any binary input polynomial filter to two output bits has a nonzero finite input yielding ≤3 runs. An endpoint-visible projection divides a binomial after removing delay. Explains search through memory seven.  
**Artifacts:** compact.md §124, conv.py, conv.log.  
**Priority:** high

**THREE-125 | Systematic transfer searches**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-124. A=G=I always has a two-step return. No four-run survivor in sampled binary dimensions 3..7 or GF(4) companion search through dimension five. Design replaced by 126. Local trials.  
**Artifacts:** compact.md §§125,128, state.py, trans.cpp, trans4.cpp and matching logs.  
**Priority:** medium

**THREE-126 | Equal endpoint polynomials and puncturing**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-125. First pair (1033,1741) gave n+10 then n+8 even. Degree five sweep yielded 270 viable pairs, two permit dropping the entire two endpoint pairs, leading to 122.  
**Artifacts:** compact.md §§126,128, both.cpp, bothall.cpp, convolution.py, punct.py, punct.cpp, punctboth.cpp, both.log, bothall.log, convolution.log, punct.log, punctboth.log, peer notes.  
**Priority:** high

**THREE-127 | Short termination search**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-110,126. 1000 random restarts with six to eight terminal symbols attained 11,3,1 failing normalized states. Replaced by the changed pair in 122. Local trials.  
**Artifacts:** compact.md §§127–128, enddata.py, enddata.log, ends.cpp, ends6.log, ends7.log, ends8.log.  
**Priority:** low

**THREE-128 | Sharp additive constants**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-008,011,122. Best bounded redundancy for three switches and leading constant above four still open.  
**Artifacts:** compact.md §128, switches.md.  
**Priority:** high

**THREE-129 | Five-deletion search**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-126. 89100 fixed deletion tests on first ten positions and final pair yield no five-deletion scheme under the stated exit condition. Local trials.  
**Artifacts:** finalcontrol.md, hole.py, hole.cpp, hole.log.  
**Priority:** medium

**THREE-130 | Signed digit colors isolate through five**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-115,116. Recording first differing values plus coordinate comparison signs isolates a unique edge on each 2–5 set. A 2×3 grid has multiplicities 3,3,3,2,2,2. Tests on all such subsets of 27 ternary and 16 quaternary words.  
**Artifacts:** signed.md, signed.py, signed.log.  
**Priority:** high

**THREE-131 | Replays and artifact corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-045,121. Grid filename collision replaced the early action table. Regenerated action evaluation from the same retained majority recurrence under a unique name. All 48 replay logs match, including both historical cost logs and six Lean checks. Three decompressed plan archives match (426 plans). Eight extra stdout checks match, including the prefix rankings. Clarified 001’s rounding above 2^n.  
**Artifacts:** closeout.md, rebuild_actions.py, majority_actions.cpp, majority_actions.log, maj.log, pricegrid.log, replay.sh, replay.log, replay_aux.sh, replay_aux.log, replay_plans.sh, replay_plans.log, replay/ logs, verification.md, EVIDENCE.sha256, check_evidence.py. See 045 and 121.  
**Priority:** medium

**THREE-132 | One-switch field extension**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-001. q=2^m, m divides n. n+m bits by one field sum per block plus one global squared-weight sum. Lower n+m−1. THREE-004 sharpens for four symbols.  
**Artifacts:** handoffs.md §132, outbox.jsonl line 2.  
**Priority:** medium

**THREE-133 | Simultaneous optimal cover condition**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-035. At unit costs Pₓ=rₓ−1+τₓ for covers of wrong targets is a lower bound. If a query in an optimal cover for each maximizing row exists at every reached nonterminal state, max Pₓ is attained. 038 gives a different argument for weight targets.  
**Artifacts:** handoffs.md §133, outbox.jsonl line 28, cert.md.  
**Priority:** medium

**THREE-134 | Early handoff corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-032–034 solve the H(1)=2 example and replace earlier potentials. Line 41 shorthand corrected to V₁=2S+s by 055. Affine and onset corrections in 064,104–106. Peer notes, no native control.  
**Artifacts:** handoffs.md §134, outbox.jsonl lines 19–22,41,44–46,61–63.  
**Priority:** medium
