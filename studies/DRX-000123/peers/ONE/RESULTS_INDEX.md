# DRX-000123 ONE
All IDs local to this run. Initial sources are Foundations rev5 pp.1–3 and Fifteen pp.1–2 as mapped in CONNECTIONS.md. Library returns only, no controller keys or control_outcome fields. REPORT.md gives derivations.

**ONE-001 | Period-eight blindness**  
**Status:** Unconditional  
**Summary & key equation(s):** Cyclic switch modulo seven, n≥4. Exactly 16 nonzero bounded invisible differences when 8 divides n, otherwise zero. T²⁴=1 on kernel.  
**Artifacts:** scan.py, faces.json, seven.py, seven.log lines 1–18, REPORT.md “Why eight appears”, outbox.jsonl.  
**Priority:** highest

**ONE-002 | Exact fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-001 at n=8k. Eight triples, 4(16^k+36^k)−24 doubles, no larger fibers. Corrects ONE-009.  
**Artifacts:** seven.log triple list and lifts, fiber_check.py, fiber_check.log, REPORT.md “The fibers and the extra measurement”.  
**Priority:** highest

**ONE-003 | Optimal nonlinear side trit**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002. One adaptive raw trit, two fixed adjacent raw trits or one nonlinear symbol from positions 0,2 suffice. No single affine ternary checksum works by B₂−B₃ and B₄=−B₀.  
**Artifacts:** seven.py, seven.log final coloring, fiber_check.py, fiber_check.log linear counts, outbox.jsonl.  
**Priority:** highest

**ONE-004 | Wheel-only erasure correction**  
**Status:** Unconditional  
**Summary & key equation(s):** A mod 27 gives (x,y+z) mod 3. Distance three all n≥4, optimal nine-symbol alphabet at n=4. A mod 81 unnecessary. Last-slot sign flip bounds any local mod-54 table by three.  
**Artifacts:** verify.py, verify.log last seven lines, REPORT.md “Error correction”, outbox.jsonl.  
**Priority:** high

**ONE-005 | Universal nine-symbol encoder**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-004 extension. (x−z−w,y+z+w) mod 3 computed via 9 and 7 reaches d=min(4,1+floor(n/2)). Four of 130 linear row spaces meet n=4,6 bounds. Initial plus-w rule requires m≥71, replaced by m=63. Preliminary wider-window exploration discarded as outside four-slot model.  
**Artifacts:** linear.py, linear.log, front.py, front.log, verify.py, verify.log lines 1–7, REPORT.md “A longer ring”.  
**Priority:** highest

**ONE-006 | Arbitrary common table minimum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-005. Identical nine-label memoryless table on A mod m at all positions and both n=4,6 needs m≥63 to attain distances 3,4. Finite exhaustive search.  
**Artifacts:** work.txt, exact.cpp, exact.log, cyclic.cpp, cyclic.log, REPORT.md “Testing arbitrary lookup tables”.  
**Priority:** highest

**ONE-007 | Terminated streams**  
**Status:** Unconditional  
**Summary & key equation(s):** Zero-padded full convolution, minimum m for distance four is 10. Alternating cyclic words collide there.  
**Artifacts:** scan.py, scan.log rows 2–55, outbox.jsonl.  
**Priority:** medium

**ONE-008 | All cyclic lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-007 cyclic replacement. Exact m=2…109 distance sequences for n≥4. Smallest m for distance four is 81,30,15,13 for n=4,5,6…12,≥13 respectively.  
**Artifacts:** spectrum.py, spectrum.log, REPORT.md “Raw residue wheels” including distance two and three minima.  
**Priority:** high

**ONE-009 | Incorrect triple exclusion**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Proposed coordinate cap 6 fails at (−1,−1,1) giving 8. Binary coloring fails. Superseded by ONE-002–003.  
**Artifacts:** seven_initial.log, outbox.jsonl correction, fiber_check.log.  
**Priority:** high

**ONE-010 | Insufficient search filters**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Monochrome classes alone insufficient. Independent seventh endpoint count unjustified, removed for ONE-006. Free-distance cap did not settle short periods, replaced by ONE-008.  
**Artifacts:** classes.py, classes.log, nonlinear.cpp, nonlinear.log, full.log, periods.py, periods.log.  
**Priority:** medium

**ONE-011 | Physical implementation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Stability and exact signed residue acquisition under repeated scans remain unmeasured. Compare prepared period-eight pairs with and without ONE-003.  
**Artifacts:** REPORT.md “Evidence and interpretation”.  
**Priority:** medium

**ONE-012 | Work-only repair and selector cost**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002. One extra work residue m=6 suffices but needs six labels without context. Smallest m for three labels is 8. At m=6 exactly four states of g(y₀) permit three labels.  
**Artifacts:** REPORT.md “A second receiver”, encoder.py, encoder.log, side.py, side.log, joint.py, joint.log, outbox.jsonl. Independent ONE-008 check in independent.py and independent.log.  
**Priority:** highest

**ONE-013 | All moduli and lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-001,008 extended. Only 4,5,7,8,10,14,16,20,32,40 among m≥3 admit nonzero cyclic differences. Kernel differences repeat modulo m with g=gcd(n,L)≤8. Maximum fiber 21, or 11 for m≥5. Empty successor implementation fault corrected.  
**Artifacts:** REPORT.md opening table, blind.py, blind_initial.log, blind.log, universal.py, universal.log, outbox.jsonl.  
**Priority:** highest

**ONE-014 | Optimal adaptive and fixed site counts**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-013. Fixed consecutive sites always attain the minimum fixed cost. Worst adaptive cost improves solely for m=7, 8 dividing n. At m=10,g=3 three candidates can need two queries.  
**Artifacts:** REPORT.md opening table, universal.py, universal.log, adaptive.py, adaptive.log.  
**Priority:** highest

**ONE-015 | Binary exception**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-013 boundary. All n sites necessary mod 2. Maximum fiber 2^n+1 for odd n, (1+2^(n/2))² for n≡2 mod 4, 1+6·2^(n/2)+2^n for 4 dividing n.  
**Artifacts:** REPORT.md “Binary exception” character argument.  
**Priority:** high

**ONE-016 | Exact fiber distributions**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-013. Column support intersections yield fiber-size counts by polynomials in 2^k−2 and 3^k−3·2^k+3. Under uniform trits ambiguous words asymptotically have two candidates for each exceptional m,g.  
**Artifacts:** REPORT.md “How often”, histogram.py, histogram.json, histogram.log, rates.py, rates.log.  
**Priority:** highest

**ONE-017 | Sharp probability bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-016. P<18(2/3)^(n/2) uniform trits or P<12(3/4)^(n/2) for independent fair signs, all m≥3. Both asymptotically attained at m=4,n=4k.  
**Artifacts:** sharp.py, sharp.log, weighted.py, weighted.log, weighted.json, weighted_bound.py, weighted_bound.log, outbox.jsonl.  
**Priority:** highest

**ONE-018 | Infinite mechanical transcripts**  
**Status:** Unconditional  
**Summary & key equation(s):** Foundations p.5 ReceiverState.step, all starts on fresh copies. Joint output leaves exactly {0,51,204,255} and {136,187}. Action adds 15 to first class. Trit adds three pairs. Four fixed traces required for each full partition.  
**Artifacts:** machine.py, machine.log, machine.json, distinguish.py, distinguish.log, labels.json, dark.py, dark.log, designs.py, designs.log, designs_initial.log (restricted display corrected), REPORT.md “The running receiver”.  
**Priority:** highest

**ONE-019 | Trace and sign frontier**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-018. Minimum fixed original bits with one unbounded trace are 4,4,5 for joint, action, trit, with two traces 2,3,3. Restricted starts compared.  
**Artifacts:** augmented.py, augmented.log, augmented_initial.log stopped, single.py, single.log, outbox.jsonl.  
**Priority:** high

**ONE-020 | Contact optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-018. At minimum sign budgets 2,3,2, fixed contacts 4,4,6 and adaptive 3,3,6 in same order. Zero-branch constraint lower bound.  
**Artifacts:** contact.py, contact.log, adapt_machine.py, both.log, action.log, trit.log and corresponding *_tree.json, *_policy.json, replay.py, replay.log. Initial restricted tie ordering corrected to global.  
**Priority:** highest

**ONE-021 | Oriented joint decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-020 plus preorientation. Three joint contacts with same (2,0,0) and original bit 0 recover 256 bytes. Two orientation triples per parity and no other common settings except parity change. Three contacts necessary even adaptively. Pure trits need seven.  
**Artifacts:** orientation.py, orientation.log, rotations.json, geometry.py, geometry.log (list hash fault corrected), orient_fixed.py, orient_both.log, orient_adapt.py, orient_adapt.log, orient_continue.py, orient_continue.log joint row, joint_decoder.json, orient_verify.py, orient_verify.log.  
**Priority:** highest

**ONE-022 | Action-only adaptive saving**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-021 fresh rotated copies with one original sign. Adaptive action count three, fixed four. Common (2,0,0) action-only fails at three.  
**Artifacts:** emit.py, masks_action.bin, tests_action.json, orient_action.log partial, action_search.cpp, action_search.log, orient_policy.py, orient_policy.json, orient_policy.log, orient_zero.py, orient_zero.json, orient_zero.log, orient_single.py, orient_single.json, orient_single.log, orient_verify.log.  
**Priority:** highest

**ONE-023 | Fault-tolerant mechanical identification**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-021–022 fixed fresh settings with reliable bit 0. Distance 3 needs exactly seven joint reports. Eight action reports suffice.  
**Artifacts:** REPORT.md “One arbitrary faulty contact”, build_masks.py, tests_both.json, masks_both.bin, exact6.cpp, exact6.log, robust_verify.py, robust_verify.log, fault_both.json, fault_action.json, joint7.log, action8.log.  
**Priority:** highest

**ONE-024 | Search diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-023 initial objective omitted deeper deficits. Corrected search still had positive deficits for six joint and seven action reports. Frequency weighting did not settle minima. Six-joint exclusion supplied by ONE-023.  
**Artifacts:** local.cpp, improve.cpp, joint6.log, action7.log, improve6.log, improve7.log, robust.py, dual.py, dual.log.  
**Priority:** medium

**ONE-025 | Optimal action fault tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-023 action-only optimum eight. Exhausted 4,895,007,040 four-prefixes after symmetry fixing bit 0.  
**Artifacts:** sort_tests.py, ordered.bin, order.json, exact7.cpp, exact7_0.log, exact7_3.log, exact7_6.log, robust_audit.py, robust_audit.log.  
**Priority:** highest

**ONE-026 | Endpoint collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-018. 8192 states reduce to 2408 at step 20, maximal endpoint fibers 39 unknown and 13 known phase. Action trace plus endpoint leaves exactly five known-phase doubletons.  
**Artifacts:** inverse.py, inverse.log, side_memory.py, side_memory.log, endpoints.py, endpoints.log, REPORT.md “How much memory”.  
**Priority:** highest

**ONE-027 | Optimal history queries**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026 for h≥20. Joint contact query counts fixed 5/4 and adaptive 3/3 with unknown/known phase. Trit-only fixed 7/6 and adaptive 5/3. Action-only reaches maximum ambiguity 3/2 at four/three offsets.  
**Artifacts:** recover.py, recover.log, endpoints.log, REPORT.md offset table, outbox.jsonl.  
**Priority:** high

**ONE-028 | Sharp streaming archive**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026. First seven trits suffice with 39 states, or 13 if phase shared. With phase at decoder alone, 13 states suffice over 20 updates. Every duration verified by finite stabilization.  
**Artifacts:** compress.py, compress.log, colors_{True,False}_{joint,trit}.json, online.py, online.log, online_False.json, phased_random.py, phased_random.json, phased_random.log, check_online.py, check_online.log, long.py, long13.json, long.log, check_long.py, check_long.log.  
**Priority:** highest

**ONE-029 | Shorter phase-blind encoders**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-028. Initial seven-update question resolved by ONE-050. Corrected 15-state witness. Initial width-14 and 15 overflow discarded.  
**Artifacts:** REPORT.md final search paragraph with exact paths, online_True.json, phased.py, phased.log, phased13.py, phased13.log, colortrace.py, evo13.log, evo14.txt, evo14.log, evo15.txt, evo15.log, overflow14.txt, overflow14.log, overflow15.txt, overflow15.log.  
**Priority:** medium

**ONE-030 | Clock periods and timestamp minimum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026–028, h≥7 unknown. Recurrent reduced periods 4,8,12,20,28. Separate time residue must determine h mod 4 reduced or h mod 36 full. Either suffices with 39 states.  
**Artifacts:** REPORT.md “When the clock reading is missing”, lag.py, lag.log, minimal_lag.py, minimal_lag.log, lag_36_False.json, lag_verify.py, lag_verify.log, lag4.py, lag4_full.log, lag_4_False.json, lag4_verify.py, lag4_verify.log.  
**Priority:** highest

**ONE-031 | Minimum clock-coded alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-030. Writer sees first seven trits and timestamp, sends 150 possible labels reduced or 1350 full, sharp at terminal reduced key 44.  
**Artifacts:** foldclock.py, foldclock.json, foldclock.log, clock_certificate.py, clock_certificate.log, clock_clique.json. Initial list/set error fixed before use.  
**Priority:** highest

**ONE-032 | Autonomous clock cost**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-031 fixed tick after seven observations requires 152 or 1368 states. All 150 tight traces have half-turn witnesses forcing cycle divisibility.  
**Artifacts:** fold_equiv.py, fold_equiv.log, fold_size.py, fold_size.log, equiv152.json, fold_tables.py, fold_tables.log, fold_tables.json, clock_certificate.log. fold_stream.py and fold_stream.log retained excess prefix detail (194 labels), replaced by backward compatibility.  
**Priority:** highest

**ONE-033 | Support side information**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE stride handoff at elapsed 2404,2417 seconds plus ONE-003,012. Known support of (0,a,b,c) requires raw m≥11, compressed to 8 messages. Four trits with known support require m≥33 compressed to 16 messages.  
**Artifacts:** stride.py, stride.log, outbox.jsonl, REPORT.md “Support information”.  
**Priority:** high

**ONE-034 | Lean known-time archive**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026,028. R123.archive and capacity hold for all h on the explicit reduced dynamics. Lower witnesses 39,13 verified.  
**Artifacts:** Archive.lean, mklean.py, Archive.body, runlean.sh, lean3.log axiom report. Failed lean1.log and lean2.log superseded. Native decision scope in LEAN_INDEX.md.  
**Priority:** highest

**ONE-035 | Lean clock-coded recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-030–032. Clock123.recover returns 4x+h mod 4 with remainder applied only to h, via messages bounded by 150 or 152. Clock123.witness checks the tight clique and opposite-phase pairs.  
**Artifacts:** Clock.lean, mkclock.py, Clock.body, runclock.sh, clocklean1.log, LEAN_INDEX.md.  
**Priority:** highest

**ONE-036 | Lean nonlinear reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-001,003. Seven.reconstruct for periodic ternary histories, unrestricted period n. Same modulo-seven readings imply equality if 8∤n or extra trit equal. Seven successive equal reports force the recurrent difference pattern.  
**Artifacts:** SevenKernel.lean, sevenkernel.log, sevenkernel.exit. Seven.lean, sevenlean4.log native predecessor. Failed sevenlean1.log and sevenlean3.log superseded. sevenlean2.log intermediate invisible result.  
**Priority:** highest

**ONE-037 | Polynomial phase and cyclic switch blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-013, FOUR notes 2809,2826 seconds. Binary labels, independent cyclic characters m≥3 plus polynomial phase. Exact constant-phase census. Linear drift leaves one pair iff m=4,8,16 and 4 divides n. Quadratic removes all. Ternary m≥5 likewise separated by moments through degree two.  
**Artifacts:** REPORT.md “Complete binary census”, moments.py, moments.log, binary.py, binary.log, hidden.py, hidden.log, outbox.jsonl.  
**Priority:** highest

**ONE-038 | Pair versus triple**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-037 and Beneath p.20 §6.5, one display, m=5, 6|n, phase degree 0, common A. Zero-false-alarm optimum min{(1+2u²)/3,(1+u³)/2}, u=A^(n/3), crossing at (1+√13)/6.  
**Artifacts:** REPORT.md “Fixed affinity”, allocation.py, allocation.log.  
**Priority:** highest

**ONE-039 | Optimal redistribution**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-038 varying independent marks, fixed P=∏A_j. Minimum miss min{(1+2P^(2/3))/3,(1+√P)/(3−√P)}. Transition P=0.28355214224968566… . Six-use example improves click by 0.00438188265… .  
**Artifacts:** REPORT.md “Optimal allocation”, allocation.py, allocation.log, outbox.jsonl.  
**Priority:** highest

**ONE-040 | Unknown allocation minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-037–039, m5 degree-zero model with only product known. Worst-case optimum (1+P)/2 for 6|n and (5+4P)/9 for odd multiples of three.  
**Artifacts:** REPORT.md “If only the product is known”.  
**Priority:** high

**ONE-041 | Joint choice of wheel and mark distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-037–039. For 4|n the square minimizes miss over m≥3 at (1+√P)²/4. Other lengths as classified in REPORT. Equal per-site marginals achieved by tracked complement coin.  
**Artifacts:** REPORT.md “Choosing the wheel as well”.  
**Priority:** high

**ONE-042 | Ternary dial capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-037, ternary m4 degrees zero and one. Length 4n maxima 11 and respectively 3,6,8 according to n odd, twice odd, multiple of four. For odd total length both maxima 1, twice odd 3 and 1.  
**Artifacts:** REPORT.md “The exceptional ternary dial”, ternary.py, ternary.log, outbox.jsonl.  
**Priority:** high

**ONE-043 | Counterexample to odd-difference conjecture**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** At length 16 through degree two, adjacent +1 residues 0,1 and −2 on the rest except +2 at 7,14 survive. Refutes blanket 2^(d+1)|n necessity, replaced by ONE-044.  
**Artifacts:** oddpair.py, oddpair.log partial, ternary.py, ternary.log final row, outbox.jsonl correction.  
**Priority:** high

**ONE-044 | Transfer to binary parity and exact exception test**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-042–043, length 4n, d≥2. Ternary m4 and binary m2 maxima agree whenever the latter ≥2. Otherwise the only possible extra pair is captured by the finite adjacent-column sum test.  
**Artifacts:** REPORT.md “Higher moments and the isolated-pair test”, outbox.jsonl.  
**Priority:** highest

**ONE-045 | Short encoder search remainder**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-029. Candidate width-13 last-layer graph had a 16-clique. Further randomized searches did not remove all conflicts. No impossibility inferred. Superseded by ONE-050.  
**Artifacts:** clique.py, search13.cpp, search_41.log, search_42.log, search_43.log and corresponding search_41.txt, search_42.txt, search_43.txt.  
**Priority:** low

**ONE-046 | Executable full-register decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026–032. Six modes, 49,131 full-state recoveries per test run. One duration per reduced start. Autonomous example (166,80,1,33), tag 657 → (45,28,0,24).  
**Artifacts:** receiver_codec.py, codec_test.py, codec_test.log, codec_cached.log, REPORT.md “Replay on full states”.  
**Priority:** high

**ONE-047 | Simultaneous streaming and fixed-sample optima**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026–028. Known h≥20. Joint samples and memory (5,39) or (4,13) with shared phase. Trit-only (7,39) or (6,13) with shared phase. All work also for h<20 by truncation.  
**Artifacts:** sparse.py, sparse.log, sparse_both_True.json, sparse_both_False.json, sparse_trit_True.json, online_False.json, check_sparse.py, check_sparse.log, check_online.log, REPORT.md “Minimum sampling and memory together”.  
**Priority:** highest

**ONE-048 | All minimum phase-assisted fixed schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-027. h≥20, decoder knows phase. Six minimum joint schedules {a,2,4,b}, a=0,1 and b=6,7,8. Eight minimum trit schedules in trit_schedules.json. Greedy attempts at phase-blind streaming missed all 14, superseded on joint channel by ONE-049 and for one trit schedule by ONE-050.  
**Artifacts:** schedules.py, schedules.log, both_schedules.json, trit_schedules.json, sparse_late.py, sparse_all.py, sparse_trace.py, sparse_clique.py and same-stem logs.  
**Priority:** high

**ONE-049 | Four joint samples with phase at decoder alone**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-047–048, 13 states suffice and are necessary for all six four-contact schedules, h≥20. Each prefix supports early stopping.  
**Artifacts:** REPORT.md “Four joint samples even if the phase arrives late”, compact_graph.py and log, sparse_evo.cpp, export_compact.py, check_sparse.py, check_compact.log. For i=0,…,5 use arrayi.in, keysi.json, compacti.log, compacti.txt, compact_both_True_i.json with i substituted.  
**Priority:** highest

**ONE-050 | Six trits with phase at decoder alone**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves ONE-029 and ONE-045. At known h≥20 read 0,2,3,4,5,6 at width 13, matching both separate minima. Valid by truncation for smaller h. All eight initial saved prefixes had final cliques of size 14 or 16. Local repair succeeded on index 6 with seed 12, seeds 10 and 11 on index 0 missed.  
**Artifacts:** REPORT.md “Six trits when the phase arrives late”, tri_graph.py and log, tri_evo.cpp, tri_array0.in through tri_array7.in, tri_keys0.json through tri_keys7.json, tri_compact0 through tri_compact7 (.txt and .log), final_graph.py and log, tri_local.cpp, local10 through local12 (.txt and .log), export_local.py, local_trit_True.json, check_sparse.py, check_local.log.  
**Priority:** highest

**ONE-051 | Sparse full-register replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-046–050. Eight schedules, 8192 varied tests per schedule, 65536 successful full-state recoveries.  
**Artifacts:** sparse_codec.py, sparse_test.py, sparse_test.log.  
**Priority:** high

**ONE-052 | Short witness lower bounds and equality cases**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-027,048. The 44 witness pairs yield fixed-schedule lower bounds 7,5 without phase and 6,4 with phase, for trit and joint sensors respectively. At equality 1,10,8,6 choices remain.  
**Artifacts:** REPORT.md “Why these are exactly the minimum schedules”, constraints.py and log, unphased.py and log, constraint_True.json, constraint_False.json, unphased_True.json, unphased_False.json.  
**Priority:** highest

**ONE-053 | Complete minimum schedule family**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-047,049,052. All 25 possibilities have memory-optimal implementations when supplied phase is shared. Unknown phase joint read can wait until offset 9.  
**Artifacts:** REPORT.md “Why these are exactly the minimum schedules”, full_schedules.py and log, all_both_False_0.json through all_both_False_9.json, all_trit_True_0.json through all_trit_True_7.json, check_sparse.py, check_all.log, ONE-028,049.  
**Priority:** highest

**ONE-054 | Sparse Lean verification**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-047,049,050,052. Three reduced sparse machines for all h and all 44 pair witnesses checked. The action field comes from machine.json.  
**Artifacts:** Sparse.lean, mk_sparse_lean.py, Archive.body, sparselean.log, Witness.lean, mk_witness.py, witnesslean.log, LEAN_INDEX.md.  
**Priority:** high

**ONE-055 | Remaining decoder-only trit schedules**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-048,050,053. Which of the seven other six-trit schedules admit 13 states if only the decoder receives the phase? Saved prefix obstructions are assignment-specific.  
**Artifacts:** trit_schedules.json, final_graph.log, REPORT.md “Six trits when the phase arrives late”.  
**Priority:** medium

**ONE-056 | Adjacent-column parity obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-044. For adjacent equal +1 columns and two complementary ±2 columns on length 4n with moments 0,…,d vanishing, n is even and d+1≤2H−3, H=2^v₂(n). First nonzero Taylor coefficient modulo four is 2 at degree 2H−3.  
**Artifacts:** REPORT.md final paragraph of “Higher moments and the isolated-pair test”, outbox.jsonl.  
**Priority:** high

**ONE-057 | Closeout replay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000123 ONE-001–056 selected evidence. First staged replay missed joint7.log. Staging corrected for both fault plan inputs. Six data files, ten logs and five Lean reports byte-identical, 28 sparse table checks equal by name.  
**Artifacts:** REPORT.md “Replay and handoff”, closeout_replay.sh, closeout_lean.sh, closeout_compare.py, closeout/missing_input.log, closeout/replay_status.log, closeout/lean_status.log, closeout/compare.log, SHA256SUMS.  
**Priority:** high
