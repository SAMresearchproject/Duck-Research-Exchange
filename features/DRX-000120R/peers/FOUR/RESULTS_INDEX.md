**R-FOUR-001 | Weighted sensitive source**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-001 (Unconditional, checked) Repeatable table with one sensitive star, b substitutions, increasing costs. Adaptive (b+1)Sₙ+b max(cᵢ−Sᵢ₋₁), fixed (2b+1)Sₙ. Includes OR and parity. Descending threshold strategy charges dissent x minus cheaper suffix. Last prefix coordinate to b+1 can be switched after b, forcing b more over baseline on prefix and one need not count suffix. Fixed balls intersect at 2b. At b=0 both equal total.  
**Artifacts:** REVIEW.tsv L1, ONE/REPORT.md §ONE-001. prices.py, prices.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-002 | Initial prices**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002 (Unconditional, checked) 120/ONE-001 binary product checks, 235 agreements. SAMcalc 3.5.0 replay identical, verify.py and checks independently evaluate 235 via residual maxima.  
**Artifacts:** REVIEW.tsv L2, ONE/REPORT.md §ONE-002. prices.py, prices.log. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-003 | Discovery adapter**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-003 (Open / Diagnostic, context) GEN3_RESULT_DISCOVER failed field validation, no control declared. ONE_RETAIN rejected fields at execution, no control. Use ObservationPlan for minimax.  
**Artifacts:** REVIEW.tsv L3, ONE/REPORT.md §ONE-003. menu.txt, retain.json, retain.submitted.json, retained.json key ONE_RETAIN FAILED. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-004 | Residual price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-004 (Unconditional, checked) Extends 120/ONE-001 on full products to arbitrary consistent histories. Decreasing costs, active gaps g≤r, tie flags z. Cost Σcz+max_k[r cₖ+Σ_{j≤k}cⱼ(r+1−gⱼ−zⱼ)]. Product penalties add. Winner takes ≤positive part(r+1-gap)+penalty since nonleader already pays gap. Convex budget vertices give prefix plus tied suffix. Switching last prefix finisher at r-gap leaves runner feasible with r spent, ties outside still variable even at r=0.  
**Artifacts:** REVIEW.tsv L4, ONE/REPORT.md §ONE-004. residual.py, residual.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-005 | Residual enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-005 (Unconditional, checked) 120/ONE-004 binary active gaps, 1191 agreements. verify.py checks all 1191 by sorting active gaps including ties.  
**Artifacts:** REVIEW.tsv L5, ONE/REPORT.md §ONE-005. residual.py, residual.log. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-006 | Forced action price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-006 (Unconditional, checked) 120/ONE-004 full product. Every active tie is optimal. Unique leader j costs max(V,max_{k<j} Fₖ+cⱼ). Inactive queries add their cost. Leader removes one prefix vote, ties also save suffix cost. Dissent lowers budget, new tie absorbed by earlier pivot. Later pivot k loses at least c_k plus intervening costs B excluding j (count k twice). If B<c_j compare j instead, excess ≤(r−1)(B−c_j). Inactive truth leaves V.  
**Artifacts:** REVIEW.tsv L6, ONE/REPORT.md §ONE-006. opening.py, opening.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-007 | Forced action checks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-007 (Unconditional, checked) 120/ONE-006 binary grid, 3345 actions agree. verify.py recomputed both binary successor prices from changed gap and dissent budget on all 3345.  
**Artifacts:** REVIEW.tsv L7, ONE/REPORT.md §ONE-007. opening.py, opening.log. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-008 | Prefix conjecture superseded by ONE-006**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-008 (Control / Failed-as-declared, context) 120/ONE-006 costs (6,3,2), r=2, gaps one. Forced prices (26,27,26) refute prefix. Mathematical counterexample, no engine control. F=(24,24,26), earlier maximum plus middle price is 27 vs last 26. Use 006.  
**Artifacts:** REVIEW.tsv L8, ONE/REPORT.md §ONE-008. hole.py, hole.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-009 | Feedback delay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-009 (Unconditional, checked) 120/ONE-004 simplex argument. Product reconstruction with arbitrary mandatory opening counts m costs maxₖ Bₖ with prefix counts max(m,b+1), pivot max(m,2b+1), suffix max(m,1). Supersedes restricted m≤b+1 handoff. Convex max of prepaid and threshold costs per coordinate sums to maximum at single dissent allocation. Switch last underpaid prefix coordinate or pivot inside fully prepaid prefix. Premium ≤b times pivot even for overpayment.  
**Artifacts:** REVIEW.tsv L9, ONE/REPORT.md §ONE-009. batch.py, longbatch.py, allbatch.py. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-010 | Batch checks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-010 (Unconditional, checked) 120/ONE-009 overlapping grids 2496,342,12963 comparisons all agree. verify.py enumerated minority vectors with sum≤b and used residual V, checks confirms three grid counts including overpayment.  
**Artifacts:** REVIEW.tsv L10, ONE/REPORT.md §ONE-010. batch.log, longbatch.log, allbatch.log and matching .py files. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-011 | One feedback encodes subset sum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-011 (Unconditional, checked) 120/ONE-001 product, b=1. Exact two-round cost 2C+min_L max(L,a−L), L subset sums excluding one maximum a. At a=2T equality to 2C+T decides subset target T. By 015 with two groups final sum L and first maximum a give competing premiums L,a−L. Largest last already costs a. Equality at T for a=2T forces L=T.  
**Artifacts:** REVIEW.tsv L11, ONE/REPORT.md §ONE-011. subset2.py, subset2.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-012 | Concentrated dissent**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-012 (Unconditional, checked) 120/ONE-004 fixed continuation needs 2r+1−g on active coordinates. Unanimity and ≤n single-column patterns price any two-round opening. Equal prices attain adaptive optimum. Residual balls radii r,r−g force 2r+1−g. For active overpaid i, 2d_i≥D+m_i−b implies D−2d_j≥m_i−b so concentrating m_i−b preserves all other active coordinates and weakly increases bills.  
**Artifacts:** REVIEW.tsv L12, ONE/REPORT.md §ONE-012. twoverify.py, twoverify.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-013 | Two-round grids**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-013 (Unconditional, checked) 120/ONE-012 agrees in 856 weighted cases. 123/195 grids strict premium. 455 corrected subset agreements. Recount twoverify.log 856 true, rounds.log 123 false of 195. Grid size 36×6+64×10. At b=2 costs 2,1 opening 3,3 costs 13 worst, 3,2 costs 12 (dissent leaves cheap inactive), unrestricted 11.  
**Artifacts:** REVIEW.tsv L13, ONE/REPORT.md §ONE-013. twoverify.py, twoverify.log, rounds.py, rounds.log, subset2.py, subset2.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-014 | Skipped vote accounting fault**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-014 (Open / Diagnostic, context) 226/455 mismatches from omitted required vote, superseded by 120/ONE-013. subset.log 226 false, subset2.log 455 true. Even after split skipped alphabet retains two truths.  
**Artifacts:** REVIEW.tsv L14, ONE/REPORT.md §ONE-014. subset.py, subset.log, REPORT.md §ONE-013. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-015 | Ordered partitions**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-015 (Unconditional, checked) 120/ONE-011 b=1, R rounds, premium over 2C minimizes maximum last-group sum and earlier price less later sums. Group by second vote on unanimous path. Split at i forces third and saves at most one per later coordinate. Initial singles plus scheduled seconds and final triples attain all bounds including empty groups.  
**Artifacts:** REVIEW.tsv L15, ONE/REPORT.md §ONE-015. partitions.py, partitions.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-016 | Sharp feedback depth**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-016 (Unconditional, checked) 120/ONE-001,004,015 product n≥2 b≥1. All prices achieve minimax in n+b−1 rounds, powers of two require that depth. At most b dissent rounds beyond n−1 stages, last batch needed only if <b charged. Powers force b distinct batches since continuing opposite locks suffix at singles and agreeing locks pivot at current count by 004. Remaining premium one forces strict descending seconds by suffix equality.  
**Artifacts:** REVIEW.tsv L16, ONE/REPORT.md §ONE-016. latency.py, latency.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-017 | Round checks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-017 (Unconditional, checked) 120/ONE-016 five binary searches return depths 2,3,4,3,4. ONE-015 evaluated on 1045 grids. latency.log five successes and eleven misses match depths n+b−1 (sum depths 16). Partition grid sum n choose(n+4,4) over n=2..5 equals 1045.  
**Artifacts:** REVIEW.tsv L17, ONE/REPORT.md §ONE-017. latency.py, latency.log, partitions.py, partitions.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-018 | Reverse greedy depth**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-018 (Unconditional, checked) 120/ONE-015 one error. Maximize final subset sum ≤M, then absorb all prices ≤M+accumulated sum at each reverse round. Largest affordable final subset dominates from reverse step two by threshold inclusion, then induction. Empty reachable increment means fixed point.  
**Artifacts:** REVIEW.tsv L18, ONE/REPORT.md §ONE-018. greedy.py, greedy.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-019 | Power price curve**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-019 (Unconditional, checked) 120/ONE-018 one error and powers of two, premium over 2C equals 2^(n−R) for 2≤R≤n. At M=p reverse closure reaches 2p then doubles at least. Below p second group reaches ≤p, subsequent threshold ≤2q−1+M<4q. R=1 requires triples.  
**Artifacts:** REVIEW.tsv L19, ONE/REPORT.md §ONE-019. greedy.py, greedy.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-020 | Premium boundaries**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-020 (Unconditional, checked) 120/ONE-018,019 greedy matches 1045 enumeration boundaries and 66 powers cases. greedy.log 1111 true=1045+sum(n−1), n=2..12 for powers. Boundary follows from 018 applied to 015 and integral prices.  
**Artifacts:** REVIEW.tsv L20, ONE/REPORT.md §ONE-020. greedy.py, greedy.log, partitions.log. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-021 | Weighted tail reserves**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-041 (Unconditional, pending) 120/ONE-040 construction. Horizon t admits b/(1+E) up to small constant times λ^t/(1+t)^γ. Equal factors yield power sum. Next examine cited source and derive Weighted tail reserves  
**Artifacts:** REVIEW.tsv L21, ONE/REPORT.md §ONE-041. full_rate.md. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-022 | Prepaid continuation lower bound**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-042 (Unconditional, pending) 120/ONE-036,037,040–041. Forced slower growth after excess prepayment ensures positive fraction of rounds available for lower recurrence. Matching capacity upper bound. Next examine cited source and derive Prepaid continuation lower bound  
**Artifacts:** REVIEW.tsv L22, ONE/REPORT.md §ONE-042. full_rate.md. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-023 | Unbounded correction exponents**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-043 (Unconditional, pending) 120/ONE-040 prepend 5/3 times first price and rescale families with repeated 3/2. Arbitrarily large integer and half-integer γ. Next examine cited source and derive Unbounded correction exponents  
**Artifacts:** REVIEW.tsv L23, ONE/REPORT.md §ONE-043. full_rate.md, resonance.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-024 | Factor classification and repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-044 (Unconditional, pending) 120/ONE-040,043 15688 lists, 1449 positive γ. Replaced ineligible tied example with (20,12,9,3). Next examine cited source and derive Factor classification and repair  
**Artifacts:** REVIEW.tsv L24, ONE/REPORT.md §ONE-044. resonance_initial.py, resonance_initial.log, resonance.py, resonance.log, rates.py, stages.py. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-025 | Redundant adaptive sensor**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-045 (Unconditional, pending) 120/ONE-001 weighted occupancy, exactly one occupied among n. Removing the costliest singleton preserves adaptive price (b+1)S+b max_{i<n}(cᵢ−sum earlier). Next examine cited source and derive Redundant adaptive sensor  
**Artifacts:** REVIEW.tsv L25, ONE/REPORT.md §ONE-045. single.md, singles2.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-026 | Strict fixed benefit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-046 (Unconditional, pending) 120/ONE-045 fixed savings b max(0,S−cₙ) from costliest sensor. Next examine cited source and derive Strict fixed benefit  
**Artifacts:** REVIEW.tsv L26, ONE/REPORT.md §ONE-046. single.md, singles2.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-027 | Two failed extensions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-047 (Control / Failed-as-declared, pending) 120/FOUR-019 threshold extension gives 6 vs slope 7 for (2,3,3). Missing cheaper votes in preliminary finite rule caused 42 failures, superseded by 045. No native control declaration. Next examine cited source and derive Two failed extensions  
**Artifacts:** REVIEW.tsv L27, ONE/REPORT.md §ONE-047. ../FOUR/REPORT.md §FOUR-019, single.md, singles.py, singles.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-028 | Singleton grid**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-048 (Unconditional, pending) 120/ONE-045–046 agree on 615 cases, SAMcalc adaptive full and deleted, fixed full. Next examine cited source and derive Singleton grid  
**Artifacts:** REVIEW.tsv L28, ONE/REPORT.md §ONE-048. singles2.py, singles2.log. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-029 | Unequal life star**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-049 (Unconditional, pending) 120/ONE-001,045 star with center z+1, leaves x positive and increasing costs. Price Σcx+max_i(cᵢz−Σ_{j<i}cⱼmin(xⱼ,z)). Supersedes cheapest-probe handoff with recentering. Next examine cited source and derive Unequal life star  
**Artifacts:** REVIEW.tsv L29, ONE/REPORT.md §ONE-049. residual_star.md, star.py, star.log, lives.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-030 | Costliest sensor essential**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-050 (Unconditional, pending) 120/ONE-049 three sites a<b≤c, lives (1,y,1), y≥b/(b−a). Price by+min(a,c−b) versus by+a. Sweep dominance for c_n≥sum others. Next examine cited source and derive Costliest sensor essential  
**Artifacts:** REVIEW.tsv L30, ONE/REPORT.md §ONE-050. residual_star.md, test3.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-031 | Integer bend**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-051 (Unconditional, pending) 120/FOUR-026 recurrence, 120/ONE-049. Closed evaluation via clipped adjacent integers at y−1−h/d. Next examine cited source and derive Integer bend  
**Artifacts:** REVIEW.tsv L31, ONE/REPORT.md §ONE-051. ../FOUR/REPORT.md §FOUR-026–027, residual_star.md, kink.py. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-032 | Unequal grid and failed guesses**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-052 (Control / Failed-as-declared, pending) 120/ONE-049–051. 4480 stars, 4375 triples, 455000 Bellman checks. Failed first elimination and candidate formulas superseded by 051. No declared native controls. Next examine cited source and derive Unequal grid and failed guesses  
**Artifacts:** REVIEW.tsv L32, ONE/REPORT.md §ONE-052. residual_star.md, lives.py, star.py, test3.py, explore.py, explore2.py, explore3.py, bell.py, bell2.py, kink.py and matching logs, explore.log, explore2.log, explore3.log, kink.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-033 | Every sensor necessary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-053 (Unconditional, pending) 120/ONE-049,050 costs (2,3,4) lives (1,3,1) price 10 vs deletions 13,12,11. 59 strict cases across 8855 overlapping comparisons. Next examine cited source and derive Every sensor necessary  
**Artifacts:** REVIEW.tsv L33, ONE/REPORT.md §ONE-053. omit.py, omit.log, lives.log, test3.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-034 | Costliest first or omitted**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-054 (Open / Diagnostic, pending) 120/ONE-049 conjecture V=min(star_n, cost starting n). Resolved by 057. No failures on stated grids and 500 random draws. Next examine cited source and derive Costliest first or omitted  
**Artifacts:** REVIEW.tsv L34, ONE/REPORT.md §ONE-054. top.md, top.py, top.log, stress.py, stress.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-035 | Shift and rotation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-055 (Unconditional, pending) 120/FOUR-030 shift implies negative worst at ≥2 lives. Rotation under smaller-state hypothesis and one-life relabeling. Next examine cited source and derive Shift and rotation  
**Artifacts:** REVIEW.tsv L35, ONE/REPORT.md §ONE-055. top.md, shift.py, shift.log, lip.py, lip.log, ../FOUR/REPORT.md §FOUR-030. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-036 | Single remaining boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-056 (Open / Diagnostic, pending) 120/ONE-054,055 and 120/FOUR-032 leave only second-costliest one life, negative child nonstrict. Resolved by 057. 728000 candidate recurrence checks. Next examine cited source and derive Single remaining boundary  
**Artifacts:** REVIEW.tsv L36, ONE/REPORT.md §ONE-056. frontier.py, frontier.log, ../FOUR/REPORT.md §FOUR-032. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-037 | Costliest first theorem**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-057 (Unconditional, pending) 120/ONE-049–056 and 120/FOUR-030,032. General singleton V=min(star_n,cₙ+max(V(N),V(P))). Strict positive branch forces all n negatives. Long leaves cost less in total than second-highest price. Resolves 054,056. Next examine cited source and derive Costliest first theorem  
**Artifacts:** REVIEW.tsv L37, ONE/REPORT.md §ONE-057. closure.md, ../FOUR/REPORT.md §FOUR-030,032, 2091-second handoff. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-038 | Linear-memory solver**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-058 (Unconditional, pending) 120/ONE-057 sorted prefix DP O(n² max r) operations, O(max r) memory. 8855 agreements. Next examine cited source and derive Linear-memory solver  
**Artifacts:** REVIEW.tsv L38, ONE/REPORT.md §ONE-058. closure.md, singleton_dp.py, singleton_dp.log, omit.py, lives.log, test3.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-039 | Weighted quantile stopping**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-059 (Unconditional, pending) 120/ONE-058 U=max(A(τ),max_{j<τ}min(A(j),D(j))) with τ first time remaining price sum ≤top. 8855 matches. Next examine cited source and derive Weighted quantile stopping  
**Artifacts:** REVIEW.tsv L39, ONE/REPORT.md §ONE-059. jump.md, jump.py, jump.log, star.py, omit.py. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-040 | Integral homogeneous singleton price**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-060 (Unconditional, pending) 120/ONE-057–059,120/FOUR-024. Φ=min(S*,qm+max(Aτ,Φprev)), Φ−q≤V≤Φ, slope integral for integral inputs. Sharp distinct prices (2,3,4), lives (2,6,1). Next examine cited source and derive Integral homogeneous singleton price  
**Artifacts:** REVIEW.tsv L40, ONE/REPORT.md §ONE-060. envelope.md, endpoints.py, envelope.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-041 | Lean policy repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-081 (Unconditional, pending) 120/FOUR-030,120/ONE-055,065. Arbitrary target pair-sum transfer, negative worst singleton and one-life price increment. Checked in Lean. Next examine cited source and derive Lean policy repair  
**Artifacts:** REVIEW.tsv L41, ONE/REPORT.md §ONE-081. transfer.md, Lemma.lean, Lemma.log, Singleton.lean, Singleton.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-042 | OR and identity coincide**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-082 (Unconditional, pending) 120/ONE-049 star center vs all leaves has same remaining cost as full identity at every positive life vector. Next examine cited source and derive OR and identity coincide  
**Artifacts:** REVIEW.tsv L42, ONE/REPORT.md §ONE-082. transfer.md, or_shift.py, or_shift.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-043 | Output-class transfers fail**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-083 (Control / Failed-as-declared, pending) 120/ONE-081,082. Opposite pairs alone fail 3→4. Total-gain weighted OR fails 4d+3→5d+3. Mathematical controls only. Next examine cited source and derive Output-class transfers fail  
**Artifacts:** REVIEW.tsv L43, ONE/REPORT.md §ONE-083. transfer.md, color.py, color.log, or_shift.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-044 | First grid missed weighted failure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-084 (Unconditional, pending) 120/ONE-083 initial 1995 comparisons missed ordered leaf lives (3,1), expanded OR grid 18304 verified exact agreements with ONE-082. Next examine cited source and derive First grid missed weighted failure  
**Artifacts:** REVIEW.tsv L44, ONE/REPORT.md §ONE-084. color.py, color.log, or_shift.py, or_shift.log, star.py. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-045 | Universal unit-price transfer**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-085 (Unconditional, pending) 120/ONE-081–083 arbitrary finite alphabets, nonconstant target, fixed signed change for every positive base. Nonincrease iff all gains in one class and every outsider loses their sum or more. Next examine cited source and derive Universal unit-price transfer  
**Artifacts:** REVIEW.tsv L45, ONE/REPORT.md §ONE-085. unit_transfer.md, Unit.lean. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-046 | Retry and prune**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-086 (Unconditional, pending) 120/ONE-081,085. One life increase costs ≤K, outside decrement saves ≥m down to zero. Unit-price classTransfer verified. Next examine cited source and derive Retry and prune  
**Artifacts:** REVIEW.tsv L46, ONE/REPORT.md §ONE-086. Unit.lean, Unit.log, Unit_base.lean, Unit_base.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-047 | Private-symbol lower construction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-087 (Unconditional, pending) 120/ONE-082,085 k-site separating star core and extra symbols, R≥2L gives kR−1 original price. Positive total core change forces increase. Next examine cited source and derive Private-symbol lower construction  
**Artifacts:** REVIEW.tsv L47, ONE/REPORT.md §ONE-087. unit_transfer.md, retry.py. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-048 | Transfer checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-088 (Unconditional, pending) 120/ONE-086–087. Four Lean declarations, nine tag profiles, 500 ternary simultaneous transfers, no failures. Next examine cited source and derive Transfer checks  
**Artifacts:** REVIEW.tsv L48, ONE/REPORT.md §ONE-088. Unit.lean, Unit.log, retry.py, retry.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-049 | Sharp binary price sensitivity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-089 (Unconditional, pending) 120/ONE-086,090,091 binary identity n≥3. Maximum signed price change equals largest subset sum over subsets size ≥3. Nonincrease iff largest three changes sum ≤0. Next examine cited source and derive Sharp binary price sensitivity  
**Artifacts:** REVIEW.tsv L49, ONE/REPORT.md §ONE-089. binary_law.md, Prune.lean, sharp.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-050 | Triple pruning**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-090 (Unconditional, pending) 120/ONE-081 Plan. At least three survivors, pointwise decrease saves minimum sum of decreases on a triple. Lean checked. Next examine cited source and derive Triple pruning  
**Artifacts:** REVIEW.tsv L50, ONE/REPORT.md §ONE-090. Binary.lean, Binary.log, Prune.lean, Prune.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-051 | Gain within the sole repeated label**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-101 (Unconditional, pending) 120/ONE-098,091. With ≥3 labels and singleton outside classes, maximum increase g minus least loss sum on two other rows including an outsider. Protect A hits on outsider path. Next examine cited source and derive Gain within the sole repeated label  
**Artifacts:** REVIEW.tsv L51, ONE/REPORT.md §ONE-101. reverse.md §101, reverse.py, reverse.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-052 | Grouped gains and two labels**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-102 (Unconditional, pending) 120/ONE-086,091. At least two gains confined to one class or one gain on two-label task, maximum G minus least outside loss via star or direct label bit. Next examine cited source and derive Grouped gains and two labels  
**Artifacts:** REVIEW.tsv L52, ONE/REPORT.md §ONE-102. reverse.md §102. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-053 | Multiplicity on both sides**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-103 (Open / Diagnostic, pending) 120/ONE-097,101. Mixed omission and pair criterion conjectured, refuted by 104–105. 600 and 2000 checks, C++ 8→9 at (2,3,1), no increase on 250000 trials at (3,2,1). Next examine cited source and derive Multiplicity on both sides  
**Artifacts:** REVIEW.tsv L53, ONE/REPORT.md §ONE-103. reverse.md §103, reverse.py, reverse.log, grouped.py, grouped.log, group.cpp, group.log, group2.cpp, group2.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-054 | Triangle law across two repeated labels**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-104 (Unconditional, pending) 120/ONE-094,103. Six questions with labels 0,0,1,1,2. For x>3z+b exact V=x−1+max(z+b,ceil(3z/2)). Next examine cited source and derive Triangle law across two repeated labels  
**Artifacts:** REVIEW.tsv L54, ONE/REPORT.md §ONE-104. mixed.md §104, mixedcheck.py, mixedcheck.log. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-055 | Mixed conjecture falsified**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-105 (Unconditional, pending) 120/ONE-104. z=4d,b=d+1, gain 2d, losses d, increase ceil(d/2). Smaller example 10→11. Next examine cited source and derive Mixed conjecture falsified  
**Artifacts:** REVIEW.tsv L55, ONE/REPORT.md §ONE-105. mixed.md §105, mixed.log, peer posts. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-056 | Two-label transition fails**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-106 (Control / Failed-as-declared, pending) 120/ONE-103. Local test fails 6→5,6→5,8→7. Positive-profile lifts unsuccessful, 1→0 lifts work. Superseded by 107. Next examine cited source and derive Two-label transition fails  
**Artifacts:** REVIEW.tsv L56, ONE/REPORT.md §ONE-106. mixed.md §106, transition.cpp, tr4.log, tr5.log, tr6.log, lift.py, lift2.py, ghost.py and corresponding logs, lift.log, lift2.log, ghost.log. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-057 | Five-site search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-107 (Unconditional, pending) 120/ONE-103,106. Random 250000 miss. Mask 1366 found 10→9. SAMcalc checks x=1…11 and 20 large profiles. Next examine cited source and derive Five-site search  
**Artifacts:** REVIEW.tsv L57, ONE/REPORT.md §ONE-107. mixed.md §107, loss.cpp, loss.log, all5.cpp, all5.log, mixed.py, mixed.log, mixedcheck.py, mixedcheck.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-058 | Terminal discrepancy correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-108 (Control / Failed-as-declared, pending) 120/ONE-104. Tail heuristic 3 instead of 4. Corrected terminal branch suggests ceiling. Question 1 opening fails, replaced by 6. Next examine cited source and derive Terminal discrepancy correction  
**Artifacts:** REVIEW.tsv L58, ONE/REPORT.md §ONE-108. mixed.md §108, tailprice.py, tailprice.log, tail2.py, tail2.log, peer posts. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-059 | Directional price game**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-109 (Unconditional, pending) 120/ONE-086,108. Unit cost, any alphabet. max(V0,x+F)≤V≤max(M−1,x+F) by charging replies matching A and terminal cover. Next examine cited source and derive Directional price game  
**Artifacts:** REVIEW.tsv L59, ONE/REPORT.md §ONE-109. direction.md §109. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-060 | Sharp tail onset**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-110 (Unconditional, pending) 120/ONE-109,090. Constant probes handled at x=1 by pair and retained constant. Threshold M−1−F attained by m-row star plus all ones. Next examine cited source and derive Sharp tail onset  
**Artifacts:** REVIEW.tsv L60, ONE/REPORT.md §ONE-110. direction.md §110, peer post. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-061 | Lower envelope need not suffice**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-111 (Control / Failed-as-declared, pending) 120/ONE-109. 500 checks pass, 20 strict lower bounds including binary trial 104 cost 7 versus 6. Next examine cited source and derive Lower envelope need not suffice  
**Artifacts:** REVIEW.tsv L61, ONE/REPORT.md §ONE-111. direction.py, direction.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-062 | Hardest-pair tail slope**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-112 (Unconditional, pending) 120/ONE-109. Arbitrary positive prices and labels. V=px+F from x≥1+K(M−1)/δ, p maximum cheapest opponent separator, δ nearest distance to a distinct price or zero. Next examine cited source and derive Hardest-pair tail slope  
**Artifacts:** REVIEW.tsv L62, ONE/REPORT.md §ONE-112. weightedtail.md §112, peer post. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-063 | Constant probes collapse**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-113 (Unconditional, pending) 120/ONE-081. W=V−px lies in [0,K(M−1)]. From x≥2 W=min(B,Wprev+c−p). Splits stabilize by induction. Next examine cited source and derive Constant probes collapse  
**Artifacts:** REVIEW.tsv L63, ONE/REPORT.md §ONE-113. weightedtail.md §113. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-064 | Gap controls onset**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-114 (Unconditional, pending) 120/ONE-113. F−W≤max(0,K(M−1)−δ(x−1)). Local gap replaces global minimum. Next examine cited source and derive Gap controls onset  
**Artifacts:** REVIEW.tsv L64, ONE/REPORT.md §ONE-114. weightedtail.md §114. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-065 | Near-sharp delayed onset**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-115 (Unconditional, pending) 120/ONE-112. M unit-life leaves, singleton price p, shared ε surcharge. V=min(p(x+M−1),(p+ε)x). Next examine cited source and derive Near-sharp delayed onset  
**Artifacts:** REVIEW.tsv L65, ONE/REPORT.md §ONE-115. weightedtail.md §115, localgap.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-066 | Intercept without large lives**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-116 (Unconditional, pending) 120/ONE-113. Slope-preserving recursion plus x=1 constant option computes F independent of onset in state count. Next examine cited source and derive Intercept without large lives  
**Artifacts:** REVIEW.tsv L66, ONE/REPORT.md §ONE-116. weightedtail.md §116, intercept.py, peer post. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-067 | Tail verification**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-117 (Unconditional, pending) 120/ONE-112–116. 250 seeded tables and twelve onset examples. Global and local gap bounds and recursion match. Next examine cited source and derive Tail verification  
**Artifacts:** REVIEW.tsv L67, ONE/REPORT.md §ONE-117. weightedtail.py, localgap.py, intercept.py, matching logs. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-068 | Pair excess stabilizes sharply**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-118 (Unconditional, pending) 120/ONE-109,086. Two distinct labels at x,y. Excess H over pair satisfies L≤H≤max(L,M−min(x,y)). Equality on zero, ones and unit vectors. Next examine cited source and derive Pair excess stabilizes sharply  
**Artifacts:** REVIEW.tsv L68, ONE/REPORT.md §ONE-118. pairtail.md §118, peer posts. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-069 | Negative reply price recurrence**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-119 (Unconditional, pending) 120/ONE-118. Minimum pair excess via edge values or questions at reply price matches minus one. Ignore negative self, exclude nonnegative self. Next examine cited source and derive Negative reply price recurrence  
**Artifacts:** REVIEW.tsv L69, ONE/REPORT.md §ONE-119. pairtail.md §119. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-070 | Finite pair bound**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-120 (Unconditional, pending) 120/ONE-119,109. Induct on other lives then x+y, matching both spends one outsider, matching neither saves one. Next examine cited source and derive Finite pair bound  
**Artifacts:** REVIEW.tsv L70, ONE/REPORT.md §ONE-120. pairtail.md §120. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-071 | Maximum over separating signatures**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-121 (Unconditional, pending) 120/ONE-119. L maximum within signatures. Third-symbol groups zero. Edge-only shortcut disproved 3 versus 2. Next examine cited source and derive Maximum over separating signatures  
**Artifacts:** REVIEW.tsv L71, ONE/REPORT.md §ONE-121. pairtail.md §121, pairstrong.log, corrected handoff. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-072 | Pair grid checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-122 (Control / Failed-as-declared, pending) 120/ONE-118–121. All 300 grids obey sharp bound. Sum shortcut fails in 175. Edge-only assertion stopped first diagnostic. Next examine cited source and derive Pair grid checks  
**Artifacts:** REVIEW.tsv L72, ONE/REPORT.md §ONE-122. pairtail.py, pairtail.log, pairedge.py, pairedge.log, pairstrong.py, pairstrong.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-073 | Capped savings equivalence**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-123 (Unconditional, pending) 120/ONE-109,086. Nonconstant unit task, D=sum−1−V. D≥t iff capped lives at t also save t. Plateau above D, doubling search. Next examine cited source and derive Capped savings equivalence  
**Artifacts:** REVIEW.tsv L73, ONE/REPORT.md §ONE-123. savings.md §123, peer posts. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-074 | Lean cap certificate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-124 (Unconditional, pending) 120/ONE-123,088. removeLife budget max(B−1,M−1), capSavings iff for simultaneous reductions retaining t and total ≥t+1. Next examine cited source and derive Lean cap certificate  
**Artifacts:** REVIEW.tsv L74, ONE/REPORT.md §ONE-124. Cap.lean, Cap.log, Savings.lean, Savings.log, checkcap.sh, checksavings.sh. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-075 | Any number of large allowances**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-125 (Unconditional, pending) 120/ONE-123,118. H=V−Σx+1, infimum L. H≤max(L,M−min x) even if L is minus infinity. Full price iff truthful depth n−1. Next examine cited source and derive Any number of large allowances  
**Artifacts:** REVIEW.tsv L75, ONE/REPORT.md §ONE-125. savings.md §125. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-076 | Truthful saving scales**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-126 (Unconditional, pending) 120/ONE-086, FOUR handoff 5267. D(r)≥min(r)·D(ones) by threshold repetition. Resolves uniform question. Next examine cited source and derive Truthful saving scales  
**Artifacts:** REVIEW.tsv L76, ONE/REPORT.md §ONE-126. savings.md §126. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-077 | Cap checks and corrected budgets**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-127 (Control / Failed-as-declared, pending) 120/ONE-124. Inference and insufficient budget arguments corrected. SAMcalc 500 profiles passed. Next examine cited source and derive Cap checks and corrected budgets  
**Artifacts:** REVIEW.tsv L77, ONE/REPORT.md §ONE-127. cap.py, cap.log, Cap_failed.lean, Cap_failed.log, Savings_failed.lean, Savings_failed.log, successors Cap.lean and Savings.lean. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-078 | Row-specific weighted savings**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-128 (Unconditional, pending) 120/ONE-123. D_K≥t iff capped at ceil(t/δᵢ), gap from maximum to largest strictly lower cheapest opponent separation or zero. Next examine cited source and derive Row-specific weighted savings  
**Artifacts:** REVIEW.tsv L78, ONE/REPORT.md §ONE-128. wcap.md §128, peer posts. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-079 | Weighted deletion**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-129 (Unconditional, pending) 120/ONE-113,124. V(x,v)≤max(0,V(x+1,v)−K,K(M−1)+(K−δₚ)x). Next examine cited source and derive Weighted deletion  
**Artifacts:** REVIEW.tsv L79, ONE/REPORT.md §ONE-129. wcap.md §129, WeightedCap.lean for common gap. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-080 | Sharpness and benchmark failure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-130 (Unconditional, pending) 120/ONE-115,128. Pair savings δx attain the cap. Using maximum cheapest separator as benchmark instead gives decreasing savings max(0,p(M−1)−εx). Next examine cited source and derive Sharpness and benchmark failure  
**Artifacts:** REVIEW.tsv L80, ONE/REPORT.md §ONE-130. wcap.md §130. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-081 | Compressed singleton action**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-141 (Unconditional, pending) 120/ONE-081,086. At maximum price, singleton optimum allows one life descent preserving deficit and nesting optimal starts. Some optimal action ordinary or compressed to one. Next examine cited source and derive Compressed singleton action  
**Artifacts:** REVIEW.tsv L81, ONE/REPORT.md §ONE-141. jump.md §141. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-082 | Charged branch count**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-142 (Unconditional, pending) 120/ONE-128,141. Before target T fewer than 2T charged life losses. Generating series at .63 gives <5·56^T profiles when n≤2T+1. Next examine cited source and derive Charged branch count  
**Artifacts:** REVIEW.tsv L82, ONE/REPORT.md §ONE-142. jump.md §142, peer post. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-083 | Compressed search checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-143 (Unconditional, pending) 120/ONE-141. SAMcalc 1000 tables, 2000 comparisons including weighted prices. Next examine cited source and derive Compressed search checks  
**Artifacts:** REVIEW.tsv L83, ONE/REPORT.md §ONE-143. jump.py, jump.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-084 | Weighted parameter algorithm**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-144 (Unconditional, pending) 120/ONE-128,135. Positive rational prices, T=ceil(t/δ). Saving decision in f(T) times polynomial input via bounded row reduction. Next examine cited source and derive Weighted parameter algorithm  
**Artifacts:** REVIEW.tsv L84, ONE/REPORT.md §ONE-144. wk.md §144, weightedkernel.py. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-085 | Default prefix and core**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-145 (Unconditional, pending) 120/ONE-133,135. At n>3T immediate cases or core mass ≤3T−3. Prefix ending with 2T+1 through 3T survivors suffices. Next examine cited source and derive Default prefix and core  
**Artifacts:** REVIEW.tsv L85, ONE/REPORT.md §ONE-145. wk.md §145. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-086 | Labeled representative selection**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-146 (Unconditional, pending) 120/ONE-145. Types from life and private answer partitions. 6T representatives plus terminal label witnesses. Next examine cited source and derive Labeled representative selection  
**Artifacts:** REVIEW.tsv L86, ONE/REPORT.md §ONE-146. wk.md §146, weightedkernel.py. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-087 | Cost-preserving deletion**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-147 (Unconditional, pending) 120/ONE-145–146. Retain terminal rows and core-spending owners. Dead copies have no core effect and cost K per life. Reverse lift uses dead pattern donor. Next examine cited source and derive Cost-preserving deletion  
**Artifacts:** REVIEW.tsv L87, ONE/REPORT.md §ONE-147. wk.md §147, peer handoff. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-088 | Representative tests**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-148 (Unconditional, pending) 120/ONE-144–147. 154 comparisons pass incl 32 reductions. 300→13,19,37 reduction examples. Preliminary suite superseded. Next examine cited source and derive Representative tests  
**Artifacts:** REVIEW.tsv L88, ONE/REPORT.md §ONE-148. weightedkernel.py, weightedkernel.log, wkcheck.py, wkcheck.log, wkbase.py, wkbase.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-089 | Fast weighted savings decision**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-149 (Unconditional, pending) 120/ONE-144–147. Rational prices, savings t, T=ceil(t/δ). Time 2^O(T log(T+1)) times polynomial input. Next examine cited source and derive Fast weighted savings decision  
**Artifacts:** REVIEW.tsv L89, ONE/REPORT.md §ONE-149. fastwk.md §149, fastwk.py. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-090 | Outsider stopping rule**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-150 (Unconditional, pending) 120/ONE-145. Stop with T+2 outsiders. Every nondefault pays for success until then. Next examine cited source and derive Outsider stopping rule  
**Artifacts:** REVIEW.tsv L90, ONE/REPORT.md §ONE-150. fastwk.md §150. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-091 | Four-query obstruction certificate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-191 (Unconditional, pending) 120/ONE-190. 410 candidates sum 44, 2627 reachable nodes, 355 candidates used. Exploratory 45s cutoff after L=10, I_10=17/4. Threshold scan L=8…39. Next examine cited source and derive Four-query obstruction certificate  
**Artifacts:** REVIEW.tsv L91, ONE/REPORT.md §ONE-191. quote.md §191, blockgame.py, blockgame.log, tallgame.py, tallgame.log, makefork.py, makefork.log, fork22.json, checkfork.py, checkfork.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-092 | Robust adaptive quotation law**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-192 (Unconditional, pending) 120/ONE-186,193–196. r=f+1, Q_f∼C_f√(n/6) for fixed f, r√2<C_f≤√(2r(r+1)). Joint n,f→∞ gives Q_f∼r√(n/3). Next examine cited source and derive Robust adaptive quotation law  
**Artifacts:** REVIEW.tsv L92, ONE/REPORT.md §ONE-192. noisyquote.md §192. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-093 | Shortest worst-case verification for spaced lengths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-193 (Unconditional, pending) 120/ONE-187. Known-sum h-level vector has prefix certificate of ≤h−1 for h≥1. Sampling open gaps or left endpoints suffices. Spaced distinct lengths require all h−1. Next examine cited source and derive Shortest worst-case verification for spaced lengths  
**Artifacts:** REVIEW.tsv L93, ONE/REPORT.md §ONE-193. noisyquote.md §193. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-094 | Truthful game controls noisy leading term**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-194 (Unconditional, pending) 120/ONE-188,189,193. Truthful paths terminal at distance r from each competitor suffice with restarts. Block integral gives C_f within 4r²/√(LI) of 2√(I/L). Next examine cited source and derive Truthful game controls noisy leading term  
**Artifacts:** REVIEW.tsv L94, ONE/REPORT.md §ONE-194. noisyquote.md §194. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-095 | Unavoidable knot probes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-195 (Unconditional, pending) 120/ONE-193,194. Shrinking k=r+1 triple intervals yields b_r(3k·4^(3kr+2),3k)>3kr. Half-radius freeze fails at extreme quarter, replaced by three quarters. Strict integral gain for every fixed f. Next examine cited source and derive Unavoidable knot probes  
**Artifacts:** REVIEW.tsv L95, ONE/REPORT.md §ONE-195. noisyquote.md §195. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-096 | Growing substitution budget**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-196 (Unconditional, pending) 120/ONE-179,193. Retaining successful rounds per candidate bounds waste by 3fL, clean verification by r(√(2A)+L), A=n/6. Next examine cited source and derive Growing substitution budget  
**Artifacts:** REVIEW.tsv L96, ONE/REPORT.md §ONE-196. noisyquote.md §196. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-097 | Certificate enumeration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-197 (Unconditional, pending) 120/ONE-193. 43,705 vectors L=2…9, h=1…7 each distinguished in supplied sum class. Next examine cited source and derive Certificate enumeration  
**Artifacts:** REVIEW.tsv L97, ONE/REPORT.md §ONE-197. cert.py, cert.log, noisyquote.md §197. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-098 | Nonuniform gains polynomial factor**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-198 (Unconditional, pending) 120/ONE-174–177,184,199–201. Uniform M₁∼P₄, arbitrary M between (2^(−1/6)−o(1))P₃ and P₃, ratio Θ(n^(1/12)). Next examine cited source and derive Nonuniform gains polynomial factor  
**Artifacts:** REVIEW.tsv L98, ONE/REPORT.md §ONE-198. compress.md §198. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-099 | Compress adjacent indices**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-199 (Unconditional, pending) 120/ONE-170,176. One weighted hub realizes p parts h and q parts h+1 on 3((2h+1)p+(2h+3)q)+1 rows. Total base mass 2n with common tail nR using padding. Next examine cited source and derive Compress adjacent indices  
**Artifacts:** REVIEW.tsv L99, ONE/REPORT.md §ONE-199. compress.md §199. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-100 | Exact partition asymptotics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-200 (Unconditional, pending) 120/ONE-177. P_b∼Γ(α)6^(α−1/2)u^α exp(π√n/3)/(2√(2π)√(πA)), α=1+b/6, A=π²/36, u=√(A/n), b=3,4. Next examine cited source and derive Exact partition asymptotics  
**Artifacts:** REVIEW.tsv L100, ONE/REPORT.md §ONE-200. compress.md §200. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-101 | Near exact row complexity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-211 (Unconditional, pending) 120/ONE-175,199–201,205,208. At most four extra affine lines, so g≤card(A₁)+9. W+g≤n+9 for arbitrary positive base lives n≥9. Next examine cited source and derive Near exact row complexity  
**Artifacts:** REVIEW.tsv L101, ONE/REPORT.md §ONE-211. fullfactor.md §211. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-102 | Potential checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-212 (Unconditional, pending) 120/ONE-208. 2130 comparisons through R=11, 11 selected line changes, 426 graphs. Next examine cited source and derive Potential checks  
**Artifacts:** REVIEW.tsv L102, ONE/REPORT.md §ONE-212. potential.py, potential.log, fullfactor.md §212. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-103 | Finite nonuniform row inverse**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-213 (Open / Diagnostic, pending) 120/ONE-199,211. Determine exact minimum rows at given curvature with arbitrary base lives. Resolved by ONE-214–216. Next examine cited source and derive Finite nonuniform row inverse  
**Artifacts:** REVIEW.tsv L103, ONE/REPORT.md §ONE-213. fullfactor.md §211. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-104 | Exact inverse and common-tail family**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-214 (Unconditional, pending) 120/ONE-199,207–213,215–216. For n≥9 all curvature m possible iff W+g≤n+1. Exact M(n) counts these vectors. All share 14nR−1 eventual prices. Resolves 213. Next examine cited source and derive Exact inverse and common-tail family  
**Artifacts:** REVIEW.tsv L104, ONE/REPORT.md §ONE-214. minimum.md §214. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-105 | Sharp transition count**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-215 (Unconditional, pending) 120/ONE-208,210,211. Initial p₃<card(A₁) on line change. All strict excess beyond R=1 uses unreserved lines. Thus n≥W+g−1 at n≥9. Next examine cited source and derive Sharp transition count  
**Artifacts:** REVIEW.tsv L105, ONE/REPORT.md §ONE-215. minimum.md §215. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-106 | Replace final hub by triple**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-216 (Unconditional, pending) 120/ONE-170,172,199. Last group K odd-mass cliques with total table mass 28n−m and top triple 14n supplies threshold mR. Across all dimensions only one index-one part has smaller minimum six. Next examine cited source and derive Replace final hub by triple  
**Artifacts:** REVIEW.tsv L106, ONE/REPORT.md §ONE-216. minimum.md §216. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-107 | Enumerating exact inverse**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-217 (Unconditional, pending) 120/ONE-216. 1112 vectors W≤121 checked at three sizes. M(100)=432 with zero. Next examine cited source and derive Enumerating exact inverse  
**Artifacts:** REVIEW.tsv L107, ONE/REPORT.md §ONE-217. optimal.py, optimal.log, minimum.md §217, compress.py. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-108 | Lean potential arithmetic**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-218 (Unconditional, pending) 120/ONE-209–210,215–216. SignedPrice.strictStep, firstStep and lastGroup checked from displayed integer premises. Initial path miss corrected. Next examine cited source and derive Lean potential arithmetic  
**Artifacts:** REVIEW.tsv L108, ONE/REPORT.md §ONE-218. Potential.lean, Potential.log, Potential_path.log. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-109 | One fixed menu stores full leading entropy**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-219 (Unconditional, pending) 120/ONE-174,199,200,220. log M_fixed=π√n/3+O(n^(1/4)), even fixing base mass 2n in the lower construction. Next examine cited source and derive One fixed menu stores full leading entropy  
**Artifacts:** REVIEW.tsv L109, ONE/REPORT.md §ONE-219. fixedmenu.md §219. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-110 | Nested hub compiler**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-220 (Unconditional, pending) 120/ONE-170,199. Blocks with private leaves and suffix triangle neighborhoods realize all W≤n−30n^(3/4) for sufficiently large n, common tail nR. Prefix deletion certifies matching. Next examine cited source and derive Nested hub compiler  
**Artifacts:** REVIEW.tsv L110, ONE/REPORT.md §ONE-220. fixedmenu.md §220. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-111 | Eight changes force unbounded feedback**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-021 (Unconditional, pending) 120/THREE-020 unrestricted deterministic menus. Ramsey reduction at B,C,B,C isolated gives c₁=0 and c₂≤1. Two sixteen-word counts contradict. Independent all-pattern enumeration retains mask alternatives. Next examine cited source and derive Eight changes force unbounded feedback  
**Artifacts:** REVIEW.tsv L111, THREE/threshold.md §021 and Evidence, threshold.py, threshold.log, templates.py, templates.log, outbox.jsonl.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-112 | Two singular pairs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-022 (Unconditional, pending) 120/THREE-020 through 11 changes. Group pairs, choose differing binary level of singular groups and orient couplings there. Total parity closes the remaining singularity. Next examine cited source and derive Two singular pairs  
**Artifacts:** REVIEW.tsv L112, THREE/levels.md §022, hierarchy.py, hierarchy.log, outbox.jsonl.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-113 | Restrict the level family**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-023 (Unconditional, pending) 120/THREE-022 needs at most binom(s+2,2) relevant levels. Random separating subsets give O_s(log log n) menu. Direct single-level variant: 5832,21870,65610,225045 two-singular selections n=9–12. Expanded even-only sample to eight SAMcalc checks. Next examine cited source and derive Restrict the level family  
**Artifacts:** REVIEW.tsv L113, THREE/levels.md §023, hierarchy.py, hierarchy.log.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-114 | Linear order determined**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-024 (Unconditional, pending) For s≥8 binary affine menus require Ω(log log n) encoders by homogeneous quadruple determinant obstruction. Matches 120/THREE-023 through 11. Next examine cited source and derive Linear order determined  
**Artifacts:** REVIEW.tsv L114, THREE/levels.md §024, outbox.jsonl.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-115 | Unrestricted growth**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-025 (Open / Diagnostic, pending) 120/THREE-108 resolves affine and nonlinear growth through eleven. 116 improves twelve through fifteen. Precise growth above eleven remains open. Next examine cited source and derive Unrestricted growth  
**Artifacts:** REVIEW.tsv L115, THREE/threshold.md §021, levels.md.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-116 | One bit for one switch**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-026 (Unconditional, pending) 120/THREE-020 exact K₁(n)=2 by simultaneous pair and triple codes. Triple case graph search also gives a three-map all-schedule cover. Next examine cited source and derive One bit for one switch  
**Artifacts:** REVIEW.tsv L116, THREE/first.md, smallmenu.py, smallmenu.log.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-117 | Encoder transversals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-027 (Unconditional, pending) 120/THREE-021. Exact n-bit response equivalent to one 2^n-word fiber projecting bijectively, via translates. Next examine cited source and derive Encoder transversals  
**Artifacts:** REVIEW.tsv L117, THREE/small.md.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-118 | Two-encoder obstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-028 (Unconditional, pending) 120/THREE-027. Every candidate fiber forbids differences zero at a free position and hidden elsewhere. n=4 distance-three enumeration gives 432 sets, 216 masks, no cover. Next examine cited source and derive Two-encoder obstruction  
**Artifacts:** REVIEW.tsv L118, THREE/small.md, mds.py, mds.log.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-119 | Two changes through length six**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-029 (Unconditional, pending) 120/THREE-028. K₂ sequence 2,2,3,3,3,3. n=6 exhausts 10816 sets with 929 masks. Affine n=7 has 38322 candidates, 36267 masks, no pair. Even n upper three. n=5 joint rescue covers 14 missing schedules. Next examine cited source and derive Two changes through length six  
**Artifacts:** REVIEW.tsv L119, THREE/small.md, enumerate.cpp, enumerate.log, enum6.log, twoline.cpp, twoline.log, twoline7.log, smallverify.py, smallverify.log.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-120 | Odd construction obstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-030 (Unconditional, pending) 120/THREE-029. Seeded then exhaustive graph search failed for 30 pentad requirements. Restricting to 600 product masks at five also fails. Replaced by joint third graph normalized at one missing schedule. Next examine cited source and derive Odd construction obstruction  
**Artifacts:** REVIEW.tsv L120, THREE/small.md, pentad.py, pentad.log, pentad_exact.py, pentad_exact.log, odd.py, odd.log, odd2.py, odd2.log.. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-121 | Failed common multiple for cross pairs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-061 (Control / Failed-as-declared, pending) 120/THREE-059. P=2s(S−s)(S−2s) handles same-branch ambiguity for s>0 but P−1 fails at S=706,s=56. S=184,λ=213 has no separator through 500. Among totals through 500 with fixed S,s, b≤15 suffices within slopes. Three-quote polynomial height open. Next examine cited source and derive Failed common multiple for cross pairs  
**Artifacts:** REVIEW.tsv L121, THREE/count.md §061, groupscan.py, ambig.py, cross.py, cross2.py, matching logs. Local diagnostics, no native control.. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-122 | One last query for a finite list**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-062 (Unconditional, pending) 120/THREE-055,053. Fixed S,s, finite nonaffine list over reals, approach simultaneous recurrence then step back one to separate all t at shared slope. Next examine cited source and derive One last query for a finite list  
**Artifacts:** REVIEW.tsv L122, THREE/real.md §062.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-123 | Finite real reconstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-063 (Unconditional, pending) 120/THREE-062,059. First positive dyadic F_b leaves at most three candidates. Exact real arithmetic and comparisons. Three attained at S=15,s=2. 7344 checks, SAMcalc separation by budget 3 in that example. Next examine cited source and derive Finite real reconstruction  
**Artifacts:** REVIEW.tsv L123, THREE/real.md §063, dyadic.py, dyadic.log.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-124 | Finite stopping boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-064 (Unconditional, pending) 120/THREE-057,063. Affine bills over reals certifiable iff S≤5s. Nonaffine query count unbounded even over rationals. Corrects initial overbroad affine statement in peer note. Next examine cited source and derive Finite stopping boundary  
**Artifacts:** REVIEW.tsv L124, THREE/real.md §064, peer clarification via ./post.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-125 | Interval interpretation at departure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-065 (Unconditional, pending) 120/THREE-063. For positive real sorted prices F_n is the length of [0,nk] in intervals of length j after gaps h. At first m with F_m>0, F_m=min(j,mk−h). At m=3 R ambiguity resolved by F₄. Next examine cited source and derive Interval interpretation at departure  
**Artifacts:** REVIEW.tsv L125, THREE/horizon.md §065, classify.py, classify.log.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-126 | Two more steps after departure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-066 (Unconditional, pending) 120/THREE-065. With S,s,m,F_m equal and m≥3, two further quotes distinguish all distinct bills. Sharp at (10,13,31),(11,19,24). Cross-branch case also holds at m=2. Next examine cited source and derive Two more steps after departure  
**Artifacts:** REVIEW.tsv L126, THREE/horizon.md §066, classify.log.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-127 | Unique longest post-departure tie**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-067 (Unconditional, pending) 120/THREE-066. At m=2 equal outputs through 5 imply for distinct triples the scaled pair (23,42,72),(25,44,68), splitting at 7. Next examine cited source and derive Unique longest post-departure tie  
**Artifacts:** REVIEW.tsv L127, THREE/horizon.md §067, ll.py, ll.log, horizon.log.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-128 | Sharp prefix horizons**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-068 (Unconditional, pending) 120/THREE-065–067. Positive integers of sum S. Allowance through floor((2S+2)/5) suffices and is necessary at every S≥52. Through floor((S+6)/5) under nonaffine promise, attained for S=5d−1,d≥2. Next examine cited source and derive Sharp prefix horizons  
**Artifacts:** REVIEW.tsv L128, THREE/horizon.md §068, horizon.py, horizon.log (small totals).. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-129 | Affine placeholder corrected**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-069 (Control / Failed-as-declared, pending) 120/THREE-068. Formal placeholder line in prefix scan may lack a realizing triple. Initial threshold 35 fails at S=36. Actual SAMcalc minimum endpoints through S=100 put final failure at 51. Local diagnostic. Next examine cited source and derive Affine placeholder corrected  
**Artifacts:** REVIEW.tsv L129, THREE/horizon.md §069, prefix.py, prefixnon.py, horizon0.py, horizon.py and matching logs.. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-130 | Price of learning the price under f false quotes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-070 (Unconditional, pending) 120/THREE-053,056,058. With known integer sum bound N≥197, fixed schedule needs exactly 6f+3. Three pairs differing on disjoint residues mod 3 force 2f+1 each. Next examine cited source and derive Price of learning the price under f false quotes  
**Artifacts:** REVIEW.tsv L130, THREE/robust.md §070, mod3.py, mod3.log, SAMcalc fixed verified f=0…8.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-131 | Supply of small primes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-081 (Unconditional, pending) 120/THREE-076,080. For quadratic character mod 33, summatory convolution with one yields twice the sum log p/p over positive-character primes up to x equal to log x+O(1). Hence k usable primes of size O(k log k). Next examine cited source and derive Supply of small primes  
**Artifacts:** REVIEW.tsv L131, THREE/sharp.md §081.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-132 | Conjugate products**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-082 (Unconditional, pending) 120/THREE-081. A norm ≤1089p by two-coordinate pigeonhole. Conjugation choices retain 2^k distinct signatures even after unit normalization. Next examine cited source and derive Conjugate products  
**Artifacts:** REVIEW.tsv L132, THREE/sharp.md §082.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-133 | One product supplies the public parameter**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-083 (Unconditional, pending) 120/THREE-074,082. Unit 23+4√33 and bounded recentering. Match the two base norms 1024, taking S,z from one product, X,Y from each product. S=O(√Q). Next examine cited source and derive One product supplies the public parameter  
**Artifacts:** REVIEW.tsv L133, THREE/sharp.md §083.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-134 | Exact leading maximum information loss**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-084 (Unconditional, pending) 120/THREE-080–083. log₂ M(N)=2L/G+O(L/G²), resolving THREE-077 leading constant question. Lower attained to this order by V₁ alone. Next examine cited source and derive Exact leading maximum information loss  
**Artifacts:** REVIEW.tsv L134, THREE/sharp.md §084 and equation (8).. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-135 | Shorter-height example**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-085 (Unconditional, pending) 120/THREE-083. 262144 signature checks and 3953 bills at one 80-bit S separated by V₁ with SAMcalc. Next examine cited source and derive Shorter-height example  
**Artifacts:** REVIEW.tsv L135, THREE/sharp.md §085, sharp.py, sharp.log.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-136 | Exact ratio range**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-086 (Unconditional, pending) 120/THREE-074. Every rational λ/S strictly between 1 and 6/5 admits interior rational data with V₁ varying monotonically on an arc. No nonaffine bills outside this range. Next examine cited source and derive Exact ratio range  
**Artifacts:** REVIEW.tsv L136, THREE/ratio.md §086.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-137 | Two factors in the norm bound**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-087 (Unconditional, pending) 120/THREE-080,086. For λ/S denominator q, g=gcd(S,q), u=S/g, the bound in bits is [(log₂ 3) log u+2 log g]/G+O(L/G²). Next examine cited source and derive Two factors in the norm bound  
**Artifacts:** REVIEW.tsv L137, THREE/ratio.md §087.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-138 | Hidden information at a fixed ratio**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-088 (Unconditional, pending) 120/THREE-082,086,087. Three choices per squared generator and bounded rational recentering give log₂ M_ratio=(log₂ 3)L/G+O_ratio(L/G²) for any fixed rational ratio in the open interval. Next examine cited source and derive Hidden information at a fixed ratio  
**Artifacts:** REVIEW.tsv L138, THREE/ratio.md §088 equation (9).. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-139 | Uniform denominator interpolation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-089 (Unconditional, pending) 120/THREE-083,087,088. For 6≤h≤N, denominator ≤h, maximum bits [(log₂ 3)log(N/h)+2log h]/G+O(L/G²). Binary choices determine the ratio, ternary choices preserve it. Next examine cited source and derive Uniform denominator interpolation  
**Artifacts:** REVIEW.tsv L139, THREE/ratio.md §089 equation (10).. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-140 | Two finite ratio examples**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-090 (Unconditional, pending) 120/THREE-088,089. SAMcalc distinguishes 2638 bills at fixed 8/7 and 3727 at a mixed ratio by V₁. Next examine cited source and derive Two finite ratio examples  
**Artifacts:** REVIEW.tsv L140, THREE/ratio.md §090, ternary.py, ternary.log, sharp.py.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-141 | Transient retrieval checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-101 (Unconditional, pending) 120/THREE-099,100. Five sizes checked. 27-row SAMcalc tables with verified adaptive and fixed bills (3,3),(7,9),(11,15). Next examine cited source and derive Transient retrieval checks  
**Artifacts:** REVIEW.tsv L141, THREE/transient.md §101, transient.py, transient.log.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-142 | Last transient bound by two periods**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-102 (Unconditional, pending) 120/THREE-091. Last deviation budget b either below d(√d+1) or below dmk for competing lengths m,k≤√d+1. Next examine cited source and derive Last transient bound by two periods  
**Artifacts:** REVIEW.tsv L142, THREE/onset.md §102.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-143 | A forced first correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-103 (Unconditional, pending) 120/THREE-102. Near-extremal rates force |mB−tA|=1, a(a+b₀+c)≥1 in normalized limits. Last transient at most X⁴−(1−o(1))X^(7/2) for X=√(n/2). Next examine cited source and derive A forced first correction  
**Artifacts:** REVIEW.tsv L143, THREE/onset.md §103.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-144 | One unit of excess after a quadratic delay**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-104 (Unconditional, pending) 120/THREE-103. Four cuts with m=k+t, t=s²+s−1,k≡s+1 mod t give excess exactly one at (d−k)mk−Ak under the size and gap hypotheses. Next examine cited source and derive One unit of excess after a quadratic delay  
**Artifacts:** REVIEW.tsv L144, THREE/onset.md §104, onset.py, onset.log.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-145 | Exact second-term asymptotic**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-105 (Unconditional, pending) 120/THREE-104. Tiny positive second differences after subtracting 3s² place t∼√X for every large n. T(n)=X⁴−(1+o(1))X^(7/2), improving the coarse power-of-11 construction. Next examine cited source and derive Exact second-term asymptotic  
**Artifacts:** REVIEW.tsv L145, THREE/onset.md §105, fit.py, fit.log.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-146 | Endpoint correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-106 (Unconditional, pending) 120/THREE-102,104. The smaller constant (√5−1)/8 from preliminary reasoning applies when first and last cuts are d+1 and n−d. In general 105 applies. Coprime progressions attain the balanced constant. Next examine cited source and derive Endpoint correction  
**Artifacts:** REVIEW.tsv L146, THREE/onset.md §106, onset.py, onset.log, correction sent by ./post.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-147 | Crossing checks and filler correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-107 (Control / Failed-as-declared, pending) 120/THREE-102–106. At d=40 pair of candidate terms first splits in one direction at 65. Wider fillers need only be slower, correcting the first script. Eight fitted sizes reach normalized loss 1.00040024. Local checks. Next examine cited source and derive Crossing checks and filler correction  
**Artifacts:** REVIEW.tsv L147, THREE/onset.md §107, delay.py, onset0.py, onset.py, fit.py and matching logs.. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-148 | Sharp nonlinear growth**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-108 (Unconditional, pending) 120/THREE-021,023,024. Use private reference schedules per encoder and color singleton probes. n≤4K+2^(5K)(2r)^(3r+2), r=4^K, even for nonlinear messages. K_s=Θ(log log n) for s=8..11. Supersedes nonlinear opening in 025. Next examine cited source and derive Sharp nonlinear growth  
**Artifacts:** REVIEW.tsv L148, THREE/pivot.md, Lemma.lean singleCollision, Lemma.log, peer note.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-149 | Three maps suffice for two changes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-109 (Unconditional, pending) 120/THREE-029,030. K₂(n)≤3 for all n. Prefix length five leaves only 29 demands on seven positions. Shifted pairs handle all others. Next examine cited source and derive Three maps suffice for two changes  
**Artifacts:** REVIEW.tsv L149, THREE/newmenu.md §109, repaircheck.py, repaircheck.log SAMcalc common_record, peer note.. control_outcome none returned locally.  
**Priority:** highest

**R-FOUR-150 | Walsh search and prefix counts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-110 (Unconditional, pending) 120/THREE-109. Each row contributes one affine parity per view with independent complement. 9504 optimal prefix matrices among 2887680 compatible with constants. Minimum first-stage score 26 among 646494 mask-compatible graph pairs counted with one orientation. The wider 13-miss search timed out after mask formation. Next examine cited source and derive Walsh search and prefix counts  
**Artifacts:** REVIEW.tsv L150, THREE/newmenu.md §110, fivepair.cpp, five8.cpp, seven.py, pentadstub.py, repair.cpp and matching logs for the four searches.. control_outcome none returned locally.  
**Priority:** high

**R-FOUR-151 | Replays and artifact corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-131 (Unconditional, pending) 120/THREE-045,121. Grid filename collision replaced the early action table. Regenerated action evaluation from the same retained majority recurrence under a unique name. All 48 replay logs match, including both historical cost logs and six Lean checks. Three decompressed plan archives match (426 plans). Eight extra stdout checks match, including the prefix rankings. Clarified 001’s rounding above 2^n. Next examine cited source and derive Replays and artifact corrections  
**Artifacts:** REVIEW.tsv L151, THREE/closeout.md, rebuild_actions.py, majority_actions.cpp, majority_actions.log, maj.log, pricegrid.log, replay.sh, replay.log, replay_aux.sh, replay_aux.log, replay_plans.sh, replay_plans.log, replay/ logs, verification.md, EVIDENCE.sha256, check_evidence.py. See 045 and 121.. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-152 | One-switch field extension**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-132 (Unconditional, pending) 120/THREE-001. q=2^m, m divides n. n+m bits by one field sum per block plus one global squared-weight sum. Lower n+m−1. THREE-004 sharpens for four symbols. Next examine cited source and derive One-switch field extension  
**Artifacts:** REVIEW.tsv L152, THREE/handoffs.md §132, outbox.jsonl line 2.. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-153 | Simultaneous optimal cover condition**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-133 (Unconditional, pending) 120/THREE-035. At unit costs Pₓ=rₓ−1+τₓ for covers of wrong targets is a lower bound. If a query in an optimal cover for each maximizing row exists at every reached nonterminal state, max Pₓ is attained. 038 gives a different argument for weight targets. Next examine cited source and derive Simultaneous optimal cover condition  
**Artifacts:** REVIEW.tsv L153, THREE/handoffs.md §133, outbox.jsonl line 28, cert.md.. control_outcome none returned locally.  
**Priority:** medium

**R-FOUR-154 | Early handoff corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-134 (Control / Failed-as-declared, pending) 120/THREE-032–034 solve the H(1)=2 example and replace earlier potentials. Line 41 shorthand corrected to V₁=2S+s by 055. Affine and onset corrections in 064,104–106. Peer notes, no native control. Next examine cited source and derive Early handoff corrections  
**Artifacts:** REVIEW.tsv L154, THREE/handoffs.md §134, outbox.jsonl lines 19–22,41,44–46,61–63.. control_outcome none returned locally.  
**Priority:** medium

