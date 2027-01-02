
**R2-FOUR-001 | R-THREE-147**  
**Status:** Unconditional  
**Summary & key equation(s):**  Monetary safety TWO-035 and FOUR-024 scaling.md lines 5–26 independently give the 120R THREE L5 conclusion. Divide by common price unit, delete constants by simulating truthful replies. Copying each paid answer t times leaves <t unused per probe, hence C(r)≤Φ(r)+Σprices by division and limit. With r=(b+1)1 and assumed Φ(1)=2c, integer excess is bounded above and ≥c since a pair can answer common probes honestly and spend all but one life each before final separation. Choose least recurring K. For h≤b all sources live so remaining money M covers every c(ri+rj−1). Slack starts K−c and adds c(Di+Dj)−price. Finite branching selects nested safe trees of unbounded height. Winning vectors are upward closed and minima finite since any infinite sequence has a nondecreasing subsequence by successive coordinate extraction (repeat a value or extract increasing). Store a minimum below actual slack, choose its winning move and round successors down. Matching one live endpoint forces next actual slack ≤M−price, hence affordability until resolution. Positive prices terminate legal histories. This bounds every excess by K, smaller values occur finitely. History supplies stopping and decoding separately. One binary separator gives K=c. Formalize slack update then matching inequality then basis strategy. SAMcalc 3.5 lean_catalog slack returned [].  
**Artifacts:** REVIEW.tsv row 1, RESULTS_INDEX.md L877, 120R THREE/CONNECTIONS.md L3–5. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-002 | THREE-026**  
**Status:** Unconditional  
**Summary & key equation(s):**  One bit for one switch 120/THREE-020 exact K₁(n)=2 by simultaneous pair and triple codes. Triple case graph search also gives a three-map all-schedule cover. first.md ONE-switch triple. For kernel columns D, a view tests independence of rows I,D,I+D according to its directions. The two listed D cover constants and complementary internal changes (smallmenu.log), so only the unique internally changed block constrains index. First-symbol clique size 2^(n+1) excludes one.  
**Artifacts:** REVIEW.tsv row 2, RESULTS_INDEX.md L153,  first.md, smallmenu.py, smallmenu.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-003 | THREE-027**  
**Status:** Unconditional  
**Summary & key equation(s):**  Encoder transversals 120/THREE-021. Exact n-bit response equivalent to one 2^n-word fiber projecting bijectively, via translates. small.md §027. Each output class injects into each 2^n view, so pigeonhole forces equality. Unique coset representatives modulo one kernel then give disjoint translates covering 4^n, each still injective by cancellation.  
**Artifacts:** REVIEW.tsv row 3, RESULTS_INDEX.md L159,  small.md.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-004 | THREE-028**  
**Status:** Unconditional  
**Summary & key equation(s):**  Two-encoder obstruction 120/THREE-027. Every candidate fiber forbids differences zero at a free position and hidden elsewhere. n=4 distance-three enumeration gives 432 sets, 216 masks, no cover. Free position forces other map to separate a clique of size 4·2^(n−1). Any weight-two difference extends with free middle or endpoint and ≤2 switches. replay/mds.py regenerated 432/216/57/min21 and no disjoint pair. Length three permits only four words.  
**Artifacts:** REVIEW.tsv row 4, RESULTS_INDEX.md L165,  small.md, mds.py, mds.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-005 | THREE-029**  
**Status:** Unconditional  
**Summary & key equation(s):**  Two changes through length six 120/THREE-028. K₂ sequence 2,2,3,3,3,3. n=6 exhausts 10816 sets with 929 masks. Affine n=7 has 38322 candidates, 36267 masks, no pair. Even n upper three. n=5 joint rescue covers 14 missing schedules. Forced keys are injective because equal keys hide differences under free first, arbitrary second, constant 2 suffix. replay/en 6 from enumerate.cpp yielded 10816/929 and none (replay/c). At even length opposite rotations cancel around wrap. Five coverage 49+36+14=99 (smallverify.log). Seven mask failure applies only to affine fibers.  
**Artifacts:** REVIEW.tsv row 5, RESULTS_INDEX.md L171,  small.md, enumerate.cpp, enumerate.log, enum6.log, twoline.cpp, twoline.log, twoline7.log, smallverify.py, smallverify.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-006 | THREE-030**  
**Status:** Unconditional  
**Summary & key equation(s):**  Odd construction obstruction 120/THREE-029. Seeded then exhaustive graph search failed for 30 pentad requirements. Restricting to 600 product masks at five also fails. Replaced by joint third graph normalized at one missing schedule. Independent rows necessary on every prefix since rank deficiency persists. pentad_exact.log ends 29 None for zero-based demands. Product restriction misses joint rescue because its kernel need not split. One tail pair cannot host two internal changes.  
**Artifacts:** REVIEW.tsv row 6, RESULTS_INDEX.md L177,  small.md, pentad.py, pentad.log, pentad_exact.py, pentad_exact.log, odd.py, odd.log, odd2.py, odd2.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-007 | THREE-041**  
**Status:** Unconditional  
**Summary & key equation(s):**  Reduction at the later peak 120/THREE-040 leaves only p single-flip alternatives to an intact group. Total ≤N+pR+b−(p−1)d. §040 gives 2g>b since v≤b/2 and v+g>b. Mixed flip costs ≥g+v−d>b−d. Satellite plus intact total lives less one added to 2d+pg+N gives N+pR+b−(p−1)d. Additional zero variants share intact responses.  
**Artifacts:** REVIEW.tsv row 7, RESULTS_INDEX.md L243,  symmetric.md §041.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-008 | THREE-042**  
**Status:** Unconditional  
**Summary & key equation(s):**  Orbit search and ordering failures 33 SAMcalc comparisons, selected optimal recurrences, 78 completed wider scans before timeout, 5375 rule-zero/formula comparisons and 900 randomized checks. Nearest-boundary ordering fails n=7,b=3 at 26 vs 25. Replaced by 120/THREE-039. wider.log has 78 rows. trial.py draws with replacement so 300 per rule counts draws. Reversal Burnside sum 5Σ((2^n+2^ceil(n/2))/2−1), n=1..10, gives 5375. greedy.log 26>25 falsifies ordering.  
**Artifacts:** REVIEW.tsv row 8, RESULTS_INDEX.md L249,  symmetric.md §042. symmetric.py, census.py, wider.py, greedy.py, trial.py, formula.py and matching .log files. No native controls.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-009 | THREE-044**  
**Status:** Unconditional  
**Summary & key equation(s):**  Switching obstruction 120/THREE-043 majority three, a≤p≤c. In addition to baseline B need min over t=0..R of max(c(2R−1)+a+pt, cR+(2a+p)R−a−(2a−p)t). Missing-a predecessor corrected. 011 vs 010 forces R z reads. Reversing after R−1 leaves both until total 2R−1 and without x the final 010 vs 110 persists. Continuing instead leaves OR with positive zero life for t<R. Substitute as+a(R−s−t)+pR+a(R−t−1); at t=R first minus second=(c−p)R−c+2a≥0 for p<2a.  
**Artifacts:** REVIEW.tsv row 9, RESULTS_INDEX.md L261,  majority.md §044, comparemaj.py, comparemaj.log, comparemaj2.py, comparemaj2.log, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-010 | THREE-046**  
**Status:** Unconditional  
**Summary & key equation(s):**  Weighted tests and correction 120/THREE-043 strict in 21 of 366 SAMcalc plans. Initial majority candidate failed 633 times. Corrected 120/THREE-044 matches all 4004 cases. Full identity price attains B when p≥2a or c≥2a+p. Compiled private replay/maj.cpp and ran both comparisons replay/a,b. 364 sorted triples times 11 budgets reproduced 633 then zero discrepancies. Added a charges previously omitted x.  
**Artifacts:** REVIEW.tsv row 10, RESULTS_INDEX.md L273,  majority.md §§046–047, same files as 043–045, no native controls.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-011 | THREE-048**  
**Status:** Unconditional  
**Summary & key equation(s):**  Exact adaptive price of weighted majority 120/THREE-044 lower attained for every triple 0<a≤p≤c, closing 120/THREE-047. Price min-max in weighted.md §048, quotient form 053. Combining 044 with 049–052 below yields equality. At p≥2a identity slope 2c when c≥2p or c+2p otherwise dominates S+c; c≥S also suffices. Otherwise decreasing and increasing lines require only adjacent clipped integers.  
**Artifacts:** REVIEW.tsv row 11, RESULTS_INDEX.md L285,  weighted.md §§048–052, majority.md §044, ../ONE/REPORT.md §§001,049, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-012 | THREE-049**  
**Status:** Unconditional  
**Summary & key equation(s):**  Safe commitment 120/THREE-048. Matched-pair reserve U, excess F, two terminal inequalities D,E≤0 pay for resolving z and then residual OR or AND. With X=0 skip cheap stage and pay p(Y+s−1) for Y positive, exactly the second bound; Y=0 too means resolved. For X>0 t expensive ones save min(t,X) cheap zeros so convex maximum at endpoints. Double flip has no more lives than either singleton it must shadow. D,E maximize first term at respective largest u since A>0.  
**Artifacts:** REVIEW.tsv row 12, RESULTS_INDEX.md L291,  weighted.md §049, invariant.py, invariant.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-013 | THREE-050**  
**Status:** Unconditional  
**Summary & key equation(s):**  Preparing the expensive bit 120/THREE-049. Read z until fixed or W<c. Inequality (5) retained through all updates, by 12 nonnegative polynomial expansions. Agreement g++ drops h and W by c in money units (h drops one), cancellation g--,M-- fixes h and raises W by β. Thus first W<c gives ch<βM−F. For T≥2 use T≤1+F/p, leaving LF coefficient bounded via Z≥0 and residual at F=p via second polynomial. Intervals cover p≤c<S because J>0. poly.log supplies expansions.  
**Artifacts:** REVIEW.tsv row 13, RESULTS_INDEX.md L297,  weighted.md §050, poly.py, poly.log, algh.py, algh.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-014 | THREE-051**  
**Status:** Unconditional  
**Summary & key equation(s):**  Mixed cheap leaders 120/THREE-049,050. Safe transitions via (1)–(6), roles exchanged at z tie. Tie h=M makes old (2) new (1), and old (1) relaxes in new (2) since h drops. Adding (5) rounded with one v to old (2) pays (3). F≥(2p−c)M gives D≤JM and W≥(c−a)M on reorientation. Forced agreement only needs second clause when m≤h−1. Cheap cancellation preserves m−h.  
**Artifacts:** REVIEW.tsv row 14, RESULTS_INDEX.md L303,  weighted.md §051, invariant.py, invariant.log, algebra.py, algebra.log, algb.py, algb.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-015 | THREE-052**  
**Status:** Unconditional  
**Summary & key equation(s):**  Opposing leaders and implementation corrections 120/THREE-051 completed via negative-margin excursion. Fixed-z evaluator corrected after seven script variants. 3000 seeded checks, explicit invariants on 2743 cases. Excursion increments below r bound each margin by r0 minus own cancellations. If z fixes, last decrement leaves smaller ≤g. Substituting u≤g saves a·dy or v'≤g saves p·dx in the displayed maxima, absorbing excess since a≤p. Fixed z leaves OR, zeros required (g−u)+,(g−v')+, ones stop at g. At most r0−1 cancellations and bounded increments between them terminate. Replaces preliminary evaluator.  
**Artifacts:** REVIEW.tsv row 15, RESULTS_INDEX.md L309,  weighted.md §052 and Search history, react.py, react2.py through react8.py with matching .log files, randommaj.py, randommaj.log, invariant. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-016 | THREE-055**  
**Status:** Unconditional  
**Summary & key equation(s):**  Recovering costs from bills 120/THREE-053. For positive sorted integer prices, S,s,t,λ recover every nonaffine triple by the three branches in quotes.md. Affines agree iff S,s agree. Among prices through 60, S,s,λ leave 59 ambiguous groups. At S=92 three pairs have disjoint joint allowance requirements for a common extra observation given the slope. Branch II minus I ratio is E(1−s/(3t+E))/t, III minus II (2s−E)/(2t), zeros merge identical boundary prices. verify.py and verify.log independently recovered 59 ambiguous groups through price 60, none retaining t.  
**Artifacts:** REVIEW.tsv row 16, RESULTS_INDEX.md L327,  quotes.md §055, inverse.py, decoder.py, disjoint.py and matching logs.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-017 | THREE-059**  
**Status:** Unconditional  
**Summary & key equation(s):**  Sharp multiplicity of slope ambiguity 120/THREE-055. For real positive sorted nonaffine triples with given S,s,λ at most three solutions. Two R roots exclude all L roots. Attained by S=92,s=12. Integer branch scans through S=400 and dyadic comparison through S=550. R roots product s(S−s)/2 and upper endpoint imply S>9s. On [9,10] normalized quadratic difference 9(z+3)^2−192(z−2) is negative at endpoints hence throughout. Beyond 10 derivative test 3(z−3)^2−16(z−2)>0 increasing, so L below R level. verify.log has multiplicity three.  
**Artifacts:** REVIEW.tsv row 17, RESULTS_INDEX.md L351,  count.md §059, fibers.py, triples.py and .log files.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-018 | THREE-061**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):**  Failed common multiple for cross pairs 120/THREE-059. P=2s(S−s)(S−2s) handles same-branch ambiguity for s>0 but P−1 fails at S=706,s=56. S=184,λ=213 has no separator through 500. Among totals through 500 with fixed S,s, b≤15 suffices within slopes. Three-quote polynomial height open. verify.log gives equal excess 2312571052 at P−1 and differing 52,82 at b=2. Same branch Vieta gives 3aa′=s(S−2s) or 2aa′=s(S−s), so 2a divides P. Cross branch lacks this identity.  
**Artifacts:** REVIEW.tsv row 18, RESULTS_INDEX.md L363,  count.md §061, groupscan.py, ambig.py, cross.py, cross2.py, matching logs. Local diagnostics, no native control.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-019 | THREE-062**  
**Status:** Unconditional  
**Summary & key equation(s):**  One last query for a finite list 120/THREE-055,053. Fixed S,s, finite nonaffine list over reals, approach simultaneous recurrence then step back one to separate all t at shared slope. Partition phase torus into mesh boxes, subtract repeated visits with arbitrarily large index gaps. At m−1 continuity gives limiting intercept −t relative to mλ, so finite equal-slope gaps persist by 055; unequal slopes diverge.  
**Artifacts:** REVIEW.tsv row 19, RESULTS_INDEX.md L369,  real.md §062.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-020 | THREE-063**  
**Status:** Unconditional  
**Summary & key equation(s):**  Finite real reconstruction 120/THREE-062,059. First positive dyadic F_b leaves at most three candidates. Exact real arithmetic and comparisons. Three attained at S=15,s=2. 7344 checks, SAMcalc separation by budget 3 in that example. First positive dyadic b implies bk≤2h and hence only first interval contributes. Capped L fixes x, free L has coefficient −3b−1, R b−3 never zero. Filter at most three then use 062. Positive slope excess ensures termination.  
**Artifacts:** REVIEW.tsv row 20, RESULTS_INDEX.md L375,  real.md §063, dyadic.py, dyadic.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-021 | THREE-064**  
**Status:** Unconditional  
**Summary & key equation(s):**  Finite stopping boundary 120/THREE-057,063. Affine bills over reals certifiable iff S≤5s. Nonaffine query count unbounded even over rationals. Corrects initial overbroad affine statement in peer note. L requires S>3s+2s and R S>4s+s. Conversely approach c=p from above on L when S>5s so any finite maximum b obeys bk≤h while limit line is affine. Hence no finite affinity certificate there.  
**Artifacts:** REVIEW.tsv row 21, RESULTS_INDEX.md L381,  real.md §064, peer clarification via ./post.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-022 | THREE-065**  
**Status:** Unconditional  
**Summary & key equation(s):**  Interval interpretation at departure 120/THREE-063. For positive real sorted prices F_n is the length of [0,nk] in intervals of length j after gaps h. At first m with F_m>0, F_m=min(j,mk−h). At m=3 R ambiguity resolved by F₄. Divide nk by period h+j, each full period contributes j then max(0,remainder−h). First crossing m=floor(h/k)+1. On R coefficient m−3 vanishes at three but j≥2y then leaves F4−F3=y.  
**Artifacts:** REVIEW.tsv row 22, RESULTS_INDEX.md L387,  horizon.md §065, classify.py, classify.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-023 | THREE-066**  
**Status:** Unconditional  
**Summary & key equation(s):**  Two more steps after departure 120/THREE-065. With S,s,m,F_m equal and m≥3, two further quotes distinguish all distinct bills. Sharp at (10,13,31),(11,19,24). Cross-branch case also holds at m=2. For m≥3 capped L cannot reach second interval at m+1. Cross tie forces k>y by (6m−2)y≤(3m+1)k+3F and F≤y (strict at two). Thus x=F+y on next tie and 2F≤x prevents L restarting while R increases.  
**Artifacts:** REVIEW.tsv row 23, RESULTS_INDEX.md L393,  horizon.md §066, classify.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-024 | THREE-067**  
**Status:** Unconditional  
**Summary & key equation(s):**  Unique longest post-departure tie 120/THREE-066. At m=2 equal outputs through 5 imply for distinct triples the scaled pair (23,42,72),(25,44,68), splitting at 7. F3 equality forces x=2e or s=19e. F4 forces 2s+x≥28e hence s≥13e. F5 needs x≥4e eliminating first case then min(x,16e)=4e. verify.log reproduces first split 16 vs 18 at seven.  
**Artifacts:** REVIEW.tsv row 24, RESULTS_INDEX.md L399,  horizon.md §067, ll.py, ll.log, horizon.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-025 | THREE-068**  
**Status:** Unconditional  
**Summary & key equation(s):**  Sharp prefix horizons 120/THREE-065–067. Positive integers of sum S. Allowance through floor((2S+2)/5) suffices and is necessary at every S≥52. Through floor((S+6)/5) under nonaffine promise, attained for S=5d−1,d≥2. For L pair kmax≥4 gives m≤1+S/10. R gives m≤4+max(0,S/5−.7w), even w≥4 with unique R and later L at four, w≥8 for two extra steps. Against affine 2S≥5p+3. verify.py checks both bounds through 56. At 5d−1 first split d+1. S≥56 construction has k=1 and affine comparator since 7s≥S.  
**Artifacts:** REVIEW.tsv row 25, RESULTS_INDEX.md L405,  horizon.md §068, horizon.py, horizon.log (small totals).. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-026 | THREE-069**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):**  Affine placeholder corrected 120/THREE-068. Formal placeholder line in prefix scan may lack a realizing triple. Initial threshold 35 fails at S=36. Actual SAMcalc minimum endpoints through S=100 put final failure at 51. Local diagnostic. verify.log directly groups realized lines only, gives 51 horizon 10 and 52–55 horizons 21,21,22,22. Reject earlier threshold 35 and formal placeholders.  
**Artifacts:** REVIEW.tsv row 26, RESULTS_INDEX.md L411,  horizon.md §069, prefix.py, prefixnon.py, horizon0.py, horizon.py and matching logs.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-027 | THREE-070**  
**Status:** Unconditional  
**Summary & key equation(s):**  Price of learning the price under f false quotes 120/THREE-053,056,058. With known integer sum bound N≥197, fixed schedule needs exactly 6f+3. Three pairs differing on disjoint residues mod 3 force 2f+1 each. For integer S≤N, N≥197, period-three pairs force 2f+1 samples per residue by splitting corruptions. verify.log confirms exceptional excess differs only at 2 mod 3 via block increment 12. First pair affine vs period three, second has α=2/3,1/3. Repeat 056 queries for sufficiency.  
**Artifacts:** REVIEW.tsv row 27, RESULTS_INDEX.md L417,  robust.md §070, mod3.py, mod3.log, SAMcalc fixed verified f=0…8.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-028 | THREE-071**  
**Status:** Unconditional  
**Summary & key equation(s):**  Unique mod-three exception 120/THREE-070. Distinct integer bills agreeing on residues 0,1 mod 3 must be (33,60,104),(39,66,92) scaled by a common positive integer. Sampled minimum defects pin down J and rotation, discriminants 313,265 exclude cross pairs. D>1 minimum defect recovers J, step unique except symmetric case or D=2 (only one unit). Cross branches require 2(z−3)(z−h)=z−1, discriminants 313,265 nonsquare. D=1 invert two linear systems, z=v would give z=5u/3 and negative w. z=w gives u=13k and v=11k.  
**Artifacts:** REVIEW.tsv row 28, RESULTS_INDEX.md L423,  robust.md §071, mod3.py, mod3.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-029 | THREE-074**  
**Status:** Unconditional  
**Summary & key equation(s):**  Hidden conic and exchange symmetry 120/THREE-053. J=2a−p,K=(2a+p−c)/2 give S=7a−2(J+K), z=λ−S=a−JK/a. The conic (7) controls joint fibers and gives a real continuum at S=28,z=4 distinguishable at V₁. Eliminate sum and product J+K=(7a−S)/2, JK=a(a−z). Then Y²=(7a−S)²−16a(a−z) giving (7). Inverse uses 33a=X−8z+7S and 4p=a+S−Y, retaining chamber tests.  
**Artifacts:** REVIEW.tsv row 29, RESULTS_INDEX.md L441,  orbit.md §074, Conic.lean.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-030 | THREE-075**  
**Status:** Unconditional  
**Summary & key equation(s):**  Uniform bound on slope multiplicity 120/THREE-074. Integer S≤N. Primitive representations split into O(τ(|H|)) classes after summing over square divisors, with O(log N) members each. log₂ M(N)≤(4+o(1)) log N/log log N. Primitive v invertible since p dividing v,h divides u. Equal root makes quotient integral and norm one. Distinct positive such units separated multiplicatively since trace integer ≥3 above unity. Polynomial coordinate and reciprocal bounds give logarithmic bins. Summing 2^ω over square divisors gives e+1 locally, constant adjustment at two.  
**Artifacts:** REVIEW.tsv row 30, RESULTS_INDEX.md L447,  orbit.md §075 equation (7), Conic.lean classUnit.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-031 | THREE-076**  
**Status:** Unconditional  
**Summary & key equation(s):**  Independent small perturbations 120/THREE-074. For fixed 0<η<1, find Ω_η(B^η) integers n in [B,2B) with private primes >B^η on n²−33. All subset products of their ratios are distinct. Small primes consume ≤2η B log B+O(B+B^η log B) via factorial and root counts. Each retained norm deletes O(B^(1−η)) others. Private prime reduction at √33=n kills one side after subset cancellation, other factors units.  
**Artifacts:** REVIEW.tsv row 31, RESULTS_INDEX.md L453,  orbit.md §076, Conic.lean generator and normMul.. No local control_outcome returned.  
**Priority:** highest


**R2-FOUR-032 | THREE-077**  
**Status:** Unconditional  
**Summary & key equation(s):**  Sharp information order 120/THREE-074–076. For integer prices, log₂ M(N)=Θ(log N/log log N), normalized liminf ≥1/2. λ=8S/7 common, V₁ alone separates construction. Leading constant resolved by THREE-084. Subset log motion O(k/B) stays on positive arc where s=(S−Y−3a)/4 decreases strictly. D clears factors and 132 inverse denominators, log S≤2k log k/η+O(k) giving liminf ≥1/2.  
**Artifacts:** REVIEW.tsv row 32, RESULTS_INDEX.md L459,  orbit.md §077.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-033 | THREE-078**  
**Status:** Unconditional  
**Summary & key equation(s):**  12 bits in one quote 120/THREE-077. 4096-row SAMcalc quote plan with 282-bit S and common λ. Minimal sets ((1,),). Independent SAMcalc 3.5 replay/orbit.py with verify.py rate and direct b=0,1 formulas in orbit.check reproduces 4096 choices and single separating column 1. Uniform entropy log2(4096)=12.  
**Artifacts:** REVIEW.tsv row 33, RESULTS_INDEX.md L465,  orbit.md §078, orbit.py, orbit.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-034 | THREE-079**  
**Status:** Unconditional  
**Summary & key equation(s):**  Conic Lean checks 120/THREE-074–076. Five Lean theorems checking the transform, norm law, generator and class unit after divisibility. Conic.lean and Conic.log MajorityPrice.forward, backward, normMul, generator, classUnit use propext, Classical.choice, Quot.sound. Expansion (n²+33)²−33(2n)²=(n²−33)² checks generator. Scope excludes counting.  
**Artifacts:** REVIEW.tsv row 34, RESULTS_INDEX.md L471,  REPORT.md §079, Conic.lean, Conic.log, LEAN_INDEX.md.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-035 | THREE-080**  
**Status:** Unconditional  
**Summary & key equation(s):**  Difference labels sharpen the entropy upper bound 120/THREE-075. Difference norm divisible by d². Prime-power labels modulo divisor F of H truncated near N² distinguish each dyadic bin. At most 2L/G+O(L/G²) bits for L=log N,G=log L. Same-bin difference norm strictly below |H|. Equal truncated valuations force p^e divisibility via complementary factor, inert case strips p² and ramified terms have opposite parity. Since d² divides difference and gcd≤64, threshold suffices. Exponents above exp(log²L) cost O(L/log²L); remaining product before last ≤O(N²), yielding leading two via divisor estimate.  
**Artifacts:** REVIEW.tsv row 35, RESULTS_INDEX.md L477,  sharp.md §080.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-036 | THREE-081**  
**Status:** Unconditional  
**Summary & key equation(s):**  Supply of small primes 120/THREE-076,080. For quadratic character mod 33, summatory convolution with one yields twice the sum log p/p over positive-character primes up to x equal to log x+O(1). Hence k usable primes of size O(k log k). Character signs cancel under reciprocity. Hyperbola split errors O(√x) via bounded periods. Convolution weights 1+χ(j) from log factors, error √x ΣΛ(j)/√j=O(x). Subtract split-prime sum at x/C with log C exceeding bounded errors to get Ω(x/log x), hence kth O(k log k).  
**Artifacts:** REVIEW.tsv row 36, RESULTS_INDEX.md L483,  sharp.md §081.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-037 | ONE-116**  
**Status:** Unconditional  
**Summary & key equation(s):**  Intercept without large lives 120/ONE-113. Slope-preserving recursion plus x=1 constant option computes F independent of onset in state count. Fix hardest separator price p. Splitting probes strictly reduce outside mass, and lower slope children vanish after subtracting px. A constant p separator persists in every surviving p-child so their offsets descend to limits. Thus running minimum starts at V(1)−p and never dips below min(start,B∞). M=1 gives zero.  
**Artifacts:** REVIEW.tsv row 37, RESULTS_INDEX.md L691,  REPORT.md §ONE-116. weightedtail.md §116, intercept.py, peer post. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-038 | ONE-117**  
**Status:** Unconditional  
**Summary & key equation(s):**  Tail verification 120/ONE-112–116. 250 seeded tables and twelve onset examples. Global and local gap bounds and recursion match. intercept.log 250 numeric rows zero column 3/4 differences by awk. Independent onset family ε=1 gives min(x,p(M−1)), matching localgap.log final plateau 36 for M=5,p=9.  
**Artifacts:** REVIEW.tsv row 38, RESULTS_INDEX.md L697,  REPORT.md §ONE-117. weightedtail.py, localgap.py, intercept.py, matching logs. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-039 | ONE-118**  
**Status:** Unconditional  
**Summary & key equation(s):**  Pair excess stabilizes sharply 120/ONE-109,086. Two distinct labels at x,y. Excess H over pair satisfies L≤H≤max(L,M−min(x,y)). Equality on zero, ones and unit vectors. Opposite anchors force x+y−1. Retrying makes H nonincreasing separately. 119–120 imply stabilization when min≥M−L. In unit-vector family each coordinate needed once and x total hits needed against A, hence H=max(M−x,0) independently of y.  
**Artifacts:** REVIEW.tsv row 39, RESULTS_INDEX.md L703,  REPORT.md §ONE-118. pairtail.md §118, peer posts. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-040 | ONE-119**  
**Status:** Unconditional  
**Summary & key equation(s):**  Negative reply price recurrence 120/ONE-118. Minimum pair excess via edge values or questions at reply price matches minus one. Ignore negative self, exclude nonnegative self. One probe minus lost anchor lives equals matches−1. At smallest minimizing sum a nonnegative self-loop contradicts minimality or value. Negative loops spend both and contribute L−1 at sufficiently large anchors, so cannot be sole worst reply. Edges via 109.  
**Artifacts:** REVIEW.tsv row 40, RESULTS_INDEX.md L709,  REPORT.md §ONE-119. pairtail.md §119. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-041 | ONE-120**  
**Status:** Unconditional  
**Summary & key equation(s):**  Finite pair bound 120/ONE-119,109. Induct on other lives then x+y, matching both spends one outsider, matching neither saves one. With s=1 spend outside and keep k; s=0 spend outside and lose ≤1 from k; s=−1 cancels k drop. For k=1 and killed anchor either another anchor life or outsider spent so sum bound gives M−1, with both killed clamp at zero. Edge induction uses outside mass M+1.  
**Artifacts:** REVIEW.tsv row 41, RESULTS_INDEX.md L715,  REPORT.md §ONE-120. pairtail.md §120. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-042 | ONE-121**  
**Status:** Unconditional  
**Summary & key equation(s):**  Maximum over separating signatures 120/ONE-119. L maximum within signatures. Third-symbol groups zero. Edge-only shortcut disproved 3 versus 2. While signatures differ a separating probe splits outsiders at nonpositive charge. Third-symbol group can repeat that separator, anchor replies each spend one outsider life per row and third-symbol self-loop costs −1. Counterexample coordinate three distinguishes both outsiders from both anchors at +1 twice, beating edges 3.  
**Artifacts:** REVIEW.tsv row 42, RESULTS_INDEX.md L721,  REPORT.md §ONE-121. pairtail.md §121, pairstrong.log, corrected handoff. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-043 | ONE-122**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):**  Pair grid checks 120/ONE-118–121. All 300 grids obey sharp bound. Sum shortcut fails in 175. Edge-only assertion stopped first diagnostic. pairstrong.log pass 175 36 extends pairtail.log pass 91 20. Sum replacement already fails in 118 unit-vector family at x=1,y=M since L=0 but H=M−1. Thus full diagonal M necessary.  
**Artifacts:** REVIEW.tsv row 43, RESULTS_INDEX.md L727,  REPORT.md §ONE-122. pairtail.py, pairtail.log, pairedge.py, pairedge.log, pairstrong.py, pairstrong.log. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-044 | ONE-123**  
**Status:** Unconditional  
**Summary & key equation(s):**  Capped savings equivalence 120/ONE-109,086. Nonconstant unit task, D=sum−1−V. D≥t iff capped lives at t also save t. Plateau above D, doubling search. D monotone by retry. ONE-109 gives D(t)≥min(t,D∞) per coordinate so cap iterates. Applying t=d+1 and d when positive pins plateau. First failed doubled threshold ≤2(d+1).  
**Artifacts:** REVIEW.tsv row 44, RESULTS_INDEX.md L733,  REPORT.md §ONE-123. savings.md §123, peer posts. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-045 | ONE-124**  
**Status:** Unconditional  
**Summary & key equation(s):**  Lean cap certificate 120/ONE-123,088. removeLife budget max(B−1,M−1), capSavings iff for simultaneous reductions retaining t and total ≥t+1. Cap.lean sumPlan, removeLife and Savings.lean capSavings (WeightedObservation, logs propext Classical.choice Quot.sound). Constant outside reply free or spend one outside unit preserving C+1≥M after decrement. Reduced C=sum−1−t nonnegative by room and ≥M−1 since changed life ≥t.  
**Artifacts:** REVIEW.tsv row 45, RESULTS_INDEX.md L739,  REPORT.md §ONE-124. Cap.lean, Cap.log, Savings.lean, Savings.log, checkcap.sh, checksavings.sh. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-046 | ONE-125**  
**Status:** Unconditional  
**Summary & key equation(s):**  Any number of large allowances 120/ONE-123,118. H=V−Σx+1, infimum L. H≤max(L,M−min x) even if L is minus infinity. Full price iff truthful depth n−1. D=M−H. For k minimum anchor, every threshold ≤k agrees with every larger vector by capping, hence D≥min(k,sup D) including infinite supremum. t=1 reduces full-price question to truthful profile.  
**Artifacts:** REVIEW.tsv row 46, RESULTS_INDEX.md L745,  REPORT.md §ONE-125. savings.md §125. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-047 | ONE-141**  
**Status:** Unconditional  
**Summary & key equation(s):**  Compressed singleton action 120/ONE-081,086. At maximum price, singleton optimum allows one life descent preserving deficit and nesting optimal starts. Some optimal action ordinary or compressed to one. Singleton common child loses p only. Isolated child trades one extra p against one less on every other row via 081. Descend while all optima special with p>1. Equal deficits at endpoints force equality on intermediate restorations by retry. Support unchanged. Two rows use cheapest separator directly.  
**Artifacts:** REVIEW.tsv row 47, RESULTS_INDEX.md L841,  REPORT.md §ONE-141. jump.md §141. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-048 | ONE-142**  
**Status:** Unconditional  
**Summary & key equation(s):**  Charged branch count 120/ONE-128,141. Before target T fewer than 2T charged life losses. Generating series at .63 gives <5·56^T profiles when n≤2T+1. k≥2 losses pay K(k−1)≥δk/2; free singleton kills compressed row. Total paid losses <2T. At z=.63 factor (2+1/.37)²/.63²<56 and prefactor <5. Unit thresholds ≤t.  
**Artifacts:** REVIEW.tsv row 48, RESULTS_INDEX.md L847,  REPORT.md §ONE-142. jump.md §142, peer post. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-049 | ONE-143**  
**Status:** Unconditional  
**Summary & key equation(s):**  Compressed search checks 120/ONE-141. SAMcalc 1000 tables, 2000 comparisons including weighted prices. jump.py seed 140 uses residual R−r, budget R−1 restoring r lives. 1000×2 assertions before pass 1000 in jump.log. At d=0 both thresholds coincide, so counts are comparisons. At trial 900 saving 25 admits 25 only.  
**Artifacts:** REVIEW.tsv row 49, RESULTS_INDEX.md L853,  REPORT.md §ONE-143. jump.py, jump.log. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-050 | ONE-144**  
**Status:** Unconditional  
**Summary & key equation(s):**  Weighted parameter algorithm 120/ONE-128,135. Positive rational prices, T=ceil(t/δ). Saving decision in f(T) times polynomial input via bounded row reduction. Merge identical answers by maximum life since compatibility sets nested. Subtract K times removed mass from requested saving. Cap by 128 then 145–147 bound rows and hence residual product by T alone. Keep K even after projection.  
**Artifacts:** REVIEW.tsv row 50, RESULTS_INDEX.md L859,  REPORT.md §ONE-144. wk.md §144, weightedkernel.py. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-051 | ONE-145**  
**Status:** Unconditional  
**Summary & key equation(s):**  Default prefix and core 120/ONE-133,135. At n>3T immediate cases or core mass ≤3T−3. Prefix ending with 2T+1 through 3T survivors suffices. Cheap mass below T plus endpoints exhausted by <T disjoint life pairs gives ≤3T−3 core. Remaining default hit sets outside are singleton or empty. First crossing 3T deletes ≤T rows from ≥3T+1. Nondefaults spend ≥T+1. Early resolution extends by distinct words with residual budget covered.  
**Artifacts:** REVIEW.tsv row 51, RESULTS_INDEX.md L865,  REPORT.md §ONE-145. wk.md §145. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-052 | ONE-146**  
**Status:** Unconditional  
**Summary & key equation(s):**  Labeled representative selection 120/ONE-145. Types from life and private answer partitions. 6T representatives plus terminal label witnesses. Outside types encode capped life and equality partitions including default. For ≤3T final slots preassign scarce labels first then greedy choices have ≤3T−1 exclusions. Same-core labels copied directly. A never-hit word unique by distinctness.  
**Artifacts:** REVIEW.tsv row 52, RESULTS_INDEX.md L871,  REPORT.md §ONE-146. wk.md §146, weightedkernel.py. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-053 | ONE-147**  
**Status:** Unconditional  
**Summary & key equation(s):**  Cost-preserving deletion 120/ONE-145–146. Retain terminal rows and core-spending owners. Dead copies have no core effect and cost K per life. Reverse lift uses dead pattern donor. At most 3T survivors plus <3T private owners spending core. Permuting inside types moves both sets to retained rows. Deleted probes then cost K per deleted life. Reverse uses dead uncharged donor among 6T to clear each omitted copy without touching surviving core.  
**Artifacts:** REVIEW.tsv row 53, RESULTS_INDEX.md L877,  REPORT.md §ONE-147. wk.md §147, peer handoff. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-054 | ONE-148**  
**Status:** Unconditional  
**Summary & key equation(s):**  Representative tests 120/ONE-144–147. 154 comparisons pass incl 32 reductions. 300→13,19,37 reduction examples. Preliminary suite superseded. wkcheck.log recomputation by route and predicate compared to threshold. Last two 15→14 both give 10≥2. weightedkernel.log 13,19,37 correspond to 6T+1 on 300 rows. wkbase superseded.  
**Artifacts:** REVIEW.tsv row 54, RESULTS_INDEX.md L883,  REPORT.md §ONE-148. weightedkernel.py, weightedkernel.log, wkcheck.py, wkcheck.log, wkbase.py, wkbase.log. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-055 | ONE-149**  
**Status:** Unconditional  
**Summary & key equation(s):**  Fast weighted savings decision 120/ONE-144–147. Rational prices, savings t, T=ceil(t/δ). Time 2^O(T log(T+1)) times polynomial input. Using 151–152, 6T−(T+2)−(3T−3−R)≥R permits distinct donor substitutions. O(T²) coupled candidates fill O(T) slots, label partitions and residuals cost T^O(T). Pure slots via matching, owner hits commute, core DP and continuation bounded by (T+1)^O(T).  
**Artifacts:** REVIEW.tsv row 55, RESULTS_INDEX.md L889,  REPORT.md §ONE-149. fastwk.md §149, fastwk.py. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-056 | ONE-150**  
**Status:** Unconditional  
**Summary & key equation(s):**  Outsider stopping rule 120/ONE-145. Stop with T+2 outsiders. Every nondefault pays for success until then. Default removes ≤1 outsider. At T+2 nondefault loses ≥T+1, hence guaranteed threshold. Extension can target all but one never-hit row. Direct case ≤T+2+3T−3<4T rows.  
**Artifacts:** REVIEW.tsv row 56, RESULTS_INDEX.md L895,  REPORT.md §ONE-150. fastwk.md §150. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-057 | THREE-116**  
**Status:** Unconditional  
**Summary & key equation(s):**  A digit comparison resolves three singular pairs 120/THREE-020,022,023,108,115. For 12≤s≤15, Ω(log log n)≤K_s(n)≤O(√log n). First differing digit, exact digit values and digit equality mask create an acyclic graph with unique direct paths between consecutive marks. H irreversibly changes its digit and L cannot repeat without H. B→intermediate→C requires C share B at L, but H then requires equality while intermediate must carry A. A no incoming and C sink, so broadcast vanishes then eliminate C,B,A. Bounded active colors give union bound O(log(b·2^(3b)))=O(b) tables. Lower via 108.  
**Artifacts:** REVIEW.tsv row 57, RESULTS_INDEX.md L693,  trio.md §116, peer note, finite checks 119.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-058 | THREE-117**  
**Status:** Unconditional  
**Summary & key equation(s):**  Short tags except at a rank-one obstruction 120/THREE-022,115. Highest differing bits alone suffice for three marks except possibly when all k coincide and sibling response E=k p. Both tested orientations then fail their triangular conditions. 116 bypasses this. Orient C matching A first. If pC≠pA choose row pCU=0 freely; otherwise both rows r with rkB=1 must map to pC, forcing E=kB pC. Reverse orientation tests columns, forcing kC=kA and E=kC pB. Equal nonzero rank-one matrices over F2 force kB=kC. Only these two triangular designs excluded.  
**Artifacts:** REVIEW.tsv row 58, RESULTS_INDEX.md L699,  trio.md §117, algebraic calculation, peer note.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-059 | THREE-119**  
**Status:** Unconditional  
**Summary & key equation(s):**  Finite tag verification 120/THREE-116. Path checks on 560 and 2300 triples at 16 and 25 groups, one binary rank test each, six SAMcalc cases of 4096 differences. replay/trio.py matches trio.check to trio.log. Edge q=1,2 uses low set bit of next mark and injects prior direction. Packed two-bit outputs on each input generator undergo XOR pivot elimination, nonzero new pivots certify full rank. 560+2300 masks and six SAMcalc 4096-row cases.  
**Artifacts:** REVIEW.tsv row 59, RESULTS_INDEX.md L711,  checks.md §119, trio.py, trio.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-060 | THREE-122**  
**Status:** Unconditional  
**Summary & key equation(s):**  No-feedback threshold at four switches 120/THREE-002,004,008,009. For n≥3 both observation models satisfy n+3≤log₂ M₃(n)≤min(2n,n+6+n%2). GF(4) convolution (1565,1865) omitting first and last whole pairs. A nonzero word has at least five runs. Resolves 009. Nonzero input exits by fourth trailing zero after skipping initial loops. invariant.py confirms ≥5 runs there, monotone thereafter. Kernel injective and coset costs 2(n−k)=n+6, odd tail adds two. Clique 4³·2^(n−3), growth at four relies on 008.  
**Artifacts:** REVIEW.tsv row 60, RESULTS_INDEX.md L729,  compact.md §122, six.py, six.log, Runs.lean, Runs3.log, peer notes.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-061 | THREE-123**  
**Status:** Unconditional  
**Summary & key equation(s):**  Finite invariant for all lengths 120/THREE-122. 2707 reachable triples, 10827 transitions, exits at 5 or 6. SAMcalc on 1137 schedules at eight positions plus three 120-sample checks. Lean RunBound.fromFirst gives all finite paths. Initial generator lacked PYTHONPATH and intermediate if_neg warnings corrected. Independent GF4 update invariant.py and invariant.check reach 2707 states, 10827 edges and 15/9 exits at 5/6. n=8 schedules 3Σ C(7,j)2^j for j≤3 gives 1137. Runs3.log RunBound.fromFirst checks paths, generator interpretation separate. Initial PYTHONPATH issue superseded.  
**Artifacts:** REVIEW.tsv row 61, RESULTS_INDEX.md L735,  compact.md §§123,128, six.py, six.log, makecert.py, runsExtra, Runs.lean, Runs.initial.log, Runs.log, Runs2.log, Runs3.log.. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-062 | ONE-196**  
**Status:** Unconditional  
**Summary & key equation(s):**  Growing substitution budget 120/ONE-179,193. Retaining successful rounds per candidate bounds waste by 3fL, clean verification by r(√(2A)+L), A=n/6. Retain successes by candidate. Each restart consumes a fresh lie on acquisition or rejection; false successes require fresh lies too. At most 3fL waste. Fill earliest blocks, Z=qL+d gives excess d(L−d)/2 above quadratic lower bound. L=A^1/4 makes overhead o(r√A) and 2/r vanishes jointly.  
**Artifacts:** REVIEW.tsv row 62, RESULTS_INDEX.md L1171,  REPORT.md §ONE-196. noisyquote.md §196. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-063 | ONE-197**  
**Status:** Unconditional  
**Summary & key equation(s):**  Certificate enumeration 120/ONE-193. 43,705 vectors L=2…9, h=1…7 each distinguished in supplied sum class. replay/cert.py output cert.check exactly matches cert.log. For each vector keyed by sum compare sampled suffix sums with every same-sum response by frequency one. Σ binomial(L+h,h)=43705.  
**Artifacts:** REVIEW.tsv row 63, RESULTS_INDEX.md L1177,  REPORT.md §ONE-197. cert.py, cert.log, noisyquote.md §197. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-064 | ONE-198**  
**Status:** Unconditional  
**Summary & key equation(s):**  Nonuniform gains polynomial factor 120/ONE-174–177,184,199–201. Uniform M₁∼P₄, arbitrary M between (2^(−1/6)−o(1))P₃ and P₃, ratio Θ(n^(1/12)). By 200 ratio u^(−1/6) gives n^(1/12). 199 plus typical g in 201 gives exp(−log(2)/6) fraction. 207 below sharpens upper. Uniform shift via 184 fixed cost vanishes.  
**Artifacts:** REVIEW.tsv row 64, RESULTS_INDEX.md L1183,  REPORT.md §ONE-198. compress.md §198. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-065 | ONE-199**  
**Status:** Unconditional  
**Summary & key equation(s):**  Compress adjacent indices 120/ONE-170,176. One weighted hub realizes p parts h and q parts h+1 on 3((2h+1)p+(2h+3)q)+1 rows. Total base mass 2n with common tail nR using padding. K and m equal parity. At odd R<K/m hit mR distinct triangles leaving K−mR spares, else distribute pairs up to R. At even R all allocations even. No odd scale strictly between 2h+1 and 2h+3 so positive parts add. Four padding triangles absorb pairs preserving parity and balance.  
**Artifacts:** REVIEW.tsv row 65, RESULTS_INDEX.md L1189,  REPORT.md §ONE-199. compress.md §199. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-066 | ONE-200**  
**Status:** Unconditional  
**Summary & key equation(s):**  Exact partition asymptotics 120/ONE-177. P_b∼Γ(α)6^(α−1/2)u^α exp(π√n/3)/(2√(2π)√(πA)), α=1+b/6, A=π²/36, u=√(A/n), b=3,4. Subtract truncated negative log and apply Stirling gives power α−1/2. Fourier width u^(3/2) yields 1/(2√πA) with A inside radical, cubic error O(√u). Away from six arcs geometric cancellation is exponential. Slack kills nonzero resonances by O(u), contributes 1/u in count. Net power α.  
**Artifacts:** REVIEW.tsv row 66, RESULTS_INDEX.md L1195,  REPORT.md §ONE-200. compress.md §200. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-067 | ONE-204**  
**Status:** Unconditional  
**Summary & key equation(s):**  Strict cardinality descent 120/ONE-203 hypotheses. Different largest maximizing deletions A,B at increasing odd scales above plateau satisfy card(B)<card(A) by charging touched components and restored vertices. A∪B strictly larger if T nonempty. Equality in its old score would violate maximal deletion cardinality even at tie, so gain <R a(T). Each touched component loses ≤1 count, restored components ≤|Y|. Thus 2|T|≤2a(T)<|T|+|Y|. T empty gives proper inclusion.  
**Artifacts:** REVIEW.tsv row 67, RESULTS_INDEX.md L1219,  REPORT.md §ONE-204. crossing.md §204. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-068 | ONE-207**  
**Status:** Unconditional  
**Summary & key equation(s):**  Exact nonuniform entropy factor 120/ONE-198–202,208–211. M∼2^(−1/6)P₃, M₁∼P₄, resolving 202. Every realization W+g≤n+9 for n≥9, sufficient W+g≤n−16 for large n. 208 and 211 sandwich realizable vectors between W+g≤n−16 and ≤n+9. Occupation start recurrence p(1−a_prev) integrates to log(2)/6. Exponential concentration survives slack conditioning probability order u^1.5. Shifting n by −c/u gives ratio e^(−c), hence 2^(−1/6). Uniform via 184.  
**Artifacts:** REVIEW.tsv row 68, RESULTS_INDEX.md L1237,  REPORT.md §ONE-207. fullfactor.md §207. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-069 | ONE-208**  
**Status:** Unconditional  
**Summary & key equation(s):**  Potential for signed deletions 120/ONE-165,171. Maximize signed support among maximizers. p_R=min over U⊆A of card(U)+floor(Q_A(A∖U)/R). p₃≤card(A₁), p strictly falls on line changes thereafter. Signed reversals F,K unmarked together lose ≤t old components hence RΔ≤t. Local parity and maximal signed support give RD_T≥Σq′+t. Thus 0≤2D≤y. At R=1 take U=A so Q=0,y≤u,Q′≤1.5u giving p3≤|A| even with reversals. Later y=0 forces t=Δ=D=0 and same slope. For y≥1 charge Z≥R(y0+Δ)−t to Q, hence k+u≥D and Q′≤R(k+u+1−y+D)+y−1. y=1 forces D=t=Δ=0,k+u≥1. Else D≤y/2 and (R−1)(y−1)>(R−2)D imply strict floor drop.  
**Artifacts:** REVIEW.tsv row 69, RESULTS_INDEX.md L1243,  REPORT.md §ONE-208. fullfactor.md §208–210. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-070 | ONE-211**  
**Status:** Unconditional  
**Summary & key equation(s):**  Near exact row complexity 120/ONE-175,199–201,205,208. At most four extra affine lines, so g≤card(A₁)+9. W+g≤n+9 for arbitrary positive base lives n≥9. Potential pays ≤|A1| changes after initial transition. Each of four added affine lines dominates convex envelope on an interval, adding ≤2 changes. Thus g≤|A1|+9 by 205. Initial unreserved odd components need ≥3 vertices (unequal pair improves signed support); if overridden, W≤9,g≤1 within n+9.  
**Artifacts:** REVIEW.tsv row 70, RESULTS_INDEX.md L1261,  REPORT.md §ONE-211. fullfactor.md §211. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-071 | ONE-212**  
**Status:** Unconditional  
**Summary & key equation(s):**  Potential checks 120/ONE-208. 2130 comparisons through R=11, 11 selected line changes, 426 graphs. replay/potential.py reproduced potential.check 2130 11. 7 sizes ×60 plus six hubs times five transitions. Assertion at R=3 uses initial cardinality, later subtracts line-change indicator.  
**Artifacts:** REVIEW.tsv row 71, RESULTS_INDEX.md L1267,  REPORT.md §ONE-212. potential.py, potential.log, fullfactor.md §212. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-072 | ONE-218**  
**Status:** Unconditional  
**Summary & key equation(s):**  Lean potential arithmetic 120/ONE-209–210,215–216. SignedPrice.strictStep, firstStep and lastGroup checked from displayed integer premises. Initial path miss corrected. Potential_path.log shell path failed. Potential.lean and Potential.log SignedPrice.strictStep uses integer bounds of 210 to force k′<k+u, firstStep uses u>0 and 3k′≤1.5u, lastGroup splits D=0 or x<K. All report propext Classical.choice Quot.sound. Graph premises external.  
**Artifacts:** REVIEW.tsv row 72, RESULTS_INDEX.md L1303,  REPORT.md §ONE-218. Potential.lean, Potential.log, Potential_path.log. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-073 | ONE-219**  
**Status:** Unconditional  
**Summary & key equation(s):**  One fixed menu stores full leading entropy 120/ONE-174,199,200,220. log M_fixed=π√n/3+O(n^(1/4)), even fixing base mass 2n in the lower construction. 220 realizes P3 at n−30n^.75 under one incidence matrix and mass 2n. Square-root loss equals 30n^.75 divided by sum of square roots, O(n^.25). Upper via unrestricted 198 and 200.  
**Artifacts:** REVIEW.tsv row 73, RESULTS_INDEX.md L1309,  REPORT.md §ONE-219. fixedmenu.md §219. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-074 | ONE-220**  
**Status:** Unconditional  
**Summary & key equation(s):**  Nested hub compiler 120/ONE-170,199. Blocks with private leaves and suffix triangle neighborhoods realize all W≤n−30n^(3/4) for sufficiently large n, common tail nR. Prefix deletion certifies matching. Rounding loses <B√n triangles, hardware loses 2l+O(B) rows, within slack. Saturating private leaves leaves mR extra hits. Deleting prefix hubs cancels unit cost via exposed leaves, and later hubs cannot touch prefix so odd triangle count forces Σ(K−mR). Even scales pair perfectly. Padding adds pairs to 2n without parity changes.  
**Artifacts:** REVIEW.tsv row 74, RESULTS_INDEX.md L1315,  REPORT.md §ONE-220. fixedmenu.md §220. No local control_outcome returned.  
**Priority:** highest

**R2-FOUR-075 | Finite count reconciliation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** REVIEW.tsv rows 8,10,17,18. THREE-042,046,059,061 finite scans and sampling counts as in REPORT.md additional finite checks. No native control_outcome returned.  
**Artifacts:** extra.py, extra.log, THREE/weightcheck.log, REPORT.md.  
**Priority:** high

**R2-FOUR-076 | Open extensions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** REVIEW.tsv rows 1,18,27. Other rates, polynomial three-quote height and optimal adaptive corrupted price recovery remain separate questions.  
**Artifacts:** CONNECTIONS.md synthesis, THREE/count.md §061, THREE/robust.md §072. No control_outcome returned.  
**Priority:** medium
