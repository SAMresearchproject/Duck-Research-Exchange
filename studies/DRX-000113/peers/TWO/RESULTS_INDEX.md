**TWO-01 | First entropy loses a guess**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase, uniform eight-word assignment, two adaptive readings. Prefix 5 wins entropy but scores 7 versus 8 for 1–3. Seed 113 draw four. V sums optimal cell scores.
**Artifacts:** worker.py, find.py, assignment.json, demo.json, demo.rows.json, REPORT.md, outbox.jsonl, ../../reading/30_samcalc_v3_0.py L1374–1392
**Priority:** highest

**TWO-05 | Objective disagreement at a quiet root**
**Status:** Unconditional
**Summary & key equation(s):** SAM F2 uniform min14, greedy and leaf-optimal 2 give 10, transcript entropy selects 1 or 5 with 9. Live bounds agree in 1.07 s, no control_outcome returned.
**Artifacts:** caseF2_1199.json, shrink.py, shrink.log, min14.json, min15.json, min16.json, min17.json, min18.json, min19.json, min20.json, min21.json, min22.json, min23.json, min24.json, min25.json, objectives.py, worker.py, frontier_live.py, front.log, front.bounds.json, bridge.py, certify.py TWO_FRONT_1 measurements/TWO_FRONT_1/admission.txt, measurements/TWO_FRONT_1/message.json, measurements/TWO_FRONT_1/return.json, measurements/TWO_FRONT_1/task.json, measurements/TWO_FRONT_1/task.submitted.json TWO_FRONT_2 measurements/TWO_FRONT_2/admission.txt, measurements/TWO_FRONT_2/message.json, measurements/TWO_FRONT_2/return.json, measurements/TWO_FRONT_2/task.json, measurements/TWO_FRONT_2/task.submitted.json TWO_FRONT_3 measurements/TWO_FRONT_3/admission.txt, measurements/TWO_FRONT_3/message.json, measurements/TWO_FRONT_3/return.json, measurements/TWO_FRONT_3/task.json, measurements/TWO_FRONT_3/task.submitted.json TWO_FRONT_4 measurements/TWO_FRONT_4/admission.txt, measurements/TWO_FRONT_4/message.json, measurements/TWO_FRONT_4/return.json, measurements/TWO_FRONT_4/task.json, measurements/TWO_FRONT_4/task.submitted.json TWO_FRONT_5 measurements/TWO_FRONT_5/admission.txt, measurements/TWO_FRONT_5/message.json, measurements/TWO_FRONT_5/return.json, measurements/TWO_FRONT_5/task.json, measurements/TWO_FRONT_5/task.submitted.json
**Priority:** highest

**TWO-06 | Sharp deficit boundary**
**Status:** Unconditional
**Summary & key equation(s):** Information theory, uniform finite deterministic policies. Strict entropy loss d requires 4^(e+d)<(e+1)^(e+1), e=N−L. Four unavoidable errors suffice in SAM.
**Artifacts:** REPORT.md § A sharp boundary for agreement, min14.json, objectives.py, outbox.jsonl
**Priority:** highest

**TWO-12 | Binary depth-two sharp minimum**
**Status:** Unconditional
**Summary & key equation(s):** SAM and binary decision theory. Uniform finite words, arbitrary binary probes, two readings. Any entropy-optimal policy loss requires N>=13 and width>=4. Distinct signatures exclude loss. Sole minimum mass pattern 4,4,3,1,1.
**Artifacts:** REPORT.md § Exact minimum, binary4.py, binary4.log, axis4.json, worker.py, objectives.py, outbox.jsonl
**Priority:** highest

**TWO-13 | Four-trit realization**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis N=13, optimum entropy 4,4,5 vs maximum correct 1,1,4,7. Live entropy intervals agree. No control_outcome returned.
**Artifacts:** axis4.json, binary4.log, binary4.py, axis_live.log, axis_live.py, axis.bounds.json, bridge.py, certify.py, objectives.py, worker.py TWO_AXIS_1 measurements/TWO_AXIS_1/admission.txt, measurements/TWO_AXIS_1/message.json, measurements/TWO_AXIS_1/return.json, measurements/TWO_AXIS_1/task.json, measurements/TWO_AXIS_1/task.submitted.json TWO_AXIS_3 measurements/TWO_AXIS_3/admission.txt, measurements/TWO_AXIS_3/message.json, measurements/TWO_AXIS_3/return.json, measurements/TWO_AXIS_3/task.json, measurements/TWO_AXIS_3/task.submitted.json TWO_AXIS_4 measurements/TWO_AXIS_4/admission.txt, measurements/TWO_AXIS_4/message.json, measurements/TWO_AXIS_4/return.json, measurements/TWO_AXIS_4/task.json, measurements/TWO_AXIS_4/task.submitted.json
**Priority:** highest

**TWO-17 | All depths with distinct binary signatures**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform words and unrestricted adaptive binary prefix probes. h>=3 product family entropy-best count 7·2^(h−3), unrestricted 8·2^(h−3). Finite check h=3..11.
**Artifacts:** REPORT.md § A discovery after a quiet sample, lift.py, lift.log, private.py, private.json, distinct.py, worker.py, lab.py, outbox.jsonl
**Priority:** highest

**TWO-18 | Star versus private square**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis 14 distinct words width12. Prefix 8 costs 746496 for seven guesses, 9 costs 823543 for eight. Star sizes 4..17 first switch 8. Native entropy separated five histograms, no control_outcome returned.
**Artifacts:** private.bounds.json, private.json, private.log, private.py, private_live.log, private_live.py, witnesses.py, lab.py, worker.py, distinct.py, bridge.py, certify.py TWO_PRIVATE_1 measurements/TWO_PRIVATE_1/admission.txt, measurements/TWO_PRIVATE_1/message.json, measurements/TWO_PRIVATE_1/return.json, measurements/TWO_PRIVATE_1/task.json, measurements/TWO_PRIVATE_1/task.submitted.json TWO_PRIVATE_10 measurements/TWO_PRIVATE_10/admission.txt, measurements/TWO_PRIVATE_10/message.json, measurements/TWO_PRIVATE_10/return.json, measurements/TWO_PRIVATE_10/task.json, measurements/TWO_PRIVATE_10/task.submitted.json TWO_PRIVATE_12 measurements/TWO_PRIVATE_12/admission.txt, measurements/TWO_PRIVATE_12/message.json, measurements/TWO_PRIVATE_12/return.json, measurements/TWO_PRIVATE_12/task.json, measurements/TWO_PRIVATE_12/task.submitted.json TWO_PRIVATE_8 measurements/TWO_PRIVATE_8/admission.txt, measurements/TWO_PRIVATE_8/message.json, measurements/TWO_PRIVATE_8/return.json, measurements/TWO_PRIVATE_8/task.json, measurements/TWO_PRIVATE_8/task.submitted.json TWO_PRIVATE_9 measurements/TWO_PRIVATE_9/admission.txt, measurements/TWO_PRIVATE_9/message.json, measurements/TWO_PRIVATE_9/return.json, measurements/TWO_PRIVATE_9/task.json, measurements/TWO_PRIVATE_9/task.submitted.json
**Priority:** highest

**TWO-22 | Changed question replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM fixed first 500000 draws. 4430 policy conflicts, 2510 strict incl 378 quiet. 229724 strict exclusions by e≤3. Replay 194.84 s.
**Artifacts:** shadow.json, shadow.log, shadow.py, plan.json, lab.py, worker.py, sweep/events.jsonl, outbox.jsonl
**Priority:** highest

**TWO-26 | No constant fraction survives**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis uniform distinct signatures, any h>=9 growing width. Entropy-optimal count exactly 1+h(h+1)/2 vs 2^h. Ratio tends to zero.
**Artifacts:** REPORT.md § No constant fraction survives in general, rare.py, outbox.jsonl, ../../reading/30_samcalc_v3_0.py L1100 and L1374–1392
**Priority:** highest

**TWO-27 | Symmetry recurrence and direct check**
**Status:** Unconditional
**Summary & key equation(s):** SAM selector groups. Depth 3,4,5 with M=6,19,128 give 7,11,16 vs 8,16,32. Direct depths 3,4 checked 2188 and 1838051 states.
**Artifacts:** rare.log, rare.py, rare3.json, rare4.json, rarecheck.log, rarecheck.py, worker.py, distinct.py, lab.py, outbox.jsonl
**Priority:** highest

**TWO-28 | Minimal witness set for monotone maxima**
**Status:** Unconditional
**Summary & key equation(s):** Finite decision theory. For strict losses per mode/depth and the five declared metrics, one per Pareto maximum is necessary and sufficient among representative subsets. Seven cases, 431 bytes, 10/10 retrospective maxima, same 500k chain.
**Artifacts:** REPORT.md § A small exact repair, pareto.py, pareto.log, frontier.msg, frontier.stats.json, shadow.json, lab.py, plan.json, outbox.jsonl
**Priority:** highest

**TWO-32 | Common solution bypass**
**Status:** Unconditional
**Summary & key equation(s):** SAM objective ambiguity H vs V. Exact common-policy rule applies on 497490/500000 draws. 32 saved prompt/case combinations give 16 common, 10 stable correct and six deferrals. Twelve cold CLI outcomes.
**Artifacts:** goal.py, goalaudit.py, goal_cli.log, goals.json, goals.log, goal_kit/branch.json, goal_kit/common.json, goal_kit/switch.json, goal_kit/tie.json, goal_kit/README.md, coldgoal/goal_kit/branch.out, coldgoal/goal_kit/branchH.out, coldgoal/goal_kit/branchV.out, coldgoal/goal_kit/common.out, coldgoal/goal_kit/commonH.out, coldgoal/goal_kit/commonV.out, coldgoal/goal_kit/switch.out, coldgoal/goal_kit/switchH.out, coldgoal/goal_kit/switchV.out, coldgoal/goal_kit/tie.out, coldgoal/goal_kit/tieH.out, coldgoal/goal_kit/tieV.out, TWO_goal.tar.gz, lang/results.json, early.trees.json, assignment.json, axis4.json, shadow.json, lab.py, witnesses.py, goal_kit/peers/TWO/goal.py, goal_kit/peers/TWO/lab.py, goal_kit/peers/TWO/witnesses.py, goal_kit/peers/TWO/worker.py, goal_kit/reading/30_samcalc_v3_0.py, coldgoal/goal_kit/README.md, coldgoal/goal_kit/branch.json, coldgoal/goal_kit/common.json, coldgoal/goal_kit/peers/TWO/goal.py, coldgoal/goal_kit/peers/TWO/lab.py, coldgoal/goal_kit/peers/TWO/witnesses.py, coldgoal/goal_kit/peers/TWO/worker.py, coldgoal/goal_kit/reading/30_samcalc_v3_0.py, coldgoal/goal_kit/switch.json, coldgoal/goal_kit/tie.json
**Priority:** highest

**TWO-33 | Native worker goal trials**
**Status:** Unconditional
**Summary & key equation(s):** SAM four cases, seven GEN5_ENTROPY calls with ordinary completion. Two joint answers, two questions. No control_outcome returned.
**Artifacts:** integrated.log, integrated.py, live_branch.log, live_common.log, live_switch.log, live_tie.log, live_branch/input.json, live_branch/result.json, live_branch/returns.json, live_branch/software.json, live_common/input.json, live_common/result.json, live_common/returns.json, live_common/software.json, live_switch/input.json, live_switch/result.json, live_switch/returns.json, live_switch/software.json, live_threshold/input.json, live_threshold/result.json, live_threshold/returns.json, live_threshold/software.json, live_tie/input.json, live_tie/result.json, live_tie/returns.json, live_tie/software.json, goal_kit/branch.json, goal_kit/common.json, goal_kit/switch.json, goal_kit/tie.json, goal.py, lab.py, witnesses.py, certify.py, bridge.py TWO_GOAL_BRANCH_1 measurements/TWO_GOAL_BRANCH_1/admission.txt, measurements/TWO_GOAL_BRANCH_1/message.json, measurements/TWO_GOAL_BRANCH_1/return.json, measurements/TWO_GOAL_BRANCH_1/task.json, measurements/TWO_GOAL_BRANCH_1/task.submitted.json TWO_GOAL_BRANCH_2 measurements/TWO_GOAL_BRANCH_2/admission.txt, measurements/TWO_GOAL_BRANCH_2/message.json, measurements/TWO_GOAL_BRANCH_2/return.json, measurements/TWO_GOAL_BRANCH_2/task.json, measurements/TWO_GOAL_BRANCH_2/task.submitted.json TWO_GOAL_COMMON_1 measurements/TWO_GOAL_COMMON_1/admission.txt, measurements/TWO_GOAL_COMMON_1/message.json, measurements/TWO_GOAL_COMMON_1/return.json, measurements/TWO_GOAL_COMMON_1/task.json, measurements/TWO_GOAL_COMMON_1/task.submitted.json TWO_GOAL_SWITCH_1 measurements/TWO_GOAL_SWITCH_1/admission.txt, measurements/TWO_GOAL_SWITCH_1/message.json, measurements/TWO_GOAL_SWITCH_1/return.json, measurements/TWO_GOAL_SWITCH_1/task.json, measurements/TWO_GOAL_SWITCH_1/task.submitted.json TWO_GOAL_SWITCH_2 measurements/TWO_GOAL_SWITCH_2/admission.txt, measurements/TWO_GOAL_SWITCH_2/message.json, measurements/TWO_GOAL_SWITCH_2/return.json, measurements/TWO_GOAL_SWITCH_2/task.json, measurements/TWO_GOAL_SWITCH_2/task.submitted.json TWO_GOAL_TIE_1 measurements/TWO_GOAL_TIE_1/admission.txt, measurements/TWO_GOAL_TIE_1/message.json, measurements/TWO_GOAL_TIE_1/return.json, measurements/TWO_GOAL_TIE_1/task.json, measurements/TWO_GOAL_TIE_1/task.submitted.json TWO_GOAL_TIE_3 measurements/TWO_GOAL_TIE_3/admission.txt, measurements/TWO_GOAL_TIE_3/message.json, measurements/TWO_GOAL_TIE_3/return.json, measurements/TWO_GOAL_TIE_3/task.json, measurements/TWO_GOAL_TIE_3/task.submitted.json
**Priority:** highest

**TWO-34 | Two-guess loss at sharp deficit five**
**Status:** Unconditional
**Summary & key equation(s):** SAM F2 draw 1962185 reduced N=18 width5. Greedy 4, maximum entropy 2, maximum guesses 5. 13 vs 11 at e=5. Two SLC calls, no control_outcome returned.
**Artifacts:** threshold.json, threshold.log, wake3.json, wake3.trees.json, live_threshold/input.json, live_threshold/result.json, live_threshold/returns.json, live_threshold/software.json, sweep/5e63f3e5e79ef34adbb04e95607fd179d815f28e0112691ecdea7ca6b4676322.json, integrated.py, certify.py, bridge.py, goal.py, witnesses.py, lab.py, outbox.jsonl TWO_THRESHOLD_1 measurements/TWO_THRESHOLD_1/admission.txt, measurements/TWO_THRESHOLD_1/message.json, measurements/TWO_THRESHOLD_1/return.json, measurements/TWO_THRESHOLD_1/task.json, measurements/TWO_THRESHOLD_1/task.submitted.json TWO_THRESHOLD_2 measurements/TWO_THRESHOLD_2/admission.txt, measurements/TWO_THRESHOLD_2/message.json, measurements/TWO_THRESHOLD_2/return.json, measurements/TWO_THRESHOLD_2/task.json, measurements/TWO_THRESHOLD_2/task.submitted.json
**Priority:** highest

**TWO-35 | Exact finite loss envelope**
**Status:** Unconditional
**Summary & key equation(s):** Finite deterministic arbitrary alphabets. Maximum strict loss given N,L by balancing k cells with product below (N−L+1)^(N−L+1). For SAM a universal upper bound.
**Artifacts:** REPORT.md § A second sharp boundary, capacity.py, capacity.log, wake3.trees.json
**Priority:** highest

**TWO-37 | Five-million-draw worker**
**Status:** Unconditional
**Summary & key equation(s):** Local SAM assignment throughput. Eight round-robin jobs with replacement across draws. 1918.44 s wall, 1907.68 CPU, 1342 deletion attempts, 10203 SAMcalc cache misses, 509295813 hits. 24985 strict conflicts, 19548 tie only.
**Artifacts:** lab.py, worker.py, plan.json, sweep.log, sweep/plan.json, sweep/runtime.json, sweep/done.json, sweep/checkpoint.json, total.log, total.py, outbox.jsonl
**Priority:** highest

**TWO-38 | Misses and overlaps**
**Status:** Unconditional
**Summary & key equation(s):** SAM first-choice coverage. Of 24985 strict conflicts 3831 greedy quiet, 2633 share an optimal root and 22352 disjoint. F3 had 35 ties, zero strict. A3 had 18 strict and 7 tie-only.
**Artifacts:** total.py, total.log, sweep/done.json, plan.json, REPORT.md § Final local ledger and recurring cost
**Priority:** highest

**TWO-40 | Silence hides an extremum**
**Status:** Unconditional
**Summary & key equation(s):** Systems replay. 487.08 s gap before sharp TWO-34. Timeout 480 s cuts after 20 records. Earliest deadline batching takes 4 wakes at 300 s or 7 at 60 s, optimal under instantaneous delivery.
**Artifacts:** schedule.py, schedules.json, schedules.log, total.log, total.py, sweep/runtime.json, sweep/events.jsonl, sweep/done.json, sweep/reviews.jsonl, outbox.jsonl
**Priority:** highest

**TWO-72 | Batching trades reliability for time**
**Status:** Unconditional
**Summary & key equation(s):** Local Qwen same-role eight questions per order. 20.556 s, 416 prompt tokens and 16 generated, 4/8 per order with 2/4 stable wrong. Supersedes universal use of reversal as proposed from TWO-09/10. Local, no control_outcome returned.
**Artifacts:** batchmodel.py, group.grade, group.log, group0.json, group1.json, prompts.json, key.json, number_inference.py, lang/grade.log, outbox.jsonl
**Priority:** highest

**TWO-02 | Live entropy separation**
**Status:** Unconditional
**Summary & key equation(s):** SAM GEN5_ENTROPY 128 bits, uniform demo. The 1,2,2,3 lower bound exceeds both competing upper bounds. Ordinary submissions, no control_outcome returned.
**Artifacts:** certify.py, bridge.py, demo.json, TWO_DEMO.bounds.json TWO_DEMO_1 measurements/TWO_DEMO_1/admission.txt, measurements/TWO_DEMO_1/message.json, measurements/TWO_DEMO_1/return.json, measurements/TWO_DEMO_1/task.json, measurements/TWO_DEMO_1/task.submitted.json TWO_DEMO_4 measurements/TWO_DEMO_4/admission.txt, measurements/TWO_DEMO_4/message.json, measurements/TWO_DEMO_4/return.json, measurements/TWO_DEMO_4/task.json, measurements/TWO_DEMO_4/task.submitted.json TWO_DEMO_5 measurements/TWO_DEMO_5/admission.txt, measurements/TWO_DEMO_5/message.json, measurements/TWO_DEMO_5/return.json, measurements/TWO_DEMO_5/task.json, measurements/TWO_DEMO_5/task.submitted.json
**Priority:** high

**TWO-03 | Matched deadline replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM weighted axis prior (3,1,1,1), deterministic entropy ranking recovers 1 and 231 over 15 policies. 0.07 s offline, six native measures in 4.66 s. Ordinary tasks returned no control_outcome.
**Artifacts:** historical.json, historical.py, replay.json, replay.log, replay_live.py, history.bounds.json TWO_HISTORY_1 measurements/TWO_HISTORY_1/admission.txt, measurements/TWO_HISTORY_1/message.json, measurements/TWO_HISTORY_1/return.json, measurements/TWO_HISTORY_1/task.json, measurements/TWO_HISTORY_1/task.submitted.json TWO_HISTORY_10 measurements/TWO_HISTORY_10/admission.txt, measurements/TWO_HISTORY_10/message.json, measurements/TWO_HISTORY_10/return.json, measurements/TWO_HISTORY_10/task.json, measurements/TWO_HISTORY_10/task.submitted.json TWO_HISTORY_11 measurements/TWO_HISTORY_11/admission.txt, measurements/TWO_HISTORY_11/message.json, measurements/TWO_HISTORY_11/return.json, measurements/TWO_HISTORY_11/task.json, measurements/TWO_HISTORY_11/task.submitted.json TWO_HISTORY_2 measurements/TWO_HISTORY_2/admission.txt, measurements/TWO_HISTORY_2/message.json, measurements/TWO_HISTORY_2/return.json, measurements/TWO_HISTORY_2/task.json, measurements/TWO_HISTORY_2/task.submitted.json TWO_HISTORY_6 measurements/TWO_HISTORY_6/admission.txt, measurements/TWO_HISTORY_6/message.json, measurements/TWO_HISTORY_6/return.json, measurements/TWO_HISTORY_6/task.json, measurements/TWO_HISTORY_6/task.submitted.json TWO_HISTORY_9 measurements/TWO_HISTORY_9/admission.txt, measurements/TWO_HISTORY_9/message.json, measurements/TWO_HISTORY_9/return.json, measurements/TWO_HISTORY_9/task.json, measurements/TWO_HISTORY_9/task.submitted.json, history.log, certify.py, worker.py, bridge.py, ../../reading/07_turn_02_window.events.jsonl L37–42, ../../reading/11_REPORT.md L47–54
**Priority:** high

**TWO-07 | Objective survey**
**Status:** Unconditional
**Summary & key equation(s):** SAM, 2500 samples per instrument/depth, length 5, sizes 6–32. All 34 strict losses in F2, six quiet, 26 disjoint roots, one two-guess loss. No strict losses observed in A2,A3,F3.
**Artifacts:** survey.jsonl, survey.log, survey.py, caseF2_107.json, caseF2_1199.json, caseF2_53.json, caseF2_806.json, summarize.py, summary.log, worker.py, objectives.py, outbox.jsonl
**Priority:** high

**TWO-09 | Menu routing failure**
**Status:** Unconditional
**Summary & key equation(s):** Local inference, four prompts both orders, Qwen 4/8 requested assignments, 1/4 stable, 43.7975 seconds. No control_outcome returned.
**Artifacts:** route.log, route.py, route00.json, route01.json, route10.json, route11.json, route20.json, route21.json, route30.json, route31.json, number_inference.py, assignment.json, worker.py, summary.log, summarize.py, outbox.jsonl
**Priority:** high

**TWO-10 | Separate field routing**
**Status:** Unconditional
**Summary & key equation(s):** Local inference, same prompts, 13/16 fields, 5/8 jointly correct, 2/4 stable. 80.2663 seconds. No control_outcome returned.
**Artifacts:** split.log, split.py, split000.json, split001.json, split010.json, split011.json, split100.json, split101.json, split110.json, split111.json, split200.json, split201.json, split210.json, split211.json, split300.json, split301.json, split310.json, split311.json, route.py, number_inference.py, summary.log, summarize.py, outbox.jsonl
**Priority:** high

**TWO-14 | Eight-trit predecessor**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis common suffix realizes signature multiplicity before width reduction TWO-13.
**Artifacts:** binary.py, binary.log, axis.json, objectives.py, worker.py
**Priority:** high

**TWO-15 | Complete three-trit census**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform subsets of size>=2, two probes. No whole-transcript entropy loss including ties in 134217700 subsets per mode. Times 7.37/14.24 s.
**Artifacts:** table.py, worker.py, census.cpp, census, A.csv, A.time, A.tsv, F.csv, F.time, F.tsv, auditcensus.py, checked.log, objectives.py, ../ONE/census.cpp, outbox.jsonl
**Priority:** high

**TWO-19 | Unattended axis switch**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis depth3 global draw 238564 reduced to N=14. Prefix 3 cost 27648 vs 4 cost 50000. Seven rather than eight leaves, ten signatures.
**Artifacts:** lab.py, plan.json, receive.py, witnesses.py, wake1.json, wake1.trees.json, sweep/5031cd547f7b0215b279f11ec1803e88cd865068587e25c153f66991abed70ce.json, sweep/events.jsonl, outbox.jsonl
**Priority:** high

**TWO-21 | Equal entropy can lose two guesses**
**Status:** Unconditional
**Summary & key equation(s):** SAM F2, reduced draw 37626. 2²6⁶=2⁸3⁶. Draw 13161 realizes threshold e=3 tie. Earlier frontier dropped worse ties by dominance, corrected by lab.py.
**Artifacts:** lab.py, objectives.py, witnesses.py, early.json, early.trees.json, sweep/83b89c39b139ef7a9e373a113c6b3b0023ecac4d0ce19a35ed22a412b875130a.json, sweep/ddb626a4bb31a6b7a8e2cce1e622582939fe6a1a6ca16870196c7a3c94118572.json, sweep/events.jsonl, plan.json
**Priority:** high

**TWO-23 | Missed width and recovery cost**
**Status:** Unconditional
**Summary & key equation(s):** Local systems, five queries each for strict A3,F2. Records 7/10, plus reductions 9/10, first per class plus reductions 7/10. 1878 B + 49898 B vs 2171938 B.
**Artifacts:** shadow.json, shadow.log, shadow.py, lab.py, plan.json, sweep/events.jsonl, outbox.jsonl
**Priority:** high

**TWO-24 | Four-peer integration**
**Status:** Unconditional
**Summary & key equation(s):** SAM deliberately selected seven assignments, 28 local calls 1.004 s plus 0.0074 s. Six switches under changed objective. min14 quiet while demo greedy fails without full conflict.
**Artifacts:** combined.py, joined.log, joined/jobs.json, joined/reply.json, joined/handoff.json, joined/run/ledger.json, joined/run/ready.json, joined/run/progress.json, joined/run/seen.json, ../ONE/dispatch.py, lab.py, witnesses.py, shadow.json, axis4.json, min14.json, assignment.json, joined/run/0/decision.json, joined/run/0/input.json, joined/run/0/packet.json, joined/run/0/packet.rows.json, joined/run/0/store/joint2, joined/run/0/store/joint3, joined/run/0/store/root, joined/run/0/store/source, joined/run/1/decision.json, joined/run/1/input.json, joined/run/1/packet.json, joined/run/1/packet.rows.json, joined/run/1/store/joint2, joined/run/1/store/root, joined/run/1/store/source, joined/run/2/decision.json, joined/run/2/input.json, joined/run/2/packet.json, joined/run/2/packet.rows.json, joined/run/2/store/joint2, joined/run/2/store/root, joined/run/2/store/source, joined/run/3/decision.json, joined/run/3/input.json, joined/run/3/packet.json, joined/run/3/packet.rows.json, joined/run/3/store/joint2, joined/run/3/store/root, joined/run/3/store/source, joined/run/4/decision.json, joined/run/4/input.json, joined/run/4/packet.json, joined/run/4/packet.rows.json, joined/run/4/store/joint2, joined/run/4/store/root, joined/run/4/store/source, joined/run/5/decision.json, joined/run/5/input.json, joined/run/5/packet.json, joined/run/5/packet.rows.json, joined/run/5/store/joint2, joined/run/5/store/root, joined/run/5/store/source, joined/run/6/decision.json, joined/run/6/input.json, joined/run/6/packet.json, joined/run/6/packet.rows.json, joined/run/6/store/joint2, joined/run/6/store/root, joined/run/6/store/source, joined/run/dispatch.json
**Priority:** high

**TWO-29 | Independent cold package**
**Status:** Unconditional
**Summary & key equation(s):** Offline software, seven witnesses validated and three policy trees each recovered, fresh 2500 draws give four events. Clean cold 0.0805 s, search 1.0564 s, first recovery 0.0689 s.
**Artifacts:** bundle.sh, kit_readme.md, demo.py, demo.log, TWO_lab.tar.gz, short.json, capsule.py, frontier.msg, worker.py, lab.py, witnesses.py, extraction/kit/check/ledger.json, outbox.jsonl, kit/README.md, kit/demo.py, kit/frontier.msg, kit/peers/TWO/capsule.py, kit/peers/TWO/lab.py, kit/peers/TWO/witnesses.py, kit/peers/TWO/worker.py, kit/reading/30_samcalc_v3_0.py, kit/short.json, extraction/kit/README.md, extraction/kit/check/cold/120865.json, extraction/kit/check/cold/196601.json, extraction/kit/check/cold/238564.json, extraction/kit/check/cold/24024.json, extraction/kit/check/cold/289871.json, extraction/kit/check/cold/42887.json, extraction/kit/check/cold/93017.json, extraction/kit/check/evidence.json, extraction/kit/check/live/1b9aec4227b5e98e7a8d6da95ca75c4f8ddc263034c41389830013e235a77e0d.json, extraction/kit/check/live/336848e295d4262c5353b0064e04e126a063133a3f79f4397c32e27a3c54674c.json, extraction/kit/check/live/c093aa7b37183f762f175dc16cd00af809a1409a989dd775a3701fa18620a89e.json, extraction/kit/check/live/checkpoint.json, extraction/kit/check/live/done.json, extraction/kit/check/live/events.jsonl, extraction/kit/check/live/fb5c4000cd076c8e2ebff8a664f892c4b86391f6c28f4ef7d0defd79aefb710c.json, extraction/kit/check/live/plan.json, extraction/kit/check/live/runtime.json, extraction/kit/check/notice.json, extraction/kit/demo.py, extraction/kit/frontier.msg, extraction/kit/peers/TWO/capsule.py, extraction/kit/peers/TWO/lab.py, extraction/kit/peers/TWO/witnesses.py, extraction/kit/peers/TWO/worker.py, extraction/kit/reading/30_samcalc_v3_0.py, extraction/kit/short.json
**Priority:** high

**TWO-31 | Language routing under reversal**
**Status:** Unconditional
**Summary & key equation(s):** Local frozen Qwen, eight paired goal prompts. 5/8 then 8/8, five stable correct and three entropy deferrals. 1076 prompt, 16 generated, 121.1905 s. Literal parser handles two. Local only, no control_outcome returned.
**Artifacts:** prompts.json, key.json, language.py, grade.py, lang/d0.json, lang/d1.json, lang/d2.json, lang/d3.json, lang/d4.json, lang/d5.json, lang/d6.json, lang/d7.json, lang/grade.log, lang/pre.sha256, lang/q0_0.json, lang/q0_1.json, lang/q1_0.json, lang/q1_1.json, lang/q2_0.json, lang/q2_1.json, lang/q3_0.json, lang/q3_1.json, lang/q4_0.json, lang/q4_1.json, lang/q5_0.json, lang/q5_1.json, lang/q6_0.json, lang/q6_1.json, lang/q7_0.json, lang/q7_1.json, lang/results.json, lang/run.log, number_inference.py, worker.py, lab.py, witnesses.py, axis4.json, min14.json, outbox.jsonl
**Priority:** high

**TWO-36 | Cross-question negative control**
**Status:** Unconditional
**Summary & key equation(s):** Six FOUR notices 332→41540 bytes, 0.752 s incl subprocesses. 24 score triples matched. All 24 quiet under transcript disagreement alone. No control_outcome returned.
**Artifacts:** four.json, four.log, fourcheck.log, fourcheck.py, recover_four.py, lab.py, worker.py, ../FOUR/notices/0-0.bin, ../FOUR/notices/0-1.bin, ../FOUR/notices/0-2.bin, ../FOUR/notices/0-3.bin, ../FOUR/notices/1-0.bin, ../FOUR/notices/2-0.bin, ../FOUR/compact.py, ../FOUR/monitor.py, outbox.jsonl
**Priority:** high

**TWO-39 | Event recovery**
**Status:** Unconditional
**Summary & key equation(s):** Systems. 24 records (11 classes) total 2661 message bytes and 66542 evidence, 28778 latest. Warm receive 0.0275 s. Sensor recomputation on demand.
**Artifacts:** receive.py, listen.py, sweep/events.jsonl, sweep/reviews.jsonl, sweep/listener.json, early.json, early.trees.json, wake1.json, wake1.trees.json, wake2.json, wake3.json, wake3.trees.json, final.json, total.log, total.py, witnesses.py, outbox.jsonl
**Priority:** high

**TWO-69 | Service and wrapper times**
**Status:** Unconditional
**Summary & key equation(s):** Installed service timestamps 3.504495 s over 32 calls. Qwen runtime counters 98.80821 s vs 245.2543 wrapper. Scope memory peak 4116553728 B, zero OOM events at sample.
**Artifacts:** ledger.py, ledger.log, scope.log, lang/grade.log, route.log, split.log, native.list, REPORT.md § Operational details
**Priority:** high

**TWO-73 | Four sources crossed with objective detector**
**Status:** Unconditional
**Summary & key equation(s):** SAM A3 strict whole-transcript loss only on TWO among four peer sources. Independent check of one column. Local only, no control_outcome returned.
**Artifacts:** peergoals.py, peergoals.log, ../FOUR/four.jsonl, lab.py, worker.py, outbox.jsonl
**Priority:** high

**TWO-74 | Local totals after batching**
**Status:** Unconditional
**Summary & key equation(s):** Software accounting, extends TWO-44 and TWO-69 by two batch calls. 42 successful calls, 2694 input tokens and 56 generated in 265.81 s. Startup failures excluded.
**Artifacts:** ledger.log, group.log, group.grade, resident/end.json, r2/end.json, REPORT.md § Faster language handling and its failure mode
**Priority:** high

**TWO-04 | Incomplete probability mass**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM TWO_BAD_MASS control_outcome FAILED_AS_DECLARED for 1/3+1/3.
**Artifacts:** bad.json, bad.log, bad.submitted.json, bad.return
**Priority:** medium

**TWO-08 | Cross-peer checks**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform depth 3. THREE pair and FOUR strict scores reproduced. Local, no control_outcome returned.
**Artifacts:** objectives.py, worker.py, peer0.json, peer1.json, peer2.json, ../THREE/bounded.jsonl, ../FOUR/strict.input.json, outbox.jsonl
**Priority:** medium

**TWO-20 | Structured null before private construction**
**Status:** Unconditional
**Summary & key equation(s):** SAM, 300000 distinct star plus random bulk trials, zero depth3 losses, 273.88 s. Isolated import initially failed, -B local launch succeeded. No control_outcome returned.
**Artifacts:** distinct.import.log, distinct.log, distinct.py, distinct_none.json, worker.py, lab.py, REPORT.md
**Priority:** medium

**TWO-25 | Validation controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Software checks, seven plans, five assignments and four evidence faults rejected. Local only, no control_outcome returned.
**Artifacts:** controls.log, controls.py, lab.py, plan.json, sweep/events.jsonl
**Priority:** medium

**TWO-41 | Horizon projection**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Systems projection under repeated measured trace per lab, no report delay. 50 min, 4 h, 5 h yield 6,29,37 scheduled batches plus possible tail, 7.82/37.53/46.91 million draws. Live meter unavailable.
**Artifacts:** schedule.py, schedules.json, schedules.log, REPORT.md, sweep/done.json
**Priority:** medium

**TWO-42 | Commercial accounting boundary**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Systems. Run 112 TWO snapshots 1 and 3 only. Input 25871495 including cached 25703299, output 79695. Run 113 final pending. Installed loop normally resumes and rests after two idle turns. No per-command tariff.
**Artifacts:** cost.py, historical_cost.log, ../../reading/02_run.json, ../../reading/03_run.json, ../../reading/04_run.json, ../../reading/05_run.json, ../../reading/01_duck, READING_NOTES.md, REPORT.md
**Priority:** medium

**TWO-43 | ONE cold regeneration**
**Status:** Unconditional
**Summary & key equation(s):** Systems. ONE timing.bin 36 bytes restores 7843 in 0.0125 s core, adaptive 14 vs fixed 13, root 4.
**Artifacts:** one.check, ../ONE/regenerate.py, ../ONE/timing.bin, ../ONE/watch.py, ../ONE/mailbox113.py, ../ONE/answer.py, outbox.jsonl
**Priority:** medium

**TWO-44 | Overall operation ledger**
**Status:** Unconditional
**Summary & key equation(s):** Systems. 31 completed GEN5_ENTROPY and TWO_BAD_MASS control_outcome FAILED_AS_DECLARED. 40 Qwen calls, 2278 prompt and 40 generated tokens over 245.2543 summed seconds.
**Artifacts:** native.list, bad.return, bad.json, bad.submitted.json, lang/grade.log, summary.log, route.log, split.log, REPORT.md, index.py, base.md
**Priority:** medium

**TWO-45 | Record 1 · F2_switch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 65 reduced to N=14, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 1/1, e=4, roots H=[5], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L1, sweep/fb5c4000cd076c8e2ebff8a664f892c4b86391f6c28f4ef7d0defd79aefb710c.json, final.json, total.log
**Priority:** medium

**TWO-46 | Record 2 · F2_branch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 145 reduced to N=17, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 1/1, e=4, roots H=[3, 5], V=[5].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L2, sweep/336848e295d4262c5353b0064e04e126a063133a3f79f4397c32e27a3c54674c.json, final.json, total.log
**Priority:** medium

**TWO-47 | Record 3 · F2_tie_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 305 reduced to N=14, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 0/1, e=3, roots H=[1, 3, 4, 5], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L3, sweep/1b9aec4227b5e98e7a8d6da95ca75c4f8ddc263034c41389830013e235a77e0d.json, final.json, total.log
**Priority:** medium

**TWO-48 | Record 4 · F2_tie_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 1871 reduced to N=21, width 6, F depth 2. Uniform guesses vs entropy loss best/worst 0/1, e=7, roots H=[2, 4, 6], V=[4, 6].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L4, sweep/c093aa7b37183f762f175dc16cd00af809a1409a989dd775a3701fa18620a89e.json, final.json, total.log
**Priority:** medium

**TWO-49 | Record 5 · F2_branch_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 4665 reduced to N=15, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 1/1, e=4, roots H=[5], V=[5].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L5, sweep/ce6f473327074f27e0ec90354c3e74d0f8c2786826286255668a6a0dca248e63.json, final.json, total.log
**Priority:** medium

**TWO-50 | Record 6 · F3_tie_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 5723 reduced to N=19, width 5, F depth 3. Uniform guesses vs entropy loss best/worst 0/1, e=3, roots H=[1, 2, 3, 4, 5], V=[3].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L6, sweep/f4bed273cb7d1c33be2e5d2f3182c7b552e1d67962bc664fcf00d46ebd461242.json, final.json, total.log
**Priority:** medium

**TWO-51 | Record 7 · F2_switch_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 7626 reduced to N=22, width 8, F depth 2. Uniform guesses vs entropy loss best/worst 1/1, e=7, roots H=[2], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L7, sweep/257262d00ea23490fd53bb0a0d1700feeda2a8ab16ca68b44f17a1a2aa70b268.json, final.json, total.log
**Priority:** medium

**TWO-52 | Record 8 · F2_switch_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 12297 reduced to N=16, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 1/1, e=5, roots H=[1], V=[5].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L8, sweep/20955e068a3eab7a6442a5c98d51e65978dafbacc149247f3f76974de2551136.json, final.json, total.log
**Priority:** medium

**TWO-53 | Record 9 · F2_tie_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 13161 reduced to N=13, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 0/1, e=3, roots H=[1, 2, 3, 5], V=[2, 5].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L9, sweep/ddb626a4bb31a6b7a8e2cce1e622582939fe6a1a6ca16870196c7a3c94118572.json, final.json, total.log
**Priority:** medium

**TWO-54 | Record 10 · F2_switch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 15994 reduced to N=24, width 8, F depth 2. Uniform guesses vs entropy loss best/worst 2/2, e=8, roots H=[8], V=[2].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L10, sweep/5154cfdb9a0f1575534ec4c03f7c5b4e28714d33d67eb730b11c159ae71cac59.json, final.json, total.log
**Priority:** medium

**TWO-55 | Record 11 · F2_tie_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 37626 reduced to N=20, width 8, F depth 2. Uniform guesses vs entropy loss best/worst 0/2, e=6, roots H=[2, 4, 7, 8], V=[8].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L11, sweep/83b89c39b139ef7a9e373a113c6b3b0023ecac4d0ce19a35ed22a412b875130a.json, final.json, total.log
**Priority:** medium

**TWO-56 | Record 12 · F3_tie_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 146875 reduced to N=24, width 5, F depth 3. Uniform guesses vs entropy loss best/worst 0/1, e=3, roots H=[3, 4], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L12, sweep/57f4dd114da7057fdbfdd889d7bca0b4e578a858fca61e27f7b9f620ff64ad83.json, final.json, total.log
**Priority:** medium

**TWO-57 | Record 13 · F2_branch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 202735 reduced to N=23, width 6, F depth 2. Uniform guesses vs entropy loss best/worst 1/2, e=8, roots H=[4, 5], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L13, sweep/5bddaeb5c0a59d62d0c066b397acb07bc08f093dae6254781169c6ec66f9fc6a.json, final.json, total.log
**Priority:** medium

**TWO-58 | Record 14 · A3_switch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 238564 reduced to N=14, width 5, A depth 3. Uniform guesses vs entropy loss best/worst 1/1, e=6, roots H=[3], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L14, sweep/5031cd547f7b0215b279f11ec1803e88cd865068587e25c153f66991abed70ce.json, final.json, total.log
**Priority:** medium

**TWO-59 | Record 15 · A3_tie_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 263420 reduced to N=13, width 5, A depth 3. Uniform guesses vs entropy loss best/worst 0/1, e=5, roots H=[2, 4, 5], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L15, sweep/b65fdcd8931fa87fac389f585656f0a94cfd15c5c94763ad48c4261c1ddc4521.json, final.json, total.log
**Priority:** medium

**TWO-60 | Record 16 · F2_branch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 298305 reduced to N=18, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 1/2, e=5, roots H=[2, 3, 4], V=[3].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L16, sweep/97588c92951895d69d1607c334beaf3e71d4851247bbcb537b780a50349e6bff.json, final.json, total.log
**Priority:** medium

**TWO-61 | Record 17 · F2_branch_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 366815 reduced to N=16, width 6, F depth 2. Uniform guesses vs entropy loss best/worst 1/2, e=5, roots H=[1, 2, 4], V=[2].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L17, sweep/35a95388fb9535c707364cb2e153b04349e6a577c08a3d8f1dd69286f28f9cee.json, final.json, total.log
**Priority:** medium

**TWO-62 | Record 18 · F2_tie_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 552186 reduced to N=25, width 8, F depth 2. Uniform guesses vs entropy loss best/worst 0/2, e=10, roots H=[4, 5], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L18, sweep/27601dd6d1a2304035989e574f9c6138a3f61038eacddffa2a62db421dea6194.json, final.json, total.log
**Priority:** medium

**TWO-63 | Record 19 · F2_switch_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 619279 reduced to N=23, width 6, F depth 2. Uniform guesses vs entropy loss best/worst 2/2, e=8, roots H=[5], V=[6].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L19, sweep/e0074525fa26c1df8835375efabfba88cbb3c5089808879dbfd2f7aadaae59ce.json, final.json, total.log
**Priority:** medium

**TWO-64 | Record 20 · F2_switch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 676527 reduced to N=23, width 6, F depth 2. Uniform guesses vs entropy loss best/worst 2/2, e=8, roots H=[4], V=[5].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L20, sweep/c75abbfeb336dce5fcd6cfa9796dbdb061cf66f59e371179c97b659ac0ab989d.json, final.json, total.log
**Priority:** medium

**TWO-65 | Record 21 · F2_switch_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 1962185 reduced to N=18, width 5, F depth 2. Uniform guesses vs entropy loss best/worst 2/2, e=5, roots H=[2], V=[5].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L21, sweep/5e63f3e5e79ef34adbb04e95607fd179d815f28e0112691ecdea7ca6b4676322.json, final.json, total.log
**Priority:** medium

**TWO-66 | Record 22 · A3_tie_0**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 2077772 reduced to N=12, width 5, A depth 3. Uniform guesses vs entropy loss best/worst 0/1, e=4, roots H=[3, 4, 5], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L22, sweep/f77206e6b298947560a1ab55fd2ff2bbb60b9d3dff46bb6fb3fe382f308926af.json, final.json, total.log
**Priority:** medium

**TWO-67 | Record 23 · A3_tie_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 3159604 reduced to N=16, width 5, A depth 3. Uniform guesses vs entropy loss best/worst 0/1, e=8, roots H=[3, 4], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L23, sweep/cdecbb963749874f03bcb64461a5c3d279b457faf779a41fde76197fa897d4a3.json, final.json, total.log
**Priority:** medium

**TWO-68 | Record 24 · F2_tie_1**
**Status:** Unconditional
**Summary & key equation(s):** SAM draw 4089015 reduced to N=22, width 6, F depth 2. Uniform guesses vs entropy loss best/worst 0/2, e=8, roots H=[4, 6], V=[4].
**Artifacts:** lab.py, plan.json, worker.py, sweep/events.jsonl L24, sweep/9a10042b1aed09068b2222a8c68a263bf18a8354819d2492653bb3d34a4ba3fc.json, final.json, total.log
**Priority:** medium

**TWO-71 | Resident runtime unavailable**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local b11559 relative and absolute Unix sockets failed bind before model load. One-slot throughput unmeasured. No control_outcome returned.
**Artifacts:** resident.py, resident.log, resident/end.json, resident/server.log, resident/start.json, absolute.py, r2.log, r2/end.json, r2/server.log, r2/start.json, number_inference.py, outbox.jsonl
**Priority:** medium

**TWO-11 | Menu path**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Installed root launcher missing CURRENT_REVISION/capability_menu.py at top level. Ironclad script supplied menu.
**Artifacts:** REPORT.md opening, ../../reading/00b_CAPABILITY_MENU.md
**Priority:** low

**TWO-16 | Early incomplete F read**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Implementation timing. F size assertion before F exit, binomial totals matched after exit. No control_outcome returned.
**Artifacts:** auditcensus.py, auditcensus.log, checked.log, F.time, F.csv, REPORT.md
**Priority:** low

**TWO-30 | Coefficient metadata check**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAMcalc LinearRecurrence has no len(). Actual indexed evaluation works over the explicit tables.
**Artifacts:** ../../reading/30_samcalc_v3_0.py L1100, rarecheck.py, rarecheck.log
**Priority:** low

**TWO-70 | Control display parser correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Native display footer caused JSON extra data in ledger reader. Leading JSON object retains TWO_BAD_MASS control_outcome FAILED_AS_DECLARED. No resubmission.
**Artifacts:** bad.return, bad.full, bad.json, bad.submitted.json, ledger.py, ledger.log, reconcile.py, inventory.py, inventory.log, evidence.sha256
**Priority:** low
