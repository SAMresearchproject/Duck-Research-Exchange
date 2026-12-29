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
