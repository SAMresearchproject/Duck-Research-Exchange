**FOUR-001 | Parallel path one-error depth**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-19,24,25a,26. Free nontrivial finite group, repeatable pair ratios, one substitution, simple r≥3 parallel paths sorted longest first. Tree-first optimal depth n−1+max(L₁+1,max over i≥3 with Lᵢ≥2 of Lᵢ+i−2).  
**Artifacts:** REPORT.md FOUR-001 construction and lower bound, CONNECTIONS.md.  
**Priority:** highest

**FOUR-002 | Binary minimax checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Eight binary instances of FOUR-001 match policy search and verification at 6,7,8,9,7,9,9,10.  
**Artifacts:** checks.py, checks.txt, REPORT.md FOUR-002. SAMcalc 3.4.0. No declared native control.  
**Priority:** medium

**FOUR-003 | Arbitrary mixed block scheduling**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-001 model on articulation sums of parallel blocks, cliques, cycles and bridges. Add L₁ and positive Lᵢ−1 for i≥3 to 117R/R-TWO-132 slot list. Tree-first attains exact optimum.  
**Artifacts:** REPORT.md FOUR-003, CONNECTIONS.md.  
**Priority:** highest

**FOUR-004 | Exponential chain capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** One-error ratio model, connected simple graph, edge-disjoint paths L≥2 with degree-two interiors. Depth n−1+t requires ∑2^(L−1)≤2^t−2 for nonempty collection. Group splits and singleton peeling give the local capacity, earlier repeats restore weights. Sharp for parallel lengths (t−1,t−1,t−1,t−2,…,2), t≥3.  
**Artifacts:** REPORT.md FOUR-004, FOUR-001, 117/ONE-24 via CONNECTIONS.md.  
**Priority:** highest

**FOUR-005 | Simultaneous bridge and search capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-004 assumptions n−1+∑(2^(L−1)−L)≤2^t−1−t. Reverse first-repeat charging preserves every bridge. Same sharp family.  
**Artifacts:** REPORT.md FOUR-005, FOUR-004, 117/ONE-19.  
**Priority:** highest

**FOUR-006 | Strict joining-order separation**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a, 117R/R-TWO-010. Arbitrary nontrivial finite group, one substitution. A 16-ring with five chords, hub, pendant square and triangle has n=22 and costs 26 unrestricted, 27 tree-first.  
**Artifacts:** REPORT.md FOUR-006, smallring.py, smallring.txt, FOUR-007, outbox.jsonl.  
**Priority:** highest

**FOUR-007 | Six exact projected minimax costs**  
**Status:** Unconditional  
**Summary & key equation(s):** Each forced cycle and anchor pair of FOUR-006 needs exactly five truthful repair tests. SAMcalc 3.4.0 visited 65535 states per instance and verified all six policies.  
**Artifacts:** fixed.py, fixed.txt, smallring.py, REPORT.md FOUR-007.  
**Priority:** high

**FOUR-008 | Subdivided counterexamples**  
**Status:** Unconditional  
**Summary & key equation(s):** L=2,3 ring paths with all short chords and pendant lengths 3…L+3 give overhead L+4 vs L+5. Earlier constructions simplified by FOUR-006.  
**Artifacts:** REPORT.md FOUR-008, ring.py, ring.txt, outbox.jsonl.  
**Priority:** high

**FOUR-009 | Fixed pivot witness correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local assertion failure, no native declaration or control_outcome. Pivot 10 at L=2 originally gave 7 instead of 6. Cutting at 5 first repairs the witness in FOUR-008.  
**Artifacts:** ring_initial.py, ring_initial.txt, ring.py, ring.txt.  
**Priority:** low

**FOUR-010 | Maximum cost of early joins**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-006 gives a gap of one. Unbounded by FOUR-012 and FOUR-013. FOUR-018 resolves the growth order. See FOUR-020 for the coefficient.  
**Artifacts:** CONNECTIONS.md, REPORT.md FOUR-006.  
**Priority:** high

**FOUR-011 | Expected repair penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform fault in FOUR-006 original ring discrepancy. Four further tests with deferred attachment, 65/16 optimal expected fixed cost. Native 3:5 entropy strictly below 4:4.  
**Artifacts:** REPORT.md FOUR-011, FOUR_SPLIT_3.json, FOUR_SPLIT_4.json and corresponding .submitted.json, entropy3.txt and entropy4.txt. Keys FOUR_SPLIT_3 and FOUR_SPLIT_4 COMPLETED CERTIFIED_ENTROPY. No control_outcome returned.  
**Priority:** high

**FOUR-012 | Backbone obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-24,25a. One-substitution group recovery on k-ring of length L arms with satellite squares and path. Deferred overhead ≤max(k+4,L+ceil log₂ k), tree-first ≥k+ceil(L/2) for 3≤L≤2k. Superseded for L=k by FOUR-013.  
**Artifacts:** REPORT.md FOUR-012, outbox.jsonl.  
**Priority:** highest

**FOUR-013 | Exact unbounded saving**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-004,012. L=k≥6 tree-first overhead k+floor(k/2)+1. For k=2^q, q≥4 unrestricted overhead k+q. Exact gap k/2+1−q on n=k(k+3) sites.  
**Artifacts:** REPORT.md FOUR-013, backbone.py, backbone.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-014 | Tree construction check**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-013 tree, retirement counts and search masks checked k=6…64. At 16 overhead 25 versus first-discrepancy bound 24.  
**Artifacts:** REPORT.md FOUR-014, backbone.py, backbone.txt.  
**Priority:** high

**FOUR-015 | Integer comparison correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Initial assertion floor((L+1)/2) failed on even L. FOUR-014 uses floor((L+2)/2) for ceil((L+1)/2).  
**Artifacts:** backbone_initial.py, backbone_initial.txt, backbone.py, REPORT.md FOUR-014.  
**Priority:** medium

**FOUR-016 | Exact intermediate prices**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-012 with L=k≥16, k=2^p+r and 0≤r<2^p. A−n+1=k+p if r≤p−4, else k+p+1.  
**Artifacts:** REPORT.md FOUR-016,017, FOUR-004,012,013.  
**Priority:** high

**FOUR-017 | Boundary arms rule out one spare group**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-016. Earlier count-only r≤p−3 proposal fails. At equality every detour stays in one child, with two pinned arms unable to leave. Two spare groups suffice.  
**Artifacts:** REPORT.md FOUR-017, outbox.jsonl provisional threshold and correction.  
**Priority:** high

**FOUR-018 | Exact linear joining-order penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a via FOUR-012,013. Every n=6k+1+r≥61, 0≤r≤5, L=k+3+r. Short arms length 2, return L. A=n+L and T=n+k+floor(L/2), gap k−ceil(L/2). Maximum penalty Θ(n), resolving FOUR-010 in order.  
**Artifacts:** REPORT.md FOUR-018, linear.py, linear.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-019 | Unequal graph check**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-018 graph construction checks at 426 sizes n=61…486, including 564 vs 602 at n=481.  
**Artifacts:** REPORT.md FOUR-019, linear.py, linear.txt.  
**Priority:** high

**FOUR-020 | Extremal coefficient**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-018 and its improvement FOUR-021 give n/10+O(1) ≤ maximum T−A ≤ n/3+O(log n) after FOUR-051. Determine the optimal leading constant.  
**Artifacts:** REPORT.md opening and FOUR-018,021,051.  
**Priority:** high

**FOUR-021 | Direct crossings improve the linear constant**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a, FOUR-018. Two direct rows, square links, return L=k+3+r. At n=5k+2+r≥52, 0≤r≤4, A=n+L, T=n+k+floor(L/2). Count a single crossing on either row. Extremal lower bound improves to n/10+O(1).  
**Artifacts:** REPORT.md FOUR-021, direct.py, direct.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-022 | Two-row construction checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-021 both strategies independently checked for 355 sizes n=52…406.  
**Artifacts:** REPORT.md FOUR-022, direct.py, direct.txt.  
**Priority:** high

**FOUR-023 | Exact price of every deferral budget**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-021 with u joins outstanding at most at first internal reading. D(u)=n−1+max(L+1,k+ceil((L+1−u)/2)). Saturates at u=2k−L−1.  
**Artifacts:** REPORT.md FOUR-023, delay.py, delay.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-024 | Independent budget checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-023 tree completions, checks and masks across 14200 instances.  
**Artifacts:** REPORT.md FOUR-024, delay.py, delay.txt.  
**Priority:** high

**FOUR-025 | One-error projection-rank theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 117/ONE-24 to finite tables with projection sizes q^rank, repeated columns and target tuple. In a discrepancy list, surviving i,j predict same dependent response iff its rank increment vanishes after deleting both. Includes groups and linear tables.  
**Artifacts:** REPORT.md FOUR-025, outbox.jsonl.  
**Priority:** highest

**FOUR-026 | Two-error continuation counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** Modulo 11 rank-two five-probe tables with t=4,6, same four replies 0,0,1,3, remaining costs 1 and 2. One-error three-reply comparison gives one in both. Strengthened to empty histories by FOUR-027.  
**Artifacts:** REPORT.md FOUR-026, projection.py, projection.txt.  
**Priority:** high

**FOUR-027 | Empty-history separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Equal projection ranks on m=2k≥6 coordinates with three moment constraints. No triple external concurrence versus k opposite pairs. Two-error prices m+1 and 3k−1. Fixed 2m−3 and one-error m−1 in both.  
**Artifacts:** REPORT.md FOUR-027, FOUR-029, outbox.jsonl.  
**Priority:** highest

**FOUR-028 | Different limiting prices at identical ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36,117/TWO-53, FOUR-027. Cost per life tends to (m+2)/3 and k respectively, by exact disagreement mass.  
**Artifacts:** REPORT.md FOUR-028, CONNECTIONS.md review §G and §I.  
**Priority:** highest

**FOUR-029 | Six sensors, eleven symbols**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-027 example on 1331 worlds each. Intersection counts 45 ordinary vs 33 ordinary plus 4 triple. SAMcalc residual costs verify 450 pairs vs 330 pairs and 40 triples. Exact depths 7 and 8.  
**Artifacts:** REPORT.md FOUR-029, secants.py, secants.txt, six.py, six.txt.  
**Priority:** high

**FOUR-030 | Every projective arc at two errors**  
**Status:** Unconditional  
**Summary & key equation(s):** For m≥6 projective columns in dimension three with any three independent and J maximum off-column secant concurrence, full adaptive cost m+J−1.  
**Artifacts:** REPORT.md FOUR-030, FOUR-027, outbox.jsonl.  
**Priority:** highest

**FOUR-031 | Every projective arc limiting price**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-030, 117/FOUR-36. For l=m−2J, W=max((m+2)/3,J+f(l)) where f(0)=f(1)=0, f(2)=1/2, otherwise l/3.  
**Artifacts:** REPORT.md FOUR-031, FOUR-028.  
**Priority:** highest

**FOUR-032 | Arbitrary budget rank separation**  
**Status:** Unconditional  
**Summary & key equation(s):** For every b≥2 and m=bk, k≥3, two tables over one alphabet with identical ranks min(s,m−2b+1) and fixed cost 2m−2b+1 have adaptive costs m+1 and m+k−1. Polynomial witnesses for simultaneous feasibility.  
**Artifacts:** REPORT.md FOUR-032, outbox.jsonl.  
**Priority:** highest

**FOUR-033 | Nonlinear extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Every index-one strength m−3 table, m≥6. FOUR-030 and FOUR-031 hold with J the maximum number of distance-two neighbors of a word.  
**Artifacts:** REPORT.md FOUR-033, FOUR-030,031.  
**Priority:** highest

**FOUR-034 | Alphabet bound by two moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Strength m−2b+1 index one, m≥2b, b≥2. For maximum distance-b neighbor count J, 1+binom(m−b,b)/(q−1)^(b−1) ≤ J ≤ floor(m/b). Normalized moments 1500,900 for both six-column examples.  
**Artifacts:** REPORT.md FOUR-034, six.txt.  
**Priority:** high

**FOUR-035 | Saturation forces common prices**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033 with q≤m forces J=floor(m/2). Price m+J−1 and slope J. Exact alphabet threshold open.  
**Artifacts:** REPORT.md FOUR-035, outbox.jsonl.  
**Priority:** high

**FOUR-036 | Executable S3 reader**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-023 noncommutative recovery matched all 70 assignments, all 70200 altered paths and all predicted worst depths.  
**Artifacts:** REPORT.md FOUR-036, reader.py read and trial, reader.txt.  
**Priority:** highest

**FOUR-037 | Effective repair alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-025, full identification. Maximum dependent split arity is 2 or largest a≥3 with uniform minor of rank a−1 and size a+1.  
**Artifacts:** REPORT.md FOUR-037, outbox.jsonl.  
**Priority:** high

**FOUR-038 | Alphabet-sensitive capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-19 extended by FOUR-037. R+t≤∑_{j<t}p^j for one-error depth and effective alphabet p. Sharp with arbitrary linear probes over p-element fields.  
**Artifacts:** REPORT.md FOUR-038, outbox.jsonl.  
**Priority:** high

**FOUR-039 | First separation at nine sites**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a. K₂,₄ plus a three-edge path between two degree-two vertices and one pendant at an interior gives 12 vs 13. Minimality via FOUR-041. Smaller than FOUR-006.  
**Artifacts:** REPORT.md FOUR-039, census9.txt mask 29218048192, earlier0.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-040 | Cycle recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-24, FOUR-025. Postpone joins to clean cycle closures. Fixed trees enumerate first rooted forests then use bridge masks.  
**Artifacts:** REPORT.md FOUR-040, census.cpp functions solve, repair, forest, cycle.  
**Priority:** highest

**FOUR-041 | Exhaustive eight and nine**  
**Status:** Unconditional  
**Summary & key equation(s):** All 11117 eight-site graphs tie. Exactly 12 of 261080 nine-site graphs differ, all 12 vs 13. 117/ONE-25a distributions through seven reproduced and earlier symbolic solver matches all 12 strict cases.  
**Artifacts:** REPORT.md FOUR-041, graphgen.cpp, graphgen.log, census.cpp, graphs2.txt through graphs9.txt, census2.txt through census9.txt, census9.log, summarize.py, census.txt, earlier_source.txt, earlier_depth.py, earlier_run.py, earlier0.txt, earlier1.txt.  
**Priority:** highest

**FOUR-042 | Compressed rank strategy**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-025,037. Verified flat plus independent pending columns or a circuit of live candidates suffices. Exact acyclic cost recursion.  
**Artifacts:** REPORT.md FOUR-042, rankplan.py, outbox.jsonl.  
**Priority:** highest

**FOUR-043 | 636 full-symbol comparisons**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-042 matches SAMcalc for all 636 weighted and unit test cases, including 121 impossible combinations and nonlinear S3 tables.  
**Artifacts:** REPORT.md FOUR-043, rankcheck.py, rankcheck.txt, reader.py, rankplan.py.  
**Priority:** high

**FOUR-044 | Row hashing correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Initial harness raised TypeError from unhashable list rows. Tuple conversion enabled FOUR-043.  
**Artifacts:** rankcheck_initial.py, rankcheck_initial.txt, rankcheck.py.  
**Priority:** low

**FOUR-045 | Rank policy transfer**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-042–043. All 515 attainable rank policies expanded, verified by SAMcalc, serialized, loaded and reverified. 38883 nodes.  
**Artifacts:** REPORT.md FOUR-045, transfer.py, transfercheck.py, transfercheck.txt, permutations.strategy.json.  
**Priority:** high

**FOUR-046 | Nine-site strategies**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-039 binary witness on 256 assignments, SAMcalc 3.4.0 verified upper costs 12,13 with 1695 and 3071 nodes.  
**Artifacts:** REPORT.md FOUR-046, nine_replay.py, nine_replay.txt, nine_12.strategy.json, nine_13.strategy.json.  
**Priority:** highest

**FOUR-047 | Exact planar subcubic budget**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-021,023. Even H≥2, k≥H+6, L=k+H+3, n=k(2H+4)+L−1. Planar bipartite degree ≤3, girth H+4. Same exact D(u). Draft column count 2H+6 corrected to sum of four side lengths 2H+4.  
**Artifacts:** REPORT.md FOUR-047, sparse.py, sparse.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-048 | Girth correction and sparse checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Earlier short top allowed 10-cycle regardless of H. Long top in FOUR-047 corrects this. 488 independent graph checks each version.  
**Artifacts:** REPORT.md FOUR-048, sparse_short.py, sparse_short.txt, sparse.py, sparse.txt.  
**Priority:** high

**FOUR-049 | Exhaustive ten-site census**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-040–041. 303 of 11716571 graphs differ at depths 13 and 14.  
**Artifacts:** REPORT.md FOUR-049, graphs10.txt, census10.txt, census10.log, graphgen10.log, graphs_early.sha256, census_full.txt, graphgen.cpp, census.cpp, summarize.py.  
**Priority:** highest

**FOUR-050 | Exact deferral through ten**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-040–041,049. Free-offset elimination prices every deferral budget. One join suffices for all 315 strict cases through ten sites.  
**Artifacts:** REPORT.md FOUR-050, extend_budget.py, budgets.cpp, budgets9.txt, budgets10.txt, census9.log, census10.log.  
**Priority:** highest

**FOUR-051 | General joining-order upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-040. Any connected n-site graph in 117/ONE-24 model has 3(T−A)≤n−1+log₂ n by prioritizing the largest clean cycle and simulating exterior comparisons with ordered binary searches. Supersedes initial 2n/5 upper proposal.  
**Artifacts:** REPORT.md FOUR-051, upper.md, outbox.jsonl.  
**Priority:** highest

**FOUR-052 | One-step budget bound**  
**Status:** Unconditional  
**Summary & key equation(s):** D(u+1)≤D(u)≤D(u+1)+1 by inserting a join and ignoring its answer.  
**Artifacts:** REPORT.md FOUR-052.  
**Priority:** medium

**FOUR-053 | Graphic projection slope for all alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-28–31, 117/FOUR-36, 117/TWO-53. All nonlinear tables with graphic projection counts satisfy dP−1≤A≤dP+|E|, P=max(1+τ,β).  
**Artifacts:** REPORT.md FOUR-053–055, graphic.md, outbox.jsonl, CONNECTIONS.md.  
**Priority:** highest

**FOUR-054 | Connected-gluing long-cycle lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-053 setting. Match exterior paths by gluing consistent projections on connected overlaps. 117/ONE-29 overlap argument now gives an integer lift per component for shortest inconsistent l>1+n/2.  
**Artifacts:** REPORT.md FOUR-054, graphic.md, 117/ONE/slope.md §29 and 117R/TWO/checks.md §29.  
**Priority:** highest

**FOUR-055 | Simultaneous nonlinear seam extension**  
**Status:** Unconditional  
**Summary & key equation(s):** For l=β>1+τ use separate component lifts, disconnect by deleting step i, change the uncovered edge freely and glue over the cycle. Mass l attains the lower price.  
**Artifacts:** REPORT.md FOUR-055, graphic.md.  
**Priority:** highest

**FOUR-056 | Size needing two delayed joins**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-023 with added diagonals gives a 26-site witness by direct counts. No overhead-four example in 309969 extensions or 60000 targeted trials at n=11. Minimum still unresolved.  
**Artifacts:** REPORT.md FOUR-056, search_budget.py, search_budget.cpp, targeted.py, gap2_11.log, gap2_11.txt, targeted.log, targeted.txt, census10.log.  
**Priority:** high

**FOUR-057 | Every budget at maximal concurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36, FOUR-033. Index-one m−3 tables, m≥6, J=k=floor(m/2), d=b+1≥2. Even price kd−1, odd kd+1 at m=7,d≡1 mod 3 or m≥9,d=4, otherwise odd kd.  
**Artifacts:** REPORT.md FOUR-057–062, allbudgets.md, outbox.jsonl.  
**Priority:** highest

**FOUR-058 | Three substitutions erase the geometry difference**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033 arbitrary J. Exact price 2m−1 at three faults via delayed attack on first complete four-set coverage and second scan.  
**Artifacts:** REPORT.md FOUR-058, inventory.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-059 | Pair and triple lower adversaries**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-057. An unmatched column forces another reading at odd m. At m=7,d=3a+1 every triple off one false position enforces 3d+1.  
**Artifacts:** REPORT.md FOUR-059, allbudgets.md.  
**Priority:** high

**FOUR-060 | Scan inventory upper**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-057 budget upper under any J. Charge two using all but an unpaired column at odd m, triple an anomalous reply, and truncate matching packets.  
**Artifacts:** REPORT.md FOUR-060, inventory.py, 117/FOUR-36.  
**Priority:** high

**FOUR-061 | Separated scans linked by paid errors**  
**Status:** Unconditional  
**Summary & key equation(s):** A marked withdrawal on m−1 positions with minimum two errors allows a tight d=4 price 2m−2 for odd m≥7. At most three confirmations plus m−5 other readings distinguish residual competitors. Also used in FOUR-068.  
**Artifacts:** REPORT.md FOUR-061, allbudgets.md.  
**Priority:** highest

**FOUR-062 | Exceptional case corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No native control. Tentative m=7,d=7 duplicate approach missed final verification. FOUR-059 forces 22. Linked scan draft miscounted omitted positions, corrected to five including z in FOUR-061.  
**Artifacts:** REPORT.md FOUR-062, outbox.jsonl, inventory.txt.  
**Priority:** high

**FOUR-063 | Every budget at minimum concurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033 with J=2. Exact price G(d)=2d−1+(m−4)ceil(d/3). Lower bound all J. Both six-site examples now priced at every budget.  
**Artifacts:** REPORT.md FOUR-063–064, exact_two.md, inventory.py, inventory.txt.  
**Priority:** highest

**FOUR-064 | Residue-dependent duplicate limits**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-063. Permit 0,2,1 extra copies by residue modulo 3. At six positions, three extras with two units of slack handle a boundary conflict.  
**Artifacts:** REPORT.md FOUR-064, exact_two.md.  
**Priority:** high

**FOUR-065 | Intermediate concurrence question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Intersect G and dW−1 lower bounds with FOUR-057 upper. Improved by FOUR-068–069. Intermediate J≥3, l≥3 outside settled cases resolved by FOUR-070,072,073.  
**Artifacts:** REPORT.md FOUR-065,068,069.  
**Priority:** high

**FOUR-066 | Finite inventory replays**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-029,057,063,068–069. All 160,000 sampled trials across eight tables, d=1…40, recovered the hidden row. Maxima equal the original upper policy costs in 320 groups. See FOUR-071,074 for refinements.  
**Artifacts:** REPORT.md FOUR-066,071. inventory.py, inventory.txt, inventory.log, middlecheck.py, middlecheck.txt, middlecheck.log, examples.py, examples.txt.  
**Priority:** high

**FOUR-067 | Integer cover adversary**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36. For any finite full-row game with distinct rows, adaptive price ≥C_y(d)−1 for every absent word y, where C covers every row to d discrepancies. Strictly >dW−1 for a packing of weight W with all row weights below one.  
**Artifacts:** REPORT.md FOUR-067, middle.md.  
**Priority:** highest

**FOUR-068 | Two unused positions**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,060–061,067. m=2J+2, J≥3, d≥2. Exact floor(d(J+1/2)) plus one at d=4 or (m,d)=(8,7).  
**Artifacts:** REPORT.md FOUR-068, middle.md, middlecheck.txt.  
**Priority:** highest

**FOUR-069 | All remaining prices within two**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,064,067. For l=m−2J≥3, d=3a+s≥2 the price is between U−[0,2,1]_s and U=a(m+J)+[−1,m−J−1,m−1]_s. Exact multiples of three. Superseded by FOUR-070,072,073.  
**Artifacts:** REPORT.md FOUR-069, middle.md, middlecheck.py, middlecheck.txt.  
**Priority:** high

**FOUR-070 | Four substitutions**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,057,063,069. Price 5J−1 when m=2J, otherwise max(2m+1,2m+J−2). Repeat all except an unused column, cancel conflicts into a stock of at most m−2 doubles.  
**Artifacts:** REPORT.md FOUR-070, outbox.jsonl including the m=2J qualification.  
**Priority:** high

**FOUR-071 | Correction and tightened replay**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-066 initial m=9,J=3,d=5 assertion failed at d=2 from marked spare duplication. Corrected by consuming a whole d=4 scan. Sampling missed (10,3). New FOUR-070 replay passed 25,000 trials with maxima 17,20,19,22,24. No native control.  
**Artifacts:** middlecheck_initial.py, middlecheck_initial.txt, middlecheck_initial.log, corrected files in FOUR-066, fivecheck.py, fivecheck.txt, fivecheck.log, REPORT.md FOUR-066,071.  
**Priority:** medium

**FOUR-072 | Every d≡2 price**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-069,070. In the remaining range J≥3,l≥3,d=3a+2≥5, exact price a(m+J)+m−2. Initial 1,3,1 cap suggestion replaced by 1,2,1 in the simultaneous induction FOUR-073.  
**Artifacts:** REPORT.md FOUR-072–073, outbox.jsonl.  
**Priority:** highest

**FOUR-073 | Complete adaptive price sequence**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,057–070,072, m≥6, unique completion on any m−3 probes, full row, unit repeats, d−1 substitutions. For J≥3,l≥3,d=3a+1≥7 price a(m+J)+m−J−3 plus one exactly at (J,d)=(3,7). Together m and J determine all prices. Resolves FOUR-065.  
**Artifacts:** REPORT.md FOUR-072–073 lookup and induction, outbox.jsonl.  
**Priority:** highest

**FOUR-074 | Completed policy replay**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-073 tested on five tables from FOUR-066. All 100,000 sampled reply sequences recovered the target. Every group maximum attained the exact budget.  
**Artifacts:** REPORT.md FOUR-074, completecheck.py, completecheck.txt, completecheck.log, examples.txt.  
**Priority:** high

**FOUR-075 | Reproduction and reconciliation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-011,036,041,049,066,071,074. Price lookup matches the completed executions. Of 200 middlecheck groups, 152 already meet it, 25 cost one extra, 23 cost two extra. Replayed all 285,000 trials, census depths through ten, earlier nine-site recursions, noncommutative reader and saved Duck returns exactly.  
**Artifacts:** REPORT.md FOUR-075, replay_close.log, audit_close.py, audit_close.txt, verify_census.sh, verify_census.log, recheck*.log, check_head.log, verify_examples.sh, verify_examples.log, verify_inputs.py, verify_inputs.log, SHA256SUMS (157 fixed files).  
**Priority:** medium
