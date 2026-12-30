# DRX-000116S · What a clock can learn before its frame resets

## ONE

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


## TWO

**S-TWO-001 | Grid atoms with exact setting count**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-338–340, 116R/R-TWO-066–068. Atomic rates i/m require aligned Nyquist, m−1 settings suffice with squared inverse norm O(1/m). Quarter Nyquist is constant.  
**Artifacts:** REPORT.md S-TWO-001, CONNECTIONS.md first line.  
**Priority:** high

**S-TWO-002 | Simultaneous optimal settings**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011,013,018 and 001. Known per-projection recoding gives N−1 settings, h−1 sum settings, bounded local inverse for arbitrary common carry laws.  
**Artifacts:** REPORT.md S-TWO-002, CONNECTIONS.md second line.  
**Priority:** highest

**S-TWO-003 | Statistical cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 002 and 116/ONE-340,116R/R-TWO-068. For near-uniform laws normalized squared risk Θ(min(1,N²/M)) with fresh binary trials.  
**Artifacts:** REPORT.md S-TWO-003.  
**Priority:** high

**S-TWO-004 | U345 exact ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** 002 on 115/TWO/probe.txt lines 2–22. With normalization ranks 21 full, 17 margins, 11 aligned.  
**Artifacts:** REPORT.md S-TWO-004, build.py, operands.txt, TWO_GRID_{FULL,MARGINS,ALIGNED} in {FULL,MARGINS,ALIGNED}.submitted.json and .raw respectively. COMPLETED EXACT_RANK each, control_outcome absent each.  
**Priority:** medium

**S-TWO-005 | Sharp intermediate-span risk at high precision**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355,116R/R-FOUR-234. Odd N, fresh binary half pairs, bounded histogram. A=min sum reciprocal expected mode weights. D~A/M when (A/M)log(2N)→0. Finite lower c min(A/M,1/log(2N)).  
**Artifacts:** REPORT.md S-TWO-005, CONNECTIONS.md.  
**Priority:** highest

**S-TWO-006 | Simultaneous optimal offset**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-344,116R/R-THREE-050 and 005. At lag k every weight maximized by gcd(k,N)/(4N). Only K design columns required.  
**Artifacts:** REPORT.md S-TWO-006.  
**Priority:** highest

**S-TWO-007 | Offset averaging and isotropic prior**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 116/ONE-355. Uniform offset integration loses alias interference, superseded by 006. Isotropic information cost N replaced by 005 anisotropic cutoff. Uniform constant comparison for larger risk remains open here.  
**Artifacts:** REPORT.md S-TWO-005 derivation correction and S-TWO-006.  
**Priority:** high

**S-TWO-008 | Arithmetic split for fixed maximum lag**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-344,345,355 and 116R/R-THREE-050,015,R-FOUR-234 via 005–006. For fixed K, M/N⁶→∞, risk ~C N⁶/M on each odd residue class. K=1,2 constants 4/3,1/3. K=3 splits by 3|N.  
**Artifacts:** REPORT.md S-TWO-008.  
**Priority:** highest

**S-TWO-009 | Information solves and display correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 008, K=1, A/N⁶ approximately 0.571592 and 0.683156 at N=9,11. DFT illustrations N=9…401. Truncated --full display replaced by raw file for parsing.  
**Artifacts:** REPORT.md S-TWO-009, design.py/.txt, info.py/.txt, trace.py/.txt, TWO_INFO_{9,11}.submitted.json, .return, .full, .raw. Both COMPLETED CERTIFIED_SOLVE, control_outcome absent.  
**Priority:** high

**S-TWO-010 | Unbounded arithmetic variation**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-342,355,116R/R-THREE-016,R-FOUR-234 via 005–008. Equally budgeted, arbitrarily close relative odd bin counts can differ by Ω(K/log K) in minimax risk using divisibility versus chosen unit windings, N≥C₀K³ and M sufficiently large.  
**Artifacts:** REPORT.md S-TWO-010.  
**Priority:** highest

**S-TWO-011 | Cubed time lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-011 and 116/ONE-340,345,355. Disjoint second differences give D≥c min(1,N⁵/B₃) under expected cubed-lag budget B₃.  
**Artifacts:** REPORT.md S-TWO-011.  
**Priority:** highest

**S-TWO-012 | Four prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355 via 005–006. For K≥5N/12 and gcd(N,1155)=1 recover optimal N²/M order capped at one. Three powers at 3N/8 give log² overhead in this argument.  
**Artifacts:** REPORT.md S-TWO-012.  
**Priority:** high

**S-TWO-013 | Two bins apart**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-342,355. Odd primorial multiples N have D≥c min(1/√L,N²L²/M) at fixed fraction below half, while N+2 obeys optimal order for large L by 014.  
**Artifacts:** REPORT.md S-TWO-013–014.  
**Priority:** highest

**S-TWO-014 | Any positive fraction on coprime grids**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355 and 116R/R-FOUR-234. For K≥cN and gcd(N,Q(c))=1 the smallest odd alias tail ≤C_c N/T⁴ gives D≍_c min(1,N²/M).  
**Artifacts:** REPORT.md S-TWO-014.  
**Priority:** highest

**S-TWO-015 | Early coverage attempts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 116/ONE-355. Typical CRT coverage did not bound exceptions. Missing sinc cost corrected in 012. Deterministic exceptional count in 014 supersedes preliminary arguments.  
**Artifacts:** REPORT.md S-TWO-012 earlier attempt, S-TWO-014 and outbox.jsonl.  
**Priority:** medium

**S-TWO-016 | One-tick jump and four absent primes**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-342,355,116R/R-THREE-016,R-FOUR-234 via 006,011,014. For fixed positive lag fraction and four fixed absent odd primes, D≍min(1,N⁴/M) when N=nq, n>1, q prime>K, and ≍min(1,N²/M) otherwise. Includes a finite rational survivor lemma, nonzero-error count and bounded-sinc divisor construction superseding a bounded-divisor restriction.  
**Artifacts:** REPORT.md S-TWO-016.  
**Priority:** highest

**S-TWO-017 | The repeated population and risk plateau**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-338,342,355 via 005,016. N=nq fixed odd n≥3, q growing prime, cN≤K<q. Periodic means equivalent to q⁻² attenuated n-bin experiment. D→(n−1)/(4n) for N²≪M≪q⁴, D~A(n,floor(n/2))q⁴/M above q⁴. For n=3 constant 864/49.  
**Artifacts:** REPORT.md S-TWO-017.  
**Priority:** highest

**S-TWO-018 | Negative lag sign**  
**Status:** Unconditional  
**Summary & key equation(s):** 017. Unsigned ratio fails at (3,5,2,0), corrected h/k passes six exact suites on N=15,21,33,35,77,117.  
**Artifacts:** REPORT.md S-TWO-018, folding.py, folding.txt, design.py.  
**Priority:** high

**S-TWO-019 | Exact criterion for ordinary trial cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355,116R/R-FOUR-234. For odd N→∞, cN≤K≤(1/2−δ)N and M/N²→∞, D=O(N²/M) iff fourth smallest absent odd prime bounded and eventually no N=nq with n>1 and prime q>K. Critical three-prime lower bound uses disjoint lag selection across scales. The short-alias correction uses p^ceil(log_p T) dividing 2l+1, yielding sinc O(1/T). The sharp divergence rate when the fourth prime grows remains open.  
**Artifacts:** REPORT.md S-TWO-019.  
**Priority:** highest

**S-TWO-020 | Three primes for atoms**  
**Status:** Unconditional  
**Summary & key equation(s):** 001 and 016–019 on odd atomic alphabets. Third absent prime replaces fourth. The same prime-cofactor exception applies.  
**Artifacts:** REPORT.md S-TWO-020.  
**Priority:** highest

**S-TWO-021 | Four carry grids**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011,018 and 116/ONE-338,355. h,G,G,h fixed rate maps automatically have three absent primes each. At K≥cN, prime cofactor above K costs N⁴/M, otherwise N²/M, capped at one.  
**Artifacts:** REPORT.md S-TWO-021.  
**Priority:** highest

**S-TWO-022 | Infinite family of sharp transitions**  
**Status:** Unconditional  
**Summary & key equation(s):** 021. h=5q and G<7q for infinitely many prime q. Moving from q−1 to q removes the large trial cost.  
**Artifacts:** REPORT.md S-TWO-022.  
**Priority:** highest

**S-TWO-023 | A switchable label order**  
**Status:** Unconditional  
**Summary & key equation(s):** 021–022, 116/ONE-338. At fixed lag fraction reorder i+nl to qi+l. Ordinary cost restored at N−1 probability settings with hidden randomized offsets.  
**Artifacts:** REPORT.md S-TWO-023, peer THREE note at 252 seconds.  
**Priority:** highest

**S-TWO-024 | A 169-fold contrast jump**  
**Status:** Unconditional  
**Summary & key equation(s):** 021–023 on (8,1). Grid contrast maxima 4/845,4/5,634/845 for short, threshold and transposed designs.  
**Artifacts:** REPORT.md S-TWO-024, transition.py/.txt, verify_step.py/.txt, TWO_STEP_{SHORT,AT,TRANSPOSE}.submitted.json and .raw, all COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent each.  
**Priority:** high

**S-TWO-025 | One duration calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-302,303,306,116R/R-TWO-054,055,058. s≥3,K≥3 continuous unknown, exact durations. Reciprocal references and local survival squares recover f using one fixed Hölder calibration.  
**Artifacts:** REPORT.md S-TWO-025.  
**Priority:** highest

**S-TWO-026 | Derivative-sensitive coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-276,277,281,307 via 025. After subtraction and 2K²n² scaling, exponent 2s with folded f(g′)² and explicit A_s,B_s.  
**Artifacts:** REPORT.md S-TWO-026.  
**Priority:** highest

**S-TWO-027 | Dense derivative jumps**  
**Status:** Unconditional  
**Summary & key equation(s):** 025–026. One Lipschitz reciprocal calibration gives f at dense irrational representatives by one-sided grid differences.  
**Artifacts:** REPORT.md S-TWO-027.  
**Priority:** high

**S-TWO-028 | Smooth one-setting inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-302,303,306 via 025–026. Distinct branch scales times a flat common profile. Subtract 2K−1 lower integrals successively, recover Vandermonde moments by prime-grid differences. Polynomial variant C^(2K−1).  
**Artifacts:** REPORT.md S-TWO-028.  
**Priority:** highest

**S-TWO-029 | Signed departure moment**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-276–281 and 026. For a positive-side coprime mixture E[(Y−Z)^(2l)(Y+Z−2X)]>0 at every l≥1. Reflecting reverses the sign, divisor contact cancels.  
**Artifacts:** REPORT.md S-TWO-029.  
**Priority:** highest

**S-TWO-030 | Odd K analytic cosine pair**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-302–306 via 025–029. One reciprocal cosine-log setting separates all continuous densities at odd K, recovering real and imaginary profiles at successive orders. Even K half-turn shift defeats that pair. Section 028 still applies.  
**Artifacts:** REPORT.md S-TWO-030.  
**Priority:** highest

**S-TWO-031 | Triangle mixtures and strip integration**  
**Status:** Unconditional  
**Summary & key equation(s):** 026,028–030. For s=3 first limiting moment pairs (61/81,14/135) and (29/27,0). Direct q=3 strip integration through lengths 30000 at s=3,4,7.  
**Artifacts:** REPORT.md S-TWO-031, contact.py/.txt, verify_contact.py/.txt, TWO_CONTACT_{SAME,OPPOSITE}.submitted.json and .raw, both COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent each.  
**Priority:** high

**S-TWO-032 | Two nonuniform references are minimal**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306,116R/R-TWO-058 and 028. With one nonuniform g, T through 1/K, L(Tg−T⁻¹g,g)=0 or T² fixes g. Thus one setting requires at least two nonuniform continuous references, and two suffice.  
**Artifacts:** REPORT.md S-TWO-032.  
**Priority:** highest

**S-TWO-033 | Polynomial finite reconstruction with one calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** 026–027 plus 116/ONE-304,305 and 116R/R-TWO-056,057. Bounded Lipschitz class. B-adic tags H=(2K+1)^t, P≍H³, b=2s, Q≍P^(3b+5). Uniform O(1/H) accuracy with O(Q^b) ticks and polynomial independent paths.  
**Artifacts:** REPORT.md S-TWO-033.  
**Priority:** highest

**S-TWO-034 | Two preparations of a single reference are optimal**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306 and 028,032,035. s≥2, K≥3. Use g₁=e^(dψ), g₂=(1+dψ)g₁. Alternating even powers recover all 2K moments. A piecewise polynomial option also works.  
**Artifacts:** REPORT.md S-TWO-034.  
**Priority:** highest

**S-TWO-035 | Averaged inversion at two clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-278,302,304,116R/R-THREE-019,R-TWO-054,056. At r=2 divisor series is not uniformly bounded, but prime-class mean tail O(1/Q)+o(1) suffices.  
**Artifacts:** REPORT.md S-TWO-035.  
**Priority:** highest

**S-TWO-036 | Binary folded endpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-271,277,278,281 and 026,028,035. K=2 individual reflection loses direction. Two preparations recover any continuous folded law. One reciprocal pair suffices for s≥3. One linear reference suffices for C¹ folded laws via derivative differences. Open for one continuous reference, s=2 and arbitrary continuous folded law.  
**Artifacts:** REPORT.md S-TWO-036.  
**Priority:** high

**S-TWO-037 | One regulated reference**  
**Status:** Unconditional  
**Summary & key equation(s):** 032–036. A bounded-variation density with jumps on distinct dense irrational orbits recovers continuous f with one setting at K≥3, or the folded law at K=2. Finite polynomial recovery for bounded Lipschitz f at K≥3 uses P≍H⁴ at s=2, H³ otherwise.  
**Artifacts:** REPORT.md S-TWO-037.  
**Priority:** highest

**S-TWO-038 | Retuned single reference**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306,116R/R-TWO-058. A smooth reference varying with H attains O(1/H) error on bounded Lipschitz classes with slope O(H). One leading-profile null section gives matching order.  
**Artifacts:** REPORT.md S-TWO-038.  
**Priority:** high

**S-TWO-039 | Finite piecewise polynomials**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306 and 035. One continuous piecewise exponential reference identifies arbitrary finite piecewise polynomial densities by leading profiles. Symmetric class means restore midpoint convention at rational jumps.  
**Artifacts:** REPORT.md S-TWO-039.  
**Priority:** high

**S-TWO-040 | Sharp conditioning by gcd**  
**Status:** Unconditional  
**Summary & key equation(s):** 039. Fixed K, equal N-bin histograms, d=gcd(N,K). Essential sup inverse gain Θ_K(N^(2d)) for d<K and Θ_K(N^(2K−1)) when d=K. Lower via jet matching and staggered quadrature.  
**Artifacts:** REPORT.md S-TWO-040.  
**Priority:** highest

**S-TWO-041 | Analytic and minimal bandwidth alternatives**  
**Status:** Unconditional  
**Summary & key equation(s):** 039–040. One analytic exponential-cosine reference works on piecewise polynomials, both parities of K. Degree K is optimal for arbitrary aligned histograms. Explicit positive trigonometric reference has uniformly nonsingular jets.  
**Artifacts:** REPORT.md S-TWO-041.  
**Priority:** high

**S-TWO-042 | Composite integer obstruction after hidden reset**  
**Status:** Unconditional  
**Summary & key equation(s):** S-FOUR-035,039,042 and 001. Binary digit box N=15q, q prime and K=q−1. Two feasible bit strings have ordinary squared Fourier responses within O(q^(−3/2)). Adaptive two-tick blocks need Ω(N³) for exact recovery. Signed CRT contrast, bounded cumulative rounding and Fourier cancellation. Superseded in exponent by 044.  
**Artifacts:** REPORT.md S-TWO-042.  
**Priority:** highest

**S-TWO-043 | Non-prime-power cofactors**  
**Status:** Unconditional  
**Summary & key equation(s):** 042 with n=uvt, u,v distinct odd primes. The CRT contrasts are supported on multiples of t and have disjoint spectra. This yields Ω_n(N³) for every such fixed n, strengthened by 044. Complementary to S-FOUR-043 prime powers.  
**Artifacts:** REPORT.md S-TWO-043 and ../FOUR/REPORT.md S-FOUR-043 for the complementary result.  
**Priority:** highest

**S-TWO-044 | Exact binary price for every cofactor**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes 042–043 with Θ_n(N⁴ log(1/δ)) at every odd n with two distinct prime divisors, N=nq, q growing prime and K=q−1. Extends S-FOUR-045 by CRT cancellation and dilation. S-FOUR-043–044 give prime-power alternative and general upper.  
**Artifacts:** REPORT.md S-TWO-044, ../FOUR/REPORT.md S-FOUR-038,043–045.  
**Priority:** highest

**S-TWO-045 | Signed transition checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 044. Constant indicator has wrong poles. Alternating-threshold correction gives periodic residual l¹=2(u−1) in 21 finite cases.  
**Artifacts:** REPORT.md S-TWO-045, seams.py, seams.txt.  
**Priority:** high

**S-TWO-046 | Exact sparse defect polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** 044–045. Telescoping the centered CRT correction gives two progressions of u−2 unit terms plus two middle terms, exactly 2(u−1) exceptions for large q. Parity-based impossibility attempt fails due to factor two.  
**Artifacts:** REPORT.md S-TWO-046, seams.py, seams.txt, outbox.jsonl.  
**Priority:** highest

**S-TWO-047 | Native sparse defect verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 046. All 255 and 385 integer lag differences agree with the predicted periodic-plus-defect structure. Large-return pointer parser corrected.  
**Artifacts:** REPORT.md S-TWO-047, seam_native.py, seam_check.py/.txt, TWO_SEAM_3_5_17 and TWO_SEAM_5_7_11 .submitted.json, .raw, .output. Both COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent.  
**Priority:** high

**S-TWO-048 | Short candidate list for fixed digit range**  
**Status:** Unconditional  
**Summary & key equation(s):** S-FOUR-043–044 and 044. Symmetric difference operator truncation gives exact n-periodic even candidate differences, c₀=2D₀, and O_(n,m)(N⁴ log(1/δ)) upper for fixed m.  
**Artifacts:** REPORT.md S-TWO-048.  
**Priority:** highest

**S-TWO-049 | Four levels suffice at every cofactor**  
**Status:** Unconditional  
**Summary & key equation(s):** 044,048 and S-FOUR-056. Construction for each prime p with c₀=−2 and only c_(±(p−1)/2)=1. Dilation yields Ω_n(min(N⁴m⁴,N⁸m²) log(1/δ)) for m≥3, matching S-FOUR-056.  
**Artifacts:** REPORT.md S-TWO-049 and ../FOUR/REPORT.md S-FOUR-056.  
**Priority:** highest

**S-TWO-050 | Prime transition checks and earlier thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** 049. All 24 prime pairs give periodic residual l¹=4 or 8. Earlier sufficient m≥(p+3)/2 superseded by 049.  
**Artifacts:** REPORT.md S-TWO-050 and prime_seam.py/.txt.  
**Priority:** high

**S-TWO-051 | Three-level cubic lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 042,048 and S-FOUR-055. At K=q−1 and fixed odd n>1, m=2, a doubled baseline and δ_a=−B_a give Ω_n(N³ log(1/δ)). Sharp at primes, strengthened at composites in 055.  
**Artifacts:** REPORT.md S-TWO-051 and S-TWO-042 rounding lemma.  
**Priority:** high

**S-TWO-052 | Three-level prime rigidity**  
**Status:** Unconditional  
**Summary & key equation(s):** 016,023,048,051 and S-FOUR-039,055. A finite recurrence forces alternating amplitude two on long intervals. The proposed sparse defect would have algebraic norm 2^(p−1)/p for an algebraic integer. Thus the squared ℓ² defect is Ω_p(N), giving Θ_p(N³ log(1/δ)) at n=p.  
**Artifacts:** REPORT.md S-TWO-052, especially the primitive-root argument.  
**Priority:** highest

**S-TWO-053 | Two-period construction**  
**Status:** Unconditional  
**Summary & key equation(s):** 044,048,052. For n=p^a, M=n/p≥7, m=2 use period p(M−4) with mass M per active residue. Separate origin and midpoint divisibility gives a bounded ordinary gap. Simplified and extended in 054.  
**Artifacts:** REPORT.md S-TWO-053, square_repair.py/.txt and power_repair.py/.txt.  
**Priority:** high

**S-TWO-054 | Short construction at 25 and above**  
**Status:** Unconditional  
**Summary & key equation(s):** 053. F=(Y+Y^(p−1))(1−Y^p)(1−Y^(n−2p)), mass ℓ+2=M, works for M=n/p odd ≥5. M=3 has doubled forced coefficients, resolved in 055.  
**Artifacts:** REPORT.md S-TWO-054, simple_repair.py/.txt.  
**Priority:** highest

**S-TWO-055 | Complete alphabet classification**  
**Status:** Unconditional  
**Summary & key equation(s):** 044,048–054 and S-FOUR-043,044,056. At n=9 use Y(1−Y)(1−Y^6) and three corrections. For m=2 the exact cost is Θ_n(N³ log(1/δ)) for primes and Θ_n(N⁴ log(1/δ)) for composites. Joint table includes binary and growing m. For an assignment changed once at manufacture see the comparison to FOUR/REPORT.md §§062,069–071 in the opening. The §§067–068 claim there was corrected.  
**Artifacts:** REPORT.md S-TWO-055, nine_repair.py/.txt.  
**Priority:** highest

**S-TWO-056 | Least nonzero periodic departure**  
**Status:** Unconditional  
**Summary & key equation(s):** 046,048,055. At nine the doubled defect is X+X^(−1)−X^d−X^(d+1). Evenness and zero total force ℓ¹≥4. Sharp for composite n divisible by three, m≥2, and for m=1 when a second prime divides n.  
**Artifacts:** REPORT.md S-TWO-056, power_check.txt.  
**Priority:** highest

**S-TWO-057 | Ternary control record and remaining extremal question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 053–056. Exact finite checks at 76 inputs across the three constructions. Origin sign and missing p-root zero failures corrected by 053. Sharpness of four at m=2 for composite n coprime to three is resolved on twelve divisibility families by 058 and open here outside them.  
**Artifacts:** REPORT.md S-TWO-057. square_seam_wrong, square_seam, square_repair, power_repair, simple_repair, nine_repair, small_exact, listF, nine (each .py and .txt), small.py missing sympy. power_native.py and power_check.py/.txt. TWO_SEAM_3_3_17 and TWO_SEAM_5_5_19 (.submitted.json, .raw, .output), both COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent.  
**Priority:** high

**S-TWO-058 | Propagating four defects**  
**Status:** Unconditional  
**Summary & key equation(s):** 052,056–057. A computer-assisted construction at 104 seed classes with repeat length T=2nL allows Q→Q+4L. For fixed m≥2 four is sharp on all multiples of 25,35,49,55,65,77,91,121,143,169,289,361. Cases outside 056 and this list remain open here.  
**Artifacts:** REPORT.md S-TWO-058. min4, min4cyc, widecert, min4cert, morecert, flexcert, check_insert (each .py and .txt). Fifteen failed fixed-r seeds superseded by flexcert. 121 at L=9 superseded by L=5.  
**Priority:** high

**S-TWO-059 | Native and local replay reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** 004,009,018,024,031,045–047,050,053–058. All 14 native returns COMPLETED, control_outcome absent for each, submitted payloads match, all record pointers verified. 48/48 deterministic outputs matched. Temporary output omission before flexcert.py repaired in the harness.  
**Artifacts:** REPORT.md Reproduction map and S-TWO-059. audit_returns.py, native_ledger.tsv, reconcile.py, reconcile_first.txt, reconcile.txt, reconcile_final.txt, check_record.py, check_record.txt.  
**Priority:** high


## THREE

**S-THREE-001 | First visible path**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. N-bin half-click with shared uniform shift, every adaptive triangle path agrees below N. At N difference is 2^(2−N)(ρ/2)^N times sign parity times real response product.  
**Artifacts:** REPORT.md §S-THREE-001, CONNECTIONS.md, outbox.jsonl.  
**Priority:** high

**S-THREE-002 | Span and parity**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. Integer span one and sign parity attain optimal TV 2(ρ/2)^N M. Even N centered M=[L(1+2c²)]^N. Use the alias comparison corrected in 053.  
**Artifacts:** REPORT.md §S-THREE-002, CONNECTIONS.md, outbox.jsonl.  
**Priority:** high

**S-THREE-003 | Failed averaging**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. Missing imaginary term −4imcd² invalidates pair smoothing. Odd common centering superseded by S-THREE-004.  
**Artifacts:** REPORT.md §S-THREE-003, CONNECTIONS.md, outbox.jsonl.  
**Priority:** medium

**S-THREE-004 | Sharp odd optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. One relative rotation and common local y with (N−1)arg z(y)+atan(y/c)=b attain M. Distinct stationary coordinates violate angle budget.  
**Artifacts:** REPORT.md §S-THREE-004, CONNECTIONS.md, outbox.jsonl.  
**Priority:** highest

**S-THREE-005 | Centered parity information**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. N=3, ρ=1 centered parity has mean ±1/108 and equal-prior information D((109,107)/216 || (1,1)/2).  
**Artifacts:** REPORT.md §S-THREE-005, CONNECTIONS.md, outbox.jsonl. THREE_PAR3 par3.submitted.json par3.out COMPLETED CERTIFIED_RELATIVE_ENTROPY, control_outcome absent.  
**Priority:** medium

**S-THREE-006 | Beyond first visibility**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. For m≥N optimal TV lies between exp(−CH) and C exp(−cH), H=N log(1+N/(mρ²)). Ellipse upper and product estimator lower.  
**Artifacts:** REPORT.md §S-THREE-006, CONNECTIONS.md, outbox.jsonl.  
**Priority:** high

**S-THREE-007 | Exact transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. mρ²/N²→τ>0 finite. Optimal TV tends to opposite wrapped-normal TV of variance π⁴/(16τ). Two stages attain.  
**Artifacts:** REPORT.md §S-THREE-007, CONNECTIONS.md, outbox.jsonl.  
**Priority:** highest

**S-THREE-008 | Strict feedback gap**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. ρ→r. Fixed design has exact variational limit maxν average F(τ f*ν), strictly below adaptive limit for every finite positive τ.  
**Artifacts:** REPORT.md §S-THREE-008, CONNECTIONS.md, outbox.jsonl.  
**Priority:** highest

**S-THREE-009 | Weak signal design change**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339 × 116R/R-TWO-066–067. r=0. A single axis maximizes fixed TV at τa²≤1/8, orthogonal balance beats it for sufficiently large τ.  
**Artifacts:** REPORT.md §S-THREE-009, CONNECTIONS.md, outbox.jsonl.  
**Priority:** high

**S-THREE-010 | Orbit equivalence**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Rotated clock laws equal exactly when all zero-sum products through the block length agree. Worst real length N.  
**Artifacts:** REPORT.md §S-THREE-010, CONNECTIONS.md, outbox.jsonl.  
**Priority:** highest

**S-THREE-011 | Exact rational table**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Rational worst lengths 2–6 by divisors of N. Six iff 6 divides N or N even with two distinct odd prime factors. Sharp positive witnesses.  
**Artifacts:** REPORT.md §S-THREE-011, CONNECTIONS.md, outbox.jsonl.  
**Priority:** highest

**S-THREE-012 | Short Galois derivation**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. One internal product family per supported order beyond pairs suffices. Dominant exponent forces shift ratios.  
**Artifacts:** REPORT.md §S-THREE-012, CONNECTIONS.md, outbox.jsonl.  
**Priority:** high

**S-THREE-013 | Count recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Known total D. At table length s, O(N) randomized moment settings and O(N D^(2s) log(N/η)) independent blocks suffice for recovery up to shift.  
**Artifacts:** REPORT.md §S-THREE-013, CONNECTIONS.md, outbox.jsonl.  
**Priority:** high

**S-THREE-014 | Count lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Fixed N, D large multiples of N, length s. Ω_N(D^(2s)) blocks for error ≤1/3 even with feedback.  
**Artifacts:** REPORT.md §S-THREE-014, CONNECTIONS.md, outbox.jsonl.  
**Priority:** high

**S-THREE-015 | Positive six-bin witness**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Total 90. All anchored tensors match through five and all 7776 entries differ at six. Centered parity TV 117649/1992903750.  
**Artifacts:** REPORT.md §S-THREE-015, CONNECTIONS.md, outbox.jsonl. witness.py witness.out THREE_PAR6 par6.submitted.json par6.out COMPLETED CERTIFIED_RELATIVE_ENTROPY, control_outcome absent.  
**Priority:** medium

**S-THREE-016 | Prescribed total**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. At fixed D, precise upper table by prime powers. E.g. coprime N,D need at most four.  
**Artifacts:** REPORT.md §S-THREE-016, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-017 | Prescribed sharpness**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. All S-THREE-016 lengths attained at fixed N for sufficiently large D. Omit highest powers to prevent phase leakage in six-term witnesses.  
**Artifacts:** REPORT.md §S-THREE-017, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-018 | Every residue**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Θ_N(D^(2s(D))) independent blocks at S-THREE-016 length for exact orbit recovery with error ≤1/3, fixed N. Uniform onset resolved by 023–024.  
**Artifacts:** REPORT.md §S-THREE-018, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-019 | Exact six-bin onset**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. D=18 first needs six, D=9 first needs four. All totals classified with direct enumeration through 24.  
**Artifacts:** REPORT.md §S-THREE-019, CONNECTIONS.md, outbox.jsonl. six_check.py, six_check.out  
**Priority:** highest

**S-THREE-020 | Uniform sufficient onset**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Prescribed-length examples positive at D≥12N by grouped CRT. Superseded by S-THREE-023–024.  
**Artifacts:** REPORT.md §S-THREE-020, CONNECTIONS.md, outbox.jsonl.   
**Priority:** medium

**S-THREE-021 | Short-degree budget**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. S-THREE-013 O(N) settings remain sufficient at shortened s(D), via compressed Galois tests and primary gluing.  
**Artifacts:** REPORT.md §S-THREE-021, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-022 | Two-prime onset**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. N=2pq, distinct odd primes, D coprime N. Need four iff D=pq+2(qr+ps), r,s≥1 and max≥2. Strengthened universal lower in S-THREE-023.  
**Artifacts:** REPORT.md §S-THREE-022, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-023 | Sharp universal count onset**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. D≥3N suffices for nonnegative counts and S-THREE-016 is sharp. No smaller universal factor: N=2M, M four odd primes, D=2(3M−ΣM/p).  
**Artifacts:** REPORT.md §S-THREE-023, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-024 | Sharp positive onset**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Strict positivity translates total D to D−N exactly. Optimal universal coefficient four.  
**Artifacts:** REPORT.md §S-THREE-024, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-025 | Four-prime exact six test**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. N=2M with four distinct odd primes, D even coprime M. Need six iff L≥max(0,2−t) by CRT residue occupancy. S-THREE-023 gap requires exactly five.  
**Artifacts:** REPORT.md §S-THREE-025, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-026 | Sharp logarithmic loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. m≥N, mρ²/N²→0. −log D_m=I+O(log(2+I)), I= sup [Nt−(m/2)log(1+r²sinh²t)]. Cubic phase issue resolved by pilot and tilted inverse.  
**Artifacts:** REPORT.md §S-THREE-026, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-027 | Feedback gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Moderate regime fixed TV ∼4 exp(−I)/(π√(πI(1−r²))). Adaptive ∼4 exp(−I)/π if t² log H→0. Extended S-THREE-028.  
**Artifacts:** REPORT.md §S-THREE-027, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-028 | Accumulated setting loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Moderate adaptive TV ∼(4/π) exp(−I) H^(−λ), H=mr², λ=c/(2g). Fair-sign telescoping update matches curvature bound.  
**Artifacts:** REPORT.md §S-THREE-028, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-029 | Near-minimal blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. For m r²=O(N), m>N both TVs have exp(−I) times powers of 1+min(N,m−N), exponents −λ adaptive, −1/2 fixed.  
**Artifacts:** REPORT.md §S-THREE-029, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-030 | Independent reset curve**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Moderate regime, B fresh blocks, adaptive TV tends to 2Φ(√u)−1 for Bv→u, v=2 exp(−2I) H^(−λ₂). Squared tilt changes the learning exponent.  
**Artifacts:** REPORT.md §S-THREE-030, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-031 | Fixed schedules and resets**  
**Status:** Unconditional  
**Summary & key equation(s):** Observation, 115R/R-THREE-026 × 116/ONE-338–339,342 × 116R/R-TWO-066–067,R-THREE-016. Same curve with v_fix=2 exp(−2I)/√(2πI(1−r²)). Schedule chosen before each block may depend on past blocks.  
**Artifacts:** REPORT.md §S-THREE-031, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-032 | Clock versus anonymous memory**  
**Status:** Unconditional  
**Summary & key equation(s):** Observer costs, 115R/R-FOUR-094,108,R-TWO-033 and 116/ONE-338, 116R/R-TWO-066. Nested L-level crossover at X=d log N−d log log N adaptive, or another half log log N lower for fixed schedules. d=1/(2^L−1). Named interleaved crossover also derived.  
**Artifacts:** REPORT.md §S-THREE-032, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-033 | Exact six-step blind code**  
**Status:** Unconditional  
**Summary & key equation(s):** Blind sensor coding, 115R/R-TWO-193,116/TWO-3,11,116R/R-ONE-012, S-ONE-004,015,034. Exactly 129 messages even schedule-blind at n=6; n=5 exact 63 independently checked. Inversion-equivariant coloring plus final sum trit.  
**Artifacts:** REPORT.md §S-THREE-033, CONNECTIONS.md, outbox.jsonl. blind/gen.py, color.cpp, tabu.cpp, s115.log, s215.log, c21, s215, validate.py, c21check, s215.check under blind/.  
**Priority:** highest

**S-THREE-034 | Uniform sparse mask**  
**Status:** Unconditional  
**Summary & key equation(s):** Atom clock, 115R/R-ONE-011,018,116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,048–049. Every fixed linear lag fraction gives bounded harmonic aliases on a mask stably sampling degree-d complex polynomials, N=2d+1. Jensen limit.  
**Artifacts:** REPORT.md §S-THREE-034, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-035 | Sparse triple list**  
**Status:** Unconditional  
**Summary & key equation(s):** Atom clock, 115R/R-ONE-011,018,116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,048–049. At most N−1 scalar settings, each with a fixed lag tuple. Log amplitude and phase inversion bounded by doubling-chain contraction √(3/8).  
**Artifacts:** REPORT.md §S-THREE-035, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-036 | Minimal mixed triple settings**  
**Status:** Unconditional  
**Summary & key equation(s):** Atom clock, 115R/R-ONE-011,018,116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,048–049. Exactly d single-bit probabilities at uniform optimal scaled continuous risk Θ(min(1,N²/M)). Internal signed randomized mixtures, lag K≥cN, N sufficiently large.  
**Artifacts:** REPORT.md §S-THREE-036, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-037 | Quarter-turn code**  
**Status:** Unconditional  
**Summary & key equation(s):** Schedule-blind coding, 116/TWO-3,11 and 116R/R-ONE-012 with 115R/R-TWO-193. 255≤B(7)≤261 via 87 prefix colors. Directly checked 50,511,420 edges and 128 schedules. Superseded by 046, with search boundaries in 047.  
**Artifacts:** REPORT.md §S-THREE-037, CONNECTIONS.md, outbox.jsonl. blind/q87, q87.check, validate7.py, build.py, transition.txt, fast.cpp, f321.log, f87.cpp, q87.log, all in blind/.  
**Priority:** high

**S-THREE-038 | Unknown total**  
**Status:** Unconditional  
**Summary & key equation(s):** Rational histogram, 115R/R-THREE-026 and 116/ONE-338–339, 116R/R-TWO-066–067. At unrestricted rational degree s≥4, denominator bound D gives Θ_N(D^(2s)) blocks for fixed N by norm of (de)^k |A−B|² after pair agreement.  
**Artifacts:** REPORT.md §S-THREE-038, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-039 | Low order unknown totals**  
**Status:** Unconditional  
**Summary & key equation(s):** Rational histogram, 115R/R-THREE-026 and 116/ONE-338–339, 116R/R-TWO-066–067. Sharp Θ(D⁶) blocks for N=2 or 3. See 048–052 for N=5 and 058 for other s=3 cases.  
**Artifacts:** REPORT.md §S-THREE-039, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-040 | Linear response by pooling**  
**Status:** Unconditional  
**Summary & key equation(s):** Programmable carry labels, 115R/R-ONE-011,018 and 116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,058. Same retention program on two ticks, t=1/2 and t=1 signed mixture cancels quadratic, d Bernoulli settings, gain ≍min(1,(Kj/N)²).  
**Artifacts:** REPORT.md §S-THREE-040, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-041 | Uniform lag risk**  
**Status:** Unconditional  
**Summary & key equation(s):** Programmable carry labels, 115R/R-ONE-011,018 and 116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,058. Equal programs. Scaled risk ≍N^−1 Σ min(1,(N²/M)max(1,(N/(Kj))⁴)). Uniform ordinary-rate threshold K≳N^(3/4).  
**Artifacts:** REPORT.md §S-THREE-041, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-042 | Exact recovery budget**  
**Status:** Unconditional  
**Summary & key equation(s):** Programmable carry labels, 115R/R-ONE-011,018 and 116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,058. Integer digits 0..m: Θ(m²N²[log(N/δ)+(N/K)⁴ log(1/δ)]) equal-routing blocks.  
**Artifacts:** REPORT.md §S-THREE-042, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-043 | Two routing decisions**  
**Status:** Unconditional  
**Summary & key equation(s):** Programmable carry labels, 115R/R-ONE-011,018 and 116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,058. Different programs: replace powers four in S-THREE-041–042 by two. Threshold √N.  
**Artifacts:** REPORT.md §S-THREE-043, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-044 | Lag-one solve and lag-three control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Programmable carry labels, 115R/R-ONE-011,018 and 116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,058. N=9, p=(1,3,2,0)/32. THREE_ROUTE1 COMPLETED CERTIFIED_SOLVE, control_outcome absent. THREE_ROUTE3 COMPLETED INVERTIBILITY_UNRESOLVED control_outcome COMPLETED_AS_DECLARED, invisible site 3.  
**Artifacts:** REPORT.md §S-THREE-044, CONNECTIONS.md, outbox.jsonl. thinning.py, thinning.out, THREE_ROUTE1.submitted.json, THREE_ROUTE1.out, THREE_ROUTE3.submitted.json, THREE_ROUTE3.out, check_thinning.py, check_thinning.out.  
**Priority:** high

**S-THREE-045 | Fixed block extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Programmable carry labels, 115R/R-ONE-011,018 and 116/ONE-338,116R/R-TWO-066,S-FOUR-014,035,058. For every fixed b≥2 equal and separate routing rates persist for large N. Product cancellation and pathwise subgroup partition handle low and high lags.  
**Artifacts:** REPORT.md §S-THREE-045, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-046 | Three-fold coloring with one spare**  
**Status:** Unconditional  
**Summary & key equation(s):** Blind sensors, 115R/R-TWO-193, 116/TWO-3,11, 116R/R-ONE-012, S-THREE-033,037. 255 ≤ B(7) ≤ 259 by three palettes of 86 and one shared exceptional label. Supersedes 261 in 037. Direct finite verification for all 531441 prefixes and 128 schedules.  
**Artifacts:** REPORT.md §S-THREE-046, CONNECTIONS.md, outbox.jsonl. blind/{snap863,snap864,fold2.log,extra.cpp,ex,ex.log,pack.py,code259,cert.cpp,cert259.out}.  
**Priority:** highest

**S-THREE-047 | Search boundaries and interim 260**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Blind sensors, 115R/R-TWO-193, 116/TWO-3,11, 116R/R-ONE-012, S-THREE-033,037,046. Intermediate two-spare repair validated on 50511420 edges, superseded by 046. Four residual edges per snapshot, no direct single-spare merge, no spare-free terminal cell locally, code258.failed invalid. B(7) exact value open. Graph peeling, partial, orbit and tabu residuals in report.  
**Artifacts:** REPORT.md §S-THREE-047, CONNECTIONS.md, outbox.jsonl. blind/{an.py,an.out,core.log,kempe.out,log43,s*.log,t378.log,o*.log,f*.log,g*.log,p*.log,q*.log,trial*.log,fold.cpp,fold2.cpp,surgery*.out,terminal.py,terminal.out,code258.failed}.  
**Priority:** high

**S-THREE-048 | Geometric mean criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Rotating clock, 115R/R-THREE-026, 116/ONE-338–342, 116R/R-TWO-066–067,R-THREE-016, S-THREE-010–014,038–039. At odd s=3 unknown total, character-forcing internal triples with scaled amplitude product ≥cG² per layer give Θ_(N,c)(D⁶) worst-case cost. Phase wedge norm and alignment.  
**Artifacts:** REPORT.md §S-THREE-048, CONNECTIONS.md, outbox.jsonl.   
**Priority:** high

**S-THREE-049 | Five-bin gap**  
**Status:** Unconditional  
**Summary & key equation(s):** Rotating clock, 115R/R-THREE-026, 116/ONE-338–342, 116R/R-TWO-066–067,R-THREE-016, S-THREE-010–014,038–039. For N=5, order-three separation Θ(D^(−10/3)). A forced zero determinant of squared spectra when the smaller mode is tiny gives the sharp lower gap. Resolves N=5 in 039.  
**Artifacts:** REPORT.md §S-THREE-049, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-050 | Pell construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Rotating clock, 115R/R-THREE-026, 116/ONE-338–342, 116R/R-TWO-066–067,R-THREE-016, S-THREE-010–014,038–039. Norm-25 totals and a power of φ give a matching pair. Reversing the larger mode preserves the large triple sign. Lower example lifts to multiples of five.  
**Artifacts:** REPORT.md §S-THREE-050, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-051 | Trace witness**  
**Status:** Unconditional  
**Summary & key equation(s):** Rotating clock, 115R/R-THREE-026, 116/ONE-338–342, 116R/R-TWO-066–067,R-THREE-016, S-THREE-010–014,038–039. d=360,e=805. Centered three-sign TV 2207/11197872000. THREE_FIVE COMPLETED CERTIFIED_RELATIVE_ENTROPY at 192 bits, control_outcome absent.  
**Artifacts:** REPORT.md §S-THREE-051, CONNECTIONS.md, outbox.jsonl. five.py, five.out, five.submitted.json, five.return.  
**Priority:** high

**S-THREE-052 | Five bins at every block length**  
**Status:** Unconditional  
**Summary & key equation(s):** Rotating clock, 115R/R-THREE-026, 116/ONE-338–342, 116R/R-TWO-066–067,R-THREE-016, S-THREE-010–014,038–039. Unknown total ≤D, m≥3. Θ(max(1,(D²/m)^(10/3),D⁶/m²,D⁴/m)) blocks, including adaptive lower bound by fair-sign martingale expansion. Fifth-power phase alignment in the upper bound, Pell and nearby-total alternatives for the converse.  
**Artifacts:** REPORT.md §S-THREE-052, CONNECTIONS.md, outbox.jsonl.   
**Priority:** highest

**S-THREE-053 | Corrected span comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock, 115R/R-THREE-026,116/ONE-338–339,116R/R-TWO-066–067. The earlier crude k=2 bound has the wrong numerical ordering. Signed alias selection gives at most C_N·59/108 at k≥2 versus C_N·(49/54)√3/2 guaranteed projection for span one. Replaces failed numerical comparison in 002.  
**Artifacts:** REPORT.md §S-THREE-002 (correction S-THREE-053), CONNECTIONS.md, outbox.jsonl. REPORT.md §S-THREE-002, embedded correction.  
**Priority:** high

**S-THREE-054 | Retained tuple alternative**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock synthesis, 116/ONE-338–342 and 116R/R-TWO-066–067. 115R/R-ONE-011,018 and S-THREE-034–036. Mean squared additive defect loses at most 18ε on a mask with missing fraction ε. Random triples plus least squares give risk O(min(1,N²/M)). No isolated-hole condition needed.  
**Artifacts:** REPORT.md §S-THREE-054, CONNECTIONS.md, outbox.jsonl. outbox.jsonl 55–59.  
**Priority:** medium

**S-THREE-055 | Sixth-degree internal phase**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock synthesis, 116/ONE-338–342 and 116R/R-TWO-066–067. 115R/R-THREE-026, S-THREE-016,038. Aligned unit-class residual gives gap ≥c/(de gcd(d,e)^4). Superseded by 038 for all products.  
**Artifacts:** REPORT.md §S-THREE-055, CONNECTIONS.md, outbox.jsonl. outbox.jsonl 63.  
**Priority:** medium

**S-THREE-056 | Independent replay record**  
**Status:** Unconditional  
**Summary & key equation(s):** Verification, S-THREE-005,015,019,033,037,044,046,051. 115R/R-THREE-026,R-ONE-011,R-TWO-193,116/ONE-338–342,TWO-3,11,116R/R-TWO-066–067,R-ONE-012. All local operands, six-bin results and code certificates matched. Five full native payloads and receipt hashes verified. THREE_PAR3, THREE_PAR6, THREE_FIVE COMPLETED CERTIFIED_RELATIVE_ENTROPY and THREE_ROUTE1 COMPLETED CERTIFIED_SOLVE, control_outcome absent for each. THREE_ROUTE3 COMPLETED INVERTIBILITY_UNRESOLVED control_outcome COMPLETED_AS_DECLARED.  
**Artifacts:** REPORT.md §S-THREE-056, CONNECTIONS.md, outbox.jsonl. replay/verify.sh, replay/check.log, replay/native_check.py, replay/native_check.out, replay/reconcile.py, replay/reconcile.out, EVIDENCE.sha256.  
**Priority:** high

**S-THREE-057 | Display parsing diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Verification, S-THREE-005,015,019,033,037,044,046,051. 115R/R-THREE-026,R-ONE-011,R-TWO-193,116/ONE-338–342,TWO-3,11,116R/R-TWO-066–067,R-ONE-012. Footer caused Extra data in 044. Top-level request lookup caused KeyError. Nested omissions caused initial equality failure. Decode first object and match the exact projection in 056. No engine failure or resubmission.  
**Artifacts:** REPORT.md §S-THREE-057, CONNECTIONS.md, outbox.jsonl. check_thinning_v0.py, check_thinning_v0.out, check_thinning.py, replay/native_check_v0.py, replay/native_check_v0.out, replay/native_check.py.  
**Priority:** low

**S-THREE-058 | Remaining questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Open items with parent mappings in CONNECTIONS.md, 115R/R-THREE-026,R-ONE-011,R-TWO-193,116/ONE-338–342,TWO-3,11,116R/R-TWO-066–067,R-ONE-012. 039,048–052 other odd cubic unknown totals Ω(D⁶), O(D⁸), improved lower D^(20/3) for multiples of 5. 016–025 low totals, 008–009 fixed optimizer, 029–031 near-edge reset constants, 036 deterministic lag tuples, 045 growing b, 046 blind B(7) in [255,259].  
**Artifacts:** REPORT.md §S-THREE-058, CONNECTIONS.md, outbox.jsonl. REPORT.md reading routes, §§008–009,016–025,029–031,036,039,045–046,048–052.  
**Priority:** high

**S-THREE-059 | Direct count replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Rotating clock, 115R/R-THREE-026,116/ONE-338–342,116R/R-TWO-066–067,R-THREE-016. S-THREE-050–052 independent cyclic convolution. Pell j=2,…,8, exact TV 2207/11197872000 for first three-sign case. At e=26874892805 the scaled maximum raw bin-probability gaps e^(10/3)Δ_k are 355.321879,325.730114,466.648711,681.029923 for k=2,…,5.  
**Artifacts:** REPORT.md §S-THREE-059, CONNECTIONS.md, outbox.jsonl. replay/pell.py, replay/pell.out.  
**Priority:** medium



## FOUR

**S-FOUR-001 | Integer box**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 give d≥(h−1)/2 disjoint fractional sum classes with counts x,2(n−1−x),x.  
**Artifacts:** REPORT.md §001 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-002 | Local threshold price**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/THREE-108 comparison model per bin. B=ceil(log₂ n)+2k for n≥3. dB≤T≤(d+k)B. Lower bound strengthened by 004.  
**Artifacts:** REPORT.md §002 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-003 | Pooled rank**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/THREE-108 and 116R/R-FOUR-375 give d log₂ n+k log₂(d log₂ n)+O_k(1) for one base-n order.  
**Artifacts:** REPORT.md §003 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-004 | Exact fiber and terminal cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 115/TWO-08 via 115R/R-ONE-009. Margins force box. T≥dB+k with B=k+1 for binary. Equality for n=2,3.  
**Artifacts:** REPORT.md §004 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-005 | Larger alphabets**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Exact additive cost T−dB for n≥4 and k>0, resolved for n=4 by 006, bounded by 007 and resolved for sufficiently large d by 009,011.  
**Artifacts:** REPORT.md §005 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-006 | Mixed alphabets through four**  
**Status:** Unconditional  
**Summary & key equation(s):** Under 002 with 2≤n_i≤4, T=ΣB_i+k. Resolves 005 for n=4.  
**Artifacts:** REPORT.md §006, analytic.  
**Priority:** high

**S-FOUR-007 | Shared logarithmic price**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 and 116/THREE-108 via 116R/R-FOUR-375. Separate thresholds achieve H+k log₂ H+O_{d,k}(1) for fixed d,k, H=Σ log₂ n_i. Bounded runs and adaptive recoding replace restart of 002.  
**Artifacts:** REPORT.md §007. Analytic, no native tasks.  
**Priority:** highest

**S-FOUR-008 | Eventual exact affine law**  
**Status:** Unconditional  
**Summary & key equation(s):** For the products of 001–004 at fixed n,k, T_d=dB+constant eventually. Alarm spends one lie, allowing cheaper future verification.  
**Artifacts:** REPORT.md §008 analytic recurrence.  
**Priority:** highest

**S-FOUR-009 | Exact eventual constant**  
**Status:** Unconditional  
**Summary & key equation(s):** Products of 001, n_i≥3. T=Σ(L_i+2k)+k for d≥k(L+2k). Resolves 008. Threshold improved by 011.  
**Artifacts:** REPORT.md §009 analytic validation schedule.  
**Priority:** highest

**S-FOUR-010 | Restart accounting failure**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** With q=2 a second conflict after reset saves zero on other digits. Replaced by 011.  
**Artifacts:** REPORT.md §010 analytic example, no native control or control_outcome.  
**Priority:** medium

**S-FOUR-011 | Single-counter rescue**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/THREE-108 via 116R/R-FOUR-375 and 009. Exact law if d≥max(L,ceil(Q/2)+k), Q=min{t:N(t,k−1)≥2^L}.  
**Artifacts:** REPORT.md §011 analytic.  
**Priority:** highest

**S-FOUR-012 | Sharp dyadic transition**  
**Status:** Unconditional  
**Summary & key equation(s):** For the 001 product n=2^L≥4 and one lie, T=d(L+2)+1 iff d≥L−1. Rigidity of optimal truthful paths strengthens 011.  
**Artifacts:** REPORT.md §012 analytic.  
**Priority:** highest

**S-FOUR-013 | Fixed-k dyadic upper threshold, corrected by 074**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 products, 116/THREE-108 via 116R/R-FOUR-375. For k≥2 equality T=d(L+2k)+k if d≥5k+7, 2d+k≥L+1, 2(d−k)≥Q+max(0,L−d). Initial iff at L−1−k superseded by 074.  
**Artifacts:** REPORT.md §013, analytic.  
**Priority:** highest

**S-FOUR-014 | Full square product**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 and 115/TWO-18 yield n^(h−1) tables with identical margins. Double groups have extra mixed cuts.  
**Artifacts:** REPORT.md §014 analytic.  
**Priority:** highest

**S-FOUR-015 | Exact binary depth with coupling**  
**Status:** Unconditional  
**Summary & key equation(s):** On 014, n=2, T=(h−1)(k+1)+k even with all mixed cuts. Native rows 0011,2301,2031,0101.  
**Artifacts:** REPORT.md §015, rectangle.json, rectangle.submitted.json, rectangle.return FOUR_RECT_BINARY COMPLETED CERTIFIED_ENCLOSURE, no control_outcome.  
**Priority:** highest

**S-FOUR-016 | Exact mixed truthful depth**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 double at n=3, k≥1 requires and admits 2k+3 truthful comparisons. Finite minimax depths 5,7 for k=1,2. Printed certificate minimum off-diagonal disagreement two.  
**Artifacts:** REPORT.md §016, truth.py, truth31.log, truth32.log, check_tree.py, check_tree.log. Independent Python, no native return.  
**Priority:** highest

**S-FOUR-017 | Exact ternary full fiber price**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 via 014,016 and 004. At k≥1 T=(2k+2)S+(2k+3)D+k with S≥4. Each double saves 2k+1. For (5,2), k=1, 101 vs 113. At k=0 T=2S+4D.  
**Artifacts:** REPORT.md §017 and 115/TWO/fibers.txt rows (2,1),(5,2). Analytic.  
**Priority:** highest

**S-FOUR-018 | Exact reduction to truthful certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** 014,009,011 yield S(L+2k)+D C(n,k)+k if S≥k(L+2k), 2S+1≥C. Geometric linear lower bound on S.  
**Artifacts:** REPORT.md §018, analytic.  
**Priority:** highest

**S-FOUR-019 | Eight rivals**  
**Status:** Unconditional  
**Summary & key equation(s):** n≥5. At most three of eight kernel displacements separated per test. ceil(8r/3)≤C≤2L+8ceil(r/3), r=k+1. Refined in 020.  
**Artifacts:** REPORT.md §019.  
**Priority:** high

**S-FOUR-020 | Uniform additive price**  
**Status:** Unconditional  
**Summary & key equation(s):** On 014, n≥5. Four-spaced truthful subgrid leaves ≤8 useful near cuts. C=2 log₂ n+8k/3+O(1) uniformly.  
**Artifacts:** REPORT.md §020.  
**Priority:** highest

**S-FOUR-021 | Four-level packing and cover**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 n=4. Five rivals impose ceil(5r/2), double covers cost five. Improved by 022.  
**Artifacts:** REPORT.md §021, cover.py, cover.log, truth41.log. Python finite checks, no native return.  
**Priority:** high

**S-FOUR-022 | Exact parity obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** n=4,k≥1, C=floor(5r/2)+1. Disjoint tight first cuts on 12 and 21. Base depths 6,8, state counts 45066,1260586. Global size restriction removed by 023.  
**Artifacts:** REPORT.md §022, truth.py, truth41.log, truth42.log, tight.py (initial support enumeration), verify_four.py, verify_four.log. No native return.  
**Priority:** highest

**S-FOUR-023 | Exact four-level full cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 full rotation n=4. T=(2k+2)S+(floor(5r/2)+1)D+k for k≥1 by restart cost ≤9 per certified lie. T=2S+4D for k=0.  
**Artifacts:** REPORT.md §023.  
**Priority:** highest

**S-FOUR-024 | Uniform separate-counter threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** 001,004,009. T=Σ(L_i+2k)+k for n_i≥3,d≥L+4, every k≥1. Net boundary votes maintain P=q+Σ(q+1−height). Replaces k-dependent sufficient threshold in 018.  
**Artifacts:** REPORT.md §024, analytic.  
**Priority:** highest

**S-FOUR-025 | Uniform full-fiber reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** 018,020,024. For n≥5, S≥min(40L+500,4n+4) suffices uniformly in k. Compressed truthful trees, eight-type validation rounds and a five-cut edge cover.  
**Artifacts:** REPORT.md §025, edge.py, edge.log (independent finite check).  
**Priority:** highest

**S-FOUR-026 | Exact eight-over-three progression**  
**Status:** Unconditional  
**Summary & key equation(s):** On 014, n≥5 and r≥24L+240, C=ceil((8r+W(n−4))/3). W charges 3 minus the number of eight rivals hit. Lower bound for all r.  
**Artifacts:** REPORT.md §026, §027 native check.  
**Priority:** highest

**S-FOUR-027 | Inverse and shifted index**  
**Status:** Unconditional  
**Summary & key equation(s):** Triple-sum times scaled inverse returns 3I. Off-index control gives 3 times shift by five, preserving totals.  
**Artifacts:** REPORT.md §027, triple_gen.py, triple_{GOOD,OFF}.{json,submitted.json,return,full}, triple_read.py, triple_read.log. FOUR_TRIPLE_GOOD and FOUR_TRIPLE_OFF COMPLETED CERTIFIED_ENCLOSURE. No control_outcome returned for either.  
**Priority:** high

**S-FOUR-028 | Exact weighted prices**  
**Status:** Unconditional  
**Summary & key equation(s):** W(1..16)=0,0,3,3,4,5,7,7,8,8,9,9,11,11,12,12. Point-list memory failure at 13 replaced by bitsets.  
**Artifacts:** REPORT.md §028. weighted.py, w1.log–w13.log, weighted_failure.txt, bitweight.py, b1.log–b16.log and respective .err files, replay_weight.py and replay_weight.log.  
**Priority:** high

**S-FOUR-029 | Dyadic stabilization**  
**Status:** Unconditional  
**Summary & key equation(s):** W(2^j m)−6j eventually constant at fixed m by discount ≤40 and quadrant subdivision.  
**Artifacts:** REPORT.md §029 analytic.  
**Priority:** high

**S-FOUR-030 | Uniform exact onset**  
**Status:** Unconditional  
**Summary & key equation(s):** Strengthens 026 to every n≥5, r≥180. Leaf slice bounds 13 rows and 57 columns permit constant-cost edge rescue.  
**Artifacts:** REPORT.md §030, analytic.  
**Priority:** highest

**S-FOUR-031 | Exact overlap classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves 115R/R-ONE-010. D=2 times qZ[i] count in (0,2b²)×(0,(a−b)²). Positive iff b>1 and a−b>1.  
**Artifacts:** REPORT.md §031 analytic.  
**Priority:** highest

**S-FOUR-032 | Maximal limiting coupling**  
**Status:** Unconditional  
**Summary & key equation(s):** D/h limiting maximum 3−2√2, finite (23,10) exceeds it at 108/629. 6596 cases through a=180.  
**Artifacts:** REPORT.md §032, groups.py and groups.log.  
**Priority:** high

**S-FOUR-033 | Euclidean overlap count**  
**Status:** Unconditional  
**Summary & key equation(s):** 031 evaluated in O(log h) divisions. All 6596 slice comparisons agree, five larger counts to a=2^128.  
**Artifacts:** REPORT.md §033, floor_groups.py, floor_groups.log. Independent Python.  
**Priority:** high

**S-FOUR-034 | Pell predecessor identity**  
**Status:** Unconditional  
**Summary & key equation(s):** Iterate (2a+b,a) from (2,1). Then D=b²+(a−2b)²−1. Ternary comparison savings equal (2k+1) times the previous lost dimension.  
**Artifacts:** REPORT.md §034, derivation from 031–032.  
**Priority:** highest

**S-FOUR-035 | Two-tick labeled recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 with S-THREE-010 and S-TWO-001, from 116/ONE-338–339 via 116R/R-TWO-066–067. Minimum common grid N=2d+1. Re P≥5/32 yields stable spectral factorization.  
**Artifacts:** REPORT.md §035, analytic.  
**Priority:** highest

**S-FOUR-036 | d deterministic parity means**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 spectra from two equal zero-offset lag k ticks per block. Tail norm ≤2A+AB<1.  
**Artifacts:** REPORT.md §036, analytic.  
**Priority:** high

**S-FOUR-037 | Sharp mean squared price**  
**Status:** Unconditional  
**Summary & key equation(s):** 035–036, S-TWO-003 and 116/ONE-340 via 116R/R-TWO-068. Scaled minimax risk Θ(min(1,d²/M)) on continuous box.  
**Artifacts:** REPORT.md §037, analytic.  
**Priority:** highest

**S-FOUR-038 | Exact integer simultaneous price**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 integer levels 0..m with full-grid lag access. Θ(d²m² log(d/δ)) independent two-tick blocks for worst error δ≤1/4.  
**Artifacts:** REPORT.md §038, analytic.  
**Priority:** highest

**S-FOUR-039 | Composite resonances**  
**Status:** Unconditional  
**Summary & key equation(s):** 035, S-TWO-016,020 and S-THREE-013. Five fixed absent primes, cN≤K≤d. Risk ≍min(1,(N²+G⁸)/M). N=3q^s, s=1,2,3 jump at K=q^s.  
**Artifacts:** REPORT.md §039 including G definition and circle lemma reference.  
**Priority:** highest

**S-FOUR-040 | Fifth missing prime criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** 039, S-TWO-019. At cN≤K≤(1/2−η)N and M≫N², R=O(N²/M) iff fifth absent odd prime bounded and G=O(N^1/4).  
**Artifacts:** REPORT.md §040, analytic prior and scale separation.  
**Priority:** highest

**S-FOUR-041 | All-lag high-precision formula**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 and S-TWO-005 (116/ONE-355,116R/R-FOUR-234). A=min Σ_r(Σq_k J_(k,r)^−8)^−1. R≍A/M for M≥A log(2N). All-M lower and upper differ by at most logarithmic factor.  
**Artifacts:** REPORT.md §041, analytic.  
**Priority:** highest

**S-FOUR-042 | Integer bypass at one tick**  
**Status:** Unconditional  
**Summary & key equation(s):** 038–039. N=3q, q growing odd prime, K=q−1, binary exact labels still Θ(N² log(N/δ)) blocks. Continuous squared risk ≍min(1,N⁸/M).  
**Artifacts:** REPORT.md §042, proof and decoder.  
**Priority:** highest

**S-FOUR-043 | Prime-power exact bypass**  
**Status:** Unconditional  
**Summary & key equation(s):** 042 extends to fixed odd prime-power n, N=nq with q a growing prime and K=q−1. Bounded common odd CRT offset replaces an unjustified offset-one assumption.  
**Artifacts:** REPORT.md §043.  
**Priority:** highest

**S-FOUR-044 | Fourth-power integer ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** All fixed odd n in 043: coarse list ≤3^n, raw contrast certification gives O_n(N⁴ log(1/δ)).  
**Artifacts:** REPORT.md §044.  
**Priority:** highest

**S-FOUR-045 | Sharp composite fourth power**  
**Status:** Unconditional  
**Summary & key equation(s):** n=15 in 044: Θ(N⁴ log(1/δ)) via four exact unit defects. Refines S-TWO-042.  
**Artifacts:** REPORT.md §045–046, seamfix.py and seamfix.log.  
**Priority:** highest

**S-FOUR-046 | Failed precursor and corrected midpoint**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Early period-three term wrong, residual ℓ¹ 2q instead of four for q=7,11,13,17,101,251. Replaced by 045.  
**Artifacts:** REPORT.md §046. composite.py, composite.log, seam.py, sine.py, lattice.py, lattice1.py, seamfix.py and seamfix.log. No native control_outcome.  
**Priority:** high

**S-FOUR-047 | Third tick removes fixed-cofactor integer penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Three-tick bounded CRT-offset bispectrum separates 043 list, price Θ_n(N² log(N/δ)). Generalized in 050.  
**Artifacts:** REPORT.md §047.  
**Priority:** high

**S-FOUR-048 | Third tick restores continuous rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 039 products with lag cN. Bounded denominator exceptions bypassed by complementary pairs and support. Missing-prime condition removed in 049.  
**Artifacts:** REPORT.md §048.  
**Priority:** high

**S-FOUR-049 | Universal continuous three-tick rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 035,048 plus shared Jensen sampling argument with THREE. K≥cN on odd grids gives Θ_c(min(1,N²/M)) with no arithmetic restrictions.  
**Artifacts:** REPORT.md §049.  
**Priority:** highest

**S-FOUR-050 | Exact three-tick integer rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 049 all odd grids K≥cN. Exact levels 0..m in Θ_c(N²m² log(N/δ)) blocks.  
**Artifacts:** REPORT.md §050.  
**Priority:** highest

**S-FOUR-051 | Linear lag necessary**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 any fixed b≥2. H=N/K. Risk Ω_b(min(1,N²H⁷/M)). Sharp for bounded K by 041 lag one.  
**Artifacts:** REPORT.md §051.  
**Priority:** highest

**S-FOUR-052 | Growing sublinear obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** If K,H,M/(N²H⁷) all diverge, R/(N²H⁷/M) diverges by multiplication table sparsity. Sharp divergence rate open.  
**Artifacts:** REPORT.md §052.  
**Priority:** highest

**S-FOUR-053 | Leading constant with a feedback-tree design**  
**Status:** Unconditional  
**Summary & key equation(s):** Shared clock, fixed b, lag orders >b. Exact offset knot reduction; R∼d sup_p min_q tr(F_q(p)^−1)/M if M≫N^18.  
**Artifacts:** REPORT.md §053.  
**Priority:** highest

**S-FOUR-054 | Periodic differences for larger alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** 044 extends via an absolutely summable reciprocal polynomial series to m≤c_n N with O_n(N⁴m⁴ log((m+1)/δ)) blocks.  
**Artifacts:** REPORT.md §054, independent of peer TWO finite-difference route.  
**Priority:** highest

**S-FOUR-055 | Cubic ternary threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** N=3q, K=q−1 and levels 0,1,2. Θ(N³ log(1/δ)) via a forbidden norm 4/3 and simultaneous rounding.  
**Artifacts:** REPORT.md §055, ../TWO/REPORT.md §S-TWO-042 “Choosing the signs”.  
**Priority:** highest

**S-FOUR-056 | Sharp growing-alphabet crossover**  
**Status:** Unconditional  
**Summary & key equation(s):** N=15q,K=q−1, all m≥1, Θ(min(N⁴m⁴,N⁸m²) log(1/δ)). Upper for every fixed odd n>1 replacing 15.  
**Artifacts:** REPORT.md §056, using 045 and 054.  
**Priority:** highest

**S-FOUR-057 | Constant padding**  
**Status:** Unconditional  
**Summary & key equation(s):** K≥cN. O_c(1) unused positions suffice for ordinary continuous and exact pair costs; two suffice on infinite N=15q at K=q−1. All grids realized via b=1 rotations.  
**Artifacts:** REPORT.md §057, 031,039.  
**Priority:** highest

**S-FOUR-058 | Single randomized encoding**  
**Status:** Unconditional  
**Summary & key equation(s):** 054 weighted digits on original N=nq, K=q−1, m≤c_n N. Dyadic thinning at selected positions restores Θ(N²m² log(N/δ)) despite unchanged continuous order.  
**Artifacts:** REPORT.md §058, analytic.  
**Priority:** highest

**S-FOUR-059 | Raw midpoint control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** N105, 045 and 056: FOUR_CONTRAST_BASE and FOUR_CONTRAST_LARGE COMPLETED (1,−1) for m=1,100. FOUR_CONTRAST_WRONG FAILED control_outcome FAILED_AS_DECLARED. FOUR_CONTRAST_LOCATE COMPLETED (0,−1). No control_outcome for completed tasks.  
**Artifacts:** REPORT.md §059; native_contrast.py, contrast_{BASE,LARGE,WRONG}{_operands.json,_job.json,.json,.submitted.json,.return}, contrast_LOCATE{.json,.submitted.json,.return}.  
**Priority:** high

**S-FOUR-060 | Deterministic integer repair**  
**Status:** Unconditional  
**Summary & key equation(s):** 014,054,058. Use one middle sum and a preceding extreme in each chained atom. Periodic u divisible by 2^l forces zero. Ordinary exact cost for m≤c_n N.  
**Artifacts:** REPORT.md §060.  
**Priority:** highest

**S-FOUR-061 | Universal continuous penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Every fixed stochastic encoder to N=2d+1=nq has risk Ω(min(1/d,N⁸/M)) at K=q−1. Quadratic antipodal cancellation in spectral power coordinates.  
**Artifacts:** REPORT.md §061.  
**Priority:** highest

**S-FOUR-062 | Optimal fixed encoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Under 039 lag and five-prime hypotheses with sufficient singles, optimal continuous risk Θ(min(1,N²/M)+min(1/d,G⁸/M)). Deterministic and thinning encoders.  
**Artifacts:** REPORT.md §062, using 054.  
**Priority:** highest

**S-FOUR-063 | Exact counts on the same chain**  
**Status:** Unconditional  
**Summary & key equation(s):** N=nq K=q−1. 062 tail alone restores ordinary integer rate through m<2^floor(log₂√d)−1. Extended by 064.  
**Artifacts:** REPORT.md §063.  
**Priority:** high

**S-FOUR-064 | One map at both scales**  
**Status:** Unconditional  
**Summary & key equation(s):** Simultaneous 062 optimum continuous and 060 exact integer ordinary cost to m≤c_n N by disjoint opposite chains.  
**Artifacts:** REPORT.md §064.  
**Priority:** highest

**S-FOUR-065 | Minimum changed digits**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed deterministic routing as in 062 at N=nq and K=q−1 costs (s/2+o(1)) log₂ d changed columns, s=(n−1)/2. Use s tail chains and complementary minors. Mixed labels may change two columns.  
**Artifacts:** REPORT.md §065, §§014,035,039–040,062.  
**Priority:** highest

**S-FOUR-066 | Bounded additive error for labels**  
**Status:** Unconditional  
**Summary & key equation(s):** All singles, same rate with sufficiently large fixed constant. Minimum t=(s/2) log₂ d+O_n(1). Absolute maximal minor sum ≤2^(s+t) by tree orientation.  
**Artifacts:** REPORT.md §§065–066.  
**Priority:** highest

**S-FOUR-067 | Large atom contrast and scale correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 4n moved labels force raw contrast ≥m. Original ordinary-cost inference fails because ε/(Nm) gives O(εNm) raw tolerance. Corrected O_n(N⁴m² log(N/δ)) upper for m≤c_n N. See 070–071 for a replacement. This is an analytic correction with no engine verdict.  
**Artifacts:** REPORT.md §§054,067 and outbox.jsonl correction.  
**Priority:** high

**S-FOUR-068 | Joint contrast method corrected**  
**Status:** Unconditional  
**Summary & key equation(s):** Added large atom retains optimal continuous order with (n−1)/4 log₂ d+O_n(1) moves on singles. Initial ordinary-cost claim withdrawn, corrected exact upper as in 067. Superseded for ordinary cost by 071.  
**Artifacts:** REPORT.md §§062,065–068.  
**Priority:** high

**S-FOUR-069 | Weak pairs determine the logarithmic coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** For 039 grids along the specified subsequences let s=Σφ(n)/2 for small divisors with g_n/N^(1/4)→∞. Continuous optimum costs (s/2) log₂ d+O(1) moved labels on singles, zero if s=0. Choice of testing budget covers slowly diverging ratios. Original joint claim restricted as in 071.  
**Artifacts:** REPORT.md §§039,054,062,065–069 and 3q^r example.  
**Priority:** highest

**S-FOUR-070 | Periodicity at exponential scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Tail difference absorption bounds scaled autocorrelation by C(ε+m 2^(−L)). Exact periodicity through m≤cN 2^L. Proposed contrast finish replaced by 071.  
**Artifacts:** REPORT.md §§054,069–071.  
**Priority:** highest

**S-FOUR-071 | Cyclic division and exponential range**  
**Status:** Unconditional  
**Summary & key equation(s):** t+1 moves force divisibility by 2^t. Ordinary exact cost Θ(N²m² log(N/δ)) through exp(cN) with s log₂(m+2)+O_b(1) moves. Simultaneous continuous optimum through m≤cN^(3/2) with ≤(3s/2)log₂ N+O_b(1) moves. Sharp leading joint label count through c√N on singles.  
**Artifacts:** REPORT.md §§060,062–066,069–071.  
**Priority:** highest

**S-FOUR-072 | First common chain ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** The two chains on a residue first allow common difference ±2^t at m=(2^L−1)2^t. Independent enumeration confirms 96 individual cases and joint thresholds 2,6,12,14,28.  
**Artifacts:** REPORT.md §§063,071–072, chain_check.py and chain_check.log.  
**Priority:** high

**S-FOUR-073 | Remaining questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Mixed label minimum, joint label minimum above √d, first onset of weighted certificate formula and asymptotics for intermediate lags.  
**Artifacts:** REPORT.md §§026–030,052–053,065–073.  
**Priority:** high

**S-FOUR-074 | Middle-path correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes 013 necessity at L−1−k. The uppermost quarter disagrees at all later splits, e.g. 24 vs 16 when L=5. First root repeat gives necessary 2d≥L−1. Smaller block ≤2 gives sufficient d≥2L/3+O_k(log L). Exact transition open.  
**Artifacts:** REPORT.md §§002,004,011–013,074 and correction in outbox.jsonl.  
**Priority:** highest

**S-FOUR-075 | Retained evidence reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** All 32 log comparisons matched across 4 truthful, 16 weighted and 12 evidence checks. Seven native returns, six COMPLETED with absent control_outcome, FOUR_CONTRAST_WRONG FAILED with FAILED_AS_DECLARED. Short display parser corrected for trailing text and omitted nested fields.  
**Artifacts:** REPORT.md §075, reconcile.sh, {truthful,weighted,evidence}_replay.log, receipt_check.py, receipt_check.log, native keys and operands at §§015,027,059.  
**Priority:** high
