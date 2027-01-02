**ONE-001 | Weighted sensitive source**  
**Status:** Unconditional  
**Summary & key equation(s):** Repeatable table with one sensitive star, b substitutions, increasing costs. Adaptive (b+1)Sₙ+b max(cᵢ−Sᵢ₋₁), fixed (2b+1)Sₙ. Includes OR and parity.  
**Artifacts:** REPORT.md §ONE-001. prices.py, prices.log  
**Priority:** highest

**ONE-002 | Initial prices**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001 binary product checks, 235 agreements.  
**Artifacts:** REPORT.md §ONE-002. prices.py, prices.log  
**Priority:** medium

**ONE-003 | Discovery adapter**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** GEN3_RESULT_DISCOVER failed field validation, no control declared.  
**Artifacts:** REPORT.md §ONE-003. menu.txt, retain.json, retain.submitted.json, retained.json key ONE_RETAIN FAILED  
**Priority:** medium

**ONE-004 | Residual price**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/ONE-001 on full products to arbitrary consistent histories. Decreasing costs, active gaps g≤r, tie flags z. Cost Σcz+max_k[r cₖ+Σ_{j≤k}cⱼ(r+1−gⱼ−zⱼ)].  
**Artifacts:** REPORT.md §ONE-004. residual.py, residual.log  
**Priority:** highest

**ONE-005 | Residual enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004 binary active gaps, 1191 agreements.  
**Artifacts:** REPORT.md §ONE-005. residual.py, residual.log  
**Priority:** medium

**ONE-006 | Forced action price**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004 full product. Every active tie is optimal. Unique leader j costs max(V,max_{k<j} Fₖ+cⱼ). Inactive queries add their cost.  
**Artifacts:** REPORT.md §ONE-006. opening.py, opening.log  
**Priority:** highest

**ONE-007 | Forced action checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-006 binary grid, 3345 actions agree.  
**Artifacts:** REPORT.md §ONE-007. opening.py, opening.log  
**Priority:** medium

**ONE-008 | Prefix conjecture superseded by ONE-006**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-006 costs (6,3,2), r=2, gaps one. Forced prices (26,27,26) refute prefix. Mathematical counterexample, no engine control.  
**Artifacts:** REPORT.md §ONE-008. hole.py, hole.log  
**Priority:** high

**ONE-009 | Feedback delay**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004 simplex argument. Product reconstruction with arbitrary mandatory opening counts m costs maxₖ Bₖ with prefix counts max(m,b+1), pivot max(m,2b+1), suffix max(m,1). Supersedes restricted m≤b+1 handoff.  
**Artifacts:** REPORT.md §ONE-009. batch.py, longbatch.py, allbatch.py  
**Priority:** highest

**ONE-010 | Batch checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-009 overlapping grids 2496,342,12963 comparisons all agree.  
**Artifacts:** REPORT.md §ONE-010. batch.log, longbatch.log, allbatch.log and matching .py files  
**Priority:** high

**ONE-011 | One feedback encodes subset sum**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001 product, b=1. Exact two-round cost 2C+min_L max(L,a−L), L subset sums excluding one maximum a. At a=2T equality to 2C+T decides subset target T.  
**Artifacts:** REPORT.md §ONE-011. subset2.py, subset2.log  
**Priority:** highest

**ONE-012 | Concentrated dissent**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004 fixed continuation needs 2r+1−g on active coordinates. Unanimity and ≤n single-column patterns price any two-round opening. Equal prices attain adaptive optimum.  
**Artifacts:** REPORT.md §ONE-012. twoverify.py, twoverify.log  
**Priority:** highest

**ONE-013 | Two-round grids**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-012 agrees in 856 weighted cases. 123/195 grids strict premium. 455 corrected subset agreements.  
**Artifacts:** REPORT.md §ONE-013. twoverify.py, twoverify.log, rounds.py, rounds.log, subset2.py, subset2.log  
**Priority:** high

**ONE-014 | Skipped vote accounting fault**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 226/455 mismatches from omitted required vote, superseded by 120/ONE-013.  
**Artifacts:** REPORT.md §ONE-014. subset.py, subset.log, REPORT.md §ONE-013  
**Priority:** medium

**ONE-015 | Ordered partitions**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-011 b=1, R rounds, premium over 2C minimizes maximum last-group sum and earlier price less later sums.  
**Artifacts:** REPORT.md §ONE-015. partitions.py, partitions.log  
**Priority:** high

**ONE-016 | Sharp feedback depth**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001,004,015 product n≥2 b≥1. All prices achieve minimax in n+b−1 rounds, powers of two require that depth.  
**Artifacts:** REPORT.md §ONE-016. latency.py, latency.log  
**Priority:** highest

**ONE-017 | Round checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-016 five binary searches return depths 2,3,4,3,4. ONE-015 evaluated on 1045 grids.  
**Artifacts:** REPORT.md §ONE-017. latency.py, latency.log, partitions.py, partitions.log  
**Priority:** high

**ONE-018 | Reverse greedy depth**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-015 one error. Maximize final subset sum ≤M, then absorb all prices ≤M+accumulated sum at each reverse round.  
**Artifacts:** REPORT.md §ONE-018. greedy.py, greedy.log  
**Priority:** highest

**ONE-019 | Power price curve**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-018 one error and powers of two, premium over 2C equals 2^(n−R) for 2≤R≤n.  
**Artifacts:** REPORT.md §ONE-019. greedy.py, greedy.log  
**Priority:** highest

**ONE-020 | Premium boundaries**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-018,019 greedy matches 1045 enumeration boundaries and 66 powers cases.  
**Artifacts:** REPORT.md §ONE-020. greedy.py, greedy.log, partitions.log  
**Priority:** medium

**ONE-021 | Exact feedback transition**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001,012 two independent sensors a≥c, b≥1. For budget (2b+1)a+c+S iterate k'=min(K,1+floor((S+(a−2c)b+2ck)/a)) to K=max(0,b−floor(S/c)). Between adaptive and fixed endpoints depth max(2,iterations+1) below fixed.  
**Artifacts:** REPORT.md §ONE-021. ratio.md, ratio.py, ratio.log  
**Priority:** highest

**ONE-022 | Resonant price ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-021 at adaptive optimum equal costs take two rounds, ratio two takes b+1, every other fixed unequal ratio Θ(log(b+1)). At ratio two normalized slack S satisfies b≤S+(R−1)(1+floor(S/2)) for R≥2.  
**Artifacts:** REPORT.md §ONE-022. ratio.md, depths_check.py, depths_check.log  
**Priority:** highest

**ONE-023 | Binary feedback search**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-021 and 022 agree on 560 endpoint-bounded price tests and 119 additional slack checks with overlapping ranges.  
**Artifacts:** REPORT.md §ONE-023. depth.py, depth.log, ratio.py, ratio.log, depths_check.py, depths_check.log  
**Priority:** high

**ONE-024 | Feedback trichotomy**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001,012,016,025–027. Fixed product prices, gaps Δᵢ=cᵢ−tail. Uniform depth 2, tied maximum b+1 to b+n−1, remaining nonuniform Θ(log(b+1)).  
**Artifacts:** REPORT.md §ONE-024. trichotomy.md, stages.py, stages.log  
**Priority:** highest

**ONE-025 | Geometric stage funding**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024 advance h=min(r+1,k+1+floor((k(P−Δ)+(r−k)(P−Q))/a)), P≥Q bound current and future gaps.  
**Artifacts:** REPORT.md §ONE-025. trichotomy.md, stages.py  
**Priority:** highest

**ONE-026 | Tight prefix switch**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004,024 maximum before end. h≤k+1+(b−k)(M−H)/a for tail maximum H.  
**Artifacts:** REPORT.md §ONE-026. trichotomy.md  
**Priority:** highest

**ONE-027 | Cheapest unique pivot**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024 nonuniform last unique maximum. Forced h≤1+k(T+M)/a until k≥b(a−M)/T.  
**Artifacts:** REPORT.md §ONE-027. trichotomy.md  
**Priority:** high

**ONE-028 | Stage checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-025, 3640 stage cases and 154 SAMcalc comparisons with ONE-001. Eight scaling examples.  
**Artifacts:** REPORT.md §ONE-028. stages.py, stages.log  
**Priority:** medium

**ONE-029 | Uniform depth with extra budget**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024,030,031 fixed nonuniform product prices. For x=b/(1+E), depth Θ(1+x) for tied maximal gap, Θ(1+log(1+x)) for unique.  
**Artifacts:** REPORT.md §ONE-029. slack.md  
**Priority:** highest

**ONE-030 | Exact staircase**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004,025,026 tied maximal gaps. Sum maximizing prices except last into L. At fixed extra E depth/b tends to 1/(1+floor(E/L)). Replaces provisional constant remainder for varying E with logarithmic upper remainder.  
**Artifacts:** REPORT.md §ONE-030. slack.md  
**Priority:** highest

**ONE-031 | Budget recurrences**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-025–027 affine progress inequalities and per-stage slack allocation derive 029 uniformly in E.  
**Artifacts:** REPORT.md §ONE-031. slack.md  
**Priority:** high

**ONE-032 | Three-column rounds**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-023,030 binary gap enumeration, 90 finite price-depth points satisfy lower bound.  
**Artifacts:** REPORT.md §ONE-032. slack.py, slack.log, stages.py  
**Priority:** medium

**ONE-033 | Uniform staircase theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-030,031 tied maximal gaps. w=1+floor(E/L). R=b/w+O_c(1) uniformly in b and E. Improves logarithmic upper remainder.  
**Artifacts:** REPORT.md §ONE-033. reserve.md, reserve.py, reserve.log  
**Priority:** highest

**ONE-034 | Reserve arithmetic and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-033 checks 224 schedules. Tentative logarithmic necessity argument superseded because kδ funds the suffix.  
**Artifacts:** REPORT.md §ONE-034. reserve.md, reserve.py, reserve.log, stages.py  
**Priority:** high

**ONE-035 | Leading logarithmic rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024,031 nonuniform unique maximum. X=1+b/(1+E), depth log_λ X+O_c(1+ln(1+ln X)), factors in report.  
**Artifacts:** REPORT.md §ONE-035. rate_theorem.md, rates.py  
**Priority:** highest

**ONE-036 | Every expensive prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-027 generalized to all j pricier than pivot. h≤1+E/cⱼ+k(Tⱼ+M)/cⱼ until linear threshold.  
**Artifacts:** REPORT.md §ONE-036. rate_theorem.md  
**Priority:** high

**ONE-037 | Tail-induced log log**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-030,033 dominant first gap. q=(T+H)/a, γ=L/(T+H). R=[ln X+γ ln(1+ln X)]/ln(1/q)+O_c(1).  
**Artifacts:** REPORT.md §ONE-037. rate_theorem.md  
**Priority:** highest

**ONE-038 | Passing savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-035 reserve η=1/(2+ln X) of available slack and dissent saving. Logarithms telescope.  
**Artifacts:** REPORT.md §ONE-038. rate_theorem.md  
**Priority:** high

**ONE-039 | Factor grid**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-035 factor tests 1015 lists, 119 adaptive endpoints agree with 001.  
**Artifacts:** REPORT.md §ONE-039. rates.py, rates.log, stages.py  
**Priority:** medium

**ONE-040 | Full logarithmic law**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-035,037,041–042 unique maximum gap. Least factor λ of multiplicity m, γ=m−1 plus pivot fraction if minimal. R=[ln X+γ ln(1+ln X)]/ln λ+O_c(1), X=1+b/(1+E).  
**Artifacts:** REPORT.md §ONE-040. full_rate.md  
**Priority:** highest

**ONE-041 | Weighted tail reserves**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-040 construction. Horizon t admits b/(1+E) up to small constant times λ^t/(1+t)^γ. Equal factors yield power sum.  
**Artifacts:** REPORT.md §ONE-041. full_rate.md  
**Priority:** highest

**ONE-042 | Prepaid continuation lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-036,037,040–041. Forced slower growth after excess prepayment ensures positive fraction of rounds available for lower recurrence. Matching capacity upper bound.  
**Artifacts:** REPORT.md §ONE-042. full_rate.md  
**Priority:** highest

**ONE-043 | Unbounded correction exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-040 prepend 5/3 times first price and rescale families with repeated 3/2. Arbitrarily large integer and half-integer γ.  
**Artifacts:** REPORT.md §ONE-043. full_rate.md, resonance.log  
**Priority:** high

**ONE-044 | Factor classification and repair**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-040,043 15688 lists, 1449 positive γ. Replaced ineligible tied example with (20,12,9,3).  
**Artifacts:** REPORT.md §ONE-044. resonance_initial.py, resonance_initial.log, resonance.py, resonance.log, rates.py, stages.py  
**Priority:** medium

**ONE-045 | Redundant adaptive sensor**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001 weighted occupancy, exactly one occupied among n. Removing the costliest singleton preserves adaptive price (b+1)S+b max_{i<n}(cᵢ−sum earlier).  
**Artifacts:** REPORT.md §ONE-045. single.md, singles2.log  
**Priority:** highest

**ONE-046 | Strict fixed benefit**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-045 fixed savings b max(0,S−cₙ) from costliest sensor.  
**Artifacts:** REPORT.md §ONE-046. single.md, singles2.log  
**Priority:** high

**ONE-047 | Two failed extensions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/FOUR-019 threshold extension gives 6 vs slope 7 for (2,3,3). Missing cheaper votes in preliminary finite rule caused 42 failures, superseded by 045. No native control declaration.  
**Artifacts:** REPORT.md §ONE-047. ../FOUR/REPORT.md §FOUR-019, single.md, singles.py, singles.log  
**Priority:** high

**ONE-048 | Singleton grid**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-045–046 agree on 615 cases, SAMcalc adaptive full and deleted, fixed full.  
**Artifacts:** REPORT.md §ONE-048. singles2.py, singles2.log  
**Priority:** medium

**ONE-049 | Unequal life star**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001,045 star with center z+1, leaves x positive and increasing costs. Price Σcx+max_i(cᵢz−Σ_{j<i}cⱼmin(xⱼ,z)). Supersedes cheapest-probe handoff with recentering.  
**Artifacts:** REPORT.md §ONE-049. residual_star.md, star.py, star.log, lives.log  
**Priority:** highest

**ONE-050 | Costliest sensor essential**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049 three sites a<b≤c, lives (1,y,1), y≥b/(b−a). Price by+min(a,c−b) versus by+a. Sweep dominance for c_n≥sum others.  
**Artifacts:** REPORT.md §ONE-050. residual_star.md, test3.log  
**Priority:** high

**ONE-051 | Integer bend**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-026 recurrence, 120/ONE-049. Closed evaluation via clipped adjacent integers at y−1−h/d.  
**Artifacts:** REPORT.md §ONE-051. ../FOUR/REPORT.md §FOUR-026–027, residual_star.md, kink.py  
**Priority:** high

**ONE-052 | Unequal grid and failed guesses**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-049–051. 4480 stars, 4375 triples, 455000 Bellman checks. Failed first elimination and candidate formulas superseded by 051. No declared native controls.  
**Artifacts:** REPORT.md §ONE-052. residual_star.md, lives.py, star.py, test3.py, explore.py, explore2.py, explore3.py, bell.py, bell2.py, kink.py and matching logs, explore.log, explore2.log, explore3.log, kink.log  
**Priority:** high

**ONE-053 | Every sensor necessary**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049,050 costs (2,3,4) lives (1,3,1) price 10 vs deletions 13,12,11. 59 strict cases across 8855 overlapping comparisons.  
**Artifacts:** REPORT.md §ONE-053. omit.py, omit.log, lives.log, test3.log  
**Priority:** high

**ONE-054 | Costliest first or omitted**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-049 conjecture V=min(star_n, cost starting n). Resolved by 057. No failures on stated grids and 500 random draws.  
**Artifacts:** REPORT.md §ONE-054. top.md, top.py, top.log, stress.py, stress.log  
**Priority:** highest

**ONE-055 | Shift and rotation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-030 shift implies negative worst at ≥2 lives. Rotation under smaller-state hypothesis and one-life relabeling.  
**Artifacts:** REPORT.md §ONE-055. top.md, shift.py, shift.log, lip.py, lip.log, ../FOUR/REPORT.md §FOUR-030  
**Priority:** high

**ONE-056 | Single remaining boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-054,055 and 120/FOUR-032 leave only second-costliest one life, negative child nonstrict. Resolved by 057. 728000 candidate recurrence checks.  
**Artifacts:** REPORT.md §ONE-056. frontier.py, frontier.log, ../FOUR/REPORT.md §FOUR-032  
**Priority:** highest

**ONE-057 | Costliest first theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049–056 and 120/FOUR-030,032. General singleton V=min(star_n,cₙ+max(V(N),V(P))). Strict positive branch forces all n negatives. Long leaves cost less in total than second-highest price. Resolves 054,056.  
**Artifacts:** REPORT.md §ONE-057. closure.md, ../FOUR/REPORT.md §FOUR-030,032, 2091-second handoff  
**Priority:** highest

**ONE-058 | Linear-memory solver**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-057 sorted prefix DP O(n² max r) operations, O(max r) memory. 8855 agreements.  
**Artifacts:** REPORT.md §ONE-058. closure.md, singleton_dp.py, singleton_dp.log, omit.py, lives.log, test3.log  
**Priority:** highest

**ONE-059 | Weighted quantile stopping**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-058 U=max(A(τ),max_{j<τ}min(A(j),D(j))) with τ first time remaining price sum ≤top. 8855 matches.  
**Artifacts:** REPORT.md §ONE-059. jump.md, jump.py, jump.log, star.py, omit.py  
**Priority:** highest

**ONE-060 | Integral homogeneous singleton price**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-057–059,120/FOUR-024. Φ=min(S*,qm+max(Aτ,Φprev)), Φ−q≤V≤Φ, slope integral for integral inputs. Sharp distinct prices (2,3,4), lives (2,6,1).  
**Artifacts:** REPORT.md §ONE-060. envelope.md, endpoints.py, envelope.log  
**Priority:** highest

**ONE-061 | Depletion inequality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-060. For s≤τ, qs+Φ(r(s))≤max(Aτ,Φ(r)) by a conditional derivative bound for savings.  
**Artifacts:** REPORT.md §ONE-061. envelope.md, endpoints.py, endpoints.log  
**Priority:** highest

**ONE-062 | One-query approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-059,061. Induction comparing first and terminal continuation values gives 0≤Φ−V≤q.  
**Artifacts:** REPORT.md §ONE-062. envelope.md, envelope.py, envelope.log  
**Priority:** highest

**ONE-063 | Scaling and transient checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-060–062. 40000 endpoint profiles, 8855 finite bounds, 21 ray checks. Initial changes 911, later changes 7 on separate grids. Eventual constancy resolved by 120/FOUR-038–039.  
**Artifacts:** REPORT.md §ONE-063. endpoints.py, envelope.py, defect.py, offsets.py, randomoffset.py and matching logs, ../FOUR/REPORT.md §§FOUR-038–039, ../FOUR/late.log, defect.log, offsets.log, randomoffset.log  
**Priority:** high

**ONE-064 | Price-only deletion criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-045,049,055,058. Maximum price q always dispensable iff q≥sum C of others or others uniform.  
**Artifacts:** REPORT.md §ONE-064. benefit.md, gain.py  
**Priority:** highest

**ONE-065 | Peak savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-064 peak over lives ≤R at (R,…,R,1). G_R=max(0,min(Rd+M−q,C−q+G_{R−1})), d=p−M. First useful R=2+floor((q−p)/d) when q<C,d>0.  
**Artifacts:** REPORT.md §ONE-065. benefit.md, gain.py  
**Priority:** highest

**ONE-066 | Peak comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-065 bounded 8855 grid entries and attained 4851 peaks. Simultaneous essentiality distinct question.  
**Artifacts:** REPORT.md §ONE-066. gain.py, gain.log, omit.py, singleton_dp.py, star.py  
**Priority:** high

**ONE-067 | Simultaneous essentiality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049,057,064. Some profile needs every sensor iff strictly cheaper prices are nonuniform and total exceeds highest price q.  
**Artifacts:** REPORT.md §ONE-067. simultaneous.md, essential_check.log  
**Priority:** highest

**ONE-068 | Two long lives**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-067 witnesses by long cheapest and long strictly submaximal site, all other lives one.  
**Artifacts:** REPORT.md §ONE-068. simultaneous.md, essential_check.py  
**Priority:** high

**ONE-069 | Longest tied site dispensable**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-057,064 negative side of 067 by induction on total top lives. Supersedes attempted T dominance.  
**Artifacts:** REPORT.md §ONE-069. simultaneous.md  
**Priority:** highest

**ONE-070 | Witness census and correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-067–069. 574 witnesses, 343 negative lists with 108513 comparisons. T dominance fails (1,5,6,6) lives (1,1,4,4) 42 vs 44. No engine control.  
**Artifacts:** REPORT.md §ONE-070. essential.py, essential.log, essential_check.py, essential_check.log, simultaneous.md  
**Priority:** high

**ONE-071 | Finite versus linear essentiality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-060,067 three price levels a<p<q multiplicities h,m,l and q<ha+mp. Bounded best deletion exactly at q=mp and p≥(h+1)a, otherwise simultaneous linear savings.  
**Artifacts:** REPORT.md §ONE-071. three_levels.md, levels.log  
**Priority:** highest

**ONE-072 | Omission savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049,061. If full savings beat longest q deletion, they are at most H from strictly cheaper sites.  
**Artifacts:** REPORT.md §ONE-072. three_levels.md  
**Priority:** high

**ONE-073 | Bounded pair of deletions**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-071–072 exceptional equality case. Either shortest p or longest q preserves slope and loses ≤q.  
**Artifacts:** REPORT.md §ONE-073. three_levels.md  
**Priority:** high

**ONE-074 | Scaled witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-071 construct integer profiles with every deletion gap linear via Y=4(ha+mp+1).  
**Artifacts:** REPORT.md §ONE-074. three_levels.md, levels.py  
**Priority:** high

**ONE-075 | Witness checks and repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-074 first Y failed at (1,4,4,4,5), corrected 2673 strict and 3136 bounded checks. No declared engine control.  
**Artifacts:** REPORT.md §ONE-075. linear.py, levels_initial.py, levels.py and matching logs  
**Priority:** medium

**ONE-076 | Exact deletion loss classification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-067,071–072. Price-only scan separates universally free deletion, sharp finite maximum q−cⱼ+D and linear loss. Suffix and gap conditions in report.  
**Artifacts:** REPORT.md §ONE-076. deletion_law.md, all_levels.py  
**Priority:** highest

**ONE-077 | Two candidates for bounded loss**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-060,072,076. Longest top or shortest balanced-suffix life preserves leading price. First increment of star premium ≥cⱼ−D.  
**Artifacts:** REPORT.md §ONE-077. deletion_law.md  
**Priority:** highest

**ONE-078 | Exact maximum attained**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-076–077 witness lives X=y+q,y=q²+2,Y=(q+1)(X+1),1 attain q−cⱼ+D.  
**Artifacts:** REPORT.md §ONE-078. deletion_law.md, exactgap.py, exactgap.log  
**Priority:** highest

**ONE-079 | Universal linear witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-076 if scan fails after free test, scaled short and long life vector separates all deletions by positive linear growth.  
**Artifacts:** REPORT.md §ONE-079. deletion_law.md, all_levels.log  
**Priority:** highest

**ONE-080 | Full price census and correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-076–079. 24300 lists, 38 exact maxima. Earlier double count failed on (1,2,4,5,9), superseded by 076. No native declaration.  
**Artifacts:** REPORT.md §ONE-080. levels_bad_suffix.py, levels_bad_suffix.log, all_levels.py, all_levels.log, bestgap.py, bestgap.log, exactgap.py, exactgap.log  
**Priority:** high

**ONE-081 | Lean policy repair**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-030,120/ONE-055,065. Arbitrary target pair-sum transfer, negative worst singleton and one-life price increment. Checked in Lean.  
**Artifacts:** REPORT.md §ONE-081. transfer.md, Lemma.lean, Lemma.log, Singleton.lean, Singleton.log  
**Priority:** highest

**ONE-082 | OR and identity coincide**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049 star center vs all leaves has same remaining cost as full identity at every positive life vector.  
**Artifacts:** REPORT.md §ONE-082. transfer.md, or_shift.py, or_shift.log  
**Priority:** high

**ONE-083 | Output-class transfers fail**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-081,082. Opposite pairs alone fail 3→4. Total-gain weighted OR fails 4d+3→5d+3. Mathematical controls only.  
**Artifacts:** REPORT.md §ONE-083. transfer.md, color.py, color.log, or_shift.log  
**Priority:** high

**ONE-084 | First grid missed weighted failure**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-083 initial 1995 comparisons missed ordered leaf lives (3,1), expanded OR grid 18304 verified exact agreements with ONE-082.  
**Artifacts:** REPORT.md §ONE-084. color.py, color.log, or_shift.py, or_shift.log, star.py  
**Priority:** medium

**ONE-085 | Universal unit-price transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-081–083 arbitrary finite alphabets, nonconstant target, fixed signed change for every positive base. Nonincrease iff all gains in one class and every outsider loses their sum or more.  
**Artifacts:** REPORT.md §ONE-085. unit_transfer.md, Unit.lean  
**Priority:** highest

**ONE-086 | Retry and prune**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-081,085. One life increase costs ≤K, outside decrement saves ≥m down to zero. Unit-price classTransfer verified.  
**Artifacts:** REPORT.md §ONE-086. Unit.lean, Unit.log, Unit_base.lean, Unit_base.log  
**Priority:** highest

**ONE-087 | Private-symbol lower construction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-082,085 k-site separating star core and extra symbols, R≥2L gives kR−1 original price. Positive total core change forces increase.  
**Artifacts:** REPORT.md §ONE-087. unit_transfer.md, retry.py  
**Priority:** highest

**ONE-088 | Transfer checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-086–087. Four Lean declarations, nine tag profiles, 500 ternary simultaneous transfers, no failures.  
**Artifacts:** REPORT.md §ONE-088. Unit.lean, Unit.log, retry.py, retry.log  
**Priority:** high

**ONE-089 | Sharp binary price sensitivity**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-086,090,091 binary identity n≥3. Maximum signed price change equals largest subset sum over subsets size ≥3. Nonincrease iff largest three changes sum ≤0.  
**Artifacts:** REPORT.md §ONE-089. binary_law.md, Prune.lean, sharp.log  
**Priority:** highest

**ONE-090 | Triple pruning**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-081 Plan. At least three survivors, pointwise decrease saves minimum sum of decreases on a triple. Lean checked.  
**Artifacts:** REPORT.md §ONE-090. Binary.lean, Binary.log, Prune.lean, Prune.log  
**Priority:** highest

**ONE-091 | Binary core attainment**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049,089. All-ones outsider rows on k−1 core probes, private binary isolation probes, core lives sufficiently large. Achieves exact signed maximum.  
**Artifacts:** REPORT.md §ONE-091. binary_law.md, sharp.py  
**Priority:** highest

**ONE-092 | Binary sensitivity checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-089–091. 3000 seeded comparisons and 46 signed profiles matched. Five Lean declarations.  
**Artifacts:** REPORT.md §ONE-092. triple.py, triple.log, sharp.py, sharp.log, Prune.lean, Prune.log  
**Priority:** high

**ONE-093 | Three labels defeat triple pruning**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-089 extension. Five sites 7→8, six and seven 8→9, four none in 150000 seeded trials. Superseded by 094.  
**Artifacts:** REPORT.md §ONE-093. fan.md, strata.cpp, strata4.cpp, strata5.cpp, strata6.cpp, strata.log, strata4.log, strata5.log, strata6.log, simplify.py, simplify.log  
**Priority:** high

**ONE-094 | All-but-one cover with a third label**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-090,093. A,B,Cᵢ table in fan.md. V=x−1+max(y+M,⌈S/(m−1)⌉) by repeated first question and integer schedule.  
**Artifacts:** REPORT.md §ONE-094. fan.md §094  
**Priority:** highest

**ONE-095 | Unbounded increase preserving best triple**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-094,086. (+2d,−d,…) gives d−floor(d/(m−1)) increase and reaches upper d when m>d+1. Pruning alone saves d+floor(d/(m−1)).  
**Artifacts:** REPORT.md §ONE-095. fan.md §095, peer post  
**Priority:** highest

**ONE-096 | Cover formula verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-094. 150 grid and 300 seeded SAMcalc checks agree.  
**Artifacts:** REPORT.md §ONE-096. triangle.py, triangle.log, fan.py, fan.log  
**Priority:** high

**ONE-097 | Sharp signed singleton law**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-089,095. At least three labels, gain g on singleton, losses d elsewhere. Binary unit price maximum increase g−t with t minimum pair loss and within-class subset sum divided by subset size minus one rounded down.  
**Artifacts:** REPORT.md §ONE-097. fan2.md §097  
**Priority:** highest

**ONE-098 | Deletion via omissions**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-090,086. On transition to two labels N≥wᵢ+t and Σ(t−dᵢ)₊≤t permit simultaneous t deletions on singleton path.  
**Artifacts:** REPORT.md §ONE-098. fan2.md §098  
**Priority:** highest

**ONE-099 | Extremizers for all loss vectors**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-091,094. Pair star or subset cover plus grouped outsiders attains g−t.  
**Artifacts:** REPORT.md §ONE-099. fan2.md §099  
**Priority:** highest

**ONE-100 | Signed singleton checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-097. 1500 seeded binary tables satisfy sharp upper.  
**Artifacts:** REPORT.md §ONE-100. signedfan.py, signedfan.log  
**Priority:** high

**ONE-101 | Gain within the sole repeated label**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-098,091. With ≥3 labels and singleton outside classes, maximum increase g minus least loss sum on two other rows including an outsider. Protect A hits on outsider path.  
**Artifacts:** REPORT.md §ONE-101. reverse.md §101, reverse.py, reverse.log  
**Priority:** highest

**ONE-102 | Grouped gains and two labels**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-086,091. At least two gains confined to one class or one gain on two-label task, maximum G minus least outside loss via star or direct label bit.  
**Artifacts:** REPORT.md §ONE-102. reverse.md §102  
**Priority:** high

**ONE-103 | Multiplicity on both sides**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-097,101. Mixed omission and pair criterion conjectured, refuted by 104–105. 600 and 2000 checks, C++ 8→9 at (2,3,1), no increase on 250000 trials at (3,2,1).  
**Artifacts:** REPORT.md §ONE-103. reverse.md §103, reverse.py, reverse.log, grouped.py, grouped.log, group.cpp, group.log, group2.cpp, group2.log  
**Priority:** high

**ONE-104 | Triangle law across two repeated labels**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-094,103. Six questions with labels 0,0,1,1,2. For x>3z+b exact V=x−1+max(z+b,ceil(3z/2)).  
**Artifacts:** REPORT.md §ONE-104. mixed.md §104, mixedcheck.py, mixedcheck.log  
**Priority:** highest

**ONE-105 | Mixed conjecture falsified**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-104. z=4d,b=d+1, gain 2d, losses d, increase ceil(d/2). Smaller example 10→11.  
**Artifacts:** REPORT.md §ONE-105. mixed.md §105, mixed.log, peer posts  
**Priority:** highest

**ONE-106 | Two-label transition fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-103. Local test fails 6→5,6→5,8→7. Positive-profile lifts unsuccessful, 1→0 lifts work. Superseded by 107.  
**Artifacts:** REPORT.md §ONE-106. mixed.md §106, transition.cpp, tr4.log, tr5.log, tr6.log, lift.py, lift2.py, ghost.py and corresponding logs, lift.log, lift2.log, ghost.log  
**Priority:** medium

**ONE-107 | Five-site search**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-103,106. Random 250000 miss. Mask 1366 found 10→9. SAMcalc checks x=1…11 and 20 large profiles.  
**Artifacts:** REPORT.md §ONE-107. mixed.md §107, loss.cpp, loss.log, all5.cpp, all5.log, mixed.py, mixed.log, mixedcheck.py, mixedcheck.log  
**Priority:** high

**ONE-108 | Terminal discrepancy correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-104. Tail heuristic 3 instead of 4. Corrected terminal branch suggests ceiling. Question 1 opening fails, replaced by 6.  
**Artifacts:** REPORT.md §ONE-108. mixed.md §108, tailprice.py, tailprice.log, tail2.py, tail2.log, peer posts  
**Priority:** high

**ONE-109 | Directional price game**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-086,108. Unit cost, any alphabet. max(V0,x+F)≤V≤max(M−1,x+F) by charging replies matching A and terminal cover.  
**Artifacts:** REPORT.md §ONE-109. direction.md §109  
**Priority:** highest

**ONE-110 | Sharp tail onset**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-109,090. Constant probes handled at x=1 by pair and retained constant. Threshold M−1−F attained by m-row star plus all ones.  
**Artifacts:** REPORT.md §ONE-110. direction.md §110, peer post  
**Priority:** highest

**ONE-111 | Lower envelope need not suffice**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-109. 500 checks pass, 20 strict lower bounds including binary trial 104 cost 7 versus 6.  
**Artifacts:** REPORT.md §ONE-111. direction.py, direction.log  
**Priority:** high

**ONE-112 | Hardest-pair tail slope**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-109. Arbitrary positive prices and labels. V=px+F from x≥1+K(M−1)/δ, p maximum cheapest opponent separator, δ nearest distance to a distinct price or zero.  
**Artifacts:** REPORT.md §ONE-112. weightedtail.md §112, peer post  
**Priority:** highest

**ONE-113 | Constant probes collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-081. W=V−px lies in [0,K(M−1)]. From x≥2 W=min(B,Wprev+c−p). Splits stabilize by induction.  
**Artifacts:** REPORT.md §ONE-113. weightedtail.md §113  
**Priority:** highest

**ONE-114 | Gap controls onset**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-113. F−W≤max(0,K(M−1)−δ(x−1)). Local gap replaces global minimum.  
**Artifacts:** REPORT.md §ONE-114. weightedtail.md §114  
**Priority:** highest

**ONE-115 | Near-sharp delayed onset**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-112. M unit-life leaves, singleton price p, shared ε surcharge. V=min(p(x+M−1),(p+ε)x).  
**Artifacts:** REPORT.md §ONE-115. weightedtail.md §115, localgap.log  
**Priority:** high

**ONE-116 | Intercept without large lives**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-113. Slope-preserving recursion plus x=1 constant option computes F independent of onset in state count.  
**Artifacts:** REPORT.md §ONE-116. weightedtail.md §116, intercept.py, peer post  
**Priority:** highest

**ONE-117 | Tail verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-112–116. 250 seeded tables and twelve onset examples. Global and local gap bounds and recursion match.  
**Artifacts:** REPORT.md §ONE-117. weightedtail.py, localgap.py, intercept.py, matching logs  
**Priority:** high

**ONE-118 | Pair excess stabilizes sharply**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-109,086. Two distinct labels at x,y. Excess H over pair satisfies L≤H≤max(L,M−min(x,y)). Equality on zero, ones and unit vectors.  
**Artifacts:** REPORT.md §ONE-118. pairtail.md §118, peer posts  
**Priority:** highest

**ONE-119 | Negative reply price recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-118. Minimum pair excess via edge values or questions at reply price matches minus one. Ignore negative self, exclude nonnegative self.  
**Artifacts:** REPORT.md §ONE-119. pairtail.md §119  
**Priority:** highest

**ONE-120 | Finite pair bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-119,109. Induct on other lives then x+y, matching both spends one outsider, matching neither saves one.  
**Artifacts:** REPORT.md §ONE-120. pairtail.md §120  
**Priority:** high

**ONE-121 | Maximum over separating signatures**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-119. L maximum within signatures. Third-symbol groups zero. Edge-only shortcut disproved 3 versus 2.  
**Artifacts:** REPORT.md §ONE-121. pairtail.md §121, pairstrong.log, corrected handoff  
**Priority:** highest

**ONE-122 | Pair grid checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-118–121. All 300 grids obey sharp bound. Sum shortcut fails in 175. Edge-only assertion stopped first diagnostic.  
**Artifacts:** REPORT.md §ONE-122. pairtail.py, pairtail.log, pairedge.py, pairedge.log, pairstrong.py, pairstrong.log  
**Priority:** high

**ONE-123 | Capped savings equivalence**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-109,086. Nonconstant unit task, D=sum−1−V. D≥t iff capped lives at t also save t. Plateau above D, doubling search.  
**Artifacts:** REPORT.md §ONE-123. savings.md §123, peer posts  
**Priority:** highest

**ONE-124 | Lean cap certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-123,088. removeLife budget max(B−1,M−1), capSavings iff for simultaneous reductions retaining t and total ≥t+1.  
**Artifacts:** REPORT.md §ONE-124. Cap.lean, Cap.log, Savings.lean, Savings.log, checkcap.sh, checksavings.sh  
**Priority:** highest

**ONE-125 | Any number of large allowances**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-123,118. H=V−Σx+1, infimum L. H≤max(L,M−min x) even if L is minus infinity. Full price iff truthful depth n−1.  
**Artifacts:** REPORT.md §ONE-125. savings.md §125  
**Priority:** highest

**ONE-126 | Truthful saving scales**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-086, FOUR handoff 5267. D(r)≥min(r)·D(ones) by threshold repetition. Resolves uniform question.  
**Artifacts:** REPORT.md §ONE-126. savings.md §126  
**Priority:** high

**ONE-127 | Cap checks and corrected budgets**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-124. Inference and insufficient budget arguments corrected. SAMcalc 500 profiles passed.  
**Artifacts:** REPORT.md §ONE-127. cap.py, cap.log, Cap_failed.lean, Cap_failed.log, Savings_failed.lean, Savings_failed.log, successors Cap.lean and Savings.lean  
**Priority:** high

**ONE-128 | Row-specific weighted savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-123. D_K≥t iff capped at ceil(t/δᵢ), gap from maximum to largest strictly lower cheapest opponent separation or zero.  
**Artifacts:** REPORT.md §ONE-128. wcap.md §128, peer posts  
**Priority:** highest

**ONE-129 | Weighted deletion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-113,124. V(x,v)≤max(0,V(x+1,v)−K,K(M−1)+(K−δₚ)x).  
**Artifacts:** REPORT.md §ONE-129. wcap.md §129, WeightedCap.lean for common gap  
**Priority:** highest

**ONE-130 | Sharpness and benchmark failure**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-115,128. Pair savings δx attain the cap. Using maximum cheapest separator as benchmark instead gives decreasing savings max(0,p(M−1)−εx).  
**Artifacts:** REPORT.md §ONE-130. wcap.md §130  
**Priority:** high

**ONE-131 | Weighted cap evidence**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-128–129. Lean common natural price gap. SAMcalc 500 row-specific tests, 439 have strict local improvement.  
**Artifacts:** REPORT.md §ONE-131. WeightedCap.lean, WeightedCap.log, checkweighted.sh, WeightedSavings.lean, WeightedSavings.log, checkws.sh, wcap.py, wcap.log  
**Priority:** highest

**ONE-132 | Static price near full cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-123, TWO-047. n≥2t+2, D≥t iff static default cover plus reserve saves t. Exact price below saving floor((n−2)/2).  
**Artifacts:** REPORT.md §ONE-132. kernel.md §132, peer post  
**Priority:** highest

**ONE-133 | Ordering the cover**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-132. After j default probes saving h<t current largest hits m≥2 satisfy m+j≤t+1 unless immediate success. Singleton finish.  
**Artifacts:** REPORT.md §ONE-133. kernel.md §133  
**Priority:** highest

**ONE-134 | Sharp source threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-132. At 2t+1 sources disjoint pairs and singleton menu give t static versus t+1 actual cost for t≥2. t=1 majority reversal.  
**Artifacts:** REPORT.md §ONE-134. kernel.md §134, kernelcheck.log  
**Priority:** high

**ONE-135 | Parameter algorithm for savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-123,132. Capacitated matching leaves core mass <2t, clipped demand states <4^t times polynomial for n≥2t+2. Otherwise residual state count ≤(t+1)^(2t+1).  
**Artifacts:** REPORT.md §ONE-135. kernel.md §135, kernel.py  
**Priority:** highest

**ONE-136 | Majority reversal and checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-134,135. 210 agreements and five boundary values. First row matching replaced by life pairing. t=1 expectation corrected.  
**Artifacts:** REPORT.md §ONE-136. kernelcheck.py, kernelcheck.log, kernel_before.log  
**Priority:** high

**ONE-137 | Signed static comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/TWO-047, ONE-132. At least two gaining labels. ΔP≤G−d by reserve switch. ΔV same bound if new savings below floor((n−2)/2). Unrestricted case unresolved here.  
**Artifacts:** REPORT.md §ONE-137. staticgain.md, handoff to TWO  
**Priority:** high

**ONE-138 | Structure of possible signed failures**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-137, TWO-047. Minimal counterexample by gain sum must have one-label dissent among gains for every probe by charging k−1 against d.  
**Artifacts:** REPORT.md §ONE-138. obstruction.md §138  
**Priority:** high

**ONE-139 | Prepayment and extinction obstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-138,086. Off-default can preserve largest gain. Extinction prevents retry, absent center to one life costs m. Unrestricted signed comparison open.  
**Artifacts:** REPORT.md §ONE-139. obstruction.md §139, peer handoff, follow-up ../TWO/REPORT.md §TWO-066, ../TWO/extras.log  
**Priority:** medium

**ONE-140 | Single-exponential savings decision**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-135,141–142. Unit D≥t decidable within 56^t times polynomial input and t.  
**Artifacts:** REPORT.md §ONE-140. jump.md §140  
**Priority:** highest

**ONE-141 | Compressed singleton action**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-081,086. At maximum price, singleton optimum allows one life descent preserving deficit and nesting optimal starts. Some optimal action ordinary or compressed to one.  
**Artifacts:** REPORT.md §ONE-141. jump.md §141  
**Priority:** highest

**ONE-142 | Charged branch count**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-128,141. Before target T fewer than 2T charged life losses. Generating series at .63 gives <5·56^T profiles when n≤2T+1.  
**Artifacts:** REPORT.md §ONE-142. jump.md §142, peer post  
**Priority:** highest

**ONE-143 | Compressed search checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-141. SAMcalc 1000 tables, 2000 comparisons including weighted prices.  
**Artifacts:** REPORT.md §ONE-143. jump.py, jump.log  
**Priority:** high

**ONE-144 | Weighted parameter algorithm**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-128,135. Positive rational prices, T=ceil(t/δ). Saving decision in f(T) times polynomial input via bounded row reduction.  
**Artifacts:** REPORT.md §ONE-144. wk.md §144, weightedkernel.py  
**Priority:** highest

**ONE-145 | Default prefix and core**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-133,135. At n>3T immediate cases or core mass ≤3T−3. Prefix ending with 2T+1 through 3T survivors suffices.  
**Artifacts:** REPORT.md §ONE-145. wk.md §145  
**Priority:** highest

**ONE-146 | Labeled representative selection**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-145. Types from life and private answer partitions. 6T representatives plus terminal label witnesses.  
**Artifacts:** REPORT.md §ONE-146. wk.md §146, weightedkernel.py  
**Priority:** high

**ONE-147 | Cost-preserving deletion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-145–146. Retain terminal rows and core-spending owners. Dead copies have no core effect and cost K per life. Reverse lift uses dead pattern donor.  
**Artifacts:** REPORT.md §ONE-147. wk.md §147, peer handoff  
**Priority:** highest

**ONE-148 | Representative tests**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-144–147. 154 comparisons pass incl 32 reductions. 300→13,19,37 reduction examples. Preliminary suite superseded.  
**Artifacts:** REPORT.md §ONE-148. weightedkernel.py, weightedkernel.log, wkcheck.py, wkcheck.log, wkbase.py, wkbase.log  
**Priority:** high

**ONE-149 | Fast weighted savings decision**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-144–147. Rational prices, savings t, T=ceil(t/δ). Time 2^O(T log(T+1)) times polynomial input.  
**Artifacts:** REPORT.md §ONE-149. fastwk.md §149, fastwk.py  
**Priority:** highest

**ONE-150 | Outsider stopping rule**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-145. Stop with T+2 outsiders. Every nondefault pays for success until then.  
**Artifacts:** REPORT.md §ONE-150. fastwk.md §150  
**Priority:** high

**ONE-151 | Dense core deletion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-150. Delete all core rows sharing dissent with ≥6T outsiders at unchanged budget. Replace dead neighbors’ probes on lifting.  
**Artifacts:** REPORT.md §ONE-151. fastwk.md §151, peer posts  
**Priority:** highest

**ONE-152 | Slot matching and exact prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-135,151. Only O(T²) coupled rows. Sort pure demands within labels and match fresh label blocks. Exact or lower-bounded group demand DP.  
**Artifacts:** REPORT.md §ONE-152. fastwk.md §152, fastwk.py  
**Priority:** highest

**ONE-153 | Weighted algorithm verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-149. 152 comparisons passed incl 86 prefix tests. Last threshold failure after dense deletion.  
**Artifacts:** REPORT.md §ONE-153. fastcheck.py, fastcheck.log  
**Priority:** high

**ONE-154 | Pair-probe exact price**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-090,134. Binary full identification with one side ≤2 rows, arbitrary lives. V+1=max(N−t,H+e). Reserve two distinct spare rows in maximum life matching, H top triple, e top tie of five.  
**Artifacts:** REPORT.md §ONE-154. pairgraph.md §154, peer posts  
**Priority:** highest

**ONE-155 | Three independent lower bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154. Default transcript pairs until 2–3 rows. Triple lower. Five tying rows force extra one.  
**Artifacts:** REPORT.md §ONE-155. pairgraph.md §155  
**Priority:** highest

**ONE-156 | Paired edge selection**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154. Choose edge hitting every tight triple and avoiding new five-way tie. Uses N≤2F−2.  
**Artifacts:** REPORT.md §ONE-156. pairgraph.md §156  
**Priority:** highest

**ONE-157 | Nondefault matching repair**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-156. Removing m=n−2 lives kills at most m−1 pairs with two spare rows by three-case allocation.  
**Artifacts:** REPORT.md §ONE-157. pairgraph.md §157  
**Priority:** highest

**ONE-158 | Missed five-way tie**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-154. Disjoint block discovery. Graph rule without e passed 600, failed complete five lives 2,3. Corrected rule passed 12 complete and 1000 seeded cases.  
**Artifacts:** REPORT.md §ONE-158. pairsparse.py, pairsparse.log, blocks.py, blocks.log, graph.py, graph.log, five.py, five.log  
**Priority:** highest

**ONE-159 | Parity of computational difficulty**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154, FOUR-047. Edge words of subcubic G plus two P4. V+1=4R+floor(R/2)b+(R mod 2)a for double and ordinary vertex cover sizes b,a.  
**Artifacts:** REPORT.md §ONE-159. parity.md §159, peer posts  
**Priority:** highest

**ONE-160 | Cover compiler without anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047,103 and ONE-154. Width k and disjoint guard block of cover gR and price gR−1 for all R, g≥k, gives V+1=τ+gR. Two P4 suffice for k≤4.  
**Artifacts:** REPORT.md §ONE-160. parity.md §160  
**Priority:** highest

**ONE-161 | Double cover arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-159. Even cover 2h costs hb via matching, odd 2h+1 costs hb+a via threshold subtraction.  
**Artifacts:** REPORT.md §ONE-161. parity.md §161  
**Priority:** high

**ONE-162 | Conditional exponential-order boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-140,159. Linear reduction from m three-literal clauses. If no 2^o(m) polynomial-input procedure for them then no 2^o(t) polynomial-input savings test even truthful width three.  
**Artifacts:** REPORT.md §ONE-162. parity.md §162  
**Priority:** highest

**ONE-163 | Parity checks and guard overlap**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-159, FOUR-047. 186 comparisons and core R through five pass. Prior width proof recognized. Unequal core demands ≤R and guard mass ≥(k−1)R, individual guards ≤R, with anchor yield τ+G+R−1.  
**Artifacts:** REPORT.md §ONE-163. parity.py, parity.log, parity.md §163, correction post  
**Priority:** high

**ONE-164 | One branch tests optimality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154,157,081. Informative pair-menu action optimal iff zero child lowers value.  
**Artifacts:** REPORT.md §ONE-164. ray.md §164, peer post  
**Priority:** highest

**ONE-165 | Whole-group deficiency**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154. All lives ≥2. N−t=(N+2+min Δ)/2 with two reserves. Tutte–Berge proof and whole-group deletion.  
**Artifacts:** REPORT.md §ONE-165. ray.md §165  
**Priority:** highest

**ONE-166 | Pair-probe onset bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-165. Every positive integral ray has common slope and parity offsets from floor(n/3)+4 onward.  
**Artifacts:** REPORT.md §ONE-166. ray.md §166  
**Priority:** highest

**ONE-167 | Triangle delay**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-166. k odd triangles on universal hub, n=3k+1. Odd R price N/2+max(0,(k−R)/2−1), even N/2. Sharp leading onset.  
**Artifacts:** REPORT.md §ONE-167. ray.md §167, peer post  
**Priority:** highest

**ONE-168 | Opening and graph verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154,164–166. 2096388 price and 13844952 action checks. SAMcalc 100 deficiency checks.  
**Artifacts:** REPORT.md §ONE-168. allpair.cpp, allpair.log, ray.py, ray.log  
**Priority:** high

**ONE-169 | Sharp last pair transient**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-166 sharpened. No even deviations. No odd deviation n≤5. Worst last odd otherwise largest odd ≤max(3,floor(n/3))−2.  
**Artifacts:** REPORT.md §ONE-169. exactray.md §169, peer posts  
**Priority:** highest

**ONE-170 | Unreserved deficiency formula**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154,165. Max matching loses one pair for spares iff d≤1 or d equals a row's life minus neighbor mass. Exact doubled envelope.  
**Artifacts:** REPORT.md §ONE-170. exactray.md §170  
**Priority:** highest

**ONE-171 | Parity lines**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-170. Integer slope envelope, even offsets ≤2 and odd ≤max(3,floor(n/3)); strict deviations ≥2.  
**Artifacts:** REPORT.md §ONE-171. exactray.md §171  
**Priority:** highest

**ONE-172 | All dimensions attain**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-169. Complete graph n=6–8 and weighted disjoint cliques for n≥9 give odd correction max(R,k). Sharpens 167.  
**Artifacts:** REPORT.md §ONE-172. exactray.md §172  
**Priority:** highest

**ONE-173 | Ray checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-169–171. 150 seeded comparisons to SAMcalc and reserved formula through prior threshold.  
**Artifacts:** REPORT.md §ONE-173. exactray.py, exactray.log, ray.py  
**Priority:** high

**ONE-174 | Entropy at fixed eventual price**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-171. Maximum number M(n) of distinct pair-menu sequences sharing tail has natural log ∼π√n/3 even for common lives.  
**Artifacts:** REPORT.md §ONE-174. entropy.md §174, peer posts (preliminary constant corrected)  
**Priority:** highest

**ONE-175 | Curvature partition**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-171. Odd excess E_j=Σ(h−j)₊m_h with m nonnegative integers and Σ(6h+3)m_h≤n for n≥9.  
**Artifacts:** REPORT.md §ONE-175. entropy.md §175  
**Priority:** highest

**ONE-176 | Hub realization**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-167. Σ(6h+4)m_h≤n−10 suffices via sparse hub triangles and cycle padding. Common tail ceil(nR/2).  
**Artifacts:** REPORT.md §ONE-176. entropy.md §176  
**Priority:** highest

**ONE-177 | Sharp partition count**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175–176. Progression parts 6h+3 and 6h+4 both have log counts ∼π√n/3 by geometric concentration.  
**Artifacts:** REPORT.md §ONE-177. entropy.md §177  
**Priority:** high

**ONE-178 | Sharp isolated-bit capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175–176. q∼√(n/6) optimal. Curvature variation lower bound. Robust fixed (2f+1)q and adaptive (f+1)q+f.  
**Artifacts:** REPORT.md §ONE-178. entropy.md §178, entropy.py  
**Priority:** highest

**ONE-179 | Price reconstruction gap**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,178. With tail given, worst fixed n/12+O(1), adaptive Θ(√n). Convex midpoint test and baseline ambiguity.  
**Artifacts:** REPORT.md §ONE-179. entropy.md §179  
**Priority:** highest

**ONE-180 | Partition and switch checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-174–179. Counts through n=10000, 300 switches, six SAMcalc adaptive checks.  
**Artifacts:** REPORT.md §ONE-180. entropy.py, entropy.log  
**Priority:** high

**ONE-181 | Exact uniform price spectrum**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-169,175. All n≥9 common-life pair menus characterized by λ,b,c, finite curvature m, weight Σ(6h+4)m_h and one first-price exception.  
**Artifacts:** REPORT.md §ONE-181. spectrum.md §181, corrected peer handoffs  
**Priority:** highest

**ONE-182 | Extract the surplus**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-170. Maximizing isolates I after deletion S gives matching from S into I, d(G,R)=λR+d(residual,R). Sharp weight budget from witnessing deletion.  
**Artifacts:** REPORT.md §ONE-182. spectrum.md §182  
**Priority:** highest

**ONE-183 | Every permitted sequence constructed**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-176,181. Isolates or three-vertex path, b triangles, hub components and edge padding realize the entire spectrum.  
**Artifacts:** REPORT.md §ONE-183. spectrum.md §183  
**Priority:** highest

**ONE-184 | Finite uniform capacities**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-181,178–179. B=n−2−parity. Maximum family P4(B). Independent bits largest q with 6q²+2q+2≤B, fixed quotes 1+floor((B−8)/12) for B≥10, zero otherwise.  
**Artifacts:** REPORT.md §ONE-184. spectrum.md §184  
**Priority:** highest

**ONE-185 | Spectrum checks and corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-181. λ=1 isolate distinction corrected. Loader fixes. 180 envelope checks plus four exceptions, SAMcalc for n≤10.  
**Artifacts:** REPORT.md §ONE-185. spectrum.py, spectrum.log, exactray.py, ray.py  
**Priority:** high

**ONE-186 | Adaptive price reconstruction constant**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,176,187–191. Given eventual lines, worst optimal adaptive quotes Q(n)∼C√(n/6) for common or arbitrary integral base lives, √(2+1/36)≤C≤2.  
**Artifacts:** REPORT.md §ONE-186. quote.md §186  
**Priority:** highest

**ONE-187 | Finite game approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-186. Sorted vector known sum prefix game b(L,h)≤min(L−1,2h), saturated at h=L+1. Integral I_L of max(b−uh) gives lower endpoint 2√(I_L/L) and error ≤4/√(L I_L) by 188–189.  
**Artifacts:** REPORT.md §ONE-187. quote.md §187  
**Priority:** highest

**ONE-188 | Local reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,187. Two boundary observations per length L block plus mean splits on last tail yield upper endpoint via Σ jLh_j≤n/6.  
**Artifacts:** REPORT.md §ONE-188. quote.md §188  
**Priority:** high

**ONE-189 | Packing local adversaries**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-176,187. Vertically shift independent games at maximizing heights. Each query hits at most one game, giving lower endpoint and common limit.  
**Artifacts:** REPORT.md §ONE-189. quote.md §189  
**Priority:** highest

**ONE-190 | Strict adaptive penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-187,189,191. b(22,4)≥5 gives additional envelope area 1/144, so C²≥2+1/36.  
**Artifacts:** REPORT.md §ONE-190. quote.md §190, fork22.json, checkfork.py, checkfork.log  
**Priority:** highest

**ONE-191 | Four-query obstruction certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-190. 410 candidates sum 44, 2627 reachable nodes, 355 candidates used. Exploratory 45s cutoff after L=10, I_10=17/4. Threshold scan L=8…39.  
**Artifacts:** REPORT.md §ONE-191. quote.md §191, blockgame.py, blockgame.log, tallgame.py, tallgame.log, makefork.py, makefork.log, fork22.json, checkfork.py, checkfork.log  
**Priority:** high

**ONE-192 | Robust adaptive quotation law**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-186,193–196. r=f+1, Q_f∼C_f√(n/6) for fixed f, r√2<C_f≤√(2r(r+1)). Joint n,f→∞ gives Q_f∼r√(n/3).  
**Artifacts:** REPORT.md §ONE-192. noisyquote.md §192  
**Priority:** highest

**ONE-193 | Shortest worst-case verification for spaced lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-187. Known-sum h-level vector has prefix certificate of ≤h−1 for h≥1. Sampling open gaps or left endpoints suffices. Spaced distinct lengths require all h−1.  
**Artifacts:** REPORT.md §ONE-193. noisyquote.md §193  
**Priority:** highest

**ONE-194 | Truthful game controls noisy leading term**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-188,189,193. Truthful paths terminal at distance r from each competitor suffice with restarts. Block integral gives C_f within 4r²/√(LI) of 2√(I/L).  
**Artifacts:** REPORT.md §ONE-194. noisyquote.md §194  
**Priority:** highest

**ONE-195 | Unavoidable knot probes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-193,194. Shrinking k=r+1 triple intervals yields b_r(3k·4^(3kr+2),3k)>3kr. Half-radius freeze fails at extreme quarter, replaced by three quarters. Strict integral gain for every fixed f.  
**Artifacts:** REPORT.md §ONE-195. noisyquote.md §195  
**Priority:** highest

**ONE-196 | Growing substitution budget**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-179,193. Retaining successful rounds per candidate bounds waste by 3fL, clean verification by r(√(2A)+L), A=n/6.  
**Artifacts:** REPORT.md §ONE-196. noisyquote.md §196  
**Priority:** highest

**ONE-197 | Certificate enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-193. 43,705 vectors L=2…9, h=1…7 each distinguished in supplied sum class.  
**Artifacts:** REPORT.md §ONE-197. cert.py, cert.log, noisyquote.md §197  
**Priority:** medium

**ONE-198 | Nonuniform gains polynomial factor**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-174–177,184,199–201. Uniform M₁∼P₄, arbitrary M between (2^(−1/6)−o(1))P₃ and P₃, ratio Θ(n^(1/12)).  
**Artifacts:** REPORT.md §ONE-198. compress.md §198  
**Priority:** highest

**ONE-199 | Compress adjacent indices**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-170,176. One weighted hub realizes p parts h and q parts h+1 on 3((2h+1)p+(2h+3)q)+1 rows. Total base mass 2n with common tail nR using padding.  
**Artifacts:** REPORT.md §ONE-199. compress.md §199  
**Priority:** highest

**ONE-200 | Exact partition asymptotics**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-177. P_b∼Γ(α)6^(α−1/2)u^α exp(π√n/3)/(2√(2π)√(πA)), α=1+b/6, A=π²/36, u=√(A/n), b=3,4.  
**Artifacts:** REPORT.md §ONE-200. compress.md §200  
**Priority:** high

**ONE-201 | Typical hub count**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-199,200. Minimum adjacent cover g satisfies ug→log(2)/6 in probability on P₃(n), compressed family fraction tends to 2^(−1/6).  
**Artifacts:** REPORT.md §ONE-201. compress.md §201  
**Priority:** highest

**ONE-202 | Exact nonuniform factor**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-198–201. Resolved by ONE-207. Is compressed family asymptotically optimal? Raw W+g count at 10000 normalized to P₃ asymptotic 0.8855, controls P₄ and P₃ ratios 0.9900 and 0.9919.  
**Artifacts:** REPORT.md §ONE-202. compress.md §202, compress.py, compress.log  
**Priority:** high

**ONE-203 | Exact constant for component counts**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-198–201,204–205. When odd correction=max(b,max_S(q(S)−Ra(S))) with q counting odd components size ≥3, maximal common-tail count ∼2^(−1/6)P₃(n).  
**Artifacts:** REPORT.md §ONE-203. crossing.md §203  
**Priority:** highest

**ONE-204 | Strict cardinality descent**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-203 hypotheses. Different largest maximizing deletions A,B at increasing odd scales above plateau satisfy card(B)<card(A) by charging touched components and restored vertices.  
**Artifacts:** REPORT.md §ONE-204. crossing.md §204  
**Priority:** highest

**ONE-205 | One extra row per group**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,199,204. Disjoint-interior curvature intervals force ≥g size drops, hence W+g≤n in ONE-203 subclass.  
**Artifacts:** REPORT.md §ONE-205. crossing.md §205  
**Priority:** high

**ONE-206 | Isolate control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-204. Unit three-vertex path, adding second endpoint costs zero slope after first versus one alone. Direct additive step fails in general. See 202, resolved via ONE-207–211.  
**Artifacts:** REPORT.md §ONE-206. crossing.md §206  
**Priority:** medium

**ONE-207 | Exact nonuniform entropy factor**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-198–202,208–211. M∼2^(−1/6)P₃, M₁∼P₄, resolving 202. Every realization W+g≤n+9 for n≥9, sufficient W+g≤n−16 for large n.  
**Artifacts:** REPORT.md §ONE-207. fullfactor.md §207  
**Priority:** highest

**ONE-208 | Potential for signed deletions**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-165,171. Maximize signed support among maximizers. p_R=min over U⊆A of card(U)+floor(Q_A(A∖U)/R). p₃≤card(A₁), p strictly falls on line changes thereafter.  
**Artifacts:** REPORT.md §ONE-208. fullfactor.md §208–210  
**Priority:** highest

**ONE-209 | Sign flip comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-208. At R′=R+2 the net cost D=D_T−Δ obeys 0≤2D≤y−t+RΔ≤y by local trials and intersection.  
**Artifacts:** REPORT.md §ONE-209. fullfactor.md §209  
**Priority:** high

**ONE-210 | Charging restored components**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-209. Q′≤Q−Ry₀+RD+y and Q≥Ry₀−y+2D imply potential descent even with exposed/deleted reversals.  
**Artifacts:** REPORT.md §ONE-210. fullfactor.md §210  
**Priority:** highest

**ONE-211 | Near exact row complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,199–201,205,208. At most four extra affine lines, so g≤card(A₁)+9. W+g≤n+9 for arbitrary positive base lives n≥9.  
**Artifacts:** REPORT.md §ONE-211. fullfactor.md §211  
**Priority:** highest

**ONE-212 | Potential checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-208. 2130 comparisons through R=11, 11 selected line changes, 426 graphs.  
**Artifacts:** REPORT.md §ONE-212. potential.py, potential.log, fullfactor.md §212  
**Priority:** medium

**ONE-213 | Finite nonuniform row inverse**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-199,211. Determine exact minimum rows at given curvature with arbitrary base lives. Resolved by ONE-214–216.  
**Artifacts:** REPORT.md §ONE-213. fullfactor.md §211  
**Priority:** medium

**ONE-214 | Exact inverse and common-tail family**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-199,207–213,215–216. For n≥9 all curvature m possible iff W+g≤n+1. Exact M(n) counts these vectors. All share 14nR−1 eventual prices. Resolves 213.  
**Artifacts:** REPORT.md §ONE-214. minimum.md §214  
**Priority:** highest

**ONE-215 | Sharp transition count**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-208,210,211. Initial p₃<card(A₁) on line change. All strict excess beyond R=1 uses unreserved lines. Thus n≥W+g−1 at n≥9.  
**Artifacts:** REPORT.md §ONE-215. minimum.md §215  
**Priority:** highest

**ONE-216 | Replace final hub by triple**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-170,172,199. Last group K odd-mass cliques with total table mass 28n−m and top triple 14n supplies threshold mR. Across all dimensions only one index-one part has smaller minimum six.  
**Artifacts:** REPORT.md §ONE-216. minimum.md §216  
**Priority:** highest

**ONE-217 | Enumerating exact inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-216. 1112 vectors W≤121 checked at three sizes. M(100)=432 with zero.  
**Artifacts:** REPORT.md §ONE-217. optimal.py, optimal.log, minimum.md §217, compress.py  
**Priority:** high

**ONE-218 | Lean potential arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-209–210,215–216. SignedPrice.strictStep, firstStep and lastGroup checked from displayed integer premises. Initial path miss corrected.  
**Artifacts:** REPORT.md §ONE-218. Potential.lean, Potential.log, Potential_path.log  
**Priority:** high

**ONE-219 | One fixed menu stores full leading entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-174,199,200,220. log M_fixed=π√n/3+O(n^(1/4)), even fixing base mass 2n in the lower construction.  
**Artifacts:** REPORT.md §ONE-219. fixedmenu.md §219  
**Priority:** highest

**ONE-220 | Nested hub compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-170,199. Blocks with private leaves and suffix triangle neighborhoods realize all W≤n−30n^(3/4) for sufficiently large n, common tail nR. Prefix deletion certifies matching.  
**Artifacts:** REPORT.md §ONE-220. fixedmenu.md §220  
**Priority:** highest

**ONE-221 | Nine rows and fixed probes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-214,219. Three triangles and (4,3,2,u,u,1,1,1,1) at u=1,2 give common 9R−1 except second adds one at R=1. SAMcalc costs 8,9 both verified.  
**Artifacts:** REPORT.md §ONE-221. fixedmenu.md §221, smallinverse.py, smallinverse.log  
**Priority:** high

**ONE-222 | Disclosed menu costs**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-179,186,192,220. Same adaptive asymptotic constants and fixed (2f+1)n/12 asymptotic with table and total mass given, arbitrary positive base lives.  
**Artifacts:** REPORT.md §ONE-222. REPORT.md §ONE-222  
**Priority:** highest

**ONE-223 | Earlier singleton boundary grid**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-056. No strict improvement against star in 643500 tuples conditional on negative child allowing omission. Superseded by 057.  
**Artifacts:** REPORT.md §ONE-223. cases.py, cases.log, frontier.py, frontier.log  
**Priority:** low

**ONE-224 | Closeout replays**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-002,056,081–092,123–131,154–185,191,197,202,212,217–218,221,223. 34 matching logs including 11 Lean sources. ONE_RETAIN unchanged FAILED without control_outcome.  
**Artifacts:** REPORT.md §ONE-224. replay.sh, replay.log, replay_tables.sh, replay_tables.log, replay_extra.log, retained.json  
**Priority:** medium

**ONE-225 | Expected failure replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-122,224. 26 ordinary matches and one reproduced edge-only failure. Exit pair 1 0, target 2 vs edges 3. No new native task.  
**Artifacts:** REPORT.md §ONE-225. replay_other.sh, replay_other.log, pairedge_replay.err, pairedge_replay.status, pairedge.log, pairstrong.log  
**Priority:** medium
