# ONE · RESULTS_INDEX

**R2-ONE-001 | THREE-021 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-020 unrestricted deterministic menus. Ramsey reduction at B,C,B,C isolated gives c₁=0 and c₂≤1. Two sixteen-word counts contradict. Independent all-pattern enumeration retains mask alternatives.   Review — With homogeneous lists, enumerating t[2a+x] xor (ix mod 2) gives no injective singleton and two double images intersecting at 0011. For c2=0 first count needs 4c3+c4≥14 so second costs ≥21. For c2=1 first needs 9 so second costs ≥12+4+4.  
**Artifacts:** REVIEW.tsv L1, THREE/RESULTS_INDEX.md L123 threshold.md §021 and Evidence, threshold.py, threshold.log, templates.py, templates.log, outbox.jsonl. Family 1. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-002 | THREE-022 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-020 through 11 changes. Group pairs, choose differing binary level of singular groups and orient couplings there. Total parity closes the remaining singularity.   Review — The later singular vertex has no outgoing edge, hence total parity zero. All regular one-side responses vanish, leaving just the later singular bit in the earlier row. Adjacent singular pairs separate by switching offset.  
**Artifacts:** REVIEW.tsv L2, THREE/RESULTS_INDEX.md L129 levels.md §022, hierarchy.py, hierarchy.log, outbox.jsonl. Family 1. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-003 | THREE-023 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-022 needs at most binom(s+2,2) relevant levels. Random separating subsets give O_s(log log n) menu. Direct single-level variant: 5832,21870,65610,225045 two-singular selections n=9–12. Expanded even-only sample to eight SAMcalc checks.   Review — local/hierarchy.log regenerates 5832,21870,65610,225045 selections and eight common_record checks. At most D relevant levels give miss probability ≤exp(−m/2^D) per request against O((log n)^D) requests. Singleton ends add at most two active groups. hierarchy.log lists two sampled levels each length.  
**Artifacts:** REVIEW.tsv L3, THREE/RESULTS_INDEX.md L135 levels.md §023, hierarchy.py, hierarchy.log. Family 1. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-004 | THREE-024 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — For s≥8 binary affine menus require Ω(log log n) encoders by homogeneous quadruple determinant obstruction. Matches 120/THREE-023 through 11.   Review — After pivoting, defect ≥2 gives proportional bottom rows. For defect one, toggling all entries preserves singularity since triangular mixed diagonals or duplicated rows persist. Thus border expansion vanishes even with affine offsets.  
**Artifacts:** REVIEW.tsv L4, THREE/RESULTS_INDEX.md L141 levels.md §024, outbox.jsonl. Family 1. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-005 | THREE-025 · context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent scope — 120/THREE-108 resolves affine and nonlinear growth through eleven. 116 improves twelve through fifteen. Precise growth above eleven remains open.   Review — The qualitative threshold follows from 021. Rate beyond eleven is a separate question linked to 108 and 116.  
**Artifacts:** REVIEW.tsv L5, THREE/RESULTS_INDEX.md L147 threshold.md §021, levels.md. Family 1. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-006 | FOUR-031 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-030. Cheapest fixed multiset guaranteeing entry into the pair-sum reuse region is a pair multicover with demands (sᵢ+sⱼ−rᵢ−rⱼ)₊.   Review — Below demand the distance fits into combined survival allowances since r_i+r_j≥2. Splitting discrepancies greedily gives a violating pair. At equality every live pair passes 030.  
**Artifacts:** REVIEW.tsv L6, FOUR/RESULTS_INDEX.md L181 REPORT.md §FOUR-031, order.md, outbox.jsonl Family 2. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-007 | FOUR-032 · context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent scope — 120/FOUR-030 and 120/ONE-049,054,055. Under smaller-state induction, one-life i with strict negative branch admits a costliest-first rotation via m−1 shifts and relabeling. Nonstrict negative branch resolved in FOUR-033.   Review — When the negative child strictly needs n, relabeling its first n to i on the negative n branch saves cₙ−cᵢ. Otherwise rotation requires retaining the removed penultimate star term when the first cheap site dies. This is the exceptional branch in 033.  
**Artifacts:** REVIEW.tsv L7, FOUR/RESULTS_INDEX.md L187 REPORT.md §FOUR-032, outbox.jsonl, ../ONE/REPORT.md §§ONE-049,054,055 Family 2. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-008 | FOUR-033 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — Completes 120/FOUR-032, ONE-054 using ONE-049. The long sites x>t have sum price below the penultimate price. A two-site contest followed by their star costs at least the disputed term.   Review — Strict improvement forces sum of long prices <p by dividing the saved truncated cost by t. Mimicking i for t−1 expensive tests and then answering negative leaves one costly survivor. A sweep costs less than p and any incorrect sweep expends an error, giving the missing star bound.  
**Artifacts:** REVIEW.tsv L8, FOUR/RESULTS_INDEX.md L193 REPORT.md §FOUR-033, jumps.md, ../ONE/REPORT.md §ONE-049, outbox.jsonl Family 2. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-009 | FOUR-034 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-033. H(t)=min(A(t),max(D(t),H(t+1))) reduced to comparisons of endpoint lines. Segment count bounded for fixed n independently of life sizes.   Review — Backward clipping to [D,A] gives the last cap in reverse order when intervals separate downwards and last floor upwards. With overlap only maximal floor and minimal cap matter. D=A resets history.  
**Artifacts:** REVIEW.tsv L9, FOUR/RESULTS_INDEX.md L199 REPORT.md §FOUR-034, jumps.md, jump.py, outbox.jsonl Family 2. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-010 | FOUR-035 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-034. Right endpoint tie error 6 vs 5, premature U truncation 4 vs 5, corrected. 9673 SAMcalc plans and 691 independent comparisons matched. 10,30,60-site examples through 10^100 lives yielded 9,25,53 segments.   Review — Tied endpoint slopes need interior selection. A positive branch can outlive its starting count. local/jump.log verifies 9673 SAMcalc plans, jumpstress.log 691 Bellman comparisons and huge.log 9/25/53 segments. readback.log confirms agreement.  
**Artifacts:** REVIEW.tsv L10, FOUR/RESULTS_INDEX.md L205 REPORT.md §FOUR-035, jump_initial.py, jump_tie.py, jump.py, jumpcheck.py, jump.log, jump.pkl.gz, jumpstress.py, jumpstress.log, huge.py, huge.log Family 2. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-011 | FOUR-036 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-034,024. For fixed rational singleton prices, integer lives r, C(kr) eventually kΦ(r) plus a periodic term with rational slope Φ.   Review — Rational affine crossings on each residue class add only fixed denominators at each prefix. Finite depth permits a common modulus and bounded deviation from kΦ forces every slope equal.  
**Artifacts:** REVIEW.tsv L11, FOUR/RESULTS_INDEX.md L211 REPORT.md §FOUR-036, jump.py Family 3. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-012 | FOUR-037 · context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent scope — 120/FOUR-036. 2400 trials constant increments over 200–203. Price steps 121,122 alternating then 123 for (5,8,10,19) at scaled (8,5,4,1). Transient behavior resolved by FOUR-039.   Review — A transient increment change can occur before affine pieces settle. The reported scan motivates 038 and 039 settles the tail.  
**Artifacts:** REVIEW.tsv L12, FOUR/RESULTS_INDEX.md L217 REPORT.md §FOUR-037, periods.py, periods.log, transient.py, transient.log, outbox.jsonl Family 3. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-013 | FOUR-038 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-034 and 120/ONE-059…062. For integer prices total C, minimum lives ≥D+C+n, 1≤Q<C, simultaneous depletion gives Q+V(1)≤max(V(0),M_Q−D). Prefix induction with L=p+1 lookahead.   Review — In the star branch the excess coefficient of w is integral ≥1, absorbing even the endpoint loss ≤C since w≥D+C+n−1. In the strict branch L=p+1 consumes exactly the released induction margin. R−p≥1 gives p slack at L and the prefix minimum difference absorbs D.  
**Artifacts:** REVIEW.tsv L13, FOUR/RESULTS_INDEX.md L223 REPORT.md §FOUR-038, late.md, late.py, late.log, ../ONE/envelope.md, outbox.jsonl Family 3. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-014 | FOUR-039 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-038 resolves 037 and strengthens 036. Only zero, terminal baseline and Q+C+n steps before each depletion needed. Thus integer rays of weighted singleton prices have eventual constant correction. 18554 step checks and 960 table comparisons. Endpoint-only shortcut gives 107 instead of 112 confirmed by SAMcalc.   Review — Outside windows 038 with D=Q gives D(j+1)≤max(D(j),M_Q) for the negative cost. The cap decreases before τ, so no larger candidate arises. Remaining life shifts are finitely many affine expressions with eventually fixed order.  
**Artifacts:** REVIEW.tsv L14, FOUR/RESULTS_INDEX.md L229 REPORT.md §FOUR-039, late.md, late.py, late.log, endpoint.py, endpoint.log, endpoint_check.py, endpoint_check.log, outbox.jsonl Family 3. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-015 | FOUR-040 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — Extends 120/THREE-035. Unit probes name a member of the covered set, otherwise reply zero. Uniform lives R. Exact adaptive τ(R)+R−1 and fixed τ(2R−1) for integer multicover τ.   Review — At R nonzeros, (h_i−(R−u)₊)₊≤h_i u/R even for u>R. Summation leaves ≤u lives, hence ≤u−1 separating steps. Zero through τ−1 then imitation requires R more.  
**Artifacts:** REVIEW.tsv L15, FOUR/RESULTS_INDEX.md L235 REPORT.md §FOUR-040, names.md, ../THREE/REPORT.md §THREE-035, outbox.jsonl Family 3. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-016 | FOUR-051 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-047,041, THREE-035. For any d≥2, k=ceil log₂d, ≤6k+6 rows and ≤4k+3 columns. Complementary constraints force τ=2R+1[d∤R], hence adaptive binary cost (h+3)R−1+1[d∤R]. Replaces preliminary one-sided addition-chain idea via symmetric equations.   Review — Prefix totals double minus ε times x0 at equality, forcing R=d x0. Adding β instead gives ad+r and all complementary rows within one. Isolated zeros force least period d.  
**Artifacts:** REVIEW.tsv L16, FOUR/RESULTS_INDEX.md L301 REPORT.md §FOUR-051, divisor.md, divisor.py, outbox.jsonl Family 4. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-017 | FOUR-052 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-051. 10 verified SAMcalc policies, 8255 short cover checks. d=1000000007 uses 186 rows and 123 sensors, R=2 has cost 128. Exact compressed counts through 10^100 d+1.   Review — k=30 gives bounds 186 and 123. With coefficient 64 the neighboring prices are 64(d−1),64d−1,64(d+1), exactly the three quoted values. local/divisor.log and large.log reproduce ten verifications, 8255 residues and five large schedules.  
**Artifacts:** REVIEW.tsv L17, FOUR/RESULTS_INDEX.md L307 REPORT.md §FOUR-052, divisor.md, divisor.py, divisor.log, divisor.pkl.gz, large.py, large.log, coverlib.py Family 4. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-018 | FOUR-053 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-047,051. Integer δ above integer fractional slope is realizable iff nonnegative subadditive, zero at 0 and some d>0. Finite product of all j-subset rows with Aj+δ(j) columns per group. Every assignment in {1,2} on nonzero residues works.   Review — At u=qj+r with r positive, excess over Au equals qδ(j)+(A−1)(j−r)+δ(j), paying at least qδ(j)+δ(r). Zero remainder uses whole groups. Concatenating stable generators gives equality.  
**Artifacts:** REVIEW.tsv L18, FOUR/RESULTS_INDEX.md L313 REPORT.md §FOUR-053, patterns.md, patterns.py, outbox.jsonl Family 4. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-019 | FOUR-054 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-053. Six verified binary policies including 1062053 reachable states at 540 identities, R=3. RecursionError on first pass resolved at depth setting 5000. 510 finite residue patterns checked for four cycles.   Review — Transient counts give 182R−1+[R=1], repeating gives 115R−1 plus 1,2,0. local/patterns.log regenerated all six True verifications including 1062053 reachable states and 510 four-cycle checks at recursion limit 5000.  
**Artifacts:** REVIEW.tsv L19, FOUR/RESULTS_INDEX.md L319 REPORT.md §FOUR-054, patterns.md, patterns.py, patterns.log, patterns.pkl.gz, coverlib.py Family 4. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-020 | FOUR-055 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-049,053. Exactly the nonnegative rational-valued f with f(D)+cD integral for some rational c, ternary subadditivity and f(D+d)≤f(D) for some even positive d occur above the fractional fixed slope. Full-demand version extends 053 by congruence.   Review — Any odd representation has an odd number of odd terms, so triple contraction leaves one term. Shifts by cleared even d preserve integrality and cannot raise f, giving exact extension including size one.  
**Artifacts:** REVIEW.tsv L20, FOUR/RESULTS_INDEX.md L325 REPORT.md §FOUR-055, joint.md Family 4. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-021 | FOUR-056 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-047–049,053,055. A single binary table realizes any admitted multicover correction g and fixed correction f as aR−1+g(R), βD+f(D), with output slopes.   Review — Private labels are dominated by core queries for anchor coverage but mandatory on fixed twin pairs. Blank neighbors force address repetitions, so the disjoint costs add even across blocks by separation from the anchor.  
**Artifacts:** REVIEW.tsv L21, FOUR/RESULTS_INDEX.md L331 REPORT.md §FOUR-056, joint.md, peer post in outbox.jsonl Family 5. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-022 | FOUR-057 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-056. 22 identities and 20 sensors realize ceil(21R/2)−1 and ceil(43D/3). All twelve SAMcalc 3.5.0 verifications True at R=1..6.   Review — R=1..6 gives ceilings of 10.5R and 14D+D/3, e.g. 62 and 158 at six. All twelve verifications in local/joint.log passed. Coprime phase periods 2 and 3 force six.  
**Artifacts:** REVIEW.tsv L22, FOUR/RESULTS_INDEX.md L337 REPORT.md §FOUR-057, jointcheck.md, joint.py, coverlib.py, joint.log, joint.pkl.gz Family 5. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-023 | FOUR-058 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-053,055. A=B/k>2M, B even, with M maximum correction and Aj+δ(j) integral. Single swaps around B cyclic base rows force a disjoint tight pair under any putative underbid. Replaces the Cartesian construction with polynomially many rows.   Review — If no pair is tight the sum of slacks is ≥B/2>kM. Disjoint tight lists compare both ways, forcing a common minimum per group. Thus R=Σjm_j and subadditivity rules out savings.  
**Artifacts:** REVIEW.tsv L23, FOUR/RESULTS_INDEX.md L343 REPORT.md §FOUR-058, sparse.md, outbox.jsonl Family 5. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-024 | FOUR-059 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-058. At most B+(B/2)Σ(2j+kδ(j)) rows suffice through directed comparisons and charging missing incidences. Alternative all swaps variant only needs A≥max(2,1+M) with arbitrary B.   Review — The swap cycle gives x1≤y1≤x2≤…≤x1. Missing incidences pay at least w(z)m_j each, so adding their total to base coverage restores kL even for zero deficit. For one tight row, deficit t≥1 instead costs (A−1)t≥M, and t=0 uses subadditivity.  
**Artifacts:** REVIEW.tsv L24, FOUR/RESULTS_INDEX.md L349 REPORT.md §FOUR-059, sparse.md Family 5. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-025 | FOUR-060 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/FOUR-059. Exact sizes for p=9,31 and two rational slopes. Six exhaustive exclusions and four verified guarded policies. Frozen set run left no measurements, replaced by integer masks.   Review — For p=31 sum j=496 and sum δ=45 give 2525 columns. B=10,k=2 yields 10+5(992+90)=5420 if all deficit units counted. Deduplication gives 5345 in sparse.log via local/sparse.py. independent.log checks Cartesian and single sizes.  
**Artifacts:** REVIEW.tsv L25, FOUR/RESULTS_INDEX.md L355 REPORT.md §FOUR-060, sparsecheck.md, sparse.py, sparse.log, sparsecheck.py, sparsecheck.log, sparsecheck.pkl.gz Family 5. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-026 | TWO-059 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-038/042/046/058. K/q in compact subset of (d,d+1) for fixed d≥1, q sufficiently large. All capacities by m_t=q m_{t+1}+((R_t−q m_{t+1}) mod G_t), constant from b=d. Earlier switch needed when a row tolerates every remaining error. Later remainders matter in 109/4947 b=2 scans and analogous b=3..6. Signed small-scale gap K=4.   Review — For l<b the triangular error recurrence has impulse at lag j bounded by Σ_{i≤l}binom(j,i)r^i/q^j, summable uniformly for fixed b. Thus late errors stay bounded. At K−1 the largest lower-layer normalized ratio is b/α<1. Higher layers have successive ratios ≤α/(b+1)<1 and factorial tail, so simultaneous slack survives first saturation.  
**Artifacts:** REVIEW.tsv L26, TWO/RESULTS_INDEX.md L349 REPORT.md TWO-059, poiss.py, poiss.log Family 6. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-027 | TWO-060 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-057..059, DRX-000120 FOUR-128. q→∞ uniformly in K≥1,b≥0, N_q(K,b) ∼ min_{i≤b} S(K+2i,i). Interpolate at z→1, complete unit rows separately elsewhere.   Review — Below b₀ use 058 for bounded K/q. For z→1 write η as in 057. The leader exponential multiplier tends to exp(−.02)<1 and the k=0 loss divided by inflation is O(η^998) since m≥10⁵log(1/η). Strip curvature O(q/K)=O(η) versus deficit mη gives O(1/√m) relative steps. Away from one, see continuation.md for the core and free volume argument.  
**Artifacts:** REVIEW.tsv L27, TWO/RESULTS_INDEX.md L355 REPORT.md TWO-060, ../FOUR/sparseerrors.md Family 6. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-028 | TWO-061 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-059. Exact polynomial test for bounded K/q at sufficiently large q. Near fixed d≥2 use d or d−1 according to sign of T−dq−1, T=K+2d. At zero propagate two slack coordinates by lattice membership and q-fold sums through depth d. Capacity constant for b≥d.   Review — At bounded horizon u the ratio of corresponding binomial terms in V_u(e) and V_{u−2}(e−1) is O_d(q) for e<u. Hence positive rows occupy O(q^{u−1}), newly exhausted rows at most q^{u−1}. Saturation excludes other positive parents by old pair safety. Free unit slots sum to enough by volume conservation.  
**Artifacts:** REVIEW.tsv L28, TWO/RESULTS_INDEX.md L361 REPORT.md TWO-061 Family 6. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-029 | TWO-062 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-061. K=dq+1−2d fixed d≥2, S common sphere, f={S/q²}. Joint loss q²f(1−f)/(d−f)+O_d(q) versus O_d(q) separately. Uniform estimate. Distribution of f open.   Review — Interpolating the two integer neighbors gives excess (f−β)₊(1−f). Solving (d−1)β=(f−β)(1−f) yields f(1−f)/(d−f)≤f including f=0. Slope ≥1 transfers O(1/q) to O(q) identities.  
**Artifacts:** REVIEW.tsv L29, TWO/RESULTS_INDEX.md L367 REPORT.md TWO-062 Family 6. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-030 | TWO-063 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-059/061/062. K=2q−3. Balanced z minimizes total required old slack Σ(u−pz)_+. Two implementations agree q=3..500. Joint below both in 490/498. Largest extra loss 41412 at q=493. Feasibility extended in TWO-064.   Review — Subtracting vU from V removes y. Taking ceilings leaves a convex hinge, so transferring one between z values separated by ≥2 never raises required slack. The largest a controls because total slack falls faster than p.  
**Artifacts:** REVIEW.tsv L30, TWO/RESULTS_INDEX.md L373 REPORT.md TWO-063, poiss.py, tie.py, tie.log, hinge.py, hinge500.log, compare_tie.py, compare_tie.log Family 6. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-031 | TWO-064 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-039/063. For every q≥3 the hinge cutoff equals N_q(2q−3), including 21,740,52783. Analytic q≥500. Coarse Y2 at 4..6 corrected at 6 by j=4 estimate. 495 passes q=6..500. q=5 excess 69 vs 65 corrected to 61. q=4 excess 84 vs 82 removed by reachable profiles. q=3 recovered by earlier controller.   Review — At q≥500 and j≥5 the worst error ratios jq+2 over .48q^(j−3) and 4j²q² over .2q^(j−1) are <.022. At l=3 the leading tail bound is below .69 and decreases geometrically. local/tie_all.log covers 6–500. finaltie.log resolves five. fourtie.log has 414 and 1025 states at steps seven and eight with no exit violations. Three uses 039.  
**Artifacts:** REVIEW.tsv L31, TWO/RESULTS_INDEX.md L379 REPORT.md TWO-064, verifytie.py, verifytie.log, refinetie.py, refinetie.log, tie_all.py, tie_all.log, tie_path.log, finaltie.py, finaltie.log, fourtie.py, fourtie.log Family 7. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-032 | TWO-065 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-044/050..055. Full-area expectation with leader tail gives K_h≥J(h)+D(g)−O(1+√(g/h)log(n+1)^(1/4)) for g=n/h. Limiting lower coefficient c applies even at h=1. Matching fixed h upper open.   Review — Jensen gives log(n+1)/λ+tλ/2, minimized at sqrt(2log(n+1)/t). With t≤ceil(g²), dividing the square estimate by h and taking roots gives O(1+sqrt(g/h)log(n+1)^(1/4)), sublinear since n scales as gh.  
**Artifacts:** REVIEW.tsv L32, TWO/RESULTS_INDEX.md L385 REPORT.md TWO-065 Family 7. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-033 | TWO-067 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-035/039/045/046. N₃(6)=243 and N₃(6,b)=243 at b≥12 (improved to b≥6 in TWO-070). Thus 244..247 rows cost 2b+7 there. H=8 U=10 upper iteration six excludes 244, using 11 deep and 17 shallow steps. H=3 upper and restricted full-layer trials still allowed 244. Constructive cap 12 verifies 29752 profiles at 243. Mixed bottom relaxation allows 244.   Review — The old 28-step relaxation takes 11 steps at floor −8 then 17 at −3. A violating pair has each mismatch ≤floor((t−6+H)/2), at most 6 and 12 respectively. The 244 exclusion follows independently at b≥6 via 070 and 046. local/cert.log verifies the 7055-profile lower controller. local/deep.log ends round six at 18011,10905 and k6 243, matching the parent prefix.  
**Artifacts:** REVIEW.tsv L33, TWO/RESULTS_INDEX.md L397 REPORT.md TWO-067, deep.py, deep.cpp, deep.log iteration 6, dense.cpp, dense.{log,txt}, b244-3-10-0.log, boost.cpp, floor{4,5,6}.{log,txt}, cut.py, cut.inc, cut.cpp, cut10.{log,txt}, {narrow,layer}.{py,cpp,log,txt}, compare.py, compare.log, {fill,free}.{cpp,log,txt}, certfill.py, certfill.log, b247-3-10-1.txt and TWO-045 artifacts Family 7. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-034 | TWO-068 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-039/046/067. N₃(6,b) for b=0..5 equals 729,384,291,258,246,244. Sphere floors 729,385,293,259,247,247. Saturated row alone, variable totals through s=10, fixed N higher at b=5. All 245..247 roots fail at b=5.   Review — At zero, 3^6=729. local/readback.log verifies all stored transitions for b=1…5, roots 384,291,258,246,244 and no root for 245 at five. replay_index.log matches regenerated frontiers. Nonnegative support pruning is exhaustive since at least one of k remaining children meets the support average. Suffix maxima preserve the last count.  
**Artifacts:** REVIEW.tsv L34, TWO/RESULTS_INDEX.md L403 REPORT.md TWO-068, budgets.py, budgets.cpp, bgt{385-1,293-2,259-3,247-4}.{log,txt}, finite.py, finite.cpp, fin{244,245,246}.{log,txt}, finite.{log,txt}, finite_verify.py, finverify.log Family 7. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-035 | TWO-070 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — TWO-045/046/067/068. N₃(6,b) equals 729,384,291,258,246,244 at b=0..5 and 243 at every b≥6. At b=6 first answers have at most 81 matches on 244 rows. Exact and deletion upper both exclude 244. Capped construction inconclusive on its own. Replaces the b≥12 sufficiency threshold. Readback of 60355 exact profiles. Fresh rebuild matched 169306 lines across eight files and all eight logs. Earlier checker score-12 error on separate cap experiment corrected.   Review — last.py and last.log independently enumerate 18424 triples from the complete s=16 frontier. Max x=min(ΣA,min B,floor((ΣB−244)/2)) optimized over triples is 81. Thus 3×81<244. The 045 lower controller attains 243. Pair pruning propagates this from six errors.  
**Artifacts:** REVIEW.tsv L35, TWO/RESULTS_INDEX.md L415 REPORT.md TWO-070 and Further replay notes, advance.py, advance.cpp, adv6-{10,11}.{log,txt}, six.py, six.cpp, six.{log,txt}, sixverify.log, fin244.txt, finite_more.py, verify_more.py, finmore.log, finmore2.log, replay_finite.sh, replay_finite.log, validation/, curve.sha256, curve_check.log Family 7. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-036 | FOUR-091 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-085,090. At most 2B+1+B ceil(log₂(T+1)) quotes determine least eventual difference period and first permanent budget.   Review — Two periods ≤B on 2B differences agree globally by overlap of length at least their sum. Zero discrepancy on B successive budgets propagates in each residue by monotonicity, permitting binary search.  
**Artifacts:** REVIEW.tsv L36, FOUR/RESULTS_INDEX.md L541 REPORT.md §FOUR-091, horizon.md, outbox.jsonl Family 8. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-037 | FOUR-092 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-086,091. Supplied optimal clearing demand d gives O(d(1+r log(2+T))) quotes via monotonicity per class and support rounding. A tail period alone can fail.   Review — Along each supplied residue the residual is monotone, so equal endpoints certify a whole interval. Each strict drop survives in only one subinterval per level.  
**Artifacts:** REVIEW.tsv L37, FOUR/RESULTS_INDEX.md L547 REPORT.md §FOUR-092, horizon.md Family 8. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-038 | FOUR-093 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-055. For odd correction f, even v admits the full congruent interval from max forward difference to minimum pair split. All lower bounds together, all upper bounds on a finite prefix. Fixed erasure bill F(2b+e+1), adaptive A(b)+e for nonconstant targets.   Review — L telescopes over even shifts. Splitting v=a+b bounds δ above by f(a)+f(b). Giving one even generator any congruent charge between bounds preserves odd costs by iterating L and cannot undersell v since smaller odd decompositions cost ≥U.  
**Artifacts:** REVIEW.tsv L38, FOUR/RESULTS_INDEX.md L553 REPORT.md §FOUR-093, even.md Family 8. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-039 | FOUR-094 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-093. Possible zero sets are additive monoids containing a positive member, with prescribed odd zeros and even shifts of maximal forward difference zero.   Review — An even zero forces L=0 by nonnegativity and periodic-tail averaging. Free even generators in the monoid preserve odd prices. Any zero word consists solely of zero generators, hence creates no outside zero.  
**Artifacts:** REVIEW.tsv L39, FOUR/RESULTS_INDEX.md L559 REPORT.md §FOUR-094, even.md, outbox.jsonl Family 8. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-040 | FOUR-095 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-049,062,093. q bits invisible in both ordinary bills and exactly q quotes to learn by one erasure. O(log q) identities, O(q) sensors, improved by FOUR-097.   Review — Underbid has ≤1 slack across four bases so one pair is tight. Expanding higher-bit sums gives each seed weight 1+Σ2^i bit_i=j. Two threshold replacements charge exactly the required lower sum even with unrelated second seeds.  
**Artifacts:** REVIEW.tsv L40, FOUR/RESULTS_INDEX.md L565 REPORT.md §FOUR-095, even.md Family 8. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-041 | THREE-082 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-081. A norm ≤1089p by two-coordinate pigeonhole. Conjugation choices retain 2^k distinct signatures even after unit normalization.   Review — The grid has (floor sqrt p+1)^2>p entries. Multiplying a negative norm by −33 preserves p valuation exactly one since cofactor ≤1089<p. Other factors are units there. Evaluation at t distinguishes the choices.  
**Artifacts:** REVIEW.tsv L41, THREE/RESULTS_INDEX.md L489 sharp.md §082. Family 9. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-042 | THREE-083 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-074,082. Unit 23+4√33 and bounded recentering. Match the two base norms 1024, taking S,z from one product, X,Y from each product. S=O(√Q).   Review — 23²−33·16=1. The bin denominator after scaling is ≥65536/529, so transformed ratio ≤529/65536. Direct norms 3136−2112=1156−132=1024 give the same equation for every W. In the recentered cone S<29.71<7a−3Y, so c<2p. As v increases X,Y and a strictly grow, making (S−Y−3a)/4 strictly decrease.  
**Artifacts:** REVIEW.tsv L42, THREE/RESULTS_INDEX.md L495 sharp.md §083. Family 9. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-043 | THREE-084 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-080–083. log₂ M(N)=2L/G+O(L/G²), resolving THREE-077 leading constant question. Lower attained to this order by V₁ alone.   Review — With G=log L the chosen k has log k+log log k=G+O(1). Thus k(G+O(1))/2≤L with adequate constant, losing only 16 bits to binning. Upper estimate uses 080.  
**Artifacts:** REVIEW.tsv L43, THREE/RESULTS_INDEX.md L501 sharp.md §084 and equation (8). Family 9. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-044 | THREE-085 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-083. 262144 signature checks and 3953 bills at one 80-bit S separated by V₁ with SAMcalc.   Review — Substituting sharp.log first (u,v) into 132(28u+164v) yields the stated S. local/sharp.log regenerates the 3953 rows from 2^18 products. The common first column collides and distinct second column suffices, consistent with ((1,),).  
**Artifacts:** REVIEW.tsv L44, THREE/RESULTS_INDEX.md L507 sharp.md §085, sharp.py, sharp.log. Family 9. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-045 | THREE-086 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-074. Every rational λ/S strictly between 1 and 6/5 admits interior rational data with V₁ varying monotonically on an arc. No nonaffine bills outside this range.   Review — At j=0,1 the upper-bound numerator is 2−2k,3k respectively. Both positive. Solving at j=1 gives k=(1−5r)/(1−2r) in (0,1), so rational perturbation works.  
**Artifacts:** REVIEW.tsv L45, THREE/RESULTS_INDEX.md L513 ratio.md §086. Family 9. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-046 | THREE-092 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-080,091. q divides h, h−1 divides qC. Labels gcd(h−1,F) with M/F≤q bound log count by (log 2+o(1)) log n/log log n. Gives period and eventual bill count upper bounds.   Review — Each prime valuation left after division by gcd(h−1,F) is ≤v_p(M/F). The shared gcd is invertible mod q so residuals agree in [1,q]. Last small factor at threshold can be counted as a binary choice if prime.  
**Artifacts:** REVIEW.tsv L46, THREE/RESULTS_INDEX.md L549 gaps.md §092. Family 10. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-047 | THREE-093 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-092. Large tied candidates have isolated budgets via congruence and union bound. Small candidates have only trivial ties. At most one query per candidate after public parameters for large C.   Review — For l sharing g with h, threatened residues above a have spacing g, so at most 12l/(hg) of l/g choices. The sum is negligible against inverse polylog density. Small ties force u=v by integer separation and then u=0 for x≠y. Each improving budget therefore decides at least one remaining candidate.  
**Artifacts:** REVIEW.tsv L47, THREE/RESULTS_INDEX.md L555 gaps.md §093. Family 10. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-048 | THREE-094 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-091. Separated pairs of cuts with prescribed h−1 dividing C have slope one above baseline. For the stated size, spacing and nondivisibility hypotheses each budget h reads its bit. Exact period lcm of selected lengths.   Review — At b=h its own slope-one term pays h−(h−1)=1. Another selected length cannot divide h, and even one residue costs more than h since both lengths are below sqrt C. Merging filler intervals cannot introduce a shorter gap.  
**Artifacts:** REVIEW.tsv L48, THREE/RESULTS_INDEX.md L561 gaps.md §094, readbits.py. Family 10. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-049 | THREE-095 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-081,092–094,096. Random separated divisors u and multiplier M give private primes for h=Mu+1. log log P, log Q and log log K all asymptotic to (log 2)log n/log log n.   Review — Condition all except j selected primes. Their product range exp(O(k)) times tolerance exp(−Ω(k log k)) contains at most one integer, hence one subset. Taking Bδ/3>log 4 permits union. Expected shared or small log mass O(k) vs Ω(k log k) makes the discarded fraction o(1). Spacing D^(1/2+ε/2+o(1)) dominates sqrt C.  
**Artifacts:** REVIEW.tsv L49, THREE/RESULTS_INDEX.md L567 gaps.md §095 and equation (11). Family 10. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-050 | THREE-096 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-094,035. For k selectable gaps and f false quotes, costs k(f+1)+f adaptive and k(2f+1) fixed even with arbitrary named budgets.   Review — A tie cannot reveal one deletion. Thus supports of one-deletion changes are disjoint along the full transcript. After k(f+1)−1 replies some neighbor has ≤f mismatches. Following it for f more leaves both live. Dissent counts telescope in the upper strategy.  
**Artifacts:** REVIEW.tsv L50, THREE/RESULTS_INDEX.md L573 gaps.md §096, readbits.log. Family 10. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-051 | THREE-097 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-091–096. All 22396 comparisons pass. 18 and 286 visible lengths with 25- and 1002-digit periods. Verified SAMcalc 4-gap quote plans at f≤2.   Review — Σ(2^n−1)=2036 nonempty cut sets through ten and 11 budgets each yield 22396. readback.py recalculates lcm of both readbits.log lists, giving 25 and 1002 digits. Four-gap formulas give 4,9,14 and 4,12,20.  
**Artifacts:** REVIEW.tsv L51, THREE/RESULTS_INDEX.md L579 gaps.md §097, gaps.py, gaps.log, readbits.py, readbits.log, formula.py. Family 11. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-052 | THREE-098 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-091. At most O(n^(1/3)) gap parameters needed by disjoint interval spacing. Entire symmetric price dictionary uses O(n^(1/3) log n) bits per member.   Review — For h≥H the active depths lie in two strips of width d/(H−1). Disjointness limits starts to 1+d/[H(H−1)] each. Equating n/H² with H gives cube-root packing.  
**Artifacts:** REVIEW.tsv L52, THREE/RESULTS_INDEX.md L585 transient.md §098. Family 11. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-053 | THREE-099 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-091,096,098. Independent digits at k=Θ(n^(1/3)) budgets with H=Θ(n^(1/3)) choices per position. Bills identical outside those positions. Exact k(f+1)+f adaptive and k(2f+1) fixed under f false quotes.   Review — At b=h quotient one gives d−h²+1−(h−1)r_h, recovering the digit by division after subtracting one. Next loss exceeds H(h−1). At 2h≥3.4H the left term already dominates. Adjacent depth differences exceed 100H/1.9²−H−1, sufficient for fillers.  
**Artifacts:** REVIEW.tsv L53, THREE/RESULTS_INDEX.md L591 transient.md §099 equation (13), transient.py. Family 11. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-054 | THREE-100 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-099. d=100H², H=floor(√(n/500)). A single insertion differs only at named h. Hence Ω(√n) adaptive quotes even with common eventual law.   Review — With p=2 only one pair is inserted so intermediate spacing is unnecessary. At h+1 the loss exceeds h−1. All later repetitions fall behind the left term. Each absent-case answer excludes at most one insertion.  
**Artifacts:** REVIEW.tsv L54, THREE/RESULTS_INDEX.md L597 transient.md §100, transient.py. Family 11. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-055 | THREE-101 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-099,100. Five sizes checked. 27-row SAMcalc tables with verified adaptive and fixed bills (3,3),(7,9),(11,15).   Review — Three ternary digits give 27 rows. The independent-coordinate price calculation 3(f+1)+f and 3(2f+1) gives (3,3),(7,9),(11,15). independent.log confirms original and replay transient logs agree.  
**Artifacts:** REVIEW.tsv L55, THREE/RESULTS_INDEX.md L603 transient.md §101, transient.py, transient.log. Family 11. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-056 | THREE-102 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-091. Last deviation budget b either below d(√d+1) or below dmk for competing lengths m,k≤√d+1.   Review — Distinct rational slopes differ by ≥1/(mk). The winning defect is ≤d, so a strict crossing requires b<dmk. A baseline crossing instead costs at most d times the winner denominator.  
**Artifacts:** REVIEW.tsv L56, THREE/RESULTS_INDEX.md L609 onset.md §102. Family 12. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-057 | THREE-103 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-102. Near-extremal rates force |mB−tA|=1, a(a+b₀+c)≥1 in normalized limits. Last transient at most X⁴−(1−o(1))X^(7/2) for X=√(n/2).   Review — Near equality forces determinant one as a gap twice as large halves the leading bound. In the limit integer u≥1 gives a(a+b₀+c)≥1. Expanding d−mk gives normalized loss ≥max(a,1/a).  
**Artifacts:** REVIEW.tsv L57, THREE/RESULTS_INDEX.md L615 onset.md §103. Family 12. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-058 | THREE-104 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-103. Four cuts with m=k+t, t=s²+s−1,k≡s+1 mod t give excess exactly one at (d−k)mk−Ak under the size and gap hypotheses.   Review — mB−tA=1 yields Ak≡1 mod m. Thus b is −1 mod m and 0 mod k. Defect difference d−A/m−k+1 minus b/(mk) is exactly one.  
**Artifacts:** REVIEW.tsv L58, THREE/RESULTS_INDEX.md L621 onset.md §104, onset.py, onset.log. Family 12. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-059 | THREE-105 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-104. Tiny positive second differences after subtracting 3s² place t∼√X for every large n. T(n)=X⁴−(1+o(1))X^(7/2), improving the coarse power-of-11 construction.   Review — Subtracting 3s² leaves second difference of order T^(−1/2) bounded below by 20/√T. Across T^(1/4) steps from an integer slope crossing the rise exceeds two and mesh O(T^(−1/4)) is finer than T^(−1/8). Slack from X−m dominates A/X.  
**Artifacts:** REVIEW.tsv L59, THREE/RESULTS_INDEX.md L627 onset.md §105, fit.py, fit.log. Family 12. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-060 | THREE-106 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-102,104. The smaller constant (√5−1)/8 from preliminary reasoning applies when first and last cuts are d+1 and n−d. In general 105 applies. Coprime progressions attain the balanced constant.   Review — A positive-depth competitor pays at least w(1−1/l). Hence 1/x−x≥max(v,1/v)≥1 asymptotically for x=l/√d. For the lower construction k≡1/q and r≡−q²/(q−1) mod t give k(k−1)r≡1. The balanced factor is φ/(φ+1) times 1/4.  
**Artifacts:** REVIEW.tsv L60, THREE/RESULTS_INDEX.md L633 onset.md §106, onset.py, onset.log, correction sent by ./post. Family 12. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-061 | THREE-107 · checked**  
**Status:** Control / Failed-as-declared    
**Summary & key equation(s):** Parent scope — 120/THREE-102–106. At d=40 pair of candidate terms first splits in one direction at 65. Wider fillers need only be slower, correcting the first script. Eight fitted sizes reach normalized loss 1.00040024. Local checks.   Review — For d=40 the two excesses at 65 are 49·16−12·65−3=1 and 77·32−38·65−1=−7. A wider filler can still have positive slope when d exceeds width times width minus one. Relative comparison repairs onset0. Local control only.  
**Artifacts:** REVIEW.tsv L61, THREE/RESULTS_INDEX.md L639 onset.md §107, delay.py, onset0.py, onset.py, fit.py and matching logs. Family 13. control_outcome none returned locally.  
**Priority:** medium

**R2-ONE-062 | THREE-108 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-021,023,024. Use private reference schedules per encoder and color singleton probes. n≤4K+2^(5K)(2r)^(3r+2), r=4^K, even for nonlinear messages. K_s=Θ(log log n) for s=8..11. Supersedes nonlinear opening in 025.   Review — Removing references costs ≤4K positions. Common vertex color fixes all private X bits, common edges fix before/after Y bits. independent.log singleton enumeration gives zero injective templates, so the 024 edge bound applies with 5K vertex bits.  
**Artifacts:** REVIEW.tsv L62, THREE/RESULTS_INDEX.md L645 pivot.md, Lemma.lean singleCollision, Lemma.log, peer note. Family 13. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-063 | THREE-109 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-029,030. K₂(n)≤3 for all n. Prefix length five leaves only 29 demands on seven positions. Shifted pairs handle all others.   Review — independent.py binary column elimination gives 55,55 of 99 and 29/29 repairs. With constant prefix two failed slopes consume both changes and multiply to one. One change leaves only one internal transition. Two force constant continuation.  
**Artifacts:** REVIEW.tsv L63, THREE/RESULTS_INDEX.md L651 newmenu.md §109, repaircheck.py, repaircheck.log SAMcalc common_record, peer note. Family 13. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-064 | THREE-110 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-109. Each row contributes one affine parity per view with independent complement. 9504 optimal prefix matrices among 2887680 compatible with constants. Minimum first-stage score 26 among 646494 mask-compatible graph pairs counted with one orientation. The wider 13-miss search timed out after mask formation.   Review — The codimension-one normal converts each active demand to a Walsh character. local/five8.log reproduces 2887680 admissible graphs, 9504 minimizers and 646494 pairs with minimum score 26. local/repair.log reaches zero. The wider run stopped before ranking.  
**Artifacts:** REVIEW.tsv L64, THREE/RESULTS_INDEX.md L657 newmenu.md §110, fivepair.cpp, five8.cpp, seven.py, pentadstub.py, repair.cpp and matching logs for the four searches. Family 13. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-065 | THREE-115 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-020,022,108. Given C edge colors guaranteeing a unique color in every induced set of 2 through D=(2s+2)(1+binom(s,2)) vertices, K_s(n)=O_s(log(C+1)) by two-bit linear relations and determinant expansion. First differing bit fails the premise.   Review — For ranks two and one reserve one coordinate each, leaving a rank-one group. For two and two both disappear. Right inverses of Q and left inverses of P isolate each matched variable. Their product forces a unique partial permutation. Remaining projected Q is onto and P injective, so induction gives coefficient one and cube sum one. Only boundedly many colors per request yield logarithmic menu by union bound.  
**Artifacts:** REVIEW.tsv L65, THREE/RESULTS_INDEX.md L687 edge.md, algebraic derivation. Family 13. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-066 | THREE-124 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-004. Any binary input polynomial filter to two output bits has a nonzero finite input yielding ≤3 runs. An endpoint-visible projection divides a binomial after removing delay. Explains search through memory seven.   Review — Choose a reading avoiding both endpoint annihilators. Mod g, z is invertible so some z^m=1. Input (1+z^m)/g preserves both endpoints and forces the interior onto a single hidden line. Constant g works with m=1.  
**Artifacts:** REVIEW.tsv L66, THREE/RESULTS_INDEX.md L741 compact.md §124, conv.py, conv.log. Family 14. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-067 | THREE-126 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-125. First pair (1033,1741) gave n+10 then n+8 even. Degree five sweep yielded 270 viable pairs, two permit dropping the entire two endpoint pairs, leading to 122.   Review — Dropping one symbol from each repeated endpoint pair preserves runs and saves two bits. local/bothall.log returns 10564 three-run survivors and 270 four-run survivors. local/punctboth.log leaves only 1565/1865 and 1817/1613 at two deletions per end.  
**Artifacts:** REVIEW.tsv L67, THREE/RESULTS_INDEX.md L753 compact.md §§126,128, both.cpp, bothall.cpp, convolution.py, punct.py, punct.cpp, punctboth.cpp, both.log, bothall.log, convolution.log, punct.log, punctboth.log, peer notes. Family 14. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-068 | THREE-130 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-115,116. Recording first differing values plus coordinate comparison signs isolates a unique edge on each 2–5 set. A 2×3 grid has multiplicities 3,3,3,2,2,2. Tests on all such subsets of 27 ternary and 16 quaternary words.   Review — In the 2+3 split the singleton of the triple must have identical comparisons to a and b, hence lies outside their interval. Only one strict cross sign can be duplicated. The 2×3 rectangle has 9 cross edges in three equal classes and duplicated internal edges.  
**Artifacts:** REVIEW.tsv L68, THREE/RESULTS_INDEX.md L777 signed.md, signed.py, signed.log. Family 14. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-069 | THREE-131 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-045,121. Grid filename collision replaced the early action table. Regenerated action evaluation from the same retained majority recurrence under a unique name. All 48 replay logs match, including both historical cost logs and six Lean checks. Three decompressed plan archives match (426 plans). Eight extra stdout checks match, including the prefix rankings. Clarified 001’s rounding above 2^n.   Review — readback.log confirms 48 original/replay log pairs and three decompressed archives. Initial unversioned comparison in initial.log missed Repair2 and Runs3. local/extras.sh and five8 regenerate the eight stdout checks in replay_index.log. Renamed grid reconstruction does not enter the invariant proof.  
**Artifacts:** REVIEW.tsv L69, THREE/RESULTS_INDEX.md L783 closeout.md, rebuild_actions.py, majority_actions.cpp, majority_actions.log, maj.log, pricegrid.log, replay.sh, replay.log, replay_aux.sh, replay_aux.log, replay_plans.sh, replay_plans.log, replay/ logs, verification.md, EVIDENCE.sha256, check_evidence.py. See 045 and 121. Family 14. control_outcome none returned locally.  
**Priority:** medium

**R2-ONE-070 | THREE-132 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-001. q=2^m, m divides n. n+m bits by one field sum per block plus one global squared-weight sum. Lower n+m−1. THREE-004 sharpens for four symbols.   Review — At most one block straddles the switch. Its two nonempty supports give distinct nonzero basis sums by disjointness. Determinant AB(A+B) is invertible. One empty support uses the first equation alone. One arbitrary field coordinate followed by binary pair choices gives a clique of 2^(m+n−1).  
**Artifacts:** REVIEW.tsv L70, THREE/RESULTS_INDEX.md L789 handoffs.md §132, outbox.jsonl line 2. Family 14. control_outcome none returned locally.  
**Priority:** medium

**R2-ONE-071 | THREE-133 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — 120/THREE-035. At unit costs Pₓ=rₓ−1+τₓ for covers of wrong targets is a lower bound. If a query in an optimal cover for each maximizing row exists at every reached nonterminal state, max Pₓ is attained. 038 gives a different argument for weight targets.   Review — A mismatch reduces r_x. A match lets a maximizing row remove one copy since every rival covered by that copy loses a life. Nonmaximizers cannot increase and integrality supplies unit descent. The opposite bound switches imitation one step before cover completion.  
**Artifacts:** REVIEW.tsv L71, THREE/RESULTS_INDEX.md L795 handoffs.md §133, outbox.jsonl line 28, cert.md. Family 15. control_outcome none returned locally.  
**Priority:** medium

**R2-ONE-072 | THREE-134 · checked**  
**Status:** Control / Failed-as-declared    
**Summary & key equation(s):** Parent scope — 120/THREE-032–034 solve the H(1)=2 example and replace earlier potentials. Line 41 shorthand corrected to V₁=2S+s by 055. Affine and onset corrections in 064,104–106. Peer notes, no native control.   Review — The last query blocks all majority choices since 12 misses 345, 34 misses 125 and singleton 5 cannot exceed one. The 055 bill correction uses 2S+s. Endpoint restriction belongs to 106. Local preliminary notes only.  
**Artifacts:** REVIEW.tsv L72, THREE/RESULTS_INDEX.md L801 handoffs.md §134, outbox.jsonl lines 19–22,41,44–46,61–63. Family 15. control_outcome none returned locally.  
**Priority:** medium

**R2-ONE-073 | FOUR-159 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-156,158. b=l+2^k m, 0≤l<2^k, m≥1. Total variation from independent sum v₂W(T,l)+Z_m is O(1/k+l/2^k+1/b).   Review — A borrow crosses bit k precisely if X mod 2^k<l, probability l/2^k. On its complement the upper process starts fresh. The independently extended low string supplies the volume correction by 158, giving the sum bound by union.  
**Artifacts:** REVIEW.tsv L73, FOUR/RESULTS_INDEX.md L949 REPORT.md §FOUR-159, limits.md, outbox.jsonl Family 16. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-074 | FOUR-160 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-146,148,159. For l=0,m=1 distance 1/(2b) for k≥1. At l=3,m=1, k=3→4 increases from 855/8192 to 57/512.   Review — The geometric comparison differs positively only at zero by 1/(2b). At l=3 convolution.log gives 57/512−855/8192=57/8192>0, excluding monotone approach.  
**Artifacts:** REVIEW.tsv L74, FOUR/RESULTS_INDEX.md L955 REPORT.md §FOUR-160, limits.md, convolution.py, convolution.log, atlas.py Family 16. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-075 | FOUR-161 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-157,158. Group fixed-distance bit changes along b→∞ with bounded runs. Independent centered borrow contributions plus origin valuation describe all subsequential limits in total variation along fixed patterns.   Review — A constant run of length j leaves different incoming borrows distinct only on one digit string of probability 2^−j. Union over boundedly many gaps tends to zero. The origin correction stays coupled to its own digits by 158.  
**Artifacts:** REVIEW.tsv L75, FOUR/RESULTS_INDEX.md L961 REPORT.md §FOUR-161, limits.md Family 16. control_outcome none returned locally.  
**Priority:** highest

**R2-ONE-076 | FOUR-162 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-161. At b=2^k−1, F−k tends in total variation to J+v₂(Σ2^j/(T−j)), J independent geometric on nonnegative integers and T uniform in binary residues.   Review — Iterating the normalized recurrence gives negative partial series plus 2^j times a stationary remainder tending to zero in probability. Tail valuation ≥j/2 eventually by summable probabilities. The initial ones subtract v₂(T), leaving the stated valuation with independent remote contribution.  
**Artifacts:** REVIEW.tsv L76, FOUR/RESULTS_INDEX.md L967 REPORT.md §FOUR-162, limits.md Family 16. control_outcome none returned locally.  
**Priority:** high

**R2-ONE-077 | FOUR-163 · checked**  
**Status:** Unconditional    
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-134,136,141. Compute sphere debit in poly(b,log T) using R=2^T mod (2^b W). At b=2, T=2507 even floor fails by 3636, T=2920 odd floor passes by 36.   Review — Writing 2^T=Wq+r gives R=W(q mod 2^b)+r exactly. W≤(T+1)^b so reduced products fit O(b log T) bits. independent.log and local/decision.log give (2,1374),(3,4258857), hence deficits 3636 and −36 using the listed thresholds. Depends on 136.  
**Artifacts:** REVIEW.tsv L77, FOUR/RESULTS_INDEX.md L973 REPORT.md §FOUR-163, implementation.md, capacity.py, residues.py, capacity.log Family 16. control_outcome none returned locally.  
**Priority:** highest

## Evidence locator by serial

All numbered entries refer to their identically numbered REVIEW.tsv rows. Family filenames are the decimal numbers with no extension. See evidence.md for execution environment and paths. No new controller submissions. All control_outcome fields are none returned locally. Parent statuses of open and control entries remain in the discovery indexes.

- 001–005, 062–070 — independent.py, initial.log, independent.log, readback.py, readback.log, local/hierarchy.log, local/five8.log, local/repair.log, local/extras.sh, local/bothall.log, local/punctboth.log, local/signed.log, replay_index.log, outbox.jsonl.
- 006–015 — local/jump.log, local/jumpstress.log, local/huge.log, local/periods.log, local/late.log and local/endpoint.log. Price examples at 035 retain both superseded implementations in the parent.
- 016–025, 036–040 — local/divisor.log, local/large.log, local/joint.log, sparse.log and local/sparsecheck.log. See 019 for the recursion-depth correction.
- 026–032 — continuation.md, local/poiss.log, local/compare_tie.log, local/tie_all.log, local/finaltie.log, local/fourtie.log. Preserve the q=3 loose Y2 bound and q=4 84 versus 82 in finaltie.log.
- 033–035 — certificate.md, last.py, last.log, local/cert.log, local/readback.log, local/fin244.txt, local/fin245.txt, local/bgt*.txt, local/bounded.sh. TWO-070 supersedes the onset interval of 068.
- 041–061 — local/sharp.log, local/delay.log, readback.log and independent.log. Scope of 106 is endpoint balanced. The term-only control in 107 is separate from the realizable cuts.
- 071–077 — family files 15–16, local/convolution.log and local/decision.log. THREE-134 links to superseding 055,056,063,064 and 104–106.

