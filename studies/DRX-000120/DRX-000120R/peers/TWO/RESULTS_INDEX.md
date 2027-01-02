**R-TWO-001 | ONE-021 Exact feedback transition**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001,012 two independent sensors a≥c, b≥1. For budget (2b+1)a+c+S iterate k'=min(K,1+floor((S+(a−2c)b+2ck)/a)) to K=max(0,b−floor(S/c)). Between adaptive and fixed endpoints depth max(2,iterations+1) below fixed. Switch after b zeros forces 2b+1 costly votes. Reversion leaves b−k errors so cheap total ≥2(b−k)+1, giving update by subtraction. At K simultaneous ambiguity would imply 0≥K+1−K. K=0 still needs two below fixed.  
**Artifacts:** REVIEW.tsv:1, ONE/RESULTS_INDEX.md:121 REPORT.md §ONE-021. ratio.md, ratio.py, ratio.log  
**Priority:** highest

**R-TWO-002 | ONE-022 Resonant price ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-021 at adaptive optimum equal costs take two rounds, ratio two takes b+1, every other fixed unequal ratio Θ(log(b+1)). At ratio two normalized slack S satisfies b≤S+(R−1)(1+floor(S/2)) for R≥2. At a=2c increments constant 1+floor(S/2) to b−S. Below resonance iterate expansion 2c/a from 1, above iterate contraction of deficit with rounding error ≤1. Equal gives K=0.  
**Artifacts:** REVIEW.tsv:2, ONE/RESULTS_INDEX.md:127 REPORT.md §ONE-022. ratio.md, depths_check.py, depths_check.log  
**Priority:** highest

**R-TWO-003 | ONE-023 Binary feedback search**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-021 and 022 agree on 560 endpoint-bounded price tests and 119 additional slack checks with overlapping ranges. ratio.log fields 7,8 agree on 560 lines and independent upward integer search from zero reproduces depths_check.log 119 minima. Binary gap update g+i−2x attainable by x opposing votes up to tie.  
**Artifacts:** REVIEW.tsv:3, ONE/RESULTS_INDEX.md:133 REPORT.md §ONE-023. depth.py, depth.log, ratio.py, ratio.log, depths_check.py, depths_check.log  
**Priority:** high

**R-TWO-004 | ONE-024 Feedback trichotomy**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-001,012,016,025–027. Fixed product prices, gaps Δᵢ=cᵢ−tail. Uniform depth 2, tied maximum b+1 to b+n−1, remaining nonuniform Θ(log(b+1)). Combine 025–027. Ties telescope as dissent reduces r by ≥number of previous advances, leaving one overhead per stage. Uniform first b votes each plus one extra on one leaves at most one active.  
**Artifacts:** REVIEW.tsv:4, ONE/RESULTS_INDEX.md:139 REPORT.md §ONE-024. trichotomy.md, stages.py, stages.log  
**Priority:** highest

**R-TWO-005 | ONE-025 Geometric stage funding**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024 advance h=min(r+1,k+1+floor((k(P−Δ)+(r−k)(P−Q))/a)), P≥Q bound current and future gaps. Subtract tail budget at r−k from stage budget and divide by a. Old plurality ≤r forces ≥k dissent, h capped at r+1 forces resolution.  
**Artifacts:** REVIEW.tsv:5, ONE/RESULTS_INDEX.md:145 REPORT.md §ONE-025. trichotomy.md, stages.py  
**Priority:** highest

**R-TWO-006 | ONE-026 Tight prefix switch**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004,024 maximum before end. h≤k+1+(b−k)(M−H)/a for tail maximum H. Last prefix crossing costs at least a per excess. Reverting charges k errors so subtract tail optimum, leaving multiplier (T+H)/a on deficit, exactly one at tie.  
**Artifacts:** REVIEW.tsv:6, ONE/RESULTS_INDEX.md:151 REPORT.md §ONE-026. trichotomy.md  
**Priority:** highest

**R-TWO-007 | ONE-027 Cheapest unique pivot**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024 nonuniform last unique maximum. Forced h≤1+k(T+M)/a until k≥b(a−M)/T. If all others exceed b−k then switched path costs ≥(2b+1)a+(b−k+1)T, impossible below threshold. Reversion gives geometric multiplier >1 by unique gap.  
**Artifacts:** REVIEW.tsv:7, ONE/RESULTS_INDEX.md:157 REPORT.md §ONE-027. trichotomy.md  
**Priority:** high

**R-TWO-008 | ONE-028 Stage checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-025, 3640 stage cases and 154 SAMcalc comparisons with ONE-001. Eight scaling examples. Local stages.py replay byte identical replay with 3.5.0. 8Σ C(n+5,n) over n=2..5 gives 3640 and 2(21+56)=154.  
**Artifacts:** REVIEW.tsv:8, ONE/RESULTS_INDEX.md:163 REPORT.md §ONE-028. stages.py, stages.log  
**Priority:** medium

**R-TWO-009 | ONE-029 Uniform depth with extra budget**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024,030,031 fixed nonuniform product prices. For x=b/(1+E), depth Θ(1+x) for tied maximal gap, Θ(1+log(1+x)) for unique. Extra E divided across stages starts growth at order 1+E. Reverse deficit recurrence loses O(1+E) each step, so geometric sum gives log lower until E comparable to b where one suffices. Ties use 030.  
**Artifacts:** REVIEW.tsv:9, ONE/RESULTS_INDEX.md:169 REPORT.md §ONE-029. slack.md  
**Priority:** highest

**R-TWO-010 | ONE-030 Exact staircase**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-004,025,026 tied maximal gaps. Sum maximizing prices except last into L. At fixed extra E depth/b tends to 1/(1+floor(E/L)). Replaces provisional constant remainder for varying E with logarithmic upper remainder. First jump >w consumes ≥aw, leaving <w(L−a) on suffix and residual b−k, enabling induction with prepaid counts bounded by slack. Charging (w−1)L once and summing geometric stage overhead on residuals gives fixed E limit.  
**Artifacts:** REVIEW.tsv:10, ONE/RESULTS_INDEX.md:175 REPORT.md §ONE-030. slack.md  
**Priority:** highest

**R-TWO-011 | ONE-071 Finite versus linear essentiality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-060,067 three price levels a<p<q multiplicities h,m,l and q<ha+mp. Bounded best deletion exactly at q=mp and p≥(h+1)a, otherwise simultaneous linear savings. Apply 076. Balanced suffix must begin at p since q>p and uniform a cannot meet second inequality after an a prefix. Then D=ha and first gap a.  
**Artifacts:** REVIEW.tsv:11, ONE/RESULTS_INDEX.md:421 REPORT.md §ONE-071. three_levels.md, levels.log  
**Priority:** highest

**R-TWO-012 | ONE-072 Omission savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049,061. If full savings beat longest q deletion, they are at most H from strictly cheaper sites. J monotone as coefficients q−c positive. If B(w) binds then B(w)≤(q−a)w bounds subsequent slope by concavity, so second top caps H at B(w).  
**Artifacts:** REVIEW.tsv:12, ONE/RESULTS_INDEX.md:427 REPORT.md §ONE-072. three_levels.md  
**Priority:** high

**R-TWO-013 | ONE-073 Bounded pair of deletions**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-071–072 exceptional equality case. Either shortest p or longest q preserves slope and loses ≤q. After shortest p drops slope becomes ≤ha−p<0. At y all remaining p terms offset q except omitted p supplied by its own price, so g=H and rounding costs ≤q.  
**Artifacts:** REVIEW.tsv:13, ONE/RESULTS_INDEX.md:433 REPORT.md §ONE-073. three_levels.md  
**Priority:** high

**R-TWO-014 | ONE-074 Scaled witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-071 construct integer profiles with every deletion gap linear via Y=4(ha+mp+1). For q>mp long p deletion coefficient mp−q negative. For q≤mp long p forces earlier p deletion comparison at long competitor, Y dominates bounded short costs. Clear denominator q+1 before scaling.  
**Artifacts:** REVIEW.tsv:14, ONE/RESULTS_INDEX.md:439 REPORT.md §ONE-074. three_levels.md, levels.py  
**Priority:** high

**R-TWO-015 | ONE-075 Witness checks and repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-074 first Y failed at (1,4,4,4,5), corrected 2673 strict and 3136 bounded checks. No declared engine control. Retain failed Y at (1,4,4,4,5) and corrected levels.log. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:15, ONE/RESULTS_INDEX.md:445 REPORT.md §ONE-075. linear.py, levels_initial.py, levels.py and matching logs  
**Priority:** medium

**R-TWO-016 | ONE-076 Exact deletion loss classification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-067,071–072. Price-only scan separates universally free deletion, sharp finite maximum q−cⱼ+D and linear loss. Suffix and gap conditions in report. Partition by first prefix exceeding D. Equality plus gap inequalities give 077–078, failure gives 079. D=0 stays free by 067.  
**Artifacts:** REVIEW.tsv:16, ONE/RESULTS_INDEX.md:451 REPORT.md §ONE-076. deletion_law.md, all_levels.py  
**Priority:** highest

**R-TWO-017 | ONE-077 Two candidates for bounded loss**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-060,072,076. Longest top or shortest balanced-suffix life preserves leading price. First increment of star premium ≥cⱼ−D. J mass q cancels through y and loses ≥cj>D afterwards. Earlier competitors leave ≥cj−D first increment by second test, later ones by suffix prefix inequality, saving at least this increment by convexity.  
**Artifacts:** REVIEW.tsv:17, ONE/RESULTS_INDEX.md:457 REPORT.md §ONE-077. deletion_law.md  
**Priority:** highest

**R-TWO-018 | ONE-078 Exact maximum attained**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-076–077 witness lives X=y+q,y=q²+2,Y=(q+1)(X+1),1 attain q−cⱼ+D. Full saving q+Dy versus best omission cj+D(y−1) gives asserted difference. X−y=q protects earlier contribution and Y−y≥q+Dy protects long competitors.  
**Artifacts:** REVIEW.tsv:18, ONE/RESULTS_INDEX.md:463 REPORT.md §ONE-078. deletion_law.md, exactgap.py, exactgap.log  
**Priority:** highest

**R-TWO-019 | ONE-079 Universal linear witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-076 if scan fails after free test, scaled short and long life vector separates all deletions by positive linear growth. Long deletion coefficient D−Sj<0, short earlier competitor ≤ci−c1<D. At j first failed prefix gives Sj−cj+1<D or failed gap makes corresponding term <D. Scale by q+1.  
**Artifacts:** REVIEW.tsv:19, ONE/RESULTS_INDEX.md:469 REPORT.md §ONE-079. deletion_law.md, all_levels.log  
**Priority:** highest

**R-TWO-020 | ONE-080 Full price census and correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-076–079. 24300 lists, 38 exact maxima. Earlier double count failed on (1,2,4,5,9), superseded by 076. No native declaration. Preserve omitted-site double counting witness (1,2,4,5,9). No control_outcome returned.  
**Artifacts:** REVIEW.tsv:20, ONE/RESULTS_INDEX.md:475 REPORT.md §ONE-080. levels_bad_suffix.py, levels_bad_suffix.log, all_levels.py, all_levels.log, bestgap.py, bestgap.log, exactgap.py, exactgap.log  
**Priority:** high

**R-TWO-021 | ONE-161 Double cover arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-159. Even cover 2h costs hb via matching, odd 2h+1 costs hb+a via threshold subtraction. Sum edge inequalities on double matching, dividing by two for even demand. Odd subtract high set, double hits had sum ≥2h+2.  
**Artifacts:** REVIEW.tsv:21, ONE/RESULTS_INDEX.md:961 REPORT.md §ONE-161. parity.md §161  
**Priority:** high

**R-TWO-022 | ONE-162 Conditional exponential-order boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-140,159. Linear reduction from m three-literal clauses. If no 2^o(m) polynomial-input procedure for them then no 2^o(t) polynomial-input savings test even truthful width three. Alternating cycle choices encode truth, clause triangle contributes ≤1, equality forces satisfied literal. Linear gadget size transfers stated hypothesis.  
**Artifacts:** REVIEW.tsv:22, ONE/RESULTS_INDEX.md:967 REPORT.md §ONE-162. parity.md §162  
**Priority:** highest

**R-TWO-023 | ONE-163 Parity checks and guard overlap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-159, FOUR-047. 186 comparisons and core R through five pass. Prior width proof recognized. Unequal core demands ≤R and guard mass ≥(k−1)R, individual guards ≤R, with anchor yield τ+G+R−1. ?Parity subtraction works for core. Unequal guard extension needs explicit check when a guard is exhausted before peak.  
**Artifacts:** REVIEW.tsv:23, ONE/RESULTS_INDEX.md:973 REPORT.md §ONE-163. parity.py, parity.log, parity.md §163, correction post  
**Priority:** high

**R-TWO-024 | ONE-164 One branch tests optimality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154,157,081. Informative pair-menu action optimal iff zero child lowers value. Zero child necessity by max recursion. Add uv back to d−1 pairs retaining both spares and invoke 157. Singleton at one resolves positive.  
**Artifacts:** REVIEW.tsv:24, ONE/RESULTS_INDEX.md:979 REPORT.md §ONE-164. ray.md §164, peer post  
**Priority:** highest

**R-TWO-025 | ONE-165 Whole-group deficiency**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154. All lives ≥2. N−t=(N+2+min Δ)/2 with two reserves. Tutte–Berge proof and whole-group deletion. Restoring deleted twins in connected remainder loses ≤1 parity per twin and saves one deletion, isolated restoration only helps. Apply Tutte–Berge after reserves.  
**Artifacts:** REVIEW.tsv:25, ONE/RESULTS_INDEX.md:985 REPORT.md §ONE-165. ray.md §165  
**Priority:** highest

**R-TWO-026 | ONE-166 Pair-probe onset bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-165. Every positive integral ray has common slope and parity offsets from floor(n/3)+4 onward. Two reserved copies perturb isolated slope by ≤2 and remaining odd components of size ≥3 number ≤floor(n/3). Integer slope difference absorbs bounded offsets.  
**Artifacts:** REVIEW.tsv:26, ONE/RESULTS_INDEX.md:991 REPORT.md §ONE-166. ray.md §166  
**Priority:** highest

**R-TWO-027 | ONE-167 Triangle delay**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-166. k odd triangles on universal hub, n=3k+1. Odd R price N/2+max(0,(k−R)/2−1), even N/2. Sharp leading onset. Deleting hub leaves k odd triangles for odd R. One hit per triangle until exhausted, then balance even residuals. Subtract two spares.  
**Artifacts:** REVIEW.tsv:27, ONE/RESULTS_INDEX.md:997 REPORT.md §ONE-167. ray.md §167, peer post  
**Priority:** highest

**R-TWO-028 | ONE-168 Opening and graph verification**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-154,164–166. 2096388 price and 13844952 action checks. SAMcalc 100 deficiency checks. ?allpair.log cumulative differences give 2064384 new prices at five. ray.log ends pass 100. Action enumeration completeness beyond cumulative counters unverified.  
**Artifacts:** REVIEW.tsv:28, ONE/RESULTS_INDEX.md:1003 REPORT.md §ONE-168. allpair.cpp, allpair.log, ray.py, ray.log  
**Priority:** high

**R-TWO-029 | ONE-169 Sharp last pair transient**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-166 sharpened. No even deviations. No odd deviation n≤5. Worst last odd otherwise largest odd ≤max(3,floor(n/3))−2. Even intercept ≤2 absorbed by slope gap at R=2. Odd strict excess ≥2 by parity hence R≤B−2. Five unit lives already give leading offset two.  
**Artifacts:** REVIEW.tsv:29, ONE/RESULTS_INDEX.md:1009 REPORT.md §ONE-169. exactray.md §169, peer posts  
**Priority:** highest

**R-TWO-030 | ONE-170 Unreserved deficiency formula**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154,165. Max matching loses one pair for spares iff d≤1 or d equals a row's life minus neighbor mass. Exact doubled envelope. If d≥2 and all unmatched copies at i, rerouting a neighbor matched elsewhere creates distinct spares. Otherwise D_i=d. Parity rounds one-unit gap down.  
**Artifacts:** REVIEW.tsv:30, ONE/RESULTS_INDEX.md:1015 REPORT.md §ONE-170. exactray.md §170  
**Priority:** highest

**R-TWO-031 | ONE-181 Exact uniform price spectrum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-169,175. All n≥9 common-life pair menus characterized by λ,b,c, finite curvature m, weight Σ(6h+4)m_h and one first-price exception. ?Weight follows from 182 but λ=1,b=0 exceptional m1 necessity needs separate small-budget exclusion.  
**Artifacts:** REVIEW.tsv:31, ONE/RESULTS_INDEX.md:1081 REPORT.md §ONE-181. spectrum.md §181, corrected peer handoffs  
**Priority:** highest

**R-TWO-032 | ONE-182 Extract the surplus**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-170. Maximizing isolates I after deletion S gives matching from S into I, d(G,R)=λR+d(residual,R). Sharp weight budget from witnessing deletion. Hall failure on deleted side would restore more vertices than lost isolates in deficiency objective after accounting restored neighbors via isolate maximization. Expanding 3·2E0+4s gives weight.  
**Artifacts:** REVIEW.tsv:32, ONE/RESULTS_INDEX.md:1087 REPORT.md §ONE-182. spectrum.md §182  
**Priority:** highest

**R-TWO-033 | ONE-183 Every permitted sequence constructed**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-176,181. Isolates or three-vertex path, b triangles, hub components and edge padding realize the entire spectrum. ?Triangle hub contributes positive part of odd count minus hub mass. Padding at minimal residual sizes and path exception not fully verified.  
**Artifacts:** REVIEW.tsv:33, ONE/RESULTS_INDEX.md:1093 REPORT.md §ONE-183. spectrum.md §183  
**Priority:** highest

**R-TWO-034 | ONE-184 Finite uniform capacities**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-181,178–179. B=n−2−parity. Maximum family P4(B). Independent bits largest q with 6q²+2q+2≤B, fixed quotes 1+floor((B−8)/12) for B≥10, zero otherwise. ?Solving weight inequality gives floor((sqrt(24B−44)−2)/12). Fixed quote necessity needs individual indistinguishable pairs.  
**Artifacts:** REVIEW.tsv:34, ONE/RESULTS_INDEX.md:1099 REPORT.md §ONE-184. spectrum.md §184  
**Priority:** highest

**R-TWO-035 | ONE-185 Spectrum checks and corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-181. λ=1 isolate distinction corrected. Loader fixes. 180 envelope checks plus four exceptions, SAMcalc for n≤10. λ=1 with isolated row forces D_i=R versus path deficiency R without row equality. spectrum.log counter totals 180. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:35, ONE/RESULTS_INDEX.md:1105 REPORT.md §ONE-185. spectrum.py, spectrum.log, exactray.py, ray.py  
**Priority:** high

**R-TWO-036 | ONE-186 Adaptive price reconstruction constant**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,176,187–191. Given eventual lines, worst optimal adaptive quotes Q(n)∼C√(n/6) for common or arbitrary integral base lives, √(2+1/36)≤C≤2. Upper and lower constants enclose limsup and liminf in intervals shrinking since I_L≥(L−1)^2/(2(L+1)). Thus common limit by sandwich.  
**Artifacts:** REVIEW.tsv:36, ONE/RESULTS_INDEX.md:1111 REPORT.md §ONE-186. quote.md §186  
**Priority:** highest

**R-TWO-037 | ONE-187 Finite game approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-186. Sorted vector known sum prefix game b(L,h)≤min(L−1,2h), saturated at h=L+1. Integral I_L of max(b−uh) gives lower endpoint 2√(I_L/L) and error ≤4/√(L I_L) by 188–189. Adjacent transfer on staircase changes only one prefix and stays sorted. Two consecutive suffixes at floor mean reveal count above mean and its sum, splitting recursively.  
**Artifacts:** REVIEW.tsv:37, ONE/RESULTS_INDEX.md:1117 REPORT.md §ONE-187. quote.md §187  
**Priority:** highest

**R-TWO-038 | ONE-188 Local reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,187. Two boundary observations per length L block plus mean splits on last tail yield upper endpoint via Σ jLh_j≤n/6. Minimize pA+I/(pL) at sqrt(I/(AL)). Boundary cost 2ceil(2/(pL))+2 adds normalized ≤4/sqrt(LI) in limit.  
**Artifacts:** REVIEW.tsv:38, ONE/RESULTS_INDEX.md:1123 REPORT.md §ONE-188. quote.md §188  
**Priority:** high

**R-TWO-039 | ONE-189 Packing local adversaries**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-176,187. Vertically shift independent games at maximizing heights. Each query hits at most one game, giving lower endpoint and common limit. Shift blocks by total later heights so concatenation sorted. Fixed block sums isolate replies. Integrate −uf′ by parts to recover I and total game cost 2I.  
**Artifacts:** REVIEW.tsv:39, ONE/RESULTS_INDEX.md:1129 REPORT.md §ONE-189. quote.md §189  
**Priority:** highest

**R-TWO-040 | ONE-190 Strict adaptive penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-187,189,191. b(22,4)≥5 gives additional envelope area 1/144, so C²≥2+1/36. Local checkfork.py verifies fork22.json 410 candidates 355 reachable witnesses. Lines cross at 17/18 and 5/4. Triangle area (5/4−17/18)/44=1/144.  
**Artifacts:** REVIEW.tsv:40, ONE/RESULTS_INDEX.md:1135 REPORT.md §ONE-190. quote.md §190, fork22.json, checkfork.py, checkfork.log  
**Priority:** highest

**R-TWO-041 | ONE-201 Typical hub count**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-199,200. Minimum adjacent cover g satisfies ug→log(2)/6 in probability on P₃(n), compressed family fraction tends to 2^(−1/6). Greedy left pairing starts groups at stationary rate p/(1+p) by exclusion of previous start. Integrate with p=exp(−6x) for log(2)/6. Bounded differences survives polynomial conditioning.  
**Artifacts:** REVIEW.tsv:41, ONE/RESULTS_INDEX.md:1201 REPORT.md §ONE-201. compress.md §201  
**Priority:** highest

**R-TWO-042 | ONE-202 Exact nonuniform factor**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-198–201. Resolved by ONE-207. Is compressed family asymptotically optimal? Raw W+g count at 10000 normalized to P₃ asymptotic 0.8855, controls P₄ and P₃ ratios 0.9900 and 0.9919. Retain raw ratio separate from limiting factor, see 207.  
**Artifacts:** REVIEW.tsv:42, ONE/RESULTS_INDEX.md:1207 REPORT.md §ONE-202. compress.md §202, compress.py, compress.log  
**Priority:** high

**R-TWO-043 | ONE-203 Exact constant for component counts**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-198–201,204–205. When odd correction=max(b,max_S(q(S)−Ra(S))) with q counting odd components size ≥3, maximal common-tail count ∼2^(−1/6)P₃(n). Combine 205 weight necessity with compressed construction and 201 concentration. Fixed shifts cost exp(O(u)) tending to one.  
**Artifacts:** REVIEW.tsv:43, ONE/RESULTS_INDEX.md:1213 REPORT.md §ONE-203. crossing.md §203  
**Priority:** highest

**R-TWO-044 | ONE-204 Strict cardinality descent**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-203 hypotheses. Different largest maximizing deletions A,B at increasing odd scales above plateau satisfy card(B)<card(A) by charging touched components and restored vertices. ?Touched components can pay at most one lost odd count each. Strict size inequality needs explicit equality analysis at crossing.  
**Artifacts:** REVIEW.tsv:44, ONE/RESULTS_INDEX.md:1219 REPORT.md §ONE-204. crossing.md §204  
**Priority:** highest

**R-TWO-045 | ONE-205 One extra row per group**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,199,204. Disjoint-interior curvature intervals force ≥g size drops, hence W+g≤n in ONE-203 subclass. Disjoint intervals demand distinct slope changes. With 204 each costs a vertex, adding to 3q≥W.  
**Artifacts:** REVIEW.tsv:45, ONE/RESULTS_INDEX.md:1225 REPORT.md §ONE-205. crossing.md §205  
**Priority:** high

**R-TWO-046 | ONE-206 Isolate control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-204. Unit three-vertex path, adding second endpoint costs zero slope after first versus one alone. Direct additive step fails in general. See 202, resolved via ONE-207–211. Path endpoints share neighbor, so second charge disappears. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:46, ONE/RESULTS_INDEX.md:1231 REPORT.md §ONE-206. crossing.md §206  
**Priority:** medium

**R-TWO-047 | ONE-207 Exact nonuniform entropy factor**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-198–202,208–211. M∼2^(−1/6)P₃, M₁∼P₄, resolving 202. Every realization W+g≤n+9 for n≥9, sufficient W+g≤n−16 for large n. ?Constant shifts ±O(1) preserve factor by 201 but signed descent to global n+9 accounting depends on 211.  
**Artifacts:** REVIEW.tsv:47, ONE/RESULTS_INDEX.md:1237 REPORT.md §ONE-207. fullfactor.md §207  
**Priority:** highest

**R-TWO-048 | ONE-208 Potential for signed deletions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-165,171. Maximize signed support among maximizers. p_R=min over U⊆A of card(U)+floor(Q_A(A∖U)/R). p₃≤card(A₁), p strictly falls on line changes thereafter. ?Empty complement gives p≤card(A). Initial p3 comparison with scale one requires separate handling of reversals.  
**Artifacts:** REVIEW.tsv:48, ONE/RESULTS_INDEX.md:1243 REPORT.md §ONE-208. fullfactor.md §208–210  
**Priority:** highest

**R-TWO-049 | ONE-209 Sign flip comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-208. At R′=R+2 the net cost D=D_T−Δ obeys 0≤2D≤y−t+RΔ≤y by local trials and intersection. Subtract R D from R′D≤y+R D_T−t to obtain 2D≤y+RΔ−t. Local strict gain is ≥2 by parity.  
**Artifacts:** REVIEW.tsv:49, ONE/RESULTS_INDEX.md:1249 REPORT.md §ONE-209. fullfactor.md §209  
**Priority:** high

**R-TWO-050 | ONE-210 Charging restored components**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-209. Q′≤Q−Ry₀+RD+y and Q≥Ry₀−y+2D imply potential descent even with exposed/deleted reversals. Insert Z bound into Q′ and use t−RΔ≤y−2D for Q. Strict floor drop follows from (R−1)(y−1)>(R−2)D when y≥2, D≤y/2.  
**Artifacts:** REVIEW.tsv:50, ONE/RESULTS_INDEX.md:1255 REPORT.md §ONE-210. fullfactor.md §210  
**Priority:** highest

**R-TWO-051 | THREE-011 Logarithmic growth**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-008 plus greedy fiber coloring gives Θ_s(log n) excess for every fixed s≥4. Each ambiguous difference supported on ≤s pairs gives at most Σ C(n,i)15^i neighbors through i=s. Greedy costs logarithmic bits and 008 lower transfers by nesting.  
**Artifacts:** REVIEW.tsv:51, THREE/RESULTS_INDEX.md:63 switches.md §THREE-011.  
**Priority:** high

**R-TWO-052 | THREE-012 Switch constants**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-122 settles bounded excess at three. Its best additive constant and the leading constants for s>4 remain open in 128. Bounded three-switch case separated from leading constants.  
**Artifacts:** REVIEW.tsv:52, THREE/RESULTS_INDEX.md:69 switches.md §§THREE-009,011.  
**Priority:** high

**R-TWO-053 | THREE-013 Schedules select public encoders**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-008. For fixed s, O_s(log n) n-bit linear encoders suffice by random restrictions. Invertibility probability product (1−2^−j) bounded below by 1/4 by union bound after first factor. Polynomial schedules permit logarithmic repetitions.  
**Artifacts:** REVIEW.tsv:53, THREE/RESULTS_INDEX.md:75 feedback.md and REPORT.md §THREE-013, outbox.jsonl.  
**Priority:** high

**R-TWO-054 | THREE-014 Five encoders**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-013. Through two switches five pair products suffice at even n, ten at odd n. Three distinct runs force identical rotation at both changes. Other slope avoids both, extra singleton doubles choices.  
**Artifacts:** REVIEW.tsv:54, THREE/RESULTS_INDEX.md:81 feedback.md and REPORT.md §THREE-014, outbox.jsonl.  
**Priority:** medium

**R-TWO-055 | THREE-015 Fixed partition feedback threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-014. h common consecutive blocks require h≤2·3^K for s≥3 by failed-direction vectors. Matching logarithmic menus for bounded size cap ≥2. Three equal failure vectors force B,A,C using initial B and isolated C. Pigeonhole gives 2·3^K and pair arrays attain logarithmic order.  
**Artifacts:** REVIEW.tsv:55, THREE/RESULTS_INDEX.md:87 feedback.md and REPORT.md §THREE-015, outbox.jsonl.  
**Priority:** highest

**R-TWO-056 | THREE-016 Exact covering array equivalence**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-015. Two-symbol local maps accepting all constant directions reduce to two slopes. K rows must cover every pattern on min(s,h) columns. Eight transversals, two partitions. Transversal is permutation of four with differences avoiding identity direction. Linear part has no fixed nonzero vector, hence two order-three choices, four translations each. Internal changes prescribe arbitrary slopes recursively.  
**Artifacts:** REVIEW.tsv:56, THREE/RESULTS_INDEX.md:93 feedback.md and REPORT.md §THREE-016, outbox.jsonl, menu.py, menu.log.  
**Priority:** highest

**R-TWO-057 | THREE-017 Exact two-switch menu**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-016 at h≥2. First K≥4 with h≤binom(K−1,floor(K/2)−1). Capacities 3,4,10,15,35 for K=4..8. All 153,297 schedules at first two sizes covered. Complement columns to smaller halves. Intersecting antichain shadow to middle and EKR give stated binomial, star attains. 3(1+2·5+4·10)=153 and replacing 5 by 7 gives 297.  
**Artifacts:** REVIEW.tsv:57, THREE/RESULTS_INDEX.md:99 feedback.md and REPORT.md §THREE-017, outbox.jsonl, menu.py, menu.log.  
**Priority:** high

**R-TWO-058 | THREE-018 Single-symbol feedback**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-015 singleton blocks. K=Θ_s(n^floor(s/2)) by alternating marker zones and cuts. Cut every second transition. A fixed singleton encoder admitting three marker locations must handle every direction at middle, so at most two per zone.  
**Artifacts:** REVIEW.tsv:58, THREE/RESULTS_INDEX.md:105 feedback.md and REPORT.md §THREE-018, outbox.jsonl.  
**Priority:** high

**R-TWO-059 | THREE-019 Flexible partitions**  
**Status:** Unconditional  
**Summary & key equation(s):** Direction schedules, observer selects one of K n-bit product encoders unless stated. 120/THREE-015,016. At most 16 encoders through three switches. At four or more n≤2(1+K(b−1))3^K even for arbitrary varying disjoint groups of size ≤b. Greedy independent positions lose ≤1+K(b−1) each. Two isolated changes cost four switches. Upper 2 offsets ×2 slopes ×4 endpoint options.  
**Artifacts:** REVIEW.tsv:59, THREE/RESULTS_INDEX.md:111 feedback.md and REPORT.md §THREE-019, outbox.jsonl.  
**Priority:** highest

**R-TWO-060 | THREE-020 One parity covers seven switches**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-019 with global parity. K_s(n)≤64 at s≤7. Uniform pair slope leaves at most one singular pair, corrected without its position. n=1–5 checked fully, n=8–10 plan counts 6561,18915,50601. Offset leaves ≤3 changes inside pairs so minority slope fails once at most. Correction outside singular image forces parity zero, then functional kills remaining kernel. Counts from summing 3·2^i C(n−1,i).  
**Artifacts:** REVIEW.tsv:60, THREE/RESULTS_INDEX.md:117 threshold.md §§Model,020,Evidence, threshold.py, threshold.log, outbox.jsonl.  
**Priority:** highest

**R-TWO-061 | THREE-041 Reduction at the later peak**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-040 leaves only p single-flip alternatives to an intact group. Total ≤N+pR+b−(p−1)d. ?Single flips after peak give negative d coefficient by charging residual R−d per position. Need verify no second flip during a tie.  
**Artifacts:** REVIEW.tsv:61, THREE/RESULTS_INDEX.md:243 symmetric.md §041.  
**Priority:** highest

**R-TWO-062 | THREE-042 Orbit search and ordering failures**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 33 SAMcalc comparisons, selected optimal recurrences, 78 completed wider scans before timeout, 5375 rule-zero/formula comparisons and 900 randomized checks. Nearest-boundary ordering fails n=7,b=3 at 26 vs 25. Replaced by 120/THREE-039. ?greedy.log confirms 26 versus 25. Wider scan truncation and distinct randomized input count unverified.  
**Artifacts:** REVIEW.tsv:62, THREE/RESULTS_INDEX.md:249 symmetric.md §042. symmetric.py, census.py, wider.py, greedy.py, trial.py, formula.py and matching .log files. No native controls.  
**Priority:** high

**R-TWO-063 | THREE-043 Weighted thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-037,120/ONE-001. Nonextreme threshold weighted price ≥S+b max over most expensive suffixes of length ≤max(k,n−k+1) of sum plus smallest. Exact at one fault. Fixed-location lower sketch corrected to place ones last outside suffix. Outside suffix place ones last to prevent early certificate. At one dissent budget exhausted so descending verification pays at most suffix plus its smallest repeated cost.  
**Artifacts:** REVIEW.tsv:63, THREE/RESULTS_INDEX.md:255 majority.md §043, outbox.jsonl, weightcheck.py, weightcheck.log, weightcheck.pkl.gz.  
**Priority:** high

**R-TWO-064 | THREE-044 Switching obstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-043 majority three, a≤p≤c. In addition to baseline B need min over t=0..R of max(c(2R−1)+a+pt, cR+(2a+p)R−a−(2a−p)t). Missing-a predecessor corrected. ?Two competing lines cross at t=R−(b(c−p)+p)/(2a) by subtraction (recheck constant via 053). Need verify forced path when predecessor absent.  
**Artifacts:** REVIEW.tsv:64, THREE/RESULTS_INDEX.md:261 majority.md §044, comparemaj.py, comparemaj.log, comparemaj2.py, comparemaj2.log, outbox.jsonl.  
**Priority:** highest

**R-TWO-065 | THREE-045 Fractional slope on three bits**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-035,044. Prices (1,1,2), exact 4R+floor((R−1)/2). Opposite cheap margins determine timing of expensive verification. Using 053 q=floor(b/2), r≤1 gives 4R+q. Replaced grid remains separate.  
**Artifacts:** REVIEW.tsv:65, THREE/RESULTS_INDEX.md:267 majority.md §045, maj.cpp, maj.in, maj.log, majority_actions.cpp, majority_actions.log, pricegrid.cpp, pricegrid.log. Replacement action grid in 131.  
**Priority:** highest

**R-TWO-066 | THREE-046 Weighted tests and correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-043 strict in 21 of 366 SAMcalc plans. Initial majority candidate failed 633 times. Corrected 120/THREE-044 matches all 4004 cases. Full identity price attains B when p≥2a or c≥2a+p. ?comparemaj2.log gives 4004 zero mismatches. Need recover 633 failures against initial candidate independently.  
**Artifacts:** REVIEW.tsv:66, THREE/RESULTS_INDEX.md:273 majority.md §§046–047, same files as 043–045, no native controls.  
**Priority:** high

**R-TWO-067 | THREE-047 All weighted majorities of three**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** General attainment of 120/THREE-044. Resolved by 120/THREE-048–053. Resolved in parent via 048–053.  
**Artifacts:** REVIEW.tsv:67, THREE/RESULTS_INDEX.md:279 majority.md §047.  
**Priority:** high

**R-TWO-068 | THREE-048 Exact adaptive price of weighted majority**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-044 lower attained for every triple 0<a≤p≤c, closing 120/THREE-047. Price min-max in weighted.md §048, quotient form 053. ?At t=b−q line difference r−p makes quoted minimum consistent. Universal strategy relies on 051–052 transition coverage.  
**Artifacts:** REVIEW.tsv:68, THREE/RESULTS_INDEX.md:285 weighted.md §§048–052, majority.md §044, ../ONE/REPORT.md §§001,049, outbox.jsonl.  
**Priority:** highest

**R-TWO-069 | THREE-049 Safe commitment**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-048. Matched-pair reserve U, excess F, two terminal inequalities D,E≤0 pay for resolving z and then residual OR or AND. ?D,E≤0 give complementary terminal budgets by substituting K=AM−F. Residual OR formula at X=0 needs verification.  
**Artifacts:** REVIEW.tsv:69, THREE/RESULTS_INDEX.md:291 weighted.md §049, invariant.py, invariant.log.  
**Priority:** high

**R-TWO-070 | THREE-050 Preparing the expensive bit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-049. Read z until fixed or W<c. Inequality (5) retained through all updates, by 12 nonnegative polynomial expansions. ?Poly.log certifies polynomial component. Need link each interval premise to actual z update.  
**Artifacts:** REVIEW.tsv:70, THREE/RESULTS_INDEX.md:297 weighted.md §050, poly.py, poly.log, algh.py, algh.log.  
**Priority:** high

**R-TWO-071 | THREE-051 Mixed cheap leaders**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-049,050. Safe transitions via (1)–(6), roles exchanged at z tie. ?At m>h second clause of (6) drops out. Preservation through tie exchanging q,v remains to check.  
**Artifacts:** REVIEW.tsv:71, THREE/RESULTS_INDEX.md:303 weighted.md §051, invariant.py, invariant.log, algebra.py, algebra.log, algb.py, algb.log.  
**Priority:** high

**R-TWO-072 | THREE-052 Opposing leaders and implementation corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-051 completed via negative-margin excursion. Fixed-z evaluator corrected after seven script variants. 3000 seeded checks, explicit invariants on 2743 cases. ?invariant.log reaches 1108030 in last counter. Negative excursion termination and fixed-z evaluator equivalence remain.  
**Artifacts:** REVIEW.tsv:72, THREE/RESULTS_INDEX.md:309 weighted.md §052 and Search history, react.py, react2.py through react8.py with matching .log files, randommaj.py, randommaj.log, invariant.py, invariant.log. No native control.  
**Priority:** highest

**R-TWO-073 | THREE-053 Arbitrary exact period in three binary sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-048. For p<2a,c<2a+p write b(c−p)=2aq+r. Price a+p+c+b(2p+c)+(2a−p)q+(r−p)₊. Prices (d,d,d+2) realize every d≥2 with slope 3d+3. Corrected additive baseline error, matches 5915 recurrence checks and 40 retained plans. Substitute t=b−q. Moving down costs J≥(r−p)₊, moving up raises first by p. For d,d,d+2 correction relative to slope is −min(b mod d,d−b mod d), zero precisely at multiples.  
**Artifacts:** REVIEW.tsv:73, THREE/RESULTS_INDEX.md:315 modulus.md, closed0.py, closed0.log, closed.py, closed.log, weightcheck.pkl.gz, maj.cpp.  
**Priority:** highest

**R-TWO-074 | THREE-054 Formal checks of obstruction and price algebra**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-021 template impossibility under the two count equations, 050 twelve polynomial inequalities, 053 integer contest minimization. Intermediate strictness error fixed by q≠b for b>0. Lemma.log countObstruction and noHomogeneous, Poly.log intervals and Quotient.log minimizer cover algebra. Endpoint q<b follows from c−p<2a for b>0.  
**Artifacts:** REVIEW.tsv:74, THREE/RESULTS_INDEX.md:321 LEAN_INDEX.md, Lemma.lean, Lemma.log, Quotient.lean, Quotient.initial.log, Quotient.log, makepoly.py, Poly.lean, Poly.log.  
**Priority:** high

**R-TWO-075 | THREE-055 Recovering costs from bills**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-053. For positive sorted integer prices, S,s,t,λ recover every nonaffine triple by the three branches in quotes.md. Affines agree iff S,s agree. Among prices through 60, S,s,λ leave 59 ambiguous groups. At S=92 three pairs have disjoint joint allowance requirements for a common extra observation given the slope. ?I versus II differs by E(1−s/(3t+E))/t. III distinct except common boundary. Enumeration of 59 ambiguous groups needs full regrouping.  
**Artifacts:** REVIEW.tsv:75, THREE/RESULTS_INDEX.md:327 quotes.md §055, inverse.py, decoder.py, disjoint.py and matching logs.  
**Priority:** highest

**R-TWO-076 | THREE-056 Packing two statistics into one quote**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-055. Query at 0 then L±1 for L>16S³ divisible by 1 through 2S. V_(L+1)=Lλ+V₁ identifies λ by rational spacing. Denominators ≤2S give spacing ≥1/(4S²). L divisible by all periods gives V1 by remainder and slope by separation.  
**Artifacts:** REVIEW.tsv:76, THREE/RESULTS_INDEX.md:333 quotes.md §056.  
**Priority:** highest

**R-TWO-077 | THREE-057 Fixed lists fail**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-055. Two nonlinear triples and one affine triple agree through B for every B via a≥6B+10. For both triples q=0 and r≤6B≤p, same sum and 2p+c. Uniform triple a+1 also shares these bills.  
**Artifacts:** REVIEW.tsv:77, THREE/RESULTS_INDEX.md:339 quotes.md §057.  
**Priority:** high

**R-TWO-078 | THREE-058 A finite obstruction to two adaptive quotes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-053,055,056. Thirteen pairs cover all residue pairs mod 12. Scaling aligns the first answer, forcing a second collision even on nonaffine triples. Initial mixed cover at 4, corrected missing import, smaller trials and 144 SAMcalc witnesses included. verify.py independently tests all 13 masks over two cycles and every ordered residue pair. Equal slope extends collisions. Scale each pair by common first bill multiple divided by own bill.  
**Artifacts:** REVIEW.tsv:78, THREE/RESULTS_INDEX.md:345 quotes.md §058, universal.py, nonlinear.py, cover12.py and matching logs.  
**Priority:** highest

**R-TWO-079 | THREE-059 Sharp multiplicity of slope ambiguity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-055. For real positive sorted nonaffine triples with given S,s,λ at most three solutions. Two R roots exclude all L roots. Attained by S=92,s=12. Integer branch scans through S=400 and dyadic comparison through S=550. ?Vieta R product s(S−s)/2 forces S>9s for two roots. Need verify L exclusion over entire real interval and scan counts.  
**Artifacts:** REVIEW.tsv:79, THREE/RESULTS_INDEX.md:351 count.md §059, fibers.py, triples.py and .log files.  
**Priority:** high

**R-TWO-080 | THREE-060 Four quotes with cubic maximum budget**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-059,056. Use budget 16S³+1 for λ, then product of at most three 2a values minus one for t. Positive integer prices. Slope error ≤S/(16S³+1) below half spacing. Product ≤8S³ returns −1 residue simultaneously conditional on 059.  
**Artifacts:** REVIEW.tsv:80, THREE/RESULTS_INDEX.md:357 count.md §060.  
**Priority:** high

**R-TWO-081 | THREE-111 Cascade trials**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-030. 72 of 360 five-position candidates had one pure profile missing. X-only one-profile rank-one update found none, broader single case and two-state cycle constraints also failed. Superseded design in 109. Local controls. Retain 72 near misses and failed cycle constraints, replaced by 109.  
**Artifacts:** REVIEW.tsv:81, THREE/RESULTS_INDEX.md:663 newmenu.md §111, cascade.py, casc1.py, casc2.py, casc3.py, cycle.py and matching logs.  
**Priority:** medium

**R-TWO-082 | THREE-112 Parity coloring on free lines**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-027,028. With two encoders every free line uses each nonzero parity color once. Sum of labels modulo three satisfies this in isolation. Two preimages contribute odd incidence each hence parity XOR zero. Three nonzero labels with zero XOR are distinct. Modulo-three labels cycle along any line.  
**Artifacts:** REVIEW.tsv:82, THREE/RESULTS_INDEX.md:669 newmenu.md §112, line.py, line.log.  
**Priority:** medium

**R-TWO-083 | THREE-113 Four outer variables admit a pair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/THREE-029. Fix a direction in the middle. 1876 masks from 168192 sets admit a disjoint pair. Lower bound at larger lengths still open. Local search. Four-variable disjoint pair retained, no extension inferred.  
**Artifacts:** REVIEW.tsv:83, THREE/RESULTS_INDEX.md:675 newmenu.md §113, local.cpp, ./local 4, local.log.  
**Priority:** medium

**R-TWO-084 | THREE-114 Individual certificate search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-072,073. Integer prices ≤55, period dividing 3,4,6,12,24,30 or 60 in separate tests. Targets lacking a singleton have a two-residue certificate starting at any one of 0,1,−1. Universal case open. Finite two-residue isolation leaves universal quantifier open.  
**Artifacts:** REVIEW.tsv:84, THREE/RESULTS_INDEX.md:681 newmenu.md §114, isolate.py, starquote.py, isolate.log.  
**Priority:** low

**R-TWO-085 | THREE-115 An edge-color reduction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-020,022,108. Given C edge colors guaranteeing a unique color in every induced set of 2 through D=(2s+2)(1+binom(s,2)) vertices, K_s(n)=O_s(log(C+1)) by two-bit linear relations and determinant expansion. First differing bit fails the premise. ?Unique color isolates an edge variable in determinant. Need verify for rank-two endpoints that remaining minor cannot cancel.  
**Artifacts:** REVIEW.tsv:85, THREE/RESULTS_INDEX.md:687 edge.md, algebraic derivation.  
**Priority:** high

**R-TWO-086 | THREE-116 A digit comparison resolves three singular pairs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-020,022,023,108,115. For 12≤s≤15, Ω(log log n)≤K_s(n)≤O(√log n). First differing digit, exact digit values and digit equality mask create an acyclic graph with unique direct paths between consecutive marks. ?Color count ≤b·2^(3b) permits O(b) samples on bounded active sets. Directed skip path exclusion for repeated digits remains.  
**Artifacts:** REVIEW.tsv:86, THREE/RESULTS_INDEX.md:693 trio.md §116, peer note, finite checks 119.  
**Priority:** highest

**R-TWO-087 | THREE-117 Short tags except at a rank-one obstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-022,115. Highest differing bits alone suffice for three marks except possibly when all k coincide and sibling response E=k p. Both tested orientations then fail their triangular conditions. 116 bypasses this. ?Identical k and E=kp make pMk simultaneously required and forbidden. Need check orientation exhaustion for unequal k.  
**Artifacts:** REVIEW.tsv:87, THREE/RESULTS_INDEX.md:699 trio.md §117, algebraic calculation, peer note.  
**Priority:** high

**R-TWO-088 | THREE-118 Longer mark chains**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-116. Acyclic unique paths with compatible link matrices would extend the construction. Repeated level demands across branches can conflict. Optimal growth beyond eleven open. Long chains may repeat incompatible labels. Keep open.  
**Artifacts:** REVIEW.tsv:88, THREE/RESULTS_INDEX.md:705 trio.md §118.  
**Priority:** high

**R-TWO-089 | THREE-119 Finite tag verification**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/THREE-116. Path checks on 560 and 2300 triples at 16 and 25 groups, one binary rank test each, six SAMcalc cases of 4096 differences. ?C(16,3)=560 and C(25,3)=2300, latter histogram 1071+872+357. Need verify rank construction against path masks.  
**Artifacts:** REVIEW.tsv:89, THREE/RESULTS_INDEX.md:711 checks.md §119, trio.py, trio.log.  
**Priority:** medium

**R-TWO-090 | THREE-120 Formal all-tail rescue**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/THREE-109. Lean checks finite prefix and conditional implication to boundary=0 and good C for arbitrary valid tail under two-change budget. Repair2.log confirms prefixCheck, cost, endpoint, rescue. Sum rotations modulo three determines endpoint with ≤2 changes, conditional on valid tail.  
**Artifacts:** REVIEW.tsv:90, THREE/RESULTS_INDEX.md:717 checks.md §120, Repair.lean, Repair.log, Repair2.log.  
**Priority:** high

