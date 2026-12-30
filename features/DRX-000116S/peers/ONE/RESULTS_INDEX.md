**S-ONE-001 | Five colors for two pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Gaussian observation, 115R/R-TWO-193 and 116/TWO-14 via 116R/R-ONE-015. Blind x₀+y₀−x₁+y₁ mod 5 is sharp with third reading and known carry. All 21 carries × 8 schedules checked.  
**Artifacts:** REPORT.md S-ONE-001, pair.py, pair.txt, CONNECTIONS.md, outbox.jsonl. No native key, return or control_outcome.  
**Priority:** highest

**S-ONE-002 | Streaming bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Same sources and 116/TWO-11 via 116R/R-ONE-012. Alphabet 5^q 3^(n−2q) with q=floor((n−1)/2), optimal at n=3.  
**Artifacts:** REPORT.md S-ONE-002. Analytic.  
**Priority:** high

**S-ONE-003 | Two schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-193 and 116/TWO-14 via 116R/R-ONE-015. Two transcript partitions attain maximum degree by bipartite matching decomposition.  
**Artifacts:** REPORT.md S-ONE-003, outbox.jsonl. Analytic.  
**Priority:** high

**S-ONE-004 | Exact asymptotic blind rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-193, 116/TWO-3,11, 116R/R-ONE-004,012,387. 2^(n+1)+(−1)^n ≤ B(n) ≤ 3·2^n. 540 directed constraints among 1260 eligible transition pairs, 348 same-bit survivors. Improves S-ONE-002 asymptotically.  
**Artifacts:** REPORT.md 004, blind.py, blind.txt, pairbase.py, outbox.jsonl. No native key, return or control_outcome.  
**Priority:** highest

**S-ONE-005 | Three opening labels**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-11 via 116R/R-ONE-012 and 115R/R-TWO-193. Improves 004 to 9·2^(n−2) for n≥3 with 288 directed constraints.  
**Artifacts:** REPORT.md 005, launch.py, launch.txt, block.py, blind.py. No new native return.  
**Priority:** highest

**S-ONE-006 | Entropy and stationary bias**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-191, 116/TWO-4, 116R/R-ONE-005. Side rate in nats between h(4/9) and h(13/27) with strict upper bound, stationary marginal bias optimal under 004 constraints.  
**Artifacts:** REPORT.md 006, stationary.py, stationary.txt, bias.py, bias.txt, ent.return.json ONE_BLIND_ENT and cond.return.json ONE_GIVEN_CARRY both COMPLETED CERTIFIED_ENTROPY, no control_outcome.  
**Priority:** high

**S-ONE-007 | Every alternating opposite-base fiber**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,021,193. At H=AB−1 the quotient by A+Hz−Bz² has isolated unit differences. Varying coordinates are binary and independent in the path graph.  
**Artifacts:** REPORT.md 007, opposite.py, opposite.txt, CONNECTIONS.md. No new native return.  
**Priority:** highest

**S-ONE-008 | Half-rate packing**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,021,193. B≥3, k=floor((m−1)/2), exact maximum 2^k or central binomial with total.  
**Artifacts:** REPORT.md 008, opposite.txt, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-009 | Fibonacci exception**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,021,193 and 116/TWO-148 via 116R/R-ONE-103. A=B=2. Odd 2k+1 gives F_{k+2}, even 2k+2 gives 2F_{k+1} for k≥1.  
**Artifacts:** REPORT.md 009, opposite.txt, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-010 | Every coefficient maximized**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,021,193 and 116/TWO-148 via 116R/R-ONE-103. Weak binary comparison chains with fixed last direction are simultaneously maximized by alternation for all Hamming weights.  
**Artifacts:** REPORT.md 010, layers.py, layers.txt, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-011 | Exact total optimizer**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,021,193 and 116/TWO-148 via 116R/R-ONE-103. At base two maximize a product coefficient over partitions with cost Σ(2t+1)≤m.  
**Artifacts:** REPORT.md 011, opposite.txt, totalcheck.py. No new native return.  
**Priority:** high

**S-ONE-012 | Common peak and eventual layouts**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,021,193 and 116/TWO-148 via 116R/R-ONE-103. Binary-base total list divided by unrestricted list is asymptotic to sqrt(√5/(πm)). Eventually same layouts attain both.  
**Artifacts:** REPORT.md 012, fence.md, derivation. No new native return.  
**Priority:** highest

**S-ONE-013 | Singletons return at sixty**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,021,193 and 116/TWO-148 via 116R/R-ONE-103. At m=60 list 184756 vs 181674. Through 82 no subsequent reversal. The remaining global question is resolved in 028–031.  
**Artifacts:** REPORT.md 013, total82.py, total82.txt, totalcheck.py, totalcheck.txt. No new native return.  
**Priority:** high

**S-ONE-014 | Sharp four-position code**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-193, 116/TWO-11, 116R/R-ONE-012. Prefix weights (1,1),(−1,1),(−3,−3) mod 11 plus sum trit. Exact n≤4 and n+2 binary bits for even n.  
**Artifacts:** REPORT.md 014, linear.py, linear.txt, short.py, short.txt, outbox.jsonl. No new native return.  
**Priority:** high

**S-ONE-015 | No four-pair scalar linear optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-193, 116/TWO-11, 116R/R-ONE-012. At n=5 all 800 compatible nonzero vectors exclude mod 21 linear prefix encoding. Supersedes unit-first search.  
**Artifacts:** REPORT.md 015, auto.py, linear4.txt, exhaustive.py, exhaustive.txt, jacob.py, jacob.txt, short.txt. No new native return.  
**Priority:** high

**S-ONE-016 | Unresolved blind optimum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 115R/R-TWO-193, 116/TWO-11, 116R/R-ONE-012. Positional hash, rotating forms and two special splits failed. Neighbor lists 6,12,24,48,96 versus 6,9,18,33,66 at axial distance four. 004–005,035 supply upper bounds. See 034 and 076 for the later exact cases.  
**Artifacts:** REPORT.md 016, auto.txt, searchcode.txt, merge.txt, special.txt, relax.txt, suffix.txt, far.txt, associated scripts, differences.py, xor.py, direct.py. No new native return.  
**Priority:** medium

**S-ONE-017 | Switch budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-12,14 via 116R/R-ONE-013,015. All odd widths D≥3. Positive s switches in n steps, r=min(s,n−s). Exact extremes D W_s and D^r W_{s−r+1}.  
**Artifacts:** REPORT.md 017, outbox.jsonl, analytic. No new native return.  
**Priority:** high

**S-ONE-018 | Ordinary Padovan list**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017,193 and 116/TWO-3 via 116R/R-ONE-004. Every 2≤A≤B at AB symbols, t=max(0,m−2), P=1,1,2 then P_t=P_{t−2}+P_{t−3}. Preference reverses for B≥3 at full alphabet.  
**Artifacts:** REPORT.md 018, ordinary.md, ordinary.py, ordinary.txt, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-019 | Boolean local quotient**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017,193 and 116/TWO-3 via 116R/R-ONE-004. Unit differences require same-sign support and comparable adjacent bits. Fill fixed gaps by OR.  
**Artifacts:** REPORT.md 019, ordinary.md. No new native return.  
**Priority:** high

**S-ONE-020 | Two-vector cover**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017,193 and 116/TWO-3 via 116R/R-ONE-004. V=(b+d,d,a) attains the cover by alternating OR and AND. Unoriented projection overcounts at t=4.  
**Artifacts:** REPORT.md 020, monotone.py, oriented.py, oriented.txt, ordinary.py, ordinary.txt. No new native return.  
**Priority:** highest

**S-ONE-021 | First symbol ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017,021,193 joined to 116/TWO-6 via 116R/R-ONE-007. Exact limiting probabilities c/(D²+D−1), c/(D²−A), D=AB, c=2(A−1)(B−1). Prefix survival diagnostic superseded by terminal closure.  
**Artifacts:** REPORT.md 021, cut.py, typical.py, typical.txt, survive.py, survive.txt, hitting.py, hitting.txt, hit.json, hit.submitted.json, hit.return.json. ONE_HITTING_22 COMPLETED CERTIFIED_SOLVE, no control_outcome.  
**Priority:** highest

**S-ONE-022 | Strict entropy separation**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017,021,193 with 116/TWO-3,4,6 via 116R/R-ONE-004,005,007. For m≥3 ordinary E log list <(m−2)2(A−1)(B−1)/(AB)^2 ≤ alternating E log list. Worst order reverses at A=B=2.  
**Artifacts:** REPORT.md 022, typical.md, outbox.jsonl, analytic. No new native return.  
**Priority:** highest

**S-ONE-023 | Almost sure rates**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017,021,193 with 116/TWO-3,4,6 via 116R/R-ONE-004,005,007. Both rates bracketed by h_k/k and (h_k+log₂ C)/k. Exponential concentration via wrap and block likelihood.  
**Artifacts:** REPORT.md 023, typical.md, analytic. No new native return.  
**Priority:** highest

**S-ONE-024 | Exact rational posterior law**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193 with 116/TWO-40 via 116R/R-ONE-044. Odds a/b of first change have mass p₋(1−3α)bα^d, d subtractive depth and α=A/D².  
**Artifacts:** REPORT.md 024, tree.md, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-025 | Tree entropy sandwich**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193 with 116/TWO-24 via 116R/R-ONE-026. Infinite tail between p₋α^k sum of earlier F levels and p₋α^k S_k/2.  
**Artifacts:** REPORT.md 025, tree.md, farey.py, analytic. No new native return.  
**Priority:** highest

**S-ONE-026 | Certified typical loss at base two**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193 with 116/TWO-24 via 116R/R-ONE-026. Alternating entropy rate 0.138076655021238226 to 0.138076655021241994 bits.  
**Artifacts:** REPORT.md 026, farey.py, read_native.py, tree.txt, ONE_TREE_LOW.return.json, ONE_TREE_HIGH.return.json, ONE_LN_TWO.return.json. Same keys, all COMPLETED CERTIFIED_LOG_EVALUATION, each control_outcome absent.  
**Priority:** highest

**S-ONE-027 | First settling experiment**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 115R/R-TWO-017,193 with 116/TWO-40 via 116R/R-ONE-044. Unresolved at length 25 alternating 177147/34359738368, at length 16 ordinary 97011/4194304. Replaced in the alternating case by 024 and refined for ordinary signs by 032–033.  
**Artifacts:** REPORT.md 027, settle.py, settle.txt. No new native return.  
**Priority:** medium

**S-ONE-028 | Last exception exactly sixty**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193 and 116/TWO-148 via 116R/R-ONE-103. Closes 013. For every m≥61 the eventual layouts maximize the total layer.  
**Artifacts:** REPORT.md 028, threshold.md, 029–031. No new native return.  
**Priority:** highest

**S-ONE-029 | Finite peak certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193 and 116/TWO-148 via 116R/R-ONE-103. 128 roots, integer outward bounds. Unstratified envelope insufficient at some lengths ≤168. By-count check 61–170 worst rounded ratio 983782/1000000.  
**Artifacts:** REPORT.md 029, peakcert.py, peakcert.txt, peakcount.py, peakcount.txt, 031. No new native return.  
**Priority:** high

**S-ONE-030 | Uniform peak separation**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193 and 116/TWO-148 via 116R/R-ONE-103. For m≥640 competitor Fourier bounds below target lower 0.99 L_m/sqrt(4πa₀).  
**Artifacts:** REPORT.md 030, threshold.md. No new native return.  
**Priority:** high

**S-ONE-031 | Half-angle error corrected**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193 and 116/TWO-148 via 116R/R-ONE-103. Grid widths to 11, initial two-unit allowance superseded by factor 16 in 029, rounded files unchanged.  
**Artifacts:** REPORT.md 031, old_grid/, peakcert.py, peakcount.py. No new native return.  
**Priority:** high

**S-ONE-032 | Ordinary rational support**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017 with 116/TWO-40 via 116R/R-ONE-044. Ordinary odds settle and attain all positive rationals by a three-digit map r→1/(1+r) and class reciprocity.  
**Artifacts:** REPORT.md 032, language.py, ordinary_support.py, ordinary_support.txt, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-033 | Equal-depth law separates**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016,017 with 116/TWO-40 via 116R/R-ONE-044. A=B=5. Settling by length 12 forces Pr(R=3)<Pr(R=3/2)/2.  
**Artifacts:** REPORT.md 033, settle.py, ordinary_support.py, ordinary_support.txt. No new native return.  
**Priority:** high

**S-ONE-034 | Five readings exact**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-193, 116/TWO-11, 116R/R-ONE-012. B(5)=63 via 21-color table on 133392 edges, all 32 schedules × 59049 inputs checked. Resolves 016 at five.  
**Artifacts:** REPORT.md 034, shortcodes.md, t4.txt, tabu.cpp, tabu4.log, blindgraph.py, graph4.txt, verifylabels.py, verify4.txt, ../THREE/blind/c21. No new native return.  
**Priority:** highest

**S-ONE-035 | Four-pair opening**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-193, 116/TWO-11, 116R/R-ONE-012. 11 labels for 64836 relaxed edges, B(n)≤33·2^(n−4), n≥5. Improves 005.  
**Artifacts:** REPORT.md 035, nt4.txt, nt4.log, neargraph.py, near4.txt, near3.txt, launchverify.py, launchverify.txt. No new native return.  
**Priority:** highest

**S-ONE-036 | Heuristic boundaries**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 115R/R-TWO-193, 116/TWO-11, 116R/R-ONE-012. First color rule failed, superseded by 034. Mixed fit and n=6 full graph searches ended with 73 and 28 conflicts. The latter is superseded in 076. Relaxed k=6 search on 531441 prefixes ran five million steps to 477 conflicts, best 467.  
**Artifacts:** REPORT.md 036, color.cpp, color4.log, mixed.cpp, mixed4.log, tabu5.log, graph5.txt, transitions.py, next.dat, large.cpp, nt6.log, orientedsearch.py, orientedsearch.txt, carrylinear.py. No new native return.  
**Priority:** medium

**S-ONE-037 | All-sign maximum**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016–018,021,193 and 116/TWO-3,11 via 116R/R-ONE-004,012. B≥3 gives 2^floor((m−1)/2), A=B=2 alternation wins through 13 and ordinary from 12.  
**Artifacts:** REPORT.md 037, universal.md, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-038 | Finite Padovan bridge**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016–018,021,193 and 116/TWO-3,11 via 116R/R-ONE-004,012. Third digit delays one child. Exact M_12,13,14=16,21,28 closes all lengths. Relaxation overshoots at eight.  
**Artifacts:** REPORT.md 038, maximum.cpp, maximum.txt, schedules.py, schedules.txt, cut.py, reduced.py, reduced.txt, union.py, union.txt, freesign.py, freesign.txt. No new native return.  
**Priority:** highest

**S-ONE-039 | Odd rigidity**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016–018,021,193 and 116/TWO-3,11 via 116R/R-ONE-004,012. At B≥3 only alternating relative signs maximize odd lengths.  
**Artifacts:** REPORT.md 039, universal continuation in REPORT.md, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-040 | Even equal-base patterns**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016–018,021,193 and 116/TWO-3,11 via 116R/R-ONE-004,012. Equal bases ≥3 exactly m patterns normalized. Reversal proof generalized by 041.  
**Artifacts:** REPORT.md 040, optimal.py, optimal33.txt, opt338.txt, reduced.py. No new native return.  
**Priority:** high

**S-ONE-041 | Rigid products at unequal bases**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016–018,021,193 and 116/TWO-3,11 via 116R/R-ONE-004,012. B≥3 even length m exactly m patterns normalized. All nonalternating maximizers have triple or quadruple translate structure.  
**Artifacts:** REPORT.md 041, rigidity.md, multiplicities.txt. No new native return.  
**Priority:** highest

**S-ONE-042 | Largest transcript census**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016–018,021,193 and 116/TWO-3,11 via 116R/R-ONE-004,012. C_j=(D−A)(D−B)(D−A−B)^(j−1). Even alternating count convolution, single repeat one summand, triple repeat C_k(A−1)(B−1).  
**Artifacts:** REPORT.md 042, multiplicities.py, multiplicities.txt, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-043 | Total-preserving extremizers**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-016–018,021,193 and 116/TWO-3,11 via 116R/R-ONE-004,012. Full maximum with total for B≥3,m≥3 iff (2,3) or m=4. Weighted antichain bound within full lists.  
**Artifacts:** REPORT.md 043, analytic, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-044 | Sign optimization rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-021,193 and 116/TWO-3 via 116R/R-ONE-004. Minimum maximum list has rate β with factor-C bounds and computable log₂(C)/n gap.  
**Artifacts:** REPORT.md 044, least.md. No new native return.  
**Priority:** highest

**S-ONE-045 | Mixing signs saves information**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-021,193 and 116/TWO-3 via 116R/R-ONE-004. At A=B=2, 0.226≤β<0.249. Both regular choices have strictly larger loss.  
**Artifacts:** REPORT.md 045, least.md, 046–047. No new native return.  
**Priority:** highest

**S-ONE-046 | Complete prefix certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-021,193 and 116/TWO-3 via 116R/R-ONE-004. 33276 leaves of depth ≤37 cover every normalized sign word, each has at least 2^(0.226 times length) alternatives.  
**Artifacts:** REPORT.md 046, witness.cpp, low.py, w226.txt, w226.log, replayword.py, replay226.txt. No new native return.  
**Priority:** highest

**S-ONE-047 | Six-phase upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-021,193 and 116/TWO-3 via 116R/R-ONE-004. +++--- repeated has maximum list ≤1.1880000009^n. Positive combination with coordinate repairs and integer verification.  
**Artifacts:** REPORT.md 047, cp2.dat, cp2.log, cp2.txt, envelope.cpp, checkcover.py. No new native return.  
**Priority:** highest

**S-ONE-048 | Candidate cover fault and search limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 115R/R-TWO-021,193 and 116/TWO-3 via 116R/R-ONE-004. cp1 discarded after integer repair inflated bound above 1.77. 047 solves upper. Exact n=18,20 minima 11,17. Searches ≥.227 unresolved at tested depths.  
**Artifacts:** REPORT.md 048, least.cpp, least.txt, cover.cpp, cp1.dat, cp1.txt, cp1.log, envelope_scan.sh, envelope_scan.txt, period.cpp, period.txt, barrier.cpp, lazy.cpp, low*.txt, w225.txt, w227.log, replay225.txt. No new native return.  
**Priority:** high

**S-ONE-049 | Depth limit of ambiguities**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193, 116/TWO-68–76 via 116R/R-ONE-051–059. Stern–Brocot mass μ([a/p,b/q])=(p−a+q−b)/3^k. Base independent.  
**Artifacts:** REPORT.md 049, geometry.md, 024. No new native return.  
**Priority:** high

**S-ONE-050 | Denominator recognition**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193, 116/TWO-68–76 via 116R/R-ONE-051–059. h ln μ(B_h)→−ln3/q² at reduced p/q, zero at irrationals.  
**Artifacts:** REPORT.md 050, geometry.md, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-051 | Sharp concentration reverses**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193, 116/TWO-68–76 via 116R/R-ONE-051–059. Exponent ln(3/φ)/(2ln φ), attained on eventually alternating paths only.  
**Artifacts:** REPORT.md 051, geometry.md, outbox.jsonl. No new native return.  
**Priority:** highest

**S-ONE-052 | Entropy determines exact dimension**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193, 116/TWO-68–76 via 116R/R-ONE-051–059. δ=3 ln(3)/(4∫H dν)−1/2 by the reversed denominator process.  
**Artifacts:** REPORT.md 052, geometry.md, 025. No new native return.  
**Priority:** highest

**S-ONE-053 | Certified spatial dimension**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017, 116/TWO-24,70 via 116R/R-ONE-026,053. Depth 14 logarithms give 0.829227994016≤δ≤0.829228030057.  
**Artifacts:** REPORT.md 053, dim.py, dimcheck.py, dimcheck.txt, farey.py, read_native.py, ONE_DIM_LO.return.json, ONE_DIM_HI.return.json, ONE_LN_THREE.return.json. All COMPLETED CERTIFIED_LOG_EVALUATION, control_outcome absent.  
**Priority:** highest

**S-ONE-054 | Sorted probabilities and survivor matrices**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017 via 024,049 and 116/TWO-68,91 via 116R/R-ONE-051,R-THREE-095. Sorted ambiguity and uniform rank-two survival agree in the limit, with matrices A₁,B and weights S(Wu)/(3^k S(u)). Gaussian replaces A₁ by A₂ and doubles its multiplicity.  
**Artifacts:** REPORT.md 054, bridge.md, geometry.md, tree.md. No new native return.  
**Priority:** highest

**S-ONE-055 | An overlap entropy certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-76,91,92 and 116R/R-ONE-059,R-THREE-095,112. The stationary incoming Gaussian letter has H<0.009897325003566 by 16384 ratio bins with upper masses and quadratic predictor grid. The dimension exceeds 0.82970057.  
**Artifacts:** REPORT.md 055, bridge.md, pairbase.py, overlap.py, overlap.txt, separate.py, separate.txt, farey.py, read_native.py. ONE_OVERLAP_16384.json, .submitted.json and .return.json, COMPLETED CERTIFIED_LOG_EVALUATION, control_outcome absent.  
**Priority:** highest

**S-ONE-056 | Mutual singularity in the common probability coordinate**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017, 116/TWO-91,92 via 116R/R-THREE-095,112. By 053–055 folded δ≤0.829228030057<0.82970057<d despite full support for each. Bi-Lipschitz changes preserve the gap.  
**Artifacts:** REPORT.md 056, bridge.md, dimcheck.txt, separate.txt. Native dependencies in 053 and 055.  
**Priority:** highest

**S-ONE-057 | Choosing the mesh**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 116/TWO-92,93. Floating ratio-bin survey suggests sufficient separation at 8192 and 16384. The finite certificate of 055 uses the latter.  
**Artifacts:** REPORT.md 057 within 055, overlap_probe.py, overlap_probe.txt. No new native return.  
**Priority:** low

**S-ONE-058 | Residual entropy is lattice ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Stationary Gaussian law. Ent(W_n|Y)=nH−ΣH_j=Ent(Λ_n|Y)+O(log n). Gap γ<0.005952331421546 from 055, resolved in 062.  
**Artifacts:** REPORT.md 058, lattice.md, bridge.md, 055 native dependency. No new native return.  
**Priority:** highest

**S-ONE-059 | List rates for arbitrary precision**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. For β n nats of observed real accuracy, sharp typical primitive product rate h−H_*−d min(β,χ). At β≥χ lattice rate γ as well.  
**Artifacts:** REPORT.md 059, lattice.md, 058, 062. No new native return.  
**Priority:** highest

**S-ONE-060 | Lattice entropy and visibility**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Positive integer direction certificate gives E e_n≥0.416n−O(1), Ent(Λ_n)≥0.14n−O(1). 058 yields >95.7% asymptotic information fraction, raised to one in 062.  
**Artifacts:** REPORT.md 060, direction.md, cone_cert.py, cone_cert.txt, cone_probe.py. No new native return.  
**Priority:** highest

**S-ONE-061 | An exact recovery criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. For the limiting direction Ξ, H_* = Ent(D₁|Y,Ξ). The bounds converge together iff Ξ is measurable from Y. Decided in 062.  
**Artifacts:** REPORT.md 061, direction.md, lattice.md. No new native return.  
**Priority:** highest

**S-ONE-062 | The two calculations converge together**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Stationary Gaussian H_j ↑ H and γ=0. In particular Ξ is measurable from Y. Answers 116/TWO-93 by 063–066.  
**Artifacts:** REPORT.md 062, closure.md, 058–061. No new native return.  
**Priority:** highest

**S-ONE-063 | Uniform entropy after a stopped extension**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Conditional laws have long-block normalized spatial entropy ≥d−η below the initial derivative scale. Their mean tends to d at finer scales.  
**Artifacts:** REPORT.md 063, closure.md, 059. No new native return.  
**Priority:** high

**S-ONE-064 | Positive gap forces nearby separated maps**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Three rational images distinguish primitive products at 4n bits. If γ>0 then a positive fraction of conditional pairs have displacements comparable to the mesh.  
**Artifacts:** REPORT.md 064, closure.md, 058. No new native return.  
**Priority:** high

**S-ONE-065 | Information saturation implies approximate invariance**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Selected pairs admit couplings at vanishing mean truncated cost relative to their displacement. Coarse-bin comparison uses independent shift.  
**Artifacts:** REPORT.md 065, closure.md, 059, 064. No new native return.  
**Priority:** high

**S-ONE-066 | Small displacements force a full entropy block**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Iterate a relative homography 2^l times at fixed l. Atomless inputs avoid the two roots and the orbit yields normalized entropy arbitrarily near one on selected pairs, contradicting 063.  
**Artifacts:** REPORT.md 066, closure.md, 063–065. No new native return.  
**Priority:** high

**S-ONE-067 | A measurable graph with full product support**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. The real posterior determines the limiting direction a.s., yet every real interval allows every modular prefix. No full-measure continuous version.  
**Artifacts:** REPORT.md 067, graph.md, 061–066. No new native return.  
**Priority:** highest

**S-ONE-068 | Precision drift**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Stationary e_n/n→v a.s., 0.416≤v≤0.432, by the direction cocycle and integer certificate with t=999/1000.  
**Artifacts:** REPORT.md 068, graph.md, cone_upper.py, cone_upper.txt, cone_cert.py, 060. No new native return.  
**Priority:** highest

**S-ONE-069 | Dimension of the direction law**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Exact d₂=h₂/(v ln 2) by ball ratios along moving past windows. Ent(Λ_n)/n→h₂≥0.14.  
**Artifacts:** REPORT.md 069, graph.md, 060, 068. No new native return.  
**Priority:** highest

**S-ONE-070 | Graph dimension exceeds one**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Exact D_graph=d+(1−v ln 2/χ)d₂>1.08. At matched k-bit precision conditional direction entropy exceeds 0.25 k bits asymptotically.  
**Artifacts:** REPORT.md 070, graph.md, 062–069, 055 and 026 native dependencies. No new native return.  
**Priority:** highest

**S-ONE-071 | Sharp side rate for all precision ratios**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. With floor(αk) real bits the direction encoder needs d₂ max(0,1−α v ln 2/χ) bits per requested bit at vanishing error even without access to the real bin. Exact support needs 3·2^(k−1) labels. Contrast 004 and 115R/R-TWO-193.  
**Artifacts:** REPORT.md 071, phase.md, 059, 067, 070. No new native return.  
**Priority:** highest

**S-ONE-072 | A finite joint-law algorithm**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Any rational real partition and k-bit directions have joint approximations in ℚ(√11) with TV error ≤6(1.01)^k(0.99584)^n/(1−0.99584). Cost up to 2^n words before grouping.  
**Artifacts:** REPORT.md 072, recovery.md, 055, 060, 071. No new native return.  
**Priority:** high

**S-ONE-073 | The graph arises from finite count pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. A transposed potential bounds cancellation from every primitive input. Reduced finite counts jointly converge in real and modular coordinates to the graph with original survivor tilt.  
**Artifacts:** REPORT.md 073, finite.md, cone_forward.py, cone_forward.txt, cone_probe.py, 060, 068. No new native return.  
**Priority:** highest

**S-ONE-074 | Exploratory tests of integer direction bounds**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Direct enumeration through 19 and floating potential iteration suggested local directions. Integer tests 060,068,073 replace floating estimates.  
**Artifacts:** REPORT.md 074 within 060, direction.md, lattice_probe.py, lattice_probe.txt, cone_probe.py, cone_probe.txt, cone_upper.txt, cone_forward.txt. No new native return.  
**Priority:** low

**S-ONE-075 | Effective convergence and minimum computation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 116/TWO-68–76,91–93 via 116R/R-ONE-051–059,R-THREE-095,112,191,202. Equality in 062 supplies no rate of convergence for H_j. Efficient direction decoding at the critical precision in 071 remains open. 072 supplies a finite law approximation.  
**Artifacts:** REPORT.md 075 within 062, closure.md, phase.md, recovery.md. No new native return.  
**Priority:** medium

**S-ONE-076 | Peer handoff for six and seven readings**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-193 counting, 116/TWO-11 via 116R/R-ONE-012. S-THREE-033 establishes B(6)=129, superseding the failed search in 036, and confirms B(5)=63. S-THREE-046 improves S-THREE-037 to 255≤B(7)≤259. Peer results on shared inputs.  
**Artifacts:** REPORT.md 076, ../THREE/REPORT.md S-THREE-033,037,046, ../THREE/blind/s215, ../THREE/blind/s215.check, ../THREE/blind/code259, ../THREE/blind/cert259.out. No new native return.  
**Priority:** high

**S-ONE-077 | Reconciliation and transfer checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-TWO-017,193, 116/TWO-3,11,76,91–92 via 116R/R-ONE-004,012,059 and R-THREE-095,112. All ten native payloads and return copies match. Replayed 19+9 local outputs and seven log worksheets. All 514 branch checks and both 6144-class direction maps passed.  
**Artifacts:** REPORT.md 077, reconcile.py, reconcile.txt, recheck/secondary.sh, recheck/secondary.txt, recheck/, verify_transfer.py, verify_transfer.txt. Retained keys and exact statuses under 006,021,026,053,055. All COMPLETED, control_outcome absent.  
**Priority:** high

**S-ONE-078 | Retained dimension calculation replay**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/TWO-92 and 116R/R-THREE-112. Private replay of dimension.py and the retained helper definitions gives byte-identical dimension.txt in all three cases. A whole-module comparison initially stopped because review helpers omit standalone main blocks. Imported definitions agree.  
**Artifacts:** REPORT.md 078, recheck/whole_module.sh, recheck/whole_module.err, recheck/parents.sh, recheck/parents.txt, recheck/parent/dimension.txt. SAMcalc 3.1.0, no new native task.  
**Priority:** high
