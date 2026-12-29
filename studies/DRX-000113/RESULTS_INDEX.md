# DRX-000113 · Duck Intelligence and commercial reasoning efficiency

## ONE

**ONE-03 | Adaptive capacity for fixed width of transcript alphabet**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase. Any four-symbol table with ≤f fixed three-query transcripts has adaptive capacity bounded for f=1..10 by 1,2,3,8,12,16,27,36,39,64. Signed F realizes all. Corrects ONE-05.
**Artifacts:** REPORT.md Exact frontier for three full readings, outbox.jsonl, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, frontier.py, frontier.jsonl, frontier.log
**Priority:** highest

**ONE-04 | All horizons**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase. Finite uniform sources and random prefix access, horizon h≥1, q=2 axis or 4 full. Maximum gain in correct guesses over h fixed is q^h−1−h(q−1). Four trits per column embed any quaternary table with redundant coarsenings.
**Artifacts:** REPORT.md Exact frontier for three full readings, outbox.jsonl, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, frontier.py, frontier.jsonl, frontier.log, ../../reading/11_REPORT.md A sharp separation
**Priority:** highest

**ONE-06 | Silent adaptive advantages**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform length-three ternary supports, size≥2, depth 2. Greedy-safe perfect adaptive with fixed failure on 2440 A and 2363088 F. Max adaptive gains 1 and 3. Includes ONE-09 quiet witnesses.
**Artifacts:** REPORT.md A quiet event, A.csv, A.time, A.txt, F.csv, F.time, F.txt, census, census.cpp, census.log, fresh.json, prepare.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, summarize.py
**Priority:** highest

**ONE-07 | Strict and tied mistakes**
**Status:** Unconditional
**Summary & key equation(s):** SAM same census, 134217700 supports per instrument. Strict A/F losses on 1064290/15207590, tie risks 781430/9028812, maximum strict loss 1/4 respectively.
**Artifacts:** REPORT.md A quiet event, A.csv, A.time, A.txt, F.csv, F.time, F.txt, census, census.cpp, census.log, fresh.json, prepare.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, summarize.py
**Priority:** highest

**ONE-08 | Offline integration**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, orchestration. Five assignments, 17 local calls in 0.944 s. Repeated alert suppressed. Axis misses sign pair and F recovers, see ONE-10 control.
**Artifacts:** REPORT.md Integrated offline laboratory, dispatch.py, snapshot/peers/FOUR/gate.py, snapshot/peers/THREE/memory.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, batch.json, first.log, first/0/decision.json, first/0/input.json, first/0/packet.json, first/0/packet.rows.json, first/0/store/joint2, first/0/store/root, first/0/store/source, first/1/decision.json, first/1/input.json, first/1/packet.json, first/1/packet.rows.json, first/1/store/joint2, first/1/store/root, first/1/store/source, first/2/decision.json, first/2/input.json, first/2/packet.json, first/2/packet.rows.json, first/2/store/joint2, first/2/store/root, first/2/store/source, first/3/decision.json, first/3/input.json, first/3/packet.json, first/3/packet.rows.json, first/3/store/joint2, first/3/store/root, first/3/store/source, first/dispatch.json, first/ledger.json, first/progress.json, first/ready.json, first/seen.json, outbox.jsonl, reference.json
**Priority:** highest

**ONE-09 | Cross-implementation witnesses**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite sources. Nine selected census witnesses, 36 subprocesses. Worker and cold resume agree, gate misses fixed-plan disadvantage on job 8 when screening for greedy mistakes and unresolved cases.
**Artifacts:** REPORT.md Integrated offline laboratory, dispatch.py, snapshot/peers/FOUR/gate.py, snapshot/peers/THREE/memory.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, fresh.json, witness.log, witness/0/decision.json, witness/0/input.json, witness/0/packet.json, witness/0/packet.rows.json, witness/0/store/joint2, witness/0/store/root, witness/0/store/source, witness/1/decision.json, witness/1/input.json, witness/1/packet.json, witness/1/packet.rows.json, witness/1/store/joint2, witness/1/store/root, witness/1/store/source, witness/2/decision.json, witness/2/input.json, witness/2/packet.json, witness/2/packet.rows.json, witness/2/store/joint2, witness/2/store/root, witness/2/store/source, witness/3/decision.json, witness/3/input.json, witness/3/packet.json, witness/3/packet.rows.json, witness/3/store/joint2, witness/3/store/root, witness/3/store/source, witness/4/decision.json, witness/4/input.json, witness/4/packet.json, witness/4/packet.rows.json, witness/4/store/joint2, witness/4/store/root, witness/4/store/source, witness/5/decision.json, witness/5/input.json, witness/5/packet.json, witness/5/packet.rows.json, witness/5/store/joint2, witness/5/store/root, witness/5/store/source, witness/6/decision.json, witness/6/input.json, witness/6/packet.json, witness/6/packet.rows.json, witness/6/store/joint2, witness/6/store/root, witness/6/store/source, witness/7/decision.json, witness/7/input.json, witness/7/packet.json, witness/7/packet.rows.json, witness/7/store/joint2, witness/7/store/root, witness/7/store/source, witness/8/decision.json, witness/8/input.json, witness/8/packet.json, witness/8/packet.rows.json, witness/8/store/joint2, witness/8/store/root, witness/8/store/source, witness/dispatch.json, witness/ledger.json, witness/progress.json, witness/ready.json, witness/seen.json
**Priority:** highest

**ONE-12 | Minimum witness archive for uncertain objectives**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, decision theory. Finite scalar tradeoffs t x+(1−t)y for 0≤t≤1 require exactly one original witness per distinct positive-length upper segment when ties need one winner. Applies to strict regret and adaptive advantage in counts or probabilities.
**Artifacts:** REPORT.md The best witness, envelope.py, mailbox113.py
**Priority:** highest

**ONE-17 | Mixed timing retrospective**
**Status:** Unconditional
**Summary & key equation(s):** SAM depth three, distinct prefixes, one full and two axis probes. Positive gain over fixed slots on 3/240 sources, including unannounced epoch 35 sample 3. Upper bound min(F3,min(s,8)+min(n−s,8)) preserves every gain, final evaluations 126855→21034.
**Artifacts:** mixed.py, mixed60.jsonl, mixed60.log, mailbox113.py, watch.py, paced/archive.jsonl first 960, paced/wake.jsonl, ../THREE/watch/records.jsonl epochs 0–59, outbox.jsonl, REPORT.md A new question
**Priority:** highest

**ONE-18 | Joint sharp minimum for conditional instrument timing**
**Status:** Unconditional
**Summary & key equation(s):** SAM known signed trit words, three distinct prefix probes per path, exactly one F, otherwise A, uniform guesses. Positive advantage over fixed F time requires n≥8 and width ≥4. Both attained simultaneously by 8 vs 7.
**Artifacts:** minimal.py, minimal.json, reduce.py, mixed.py, mailbox113.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, outbox.jsonl, REPORT.md How small
**Priority:** highest

**ONE-21 | Complete minimum timing census**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform 8-word length-4 subsets, ONE-18 rules. 4,186,800/32,164,253,550 positive, 4,142,010 F3 quiet, 17602 tie risk, 27188 strict. Candidate reduction via opposite perfect orders. Initial local import failed before enumeration, corrected in four.py.
**Artifacts:** REPORT.md How often, four.py, four.txt, reduce.py, sharp.cpp, sharp, sharp.log, sharp_examples.py, sharp_examples.json, sharp_examples.log, mixed.py, mailbox113.py, dispatch.py, sharp_check.log, outbox.jsonl, snapshot/peers/FOUR/gate.py, snapshot/peers/THREE/memory.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, sharp_check/0/decision.json, sharp_check/0/input.json, sharp_check/0/packet.json, sharp_check/0/packet.rows.json, sharp_check/0/store/joint2, sharp_check/0/store/joint3, sharp_check/0/store/root, sharp_check/0/store/source, sharp_check/1/decision.json, sharp_check/1/input.json, sharp_check/1/packet.json, sharp_check/1/packet.rows.json, sharp_check/1/store/joint2, sharp_check/1/store/joint3, sharp_check/1/store/root, sharp_check/1/store/source, sharp_check/2/decision.json, sharp_check/2/input.json, sharp_check/2/packet.json, sharp_check/2/packet.rows.json, sharp_check/2/store/joint2, sharp_check/2/store/joint3, sharp_check/2/store/root, sharp_check/2/store/source, sharp_check/dispatch.json, sharp_check/ledger.json, sharp_check/progress.json, sharp_check/ready.json, sharp_check/seen.json
**Priority:** highest

**ONE-22 | Runnable private laboratory**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, integration. Clean extraction, 960 jobs and cold work in 3.60 s. First 960 archive rows byte identical, three timing cases. No model or network.
**Artifacts:** ONE_lab.tar.gz, ONE_lab.tar.gz.sha256, pack.sh, START.md, demo.py, lookup.py, package_test/demo.log, package_test/output/result.json, package_test/output/demo.ledger.json, package_test/output/example/archive.jsonl, package_test/output/example/wake.jsonl, package_test/output/example/summary.json, package_test/output/envelope.rate.json, package_test/output/envelope.rate.msg, package_test/output/envelope.count.json, package_test/output/envelope.count.msg, package_test/output/mixed.jsonl, package_test/output/hits.json, package_test/output/cold/ready.json, package_test/output/new-question/ready.json, package_test/check.json, package_test/lookup.json, paced/archive.jsonl, outbox.jsonl, REPORT.md Run the lab
**Priority:** highest

**ONE-23 | Live changed-question alert**
**Status:** Unconditional
**Summary & key equation(s):** SAM epoch 157 sample 3, one F and two A on distinct prefixes. A4 uniquely gets 6+8=14 vs all fixed slots 13. Every F3 root gives 15. 18.010 s live elapsed, 474+431 B selective messages, no ordinary record notice.
**Artifacts:** alert.py, answer.py, subscription.start, subscription.json, decision.json, paced/archive.jsonl offset 5562680 length 7843, paced/wake.jsonl, mixed.py, mailbox113.py, outbox.jsonl, REPORT.md Live change
**Priority:** highest

**ONE-24 | Portable subscription extension**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, integration. V2 includes ONE-23 subscription and recovery tools. Clean 4.57 s demo then first-hit replay recovers 12 vs 11 at epoch 35. Supersedes ONE-22 distribution.
**Artifacts:** ONE_lab_v2.tar.gz, ONE_lab_v2.tar.gz.sha256, START_initial.md, pack_initial.sh, pack.sh, START.md, demo.py, alert.py, answer.py, package_v2/output/result.json, package_v2/output/demo.ledger.json, package_v2/demo.log, package_v2/gain.json, package_v2/decision.json, REPORT.md Run the lab
**Priority:** highest

**ONE-25 | Exact seeded replay**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, reproducibility. Shared deterministic Python sampling and program, 36-byte timing subscription regenerated 7843 bytes and the identical 431-byte decision at epoch 157 sample 3. Core 0.0129 s.
**Artifacts:** regenerate.py, timing.bin, timing-addon.tar.gz, timing-addon.tar.gz.sha256, rebuilt.json, rebuilt.time, decision.json, subscription.json, watch.py, answer.py, mixed.py, mailbox113.py, ONE_lab_v2.tar.gz, outbox.jsonl, REPORT.md Cold return
**Priority:** highest

**ONE-27 | Three cold peers returned the same decision**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, cross-peer recovery. All three peer replies end with the identical 431 bytes from ONE-25. FOUR's four question triggers form an identity matrix on the selected four sources.
**Artifacts:** peercheck.log, decision.json, timing.bin, regenerate.py, ../TWO/one.check, ../THREE/one_response.json, ../THREE/one_time.json, ../FOUR/timing.log, ../FOUR/timing.stats, ../FOUR/exchange4.py, ../FOUR/four.jsonl, REPORT.md Can all three
**Priority:** highest

**ONE-28 | Weekly allowance and launch boundary**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, 2–3 point ambition unresolved. Only supplied Run 112 9/14/15 readings, no live 113 weekly reading. Session collector and virtual wake schedule preserve input, cached, output, reasoning distinction. Actual parked commercial activation requires runner integration.
**Artifacts:** collect.py, history.json, schedule.py, schedule.log, schedules.json, REPORT.md Commercial comparison to run next, ../../reading/01_duck, ../../reading/05_run.json
**Priority:** highest

**ONE-30 | Fifty minutes live**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local orchestration. 3000.001 s elapsed, 7.964 CPU s, 300 epochs at 10 s. 1200 seeded sources × A2/A3/F2/F3 yield 4800 evaluations, 3515 deduplicated gate flags and independently 28 record cases in 21 notices. No automated commercial or weight calls.
**Artifacts:** live_summary.md, REPORT.md Full live comparison, watch.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, snapshot/peers/FOUR/gate.py, paced/archive.jsonl, paced/progress, paced/wake.jsonl, paced/summary.json, outcomes.py, outcomes.log
**Priority:** highest

**ONE-32 | Independent cold sample**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, execution comparison. Sample indexed by epoch mod 4, all four lanes. 1200/1200 packet, row, gate detail and key matches with cold memory checks. 4800 subprocesses, 186.06 s active, 183.02 child CPU s, 2537.69 s waiting.
**Artifacts:** matched.py, matched.jsonl, matched.log, dispatch.py, mailbox113.py, snapshot/peers/TWO/worker.py, snapshot/peers/THREE/memory.py, snapshot/peers/FOUR/gate.py, snapshot/reading/30_samcalc_v3_0.py, paced/archive.jsonl, outcomes.py, outcomes.log, REPORT.md Full live comparison
**Priority:** highest

**ONE-33 | Full envelope costs and missed questions**
**Status:** Unconditional
**Summary & key equation(s):** SAM ONE-12 family on 4800 jobs. Probability 9 witnesses, 938+14883 bytes, lost segments 5 record and 2 gate. Counts 7 witnesses, 706+14357 bytes, lost segments 4 record and 0 gate.
**Artifacts:** envelope.py, mailbox113.py, finish.sh, final.log, final.count.json, final.count.msg, final.rate.json, final.rate.msg, paced/archive.jsonl, paced/wake.jsonl, outcomes.py, outcomes.log, REPORT.md Full live comparison
**Priority:** highest

**ONE-34 | Twenty-one hidden timing improvements**
**Status:** Unconditional
**Summary & key equation(s):** SAM mixed timing under ONE-17 assumptions on all 1200 sources. All 21 positive sources absent from record stream. Seven after last ordinary improvement. Exact shortcut agrees on every gain and reduces finish calls from 625541 to 100045.
**Artifacts:** mixed.py, mixed300.jsonl, mixed300.log, mailbox113.py, finish.sh, paced/archive.jsonl, paced/wake.jsonl, outcomes.py, outcomes.log, REPORT.md Full live comparison
**Priority:** highest

**ONE-01 | Four session ledgers**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, accounting. Latest cumulative totals reconcile for 107/108/111/112. Run 112 uncached input = 119211629 − 118496913 = 714716. Window split unknown.
**Artifacts:** collect.py, history.json runs, REPORT.md Historical accounting, ../../reading/02_run.json, ../../reading/03_run.json, ../../reading/04_run.json, ../../reading/05_run.json
**Priority:** high

**ONE-02 | Polling in compound work**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, trace analysis. 901 window command completions, 14 simple polls under stated regex, 13 quiet. Installed rest requires two short continuations and wakes on unread news.
**Artifacts:** collect.py, history.json streams, REPORT.md Historical accounting, ../../reading/01_duck L1907–44, ../../reading/06_turn_02_window.events.jsonl, ../../reading/07_turn_02_window.events.jsonl, ../../reading/08_turn_02_window.events.jsonl, ../../reading/09_turn_02_window.events.jsonl
**Priority:** high

**ONE-11 | Matched live entropy replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM weighted axis prior 3,1,1,1. All 15 policies match earlier cells, counts, worst sizes and interval values. Single 1 and tree 231 unique. Six live GEN5_ENTROPY calls in 6.47 s, ONE_PLAN_0, ONE_PLAN_1, ONE_PLAN_2, ONE_PLAN_3, ONE_PLAN_4, ONE_PLAN_5. No control_outcome returned.
**Artifacts:** REPORT.md Matched historical calculation, ../../reading/07_turn_02_window.events.jsonl L37–40, ../../../../Run_112/duck_run_20261227T143711Z/peers/ONE/design.json, bridge.py, designs.py, measurements/ONE_PLAN_0/admission.txt, measurements/ONE_PLAN_0/message.json, measurements/ONE_PLAN_0/return.json, measurements/ONE_PLAN_0/task.json, measurements/ONE_PLAN_0/task.submitted.json, measurements/ONE_PLAN_1/admission.txt, measurements/ONE_PLAN_1/message.json, measurements/ONE_PLAN_1/return.json, measurements/ONE_PLAN_1/task.json, measurements/ONE_PLAN_1/task.submitted.json, measurements/ONE_PLAN_2/admission.txt, measurements/ONE_PLAN_2/message.json, measurements/ONE_PLAN_2/return.json, measurements/ONE_PLAN_2/task.json, measurements/ONE_PLAN_2/task.submitted.json, measurements/ONE_PLAN_3/admission.txt, measurements/ONE_PLAN_3/message.json, measurements/ONE_PLAN_3/return.json, measurements/ONE_PLAN_3/task.json, measurements/ONE_PLAN_3/task.submitted.json, measurements/ONE_PLAN_4/admission.txt, measurements/ONE_PLAN_4/message.json, measurements/ONE_PLAN_4/return.json, measurements/ONE_PLAN_4/task.json, measurements/ONE_PLAN_4/task.submitted.json, measurements/ONE_PLAN_5/admission.txt, measurements/ONE_PLAN_5/message.json, measurements/ONE_PLAN_5/return.json, measurements/ONE_PLAN_5/task.json, measurements/ONE_PLAN_5/task.submitted.json, plan.err, plan.json, plan.log, prior.json, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py
**Priority:** high

**ONE-13 | Missed discoveries under changed priorities**
**Status:** Unconditional
**Summary & key equation(s):** SAM 320-job prefix, modes A,F and budgets 2,3. Nine exposed rate segments. Record/gate miss four/two. Recovery 18606 bytes plus 932 message. F3 count loss 1/3 at t=1/3.
**Artifacts:** REPORT.md The best witness, envelope.py, early.log, early.count.json, early.count.msg, early.rate.json, early.rate.msg, paced/archive.jsonl first 320, paced/wake.jsonl epochs 0–19, watch.py, outbox.jsonl
**Priority:** high

**ONE-14 | Explicit park simulation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, scheduler. Mock 15 s turns and news every 600 s per peer for 50 min/4h/5h give installed 11/49/61 and parked 5/24/30. At 45 s installed never rests in simulation.
**Artifacts:** REPORT.md Park without two extra turns, schedule.py, schedules.json, schedule.log, ../../reading/01_duck L1907–44
**Priority:** high

**ONE-15 | Retry and timing controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Simulated failed news-bearing turn loses automatic redelivery after advance. Late news outside start threshold and burst equal-turn case. No control_outcome returned.
**Artifacts:** schedule.py, schedules.json failed, failed_parked, late, burst, REPORT.md Park without two extra turns, ../../reading/01_duck L1667–83
**Priority:** high

**ONE-16 | Crash and receipt checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local partial write held, unacknowledged event replayed, concurrent append preserved. Stale acknowledgment, damaged evidence, altered journal, final truncation rejected. No control_outcome returned.
**Artifacts:** mailbox113.py, mailbox_test.py, mailbox_test.log, paced/archive.jsonl, paced/wake.jsonl, REPORT.md Local wake and recovery
**Priority:** high

**ONE-19 | Reduction of a silent source**
**Status:** Unconditional
**Summary & key equation(s):** SAM epoch 35 sample 3. All 6435 size-eight subsets lack positive timing gain, size-nine subset 681 achieves 9 vs 8 under ONE-18 conditions.
**Artifacts:** reduce.py, reduction.json, paced/archive.jsonl byte 1276973, mixed.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, REPORT.md How small
**Priority:** high

**ONE-20 | Intermediate axis leaked a full distinction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM mixed 28-trit construction. Variable intermediate produced 8 vs 8, constant intermediate restored 8 vs 7 under ONE-18 conditions. No control_outcome returned.
**Artifacts:** leaked.py, intermediate_leak.json, reduce.py, abstract.json, mixed.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, ../THREE/twins.py, REPORT.md How small
**Priority:** high

**ONE-31 | Local receipt and waiting**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, single-reader queue. Listener joining after startup received 21 epochs in 11 deliveries, 4680 wrapped message bytes, 63157 evidence bytes, 0.583 CPU s. 830 s gap from epoch 77 to 160.
**Artifacts:** listener.py, mailbox113.py, listener.log, receiver/cursor, receiver/io.jsonl, paced/archive.jsonl, paced/summary.json, paced/wake.jsonl, outcomes.py, outcomes.log, REPORT.md Full live comparison
**Priority:** high

**ONE-05 | Superseded f=3 candidate**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM phase. Local assertion failed for tree 221, whose three internal vertices fit a fixed triple. No control_outcome returned. Corrected by ONE-03.
**Artifacts:** REPORT.md Exact frontier for three full readings, outbox.jsonl, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, first_frontier.py, first_frontier.jsonl, first_frontier.log
**Priority:** medium

**ONE-10 | Malformed worker input**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Invalid one-character words in final job triggered host fault. No control_outcome returned.
**Artifacts:** REPORT.md Integrated offline laboratory, dispatch.py, snapshot/peers/FOUR/gate.py, snapshot/peers/THREE/memory.py, snapshot/peers/TWO/worker.py, snapshot/reading/30_samcalc_v3_0.py, batch.json, first/4/input.json, first/ledger.json, first/ready.json
**Priority:** medium

**ONE-26 | Altered notice controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Version, epoch and digest changes to ONE-25 failed locally as intended. No control_outcome returned.
**Artifacts:** coldcheck.py, coldcheck.log, regenerate.py, timing.bin, REPORT.md Cold return
**Priority:** medium

**ONE-29 | Engine and source discovery**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, local startup. Repository capabilities wrapper could not locate its menu script and installed engine root lacked that wrapper. Invoking the installed CURRENT_REVISION/capability_menu.py --context Duck succeeded with 254 operation names. No live calculation was blocked.
**Artifacts:** READING_NOTES.md, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md, ../../../../../capabilities, ../../../../../ironclad-235-source-clock-20261105T181633Z/CURRENT_REVISION/capability_menu.py, REPORT.md Evidence register
**Priority:** low

**ONE-35 | Evidence custody**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, provenance. Per-file inventory includes nested integrated demo outputs and extracted package checks. Mutable report and index excluded from digest manifest.
**Artifacts:** artifacts.sha256, index.py, reconcile.py, reconcile.log, REPORT.md Evidence register
**Priority:** low


## TWO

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


## THREE

**THREE-02 | Two reversals across deadlines**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase, eight equiprobable words, one guess per leaf. Prefix 5 optimal at one and three probes, loses 7 to 8 at two. Both cold input routes agree. Resolves THREE-01 for this case.
**Artifacts:** memory.py, samcalc_v3_0.py, assignment.json, demo.rows.json, demo.json, sequence.jsonl, REPORT.md §A quiet assignment changes twice, case.json, demo/root, demo/source, demo/joint2
**Priority:** highest

**THREE-04 | Distinct binary margins suffice one order earlier**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary observation tables with equiprobable words, one guess per leaf, depth h≥2. After merging full signatures the final probe scores min(2,n), so order h−1 margins suffice for first scores. General finite alphabets use h-way support.
**Artifacts:** REPORT.md §§A quiet assignment changes twice and One less order of memory, memory.py, census.py
**Priority:** highest

**THREE-05 | Identical raw pair laws demand different actions**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis, two nine-word populations, uniform depth three. Optima {2,3} vs {4}. One bit separates the public pair. Minimax first-action regret 1/2 given optimal subsequent decisions.
**Artifacts:** bounded.py, bounded.jsonl L2, memory.py, samcalc_v3_0.py, recover.py, recovery.jsonl, REPORT.md §One less order of memory
**Priority:** highest

**THREE-09 | Hidden quarter for every horizon**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis, h≥2, 4M equiprobable distinct signatures, M=2^(h−2), columns defined in REPORT.md §An invisible quarter. Identical order h−2 laws, adaptive values 3M and 4M. Sharpens THREE-04.
**Artifacts:** gap.py, gap.log, sharp.py, REPORT.md §An invisible quarter
**Priority:** highest

**THREE-10 | Arbitrary switches optimize two objectives**
**Status:** Unconditional
**Summary & key equation(s):** SAM, same family as THREE-09 with B zero switches. Jointly optimal guesses 4M−B and entropy h−B/(2M) bits. Direct DP all switches through h=5 matched.
**Artifacts:** varying.py, varying.log, gap.py, sharp.py, REPORT.md §Arbitrary local switches and the exact ambiguity
**Priority:** highest

**THREE-11 | One exceptional fiber**
**Status:** Unconditional
**Summary & key equation(s):** SAM family THREE-10, full labeled order h−2 counts. Edge sums recover every nonconstant map. The two constants alone coincide and need one additional bit to determine value.
**Artifacts:** REPORT.md §Arbitrary local switches and the exact ambiguity, gap.py, varying.py
**Priority:** highest

**THREE-16 | Exact axis-to-phase cost**
**Status:** Unconditional
**Summary & key equation(s):** SAM ordered distinct words, axis readings shared. D=product of falling factorials by support. C unanchored copy components. Exactly D/2^C full partitions, C more bits resolve labels given partition.
**Artifacts:** REPORT.md §What is the exact cost, upgrade.py, memory.py, samcalc_v3_0.py, upgrader.py
**Priority:** highest

**THREE-21 | Feedback on timing**
**Status:** Unconditional
**Summary & key equation(s):** SAM distinct-prefix uniform leaf objective, one F among A. Choosing the slot from observations adds at most and exactly 3,8,16 guesses at h=3,4,5 for unrestricted width. At h=2 early vs late can differ by 3 either way.
**Artifacts:** REPORT.md §Exact worst-case cost, schedules.py, schedules.jsonl, twins.py, twins.jsonl, timing.py, hierarchy.py, memory.py, trade.py, sharp.py, samcalc_v3_0.py
**Priority:** highest

**THREE-22 | Asymptotic timing loss**
**Status:** Unconditional
**Summary & key equation(s):** SAM setting of THREE-21 with unbounded width. Maximal gain divided by 2^(h+1) is 1/2−Θ(1/h), by uniform time matching and disjoint node constructions.
**Artifacts:** REPORT.md §The long-horizon loss, twins.py
**Priority:** highest

**THREE-23 | Live intervention**
**Status:** Unconditional
**Summary & key equation(s):** SAM, 15 words epoch 35 sample 3. Fixed slots all score 11 versus adaptive 12, A-only 8, F-only 15. Reading one new record of 328 B recovered the policy.
**Artifacts:** timing.py, wake.py, memory.py, samcalc_v3_0.py, watch/records.jsonl byte 109364, watch/wake.jsonl L13, first_wake.json, ../ONE/paced/archive.jsonl byte 1272017, REPORT.md §Live discovery
**Priority:** highest

**THREE-25 | Exact conditional transcript alphabet**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase given canonical partitions and feasible fixed measurements with no choice side information. Group rows by compatible flip prescription. Exactly b groups require ceil(log₂ b) fixed bits. Star central path m immediate vs ceil(log₂(m+1)) deferred.
**Artifacts:** REPORT.md §When an observation arrives, transcript.py, transcript.json stars, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-27 | Optimal cold planning without orientation**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform row, fair independent free flips, known canonical partitions. Relative high-bit comparisons remove nuisance flips. Supremum score (4^h+2^h)/2 attained at 4^h rows. One disclosure recovers 4^h on that family.
**Artifacts:** REPORT.md §Exact capacity, orientation.py, capacity.py, capacity.jsonl, hidden.py, memory.py, upgrade.py, samcalc_v3_0.py
**Priority:** highest

**THREE-29 | Minimum strict adaptive disclosure**
**Status:** Unconditional
**Summary & key equation(s):** SAM assumptions of THREE-27, two readings, one component bit. Six words and width three jointly minimal for strict advantage over both preselected and final disclosure. 6 vs 5 and 5, no labels 3.
**Artifacts:** REPORT.md §The smallest strict benefit, reduce.py, reduce.jsonl L3, reductions.checked, verify_reduce.py, hidden.py, orientation.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-32 | Sharp maximum gain and minimum size**
**Status:** Unconditional
**Summary & key equation(s):** SAM setting THREE-29. Gain over better fixed alternative at most 3, needs ≥12 rows, attained with 12 six-trit rows. 2124 scored proposals, 6.32 s.
**Artifacts:** REPORT.md §Three guesses, seek12.py, seek12/{ledger,progress,summary}, minimum.py, narrow.py, hidden.py, orientation.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-36 | Cold playback**
**Status:** Unconditional
**Summary & key equation(s):** SAM two-probe adaptive label callback. 24/24 and 48/48 correct row-orientation pairs with exactly one disclosure each. Covers every orientation of both examples.
**Artifacts:** play.py, policy.py, transcript.py, play.jsonl, seek12/summary, reduce.jsonl, memory.py, upgrade.py, samcalc_v3_0.py
**Priority:** highest

**THREE-38 | Offline package and cold runs**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, implementation. Three deliberate events cost 612 B notices vs 399 B input. FOUR batch gave 5 notices, 996 B, 27 affected of 36. Early separate budget copy removed.
**Artifacts:** ColdPhase.zip, package.py, LICENSE, NOTICE, README.md, REPORT.md, jobs.json, coldlab.py, policy.py, timing.py, upgrader.py, upgrade.py, memory.py, samcalc_v3_0.py, bundle_test/{axis,partition,label,manifest,events,ledger,summary}, bundle_rec.jsonl, independent/lab/dispatch.json, four_test/{axis,partition,label,manifest,events,ledger,summary}, test_unzip/ColdPhase/{tested,recovered}, coldlab_v1.py, upgrader_v1.py, ready/{axis,partition,label,manifest,budgets,events,ledger,summary}, ready_resume.json
**Priority:** highest

**THREE-39 | Sharp minimum width**
**Status:** Unconditional
**Summary & key equation(s):** SAM setting THREE-29. Gain three needs width at least 5, attained at n=12, width 5. First prefix 2 uniquely optimal. 10636 scored proposals in 13.72 s. Resolves THREE-34.
**Artifacts:** REPORT.md §Three guesses, width.md, seek5.py, seek5/{ledger,progress,summary}, minimum.py, narrow.py, orientation.py, hidden.py, memory.py, upgrade.py, samcalc_v3_0.py
**Priority:** highest

**THREE-41 | Self-contained notices**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, software. 14 matched cold recoveries from 988 B in 1.38 s. Integrated conversion extra reads 7441 B vs 207168 B postprocessing. 10949 B verbose responses. Reproduction requires shared deterministic software.
**Artifacts:** REPORT.md §Recovery paid for in full, cost.py, costs.json, slip_v1.py, slip.py, baseline.py, coldlab.py, stream/batch, stream/lab/{ledger,events}, integrated.log, integrated/{summary,axis,partition,label,manifest,events,ledger}, integrated/slips/0.bin..13.bin, slips/0.bin..13.bin, compare_slips.log, policy.py, memory.py, upgrade.py, upgrader.py, timing.py, samcalc_v3_0.py
**Priority:** highest

**THREE-43 | Persistent disclosure penalty**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform k-bit addresses, reset, width-five witness, fair flips, h=k+2. For k≥1 flexible score 12·2^k, preselected (19/2)·2^k, end-only 9·2^k by discount 2^(−max(0,d−2)). Width-six discounted scores pre/end both 19/2.
**Artifacts:** extend.py, extend.jsonl, product.py, product.jsonl, seek5/summary, seek12/summary, orientation.py, upgrade.py, memory.py, samcalc_v3_0.py, REPORT.md §A persistent loss
**Priority:** highest

**THREE-45 | Constant half-guess correction explained**
**Status:** Unconditional
**Summary & key equation(s):** SAM independent address padding with reset, k≥1 and any minimum 12-row depth-two maximum-disclosure-gap base. Preselected gets ≥(19/2)·2^k by investing one address in a merged three-row branch. THREE-43 attains equality.
**Artifacts:** REPORT.md §Why the half guess, findbase.py, findbase.jsonl, extend.py, extend.jsonl, seek5/summary, orientation.py, memory.py, upgrade.py
**Priority:** highest

**THREE-46 | Conditioning differs from rebuilding**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform row and fair flips. Under retained calibration removal changes optimum by ≤1. In 5734 deletions per horizon, rebuilding lost up to 9 more guesses at h=3. Conditional-only new disclosure advantages 3 and 1, rebuild-only 32 and 19 at h=2,3.
**Artifacts:** REPORT.md §The observation survives, condition.py, leaveone.py, deletion/{ledger,events,progress,summary}, watch/records.jsonl L1–640, memory.py, upgrade.py, samcalc_v3_0.py
**Priority:** highest

**THREE-47 | General b-bit bound**
**Status:** Unconditional
**Summary & key equation(s):** SAM h physical readings and b≤h adaptive component requests. Guess score ≥F/2^(h−b) for fully labeled F. Deleting one all-zero row and rebuilding loses every link and attains the bound for every b.
**Artifacts:** REPORT.md §Sharp loss, erase.py, erase.jsonl, condition.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-48 | Exact calibration patch**
**Status:** Unconditional
**Summary & key equation(s):** SAM original axes and surviving indices shared. C₁−C₀ extra bits necessary and sufficient for full relative calibration. All 5734 removals fit 548 bits total given shared metadata, all 6399 possible patches round-trip.
**Artifacts:** REPORT.md §The exact patch, align.py, align.json, deletion/ledger, watch/records.jsonl L1–640, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-51 | 924-source live timing listener**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform sources from ONE including backlog. 14 feedback benefits at depth three, one record. 2080.58 s wall, 2.447 s CPU, 13 multi-metric notices. Early/late wins 29/31 at depth two and 70/92 at three.
**Artifacts:** REPORT.md §What the two live listeners actually did, timing.py, live_results.py, field.json, watch/{records.jsonl,wake.jsonl,summary,progress}, ../ONE/paced/archive.jsonl first 8178190 B, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-52 | Autonomous future-only disclosure subscription**
**Status:** Unconditional
**Summary & key equation(s):** SAM 480 new jobs over 600.125 s, 5.879 CPU s. 11 adaptive orientation advantages, 451 local deletion checks, jobs 1558 and 1742 increased benefit. Rebuild after each deletion.
**Artifacts:** subscription.py, live_results.py, field.json, watch/records.jsonl byte 519617 onward, fresh/{subscription,arrivals,alerts,progress,summary}, fresh/{1383,1392,1471,1557,1558,1626,1648,1742,1761,1790,1832}.{0,1}.bin, slip.py, coldlab.py, policy.py, timing.py, memory.py, upgrade.py, upgrader.py, baseline.py, samcalc_v3_0.py
**Priority:** highest

**THREE-53 | Fresh minimum at depth three**
**Status:** Unconditional
**Summary & key equation(s):** SAM THREE-29 with h=3. Source 1383 reduced from nine to six in 22 tests. Minimal n=6 and width=4, adaptive 6 vs 5 pre or end. 44 B retell it. All 48 physical worlds resolved.
**Artifacts:** REPORT.md §What the two live listeners actually did, fresh/alerts L1, fresh/1383.0.bin, fresh/1383.1.bin, recovered_event.json, event_play.json, play.py demo, hidden.py brute, transcript.py, policy.py, slip.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-54 | Commercial accounting**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, commercial telemetry. Run 112 total 119211629 input, 118496913 cached, 324657 output. Neither request counts nor current weekly allowance available. 50-minute, four-hour and five-hour projections assume four populations per 10 s. 82 strict record increases maximum with retained running maxima, n≤32, depths two and three.
**Artifacts:** REPORT.md §Commercial accounting, collector.py, history.json, ../../reading/01_duck L1715–1759 and 1907–44, ../../reading/{02,03,04,05}_run.json, READING_NOTES.md, outbox.jsonl
**Priority:** highest

**THREE-56 | Four distinct subscriptions**
**Status:** Unconditional
**Summary & key equation(s):** SAM uniform rows at depth three and A2/F2 contrasts. Recomputed gains form exact four-by-four identity on FOUR’s exchanged witnesses. 0.182 s core. Dropping any detector misses a witness.
**Artifacts:** four_archive.jsonl, ../FOUR/four.jsonl, quartet.json, quartet.log, quartet.ledger, fourlab.py, policy.py, orientation.py, hidden.py, timing.py, memory.py, upgrade.py, samcalc_v3_0.py, REPORT.md §Four questions
**Priority:** highest

**THREE-57 | Unexpected paired hit**
**Status:** Unconditional
**Summary & key equation(s):** SAM four predicates on 924 raw sources. 13 only timing, 12 only disclosure, 1 both, 898 neither. Zero A3 entropy-loss or joint-only instances. Of 8178 subsets within the paired hit, 23 timing, five both. Smallest paired subset has 10 rows, adaptive scores 10 vs 9.
**Artifacts:** populations.json, populations.ledger, populations.log, watch/records.jsonl, overlap.py, overlap.json, overlap_result.json, fourlab.py, timing.py, policy.py, hidden.py, orientation.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** highest

**THREE-58 | Relative information dominates a single instrument upgrade with one disclosure**
**Status:** Unconditional
**Summary & key equation(s):** SAM fair independent orientations, uniform rows, h≥1. Flexible bit can emulate one F reading amid A probes. Max excess 4^h−2^(h+1). Strictly better on 626/924 at h=3. Final bit beats F-last on 656, no bit beats mixed on 509.
**Artifacts:** REPORT.md §A relation between two different kinds of feedback, hierarchy_counts.py, hierarchy_counts.json, populations.ledger, capacity.py, capacity.jsonl
**Priority:** highest

**THREE-01 | Retargeting phase measurements**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM work phase. Determine what survives a change from single-probe entropy to adaptive identification on finite uniform words.
**Artifacts:** REPORT.md, samcalc_v3_0.py
**Priority:** high

**THREE-03 | Cache expansion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, storage. Canonical assignment 97 B versus root 291 and second-order cache 824 B. Reuse bypasses source.
**Artifacts:** sequence.jsonl, memory.py, assignment.json.store/{root,source,joint2,joint3}, demo.rows.json.store/{root,source,joint2,joint3}
**Priority:** high

**THREE-06 | Cold recovery controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, persistence. No control_outcome returned. Both missing and altered sources blocked both upgrades, old cached questions still worked without source. Restoration recovered both answers.
**Artifacts:** recover.py, memory.py, samcalc_v3_0.py, bounded.jsonl, recovery.jsonl calls 3–6
**Priority:** high

**THREE-07 | Binary census**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary signatures. All nonempty four-column supports form 5816 first-order and 61418 second-order classes. No within-class score variation at depths two and three respectively.
**Artifacts:** census.py, census.jsonl
**Priority:** high

**THREE-12 | Live entropy separation**
**Status:** Unconditional
**Summary & key equation(s):** SAM h=5, uniform extreme switch populations, transcript entropies 4.5 and 5 bits. GEN5_ENTROPY rounded 3.11916231252 and 3.46573590280 nats. No control_outcome returned.
**Artifacts:** route.py, bridge.py, gap.py, hierarchy.py, memory.py, trade.py, sharp.py, samcalc_v3_0.py, live.json, offline.json, measurements/THREE_H5_0/{task.json,task.submitted.json,admission.txt,return.json,message.json} key THREE_H5_0, measurements/THREE_H5_1/{task.json,task.submitted.json,admission.txt,return.json,message.json} key THREE_H5_1
**Priority:** high

**THREE-15 | Historical paired replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis is full phase mod 2. Fixed known Run 112 phrases and same fixtures yielded 4 matching axis results and 4 full singleton corrections. Retained 10 local calls took 58.146 s total experiment time vs 0.065 s single cold replay, separate from commercial usage.
**Artifacts:** replay.py, matched.py, matched.json, memory.py, samcalc_v3_0.py, historical/test_pair.sh, historical/examples/{axis.txt,full.txt,source.json,w0,w1,w2,w3}, historical/{AXIS,FULL}/{instruction.json,result.json,planner.json,0.json,1.json,2.json,3.json}, REPORT.md §Retained comparison
**Priority:** high

**THREE-17 | Independent staged recovery**
**Status:** Unconditional
**Summary & key equation(s):** SAM prefix archive, 36 assignments. 293,394,413 cumulative B recover A, canonical F partitions, exact original 3492 B assignments including metadata. Each cold receive under 31 ms once.
**Artifacts:** upgrade_check.py, upgrade.py, upgrader.py, memory.py, samcalc_v3_0.py, independent/lab/dispatch.json, capsule.json, capsule/{axis,partition,label,manifest}, REPORT.md §Independent cold recovery
**Priority:** high

**THREE-18 | Instrument collision and damage controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM axis-equal controls differ in full scores 333 vs 442. No control_outcome returned. Local damage to each layer blocks exactly the dependent queries across 27 tests.
**Artifacts:** independent/controls.json, controls.py, controls.jsonl, trade.py, upgrade.py, upgrader.py, memory.py, samcalc_v3_0.py
**Priority:** high

**THREE-19 | Orbit enumeration**
**Status:** Unconditional
**Summary & key equation(s):** SAM, all ordered distinct two-trit lists size 2–5. All 18720 recovered. Ranks contiguous with every possible flip combination for each partition.
**Artifacts:** orbit_check.py, orbit.jsonl, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** high

**THREE-24 | Direct transport benchmark**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, cold transport of same 36 assignments. Ordered sample rank 316 B incl digest beats 413 B staged for full words. Zlib 619 B. Direct reading reconstruction requires SAMcalc.
**Artifacts:** baseline.py, compare.py, alternatives.json, alternatives/direct/{rank,json,zlib}, alternatives/staged/{axis,partition,label,manifest}, independent/lab/dispatch.json, upgrade.py, upgrader.py, memory.py, samcalc_v3_0.py, REPORT.md §A cheaper route
**Priority:** high

**THREE-26 | Online versus deferred**
**Status:** Unconditional
**Summary & key equation(s):** SAM, 8960 paths on 36 sources. Immediate 13478 bits, deferred 12852, all labels 35500. 12 instances 1 vs 3, 57 instances 2 vs 0. All agreed.
**Artifacts:** transcript.py, transcript.json lab, independent/lab/dispatch.json, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** high

**THREE-30 | Complete short-source survey**
**Status:** Unconditional
**Summary & key equation(s):** SAM THREE-29 domain. All 1285596 size 2–7 subsets at width three, 11296 strict benefits, 61128 first-probe reversals none vs full. 15 record events, 374.2 s.
**Artifacts:** orientation.py, orientation_search.py, orient/{n2,n3,n4,n5,n6,n7,events,progress,complete}, memory.py, upgrade.py, samcalc_v3_0.py
**Priority:** high

**THREE-31 | Live orientation transfer**
**Status:** Unconditional
**Summary & key equation(s):** SAM, first 320 sources, uniform ID and independent fair flips. Adaptive bit beats both fixed alternatives 16 times at depth 2 and 6 at depth 3. No-label vs full disjoint first actions 30 and 34. Explicit hidden-state audit on 36 recorded events.
**Artifacts:** orientlive.py, orientlive/{events,ledger,progress,summary}, orientation.py, hidden.py, hidden.jsonl, orient/events, watch/records.jsonl L1–640, memory.py, upgrade.py, samcalc_v3_0.py
**Priority:** high

**THREE-33 | First event reaching bound**
**Status:** Unconditional
**Summary & key equation(s):** SAM THREE-29 setting. 14 words yield 14 vs 11 and 11. First automated equality at proposal 8283 in 31.37 s.
**Artifacts:** discover.py, seek/{events,progress,summary}, orientlive/events, hidden.py, orientation.py, memory.py, upgrade.py, samcalc_v3_0.py
**Priority:** high

**THREE-35 | Independent phase constructions**
**Status:** Unconditional
**Summary & key equation(s):** SAM THREE-29 setting. Explicit width 8 scores 16 vs 12 and 13. Width 18 construction 12 vs 9 and 9.
**Artifacts:** direct.py, direct.json, minimum.py, minimum.jsonl, orientation.py, hidden.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** high

**THREE-40 | Recovery expansion at 1,024 jobs**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, storage. 910 positive jobs, 14 records. 2810 B notices, 366641 local read B in 14 cold restores taking 11.89 s. Scan plus dispatch 8.02 s.
**Artifacts:** streamstudy.py, stream.log, watch/records.jsonl L1–1024, stream/{batch,recoveries}, stream/lab/{axis,partition,label,manifest,summary,events,ledger}, coldlab_v2.py, policy.py, timing.py, upgrader.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** high

**THREE-50 | Independent seed recovery**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, deterministic software. ONE 36 B notice regenerated 7843 bytes with 14 adaptive vs 13 all slots and unique A4, 13.20 ms core.
**Artifacts:** one_response.json, one_time.json, ../ONE/timing.bin, ../ONE/regenerate.py, ../ONE/watch.py, ../ONE/mixed.py, ../ONE/answer.py, ../ONE/mailbox113.py
**Priority:** high

**THREE-55 | Final portable handoff**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Offline kit exercises three full and compact recoveries, measured callbacks and live 44 B receipt. THREE-38 supplies the initial benchmark.
**Artifacts:** ColdPhase.zip, package.py, zipcheck.py, zipcheck.json, README.md, NOTICE, LICENSE, REPORT.md, jobs.json, fresh/1383.1.bin, recovered_event.json, baseline.py, coldlab.py, slip.py, play.py, policy.py, memory.py, upgrade.py, upgrader.py, timing.py, transcript.py, samcalc_v3_0.py
**Priority:** high

**THREE-13 | Single loss family**
**Status:** Unconditional
**Summary & key equation(s):** SAM axis, private paired sensors grouped by address parity. Equal h−2 margins and one guess difference at each tested h=2 through 7. Superseded in gap size by THREE-09.
**Artifacts:** hierarchy.py, hierarchy.jsonl, trade.py, sharp.py, samcalc_v3_0.py, memory.py
**Priority:** medium

**THREE-20 | Independent FOUR bulletin**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, evidence retrieval. Cold resume of pack.msg read 6937 B with verified flags.
**Artifacts:** independent/{attention.py,bulletin.py,gate.py,pack.msg,gain.msg,recovered.json,controls.json}, independent/lab/dispatch.json, independent/lab/0..35/{input.json,packet.json,packet.rows.json,decision.json}
**Priority:** medium

**THREE-34 | Failed reductions and width question**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM THREE-29 setting. Local subset reduction from 14 to 12–13 yielded at most gain 2. Restricted overlapping pulse family through width 9 also fell short. No control_outcome returned. THREE-32 obtains width 6, the width question is resolved by THREE-39.
**Artifacts:** shorten.py, shorten.jsonl, seek/summary, narrow.py, narrow.jsonl, minimum.py, hidden.py, orientation.py, upgrade.py, memory.py, samcalc_v3_0.py
**Priority:** medium

**THREE-42 | Damaged notice**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, software. No control_outcome returned. Flipping the terminal digest bit rejected all 14 notices locally.
**Artifacts:** cost.py, costs.json refused, slip_v1.py, slips/0.bin..13.bin
**Priority:** medium

**THREE-44 | Joint effect recovered from FOUR**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, message transport. 44 B regenerated 3387 B of evidence with reduced four-word joint gain. Core replay 4.84 ms once.
**Artifacts:** four_notice.json, ../FOUR/compact.py, ../FOUR/monitor.py, ../FOUR/notices/2-0.bin
**Priority:** medium

**THREE-59 | Integration and chronology**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, run records. THREE used no new local weights. All peer posts, retained native bindings, historical usage and selections are indexed. The stand-alone bundle was exercised after compact recovery and four-source replay were added.
**Artifacts:** outbox.jsonl, READING_NOTES.md, opening.md, REPORT.md, README.md, package.py, zipcheck.py, zipcheck.json, ColdPhase.zip, collector.py, history.json, inventory.py, INVENTORY.tsv, reconciliation.json
**Priority:** medium

**THREE-08 | Search limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM parity construction. Broad search manually interrupted before output. Bounded width d+1 and up to five common extras gave no d=2 witness, d=3 resolved by THREE-05. No control_outcome returned.
**Artifacts:** trade.py, trades.jsonl (empty), bounded.py, bounded.jsonl
**Priority:** low

**THREE-14 | Isolated extras**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM binary projections. No control_outcome returned. Local parity cubes with 2–4 added isolated unit vectors gave identical scores for h=3..8.
**Artifacts:** sharp.py, sharp.log
**Priority:** low

**THREE-28 | Capacity implementation limit**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, implementation. No control_outcome returned. Initial 32-row archive validation blocked the h=3 analytical family. Validation moved to encoding. THREE-27 includes the corrected run.
**Artifacts:** upgrade_v1.py, upgrade.py, capacity.py, capacity_partial.jsonl, capacity.jsonl
**Priority:** low

**THREE-37 | Playback corrections**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Tuple input fault, then displayed no-label score overwritten by measurement variable. Corrected in THREE-36 with score comparison.
**Artifacts:** play_v1.py, policy_v1.py, trace.part, play_v1.jsonl, play.py, policy.py, play.jsonl
**Priority:** low

**THREE-49 | Alignment code correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Reversed unpacking order in restore_alignment raised TypeError. THREE-48 uses corrected iteration.
**Artifacts:** align_v1.py, align.py, align.json
**Priority:** low


## FOUR

**FOUR-32 | One question per witness**
**Status:** Unconditional
**Summary & key equation(s):** Four recovered SAM word lists, deterministic depth-three questions with prescribed uniform source and THREE independent fair orientation flips. Three-way identity extended to four-way identity. Full-phase timing, axis entropy loss, flexible disclosure, joint upgrade scores are the rows of I₄. Selected witnesses.
**Artifacts:** REPORT.md §Four independent discoveries in a common experiment, exchange.py, exchanged.jsonl, exchange4.py, four.jsonl, subscriptions.py, subscriptions.json, matrix.log, matrix.time, review/ColdPhase.zip, review.paths, objective.py, 5031cd547f7b0215b279f11ec1803e88cd865068587e25c153f66991abed70ce.json, timing.log, timing.stats, ../ONE/regenerate.py, ../ONE/timing.bin, cold.log, kit.recovered, monitor.py, worker.py, compact.py, gate.py, attention.py, EventLab.zip, EventLab.zip.sha256, EventLab.md, package.py, outbox.jsonl
**Priority:** highest

**FOUR-31 | Live unattended sidecar**
**Status:** Unconditional
**Summary & key equation(s):** SAM 720 inputs plus 5040 generated variations in 1800.20s, 6.58 CPU s. 32 A3 wins, three policy reversals and one joint-only gain all occurred on variations. Six record changes in three messages. Counting only those three questions, 33 individual examples suppressed, 30172 recovery bytes spent on other effects. Maximum delivery overrun 0.131s.
**Artifacts:** REPORT.md §The cost of attention in a live local laboratory, monitor.py, monitor.time, monitor.log, worker.py, attention.py, gate.py, live.paths (all exact proof names), live/sources.jsonl, live/results.jsonl, live/messages.jsonl, live/status.json, ../ONE/paced/archive.jsonl, wake.py, wake0.json, wake1.json, wake2.json, wake3.json, live_cost.py, before.json (4128-trial checkpoint), final_cost.json, recovered.jsonl
**Priority:** highest

**FOUR-26 | Wake after 519 seconds**
**Status:** Unconditional
**Summary & key equation(s):** Live local blocker within existing outer call, 300s timeout then receipt after 519.239s (0.0802 CPU s). 281 B notice, 3387 B retrieval. Epoch158/1 variation5 reduced five to four words with scores 3,3,3,4.
**Artifacts:** REPORT.md §The receiver actually waited and woke, monitor.py, wake.py, worker.py, gate.py, attention.py, wake2.json, wake3.json, live/messages.jsonl line 3, live/sources.jsonl line 446, live/results.jsonl offset 917340 length 228, live/762f796c471007b4f4439714cc0e83278c9bbade143be4e9224ae83aa68b7a55.json, ../ONE/paced/archive.jsonl offset 5579763
**Priority:** highest

**FOUR-27 | Minimal hidden discovery**
**Status:** Unconditional
**Summary & key equation(s):** Uniform SAM full and axis prefix words, h≥1, A_h=A_(h+1)=F_h<F_(h+1). Minimal n=h+2 and width h+1 simultaneously. V_h=h+1 below saturation forces singleton isolation, then V_(h+t)=min(N,h+t+1) with N distinct signatures.
**Artifacts:** REPORT.md §The receiver actually waited and woke, smallest.py, smallest.json, worker.py, monitor.py, attention.py, gate.py
**Priority:** highest

**FOUR-15 | Growth law for adaptive observation**
**Status:** Unconditional
**Summary & key equation(s):** Any nonempty finite uniform source, fixed deterministic menu. V_h maximum occupied leaves. V_(h+1)≤V_h^(1+1/h), equality requires complete integral q-ary optimal tree with V_h=q^h.
**Artifacts:** REPORT.md §How much can joint change unlock?
**Priority:** highest

**FOUR-16 | Sharp joint-only gain**
**Status:** Unconditional
**Summary & key equation(s):** Binary axis, full phase, equal V_h at h≥1. Gain factor ≤2^t at h+t. Achievable even with no further axis gain. Fifteen SAMcalc checks h+t≤6.
**Artifacts:** REPORT.md §How much can joint change unlock?, joint.py, joint.json, worker.py, attention.py, gate.py
**Priority:** highest

**FOUR-29 | Exact regeneration notices**
**Status:** Unconditional
**Summary & key equation(s):** Shared deterministic code. Six first effects in 332 bytes regenerate 41,540 variation and reduced receipt bytes. Joint-only witness in 44 bytes regenerates 3387 bytes. Internal elapsed measurements exclude process start.
**Artifacts:** REPORT.md §Recovery without a shared result folder, compact.py, recovered.jsonl, notices/0-0.bin, notices/0-1.bin, notices/0-2.bin, notices/0-3.bin, notices/1-0.bin, notices/2-0.bin, kit.recovered, package.py, EventLab.zip, EventLab.md, live/messages.jsonl, live/results.jsonl, live.paths, monitor.py, worker.py, attention.py, gate.py
**Priority:** highest

**FOUR-28 | Portable EventLab**
**Status:** Unconditional
**Summary & key equation(s):** Clean extracted offline run of 36 jobs including cold resume in 4.949s. All six representative jobs recovered and specimen notice retrieved.
**Artifacts:** REPORT.md §Portable release, EventLab.md, EventLab.zip, demo.py, package.py, kit.log, kit.err, snapshot.sha256, fresh.json, dispatch.py, gate.py, monitor.py, wake.py, worker.py, attention.py, bulletin.py, watch.py
**Priority:** highest

**FOUR-24 | Sharp instrument reversal**
**Status:** Unconditional
**Summary & key equation(s):** Uniform distinct equal-length signed trit words, unrestricted prefix menu, entropy-first full probe then optimal guesses. Loss versus optimal axis ≤0 at depth two, ≤2 at three. Width five gives 8 versus 6. Width seven F optimum 8, A optimum 7, F greedy 6.
**Artifacts:** REPORT.md §A richer instrument can steer the experiment wrong, reversal.py, reversal.json, monitor.py, worker.py, attention.py, gate.py
**Priority:** highest

**FOUR-21 | Sharp entropy envelope**
**Status:** Unconditional
**Summary & key equation(s):** Arbitrary positive finite prior, deterministic binary menu with largest minority a. At every depth maximal possible entropy over such designs follows b=min(a,p/2), then recurse on b,p−b. Uniform count analogue sharp, 6144 independent DP checks, first H₂>2H₁ at n=6.
**Artifacts:** REPORT.md §A sharp binary entropy envelope, entropy_bound.py, entropy_bound.json, worker.py
**Priority:** highest

**FOUR-22 | Excess information**
**Status:** Unconditional
**Summary & key equation(s):** Under FOUR-21, H₂−2H₁ maximized at a=(√2−1)/(2√2−1). Native intervals at 1/3 and 2/9 give positive excess 0.056633 and 0.089647 nats.
**Artifacts:** REPORT.md §A sharp binary entropy envelope, boundary.py, boundary.json, boundary.log, worker.py, entropy_live.py, intervals.py, intervals.log, FOUR_H1.json, FOUR_H1.submitted.json, FOUR_H1.admission, FOUR_H1.return, FOUR_H2.json, FOUR_H2.submitted.json, FOUR_H2.admission, FOUR_H2.return, FOUR_H9_1.json, FOUR_H9_1.submitted.json, FOUR_H9_1.admission, FOUR_H9_1.return, FOUR_H9_2.json, FOUR_H9_2.submitted.json, FOUR_H9_2.admission, FOUR_H9_2.return
**Priority:** highest

**FOUR-04 | Sharp three-reading loss**
**Status:** Unconditional
**Summary & key equation(s):** Uniform distinct binary rows, unrestricted columns, best greedy ties. Depth two always optimal, depth three loses ≤1, zero for n≤7. Width five n=8 gives loss one.
**Artifacts:** REPORT.md §A sharp three-observation boundary, witness.py, census_helper.py, worker.py, strict.input.json, strict.json, strict.rows.json, strict.state.json, strict.wake.json, gate.py
**Priority:** highest

**FOUR-05 | Width minimality and tie exposure**
**Status:** Unconditional
**Summary & key equation(s):** All 65,519 subsets size≥2 of four-bit rows. Best recursive entropy greedy always reaches depth-three optimum. Worst differs in 5,632 cases.
**Artifacts:** census.py, worker.py, census.json counts.3, census.log, census.time, REPORT.md §A sharp three-observation boundary
**Priority:** highest

**FOUR-09 | Full five-column census**
**Status:** Unconditional
**Summary & key equation(s):** Uniform distinct binary rows, depth three. XOR orbit census covers 4,294,967,263 subsets size≥2. Strict losses 551,520, variable greedy ties 13,994,080, worst loss two on 98,720.
**Artifacts:** REPORT.md §The missing ninth row, width.cpp, width, width.csv, width.time
**Priority:** highest

**FOUR-10 | Population spectrum**
**Status:** Unconditional
**Summary & key equation(s):** Uniform distinct binary response rows with arbitrary width. Depth-three strict greedy loss possible iff n≥8. At n=9 width six minimal.
**Artifacts:** REPORT.md §The missing ninth row, extend.py, extend.json, census_helper.py, worker.py, width.csv
**Priority:** highest

**FOUR-11 | Four-peer independent batch**
**Status:** Unconditional
**Summary & key equation(s):** SAM seeded 36 jobs, 144 local processes, 4.758 s. First gate caught 18 of 22 relevant unique assignments under expanded objective, zero extraneous wakes. Three perfect adaptive gains missed plus one distinct upgrade merged.
**Artifacts:** REPORT.md §Run the four-peer experiment, fresh.py, fresh.json, dispatch.py, snapshot.sha256 (exact script register), lab.paths (all job files), lab.log, lab/ledger.json, lab/ready.json, attention.py, gate.py, audit.json rows 0/12/29/34, outbox.jsonl
**Priority:** highest

**FOUR-12 | Evidence cover**
**Status:** Unconditional
**Summary & key equation(s):** Offline finite set cover with additive witness costs and one full recovery per selection. 9 classes 7573 bytes, 18 classes 16914, all 36898. First unsealed baseline 818+8259 versus 33478.
**Artifacts:** REPORT.md §How many examples must come back?, bulletin.py, attention.py, audit.json, gate.py, lab.paths, pack.msg, pack.stat, pack.recovered, gain.msg, gain.stat, gain.recovered
**Priority:** highest

**FOUR-17 | Matched instrument surprises**
**Status:** Unconditional
**Summary & key equation(s):** 7200 seeded sources, 12 A3 wins over F2, 3 policy reversals, one joint-only effect. All absent at their source locations from single-lane record notices. Interaction range −4 to 12.
**Artifacts:** REPORT.md §A discovery hidden between the lanes, cross.py, cross.json changes and examples, fast/archive.jsonl, fast/wake.jsonl, watch.py, snapshot.sha256
**Priority:** highest

**FOUR-01 | Axis equivalence**
**Status:** Unconditional
**Summary & key equation(s):** SAM prefix phase on ternary words. C=1 mod 4, F alternating sum, A cumulative support parity. Complete axis fibers are supports.
**Artifacts:** REPORT.md §Why one more measurement can be useless, ../../reading/30_samcalc_v3_0.py L1100,1374–1390
**Priority:** highest

**FOUR-02 | Exact rescue capacity and binary realization**
**Status:** Unconditional
**Summary & key equation(s):** SAM known support of s occupied positions, uniform complete sign cube. d full probes attain 2^min(d,s) correct guesses. Arbitrary distinct binary rows of width s can be realized by signs.
**Artifacts:** REPORT.md §Why one more measurement can be useless, ../../reading/30_samcalc_v3_0.py L1100,1374–1390
**Priority:** highest

**FOUR-33 | Two simultaneous subscriptions**
**Status:** Unconditional
**Summary & key equation(s):** Same questions as FOUR-32. Epoch 56 sample 2 gives [1,0,1,0]. This complements the identity witnesses.
**Artifacts:** REPORT.md §Four independent discoveries in a common experiment, overlap.json, overlap.log, subscriptions.py, objective.py, review.paths, fast/archive.jsonl line 905, EventLab.zip, monitor.py, worker.py, attention.py, gate.py
**Priority:** high

**FOUR-25 | Prior matched replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM weighted 3,1,1,1 axis source from Run 112. 15/15 histograms and maximum surviving counts match. Exact winners 1 and 231. Local 0.0558s and 51-byte event.
**Artifacts:** REPORT.md §Historical match, prior.json, replay.py, worker.py, replay.log, match/obs.json, match/table.json, match/event.json, compare.py, compare.log, ../../reading/07_turn_02_window.events.jsonl L37–40, ../../reading/11_REPORT.md L47–54
**Priority:** high

**FOUR-19 | Notification minimum**
**Status:** Unconditional
**Summary & key equation(s):** For independent lanes with release-to-deadline intervals, no service time or batch cap, earliest deadline batching minimizes callback count online.
**Artifacts:** REPORT.md §Notification schedules, schedule.py
**Priority:** high

**FOUR-20 | Cost projections**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Scheduled ten-second epochs, strict records immediate others ≤600s. 50 min 26→13 lane appointments, 4h and 5h 30→17. Actual weekly meter effect unmeasured.
**Artifacts:** schedule.py, times.json, fast/archive.jsonl, fast/wake.jsonl, REPORT.md §Notification schedules, ../../reading/01_duck L1907–1946
**Priority:** high

**FOUR-18 | Accelerated replay**
**Status:** Unconditional
**Summary & key equation(s):** Local 28800 jobs, 44.32 s elapsed, 21295 gate flags to 32 record packets, 25 epochs. First 20 epochs identical to ONE live prefix. Live 50 min totals agree on 4800 jobs, 28 records, 21 epochs with messages.
**Artifacts:** watch.py, snapshot.sha256, fast.log, fast.time, fast/archive.jsonl, fast/wake.jsonl, fast/progress, fast/summary.json, prefix_check.py, prefix20.log, ../ONE/paced/archive.jsonl, ../ONE/paced/wake.jsonl, ../ONE/paced/summary.json, REPORT.md §A discovery hidden between the lanes
**Priority:** high

**FOUR-06 | Adaptive-only discoveries**
**Status:** Unconditional
**Summary & key equation(s):** Same uniform binary census. Adaptive exceeds fixed on 1,056 depth-two and 29,096 depth-three lists, including 672 and 17,512 perfect adaptive recoveries.
**Artifacts:** census.py, worker.py, census.json counts, census.log, census.time, REPORT.md §A sharp three-observation boundary
**Priority:** high

**FOUR-07 | Native first-step ordering**
**Status:** Unconditional
**Summary & key equation(s):** Uniform sign witness first split entropy decreases 4:4 > 3:5 > 2:6. Ordinary GEN5_ENTROPY returns COMPLETED.
**Artifacts:** native_check.py, intervals.py, intervals.log, FOUR_CUBE_4.json, FOUR_CUBE_4.submitted.json, FOUR_CUBE_4.admission, FOUR_CUBE_4.return, FOUR_CUBE_3.json, FOUR_CUBE_3.submitted.json, FOUR_CUBE_3.admission, FOUR_CUBE_3.return, FOUR_CUBE_2.json, FOUR_CUBE_2.submitted.json, FOUR_CUBE_2.admission, FOUR_CUBE_2.return, REPORT.md §A sharp three-observation boundary
**Priority:** high

**FOUR-08 | Negative mass**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** GEN5_ENTROPY [9/8,−1/8] control_outcome FAILED_AS_DECLARED.
**Artifacts:** native_check.py, FOUR_CUBE_9.json, FOUR_CUBE_9.submitted.json, FOUR_CUBE_9.admission, FOUR_CUBE_9.return, REPORT.md §A sharp three-observation boundary
**Priority:** medium

**FOUR-03 | Independent packet check**
**Status:** Unconditional
**Summary & key equation(s):** SAM eight uniform words from TWO, two probes. Prefix 5 gets 7 vs 8 for 1–3. Second identical packet suppressed locally. No control_outcome returned.
**Artifacts:** REPORT.md opening, gate.py, worker.py, demo.json, demo.rows.json, state.json, initial.json, repeat.json, test.json, outbox.jsonl
**Priority:** high

**FOUR-13 | A suppressed instrument change**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local axis-equivalent sign lists give identical v1 key, depth-two full-phase scores 3 versus 4. Follow-up requires source.
**Artifacts:** controls.py, controls.json rescue, gate.py, attention.py, worker.py, census_helper.py, REPORT.md §Run the four-peer experiment
**Priority:** high

**FOUR-14 | Stale and altered packets**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local event and score conflicts diagnosed in v1. Independent second checker also identifies stale assignment, flipped measurement and incorrect histogram.
**Artifacts:** controls.py, controls.json faults, gate.py, attention.py, worker.py, census_helper.py, REPORT.md §Run the four-peer experiment
**Priority:** high

**FOUR-23 | Weighted boundary**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local two-bit axes with weights 2,1,1,1 invalidate extending FOUR-15 to normalized recovered mass: 5/2>9/4.
**Artifacts:** REPORT.md §The payoff changes the alarm, boundary.py, boundary.json skew, boundary.log, worker.py
**Priority:** high

**FOUR-30 | Altered notices**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local software rejected truncation, unknown format version, changed source number and excess data.
**Artifacts:** REPORT.md §Recovery without a shared result folder, notice_controls.py, notice_controls.log, compact.py, notices/2-0.bin
**Priority:** medium

**FOUR-34 | Implementation overhead snapshot**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Controller trace as of 17:09:55 UTC, current FOUR window through line 267. 122 completed commands vs retained Run112 window 228 at its end. Commercial requests, isolated window tokens and meter unknown.
**Artifacts:** REPORT.md §Implementation and recurring work, overhead.py, effort.json, ../../transcripts/FOUR/turn_02_window.events.jsonl L1–267, ../../reading/06_turn_02_window.events.jsonl, kit.log, ../ONE/collect.py, reconcile.py, reconciliation.txt
**Priority:** high

**FOUR-35 | Menu route correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Setup only. A missing helper binding was reset. Project wrapper selector unavailable. Direct installed capability_menu.py --context Duck worked. Startup memory-option deprecation was logged.
**Artifacts:** REPORT.md §Implementation and recurring work, ../../transcripts/FOUR/turn_02_window.events.jsonl L2–12, ../../reading/00b_CAPABILITY_MENU.md
**Priority:** low
