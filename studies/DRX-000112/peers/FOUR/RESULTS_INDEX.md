**FOUR-42 | Same words, double reversal after yes/no repair**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM live retest of FOUR-40 cases 0..3. Y/N reader gave YYNN and receiver YNNY, all 4 requested totals, budgets and positions matched. Six SLC reads.  
**Artifacts:** yes.py, yes.sha256, yes.log, yes_scores.txt, FOUR_Y.ledger.json (paths FOUR_Y_0..3, FOUR_Y_1_P, FOUR_Y_2_P), cross.py, cross_input.json, cross_truth.json, cross_judge.py, number_inference.py · Native evidence FOUR_Y_0 FOUR_Y/0/FOUR_Y_0.return.json, FOUR_Y_1 FOUR_Y/1/FOUR_Y_1.return.json, FOUR_Y_1_P FOUR_Y/1/FOUR_Y_1_P.return.json, FOUR_Y_2 FOUR_Y/2/FOUR_Y_2.return.json, FOUR_Y_2_P FOUR_Y/2/FOUR_Y_2_P.return.json, FOUR_Y_3 FOUR_Y/3/FOUR_Y_3.return.json  
**Priority:** highest

**FOUR-39 | Full adaptive recovery on eight ordinal cases**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ordinal request mapped to one digit from 1,4,6 with both grammar orders, equality to Y/N. Eight of eight live cases correct position, stop decision and final value. Four of four matched switches. Same stimuli as FOUR-21.  
**Artifacts:** FOUR_D.ledger.json (all paths and keys FOUR_D_0..7, FOUR_D_0_P, FOUR_D_3_P, FOUR_D_4_P, FOUR_D_7_P), direct.py, number_inference.py, inquiry.py, stimuli.json, truth.json, pipeline.py, pipeline.sha256, batch.sh, batch.log, judge.py, direct_scores.txt, batch_review.py, batch_review.txt, ordinal_replay.py, ordinal_replay.txt · Native evidence FOUR_D_0 FOUR_D/0/FOUR_D_0.return.json, FOUR_D_0_P FOUR_D/0/FOUR_D_0_P.return.json, FOUR_D_1 FOUR_D/1/FOUR_D_1.return.json, FOUR_D_2 FOUR_D/2/FOUR_D_2.return.json, FOUR_D_3 FOUR_D/3/FOUR_D_3.return.json, FOUR_D_3_P FOUR_D/3/FOUR_D_3_P.return.json, FOUR_D_4 FOUR_D/4/FOUR_D_4.return.json, FOUR_D_4_P FOUR_D/4/FOUR_D_4_P.return.json, FOUR_D_5 FOUR_D/5/FOUR_D_5.return.json, FOUR_D_6 FOUR_D/6/FOUR_D_6.return.json, FOUR_D_7 FOUR_D/7/FOUR_D_7.return.json, FOUR_D_7_P FOUR_D/7/FOUR_D_7_P.return.json  
**Priority:** highest

**FOUR-47 | Corrected second difference is a ternary isometry**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM consecutive balanced prefixes at unit supports, total length N=n+2. For second difference H and δ=d²−b², U=((H−δ)/2) mod 3^N is bijective, low r places coincide exactly for equal prefixes of length r. Local all words through length 11 and all prefixes through length 8.  
**Artifacts:** CURVATURE.md, optimal.py, optimal.txt, curvature.py, memory.py, memory_packet.json, memory.txt, TRY.md  
**Priority:** highest

**FOUR-49 | Modulus 108 is sharp for both weighted questions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM seven-trit words and raw second difference H. Least m such that H mod m determines either score 2w₁+w₃ or w₁+2w₃ individually, both, or the first three trits is 108. Every m=1..107 has local collision witnesses, no control_outcome returned.  
**Artifacts:** CURVATURE.md Why 108, wheel.py, wheel.txt, wheel_prefix.json, wheel_both.json, wheel_first.json, wheel_third.json  
**Priority:** highest

**FOUR-50 | Live 108-position recovery of earlier answers**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM retrospective prefix readings with retained gains yield H mod108 of 48 and 3. All four weighted totals recovered using two new measurements per word, no further inference.  
**Artifacts:** wheel.py, wheel_live.txt, wheel_live.err, wheel.md (paths FOUR_PREFIX0_5, FOUR_PREFIX0_6, FOUR_PREFIX1_5, FOUR_PREFIX1_6), FOUR_Y.ledger.json for FOUR_Y_0..3 · Native evidence FOUR_PREFIX0_5 wheel/FOUR_PREFIX0_5.return.json, FOUR_PREFIX0_6 wheel/FOUR_PREFIX0_6.return.json, FOUR_PREFIX1_5 wheel/FOUR_PREFIX1_5.return.json, FOUR_PREFIX1_6 wheel/FOUR_PREFIX1_6.return.json  
**Priority:** highest

**FOUR-46 | Second difference retains a complete word under drift**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM centered unit-support gains of consecutive prefixes with arbitrary common affine drift. H=16A_n+d²−b²+2·3^n(b−3d). H mod (20·3^n) suffices and 20 is least among multipliers divisible by 4. All lengths 2..11 checked locally.  
**Artifacts:** CURVATURE.md, curvature.py, curvature.txt, append.py, trit.py, delta/case0.json, delta/case1.json  
**Priority:** highest

**FOUR-45 | One-step exact erasure**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calibrated successive prefix work gains at unit supports. D=L_(n+1)−L_n for n≥1 recovers all except the previous last trit, exactly three possibilities. D mod8 identifies the newest trit. Known-zero continuations split two live histories.  
**Artifacts:** CURVATURE.md, append.py, append.txt, append_live.txt, append_live.err, append.md (paths FOUR_APPEND0, FOUR_APPEND1), five/FOUR_FIVE0.return.json, five/FOUR_FIVE1.return.json, differences.py, differences.txt, vector.py · Native evidence FOUR_APPEND0 append/FOUR_APPEND0.return.json, FOUR_APPEND1 append/FOUR_APPEND1.return.json  
**Priority:** highest

**FOUR-48 | Live gain stream replay**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM two 29-trit records recovered from prior residue and full difference. Separate second-difference replay recovers all prefixes of both.  
**Artifacts:** differences.py, differences.txt, differences_live.txt, differences_live.err, delta.md (paths FOUR_DELTA0_0, FOUR_DELTA0_1, FOUR_DELTA1_0, FOUR_DELTA1_1), append.md, optimal.txt, curvature.txt, catalog.py · Native evidence FOUR_DELTA0_0 delta/FOUR_DELTA0_0.return.json, FOUR_DELTA0_1 delta/FOUR_DELTA0_1.return.json, FOUR_DELTA1_0 delta/FOUR_DELTA1_0.return.json, FOUR_DELTA1_1 delta/FOUR_DELTA1_1.return.json  
**Priority:** highest

**FOUR-36 | Lossless four-bit receiver input**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM seven-trit questions 2w₁+w₃ and w₁+2w₃, fixed public table, increasing occupancy order. Fifteen different list pairs, four measurement bits suffice and three cannot. All 4374 projected lists matched offline.  
**Artifacts:** prompts.py, prompts.txt, prompt_book.json, transport.py, transport.txt, demo.py, demo_full.py, simulator.py, TRY.md  
**Priority:** highest

**FOUR-44 | Compact receiver acting on packets 11 and 13**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM local SAMcalc meter and four live Qwen calls on weighted questions, packets 11 and 13 gave stop at 1 and reread for 2. No live service dependency.  
**Artifacts:** demo.py, prompt_book.json, FOUR_PACKET.ledger.json (paths), TRY.md, number_inference.py, direct.py, ordinal.py  
**Priority:** highest

**FOUR-51 | Portable replay and live example**  
**Status:** Unconditional  
**Summary & key equation(s):** Software, SAMcalc and Qwen adapters. Clean extraction matched all 411 manifest entries and replayed eight ordinal and four repaired weighted cases. Portable native paths use TRIT_NATIVE_RETURNS.  
**Artifacts:** TritRelay.tar.gz, archive.txt, demo.sha256, pack.py, portable/relay.py, portable/vector.py, TRY.md, verified/checks.txt, verified/replay.txt, verified/wheel.txt, verified/memory.txt, verified/packet.json  
**Priority:** highest

**FOUR-25 | Minimal memory depends on the question**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unscaled gain, finite rational sources for general characterization. Exact stop memory for all coordinate subsets is the variation mask, for integer linear scores the difference span, and with determined values the affine hull. Seven trits give 7,11,2127 states.  
**Artifacts:** LINEAR.md, taxonomy.py, taxonomy.txt, seven.json, ambiguity.py, trit.py  
**Priority:** highest

**FOUR-26 | Five hidden linear decision classes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM n=7 mask 1111111 contains five difference spans. Native receipt indices 0 and 3 decode different spans at L=−1750 and 802, three container bits each.  
**Artifacts:** LINEAR.md, custody.py, custody_base.py, bridge.py, seven.json, custody.txt, custody.paths (all task and return paths for FOUR_SPANS, FOUR_CLASS0, FOUR_CLASS0_D, FOUR_CLASS1, FOUR_CLASS1_D) · Native evidence FOUR_CLASS0 custody/FOUR_CLASS0/return.json, FOUR_CLASS0_D custody/FOUR_CLASS0_D/return.json, FOUR_CLASS1 custody/FOUR_CLASS1/return.json, FOUR_CLASS1_D custody/FOUR_CLASS1_D/return.json, FOUR_SPANS custody/FOUR_SPANS/return.json  
**Priority:** highest

**FOUR-19 | Exact ambiguity census and crossed questions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unscaled work gain has ≤floor(n/4)+1 compatible words via h≡−L mod4. Exhaustive n=1..11, seven triples at n=11. At n=7 two classes of three pairs each agree only at the fourth or sixth trit.  
**Artifacts:** ambiguity.py, ambiguity.txt, cases.py, masks.txt, REPORT.md Which ambiguity matters  
**Priority:** highest

**FOUR-37 | Unique first six-way ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unscaled unit-support work gain, n=27..29 fivefold counts 214,421,5797 and none larger. No sixfold at 30, exactly one at 31 with L=−687793148653774. All six recover locally from sparse two-position rational probe.  
**Artifacts:** SPARSE.md, rare_split.py, rare_split.txt, rare_split.err, rare.py, census.py, six.py, six.txt, six.err, six31.py, six31.txt, six31.err, witness31.py, witness31.txt, sparse.py  
**Priority:** highest

**FOUR-32 | One-call sparse rational memory**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM balanced words n≥1, P=3^r>floor(n/4), unit supports. z=x+p/(2P) recovers old L and word through L−u/P. Absolute gain error <1/(4P) suffices with nearest-grid rounding. FOUR_FRAC recovered 26 trits.  
**Artifacts:** SPARSE.md, sparse.py, sparse.txt, sparse.err, frac.txt, frac.err, sparse.md, sparse/FOUR_FRAC.return.json (FOUR_FRAC), ambiguity.py, vector.py, trit.py · Native evidence FOUR_FRAC sparse/FOUR_FRAC.return.json  
**Priority:** highest

**FOUR-31 | Five live histories, two-position optimal repair**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unit supports n=26 L=−2544719509808. Five equal gains split with coefficients perturbed at positions 1 and 2, one position impossible. 122 separating pairs.  
**Artifacts:** SPARSE.md, five.py, five.txt, vector.py, catalog.py, five.md (paths FOUR_FIVE0, FOUR_FIVE1, FOUR_FIVE2, FOUR_FIVE3, FOUR_FIVE4 and corresponding _D) · Native evidence FOUR_FIVE0 five/FOUR_FIVE0.return.json, FOUR_FIVE0_D five/FOUR_FIVE0_D.return.json, FOUR_FIVE1 five/FOUR_FIVE1.return.json, FOUR_FIVE1_D five/FOUR_FIVE1_D.return.json, FOUR_FIVE2 five/FOUR_FIVE2.return.json, FOUR_FIVE2_D five/FOUR_FIVE2_D.return.json, FOUR_FIVE3 five/FOUR_FIVE3.return.json, FOUR_FIVE3_D five/FOUR_FIVE3_D.return.json, FOUR_FIVE4 five/FOUR_FIVE4.return.json, FOUR_FIVE4_D five/FOUR_FIVE4_D.return.json  
**Priority:** highest

**FOUR-30 | Six-step spacing fails, first fivefold at 26**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unscaled unit-support work gain has no fivefold class through 25, including predicted 23, 110 at 26, no larger there. Local extrapolation control has no control_outcome returned. Extreme split reduced measured n=26 time 133.686 to 2.598 s.  
**Artifacts:** SPARSE.md, census.py, census.txt, rare.py, rare.txt, rare.err, rare_fast.py, rare_fast.txt, rare_fast.err, rare_split.py, rare_split.txt, rare_split.err  
**Priority:** highest

**FOUR-18 | All-length parity repair**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM balanced trits n≥1 at unit supports, k=floor(n/4)+1 recovers h=(L+2k(L mod2)) mod4k, hence A. Local all through n=10 and three live words through length 32 recovered by both probes.  
**Artifacts:** REPORT.md Parity repair, vector.py, repair.py, repair.txt, repair_check.txt, trit.py, catalog.py, repair.md (paths FOUR_W0_1, FOUR_W1_1, FOUR_W2_1, FOUR_W0_2, FOUR_W1_2, FOUR_W2_2) · Native evidence FOUR_W0_1 repair/FOUR_W0_1.return.json, FOUR_W0_2 repair/FOUR_W0_2.return.json, FOUR_W1_1 repair/FOUR_W1_1.return.json, FOUR_W1_2 repair/FOUR_W1_2.return.json, FOUR_W2_1 repair/FOUR_W2_1.return.json, FOUR_W2_2 repair/FOUR_W2_2.return.json  
**Priority:** highest

**FOUR-16 | Balanced memory without occupancy metadata**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unit supports and ordinary ternary weights give strict L=h−2T gaps 1 and 3 equally often, all n≥1. Complete inversion through n=12.  
**Artifacts:** REPORT.md A whole trit memory, trit.py, trit.txt, ducklocal/calculator/samcalc_v3_0.py  
**Priority:** highest

**FOUR-11 | One scalar and optimal order of probe length**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unit supports, one fixed Gaussian integer probe, Gaussian integers in disk |y|²≤B, no other metadata. Exact gain suffices with |x|=Θ(B) and requires Ω(B). All 31417 points at B=10000 recovered locally.  
**Artifacts:** ONE_SHOT.md, compact.py, compact.txt, blind.py, lattice.py, turns.py, relay.py, ducklocal/calculator/samcalc_v3_0.py  
**Priority:** highest

**FOUR-15 | Live broadcast without individual radius**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM B=10000 four exact recoveries from one gain each. Neighboring raw gains differ by 1/2.  
**Artifacts:** broadcast.py, broadcast.txt, compact.py, catalog.py, broadcast.md (paths FOUR_B0, FOUR_B1, FOUR_B2, FOUR_B3) · Native evidence FOUR_B0 broadcast/FOUR_B0.return.json, FOUR_B1 broadcast/FOUR_B1.return.json, FOUR_B2 broadcast/FOUR_B2.return.json, FOUR_B3 broadcast/FOUR_B3.return.json  
**Priority:** highest

**FOUR-08 | Sharp Gaussian recovery radius**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian integer source, known primitive nonzero integer probe x, X=|x|², unit supports, known Y and exact gain. First ambiguity X for odd X, X/2 otherwise. All fibers checked for x=(n,1), n=1..40, Y≤X.  
**Artifacts:** REPORT.md First ambiguity theorem, lattice.py, lattice.txt, turns.py, relay.py, ducklocal/calculator/samcalc_v3_0.py  
**Priority:** highest

**FOUR-09 | Live recovery past the prior modular collision**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exact gain and x=(20,1) separate Y=360 antipodes. Y=401 tie resolved by Jx.  
**Artifacts:** exhibit.py, exhibit.txt, lattice.py, catalog.py, exhibit.md (paths FOUR_L0, FOUR_L1, FOUR_L2, FOUR_L2_A, FOUR_L3, FOUR_L3_A), ../../reading/05_REPORT.md lines 128–139 · Native evidence FOUR_L0 exhibit/FOUR_L0.return.json, FOUR_L1 exhibit/FOUR_L1.return.json, FOUR_L2 exhibit/FOUR_L2.return.json, FOUR_L2_A exhibit/FOUR_L2_A.return.json, FOUR_L3 exhibit/FOUR_L3.return.json, FOUR_L3_A exhibit/FOUR_L3_A.return.json  
**Priority:** highest

**FOUR-05 | Full scalar collision and directional correction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM signed energy at x=(3,4), unit supports yields identical 25 for (13,4),(−7,4), opposite gains 135,15. For any positive supports gain(y)−gain(−y)=−4x·y/(a+b).  
**Artifacts:** REPORT.md A single bit, collision.py, catalog.py, collision.md lists exact paths for FOUR_EQ0_0, FOUR_EQ0_1, FOUR_EQ1_0, FOUR_EQ1_1 · Native evidence FOUR_EQ0_0 collision/FOUR_EQ0_0.return.json, FOUR_EQ0_1 collision/FOUR_EQ0_1.return.json, FOUR_EQ1_0 collision/FOUR_EQ1_0.return.json, FOUR_EQ1_1 collision/FOUR_EQ1_1.return.json  
**Priority:** highest

**FOUR-40 | Digit 3 despite changing weighted request**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM two weighted questions using seven-trit words, live. Reader always chose 3 under digit grammar 13 or 31. All 8 conditional equality decisions matched, 4/8 full. No control_outcome returned.  
**Artifacts:** FOUR_X.ledger.json (paths and keys FOUR_X_0..7, FOUR_X_0_P, FOUR_X_2_P, FOUR_X_4_P, FOUR_X_6_P), cross.py, cross_cases.py, cross_input.json, cross_truth.json, cross.sha256, cross_judge.py, cross_scores.txt, pipeline.py, batch.sh, batch.log, batch_review.py, batch_review.txt · Native evidence FOUR_X_0 FOUR_X/0/FOUR_X_0.return.json, FOUR_X_0_P FOUR_X/0/FOUR_X_0_P.return.json, FOUR_X_1 FOUR_X/1/FOUR_X_1.return.json, FOUR_X_2 FOUR_X/2/FOUR_X_2.return.json, FOUR_X_2_P FOUR_X/2/FOUR_X_2_P.return.json, FOUR_X_3 FOUR_X/3/FOUR_X_3.return.json, FOUR_X_4 FOUR_X/4/FOUR_X_4.return.json, FOUR_X_4_P FOUR_X/4/FOUR_X_4_P.return.json, FOUR_X_5 FOUR_X/5/FOUR_X_5.return.json, FOUR_X_6 FOUR_X/6/FOUR_X_6.return.json, FOUR_X_6_P FOUR_X/6/FOUR_X_6_P.return.json, FOUR_X_7 FOUR_X/7/FOUR_X_7.return.json  
**Priority:** high

**FOUR-21 | First live crossed language trial**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM seven-trit local Qwen roles. 2/8 complete, 5/8 values, 4/8 positions, 4/8 budgets. PR ×4 then MS ×4. Menu control had no control_outcome returned.  
**Artifacts:** inquiry.py, inquiry.sha256, judge.py, judged.txt, inquiry.log, resources.txt, summarize.py, FOUR_I.ledger.json lists all paths and keys FOUR_I_0 through FOUR_I_7 and FOUR_I_0_P through FOUR_I_3_P, stimuli.json, truth.json, ambiguity.py, repair.py, vector.py, ducklocal/inference.py · Native evidence FOUR_I_0 FOUR_I/0/FOUR_I_0.return.json, FOUR_I_0_P FOUR_I/0/FOUR_I_0_P.return.json, FOUR_I_1 FOUR_I/1/FOUR_I_1.return.json, FOUR_I_1_P FOUR_I/1/FOUR_I_1_P.return.json, FOUR_I_2 FOUR_I/2/FOUR_I_2.return.json, FOUR_I_2_P FOUR_I/2/FOUR_I_2_P.return.json, FOUR_I_3 FOUR_I/3/FOUR_I_3.return.json, FOUR_I_3_P FOUR_I/3/FOUR_I_3_P.return.json, FOUR_I_4 FOUR_I/4/FOUR_I_4.return.json, FOUR_I_5 FOUR_I/5/FOUR_I_5.return.json, FOUR_I_6 FOUR_I/6/FOUR_I_6.return.json, FOUR_I_7 FOUR_I/7/FOUR_I_7.return.json  
**Priority:** high

**FOUR-43 | Fresh offline phrasing and negative answers**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM standalone local meter with live Qwen on fresh fourth and penultimate requests, including trit −1. All 4 matched position, cost and answer, eight inference calls.  
**Artifacts:** fresh.py, fresh.txt, fresh.err, ordinal.py, demo.py, FOUR_LOCAL.ledger.json (all paths), direct.py, number_inference.py  
**Priority:** high

**FOUR-22 | Direct response pilot**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM retained observations, six new local calls matched 2 ordinal and 4 equality tasks. Software maps equality to stop.  
**Artifacts:** pilot.py, pilot.txt, pilot.ledger.json, direct.py, direct.sha256, number_inference.py, FOUR_I/{0,1,4,5}/message.json, FOUR_I/2/message.json, summarize.py  
**Priority:** high

**FOUR-35 | Retargeting two weighted questions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM seven-trit unscaled gain, scores 2w₁+w₃ and w₁+2w₃. All 2127 readings give four stop policies, 14 answer-or-read policies. Exact for each specified retrieval task.  
**Artifacts:** packet.py, packet.txt, codebook.json, cross.py, ambiguity.py, REPORT.md Four bits  
**Priority:** high

**FOUR-27 | Ideal action census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM seven trits, simulation of both linear requests for each word, ideal actions. Among 4374 outcomes, 4134 unique, 42 partially determined and 198 rereads. All totals matched.  
**Artifacts:** simulator.py, simulation.txt, demo.py, cross.py, ambiguity.py, repair.py, trit.py, ducklocal/calculator/samcalc_v3_0.py  
**Priority:** high

**FOUR-29 | Full ambiguity census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unit-support unscaled work-gain histogram through n=20. First multiplicities 2,3,4 at 5,11,17. Maximum drops at 19. Complete n=20 census covers 3486784401 words.  
**Artifacts:** SPARSE.md, census.py, census_small.txt, census.txt, census.err, ambiguity.py, trit.py, ducklocal/calculator/samcalc_v3_0.py  
**Priority:** high

**FOUR-33 | Sharp scalar error boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM n=26, P=9 sparse rational probe, unit supports. Gain perturbations below 1/36 uniformly correctable by nearest-grid rounding. At 1/36 two compatible sources can coincide at the midpoint. Local calculation, no control_outcome returned.  
**Artifacts:** SPARSE.md Sharp error boundary, margin.py, margin.txt, sparse.py, five/case1.json, five/case3.json  
**Priority:** high

**FOUR-17 | Work gain collision**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM raw work weights first collide at n=5 (L=−125, gain −8217). n=12 has 18565 excess words. Local control, no control_outcome returned.  
**Artifacts:** trit.py, trit.txt, vector.py, repair.py, repair.txt, repair.md (paths FOUR_W0_0, FOUR_W1_0, FOUR_W2_0) · Native evidence FOUR_W0_0 repair/FOUR_W0_0.return.json, FOUR_W1_0 repair/FOUR_W1_0.return.json, FOUR_W2_0 repair/FOUR_W2_0.return.json  
**Priority:** high

**FOUR-23 | Directional live paired decisions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM eight live Gaussian questions, 6/8 observer, 4/8 receiver given actual polarity, 3/8 complete. No action switches within pairs.  
**Artifacts:** relay.py, score.py, scores.txt, run.sh, run.log, freeze.sha256, summarize.py, FOUR_R.ledger.json (paths and keys FOUR_R_0 through FOUR_R_7 and corresponding _END), ducklocal/inference.py, ducklocal/calculator/samcalc_v3_0.py · Native evidence FOUR_R_0 FOUR_R/0/FOUR_R_0.return.json, FOUR_R_0_END FOUR_R/0/FOUR_R_0_END.return.json, FOUR_R_1 FOUR_R/1/FOUR_R_1.return.json, FOUR_R_1_END FOUR_R/1/FOUR_R_1_END.return.json, FOUR_R_2 FOUR_R/2/FOUR_R_2.return.json, FOUR_R_2_END FOUR_R/2/FOUR_R_2_END.return.json, FOUR_R_3 FOUR_R/3/FOUR_R_3.return.json, FOUR_R_3_END FOUR_R/3/FOUR_R_3_END.return.json, FOUR_R_4 FOUR_R/4/FOUR_R_4.return.json, FOUR_R_4_END FOUR_R/4/FOUR_R_4_END.return.json, FOUR_R_5 FOUR_R/5/FOUR_R_5.return.json, FOUR_R_5_END FOUR_R/5/FOUR_R_5_END.return.json, FOUR_R_6 FOUR_R/6/FOUR_R_6.return.json, FOUR_R_6_END FOUR_R/6/FOUR_R_6_END.return.json, FOUR_R_7 FOUR_R/7/FOUR_R_7.return.json, FOUR_R_7_END FOUR_R/7/FOUR_R_7_END.return.json  
**Priority:** high

**FOUR-24 | Reversed actions and erasure**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM new inference on retained observations. Reversal changed 6/8 decisions, still 4/8 correct. Erasure yielded 0/4 insufficient information selections. No control_outcome returned.  
**Artifacts:** controls.py, compare.py, comparisons.txt, relay.py, run.sh, run.log, FOUR_R.ledger.json, freeze.sha256  
**Priority:** high

**FOUR-03 | Handoff cost**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM equal energies at unit support with nonzero dot product and uniform hidden sign. Fixed goal and correct transform require one bit for exact choice, instruction plus energies alone yields at most 1/2.  
**Artifacts:** REPORT.md Handoff design, validate.py, relay.py  
**Priority:** high

**FOUR-01 | Equal-energy directional gain**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM signed energy, unit supports and equal squared norms imply gain = −x·y. Live (3,4),(4,3) gives −24.  
**Artifacts:** REPORT.md opening, probe.json, probe.submitted.json, FOUR_CAL in cal.json · Native evidence FOUR_CAL cal.json  
**Priority:** high

**FOUR-02 | Perpendicular tie**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local design control, no control_outcome returned. FOUR_TIE completed with gain 0 and positive_gain=false for (3,4),(4,−3). A conjugated trial using (4,3) would lose the decision.  
**Artifacts:** validate.py, relay.py, tie/FOUR_TIE.json, tie/FOUR_TIE.submitted.json, tie/FOUR_TIE.log, tie/FOUR_TIE.show, tie/FOUR_TIE.return.json (FOUR_TIE) · Native evidence FOUR_TIE tie/FOUR_TIE.return.json  
**Priority:** high

**FOUR-04 | Gain polarity loses orientation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM unit supports x=(3,4), opposite y pairs give (15,81), (−15,−9), (0,0). Local comparison, no control_outcome returned.  
**Artifacts:** offset.py, catalog.py, offset.md lists every task and return for FOUR_OFF0_0, FOUR_OFF0_1, FOUR_OFF1_0, FOUR_OFF1_1, FOUR_OFF2_0, FOUR_OFF2_1 · Native evidence FOUR_OFF0_0 offset/FOUR_OFF0_0.return.json, FOUR_OFF0_1 offset/FOUR_OFF0_1.return.json, FOUR_OFF1_0 offset/FOUR_OFF1_0.return.json, FOUR_OFF1_1 offset/FOUR_OFF1_1.return.json, FOUR_OFF2_0 offset/FOUR_OFF2_0.return.json, FOUR_OFF2_1 offset/FOUR_OFF2_1.return.json  
**Priority:** high

**FOUR-06 | Four-turn measurement law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian unit supports. Centered doubled scores satisfy c²+d²=4XY. A first-axis strict win stops the search. Otherwise one further reading suffices and can be necessary.  
**Artifacts:** REPORT.md Four possible turns, turns.py, turns.md (full paths FOUR_Q0_0, FOUR_Q1_0/1, FOUR_Q2_0/1, FOUR_Q3_0/1, FOUR_Q4_0, FOUR_Q5_0, FOUR_Q6_0/1, FOUR_Q7_0/1), catalog.py · Native evidence FOUR_Q0_0 turns/FOUR_Q0_0.return.json, FOUR_Q1_0 turns/FOUR_Q1_0.return.json, FOUR_Q1_1 turns/FOUR_Q1_1.return.json, FOUR_Q2_0 turns/FOUR_Q2_0.return.json, FOUR_Q2_1 turns/FOUR_Q2_1.return.json, FOUR_Q3_0 turns/FOUR_Q3_0.return.json, FOUR_Q3_1 turns/FOUR_Q3_1.return.json, FOUR_Q4_0 turns/FOUR_Q4_0.return.json, FOUR_Q5_0 turns/FOUR_Q5_0.return.json, FOUR_Q6_0 turns/FOUR_Q6_0.return.json, FOUR_Q6_1 turns/FOUR_Q6_1.return.json, FOUR_Q7_0 turns/FOUR_Q7_0.return.json, FOUR_Q7_1 turns/FOUR_Q7_1.return.json  
**Priority:** high

**FOUR-14 | Exact finite probe minima**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer disk one scalar, 20 listed bounds. Minimum squared length at B=400 is 292240, achieved by (396,368).  
**Artifacts:** optimize.py, optimize.txt, blind.py, ONE_SHOT.md Finite optimization  
**Priority:** high

**FOUR-53 | Calls, runtime and native returns**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM engineering. 102 fresh local model calls across eight ledgers, 6159 prompt tokens, 102 generated, 545.0992 s adapter time. All 128 native tasks completed, 123 signed energy and five custody, no control_outcome returned.  
**Artifacts:** native_ledger.json (all 128 keys and return paths), provenance.py, accounting.py, accounting.txt, summarize.py, FOUR_I.ledger.json, FOUR_R.ledger.json, FOUR_X.ledger.json, FOUR_D.ledger.json, FOUR_Y.ledger.json, FOUR_PACKET.ledger.json, FOUR_LOCAL.ledger.json, pilot.ledger.json, resources.txt  
**Priority:** high

**FOUR-07 | Tie order assertion and recovery**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM 13 live measurements, last tie unsorted [2,1] tripped local assertion. Sorted replay 8/8 matched all maximizing sets, no control_outcome returned.  
**Artifacts:** turns_first.py, turns.txt, turns.py, replay.py, replay.txt, turns.md including FOUR_Q7_0 and FOUR_Q7_1  
**Priority:** medium

**FOUR-10 | Radius residue repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM first probe at B=8 had primitive norm 5, losing a sign. Corrected x=m p gives Y=(2g+|x|²) mod 2m when 2m>B and odd primitive norm exceeds B. No control_outcome returned.  
**Artifacts:** blind_first.py, blind_first.txt, blind.py, blind.txt, lattice.py, REPORT.md The radius can disappear too  
**Priority:** medium

**FOUR-13 | Probe search pruning fault**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM invalid midpoint pruning skipped valid integer centers at 18 of 20 tested bounds. Superseded by FOUR-14. No control_outcome returned.  
**Artifacts:** optimize_first.py, optimize_first.txt, optimize.py, optimize.txt, ONE_SHOT.md  
**Priority:** medium

**FOUR-20 | Pre-inference case confound removed**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM initial crossed stop cases always returned −1. Replaced before inference by 0 and 1 in both branches. No control_outcome returned.  
**Artifacts:** initial/cases.py, initial/masks.txt, initial/stimuli.json, initial/truth.json, initial/inquiry.sha256, cases.py, masks.txt, stimuli.json, truth.json, inquiry.sha256  
**Priority:** medium

**FOUR-28 | Follow-up edge omitted from native return field**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM task provenance. Submitted because=[FOUR_I_0], completed FOUR_I_0_P return because=[]. Replay checks the submission.  
**Artifacts:** FOUR_I/0/FOUR_I_0_P.submitted.json, FOUR_I/0/FOUR_I_0_P.return.json, demo.py  
**Priority:** medium

**FOUR-41 | Scoring correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, engineering. A wildcard in the scorer generation replaced the truth variable. NameError after all 32 batch calls. Corrected path and scored saved records, no inference rerun. No control_outcome returned.  
**Artifacts:** cross_judge_first.py (original hashed as cross_judge.py in cross.sha256), cross_judge.py, batch.log, cross_scores.txt, batch_review.txt, cross_truth.json  
**Priority:** medium

**FOUR-55 | Scope remaining after retests**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM larger weighted vocabularies and second four cases under the new Y/N reader remain unmeasured. First sevenfold ambiguity and recovery with missing or reordered writes remain open.  
**Artifacts:** REPORT.md Accounting and open items, cross_input.json, yes.py, CURVATURE.md, SPARSE.md, six31.txt  
**Priority:** medium

**FOUR-12 | Centering validation repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM first decoder rejected at B=0 because distance squared equals L+|x|². Corrected in FOUR-11. No control_outcome returned.  
**Artifacts:** compact_first.py, compact.py, compact.txt, REPORT.md The radius can disappear too  
**Priority:** low

**FOUR-34 | Batch orchestration simulation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, engineering. Simulated fixed-first roles and local SAMcalc meters reached all 16 batch endpoints. No model or SLC calls and no control_outcome returned.  
**Artifacts:** dry.py, dry.log, dry.paths, pipeline.py, simulator.py, cross.py, direct.py  
**Priority:** low

**FOUR-38 | Installation menu and invocation recovery**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM engineering. Workspace capability wrapper referenced a missing script. Installation CURRENT_REVISION/capability_menu.py --context Duck and ./sam duck capabilities returned the menu of 254 operations. An initial relay.py invocation without a key raised IndexError and now prints usage. No native control_outcome returned.  
**Artifacts:** REPORT.md opening, READING_NOTES.md, relay.py, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md  
**Priority:** low

**FOUR-52 | Earlier packaging stages**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Software. Initial 349-entry extraction passed but used a fixed directory depth. Portable 345-entry and 387-entry stages preceded FOUR-51. No control_outcome returned.  
**Artifacts:** archive_initial.txt, archive_pre_memory.txt, archive_pre_wheel.txt, release_test/checks.txt, release_test/replay.txt, clean/checks.txt, clean/replay.txt, final_test/checks.txt, final_test/replay.txt, final_test/memory.txt, final_test/packet.json  
**Priority:** low

**FOUR-54 | Evidence pointers and handoff reconciliation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Software. Earlier ledger selected 42 duplicate extracted paths. Final ledger excludes extraction copies and links original records. No control_outcome returned.  
**Artifacts:** ledger_with_copies.json, native_ledger.json, provenance.py, overview.py, reconcile.py, index_order.py, outbox.jsonl, READING_NOTES.md, lead.md, body.md, curvature_report.md, REPORT.md  
**Priority:** low
