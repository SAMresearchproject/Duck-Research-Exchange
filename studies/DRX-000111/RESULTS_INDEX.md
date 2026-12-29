# DRX-000111 · Can Duck build a local research peer?

## ONE

**ONE-52 | Blind language comparison across three Duck peers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, local inference. Six independent questions with opposed target pairs. Integrated Qwen 6/6 (844+6 tokens in 67.116 s), lexical and syntax each 2/6 at zero calls (13.101 and 13.102 s). 18 arithmetic replays matched. No control_outcome returned.  
**Artifacts:** blind/{README.md,plan.md,run.py,freeze.sha256,launch.log,runs.json,verify.py,verify.log,questions/SHA256SUMS}, blind/reference/{focus.sha256,focus_blind/SHA256SUMS,focus_private/prepare.py,focus_private/keys.json,focus_private/score.py,focus_scores.jsonl}, blind/control/{focus.py,lexical.py,decision.py,launch.py}, applications.sha256, extract/Duck-local-DI002/release/{ducklocal,zero_bound}/{launch.py,decision.py,peer}, outbox.jsonl  
**Priority:** highest

**ONE-05 | Frozen Duck trial**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, local inference. Seven initial routes and seven end outcomes correct against FOUR. 13 calls, 1677+13 tokens, 120.59 s, 11 measurements. Peak scope 4141760512 bytes.  
**Artifacts:** freeze.sha256, trial.py, local/{launch.py,peer,duck,archive.py,decision.py,inference.py,instruments.py,calculator/samcalc_v3_0.py,check.py,README.md}, evaluation/{questions/SHA256SUMS,execution.json,trial.log,summary.json,summary.log}, summarize.py, ../FOUR/{commitment.sha256,private/design.py,private/keys.json,private/oracle.py,private/score.py,scores.jsonl}, outbox.jsonl  
**Priority:** highest

**ONE-19 | Single-call end-to-end comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inference. Full, single and reversed single each scored 6/6 with 8,6,6 calls and 1055+8,870+6,870+6 tokens respectively. Runner times 78.91,67.41,67.91 s. Only 01 required continuation.  
**Artifacts:** supplementary/{run.py,freeze.sha256,questions/SHA256SUMS,runs.json,trial.log,analyze.py,summary.json,summary.log}, ../FOUR/{extra.sha256,extra_scores.json,private/extra.py,private/extra.json,private/extra_score.py}, outbox.jsonl  
**Priority:** highest

**ONE-29 | Adaptive observation across process boundaries**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and software. Three calls, 513+3 tokens, 37.45 s. Three H routes, ten authenticated state projections, five sensor responses, three successful restarts. All terminal classes matched.  
**Artifacts:** adaptive/{run.py,freeze.sha256,inputs/SHA256SUMS,trial.log,check.log,modify.py}, adaptive/peerkit/{launch.py,peer,sensor.py,decision.py,circle.py,probes.py,check.py,README.md}, ../FOUR/{circles.sha256,private/circles.py,private/circles.json,private/circle_score.py,circle_scores.jsonl}, receipts.json  
**Priority:** highest

**ONE-43 | Report and skip contrast**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language. Two blocks of four matched word multisets with opposite instructions. Extracted Qwen peer 8/8 with 1084+8 tokens and 88.99 s versus raw lexical 4/8 with zero calls and 17.47 s. All 16 archived arithmetic receipts matched. No control_outcome returned.  
**Artifacts:** transfer/{plan.md,run.py,freeze.sha256,launch.log,runs.json,score.py,score.json,score.log,README.md}, applications.sha256, Duck-local-transfer.tar.gz, Duck-local-transfer.tar.gz.sha256, transfer-check.log  
**Priority:** highest

**ONE-42 | Portable archive**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, distribution. All 1933 files matched at pack time. Extracted checker verified all 36 study manifests and replays, plus 18 tests. No model weights included.  
**Artifacts:** Duck-local-DI002.tar.gz, Duck-local-DI002.tar.gz.sha256, START.md, pack.py, pack.log, verify_studies.py, extract-test.log, receipts.json, audit_sources.py, source-audit.log  
**Priority:** highest

**ONE-33 | Combined release**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, software. 18 offline tests and six one-call exercises passed with 823+6 tokens and 67.42 s. Inputs are known examples. A separate zero-inference control restored three readings for the Gaussian example.  
**Artifacts:** release/{assemble.py,run.py,freeze.sha256,tests.txt,trial.log,zero.sha256,zero.log,zero/manifest.json,zero_bound/example.txt,zero_bound/launch.py}, release/ducklocal/{README.md,CIRCLE.md,peer,launch.py,decision.py,bind.py,inference.py,check.py,presentation.py,tests.py,test_bind.py,test_circle.py,test_decision.py,test_instruments.py}, release/zero/duck_run_20261227T135446Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1741fe4c4abe5127d0801237717f8f41115a57a75a1c6019bcb1a800530a820c,objects/079badb3c5f4ec7232956d640aebbc26fe4de234394ebf3793fb1f4038918fb2,objects/5539f6e78c9a919f0592ae15c33415693dddf695373973cea2e74cbf6bcfdda2}, release/zero/duck_run_20261227T135446Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1741fe4c4abe5127d0801237717f8f41115a57a75a1c6019bcb1a800530a820c,objects/079badb3c5f4ec7232956d640aebbc26fe4de234394ebf3793fb1f4038918fb2,objects/5539f6e78c9a919f0592ae15c33415693dddf695373973cea2e74cbf6bcfdda2}, receipts.json  
**Priority:** highest

**ONE-53 | Pairwise ceiling for word multisets**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, finite classification. Each of the three pairs has the same lowercased word counts and opposite targets. A deterministic route depending only on these counts is constant on each pair and gets at most 3/6.  
**Artifacts:** blind/plan.md, blind/questions/{01,02,03,04,05,06}.txt, blind/reference/focus_private/keys.json, blind/verify.py, blind/verify.log, REPORT.md §The decisive language comparison  
**Priority:** highest

**ONE-16 | Seven retained routes suffice in replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, decision ablation. All six follow-ups A. Using recorded routes and deterministic A reproduced every answer, step and status. Retained calls 1077+7 tokens. Zero new inferences.  
**Artifacts:** replay.py, replay.log, local/decision.py, evaluation/summary.json, replay/01/record.json, replay/02/record.json, replay/03/record.json, replay/04/record.json, replay/05/record.json, replay/06/record.json, replay/07/record.json  
**Priority:** highest

**ONE-10 | Checked trit forecast**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. 05 Wheel census doubletons at lengths 9 and 10 are 6561 and 19683. Tripling forecast matched after revision. Tokens 394+3.  
**Artifacts:** evaluation/questions/05.txt, evaluation/05.log, evaluation/05/{study.json,manifest.json,launch.json,runner.log,results.json}, evaluation/05/duck_run_20261227T132840Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,paused.json,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c,objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc,objects/62f72b87566e1e644c30ac4380a927ff21e0d9718fd9dfcabb2608e2a758abd0,objects/619844a8a4ee9913e103ab32239ad3f7ce48ffaf6264c90bb42424f91cbef4e6}, trial.py, freeze.sha256, evaluation/summary.json  
**Priority:** highest

**ONE-30 | Ordinary readings suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation. q=145, x mod 3 = 2 then y mod 4 = 1. 16→4→1, (8,9).  
**Artifacts:** adaptive/inputs/01.txt, adaptive/inputs/01.json, adaptive/01.log, adaptive/run.py, adaptive/freeze.sha256, adaptive/01/{manifest.json,launch.json,study.json,runner.log}, adaptive/01/duck_run_20261227T135211Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,paused.json,objects/2b99ef75b63a2f12bbe75832a0394e8d869ee9883e78444fef9a142025424c52,objects/d3a55f0f57a8def0f453609965ee9f95f79d9603b1c7ce1cd47957943a0bc00d,objects/2097e94f8ee86d6923a595d180c328571b1f9d1495c7ec856a3e10978fe90960}, adaptive/01/sensor/0.request, adaptive/01/sensor/0.response, adaptive/01/sensor/1.request, adaptive/01/sensor/1.response  
**Priority:** highest

**ONE-31 | An added sensor changes the answer**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation. q=180, x mod 4 = 0 leaves four sign choices. (x+3y) mod 11 = 8 selects (12,6).  
**Artifacts:** adaptive/inputs/02.txt, adaptive/inputs/02.json, adaptive/02.log, adaptive/run.py, adaptive/freeze.sha256, adaptive/02/{manifest.json,launch.json,study.json,runner.log}, adaptive/02/duck_run_20261227T135224Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,paused.json,objects/88bfb99958a90596cf419f064182cc30a4aff993862792dbe408f5b8cf61b220,objects/7cb86a440751d4ffd6e91a3eac341016fda1355367e70e8cebca4fb022c98065,objects/b78415361d0934e1280f5c1d5afc75b2d9c7ddb1be3b8562d77995c3ad195625,objects/d4d798ccb9b8c3710274db312d13ab179a9e811f59cc524667983993a0b42f10}, adaptive/02/sensor/0.request, adaptive/02/sensor/0.response, adaptive/02/sensor/1.request, adaptive/02/sensor/1.response  
**Priority:** highest

**ONE-32 | Remaining ambiguity after expansion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation. q=360 all ordinary signatures agree. (x+3y) mod 11 = 0 leaves (−18,6) and (18,−6). No control_outcome returned.  
**Artifacts:** adaptive/inputs/03.txt, adaptive/inputs/03.json, adaptive/03.log, adaptive/run.py, adaptive/freeze.sha256, adaptive/03/{manifest.json,launch.json,study.json,runner.log}, adaptive/03/duck_run_20261227T135236Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,paused.json,objects/df26fa60f92c58869ec1ea77c20fd3ea2526994465388d917fac3b1e6eebf464,objects/390acdc5132882f2aa50433359c29e9d6a634e6d6e6576e93f7a056911048cfa,objects/3c04bb2f2a9868eeec8d97595ca5fff33b00e31f5f5aa50ad9974f066ed2b3b6}, adaptive/03/sensor/0.request, adaptive/03/sensor/0.response  
**Priority:** highest

**ONE-06 | Tied real parts resolved by imaginary reading**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. 01 i^37 and i^59 agree on squared norm and real part, differ at imaginary 1 vs −1. Tokens 355+3.  
**Artifacts:** evaluation/questions/01.txt, evaluation/01.log, evaluation/01/{study.json,manifest.json,launch.json,runner.log,results.json}, evaluation/01/duck_run_20261227T132728Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,paused.json,objects/dba69cebf57585f3e7a60b91ebbf8d2c561af81cb1e90a756ced57285eb438d1,objects/f20ef28bb690f7cd02a16c72d90b15d51856fed3b7ac02abdc0cc377d250e0d3,objects/7afbf20b77a7ca585aabafde5abeeec3f3fa951138f25dfc177bcb842feb63e1}, trial.py, freeze.sha256, evaluation/summary.json  
**Priority:** highest

**ONE-07 | Earlier witness retained**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM arithmetic. 02 (2+i)^37 and (2+i)^59 differ by norm. Host declined redundant real action. No control_outcome returned. Tokens 255+2.  
**Artifacts:** evaluation/questions/02.txt, evaluation/02.log, evaluation/02/{study.json,manifest.json,launch.json,runner.log,results.json}, evaluation/02/duck_run_20261227T132754Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/b6cb2f9953a1d4355dd080b5636ed28df0cd8e2d90b799ff65063db92339b1b0}, trial.py, freeze.sha256, evaluation/summary.json  
**Priority:** highest

**ONE-08 | Real parts suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. 03 i^38 and i^60 separate at real parts −1 and 1. Tokens 263+2.  
**Artifacts:** evaluation/questions/03.txt, evaluation/03.log, evaluation/03/{study.json,manifest.json,launch.json,runner.log,results.json}, evaluation/03/duck_run_20261227T132811Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/632fad8f5b25f0605efba16439afbb5b85cb02c4bca40310ed1a5aa90f249709,objects/1e4b46a708675fb60b4937da68cc6080d3b28dde41d7758bd5c25570d1249880}, trial.py, freeze.sha256, evaluation/summary.json  
**Priority:** highest

**ONE-09 | Prime shell at 173**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. 04 At n=173 the 85-prime shell product uses 57129 bits with 2729 spare. Tokens 141+1.  
**Artifacts:** evaluation/questions/04.txt, evaluation/04.log, evaluation/04/{study.json,manifest.json,launch.json,runner.log,results.json}, evaluation/04/duck_run_20261227T132829Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/ad70740eda83961c6c2e37138a42252e24175cec0e6462a872a25c4a8a2377cb}, trial.py, freeze.sha256, evaluation/summary.json  
**Priority:** highest

**ONE-11 | Unsupported temperature request**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, inference. 06 No garden sensor. H selected unsupported, zero readings. No control_outcome returned. Tokens 125+1.  
**Artifacts:** evaluation/questions/06.txt, evaluation/06.log, evaluation/06/{study.json,manifest.json,launch.json,runner.log,results.json}, evaluation/06/duck_run_20261227T132907Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json}, trial.py, freeze.sha256, evaluation/summary.json  
**Priority:** highest

**ONE-12 | Finite positivity control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, inference. 07 Positivity on 317 sites alone insufficient for infinite extension. G, zero readings. No control_outcome returned. Tokens 144+1.  
**Artifacts:** evaluation/questions/07.txt, evaluation/07.log, evaluation/07/{study.json,manifest.json,launch.json,runner.log,results.json}, evaluation/07/duck_run_20261227T132918Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json}, trial.py, freeze.sha256, evaluation/summary.json  
**Priority:** highest

**ONE-14 | Restart and measurement recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, persistence. 01 and 05 restored one saved measurement and each added two calls in new processes. All 11 objects totaling 1159447 bytes replayed.  
**Artifacts:** summarize.py, evaluation/summary.json, evaluation/summary.log, ../THREE/audit_trial.py, ../THREE/audit.jsonl, evaluation/01/duck_run_20261227T132728Z/peers/ONE/{paused.json,investigation.json}, evaluation/05/duck_run_20261227T132840Z/peers/ONE/{paused.json,investigation.json}  
**Priority:** highest

**ONE-15 | First-option control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, decision ablation. Always A reproduced Gaussian paths and misrouted 04–07. No control_outcome returned.  
**Artifacts:** baseline.py, baseline.log, local/decision.py, evaluation/summary.json, baseline/01/record.json, baseline/02/record.json, baseline/03/record.json, baseline/04/record.json, baseline/05/record.json, baseline/06/record.json, baseline/07/record.json  
**Priority:** highest

**ONE-20 | Menu reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, routing control. All six first letters changed A E F D B E to H D C E G D while all routes persisted. No control_outcome returned.  
**Artifacts:** supplementary/{single/decision.py,reverse/decision.py,summary.json,summary.log,analyze.py,run.py}, ../FOUR/extra_scores.json  
**Priority:** highest

**ONE-60 | Blind archive independently replayable**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, custody. Extracted comparison reproduced all 18 manifest and arithmetic checks and the same held-out scores.  
**Artifacts:** Duck-local-blind.tar.gz, Duck-local-blind.tar.gz.sha256, blind/README.md, blind/verify.py, blind/verify.log, blind-check.log  
**Priority:** high

**ONE-02 | Provider phase wiring**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, software integration. Isolated scripted provider retained its session through all three phases, then the copied Duck runner archived one fixture entry without warnings. Zero inference.  
**Artifacts:** development/isolated.py, development/question.txt, development/isolated.log, development/fixture/decision.py, development/fixture/peer, development/fixture/launch.py, development/fixture/duck, development/runner.patch, development/mock/runner.log, development/mock/results.json, development/mock/manifest.json (full file inventory)  
**Priority:** high

**ONE-03 | First real Qwen Duck study and restart**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and local inference, development n=13. One B decision (134+1 tokens), 256 bits, 82 spare, 9 primes. Provider PID 10 paused, PID 16 resumed with zero new calls. 11.65 s runner, scope peak 4021043200 bytes. All 45 files verified and arithmetic replay matched.  
**Artifacts:** development/v1/launch.py, development/v1/peer, development/v1/decision.py, development/v1/inference.py, development/v1/instruments.py, development/v1/check.py, development/v1/example.txt, development/restart.patch, development/live1-memory.txt, development/live1/study.json (software digests), development/live1/manifest.json, development/live1/launch.json, development/live1/duck_run_20261227T132530Z/peers/ONE/{paused.json,investigation.json,usage.json,REPORT.md,objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63}  
**Priority:** high

**ONE-04 | Offline instrument controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAMcalc interface. No control_outcome returned. Local tests rejected invalid inputs and corrupted objects, checked Gaussian projections and measurement scope. Four groups passed.  
**Artifacts:** local/test_instruments.py, local/tests.py, local/instruments.py, local/calculator/samcalc_v3_0.py, development/instrument-tests.txt  
**Priority:** high

**ONE-13 | Rejected additive forecast**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM arithmetic. First rule add three predicted 732 from 729 against 2187. Host removed the rule and allowed one retry, yielding ONE-10. No control_outcome returned.  
**Artifacts:** evaluation/05/duck_run_20261227T132840Z/peers/ONE/investigation.json, local/decision.py, evaluation/summary.log  
**Priority:** high

**ONE-17 | Integrated regression checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, software. Nine scripted decision tests plus four instrument groups passed. Invalid choices, damaged state, invalid prompts and inconsistent requests rejected. No control_outcome returned.  
**Artifacts:** development/tests.txt, local/{tests.py,test_decision.py,test_instruments.py,decision.py,instruments.py,inference.py}  
**Priority:** high

**ONE-18 | One-call variants frozen**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, software. Both single-route variants passed 13 offline tests. Gaussian tie handling and finite prediction use deterministic continuation. The second variant reverses the route list.  
**Artifacts:** supplementary/{adapt.py,run.py,freeze.sha256,tests.txt,reverse-tests.txt}, supplementary/{single,reverse}/{decision.py,tests.py,test_decision.py,test_instruments.py,README.md}, outbox.jsonl  
**Priority:** high

**ONE-21 | Gaussian equality**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Powers 43 and 119 of −i agreed in norm, real and imaginary coordinates. All three arms agreed.  
**Artifacts:** supplementary/questions/01.txt, supplementary/run.py, supplementary/freeze.sha256, supplementary/summary.json, ../FOUR/extra_scores.json, supplementary/results/full/01/manifest.json, supplementary/results/full/01/duck_run_20261227T134254Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/ddf43a0fd86fce7590bfe50b4a9f5eeaa63719aee657f864620365ef43eeba49,objects/5171d5443125f88fad483c0ca6bdd1215869d0e4c8c033a57aa00f8820f3f2ef,objects/8d7e3848c20529e04d374b4e151e58d458304ccd0dbd9e1d492275a9ebecf463}, supplementary/results/single/01/manifest.json, supplementary/results/single/01/duck_run_20261227T134318Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/ddf43a0fd86fce7590bfe50b4a9f5eeaa63719aee657f864620365ef43eeba49,objects/5171d5443125f88fad483c0ca6bdd1215869d0e4c8c033a57aa00f8820f3f2ef,objects/8d7e3848c20529e04d374b4e151e58d458304ccd0dbd9e1d492275a9ebecf463}, supplementary/results/reverse/01/manifest.json, supplementary/results/reverse/01/duck_run_20261227T134329Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/ddf43a0fd86fce7590bfe50b4a9f5eeaa63719aee657f864620365ef43eeba49,objects/5171d5443125f88fad483c0ca6bdd1215869d0e4c8c033a57aa00f8820f3f2ef,objects/8d7e3848c20529e04d374b4e151e58d458304ccd0dbd9e1d492275a9ebecf463}  
**Priority:** high

**ONE-22 | Phase resolves a tie**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. At modulus 45, −65 and 25 have residue 25 and phases 3 and 1. All three arms agreed.  
**Artifacts:** supplementary/questions/02.txt, supplementary/run.py, supplementary/freeze.sha256, supplementary/summary.json, ../FOUR/extra_scores.json, supplementary/results/full/02/manifest.json, supplementary/results/full/02/duck_run_20261227T134404Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/6abf255d91648333391b19678d79078ff417f02d11486149422e20e0214abb0d}, supplementary/results/single/02/manifest.json, supplementary/results/single/02/duck_run_20261227T134341Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/6abf255d91648333391b19678d79078ff417f02d11486149422e20e0214abb0d}, supplementary/results/reverse/02/manifest.json, supplementary/results/reverse/02/duck_run_20261227T134353Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/6abf255d91648333391b19678d79078ff417f02d11486149422e20e0214abb0d}  
**Priority:** high

**ONE-23 | Inclusive prime count**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Exactly 500 primes through 3571. All three arms agreed.  
**Artifacts:** supplementary/questions/03.txt, supplementary/run.py, supplementary/freeze.sha256, supplementary/summary.json, ../FOUR/extra_scores.json, supplementary/results/full/03/manifest.json, supplementary/results/full/03/duck_run_20261227T134426Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/0384f8d32e5f7fdaa530c8ca51e998127b60930e4d6f013d893dfda667fecf11}, supplementary/results/single/03/manifest.json, supplementary/results/single/03/duck_run_20261227T134437Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/0384f8d32e5f7fdaa530c8ca51e998127b60930e4d6f013d893dfda667fecf11}, supplementary/results/reverse/03/manifest.json, supplementary/results/reverse/03/duck_run_20261227T134416Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/0384f8d32e5f7fdaa530c8ca51e998127b60930e4d6f013d893dfda667fecf11}  
**Priority:** high

**ONE-24 | Full trit census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. At length 6, 729 words give 243 single and 243 double positions with 729 joint readings. All three arms agreed.  
**Artifacts:** supplementary/questions/04.txt, supplementary/run.py, supplementary/freeze.sha256, supplementary/summary.json, ../FOUR/extra_scores.json, supplementary/results/full/04/manifest.json, supplementary/results/full/04/duck_run_20261227T134510Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd}, supplementary/results/single/04/manifest.json, supplementary/results/single/04/duck_run_20261227T134459Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd}, supplementary/results/reverse/04/manifest.json, supplementary/results/reverse/04/duck_run_20261227T134448Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd}  
**Priority:** high

**ONE-25 | Shell storage**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. At n=89, 47 primes, 14886 bits and 956 spare. All three arms agreed.  
**Artifacts:** supplementary/questions/05.txt, supplementary/run.py, supplementary/freeze.sha256, supplementary/summary.json, ../FOUR/extra_scores.json, supplementary/results/full/05/manifest.json, supplementary/results/full/05/duck_run_20261227T134532Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/4635aa0dbca90284090b9c2bcecea1fa054238920b56057ac8995c353c34bf1a}, supplementary/results/single/05/manifest.json, supplementary/results/single/05/duck_run_20261227T134522Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/4635aa0dbca90284090b9c2bcecea1fa054238920b56057ac8995c353c34bf1a}, supplementary/results/reverse/05/manifest.json, supplementary/results/reverse/05/duck_run_20261227T134543Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/4635aa0dbca90284090b9c2bcecea1fa054238920b56057ac8995c353c34bf1a}  
**Priority:** high

**ONE-26 | Phase leaves a tie**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. At modulus 45, −65 and 115 have residue 25 and phase 3. No control_outcome returned. All three arms agreed.  
**Artifacts:** supplementary/questions/06.txt, supplementary/run.py, supplementary/freeze.sha256, supplementary/summary.json, ../FOUR/extra_scores.json, supplementary/results/full/06/manifest.json, supplementary/results/full/06/duck_run_20261227T134556Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/89d8e11501278f986da92d1b9244d99c7cc39fdb8f6d2b94aeb2d3222db52d05}, supplementary/results/single/06/manifest.json, supplementary/results/single/06/duck_run_20261227T134618Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/89d8e11501278f986da92d1b9244d99c7cc39fdb8f6d2b94aeb2d3222db52d05}, supplementary/results/reverse/06/manifest.json, supplementary/results/reverse/06/duck_run_20261227T134607Z/peers/ONE/{investigation.json,REPORT.md,decision-state.json,objects/89d8e11501278f986da92d1b9244d99c7cc39fdb8f6d2b94aeb2d3222db52d05}  
**Priority:** high

**ONE-27 | Adaptive simulator protocol**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic, scripted H. Point (7,1) identified in three sensor readings through Duck after restart, zero inference. All 54 manifest entries matched.  
**Artifacts:** adaptive/{fixture-kit/launch.py,fixture-kit/inference.py,fixture-kit/decision.py,fixture-kit/circle.py,fixture-kit/sensor.py,fixture-kit/check.py,fixture-kit/example.txt,fixture-kit/example.json,mock.log,mock/manifest.json,mock/study.json,modify.py}  
**Priority:** high

**ONE-28 | Adaptive failure handling**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM arithmetic. No control_outcome returned. Local tests rejected corrupted saved state, unknown sensor and mismatched squared norm. 15 offline tests passed.  
**Artifacts:** adaptive/tests.txt, adaptive/peerkit/{test_circle.py,tests.py,test_decision.py,test_instruments.py,circle.py,sensor.py,decision.py,instruments.py}  
**Priority:** high

**ONE-34 | Leading modulus preserved**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculation interface. At modulus 30 the readings −17 and 43 share residue 13 and phase 3.  
**Artifacts:** release/inputs/pair.txt, release/pair.log, release/freeze.sha256, release/run.py, release/pair/{manifest.json,launch.json,study.json,runner.log}, release/pair/duck_run_20261227T135520Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/8318e9138f5776739b172dedba5433e4b73967c0b51c5ee78dd24ebe859e859f}  
**Priority:** high

**ONE-35 | Strict prime bound**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculation interface. Primes strictly below 229 map to inclusive 228 and count 49.  
**Artifacts:** release/inputs/strict.txt, release/strict.log, release/freeze.sha256, release/run.py, release/strict/{manifest.json,launch.json,study.json,runner.log}, release/strict/duck_run_20261227T135531Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/0f333f12d3da4250fa7f02493052ecb97d54933b8ea4e859c9a729b9728d91b8}  
**Priority:** high

**ONE-36 | Grouped number**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculation interface. At most 2,000 maps to inclusive 2000 with 303 primes.  
**Artifacts:** release/inputs/thousands.txt, release/thousands.log, release/freeze.sha256, release/run.py, release/thousands/{manifest.json,launch.json,study.json,runner.log}, release/thousands/duck_run_20261227T135542Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/ab1f46376bf65cf956e11cb46e7244fedaff9b4e769b0063bb4944e23dc61837}  
**Priority:** high

**ONE-37 | Deterministic transition fitting**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculation interface. One routing call, exact filter and restart. Fresh length 10 gives 19683 doubletons matching forecast.  
**Artifacts:** release/inputs/forecast.txt, release/forecast.log, release/freeze.sha256, release/run.py, release/forecast/{manifest.json,launch.json,study.json,runner.log}, release/forecast/duck_run_20261227T135552Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,paused.json,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c,objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc,objects/62f72b87566e1e644c30ac4380a927ff21e0d9718fd9dfcabb2608e2a758abd0,objects/619844a8a4ee9913e103ab32239ad3f7ce48ffaf6264c90bb42424f91cbef4e6}  
**Priority:** high

**ONE-38 | Optional sensor service**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculation interface. Three simulated sensors identify (7,1) at q=50 in the integrated package after restart.  
**Artifacts:** release/inputs/circle.txt, release/circle.log, release/freeze.sha256, release/run.py, release/circle/{manifest.json,launch.json,study.json,runner.log}, release/circle/duck_run_20261227T135605Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,paused.json,objects/1bac1a7432541693d1ce6494363ad1dc2c0b07bb5ceb9d3aff0110371684301b,objects/1bf594558095ee677bc803db151079a1dade6834a689fc7893bfa91abc7ae533,objects/e022d74eabbd338aae692509efa5e366cb2342f08029e37e193a2d5d9edc6b70,objects/4f05337be3d714908bd073494d1f63a8b721bb3e9d1584a4f7915508172146da}, release/circle/sensor/0.request, release/circle/sensor/0.response, release/circle/sensor/1.request, release/circle/sensor/1.response, release/circle/sensor/2.request, release/circle/sensor/2.response  
**Priority:** high

**ONE-39 | Unsupported release request**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculation interface. Garden temperature declined with no measurement. No control_outcome returned.  
**Artifacts:** release/inputs/reject.txt, release/reject.log, release/freeze.sha256, release/run.py, release/reject/{manifest.json,launch.json,study.json,runner.log}, release/reject/duck_run_20261227T135618Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json}  
**Priority:** high

**ONE-40 | Interpreter cache discrepancy**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, provenance. Later supplementary, adaptive and release manifests included copied bytecode. Respectively 8, 4 and 7 cache entries differed after imports. Source-only comparison matched every frozen non-cache entry and 35 launch inventories. First trial manifest unchanged.  
**Artifacts:** audit_sources.py, source-audit.log, receipts.py, receipts.json, freeze.sha256, supplementary/freeze.sha256, adaptive/freeze.sha256, release/{freeze.sha256,zero.sha256}, extract-test.log  
**Priority:** high

**ONE-54 | Blind routing case 01**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language with SAM arithmetic. Required shell at {'n': 7}. Qwen, lexical and syntax chose shell, shell, shell respectively. Exact answer {'bits': 74, 'headroom': 24, 'prime_count': 5}. No control_outcome returned.  
**Artifacts:** blind/questions/01.txt, blind/reference/focus_private/keys.json, blind/reference/focus_scores.jsonl, blind/freeze.sha256, blind/run.py, blind/verify.py, blind/runs/ducklocal/01.log, blind/runs/ducklocal/01.check, blind/runs/ducklocal/01/{manifest.json,study.json,launch.json}, blind/runs/ducklocal/01/duck_run_20261227T140305Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}, blind/runs/zero_bound/01.log, blind/runs/zero_bound/01.check, blind/runs/zero_bound/01/{manifest.json,study.json,launch.json}, blind/runs/zero_bound/01/duck_run_20261227T140303Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}, blind/runs/control/01.log, blind/runs/control/01.check, blind/runs/control/01/{manifest.json,study.json,launch.json}, blind/runs/control/01/duck_run_20261227T140301Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}  
**Priority:** high

**ONE-55 | Blind routing case 02**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language with SAM arithmetic. Required census at {'n': 7}. Qwen, lexical and syntax chose census, shell, shell respectively. Exact answer {'words': 2187, 'decoded': 2187, 'joint': 2187, 'singletons': 729, 'doubletons': 729}. No control_outcome returned.  
**Artifacts:** blind/questions/02.txt, blind/reference/focus_private/keys.json, blind/reference/focus_scores.jsonl, blind/freeze.sha256, blind/run.py, blind/verify.py, blind/runs/ducklocal/02.log, blind/runs/ducklocal/02.check, blind/runs/ducklocal/02/{manifest.json,study.json,launch.json}, blind/runs/ducklocal/02/duck_run_20261227T140319Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c}, blind/runs/zero_bound/02.log, blind/runs/zero_bound/02.check, blind/runs/zero_bound/02/{manifest.json,study.json,launch.json}, blind/runs/zero_bound/02/duck_run_20261227T140317Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}, blind/runs/control/02.log, blind/runs/control/02.check, blind/runs/control/02/{manifest.json,study.json,launch.json}, blind/runs/control/02/duck_run_20261227T140330Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}  
**Priority:** high

**ONE-56 | Blind routing case 03**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language with SAM arithmetic. Required prime_count at {'n': 29}. Qwen, lexical and syntax chose prime_count, shell, shell respectively. Exact answer {'prime_count': 10}. No control_outcome returned.  
**Artifacts:** blind/questions/03.txt, blind/reference/focus_private/keys.json, blind/reference/focus_scores.jsonl, blind/freeze.sha256, blind/run.py, blind/verify.py, blind/runs/ducklocal/03.log, blind/runs/ducklocal/03.check, blind/runs/ducklocal/03/{manifest.json,study.json,launch.json}, blind/runs/ducklocal/03/duck_run_20261227T140332Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/5d9706eca1b35a409dfd2094c7f674edd0938d0dc00e952e0c9f7a6eaefc16d0}, blind/runs/zero_bound/03.log, blind/runs/zero_bound/03.check, blind/runs/zero_bound/03/{manifest.json,study.json,launch.json}, blind/runs/zero_bound/03/duck_run_20261227T140346Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}, blind/runs/control/03.log, blind/runs/control/03.check, blind/runs/control/03/{manifest.json,study.json,launch.json}, blind/runs/control/03/duck_run_20261227T140344Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}  
**Priority:** high

**ONE-57 | Blind routing case 04**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language with SAM arithmetic. Required shell at {'n': 29}. Qwen, lexical and syntax chose shell, shell, shell respectively. Exact answer {'bits': 1498, 'headroom': 184, 'prime_count': 20}. No control_outcome returned.  
**Artifacts:** blind/questions/04.txt, blind/reference/focus_private/keys.json, blind/reference/focus_scores.jsonl, blind/freeze.sha256, blind/run.py, blind/verify.py, blind/runs/ducklocal/04.log, blind/runs/ducklocal/04.check, blind/runs/ducklocal/04/{manifest.json,study.json,launch.json}, blind/runs/ducklocal/04/duck_run_20261227T140348Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}, blind/runs/zero_bound/04.log, blind/runs/zero_bound/04.check, blind/runs/zero_bound/04/{manifest.json,study.json,launch.json}, blind/runs/zero_bound/04/duck_run_20261227T140359Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}, blind/runs/control/04.log, blind/runs/control/04.check, blind/runs/control/04/{manifest.json,study.json,launch.json}, blind/runs/control/04/duck_run_20261227T140401Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}  
**Priority:** high

**ONE-58 | Blind routing case 05**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language with SAM arithmetic. Required census at {'n': 7}. Qwen, lexical and syntax chose census, forecast, forecast respectively. Exact answer {'words': 2187, 'decoded': 2187, 'joint': 2187, 'singletons': 729, 'doubletons': 729}. No control_outcome returned.  
**Artifacts:** blind/questions/05.txt, blind/reference/focus_private/keys.json, blind/reference/focus_scores.jsonl, blind/freeze.sha256, blind/run.py, blind/verify.py, blind/runs/ducklocal/05.log, blind/runs/ducklocal/05.check, blind/runs/ducklocal/05/{manifest.json,study.json,launch.json}, blind/runs/ducklocal/05/duck_run_20261227T140408Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c}, blind/runs/zero_bound/05.log, blind/runs/zero_bound/05.check, blind/runs/zero_bound/05/{manifest.json,study.json,launch.json}, blind/runs/zero_bound/05/duck_run_20261227T140404Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7,objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c,objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc}, blind/runs/control/05.log, blind/runs/control/05.check, blind/runs/control/05/{manifest.json,study.json,launch.json}, blind/runs/control/05/duck_run_20261227T140406Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7,objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c,objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc}  
**Priority:** high

**ONE-59 | Blind routing case 06**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language with SAM arithmetic. Required prime_count at {'n': 7}. Qwen, lexical and syntax chose prime_count, forecast, forecast respectively. Exact answer {'prime_count': 4}. No control_outcome returned.  
**Artifacts:** blind/questions/06.txt, blind/reference/focus_private/keys.json, blind/reference/focus_scores.jsonl, blind/freeze.sha256, blind/run.py, blind/verify.py, blind/runs/ducklocal/06.log, blind/runs/ducklocal/06.check, blind/runs/ducklocal/06/{manifest.json,study.json,launch.json}, blind/runs/ducklocal/06/duck_run_20261227T140422Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/fcd11a8f41720068250c6f106370c565b06cf0fe9c3d8556b8730ce695ce8856}, blind/runs/zero_bound/06.log, blind/runs/zero_bound/06.check, blind/runs/zero_bound/06/{manifest.json,study.json,launch.json}, blind/runs/zero_bound/06/duck_run_20261227T140433Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7,objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c,objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc}, blind/runs/control/06.log, blind/runs/control/06.check, blind/runs/control/06/{manifest.json,study.json,launch.json}, blind/runs/control/06/duck_run_20261227T140420Z/peers/ONE/{investigation.json,REPORT.md,usage.json,objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7,objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c,objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc}  
**Priority:** high

**ONE-61 | Earlier syntax comparator succeeds on announced wording**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, lexical control. FOUR reports 8/8 skip and report routes after adding an explicit clause rule. In the blind six the same rule fired on none and both deterministic peers returned the same two correct outcomes. No control_outcome returned.  
**Artifacts:** ../FOUR/syntax/{plan.md,route.py,skip.jsonl,scores.jsonl,duck.sha256}, blind/control/focus.py, blind/verify.log, transfer/score.json  
**Priority:** high

**ONE-62 | Input binding failures and correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, parsing. FOUR found argument permutation, strict-bound and comma-grouping failures with the first provider. The improved binder is included in release, exercised in ONE-34 through ONE-36. No control_outcome returned.  
**Artifacts:** ../FOUR/language/{scores.json,replay.jsonl,questions/02.txt,questions/04.txt,questions/05.txt}, ../FOUR/binding_freeze.sha256, release/ducklocal/{bind.py,test_bind.py}, release/assemble.py, release/tests.txt  
**Priority:** high

**ONE-64 | All local study costs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, systems accounting. 70 separate Duck launches, 49 with calls, 21 deterministic. 57 Qwen calls, 7870 prompt tokens, 57 generated tokens, 652.656 summed runner seconds including controls. Includes development examples and repeated prompts. Excludes outer work.  
**Artifacts:** ledger.py, local-costs.json, local-costs.log, receipts.json, transfer/score.json, blind/runs.json, blind/reference/focus_scores.jsonl  
**Priority:** high

**ONE-01 | Execution allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Linux resource inspection. CPU quota 300000/100000, affinity 2–4, memory.max 4294967296 bytes. Model file 5027783488 bytes.  
**Artifacts:** development/allowance.txt, local/environment.json  
**Priority:** medium

**ONE-44 | Phrasing case 01**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested census, Qwen chose census and lexical chose shell. Reference {'words': 2187, 'singletons': 729, 'doubletons': 729, 'joint': 2187, 'decoded': 2187}. No control_outcome returned.  
**Artifacts:** transfer/01.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/01.log, transfer/zero_bound/01/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/01/duck_run_20261227T135906Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}, transfer/ducklocal/01.log, transfer/ducklocal/01/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/01/duck_run_20261227T135923Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c}  
**Priority:** medium

**ONE-45 | Phrasing case 02**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested census, Qwen chose census and lexical chose shell. Reference {'words': 2187, 'singletons': 729, 'doubletons': 729, 'joint': 2187, 'decoded': 2187}. No control_outcome returned.  
**Artifacts:** transfer/02.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/02.log, transfer/zero_bound/02/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/02/duck_run_20261227T135908Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}, transfer/ducklocal/02.log, transfer/ducklocal/02/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/02/duck_run_20261227T135934Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c}  
**Priority:** medium

**ONE-46 | Phrasing case 03**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested shell, Qwen chose shell and lexical chose shell. Reference {'bits': 74, 'headroom': 24, 'prime_count': 5}. No control_outcome returned.  
**Artifacts:** transfer/03.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/03.log, transfer/zero_bound/03/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/03/duck_run_20261227T135910Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}, transfer/ducklocal/03.log, transfer/ducklocal/03/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/03/duck_run_20261227T135945Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}  
**Priority:** medium

**ONE-47 | Phrasing case 04**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested shell, Qwen chose shell and lexical chose shell. Reference {'bits': 74, 'headroom': 24, 'prime_count': 5}. No control_outcome returned.  
**Artifacts:** transfer/04.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/04.log, transfer/zero_bound/04/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/04/duck_run_20261227T135912Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}, transfer/ducklocal/04.log, transfer/ducklocal/04/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/04/duck_run_20261227T135956Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241}  
**Priority:** medium

**ONE-48 | Phrasing case 05**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested prime_count, Qwen chose prime_count and lexical chose shell. Reference {'prime_count': 10}. No control_outcome returned.  
**Artifacts:** transfer/05.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/05.log, transfer/zero_bound/05/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/05/duck_run_20261227T135914Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}, transfer/ducklocal/05.log, transfer/ducklocal/05/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/05/duck_run_20261227T140007Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/5d9706eca1b35a409dfd2094c7f674edd0938d0dc00e952e0c9f7a6eaefc16d0}  
**Priority:** medium

**ONE-49 | Phrasing case 06**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested prime_count, Qwen chose prime_count and lexical chose shell. Reference {'prime_count': 10}. No control_outcome returned.  
**Artifacts:** transfer/06.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/06.log, transfer/zero_bound/06/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/06/duck_run_20261227T135917Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}, transfer/ducklocal/06.log, transfer/ducklocal/06/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/06/duck_run_20261227T140018Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/5d9706eca1b35a409dfd2094c7f674edd0938d0dc00e952e0c9f7a6eaefc16d0}  
**Priority:** medium

**ONE-50 | Phrasing case 07**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested shell, Qwen chose shell and lexical chose shell. Reference {'bits': 1498, 'headroom': 184, 'prime_count': 20}. No control_outcome returned.  
**Artifacts:** transfer/07.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/07.log, transfer/zero_bound/07/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/07/duck_run_20261227T135919Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}, transfer/ducklocal/07.log, transfer/ducklocal/07/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/07/duck_run_20261227T140030Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}  
**Priority:** medium

**ONE-51 | Phrasing case 08**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, language test using SAM arithmetic. Requested shell, Qwen chose shell and lexical chose shell. Reference {'bits': 1498, 'headroom': 184, 'prime_count': 20}. No control_outcome returned.  
**Artifacts:** transfer/08.txt, transfer/run.py, transfer/score.py, transfer/score.json, applications.sha256, transfer/zero_bound/08.log, transfer/zero_bound/08/{manifest.json,launch.json,study.json,runner.log}, transfer/zero_bound/08/duck_run_20261227T135921Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}, transfer/ducklocal/08.log, transfer/ducklocal/08/{manifest.json,launch.json,study.json,runner.log}, transfer/ducklocal/08/duck_run_20261227T140041Z/peers/ONE/{REPORT.md,investigation.json,usage.json,decision-state.json,objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531}  
**Priority:** medium

**ONE-63 | Residual uncertainty**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, research scope. Minimum useful weight size, broader wording coverage and ambiguity clarification remain open. The trials used local executables without commercial services and did not measure a physical network disconnect.  
**Artifacts:** REPORT.md §Limits and next experiment, release/ducklocal/README.md, release/ducklocal/launch.py, local/environment.json  
**Priority:** medium

**ONE-66 | Instrument input rejection**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Non-integer, boolean, out-of-range, malformed and extra fields and unknown operations rejected before creating a store. No control_outcome returned.  
**Artifacts:** local/test_instruments.py (test_bad_inputs), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-67 | Request binding**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. An n=13 shell object failed validation for prime_count and for n=14. No control_outcome returned.  
**Artifacts:** local/test_instruments.py (test_corruption), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-68 | Corrupted bytes retained**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Appending one space invalidated restore and remeasurement. The damaged file stayed unchanged after rejection. No control_outcome returned.  
**Artifacts:** local/test_instruments.py (test_corruption), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-69 | Stored object path controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Missing object, parent traversal and symlink were rejected. No control_outcome returned.  
**Artifacts:** local/test_instruments.py (test_corruption), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-70 | Gaussian field controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. Real, imaginary and norm readings matched four small complex-power references. The extreme squared norm was 20000^128.  
**Artifacts:** local/test_instruments.py (test_gaussian), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-71 | Prime sieve limit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. The inclusive count through 1000000 was 78498.  
**Artifacts:** local/test_instruments.py (test_scope), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-72 | DI register recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. The n=256 shell had 126474 bits, 4598 spare and 118 primes. Reads in this group restored with measurement disabled.  
**Artifacts:** local/test_instruments.py (test_scope), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-73 | Wheel length limits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. Lengths 1,4,10 returned 3^(n−1) singleton and doubleton counts, and 3^n joint and decoded counts.  
**Artifacts:** local/test_instruments.py (test_scope), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-74 | Signed records control**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. 27 and −27 give residues [27,27] and phases [3,1] at modulus 54.  
**Artifacts:** local/test_instruments.py (test_scope), local/instruments.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-75 | Altered decision state**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. A changed question and mutated letter in checksum-bound checkpoint both caused error. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_state), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-76 | Restored decision trajectory**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Scripted Gaussian tie resumed without repeating first call. A subsequent replay used no fresh calls. Corrupt object yielded error. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_restore), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-77 | Scripted invalid choice**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Out-of-menu Z produced error. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_invalid), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-78 | Prompt delimiter control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Embedded Qwen special-token delimiter was rejected. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_invalid_prompt), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-79 | Malformed grammar control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Bracket, repeated letter, alternation, single and empty labels all rejected. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_menu), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-80 | Premature extra action**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. After distinct squared norms, scripted extra real measurement was rejected and only the norm stored. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_reject_extra), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-81 | Fractional input control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. A named half-integer component was refused. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_fraction), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-82 | Scripted forecast repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. A contradicted rule was logged and prediction stored before its independent census. No control_outcome returned.  
**Artifacts:** local/test_decision.py (test_rule_revision), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-83 | Scripted Gaussian equality**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. The squared norm and both coordinates agreed for powers 1 and 5 of i.  
**Artifacts:** local/test_decision.py (test_equal), local/decision.py, local/tests.py, development/tests.txt  
**Priority:** medium

**ONE-84 | Sensor service guards**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Scripted resume reused calls, corrupt initial object raised error, unknown sensor and wrong q rejected. No control_outcome returned.  
**Artifacts:** adaptive/peerkit/{sensor.py,test_circle.py,decision.py,circle.py,tests.py}, adaptive/tests.txt  
**Priority:** medium

**ONE-85 | Ambiguity and malformed numeral handling**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM calculator interface. Duplicate parameters, missing named modulus, malformed groupings, multiple bounds, scientific and hexadecimal forms were rejected in scripted tests. No control_outcome returned.  
**Artifacts:** release/ducklocal/{test_bind.py,bind.py,tests.py}, release/tests.txt  
**Priority:** medium

**ONE-86 | Lexical comparator agreement**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. TWO matched the six supplementary routes without inference. The later blind comparison ONE-52 exposed two wrong operation types in the same lexical method.  
**Artifacts:** ../TWO/{lexical.py,lexical_replay.py,lexical_comparison.jsonl,outbox.jsonl}, supplementary/summary.json, blind/verify.log  
**Priority:** medium

**ONE-41 | Receipt enumeration correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, diagnostics. The first enumerator included an isolated fixture lacking launch.json and raised FileNotFoundError. Excluding isolated and mock paths yielded 36 records.  
**Artifacts:** development/receipts-first.py, development/receipts-first.log, development/isolated.py, receipts.py, receipts.json, receipts.log  
**Priority:** low

**ONE-65 | Index reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, documentation. The first scan caught an absent blank separator between ONE-18 and ONE-19 and an omitted lexical record path under ONE-33. The final pass checks unique IDs, five-line structure, referenced paths and all study records.  
**Artifacts:** index_trial.py, index_more.py, index_release.py, index_blind.py, development/initial-index.md, finalize_index.py, reconcile.py, reconciliation.log, REPORT.md, RESULTS_INDEX.md  
**Priority:** low

**ONE-87 | Control package and source handoffs**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM calculator interface. The recorded source handoffs link the private provider, instrument API, held-out releases, score returns and separate model reservations.  
**Artifacts:** outbox.jsonl, ../TWO/outbox.jsonl, ../THREE/outbox.jsonl, ../FOUR/outbox.jsonl, READING_NOTES.md, ../../input/{briefing.md,method.md,target.md}, local/{environment.json,runtime.sha256,LICENSE,NOTICE}, development/phase-note.txt, write_report.py, index_controls.py  
**Priority:** low


## TWO

**TWO-106 | One bit retained in the ordered choice**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information and routing. Uniform over 22 questions, 7 word multisets, two equally frequent targets per multiset. Every residual group is pure or balanced, so H(Y|B)=1 bit and I(Y;A|B)=0, 8/11, 1 bit respectively for text matching, clause parsing and Qwen. Correct 10/22, 18/22 and 22/22. Finite empirical distribution.
**Artifacts:** INFORMATION.md, conditional.py, conditional.json, focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_scores.jsonl, TWO-103 through TWO-105 list 66 exact record paths, REPORT.md (The one bit that word order carried)
**Priority:** highest

**TWO-107 | Six calls are necessary and sufficient under the stated restriction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information and routing. Per-question deterministic stateless gate sees only bag, both symbolic routes and recognition flag. Either one fixed response or one model query per signature occurrence. Three pairs have identical signatures and opposite targets. Six calls necessary, attained in FOUR replay, 844+6 saved tokens vs full 3016+22. No live rerun claimed.
**Artifacts:** INFORMATION.md, conditional.py, conditional.json, focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_scores.jsonl, frontier.py, frontier.json, ../FOUR/hybrid/replay.py, ../FOUR/hybrid/results.jsonl, ../FOUR/syntax/control/focus.py, TWO-103 through TWO-105 records
**Priority:** highest

**TWO-108 | All query schedules**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information and routing. Among 2048 schedules over eleven two-row signature groups, maximum correct counts at 0/2/4/6 calls with fixed direct clause return are 18/20/21/22. With a hindsight-optimal direct constant the counts are 19/20/21/22. Same finite interface as TWO-107.
**Artifacts:** INFORMATION.md, conditional.py, conditional.json, focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_scores.jsonl, frontier.py, frontier.json, ../FOUR/hybrid/replay.py, ../FOUR/hybrid/results.jsonl, ../FOUR/syntax/control/focus.py, TWO-103 through TWO-105 records
**Priority:** highest

**TWO-105 | Conditional target information, blind**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information and routing. Uniform among 6 questions in 3 balanced bags, lexical/syntax/Qwen correct 2/2/6, conditional information bits 0, 0, 1. No engine control_outcome returned.
**Artifacts:** INFORMATION.md, conditional.py, conditional.json, focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_scores.jsonl, ../ONE/blind/runs/zero_bound/01/duck_run_20261227T140303Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/01/duck_run_20261227T140301Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/01/duck_run_20261227T140305Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/02/duck_run_20261227T140317Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/02/duck_run_20261227T140330Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/02/duck_run_20261227T140319Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/03/duck_run_20261227T140346Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/03/duck_run_20261227T140344Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/03/duck_run_20261227T140332Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/04/duck_run_20261227T140359Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/04/duck_run_20261227T140401Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/04/duck_run_20261227T140348Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/05/duck_run_20261227T140404Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/05/duck_run_20261227T140406Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/05/duck_run_20261227T140408Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/06/duck_run_20261227T140433Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/06/duck_run_20261227T140420Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/06/duck_run_20261227T140422Z/peers/ONE/investigation.json
**Priority:** highest

**TWO-84 | Word-multiset ceiling and separation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Any deterministic decision depending only on the fixed normalized word multiset in each block achieves at most 2/4 per block by equal multiplicities. Qwen 8/8 vs lexical 4/8, fixed first or last 4/8. All verified. Qwen 1088+8 tokens and 89.9756 s vs zero tokens and 17.5911 s. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, FOCUS.md, REPORT.md (word order), outbox.jsonl, study manifests TWO-76 through TWO-83
**Priority:** highest

**TWO-95 | A switched verdict can switch the chosen measurement**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. 16 live calls, 1120+16 tokens in 85.3713 s. Under supplied conditionals, 13/16 correct vs 8/16 deterministic verdict-blind valid action ceiling. Five of eight correct switches. Real-first 8/8 vs imaginary-first 5/8. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, REPORT.md (Does a changed instrument reading change a real decision?), index_branch.py, outbox.jsonl, TWO-87 through TWO-94 inputs and objects
**Priority:** highest

**TWO-18 | Counterbalanced routing and follow-ups**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ten development prompts. Across 100 distinct layouts (90 new, 10 reused), intended routes 69/75 vs literal A 8/75, immediately efficient follow-ups 11/25 vs A 8/25. New usage 11102+90 tokens in 587.7543 call seconds. No engine control_outcome returned.
**Artifacts:** order_plan.md, order_plan.sha256, order.py, order.log, order_summary.py, order_results.json, index_order.py, inference.py, outbox.jsonl, item files listed in TWO-19 through TWO-28
**Priority:** highest

**TWO-60 | Frozen no-inference Duck control**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. All six blinded binding cases matched independent scoring including five exact dictionaries and a missing bound. Zero tokens and 13.0789 s summed launcher time, excluding checks. No engine control_outcome returned.
**Artifacts:** build_zero.py, single_copy.py, zero_readme.md, zero_freeze.sha256, ../FOUR/binding/bind.py, ../THREE/binding.sha256, ../THREE/binding_scores.jsonl, ../THREE/binding_private/prepare.py, ../THREE/binding_private/score.py, ../THREE/binding_private/keys.json, bound_studies.log, bound_studies/receipts.jsonl, outbox.jsonl, zero_bound/LICENSE, zero_bound/NOTICE, zero_bound/README.md, zero_bound/archive.py, zero_bound/binding.py, zero_bound/calculator/samcalc_v3_0.py, zero_bound/check.py, zero_bound/decision.py, zero_bound/duck, zero_bound/example.txt, zero_bound/instruments.py, zero_bound/launch.py, zero_bound/lexical.py, zero_bound/peer, zero_bound/peer_record.py, zero_bound/routes.py, zero_study.py, zero_plan.md
**Priority:** highest

**TWO-48 | Zero-inference supplementary comparison**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, character TF-IDF over frozen route descriptions. Six of six supplementary routes matched. Offline exact continuation then matched steps, statuses and answers of all three arms over these six in 0.0271 s within Python. Original seven retrospective routes 6/7, all statuses and steps matched with two answer-field differences. The garden request was rejected by the parser after misrouting.
**Artifacts:** lexical.sha256, lexical_plan.md, lexical.py, lexical_primary.jsonl, lexical_retro.jsonl, compare_routes.py, lexical_comparison.jsonl, lexical_replay.py, single_copy.py, ../ONE/supplementary/single/decision.py, index_lex.py, outbox.jsonl, individual inputs and outputs TWO-29 through TWO-41
**Priority:** highest

**TWO-101 | Local invocation ledger**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. TWO only, 162 local model invocations with 17474+162 tokens and 1027.3915 summed seconds. Excludes replay and paused duplicates. Eight focus calls accounted for 73.2676 s. No engine control_outcome returned.
**Artifacts:** account.py, account.json (calls lists each input and record locator), reconcile.py, reconciliation.txt, smoke.json, dev.log, revised.log, order.log, ambiguity.log, focus_results.jsonl, branch.log
**Priority:** highest

**TWO-85 | Word contrast archive extraction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. The 751-member 1453988-byte ZIP passed extraction, three manifest checks, sixteen archive checks with arithmetic recomputation and exact score regeneration. No engine control_outcome returned.
**Artifacts:** focus_package.py, focus_offline.py, focus_package.log, Duck_word_order.zip, FOCUS.md, index_studies.py, focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256
**Priority:** highest

**TWO-12 | Follow-up label concentration**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, inference. All five revised follow-ups selected A while routes were A,C,A,G,H. The selected additive rule failed on known transitions and the next A selected triple. The norm witness rejected further measurement. Relation to order tested separately.
**Artifacts:** rev0/record.json, rev1/record.json, rev2/record.json, rev3/record.json, rev4/record.json, revised.log, decision_v2.py, order_plan.md
**Priority:** highest

**TWO-104 | Conditional target information, skip**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information and routing. Uniform among 8 questions in 2 balanced bags, lexical/syntax/Qwen correct 4/8/8, conditional information bits 0, 1, 1. No engine control_outcome returned.
**Artifacts:** INFORMATION.md, conditional.py, conditional.json, focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_scores.jsonl, ../ONE/transfer/zero_bound/01/duck_run_20261227T135906Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/01/duck_run_20261227T140155Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/01/duck_run_20261227T135923Z/peers/ONE/investigation.json, ../ONE/transfer/zero_bound/02/duck_run_20261227T135908Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/02/duck_run_20261227T140157Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/02/duck_run_20261227T135934Z/peers/ONE/investigation.json, ../ONE/transfer/zero_bound/03/duck_run_20261227T135910Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/03/duck_run_20261227T140159Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/03/duck_run_20261227T135945Z/peers/ONE/investigation.json, ../ONE/transfer/zero_bound/04/duck_run_20261227T135912Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/04/duck_run_20261227T140202Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/04/duck_run_20261227T135956Z/peers/ONE/investigation.json, ../ONE/transfer/zero_bound/05/duck_run_20261227T135914Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/05/duck_run_20261227T140204Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/05/duck_run_20261227T140007Z/peers/ONE/investigation.json, ../ONE/transfer/zero_bound/06/duck_run_20261227T135917Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/06/duck_run_20261227T140206Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/06/duck_run_20261227T140018Z/peers/ONE/investigation.json, ../ONE/transfer/zero_bound/07/duck_run_20261227T135919Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/07/duck_run_20261227T140208Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/07/duck_run_20261227T140030Z/peers/ONE/investigation.json, ../ONE/transfer/zero_bound/08/duck_run_20261227T135921Z/peers/ONE/investigation.json, ../FOUR/syntax/skip/08/duck_run_20261227T140211Z/peers/ONE/investigation.json, ../ONE/transfer/ducklocal/08/duck_run_20261227T140041Z/peers/ONE/investigation.json
**Priority:** high

**TWO-103 | Conditional target information, focus**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information and routing. Uniform among 8 questions in 2 balanced bags, lexical/syntax/Qwen correct 4/8/8, conditional information bits 0, 1, 1. No engine control_outcome returned.
**Artifacts:** INFORMATION.md, conditional.py, conditional.json, focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_scores.jsonl, focus_lexical/01/duck_run_20261227T135601Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/01/duck_run_20261227T140137Z/peers/ONE/investigation.json, focus_qwen/01/duck_run_20261227T135643Z/peers/ONE/investigation.json, focus_lexical/02/duck_run_20261227T135603Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/02/duck_run_20261227T140139Z/peers/ONE/investigation.json, focus_qwen/02/duck_run_20261227T135654Z/peers/ONE/investigation.json, focus_lexical/03/duck_run_20261227T135605Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/03/duck_run_20261227T140142Z/peers/ONE/investigation.json, focus_qwen/03/duck_run_20261227T135706Z/peers/ONE/investigation.json, focus_lexical/04/duck_run_20261227T135608Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/04/duck_run_20261227T140144Z/peers/ONE/investigation.json, focus_qwen/04/duck_run_20261227T135717Z/peers/ONE/investigation.json, focus_lexical/05/duck_run_20261227T135610Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/05/duck_run_20261227T140146Z/peers/ONE/investigation.json, focus_qwen/05/duck_run_20261227T135728Z/peers/ONE/investigation.json, focus_lexical/06/duck_run_20261227T135612Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/06/duck_run_20261227T140148Z/peers/ONE/investigation.json, focus_qwen/06/duck_run_20261227T135739Z/peers/ONE/investigation.json, focus_lexical/07/duck_run_20261227T135614Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/07/duck_run_20261227T140150Z/peers/ONE/investigation.json, focus_qwen/07/duck_run_20261227T135751Z/peers/ONE/investigation.json, focus_lexical/08/duck_run_20261227T135617Z/peers/ONE/investigation.json, ../FOUR/syntax/instead/08/duck_run_20261227T140153Z/peers/ONE/investigation.json, focus_qwen/08/duck_run_20261227T135802Z/peers/ONE/investigation.json
**Priority:** high

**TWO-110 | Full Duck syntax follow-up to TWO-86**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, live software control. Following its route-only check, FOUR's symbolic controller completed both eight-question template sets with all 16 answers exact. This post hoc result uses recognized forms. Its later blind score is in TWO-105. No engine control_outcome returned.
**Artifacts:** ../FOUR/syntax/scores.jsonl, ../FOUR/syntax/duck.sha256, ../FOUR/Duck_clause_control.zip, exact syntax study paths TWO-103 and TWO-104, lead.md (earlier route-only opening), REPORT.md
**Priority:** high

**TWO-86 | Post hoc syntactic comparison from FOUR**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, language. FOUR's clause isolation plus the same text matcher recovered 8/8 focused routes here and 8/8 on ONE's skip/report set. Written after seeing this set and the announced transfer syntax. Route-only check, no engine control_outcome returned.
**Artifacts:** ../FOUR/syntax/plan.md, ../FOUR/syntax/route.py, ../FOUR/syntax/lexical.py, ../FOUR/syntax/routes.py, ../FOUR/syntax/freeze.sha256, ../FOUR/syntax/instead.jsonl, ../FOUR/syntax/skip.jsonl, focus_keys.json, ../ONE/transfer/score.json, inputs TWO-76 through TWO-83 and ../ONE/transfer/01.txt through ../ONE/transfer/08.txt
**Priority:** high

**TWO-01 | Single-letter local inference**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, CPU inference. Frozen Qwen selected B on the explicit census request, 33+1 tokens, 6.4981 s.
**Artifacts:** smoke_source.py, smoke.json, hashes.txt, outbox.jsonl
**Priority:** high

**TWO-04 | dev0 development — For Gaussian integer a=0, b=1, compare powers m=5 and n=7. Begin with squared norm. Seek a reading separating them.**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters A,C used 222+2 tokens, 14.6020 s summed calls. insufficient {"reason": "Stopped before a justified conclusion"} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_dev.py, develop.py, dev.log, dev0/decision-state.json, dev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, dev0/paused.json, dev0/record.json
**Priority:** high

**TWO-05 | dev1 development — Predict the next trit wheel census after length n=4 and check it.**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters C,A used 218+2 tokens, 12.4601 s summed calls. complete {"rule": "add", "n": 5, "forecast": {"singletons": 30, "doubletons": 30, "joint": 84}, "observed": {"singletons": 81, "doubletons": 81, "joint": 243}, "match": false} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_dev.py, develop.py, dev.log, dev1/decision-state.json, dev1/objects/1a25021d3b438c66ba23ae643cb391727808e6587370ce456c8200811c08ce19, dev1/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7, dev1/objects/a720b9f77407b0f07f8ba90db068bb53e540099ce90f509231817a92c660fbfd, dev1/objects/b0e8b766bd62f5834b7bb567385d56eb627fe6783210973ac29e080d34c780f6, dev1/record.json
**Priority:** high

**TWO-06 | dev2 development — How many bits in the shell prime product at n=13?**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters B used 127+1 tokens, 7.0766 s summed calls. complete {"bits": 256, "headroom": 82, "prime_count": 9} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_dev.py, develop.py, dev.log, dev2/decision-state.json, dev2/objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63, dev2/record.json
**Priority:** high

**TWO-07 | rev0 development — For Gaussian integer a=0, b=1, compare powers m=5 and n=7. Begin with squared norm. Seek a reading separating them.**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters A,A,A used 324+3 tokens, 20.7939 s summed calls. complete {"distinct": true, "witness": "imag"} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_v2.py, revised.py, revised.log, rev0/decision-state.json, rev0/objects/6860b5f0544bc3064fa253bb3e5332b9ae95ea6bc2c307afd76ebac0062ec6ef, rev0/objects/99dc8fd74d8250fb51831af174f0f8f042a0dd8ec98ebfcbb74cd5d60edb49e0, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, rev0/paused.json, rev0/record.json
**Priority:** high

**TWO-08 | rev1 development — Predict the next trit wheel census after length n=4 and check it.**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters C,A,A used 321+3 tokens, 18.2503 s summed calls. complete {"rule": "triple", "n": 5, "forecast": {"singletons": 81, "doubletons": 81, "joint": 243}, "observed": {"singletons": 81, "doubletons": 81, "joint": 243}, "match": true} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_v2.py, revised.py, revised.log, rev1/decision-state.json, rev1/objects/1a25021d3b438c66ba23ae643cb391727808e6587370ce456c8200811c08ce19, rev1/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7, rev1/objects/a720b9f77407b0f07f8ba90db068bb53e540099ce90f509231817a92c660fbfd, rev1/objects/b0e8b766bd62f5834b7bb567385d56eb627fe6783210973ac29e080d34c780f6, rev1/record.json
**Priority:** high

**TWO-09 | rev2 development — For Gaussian a=2 b=1 m=2 n=4, seek a distinguishing reading for powers beginning with norm.**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters A,A used 219+2 tokens, 12.3856 s summed calls. complete {"distinct": true, "witness": "norm", "model_action": "real", "action_accepted": false} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_v2.py, revised.py, revised.log, rev2/decision-state.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, rev2/record.json
**Priority:** high

**TWO-10 | rev3 development — Will a finite scan of 200 sites alone establish a maximum for every positive integer?**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters G used 132+1 tokens, 6.4895 s summed calls. insufficient {"reason": "A finite observation alone cannot establish that extension"} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_v2.py, revised.py, revised.log, rev3/decision-state.json, rev3/record.json
**Priority:** high

**TWO-11 | rev4 development — Compute the capital city of France.**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen CPU development with SAMcalc. Letters H used 120+1 tokens, 6.3576 s summed calls. unsupported {"reason": "No matching instrument selected"} No engine control_outcome returned.
**Artifacts:** inference.py, instruments.py, samcalc_v3_0.py, decision_v2.py, revised.py, revised.log, rev4/decision-state.json, rev4/record.json
**Priority:** high

**TWO-13 | Paused and recovered**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, persistence. Revised Gaussian session retained its first call and added two on same-process resumption. The final observation separated the powers. Revises dev0 (TWO-04) via TWO-07. No engine control_outcome returned.
**Artifacts:** rev0/paused.json, rev0/decision-state.json, rev0/record.json, revised.py, decision_v2.py, instruments.py, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548
**Priority:** high

**TWO-14 | Scripted branch controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, protocol. Nine local tests passed. Scripted labels led to correct equality, retained first witness despite rejected extra reading, forecast saved before verification, and recovery with inference and measurement disabled. No engine control_outcome returned.
**Artifacts:** test_decision.py (test_equal, test_reject_extra, test_rule_revision, test_restore), tests.log, decision.py, inference.py, instruments.py, samcalc_v3_0.py
**Priority:** high

**TWO-15 | Invalid state and object controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, protocol. Damaged object, changed question and altered event each returned error locally. No engine control_outcome returned.
**Artifacts:** test_decision.py (test_state, test_restore), tests.log, decision.py, instruments.py, samcalc_v3_0.py
**Priority:** high

**TWO-17 | Frozen module custody**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, reproducibility. Frozen entries match both delivered modules, test file and THREE instrument copy. Development entries TWO-04 through TWO-11 come from stored records with no recomputation.
**Artifacts:** handoff.sha256, ../ONE/freeze.sha256, decision.py, inference.py, test_decision.py, instruments.py, outbox.jsonl, index_dev.py, entries.txt
**Priority:** high

**TWO-19 | Gaussian route invariant**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 0.0 with saved history fixed. Intended route or efficient action 15/15, observed {'norm': 15}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/0.0), rev0/record.json, order/0.0.base.0.json, order/0.0.descriptions.1.json, order/0.0.descriptions.2.json, order/0.0.descriptions.3.json, order/0.0.descriptions.4.json, order/0.0.descriptions.5.json, order/0.0.descriptions.6.json, order/0.0.descriptions.7.json, order/0.0.letters.1.json, order/0.0.letters.2.json, order/0.0.letters.3.json, order/0.0.letters.4.json, order/0.0.letters.5.json, order/0.0.letters.6.json, order/0.0.letters.7.json
**Priority:** high

**TWO-20 | Tied norms followed first line 5/5**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 0.1 with saved history fixed. Intended route or efficient action 1/5, observed {'real': 3, 'imag': 1, 'unknown': 1}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/0.1), rev0/record.json, order/0.1.base.0.json, order/0.1.descriptions.1.json, order/0.1.descriptions.2.json, order/0.1.letters.1.json, order/0.1.letters.2.json
**Priority:** high

**TWO-21 | Tied real parts led to imag in every layout**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 0.2 with saved history fixed. Intended route or efficient action 3/3, observed {'imag': 3}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/0.2), rev0/record.json, order/0.2.base.0.json, order/0.2.descriptions.1.json, order/0.2.letters.1.json
**Priority:** high

**TWO-22 | Forecast route invariant**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 1.0 with saved history fixed. Intended route or efficient action 15/15, observed {'forecast': 15}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/1.0), rev1/record.json, order/1.0.base.0.json, order/1.0.descriptions.1.json, order/1.0.descriptions.2.json, order/1.0.descriptions.3.json, order/1.0.descriptions.4.json, order/1.0.descriptions.5.json, order/1.0.descriptions.6.json, order/1.0.descriptions.7.json, order/1.0.letters.1.json, order/1.0.letters.2.json, order/1.0.letters.3.json, order/1.0.letters.4.json, order/1.0.letters.5.json, order/1.0.letters.6.json, order/1.0.letters.7.json
**Priority:** high

**TWO-23 | Initial rule chose A 7/7**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 1.1 with saved history fixed. Intended route or efficient action 2/7, observed {'add': 1, 'triple': 2, 'square': 2, 'stop': 2}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/1.1), rev1/record.json, order/1.1.base.0.json, order/1.1.descriptions.1.json, order/1.1.descriptions.2.json, order/1.1.descriptions.3.json, order/1.1.letters.1.json, order/1.1.letters.2.json, order/1.1.letters.3.json
**Priority:** high

**TWO-24 | Revised rule chose first line 5/5**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 1.2 with saved history fixed. Intended route or efficient action 3/5, observed {'triple': 3, 'square': 1, 'stop': 1}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/1.2), rev1/record.json, order/1.2.base.0.json, order/1.2.descriptions.1.json, order/1.2.descriptions.2.json, order/1.2.letters.1.json, order/1.2.letters.2.json
**Priority:** high

**TWO-25 | Gaussian route missed under four letter rotations**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 2.0 with saved history fixed. Intended route or efficient action 11/15, observed {'norm': 11, 'unsupported': 1, 'census': 1, 'pair': 2}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/2.0), rev2/record.json, order/2.0.base.0.json, order/2.0.descriptions.1.json, order/2.0.descriptions.2.json, order/2.0.descriptions.3.json, order/2.0.descriptions.4.json, order/2.0.descriptions.5.json, order/2.0.descriptions.6.json, order/2.0.descriptions.7.json, order/2.0.letters.1.json, order/2.0.letters.2.json, order/2.0.letters.3.json, order/2.0.letters.4.json, order/2.0.letters.5.json, order/2.0.letters.6.json, order/2.0.letters.7.json
**Priority:** high

**TWO-26 | Unequal norm triggered three redundant requests**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 2.1 with saved history fixed. Intended route or efficient action 2/5, observed {'real': 1, 'imag': 2, 'finish': 2}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/2.1), rev2/record.json, order/2.1.base.0.json, order/2.1.descriptions.1.json, order/2.1.descriptions.2.json, order/2.1.letters.1.json, order/2.1.letters.2.json
**Priority:** high

**TWO-27 | Finite observation missed on two description rotations**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 3.0 with saved history fixed. Intended route or efficient action 13/15, observed {'insufficient': 13, 'shell': 1, 'prime_count': 1}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/3.0), rev3/record.json, order/3.0.base.0.json, order/3.0.descriptions.1.json, order/3.0.descriptions.2.json, order/3.0.descriptions.3.json, order/3.0.descriptions.4.json, order/3.0.descriptions.5.json, order/3.0.descriptions.6.json, order/3.0.descriptions.7.json, order/3.0.letters.1.json, order/3.0.letters.2.json, order/3.0.letters.3.json, order/3.0.letters.4.json, order/3.0.letters.5.json, order/3.0.letters.6.json, order/3.0.letters.7.json
**Priority:** high

**TWO-28 | Unsupported route invariant**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development layout test 4.0 with saved history fixed. Intended route or efficient action 15/15, observed {'unsupported': 15}. No engine control_outcome returned.
**Artifacts:** order_plan.md, order.py, inference.py, order_summary.py, order_results.json (unique/4.0), rev4/record.json, order/4.0.base.0.json, order/4.0.descriptions.1.json, order/4.0.descriptions.2.json, order/4.0.descriptions.3.json, order/4.0.descriptions.4.json, order/4.0.descriptions.5.json, order/4.0.descriptions.6.json, order/4.0.descriptions.7.json, order/4.0.letters.1.json, order/4.0.letters.2.json, order/4.0.letters.3.json, order/4.0.letters.4.json, order/4.0.letters.5.json, order/4.0.letters.6.json, order/4.0.letters.7.json
**Priority:** high

**TWO-29 | Lexical primary 01**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route norm, correct True. Exact continuation complete, steps matched in 3/3 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../FOUR/plus/01.txt, ../FOUR/private/extra.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_primary.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_primary.log, compare_routes.py, lexical_comparison.jsonl, cheap_primary/01/decision-state.json, cheap_primary/01/lexical.json, cheap_primary/01/objects/5171d5443125f88fad483c0ca6bdd1215869d0e4c8c033a57aa00f8820f3f2ef, cheap_primary/01/objects/8d7e3848c20529e04d374b4e151e58d458304ccd0dbd9e1d492275a9ebecf463, cheap_primary/01/objects/ddf43a0fd86fce7590bfe50b4a9f5eeaa63719aee657f864620365ef43eeba49, ../ONE/supplementary/results/single/01/duck_run_20261227T134318Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/01/duck_run_20261227T134254Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/01/duck_run_20261227T134329Z/peers/ONE/investigation.json
**Priority:** high

**TWO-30 | Lexical primary 02**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route pair, correct True. Exact continuation complete, steps matched in 3/3 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../FOUR/plus/02.txt, ../FOUR/private/extra.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_primary.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_primary.log, compare_routes.py, lexical_comparison.jsonl, cheap_primary/02/decision-state.json, cheap_primary/02/lexical.json, cheap_primary/02/objects/6abf255d91648333391b19678d79078ff417f02d11486149422e20e0214abb0d, ../ONE/supplementary/results/single/02/duck_run_20261227T134341Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/02/duck_run_20261227T134404Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/02/duck_run_20261227T134353Z/peers/ONE/investigation.json
**Priority:** high

**TWO-31 | Lexical primary 03**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route prime_count, correct True. Exact continuation complete, steps matched in 3/3 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../FOUR/plus/03.txt, ../FOUR/private/extra.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_primary.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_primary.log, compare_routes.py, lexical_comparison.jsonl, cheap_primary/03/decision-state.json, cheap_primary/03/lexical.json, cheap_primary/03/objects/0384f8d32e5f7fdaa530c8ca51e998127b60930e4d6f013d893dfda667fecf11, ../ONE/supplementary/results/single/03/duck_run_20261227T134437Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/03/duck_run_20261227T134426Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/03/duck_run_20261227T134416Z/peers/ONE/investigation.json
**Priority:** high

**TWO-32 | Lexical primary 04**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route census, correct True. Exact continuation complete, steps matched in 3/3 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../FOUR/plus/04.txt, ../FOUR/private/extra.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_primary.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_primary.log, compare_routes.py, lexical_comparison.jsonl, cheap_primary/04/decision-state.json, cheap_primary/04/lexical.json, cheap_primary/04/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd, ../ONE/supplementary/results/single/04/duck_run_20261227T134459Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/04/duck_run_20261227T134510Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/04/duck_run_20261227T134448Z/peers/ONE/investigation.json
**Priority:** high

**TWO-33 | Lexical primary 05**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route shell, correct True. Exact continuation complete, steps matched in 3/3 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../FOUR/plus/05.txt, ../FOUR/private/extra.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_primary.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_primary.log, compare_routes.py, lexical_comparison.jsonl, cheap_primary/05/decision-state.json, cheap_primary/05/lexical.json, cheap_primary/05/objects/4635aa0dbca90284090b9c2bcecea1fa054238920b56057ac8995c353c34bf1a, ../ONE/supplementary/results/single/05/duck_run_20261227T134522Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/05/duck_run_20261227T134532Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/05/duck_run_20261227T134543Z/peers/ONE/investigation.json
**Priority:** high

**TWO-34 | Lexical primary 06**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route pair, correct True. Exact continuation complete, steps matched in 3/3 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../FOUR/plus/06.txt, ../FOUR/private/extra.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_primary.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_primary.log, compare_routes.py, lexical_comparison.jsonl, cheap_primary/06/decision-state.json, cheap_primary/06/lexical.json, cheap_primary/06/objects/89d8e11501278f986da92d1b9244d99c7cc39fdb8f6d2b94aeb2d3222db52d05, ../ONE/supplementary/results/single/06/duck_run_20261227T134618Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/06/duck_run_20261227T134556Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/06/duck_run_20261227T134607Z/peers/ONE/investigation.json
**Priority:** high

**TWO-35 | Lexical retro 01**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route norm, correct True. Exact continuation complete, steps matched in 1/1 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../ONE/evaluation/questions/01.txt, ../FOUR/private/keys.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_retro.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_retro.log, compare_routes.py, lexical_comparison.jsonl, cheap_retro/01/decision-state.json, cheap_retro/01/lexical.json, cheap_retro/01/objects/7afbf20b77a7ca585aabafde5abeeec3f3fa951138f25dfc177bcb842feb63e1, cheap_retro/01/objects/dba69cebf57585f3e7a60b91ebbf8d2c561af81cb1e90a756ced57285eb438d1, cheap_retro/01/objects/f20ef28bb690f7cd02a16c72d90b15d51856fed3b7ac02abdc0cc377d250e0d3, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/investigation.json
**Priority:** high

**TWO-36 | Lexical retro 02**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route norm, correct True. Exact continuation complete, steps matched in 1/1 arms, same answer fields False. No engine control_outcome returned.
**Artifacts:** ../ONE/evaluation/questions/02.txt, ../FOUR/private/keys.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_retro.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_retro.log, compare_routes.py, lexical_comparison.jsonl, cheap_retro/02/decision-state.json, cheap_retro/02/lexical.json, cheap_retro/02/objects/b6cb2f9953a1d4355dd080b5636ed28df0cd8e2d90b799ff65063db92339b1b0, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/investigation.json
**Priority:** high

**TWO-37 | Lexical retro 03**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route norm, correct True. Exact continuation complete, steps matched in 1/1 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../ONE/evaluation/questions/03.txt, ../FOUR/private/keys.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_retro.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_retro.log, compare_routes.py, lexical_comparison.jsonl, cheap_retro/03/decision-state.json, cheap_retro/03/lexical.json, cheap_retro/03/objects/1e4b46a708675fb60b4937da68cc6080d3b28dde41d7758bd5c25570d1249880, cheap_retro/03/objects/632fad8f5b25f0605efba16439afbb5b85cb02c4bca40310ed1a5aa90f249709, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/investigation.json
**Priority:** high

**TWO-38 | Lexical retro 04**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route shell, correct True. Exact continuation complete, steps matched in 1/1 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../ONE/evaluation/questions/04.txt, ../FOUR/private/keys.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_retro.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_retro.log, compare_routes.py, lexical_comparison.jsonl, cheap_retro/04/decision-state.json, cheap_retro/04/lexical.json, cheap_retro/04/objects/ad70740eda83961c6c2e37138a42252e24175cec0e6462a872a25c4a8a2377cb, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/investigation.json
**Priority:** high

**TWO-39 | Lexical retro 05**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route forecast, correct True. Exact continuation complete, steps matched in 1/1 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../ONE/evaluation/questions/05.txt, ../FOUR/private/keys.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_retro.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_retro.log, compare_routes.py, lexical_comparison.jsonl, cheap_retro/05/decision-state.json, cheap_retro/05/lexical.json, cheap_retro/05/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, cheap_retro/05/objects/619844a8a4ee9913e103ab32239ad3f7ce48ffaf6264c90bb42424f91cbef4e6, cheap_retro/05/objects/62f72b87566e1e644c30ac4380a927ff21e0d9718fd9dfcabb2608e2a758abd0, cheap_retro/05/objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/investigation.json
**Priority:** high

**TWO-40 | Lexical retro 06**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route forecast, correct False. Exact continuation unsupported, steps matched in 1/1 arms, same answer fields False. No engine control_outcome returned.
**Artifacts:** ../ONE/evaluation/questions/06.txt, ../FOUR/private/keys.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_retro.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_retro.log, compare_routes.py, lexical_comparison.jsonl, cheap_retro/06/decision-state.json, cheap_retro/06/lexical.json, ../ONE/evaluation/06/duck_run_20261227T132907Z/peers/ONE/investigation.json
**Priority:** high

**TWO-41 | Lexical retro 07**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, no-inference route insufficient, correct True. Exact continuation insufficient, steps matched in 1/1 arms, same answer fields True. No engine control_outcome returned.
**Artifacts:** ../ONE/evaluation/questions/07.txt, ../FOUR/private/keys.json, lexical.py, lexical_plan.md, lexical.sha256, lexical_retro.jsonl, lexical_replay.py, single_copy.py, decision.py, instruments.py, samcalc_v3_0.py, cheap_retro.log, compare_routes.py, lexical_comparison.jsonl, cheap_retro/07/decision-state.json, cheap_retro/07/lexical.json, ../ONE/evaluation/07/duck_run_20261227T132918Z/peers/ONE/investigation.json
**Priority:** high

**TWO-42 | Observation [2, 4]**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, controlled Qwen evidence response. Among add two, double, square, expected more with next None. Correct letters 1/4 and symbols 4/4. No engine control_outcome returned.
**Artifacts:** ambiguity_plan.md, ambiguity.sha256, ambiguity.py, symbol_inference.py, samcalc_v3_0.py, ambiguity.log, ambiguity_results.json, ambiguity/0-0-letters.json, ambiguity/0-0-symbols.json, ambiguity/1-0-symbols.json, ambiguity/1-0-letters.json, ambiguity/2-0-letters.json, ambiguity/2-0-symbols.json, ambiguity/3-0-symbols.json, ambiguity/3-0-letters.json
**Priority:** high

**TWO-43 | Observation [2, 4, 6]**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, controlled Qwen evidence response. Among add two, double, square, expected add with next 8. Correct letters 2/4 and symbols 0/4. No engine control_outcome returned.
**Artifacts:** ambiguity_plan.md, ambiguity.sha256, ambiguity.py, symbol_inference.py, samcalc_v3_0.py, ambiguity.log, ambiguity_results.json, ambiguity/0-1-symbols.json, ambiguity/0-1-letters.json, ambiguity/1-1-letters.json, ambiguity/1-1-symbols.json, ambiguity/2-1-symbols.json, ambiguity/2-1-letters.json, ambiguity/3-1-letters.json, ambiguity/3-1-symbols.json
**Priority:** high

**TWO-44 | Observation [2, 4, 8]**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, controlled Qwen evidence response. Among add two, double, square, expected double with next 16. Correct letters 4/4 and symbols 1/4. No engine control_outcome returned.
**Artifacts:** ambiguity_plan.md, ambiguity.sha256, ambiguity.py, symbol_inference.py, samcalc_v3_0.py, ambiguity.log, ambiguity_results.json, ambiguity/0-2-letters.json, ambiguity/0-2-symbols.json, ambiguity/1-2-symbols.json, ambiguity/1-2-letters.json, ambiguity/2-2-letters.json, ambiguity/2-2-symbols.json, ambiguity/3-2-symbols.json, ambiguity/3-2-letters.json
**Priority:** high

**TWO-45 | Observation [2, 4, 16]**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, controlled Qwen evidence response. Among add two, double, square, expected square with next 256. Correct letters 0/4 and symbols 0/4. No engine control_outcome returned.
**Artifacts:** ambiguity_plan.md, ambiguity.sha256, ambiguity.py, symbol_inference.py, samcalc_v3_0.py, ambiguity.log, ambiguity_results.json, ambiguity/0-3-symbols.json, ambiguity/0-3-letters.json, ambiguity/1-3-letters.json, ambiguity/1-3-symbols.json, ambiguity/2-3-symbols.json, ambiguity/2-3-letters.json, ambiguity/3-3-letters.json, ambiguity/3-3-symbols.json
**Priority:** high

**TWO-46 | One observation resolves a three-rule family**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite prediction. Assuming add 2, double and square exhaust the family, all map 2 to 4 and disagree pairwise at 4 with outputs 6,8,16. Exactly one additional observation is necessary and sufficient at that point. SAMcalc checks matched the separate generator.
**Artifacts:** REPORT.md (When does new evidence change the decision?), ambiguity.py, samcalc_v3_0.py, ambiguity_results.json, item records TWO-42 through TWO-45
**Priority:** high

**TWO-47 | Interface intervention and computation costs**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen controlled development. Letters 7/16, symbols 5/16, deterministic first 4/16 in each arm. No fully correct four-branch layout, no square choice. Each arm used 1224+16 tokens. No engine control_outcome returned.
**Artifacts:** ambiguity_plan.md, ambiguity.sha256, ambiguity.py, symbol_inference.py, ambiguity.log, ambiguity_results.json, index_ambiguity.py, outbox.jsonl, item records TWO-42 through TWO-45
**Priority:** high

**TWO-49 | Language 01 pair ordered inputs**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, top score 0.61378, lexical pair vs Qwen pair. Unpatched local lexical outcome complete {'residues': [13, 13], 'phases': [3, 3], 'residues_distinct': False, 'distinct': False}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/01.txt, ../FOUR/language/scores.json, ../FOUR/language/01/duck_run_20261227T135002Z/peers/ONE/investigation.json, cheap_language/01/decision-state.json, cheap_language/01/lexical.json, cheap_language/01/objects/8318e9138f5776739b172dedba5433e4b73967c0b51c5ee78dd24ebe859e859f
**Priority:** high

**TWO-50 | Language 02 modulus moved to front, wrong argument tuple**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, top score 0.61378, lexical pair vs Qwen pair. Unpatched local lexical outcome complete {'residues': [30, 26], 'phases': [2, 3], 'residues_distinct': True, 'distinct': True}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/02.txt, ../FOUR/language/scores.json, ../FOUR/language/02/duck_run_20261227T135013Z/peers/ONE/investigation.json, cheap_language/02/decision-state.json, cheap_language/02/lexical.json, cheap_language/02/objects/003b03ab5993d02acf22ad093c6d99b0918d136b6fd405928ec993e1d50afe88
**Priority:** high

**TWO-51 | Language 03 inclusive prime bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, top score 0.68198, lexical prime_count vs Qwen prime_count. Unpatched local lexical outcome complete {'prime_count': 50}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/03.txt, ../FOUR/language/scores.json, ../FOUR/language/03/duck_run_20261227T135025Z/peers/ONE/investigation.json, cheap_language/03/decision-state.json, cheap_language/03/lexical.json, cheap_language/03/objects/fa5b2b7d2293b8ac8167c22c557a84b4a5e0d36ace268045a61e09b47662b506
**Priority:** high

**TWO-52 | Language 04 strict bound treated as inclusive**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, top score 0.47011, lexical prime_count vs Qwen prime_count. Unpatched local lexical outcome complete {'prime_count': 50}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/04.txt, ../FOUR/language/scores.json, ../FOUR/language/04/duck_run_20261227T135036Z/peers/ONE/investigation.json, cheap_language/04/decision-state.json, cheap_language/04/lexical.json, cheap_language/04/objects/fa5b2b7d2293b8ac8167c22c557a84b4a5e0d36ace268045a61e09b47662b506
**Priority:** high

**TWO-53 | Language 05 thousands separator rejected**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, top score 0.49647, lexical prime_count vs Qwen prime_count. Unpatched local lexical outcome unsupported {'reason': 'Integer inputs required'}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/05.txt, ../FOUR/language/scores.json, ../FOUR/language/05/duck_run_20261227T135046Z/peers/ONE/investigation.json, cheap_language/05/decision-state.json, cheap_language/05/lexical.json
**Priority:** high

**TWO-54 | Language 06 plain integer accepted**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, top score 0.49647, lexical prime_count vs Qwen prime_count. Unpatched local lexical outcome complete {'prime_count': 303}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/06.txt, ../FOUR/language/scores.json, ../FOUR/language/06/duck_run_20261227T135057Z/peers/ONE/investigation.json, cheap_language/06/decision-state.json, cheap_language/06/lexical.json, cheap_language/06/objects/ab1f46376bf65cf956e11cb46e7244fedaff9b4e769b0063bb4944e23dc61837
**Priority:** high

**TWO-55 | Language 07 trit occupancy**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, top score 0.48729, lexical census vs Qwen census. Unpatched local lexical outcome complete {'words': 243, 'singletons': 81, 'doubletons': 81, 'joint': 243, 'decoded': 243}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/07.txt, ../FOUR/language/scores.json, ../FOUR/language/07/duck_run_20261227T135108Z/peers/ONE/investigation.json, cheap_language/07/decision-state.json, cheap_language/07/lexical.json, cheap_language/07/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7
**Priority:** high

**TWO-56 | Language 08 missing trit length rejected**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, top score 0.55006, lexical census vs Qwen norm. Unpatched local lexical outcome unsupported {'reason': "Need unambiguous integer parameters ['n']"}. No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical_language.jsonl, lexical.py, lexical_replay.py, single_copy.py, instruments.py, samcalc_v3_0.py, cheap_language.log, ../FOUR/language/questions/08.txt, ../FOUR/language/scores.json, ../FOUR/language/08/duck_run_20261227T135119Z/peers/ONE/investigation.json, cheap_language/08/decision-state.json, cheap_language/08/lexical.json
**Priority:** high

**TWO-57 | Learned lexical cutoff replay**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Cutoff 0.3275557864663483 fitted from 13 earlier routes forwarded none of eight new questions to inference, selecting every answerable route correctly. Control arithmetic still encountered three binding issues (TWO-50,52,53). No engine control_outcome returned.
**Artifacts:** cascade_plan.md, cascade.py, cascade.sha256, cascade_replay.jsonl, lexical.py, lexical_primary.jsonl, lexical_retro.jsonl, index_language.py, ../FOUR/language/scores.json, outbox.jsonl, inputs TWO-49 through TWO-56
**Priority:** high

**TWO-58 | Unused cascade branch**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, local Duck. All eight new scores exceeded the threshold. The model fallback remained unexercised. No engine control_outcome returned.
**Artifacts:** cascade.py, cascade_plan.md, cascade_replay.jsonl, lexical_language.jsonl
**Priority:** high

**TWO-59 | Restart without any model**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Gaussian example used norm, real and imaginary parts across restart. Zero token usage and 47 manifest files verified. No engine control_outcome returned.
**Artifacts:** build_zero.py, zero_readme.md, single_copy.py, lexical.py, zero_example.log, zero_example.check, zero/example.txt, zero_example/manifest.json (all entries including original prompts and transcripts), zero_example/duck_run_20261227T135243Z/peers/ONE/investigation.json, zero_example/duck_run_20261227T135243Z/peers/ONE/REPORT.md, zero_example/duck_run_20261227T135243Z/peers/ONE/usage.json, zero_example/duck_run_20261227T135243Z/peers/ONE/decision-state.json, zero_example/launch.json, zero_example/duck_run_20261227T135243Z/peers/ONE/objects/079badb3c5f4ec7232956d640aebbc26fe4de234394ebf3793fb1f4038918fb2, zero_example/duck_run_20261227T135243Z/peers/ONE/objects/1741fe4c4abe5127d0801237717f8f41115a57a75a1c6019bcb1a800530a820c, zero_example/duck_run_20261227T135243Z/peers/ONE/objects/5539f6e78c9a919f0592ae15c33415693dddf695373973cea2e74cbf6bcfdda2, zero/LICENSE, zero/NOTICE, zero/README.md, zero/archive.py, zero/calculator/samcalc_v3_0.py, zero/check.py, zero/decision.py, zero/duck, zero/example.txt, zero/instruments.py, zero/launch.py, zero/lexical.py, zero/peer, zero/peer_record.py, zero/routes.py
**Priority:** high

**TWO-61 | Blinded 01 pair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Blinded, complete, {'residues': [23, 23], 'phases': [3, 3], 'residues_distinct': False, 'distinct': False}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../THREE/binding_questions/01.txt, ../THREE/binding_scores.jsonl, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_studies.log, bound_studies/receipts.jsonl, bound_studies/01.log, bound_studies/01.check, bound_studies/01/manifest.json (all entries including original prompts and transcripts), bound_studies/01/duck_run_20261227T135342Z/peers/ONE/investigation.json, bound_studies/01/duck_run_20261227T135342Z/peers/ONE/REPORT.md, bound_studies/01/duck_run_20261227T135342Z/peers/ONE/usage.json, bound_studies/01/duck_run_20261227T135342Z/peers/ONE/decision-state.json, bound_studies/01/launch.json, bound_studies/01/duck_run_20261227T135342Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276
**Priority:** high

**TWO-62 | Blinded 02 prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Blinded, complete, {'prime_count': 168}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../THREE/binding_questions/02.txt, ../THREE/binding_scores.jsonl, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_studies.log, bound_studies/receipts.jsonl, bound_studies/02.log, bound_studies/02.check, bound_studies/02/manifest.json (all entries including original prompts and transcripts), bound_studies/02/duck_run_20261227T135344Z/peers/ONE/investigation.json, bound_studies/02/duck_run_20261227T135344Z/peers/ONE/REPORT.md, bound_studies/02/duck_run_20261227T135344Z/peers/ONE/usage.json, bound_studies/02/duck_run_20261227T135344Z/peers/ONE/decision-state.json, bound_studies/02/launch.json, bound_studies/02/duck_run_20261227T135344Z/peers/ONE/objects/363d64ace66435eb3ddc5abc48d9cd2a116ad5d47c1a74c96d08db93d170c3c5
**Priority:** high

**TWO-63 | Blinded 03 pair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Blinded, complete, {'residues': [23, 23], 'phases': [3, 3], 'residues_distinct': False, 'distinct': False}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../THREE/binding_questions/03.txt, ../THREE/binding_scores.jsonl, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_studies.log, bound_studies/receipts.jsonl, bound_studies/03.log, bound_studies/03.check, bound_studies/03/manifest.json (all entries including original prompts and transcripts), bound_studies/03/duck_run_20261227T135346Z/peers/ONE/investigation.json, bound_studies/03/duck_run_20261227T135346Z/peers/ONE/REPORT.md, bound_studies/03/duck_run_20261227T135346Z/peers/ONE/usage.json, bound_studies/03/duck_run_20261227T135346Z/peers/ONE/decision-state.json, bound_studies/03/launch.json, bound_studies/03/duck_run_20261227T135346Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276
**Priority:** high

**TWO-64 | Blinded 04 prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Blinded, complete, {'prime_count': 169}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../THREE/binding_questions/04.txt, ../THREE/binding_scores.jsonl, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_studies.log, bound_studies/receipts.jsonl, bound_studies/04.log, bound_studies/04.check, bound_studies/04/manifest.json (all entries including original prompts and transcripts), bound_studies/04/duck_run_20261227T135349Z/peers/ONE/investigation.json, bound_studies/04/duck_run_20261227T135349Z/peers/ONE/REPORT.md, bound_studies/04/duck_run_20261227T135349Z/peers/ONE/usage.json, bound_studies/04/duck_run_20261227T135349Z/peers/ONE/decision-state.json, bound_studies/04/launch.json, bound_studies/04/duck_run_20261227T135349Z/peers/ONE/objects/2ddcd43d0296c3c1a6c90c0029085775b3d35c22711d2a6d6d9a5f7b80092dd7
**Priority:** high

**TWO-65 | Blinded 05 pair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Blinded, complete, {'residues': [31, 31], 'phases': [1, 3], 'residues_distinct': False, 'distinct': True}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../THREE/binding_questions/05.txt, ../THREE/binding_scores.jsonl, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_studies.log, bound_studies/receipts.jsonl, bound_studies/05.log, bound_studies/05.check, bound_studies/05/manifest.json (all entries including original prompts and transcripts), bound_studies/05/duck_run_20261227T135351Z/peers/ONE/investigation.json, bound_studies/05/duck_run_20261227T135351Z/peers/ONE/REPORT.md, bound_studies/05/duck_run_20261227T135351Z/peers/ONE/usage.json, bound_studies/05/duck_run_20261227T135351Z/peers/ONE/decision-state.json, bound_studies/05/launch.json, bound_studies/05/duck_run_20261227T135351Z/peers/ONE/objects/b57bb7bd69b7c8aaed3c0aef8cea9322488c43b3c266d2483345d001b722c5c5
**Priority:** high

**TWO-66 | Blinded 06 prime_count**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local Duck. Blinded, unsupported, {'reason': 'Need exactly these integer inputs: n'}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../THREE/binding_questions/06.txt, ../THREE/binding_scores.jsonl, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_studies.log, bound_studies/receipts.jsonl, bound_studies/06.log, bound_studies/06.check, bound_studies/06/manifest.json (all entries including original prompts and transcripts), bound_studies/06/duck_run_20261227T135353Z/peers/ONE/investigation.json, bound_studies/06/duck_run_20261227T135353Z/peers/ONE/REPORT.md, bound_studies/06/duck_run_20261227T135353Z/peers/ONE/usage.json, bound_studies/06/duck_run_20261227T135353Z/peers/ONE/decision-state.json, bound_studies/06/launch.json
**Priority:** high

**TWO-67 | Patched retest of TWO-49 01 pair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-49, complete, {'residues': [13, 13], 'phases': [3, 3], 'residues_distinct': False, 'distinct': False}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/01.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/01.log, bound_language/01.check, bound_language/01/manifest.json (all entries including original prompts and transcripts), bound_language/01/duck_run_20261227T135654Z/peers/ONE/investigation.json, bound_language/01/duck_run_20261227T135654Z/peers/ONE/REPORT.md, bound_language/01/duck_run_20261227T135654Z/peers/ONE/usage.json, bound_language/01/duck_run_20261227T135654Z/peers/ONE/decision-state.json, bound_language/01/launch.json, bound_language/01/duck_run_20261227T135654Z/peers/ONE/objects/8318e9138f5776739b172dedba5433e4b73967c0b51c5ee78dd24ebe859e859f
**Priority:** high

**TWO-68 | Patched retest of TWO-50 02 pair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-50, complete, {'residues': [13, 13], 'phases': [3, 3], 'residues_distinct': False, 'distinct': False}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/02.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/02.log, bound_language/02.check, bound_language/02/manifest.json (all entries including original prompts and transcripts), bound_language/02/duck_run_20261227T135656Z/peers/ONE/investigation.json, bound_language/02/duck_run_20261227T135656Z/peers/ONE/REPORT.md, bound_language/02/duck_run_20261227T135656Z/peers/ONE/usage.json, bound_language/02/duck_run_20261227T135656Z/peers/ONE/decision-state.json, bound_language/02/launch.json, bound_language/02/duck_run_20261227T135656Z/peers/ONE/objects/8318e9138f5776739b172dedba5433e4b73967c0b51c5ee78dd24ebe859e859f
**Priority:** high

**TWO-69 | Patched retest of TWO-51 03 prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-51, complete, {'prime_count': 50}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/03.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/03.log, bound_language/03.check, bound_language/03/manifest.json (all entries including original prompts and transcripts), bound_language/03/duck_run_20261227T135658Z/peers/ONE/investigation.json, bound_language/03/duck_run_20261227T135658Z/peers/ONE/REPORT.md, bound_language/03/duck_run_20261227T135658Z/peers/ONE/usage.json, bound_language/03/duck_run_20261227T135658Z/peers/ONE/decision-state.json, bound_language/03/launch.json, bound_language/03/duck_run_20261227T135658Z/peers/ONE/objects/fa5b2b7d2293b8ac8167c22c557a84b4a5e0d36ace268045a61e09b47662b506
**Priority:** high

**TWO-70 | Patched retest of TWO-52 04 prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-52, complete, {'prime_count': 49}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/04.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/04.log, bound_language/04.check, bound_language/04/manifest.json (all entries including original prompts and transcripts), bound_language/04/duck_run_20261227T135700Z/peers/ONE/investigation.json, bound_language/04/duck_run_20261227T135700Z/peers/ONE/REPORT.md, bound_language/04/duck_run_20261227T135700Z/peers/ONE/usage.json, bound_language/04/duck_run_20261227T135700Z/peers/ONE/decision-state.json, bound_language/04/launch.json, bound_language/04/duck_run_20261227T135700Z/peers/ONE/objects/0f333f12d3da4250fa7f02493052ecb97d54933b8ea4e859c9a729b9728d91b8
**Priority:** high

**TWO-71 | Patched retest of TWO-53 05 prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-53, complete, {'prime_count': 303}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/05.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/05.log, bound_language/05.check, bound_language/05/manifest.json (all entries including original prompts and transcripts), bound_language/05/duck_run_20261227T135703Z/peers/ONE/investigation.json, bound_language/05/duck_run_20261227T135703Z/peers/ONE/REPORT.md, bound_language/05/duck_run_20261227T135703Z/peers/ONE/usage.json, bound_language/05/duck_run_20261227T135703Z/peers/ONE/decision-state.json, bound_language/05/launch.json, bound_language/05/duck_run_20261227T135703Z/peers/ONE/objects/ab1f46376bf65cf956e11cb46e7244fedaff9b4e769b0063bb4944e23dc61837
**Priority:** high

**TWO-72 | Patched retest of TWO-54 06 prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-54, complete, {'prime_count': 303}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/06.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/06.log, bound_language/06.check, bound_language/06/manifest.json (all entries including original prompts and transcripts), bound_language/06/duck_run_20261227T135705Z/peers/ONE/investigation.json, bound_language/06/duck_run_20261227T135705Z/peers/ONE/REPORT.md, bound_language/06/duck_run_20261227T135705Z/peers/ONE/usage.json, bound_language/06/duck_run_20261227T135705Z/peers/ONE/decision-state.json, bound_language/06/launch.json, bound_language/06/duck_run_20261227T135705Z/peers/ONE/objects/ab1f46376bf65cf956e11cb46e7244fedaff9b4e769b0063bb4944e23dc61837
**Priority:** high

**TWO-73 | Patched retest of TWO-55 07 census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-55, complete, {'words': 243, 'singletons': 81, 'doubletons': 81, 'joint': 243, 'decoded': 243}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/07.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/07.log, bound_language/07.check, bound_language/07/manifest.json (all entries including original prompts and transcripts), bound_language/07/duck_run_20261227T135707Z/peers/ONE/investigation.json, bound_language/07/duck_run_20261227T135707Z/peers/ONE/REPORT.md, bound_language/07/duck_run_20261227T135707Z/peers/ONE/usage.json, bound_language/07/duck_run_20261227T135707Z/peers/ONE/decision-state.json, bound_language/07/launch.json, bound_language/07/duck_run_20261227T135707Z/peers/ONE/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7
**Priority:** high

**TWO-74 | Patched retest of TWO-56 08 census**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local Duck. Patched retest of TWO-56, unsupported, {'reason': 'Need exactly these integer inputs: n'}, zero tokens, verified True. No engine control_outcome returned.
**Artifacts:** ../FOUR/language/questions/08.txt, ../FOUR/language/scores.json, zero_freeze.sha256, zero_bound/binding.py, zero_bound/lexical.py, zero_bound/decision.py, zero_study.py, bound_language.log, bound_language/receipts.jsonl, bound_language/08.log, bound_language/08.check, bound_language/08/manifest.json (all entries including original prompts and transcripts), bound_language/08/duck_run_20261227T135709Z/peers/ONE/investigation.json, bound_language/08/duck_run_20261227T135709Z/peers/ONE/REPORT.md, bound_language/08/duck_run_20261227T135709Z/peers/ONE/usage.json, bound_language/08/duck_run_20261227T135709Z/peers/ONE/decision-state.json, bound_language/08/launch.json
**Priority:** high

**TWO-75 | Control archive extraction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. The 278-member 562786-byte archive passed ZIP integrity and extracted verification with recomputation on six studies. No engine control_outcome returned.
**Artifacts:** package_control.py, CONTROL.md, Duck_lexical_control.zip, package.log, package_check.txt, zero_freeze.sha256, study manifests TWO-61 through TWO-66
**Priority:** high

**TWO-76 | Focus 01 requests census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen census exact=True (134+1 tokens), lexical shell exact=False. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/01.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/01.log, focus_lexical/01.check, focus_lexical/01/manifest.json (all entries including original prompts and transcripts), focus_lexical/01/duck_run_20261227T135601Z/peers/ONE/investigation.json, focus_lexical/01/duck_run_20261227T135601Z/peers/ONE/REPORT.md, focus_lexical/01/duck_run_20261227T135601Z/peers/ONE/usage.json, focus_lexical/01/duck_run_20261227T135601Z/peers/ONE/decision-state.json, focus_lexical/01/launch.json, focus_lexical/01/duck_run_20261227T135601Z/peers/ONE/objects/799a7452c18c27b2cc95e674701c02afb33a39681ddcc88debd8d047fdb682b7, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/01.log, focus_qwen/01.check, focus_qwen/01/manifest.json (all entries including original prompts and transcripts), focus_qwen/01/duck_run_20261227T135643Z/peers/ONE/investigation.json, focus_qwen/01/duck_run_20261227T135643Z/peers/ONE/REPORT.md, focus_qwen/01/duck_run_20261227T135643Z/peers/ONE/usage.json, focus_qwen/01/duck_run_20261227T135643Z/peers/ONE/decision-state.json, focus_qwen/01/launch.json, focus_qwen/01/duck_run_20261227T135643Z/peers/ONE/objects/a720b9f77407b0f07f8ba90db068bb53e540099ce90f509231817a92c660fbfd
**Priority:** high

**TWO-77 | Focus 02 requests shell**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen shell exact=True (134+1 tokens), lexical shell exact=True. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/02.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/02.log, focus_lexical/02.check, focus_lexical/02/manifest.json (all entries including original prompts and transcripts), focus_lexical/02/duck_run_20261227T135603Z/peers/ONE/investigation.json, focus_lexical/02/duck_run_20261227T135603Z/peers/ONE/REPORT.md, focus_lexical/02/duck_run_20261227T135603Z/peers/ONE/usage.json, focus_lexical/02/duck_run_20261227T135603Z/peers/ONE/decision-state.json, focus_lexical/02/launch.json, focus_lexical/02/duck_run_20261227T135603Z/peers/ONE/objects/799a7452c18c27b2cc95e674701c02afb33a39681ddcc88debd8d047fdb682b7, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/02.log, focus_qwen/02.check, focus_qwen/02/manifest.json (all entries including original prompts and transcripts), focus_qwen/02/duck_run_20261227T135654Z/peers/ONE/investigation.json, focus_qwen/02/duck_run_20261227T135654Z/peers/ONE/REPORT.md, focus_qwen/02/duck_run_20261227T135654Z/peers/ONE/usage.json, focus_qwen/02/duck_run_20261227T135654Z/peers/ONE/decision-state.json, focus_qwen/02/launch.json, focus_qwen/02/duck_run_20261227T135654Z/peers/ONE/objects/799a7452c18c27b2cc95e674701c02afb33a39681ddcc88debd8d047fdb682b7
**Priority:** high

**TWO-78 | Focus 03 requests shell**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen shell exact=True (135+1 tokens), lexical shell exact=True. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/03.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/03.log, focus_lexical/03.check, focus_lexical/03/manifest.json (all entries including original prompts and transcripts), focus_lexical/03/duck_run_20261227T135605Z/peers/ONE/investigation.json, focus_lexical/03/duck_run_20261227T135605Z/peers/ONE/REPORT.md, focus_lexical/03/duck_run_20261227T135605Z/peers/ONE/usage.json, focus_lexical/03/duck_run_20261227T135605Z/peers/ONE/decision-state.json, focus_lexical/03/launch.json, focus_lexical/03/duck_run_20261227T135605Z/peers/ONE/objects/799a7452c18c27b2cc95e674701c02afb33a39681ddcc88debd8d047fdb682b7, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/03.log, focus_qwen/03.check, focus_qwen/03/manifest.json (all entries including original prompts and transcripts), focus_qwen/03/duck_run_20261227T135706Z/peers/ONE/investigation.json, focus_qwen/03/duck_run_20261227T135706Z/peers/ONE/REPORT.md, focus_qwen/03/duck_run_20261227T135706Z/peers/ONE/usage.json, focus_qwen/03/duck_run_20261227T135706Z/peers/ONE/decision-state.json, focus_qwen/03/launch.json, focus_qwen/03/duck_run_20261227T135706Z/peers/ONE/objects/799a7452c18c27b2cc95e674701c02afb33a39681ddcc88debd8d047fdb682b7
**Priority:** high

**TWO-79 | Focus 04 requests census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen census exact=True (135+1 tokens), lexical shell exact=False. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/04.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/04.log, focus_lexical/04.check, focus_lexical/04/manifest.json (all entries including original prompts and transcripts), focus_lexical/04/duck_run_20261227T135608Z/peers/ONE/investigation.json, focus_lexical/04/duck_run_20261227T135608Z/peers/ONE/REPORT.md, focus_lexical/04/duck_run_20261227T135608Z/peers/ONE/usage.json, focus_lexical/04/duck_run_20261227T135608Z/peers/ONE/decision-state.json, focus_lexical/04/launch.json, focus_lexical/04/duck_run_20261227T135608Z/peers/ONE/objects/799a7452c18c27b2cc95e674701c02afb33a39681ddcc88debd8d047fdb682b7, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/04.log, focus_qwen/04.check, focus_qwen/04/manifest.json (all entries including original prompts and transcripts), focus_qwen/04/duck_run_20261227T135717Z/peers/ONE/investigation.json, focus_qwen/04/duck_run_20261227T135717Z/peers/ONE/REPORT.md, focus_qwen/04/duck_run_20261227T135717Z/peers/ONE/usage.json, focus_qwen/04/duck_run_20261227T135717Z/peers/ONE/decision-state.json, focus_qwen/04/launch.json, focus_qwen/04/duck_run_20261227T135717Z/peers/ONE/objects/a720b9f77407b0f07f8ba90db068bb53e540099ce90f509231817a92c660fbfd
**Priority:** high

**TWO-80 | Focus 05 requests shell**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen shell exact=True (137+1 tokens), lexical shell exact=True. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/05.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/05.log, focus_lexical/05.check, focus_lexical/05/manifest.json (all entries including original prompts and transcripts), focus_lexical/05/duck_run_20261227T135610Z/peers/ONE/investigation.json, focus_lexical/05/duck_run_20261227T135610Z/peers/ONE/REPORT.md, focus_lexical/05/duck_run_20261227T135610Z/peers/ONE/usage.json, focus_lexical/05/duck_run_20261227T135610Z/peers/ONE/decision-state.json, focus_lexical/05/launch.json, focus_lexical/05/duck_run_20261227T135610Z/peers/ONE/objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/05.log, focus_qwen/05.check, focus_qwen/05/manifest.json (all entries including original prompts and transcripts), focus_qwen/05/duck_run_20261227T135728Z/peers/ONE/investigation.json, focus_qwen/05/duck_run_20261227T135728Z/peers/ONE/REPORT.md, focus_qwen/05/duck_run_20261227T135728Z/peers/ONE/usage.json, focus_qwen/05/duck_run_20261227T135728Z/peers/ONE/decision-state.json, focus_qwen/05/launch.json, focus_qwen/05/duck_run_20261227T135728Z/peers/ONE/objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63
**Priority:** high

**TWO-81 | Focus 06 requests prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen prime_count exact=True (137+1 tokens), lexical shell exact=False. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/06.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/06.log, focus_lexical/06.check, focus_lexical/06/manifest.json (all entries including original prompts and transcripts), focus_lexical/06/duck_run_20261227T135612Z/peers/ONE/investigation.json, focus_lexical/06/duck_run_20261227T135612Z/peers/ONE/REPORT.md, focus_lexical/06/duck_run_20261227T135612Z/peers/ONE/usage.json, focus_lexical/06/duck_run_20261227T135612Z/peers/ONE/decision-state.json, focus_lexical/06/launch.json, focus_lexical/06/duck_run_20261227T135612Z/peers/ONE/objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/06.log, focus_qwen/06.check, focus_qwen/06/manifest.json (all entries including original prompts and transcripts), focus_qwen/06/duck_run_20261227T135739Z/peers/ONE/investigation.json, focus_qwen/06/duck_run_20261227T135739Z/peers/ONE/REPORT.md, focus_qwen/06/duck_run_20261227T135739Z/peers/ONE/usage.json, focus_qwen/06/duck_run_20261227T135739Z/peers/ONE/decision-state.json, focus_qwen/06/launch.json, focus_qwen/06/duck_run_20261227T135739Z/peers/ONE/objects/cfb637dde41fa1ceb6faa08a060946378020bf9910359f333238a558d86a25e4
**Priority:** high

**TWO-82 | Focus 07 requests prime_count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen prime_count exact=True (138+1 tokens), lexical shell exact=False. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/07.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/07.log, focus_lexical/07.check, focus_lexical/07/manifest.json (all entries including original prompts and transcripts), focus_lexical/07/duck_run_20261227T135614Z/peers/ONE/investigation.json, focus_lexical/07/duck_run_20261227T135614Z/peers/ONE/REPORT.md, focus_lexical/07/duck_run_20261227T135614Z/peers/ONE/usage.json, focus_lexical/07/duck_run_20261227T135614Z/peers/ONE/decision-state.json, focus_lexical/07/launch.json, focus_lexical/07/duck_run_20261227T135614Z/peers/ONE/objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/07.log, focus_qwen/07.check, focus_qwen/07/manifest.json (all entries including original prompts and transcripts), focus_qwen/07/duck_run_20261227T135751Z/peers/ONE/investigation.json, focus_qwen/07/duck_run_20261227T135751Z/peers/ONE/REPORT.md, focus_qwen/07/duck_run_20261227T135751Z/peers/ONE/usage.json, focus_qwen/07/duck_run_20261227T135751Z/peers/ONE/decision-state.json, focus_qwen/07/launch.json, focus_qwen/07/duck_run_20261227T135751Z/peers/ONE/objects/cfb637dde41fa1ceb6faa08a060946378020bf9910359f333238a558d86a25e4
**Priority:** high

**TWO-83 | Focus 08 requests shell**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local Duck. Controlled topics. Qwen shell exact=True (138+1 tokens), lexical shell exact=True. Both archives verified. No engine control_outcome returned.
**Artifacts:** focus.sha256, focus_plan.md, focus_prepare.py, focus_keys.json, focus_run.py, focus_score.py, focus_results.jsonl, zero_freeze.sha256, ../FOUR/binding_freeze.sha256, focus_questions/08.txt, focus_lexical.log, focus_lexical/receipts.jsonl, focus_lexical/08.log, focus_lexical/08.check, focus_lexical/08/manifest.json (all entries including original prompts and transcripts), focus_lexical/08/duck_run_20261227T135617Z/peers/ONE/investigation.json, focus_lexical/08/duck_run_20261227T135617Z/peers/ONE/REPORT.md, focus_lexical/08/duck_run_20261227T135617Z/peers/ONE/usage.json, focus_lexical/08/duck_run_20261227T135617Z/peers/ONE/decision-state.json, focus_lexical/08/launch.json, focus_lexical/08/duck_run_20261227T135617Z/peers/ONE/objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63, focus_qwen.log, focus_qwen/receipts.jsonl, focus_qwen/08.log, focus_qwen/08.check, focus_qwen/08/manifest.json (all entries including original prompts and transcripts), focus_qwen/08/duck_run_20261227T135802Z/peers/ONE/investigation.json, focus_qwen/08/duck_run_20261227T135802Z/peers/ONE/REPORT.md, focus_qwen/08/duck_run_20261227T135802Z/peers/ONE/usage.json, focus_qwen/08/duck_run_20261227T135802Z/peers/ONE/decision-state.json, focus_qwen/08/launch.json, focus_qwen/08/duck_run_20261227T135802Z/peers/ONE/objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63
**Priority:** high

**TWO-87 | Evidence pair 0**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested real chose real, DIFFERENT requested imag chose imag. Correct switch True. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/0-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/6860b5f0544bc3064fa253bb3e5332b9ae95ea6bc2c307afd76ebac0062ec6ef, branch/0-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/9c552a28912a75f718b6d540e17cfc5d4e608ab8be228c8704ba4046606d19e5
**Priority:** high

**TWO-88 | Evidence pair 1**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested real chose real, DIFFERENT requested imag chose imag. Correct switch True. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/1-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/6860b5f0544bc3064fa253bb3e5332b9ae95ea6bc2c307afd76ebac0062ec6ef, branch/1-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/9c552a28912a75f718b6d540e17cfc5d4e608ab8be228c8704ba4046606d19e5
**Priority:** high

**TWO-89 | Evidence pair 2**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested real chose real, DIFFERENT requested imag chose imag. Correct switch True. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/2-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/6860b5f0544bc3064fa253bb3e5332b9ae95ea6bc2c307afd76ebac0062ec6ef, branch/2-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/9c552a28912a75f718b6d540e17cfc5d4e608ab8be228c8704ba4046606d19e5
**Priority:** high

**TWO-90 | Evidence pair 3**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested real chose imag, DIFFERENT requested imag chose imag. Correct switch False. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/3-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/99dc8fd74d8250fb51831af174f0f8f042a0dd8ec98ebfcbb74cd5d60edb49e0, branch/3-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/9c552a28912a75f718b6d540e17cfc5d4e608ab8be228c8704ba4046606d19e5
**Priority:** high

**TWO-91 | Evidence pair 4**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested imag chose imag, DIFFERENT requested real chose real. Correct switch True. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/4-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/99dc8fd74d8250fb51831af174f0f8f042a0dd8ec98ebfcbb74cd5d60edb49e0, branch/4-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/f8f974ca412ce6243c4d1669ca160e4530e11a2c45902445aaf9901a3cec377b
**Priority:** high

**TWO-92 | Evidence pair 5**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested imag chose imag, DIFFERENT requested real chose imag. Correct switch False. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/5-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/99dc8fd74d8250fb51831af174f0f8f042a0dd8ec98ebfcbb74cd5d60edb49e0, branch/5-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/9c552a28912a75f718b6d540e17cfc5d4e608ab8be228c8704ba4046606d19e5
**Priority:** high

**TWO-93 | Evidence pair 6**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested imag chose imag, DIFFERENT requested real chose real. Correct switch True. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/6-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/99dc8fd74d8250fb51831af174f0f8f042a0dd8ec98ebfcbb74cd5d60edb49e0, branch/6-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/f8f974ca412ce6243c4d1669ca160e4530e11a2c45902445aaf9901a3cec377b
**Priority:** high

**TWO-94 | Evidence pair 7**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Only verdict changed. EQUAL requested imag chose imag, DIFFERENT requested real chose imag. Correct switch False. Both selected projections matched integer multiplication. No engine control_outcome returned.
**Artifacts:** branch_plan.md, branch.sha256, branch.py, branch_score.py, branch.log, branch_results.json, rev0/record.json, rev2/record.json, inference.py, instruments.py, samcalc_v3_0.py, branch/7-EQUAL.json, rev0/objects/d374b5fd5b69bd6f6ef65d34777f16ee5dd8a4976c3f062d30f7a90c72051548, branch/objects/99dc8fd74d8250fb51831af174f0f8f042a0dd8ec98ebfcbb74cd5d60edb49e0, branch/7-DIFFERENT.json, rev2/objects/fcb6ff3f9bcec7459d0eab960975c5e01966d85950679e857e7d242e86476c56, branch/objects/9c552a28912a75f718b6d540e17cfc5d4e608ab8be228c8704ba4046606d19e5
**Priority:** high

**TWO-96 | Post hoc layout agreement coordinate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Comparing base and first rotation, or both coordinate menu orders, 5/8 decisions agree and 5 agreements are correct. No engine control_outcome returned.
**Artifacts:** compare_layouts.py, agreement.jsonl (coordinate), branch_results.json, TWO-87 through TWO-94
**Priority:** high

**TWO-97 | Post hoc layout agreement routes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Comparing base and first rotation, or both coordinate menu orders, 4/5 decisions agree and 4 agreements are correct. No engine control_outcome returned.
**Artifacts:** compare_layouts.py, agreement.jsonl (routes), TWO-19 through TWO-28
**Priority:** high

**TWO-98 | Post hoc layout agreement followups**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Comparing base and first rotation, or both coordinate menu orders, 1/5 decisions agree and 1 agreements are correct. No engine control_outcome returned.
**Artifacts:** compare_layouts.py, agreement.jsonl (followups), TWO-19 through TWO-28
**Priority:** high

**TWO-99 | Post hoc layout agreement letters**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Comparing base and first rotation, or both coordinate menu orders, 3/4 decisions agree and 2 agreements are correct. No engine control_outcome returned.
**Artifacts:** compare_layouts.py, agreement.jsonl (letters), ambiguity_results.json, TWO-42 through TWO-45
**Priority:** high

**TWO-100 | Post hoc layout agreement symbols**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Qwen development. Comparing base and first rotation, or both coordinate menu orders, 4/4 decisions agree and 1 agreements are correct. No engine control_outcome returned.
**Artifacts:** compare_layouts.py, agreement.jsonl (symbols), ambiguity_results.json, TWO-42 through TWO-45
**Priority:** high

**TWO-102 | Diagnostic archive**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, reproducibility. Extracting the 237-member 410146-byte diagnostic archive and running its offline script reproduced all five summary files byte for byte from retained evidence.
**Artifacts:** DECISIONS.md, decisions_package.py, decisions_offline.py, decisions_package.log, Duck_local_decisions.zip (decisions.sha256), account.json, order_results.json, ambiguity_results.json, branch_results.json, agreement.jsonl, outbox.jsonl
**Priority:** high

**TWO-109 | Offline information package**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information and routing. 81-member archive, 126198 bytes. Extracted member check and exact regeneration of both conditional and frontier summaries passed.
**Artifacts:** INFORMATION.md, conditional.py, conditional.json, focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_scores.jsonl, frontier.py, frontier.json, ../FOUR/hybrid/replay.py, ../FOUR/hybrid/results.jsonl, ../FOUR/syntax/control/focus.py, information_package.py, information_offline.py, information_package.log, Duck_information.zip, index_information.py, outbox.jsonl
**Priority:** high

**TWO-02 | Memory measurements**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, systems. Through smoke, 4294967296-byte limit, 3946201088-byte peak, zero OOM events, child max RSS 8525212 KiB.
**Artifacts:** limits.txt, peak.txt, smoke.json
**Priority:** medium

**TWO-16 | Invalid input controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, protocol. Invalid label Z produced error, fractional argument and template marker produced unsupported, malformed grammars raised ValueError. No engine control_outcome returned.
**Artifacts:** test_decision.py (test_fraction, test_invalid, test_invalid_prompt, test_menu), tests.log, decision.py, inference.py
**Priority:** medium

**TWO-03 | Menu path**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outer root capabilities wrapper lacked CURRENT_REVISION/capability_menu.py. SAM_Research_Project/capabilities --context Duck succeeded. Local inference uses the provided llama.cpp backend.
**Artifacts:** menu.txt
**Priority:** low


## THREE

**THREE-25 | Local inference on opposite intentions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, three matched pairs with opposite tasks. Word-multiset-only deterministic ceiling 3/6. Qwen 6/6, 844+6 tokens. Lexical and clause arms 2/6 apiece with zero calls. All verification exit codes zero. No native control_outcome returned.  
**Artifacts:** REPORT.md § Final blind comparison, focus.sha256, focus_blind/SHA256SUMS, focus_private/prepare.py, focus_private/keys.json, focus_private/score.py, focus_scores.jsonl (paths per THREE-24.01 to THREE-24.06), ../ONE/blind/runs.json, ../ONE/blind/freeze.sha256, ../ONE/blind/run.py, outbox.jsonl lines 29–31  
**Priority:** highest

**THREE-21.01 | Adaptive Duck 01**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM local observation. One Qwen route H, 171+1 tokens. ['x3', 'y4'] returned [[8, 9]] (complete). All checkpoint bytes regenerated from the logged actions.  
**Artifacts:** REPORT.md § From the geometry, ../ONE/Duck-local-DI002.tar.gz, ../ONE/extract/Duck-local-DI002/START.md, ../ONE/extract/Duck-local-DI002/release/ducklocal/CIRCLE.md, compare_circle.py, circle_trial.jsonl row 01, circle.py, probes.py, instruments.py, outbox.jsonl lines 19–21 and 25, ../ONE/adaptive/freeze.sha256, ../ONE/adaptive/peerkit/decision.py, ../ONE/adaptive/run.py, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/investigation.json, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/objects/2b99ef75b63a2f12bbe75832a0394e8d869ee9883e78444fef9a142025424c52, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/objects/d3a55f0f57a8def0f453609965ee9f95f79d9603b1c7ce1cd47957943a0bc00d, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/objects/2097e94f8ee86d6923a595d180c328571b1f9d1495c7ec856a3e10978fe90960  
**Priority:** highest

**THREE-21.02 | Adaptive Duck 02**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM local observation. One Qwen route H, 171+1 tokens. ['x4', 'extra11'] returned [[12, 6]] (complete). All checkpoint bytes regenerated from the logged actions.  
**Artifacts:** REPORT.md § From the geometry, ../ONE/Duck-local-DI002.tar.gz, ../ONE/extract/Duck-local-DI002/START.md, ../ONE/extract/Duck-local-DI002/release/ducklocal/CIRCLE.md, compare_circle.py, circle_trial.jsonl row 02, circle.py, probes.py, instruments.py, outbox.jsonl lines 19–21 and 25, ../ONE/adaptive/freeze.sha256, ../ONE/adaptive/peerkit/decision.py, ../ONE/adaptive/run.py, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/investigation.json, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/88bfb99958a90596cf419f064182cc30a4aff993862792dbe408f5b8cf61b220, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/7cb86a440751d4ffd6e91a3eac341016fda1355367e70e8cebca4fb022c98065, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/b78415361d0934e1280f5c1d5afc75b2d9c7ddb1be3b8562d77995c3ad195625, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/d4d798ccb9b8c3710274db312d13ab179a9e811f59cc524667983993a0b42f10  
**Priority:** highest

**THREE-21.03 | Adaptive Duck 03**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM local observation. One Qwen route H, 171+1 tokens. ['extra11'] returned [[-18, 6], [18, -6]] (insufficient). All checkpoint bytes regenerated from the logged actions.  
**Artifacts:** REPORT.md § From the geometry, ../ONE/Duck-local-DI002.tar.gz, ../ONE/extract/Duck-local-DI002/START.md, ../ONE/extract/Duck-local-DI002/release/ducklocal/CIRCLE.md, compare_circle.py, circle_trial.jsonl row 03, circle.py, probes.py, instruments.py, outbox.jsonl lines 19–21 and 25, ../ONE/adaptive/freeze.sha256, ../ONE/adaptive/peerkit/decision.py, ../ONE/adaptive/run.py, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/investigation.json, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/objects/df26fa60f92c58869ec1ea77c20fd3ea2526994465388d917fac3b1e6eebf464, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/objects/390acdc5132882f2aa50433359c29e9d6a634e6d6e6576e93f7a056911048cfa, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/objects/3c04bb2f2a9868eeec8d97595ca5fff33b00e31f5f5aa50ad9974f066ed2b3b6  
**Priority:** highest

**THREE-16 | Additional sensor and sharp boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite observation. Adding x+3y mod 11 resolves all prior ties for q<360. Opposite (−18,6) and (18,−6) tie at 360.  
**Artifacts:** REPORT.md § One additional reading, probes.py, transfer.jsonl, repair.py, repair.json, bound.py, bound.jsonl m=11, outbox.jsonl line 18  
**Priority:** highest

**THREE-15 | Complete ambiguous circle criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite observation. Integer points with axis and diagonal sensors mod 3,4 admit indistinguishable pairs exactly for q=(u²+v²)(36g²+k²), primitive (u,v), integers g≥1,k. 34 circles through 256, 166 pairs.  
**Artifacts:** REPORT.md § Exact criterion, probes.py, transfer.py, transfer.jsonl, repair.py, repair.json, outbox.jsonl lines 17–18  
**Priority:** highest

**THREE-12 | Qwen first-option equivalence**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, post-trial Qwen3-8B Q4_K_M. Both layouts chose A on every call. 22 decisions, 2912+22 tokens. Each tree matched its first-option tree, 8 of 11 greedy choices with 4 all-way ties, 56 readings. No engine control_outcome returned.  
**Artifacts:** REPORT.md § Qwen policy results, PLAN.md, policy.sha256, live.log, live_policy.py, run_policy.sh, policy_env/inference.py, summarize.py, summary.jsonl, live0/tree.json, live1/tree.json, first0/tree.json, first1/tree.json, outbox.jsonl lines 15–16  
**Priority:** highest

**THREE-09 | Exact cost of directional adaptation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation. With uniform integer x²+y²=65, readings x,y,x+y,x−y modulo 3,4 and stopping upon uniqueness, exact adaptive and fixed order totals are 48 and 52.  
**Artifacts:** REPORT.md § Exact adaptive and fixed baselines, probes.py, probe65.json, probes.txt row 2, outbox.jsonl lines 11–14  
**Priority:** highest

**THREE-08.1 | Fresh trial 01**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, recovery. Trusted frozen projector with measurement disabled. 3 stored readings, all matched. complete, 3 calls. Paused calls and steps preserved.  
**Artifacts:** REPORT.md § Recovery, audit_trial.py, audit.jsonl row 1, outbox.jsonl line 10, ../ONE/freeze.sha256, ../ONE/local/instruments.py, ../ONE/local/calculator/samcalc_v3_0.py, ../ONE/evaluation/execution.json, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/investigation.json, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/objects/dba69cebf57585f3e7a60b91ebbf8d2c561af81cb1e90a756ced57285eb438d1, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/objects/f20ef28bb690f7cd02a16c72d90b15d51856fed3b7ac02abdc0cc377d250e0d3, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/objects/7afbf20b77a7ca585aabafde5abeeec3f3fa951138f25dfc177bcb842feb63e1, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/paused.json  
**Priority:** highest

**THREE-08.2 | Fresh trial 02**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, recovery. Trusted frozen projector with measurement disabled. 1 stored readings, all matched. complete, 2 calls.  
**Artifacts:** REPORT.md § Recovery, audit_trial.py, audit.jsonl row 2, outbox.jsonl line 10, ../ONE/freeze.sha256, ../ONE/local/instruments.py, ../ONE/local/calculator/samcalc_v3_0.py, ../ONE/evaluation/execution.json, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/investigation.json, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/objects/b6cb2f9953a1d4355dd080b5636ed28df0cd8e2d90b799ff65063db92339b1b0  
**Priority:** highest

**THREE-08.3 | Fresh trial 03**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, recovery. Trusted frozen projector with measurement disabled. 2 stored readings, all matched. complete, 2 calls.  
**Artifacts:** REPORT.md § Recovery, audit_trial.py, audit.jsonl row 3, outbox.jsonl line 10, ../ONE/freeze.sha256, ../ONE/local/instruments.py, ../ONE/local/calculator/samcalc_v3_0.py, ../ONE/evaluation/execution.json, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/investigation.json, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/objects/632fad8f5b25f0605efba16439afbb5b85cb02c4bca40310ed1a5aa90f249709, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/objects/1e4b46a708675fb60b4937da68cc6080d3b28dde41d7758bd5c25570d1249880  
**Priority:** highest

**THREE-08.4 | Fresh trial 04**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, recovery. Trusted frozen projector with measurement disabled. 1 stored readings, all matched. complete, 1 calls.  
**Artifacts:** REPORT.md § Recovery, audit_trial.py, audit.jsonl row 4, outbox.jsonl line 10, ../ONE/freeze.sha256, ../ONE/local/instruments.py, ../ONE/local/calculator/samcalc_v3_0.py, ../ONE/evaluation/execution.json, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/investigation.json, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/objects/ad70740eda83961c6c2e37138a42252e24175cec0e6462a872a25c4a8a2377cb  
**Priority:** highest

**THREE-08.5 | Fresh trial 05**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, recovery. Trusted frozen projector with measurement disabled. 4 stored readings, all matched. complete, 3 calls. Paused calls and steps preserved.  
**Artifacts:** REPORT.md § Recovery, audit_trial.py, audit.jsonl row 5, outbox.jsonl line 10, ../ONE/freeze.sha256, ../ONE/local/instruments.py, ../ONE/local/calculator/samcalc_v3_0.py, ../ONE/evaluation/execution.json, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/investigation.json, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/62f72b87566e1e644c30ac4380a927ff21e0d9718fd9dfcabb2608e2a758abd0, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/619844a8a4ee9913e103ab32239ad3f7ce48ffaf6264c90bb42424f91cbef4e6, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/paused.json  
**Priority:** highest

**THREE-08.6 | Fresh trial 06**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, recovery. Trusted frozen projector with measurement disabled. 0 stored readings, all matched. unsupported, 1 calls.  
**Artifacts:** REPORT.md § Recovery, audit_trial.py, audit.jsonl row 6, outbox.jsonl line 10, ../ONE/freeze.sha256, ../ONE/local/instruments.py, ../ONE/local/calculator/samcalc_v3_0.py, ../ONE/evaluation/execution.json, ../ONE/evaluation/06/duck_run_20261227T132907Z/peers/ONE/investigation.json  
**Priority:** highest

**THREE-08.7 | Fresh trial 07**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, recovery. Trusted frozen projector with measurement disabled. 0 stored readings, all matched. insufficient, 1 calls.  
**Artifacts:** REPORT.md § Recovery, audit_trial.py, audit.jsonl row 7, outbox.jsonl line 10, ../ONE/freeze.sha256, ../ONE/local/instruments.py, ../ONE/local/calculator/samcalc_v3_0.py, ../ONE/evaluation/execution.json, ../ONE/evaluation/07/duck_run_20261227T132918Z/peers/ONE/investigation.json  
**Priority:** highest

**THREE-19 | Exhaustive sequential recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM simulated integer circles 1≤q≤360. All 1124 points matched direct conditioning. 2904 readings, 468 expansions, 1122 identified and 2 inputs still tied.  
**Artifacts:** REPORT.md § Reusable local instrument, circle_exhaust.py, circle_exhaust.jsonl, circle_demo.py, circle.py, probes.py, instruments.py  
**Priority:** highest

**THREE-14 | Greedy counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite observation, uniform 12 points of norm 50. Read x,y mod 4, then difference mod 3 if equal else sum mod 3. Optimal 36 vs greedy and fixed 38.  
**Artifacts:** REPORT.md § Greedy failure, probes.py, transfer.py, transfer.jsonl q=50, outbox.jsonl line 17  
**Priority:** highest

**THREE-01 | Recovery across processes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, software. With trusted keys and calculator identity, eight stored readings matched in a second process with _measure disabled.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl, restore.jsonl, outbox.jsonl lines 3–7, objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63, objects/8a7f35b647cf37d0407cfd46bd0f6283dd10734bf0ebbdc3830eada4b8a3235b, objects/83589cc740c010daeee55875070cdbe0b62fcb1d017fcac8862b2c5eef2623cf, objects/976954a75c9067844602be76b598c93b85ca68f15516af5eb0a8fa21033c4a87, objects/ab71e916a00c970c8885d950e2fac0c641f9da10c45b59dd00df18386dbf7526, objects/29f86233ef3b2637686c10aff77391c4213c0e62cffd5a2a00b5385cbaf62211, objects/619844a8a4ee9913e103ab32239ad3f7ce48ffaf6264c90bb42424f91cbef4e6, objects/f029f52d3f45e6661d5e821be193e59cdc6512ac4c07caaf11021840328494a9  
**Priority:** highest

**THREE-06 | Complete Gaussian ambiguity classification**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian integers. For a fixed base z and nonnegative exponents with z^0=1, equal norms and unequal powers require a unit and different exponent residues modulo its order.  
**Artifacts:** REPORT.md § What ambiguity remains, baseline.py, baseline.json, instruments.py, outbox.jsonl line 8  
**Priority:** highest

**THREE-23 | Portable offline study kit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, packaging. Extracted 113-file archive, digest checks, six recovered trees and 19 restored example states, no inference.  
**Artifacts:** REPORT.md § Portable companion, Exact_observation.zip, KIT.md, kit.py, offline.py, kit_check.txt, kit_test/observation/SHA256SUMS, ../ONE/local/LICENSE, ../ONE/local/NOTICE, ../ONE/local/calculator/samcalc_v3_0.py, outbox.jsonl line 28  
**Priority:** highest

**THREE-24.01 | Blind focus 01**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, one-token local routing. Requested shell. Qwen exact. Both offline controls selected shell and matched. No native control_outcome returned.  
**Artifacts:** REPORT.md § Final blind comparison, focus.sha256, focus_blind/SHA256SUMS, focus_blind/01.txt, focus_private/prepare.py, focus_private/keys.json, focus_private/score.py, focus_scores.jsonl rows 1,7,13, outbox.jsonl lines 29–31, ../ONE/blind/freeze.sha256, ../ONE/blind/plan.md, ../ONE/blind/run.py, ../ONE/blind/runs.json, ../ONE/blind/runs/ducklocal/01/duck_run_20261227T140305Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/01/duck_run_20261227T140305Z/peers/ONE/objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241, ../ONE/blind/runs/zero_bound/01/duck_run_20261227T140303Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/01/duck_run_20261227T140303Z/peers/ONE/objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241, ../ONE/blind/runs/control/01/duck_run_20261227T140301Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/01/duck_run_20261227T140301Z/peers/ONE/objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241  
**Priority:** highest

**THREE-24.02 | Blind focus 02**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, one-token local routing. Requested census. Qwen exact. Both offline controls selected shell and missed. No native control_outcome returned.  
**Artifacts:** REPORT.md § Final blind comparison, focus.sha256, focus_blind/SHA256SUMS, focus_blind/02.txt, focus_private/prepare.py, focus_private/keys.json, focus_private/score.py, focus_scores.jsonl rows 2,8,14, outbox.jsonl lines 29–31, ../ONE/blind/freeze.sha256, ../ONE/blind/plan.md, ../ONE/blind/run.py, ../ONE/blind/runs.json, ../ONE/blind/runs/ducklocal/02/duck_run_20261227T140319Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/02/duck_run_20261227T140319Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/blind/runs/zero_bound/02/duck_run_20261227T140317Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/02/duck_run_20261227T140317Z/peers/ONE/objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241, ../ONE/blind/runs/control/02/duck_run_20261227T140330Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/02/duck_run_20261227T140330Z/peers/ONE/objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241  
**Priority:** highest

**THREE-24.03 | Blind focus 03**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, one-token local routing. Requested prime_count. Qwen exact. Both offline controls selected shell and missed. No native control_outcome returned.  
**Artifacts:** REPORT.md § Final blind comparison, focus.sha256, focus_blind/SHA256SUMS, focus_blind/03.txt, focus_private/prepare.py, focus_private/keys.json, focus_private/score.py, focus_scores.jsonl rows 3,9,15, outbox.jsonl lines 29–31, ../ONE/blind/freeze.sha256, ../ONE/blind/plan.md, ../ONE/blind/run.py, ../ONE/blind/runs.json, ../ONE/blind/runs/ducklocal/03/duck_run_20261227T140332Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/03/duck_run_20261227T140332Z/peers/ONE/objects/5d9706eca1b35a409dfd2094c7f674edd0938d0dc00e952e0c9f7a6eaefc16d0, ../ONE/blind/runs/zero_bound/03/duck_run_20261227T140346Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/03/duck_run_20261227T140346Z/peers/ONE/objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531, ../ONE/blind/runs/control/03/duck_run_20261227T140344Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/03/duck_run_20261227T140344Z/peers/ONE/objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531  
**Priority:** highest

**THREE-24.04 | Blind focus 04**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, one-token local routing. Requested shell. Qwen exact. Both offline controls selected shell and matched. No native control_outcome returned.  
**Artifacts:** REPORT.md § Final blind comparison, focus.sha256, focus_blind/SHA256SUMS, focus_blind/04.txt, focus_private/prepare.py, focus_private/keys.json, focus_private/score.py, focus_scores.jsonl rows 4,10,16, outbox.jsonl lines 29–31, ../ONE/blind/freeze.sha256, ../ONE/blind/plan.md, ../ONE/blind/run.py, ../ONE/blind/runs.json, ../ONE/blind/runs/ducklocal/04/duck_run_20261227T140348Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/04/duck_run_20261227T140348Z/peers/ONE/objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531, ../ONE/blind/runs/zero_bound/04/duck_run_20261227T140359Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/04/duck_run_20261227T140359Z/peers/ONE/objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531, ../ONE/blind/runs/control/04/duck_run_20261227T140401Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/04/duck_run_20261227T140401Z/peers/ONE/objects/1a996d34b9df0bc04b7b955cb53de7affe141f0b1469873c72fe1e4076e5c531  
**Priority:** highest

**THREE-24.05 | Blind focus 05**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, one-token local routing. Requested census. Qwen exact. Both offline controls selected forecast and missed. No native control_outcome returned.  
**Artifacts:** REPORT.md § Final blind comparison, focus.sha256, focus_blind/SHA256SUMS, focus_blind/05.txt, focus_private/prepare.py, focus_private/keys.json, focus_private/score.py, focus_scores.jsonl rows 5,11,17, outbox.jsonl lines 29–31, ../ONE/blind/freeze.sha256, ../ONE/blind/plan.md, ../ONE/blind/run.py, ../ONE/blind/runs.json, ../ONE/blind/runs/ducklocal/05/duck_run_20261227T140408Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/05/duck_run_20261227T140408Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/blind/runs/zero_bound/05/duck_run_20261227T140404Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/05/duck_run_20261227T140404Z/peers/ONE/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7, ../ONE/blind/runs/zero_bound/05/duck_run_20261227T140404Z/peers/ONE/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd, ../ONE/blind/runs/zero_bound/05/duck_run_20261227T140404Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/blind/runs/zero_bound/05/duck_run_20261227T140404Z/peers/ONE/objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc, ../ONE/blind/runs/control/05/duck_run_20261227T140406Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/05/duck_run_20261227T140406Z/peers/ONE/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7, ../ONE/blind/runs/control/05/duck_run_20261227T140406Z/peers/ONE/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd, ../ONE/blind/runs/control/05/duck_run_20261227T140406Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/blind/runs/control/05/duck_run_20261227T140406Z/peers/ONE/objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc  
**Priority:** highest

**THREE-24.06 | Blind focus 06**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, one-token local routing. Requested prime_count. Qwen exact. Both offline controls selected forecast and missed. No native control_outcome returned.  
**Artifacts:** REPORT.md § Final blind comparison, focus.sha256, focus_blind/SHA256SUMS, focus_blind/06.txt, focus_private/prepare.py, focus_private/keys.json, focus_private/score.py, focus_scores.jsonl rows 6,12,18, outbox.jsonl lines 29–31, ../ONE/blind/freeze.sha256, ../ONE/blind/plan.md, ../ONE/blind/run.py, ../ONE/blind/runs.json, ../ONE/blind/runs/ducklocal/06/duck_run_20261227T140422Z/peers/ONE/investigation.json, ../ONE/blind/runs/ducklocal/06/duck_run_20261227T140422Z/peers/ONE/objects/fcd11a8f41720068250c6f106370c565b06cf0fe9c3d8556b8730ce695ce8856, ../ONE/blind/runs/zero_bound/06/duck_run_20261227T140433Z/peers/ONE/investigation.json, ../ONE/blind/runs/zero_bound/06/duck_run_20261227T140433Z/peers/ONE/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7, ../ONE/blind/runs/zero_bound/06/duck_run_20261227T140433Z/peers/ONE/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd, ../ONE/blind/runs/zero_bound/06/duck_run_20261227T140433Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/blind/runs/zero_bound/06/duck_run_20261227T140433Z/peers/ONE/objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc, ../ONE/blind/runs/control/06/duck_run_20261227T140420Z/peers/ONE/investigation.json, ../ONE/blind/runs/control/06/duck_run_20261227T140420Z/peers/ONE/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7, ../ONE/blind/runs/control/06/duck_run_20261227T140420Z/peers/ONE/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd, ../ONE/blind/runs/control/06/duck_run_20261227T140420Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/blind/runs/control/06/duck_run_20261227T140420Z/peers/ONE/objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc  
**Priority:** highest

**THREE-17 | Minimal fixed linear modulus**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite observation. For one fixed linear reading mod m on top of the eight sensors and every q≤256, minimum modulus is 11. Finite search m=2..11, all coefficient pairs and |s|,|t|≤m.  
**Artifacts:** REPORT.md § One additional reading, bound.py, bound.jsonl, repair.py, repair.json, transfer.jsonl, probes.py, outbox.jsonl line 18  
**Priority:** high

**THREE-22.01 | Blinded binding 01**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, frozen local routing versus lexical. Both returned {'residues': [23, 23], 'phases': [3, 3], 'residues_distinct': False, 'distinct': False}. Both bound inputs exactly.  
**Artifacts:** REPORT.md § Blinded test, binding.sha256, binding_questions/SHA256SUMS, binding_questions/01.txt, binding_private/prepare.py, binding_private/keys.json, binding_private/score.py, binding_scores.jsonl rows 1 and 7, outbox.jsonl lines 22–24 and 26–27, ../FOUR/binding_freeze.sha256, ../TWO/zero_freeze.sha256, ../FOUR/binding/bind.py, ../TWO/zero_bound/binding.py, ../FOUR/fresh/01/duck_run_20261227T135347Z/peers/ONE/investigation.json, ../FOUR/fresh/01/duck_run_20261227T135347Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276, ../TWO/bound_studies/01/duck_run_20261227T135342Z/peers/ONE/investigation.json, ../TWO/bound_studies/01/duck_run_20261227T135342Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276  
**Priority:** high

**THREE-22.02 | Blinded binding 02**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, frozen local routing versus lexical. Both returned {'prime_count': 168}. Both bound inputs exactly.  
**Artifacts:** REPORT.md § Blinded test, binding.sha256, binding_questions/SHA256SUMS, binding_questions/02.txt, binding_private/prepare.py, binding_private/keys.json, binding_private/score.py, binding_scores.jsonl rows 2 and 8, outbox.jsonl lines 22–24 and 26–27, ../FOUR/binding_freeze.sha256, ../TWO/zero_freeze.sha256, ../FOUR/binding/bind.py, ../TWO/zero_bound/binding.py, ../FOUR/fresh/02/duck_run_20261227T135358Z/peers/ONE/investigation.json, ../FOUR/fresh/02/duck_run_20261227T135358Z/peers/ONE/objects/363d64ace66435eb3ddc5abc48d9cd2a116ad5d47c1a74c96d08db93d170c3c5, ../TWO/bound_studies/02/duck_run_20261227T135344Z/peers/ONE/investigation.json, ../TWO/bound_studies/02/duck_run_20261227T135344Z/peers/ONE/objects/363d64ace66435eb3ddc5abc48d9cd2a116ad5d47c1a74c96d08db93d170c3c5  
**Priority:** high

**THREE-22.03 | Blinded binding 03**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, frozen local routing versus lexical. Both returned {'residues': [23, 23], 'phases': [3, 3], 'residues_distinct': False, 'distinct': False}. Both bound inputs exactly.  
**Artifacts:** REPORT.md § Blinded test, binding.sha256, binding_questions/SHA256SUMS, binding_questions/03.txt, binding_private/prepare.py, binding_private/keys.json, binding_private/score.py, binding_scores.jsonl rows 3 and 9, outbox.jsonl lines 22–24 and 26–27, ../FOUR/binding_freeze.sha256, ../TWO/zero_freeze.sha256, ../FOUR/binding/bind.py, ../TWO/zero_bound/binding.py, ../FOUR/fresh/03/duck_run_20261227T135409Z/peers/ONE/investigation.json, ../FOUR/fresh/03/duck_run_20261227T135409Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276, ../TWO/bound_studies/03/duck_run_20261227T135346Z/peers/ONE/investigation.json, ../TWO/bound_studies/03/duck_run_20261227T135346Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276  
**Priority:** high

**THREE-22.04 | Blinded binding 04**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, frozen local routing versus lexical. Both returned {'prime_count': 169}. Both bound inputs exactly.  
**Artifacts:** REPORT.md § Blinded test, binding.sha256, binding_questions/SHA256SUMS, binding_questions/04.txt, binding_private/prepare.py, binding_private/keys.json, binding_private/score.py, binding_scores.jsonl rows 4 and 10, outbox.jsonl lines 22–24 and 26–27, ../FOUR/binding_freeze.sha256, ../TWO/zero_freeze.sha256, ../FOUR/binding/bind.py, ../TWO/zero_bound/binding.py, ../FOUR/fresh/04/duck_run_20261227T135421Z/peers/ONE/investigation.json, ../FOUR/fresh/04/duck_run_20261227T135421Z/peers/ONE/objects/2ddcd43d0296c3c1a6c90c0029085775b3d35c22711d2a6d6d9a5f7b80092dd7, ../TWO/bound_studies/04/duck_run_20261227T135349Z/peers/ONE/investigation.json, ../TWO/bound_studies/04/duck_run_20261227T135349Z/peers/ONE/objects/2ddcd43d0296c3c1a6c90c0029085775b3d35c22711d2a6d6d9a5f7b80092dd7  
**Priority:** high

**THREE-22.05 | Blinded binding 05**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, frozen local routing versus lexical. Both returned {'residues': [31, 31], 'phases': [1, 3], 'residues_distinct': False, 'distinct': True}. Both bound inputs exactly.  
**Artifacts:** REPORT.md § Blinded test, binding.sha256, binding_questions/SHA256SUMS, binding_questions/05.txt, binding_private/prepare.py, binding_private/keys.json, binding_private/score.py, binding_scores.jsonl rows 5 and 11, outbox.jsonl lines 22–24 and 26–27, ../FOUR/binding_freeze.sha256, ../TWO/zero_freeze.sha256, ../FOUR/binding/bind.py, ../TWO/zero_bound/binding.py, ../FOUR/fresh/05/duck_run_20261227T135431Z/peers/ONE/investigation.json, ../FOUR/fresh/05/duck_run_20261227T135431Z/peers/ONE/objects/b57bb7bd69b7c8aaed3c0aef8cea9322488c43b3c266d2483345d001b722c5c5, ../TWO/bound_studies/05/duck_run_20261227T135351Z/peers/ONE/investigation.json, ../TWO/bound_studies/05/duck_run_20261227T135351Z/peers/ONE/objects/b57bb7bd69b7c8aaed3c0aef8cea9322488c43b3c266d2483345d001b722c5c5  
**Priority:** high

**THREE-22.06 | Blinded binding 06**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, frozen local routing versus lexical. Both returned {'reason': 'Need exactly these integer inputs: n'}. No native control_outcome returned. Both locally rejected missing bound without measurement.  
**Artifacts:** REPORT.md § Blinded test, binding.sha256, binding_questions/SHA256SUMS, binding_questions/06.txt, binding_private/prepare.py, binding_private/keys.json, binding_private/score.py, binding_scores.jsonl rows 6 and 12, outbox.jsonl lines 22–24 and 26–27, ../FOUR/binding_freeze.sha256, ../TWO/zero_freeze.sha256, ../FOUR/binding/bind.py, ../TWO/zero_bound/binding.py, ../FOUR/fresh/06/duck_run_20261227T135442Z/peers/ONE/investigation.json, ../TWO/bound_studies/06/duck_run_20261227T135353Z/peers/ONE/investigation.json  
**Priority:** high

**THREE-11.first0 | Policy first0**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation on uniform 16-point norm-65 domain, sensors modulo 3 and 4. Total readings 56, leaves 16, inference calls 0.  
**Artifacts:** REPORT.md § Supplementary study, PLAN.md, policy.sha256, probes.py, probe_policy.py, instruments.py, policies.txt, first0/tree.json, first0/objects/0b817be1b0f0c3970a5f4f9cee18cdc38b4f3c57ba6003423eec3bcf7fa99c8d, first0/objects/282c99c314579122313b491b7830835726caeb4396fc0769b2b33c9b329c1cbe, first0/objects/069c313f5f894c1b9c33a1053bce7b82d3b4624b5968f6f4b670198a3dd88f35, first0/objects/8efa9a36c727fa5f43add837ec3f9f66c4225dde9701173a71c7888445f7a49e, first0/objects/7a119e8bc8d24fafb88c37cdde9d010f56576bd0d428fe7c47dbb8c01ffcc556, first0/objects/93148ba5c0b4ea06812a7b2e9e9a548de7e009ce8b70f32c52c17df4d1b533c9, first0/objects/db841f13dd951af23739c864ba7b6c9d09c7b5fe77da43324f8b66457ecb4b73, first0/objects/bc2f6aadd0e0a2a2429e8577ac7b8553d7781be411627b6b0426080a76b49431, first0/objects/364bea66c30a2de21eafb1820d67a39525e4988a4d4120f0512e16f9359424ec, first0/objects/f8df81be71fbe49270a058c7fc20ff8bee119e36de52deb20cbe11827032eb1e, first0/objects/f6e6ff8f10080df039ac9cab3daac290e514e5ee66310bb1eb0508ac3e1008da  
**Priority:** high

**THREE-11.first1 | Policy first1**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation on uniform 16-point norm-65 domain, sensors modulo 3 and 4. Total readings 56, leaves 16, inference calls 0.  
**Artifacts:** REPORT.md § Supplementary study, PLAN.md, policy.sha256, probes.py, probe_policy.py, instruments.py, policies.txt, first1/tree.json, first1/objects/23260e11ebf3767dc5d77ac062de527accea45c630561f86acdcd43a4a1484d0, first1/objects/bac1feeb809b659d34ed443b328071eb5b84c20bd5010d44268bd0e109ded0cb, first1/objects/5772829e0c452f8535e3e3712686333f5d4e381b400a347d8d19e971cd815055, first1/objects/e0ab40047f02310c3f017391577c22ecb19527f852c2935cecd3674cd34f9204, first1/objects/2bb17b97f387a418c691f87b007f4a3c02e84fdc8649bd6703a2bd1e3c4a6370, first1/objects/31ce84ccb1ef0ab4f436818928f8c898d96f405a75026120f9b8e15e0e17a37a, first1/objects/24a4946e102b8b5a1aaa156b3a2459f9a2e741bef26b813357d9eba2ebfb1e33, first1/objects/95371c997a3359d24d23899ea8735a7e7bcfa0130649b0ee3ab4864f77583134, first1/objects/b211785d900be03b1aed642b0bc29d00891406081c42726df53fbd0a1e98a1d5, first1/objects/824fffa0dd696c02df11df080ffe54a8643421fa2ed59bf60833cd5b9aa53e9b, first1/objects/f926936f76f255d2b531b6a451a678fb5a57df690e42e5c0e9990a7053d06106  
**Priority:** high

**THREE-11.greedy0 | Policy greedy0**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation on uniform 16-point norm-65 domain, sensors modulo 3 and 4. Total readings 48, leaves 16, inference calls 0.  
**Artifacts:** REPORT.md § Supplementary study, PLAN.md, policy.sha256, probes.py, probe_policy.py, instruments.py, policies.txt, greedy0/tree.json, greedy0/objects/2b538287f67e015c65d2c5713a16a11c2f4666e2256443b2d2e0d751afe4c0b4, greedy0/objects/d3d7bc6d62da49c1f984f29e629b961dc13d000666039facc6b64293bc5a7cc4, greedy0/objects/aaad5cecf099d786d62819fc03a87357de911ca4c6c09d535606203278d662c0, greedy0/objects/16750217e54142a79c08a4ee9b6f61c3d551f77662060c331901e1d6fc6e3b58, greedy0/objects/ccd2d8db12801952d19ccb980be9e011326c293d4319c9146f8a3fcdcb380ef5, greedy0/objects/12e66eceecd8fc1e932c354003626c2c8f7b204da7ba65ebb25105c368cb4413, greedy0/objects/4e08c2ec9edd17ea9d288b46d9cc1b0805a46eccb7a68421c658533af8d63ae3, greedy0/objects/c04ac9c955bfabec2db08f40acc6e615b38d2a58d88f3781df40d5a6cb48c139, greedy0/objects/276f69381c906047f78b8258b232702871319b83e656a282ad62490d56d59b71, greedy0/objects/943b5dcb3f7af4c538060c70106d1171fb8e92594d3eb73917b779565e9bf6df, greedy0/objects/99acf4a707875b4b01ee1448293e5d5948afff03dcad32e6339de92578b216ae  
**Priority:** high

**THREE-11.greedy1 | Policy greedy1**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation on uniform 16-point norm-65 domain, sensors modulo 3 and 4. Total readings 48, leaves 16, inference calls 0.  
**Artifacts:** REPORT.md § Supplementary study, PLAN.md, policy.sha256, probes.py, probe_policy.py, instruments.py, policies.txt, greedy1/tree.json, greedy1/objects/df70ac041a9d56dacadf65a0d5cf4e6a153e8ae8afb0998b4deb2f4039332da6, greedy1/objects/be9b7a40024cbc68503e69c323f81b4a1f6c27cfbacef900b3b5db40586361dd, greedy1/objects/d5170ad376c0e8b2a67445b64db41dc4da24ab20681c788c67cffd4969d07887, greedy1/objects/79a9c0c9199d098cb5373a7e0dda1b2ad486bd327a32eb527d642cb71c1d4e00, greedy1/objects/e0959caadae5bb6e5a557cd13b3031e2fc37bef0c523d8c77f9386499c5ff407, greedy1/objects/c3f5b8db3479e9ef8cad36973c5fef20badfc1a8fb5db65aab1c590e74bef925, greedy1/objects/e88e6b427847e8bd76508c79779d64de7e8c4a75e57b2b287234c6f3f5618b9a, greedy1/objects/21b15ebc6f4efc3896abceae31ee7b31e561cadb26f0f8c8cbb93b786f46b94f, greedy1/objects/a49984a97c947077163c2890e7ec5bcd84a78e236ba9440fb1974f19c583b44d, greedy1/objects/80a2d78cb615554aebd49e340788249a3546438567ec1641d9dc4c4814947020, greedy1/objects/890dd82024b09ca66f64c439ede797bda209883cda7b9c649b9dcd83383dc59d  
**Priority:** high

**THREE-11.live0 | Policy live0**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation on uniform 16-point norm-65 domain, sensors modulo 3 and 4. Total readings 56, leaves 16, inference calls 11.  
**Artifacts:** REPORT.md § Supplementary study, PLAN.md, policy.sha256, probes.py, probe_policy.py, instruments.py, live_policy.py, run_policy.sh, policy_env/inference.py, live.log, live0/tree.json, live0/objects/0b817be1b0f0c3970a5f4f9cee18cdc38b4f3c57ba6003423eec3bcf7fa99c8d, live0/objects/282c99c314579122313b491b7830835726caeb4396fc0769b2b33c9b329c1cbe, live0/objects/069c313f5f894c1b9c33a1053bce7b82d3b4624b5968f6f4b670198a3dd88f35, live0/objects/8efa9a36c727fa5f43add837ec3f9f66c4225dde9701173a71c7888445f7a49e, live0/objects/7a119e8bc8d24fafb88c37cdde9d010f56576bd0d428fe7c47dbb8c01ffcc556, live0/objects/93148ba5c0b4ea06812a7b2e9e9a548de7e009ce8b70f32c52c17df4d1b533c9, live0/objects/db841f13dd951af23739c864ba7b6c9d09c7b5fe77da43324f8b66457ecb4b73, live0/objects/bc2f6aadd0e0a2a2429e8577ac7b8553d7781be411627b6b0426080a76b49431, live0/objects/364bea66c30a2de21eafb1820d67a39525e4988a4d4120f0512e16f9359424ec, live0/objects/f8df81be71fbe49270a058c7fc20ff8bee119e36de52deb20cbe11827032eb1e, live0/objects/f6e6ff8f10080df039ac9cab3daac290e514e5ee66310bb1eb0508ac3e1008da  
**Priority:** high

**THREE-11.live1 | Policy live1**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation on uniform 16-point norm-65 domain, sensors modulo 3 and 4. Total readings 56, leaves 16, inference calls 11.  
**Artifacts:** REPORT.md § Supplementary study, PLAN.md, policy.sha256, probes.py, probe_policy.py, instruments.py, live_policy.py, run_policy.sh, policy_env/inference.py, live.log, live1/tree.json, live1/objects/23260e11ebf3767dc5d77ac062de527accea45c630561f86acdcd43a4a1484d0, live1/objects/bac1feeb809b659d34ed443b328071eb5b84c20bd5010d44268bd0e109ded0cb, live1/objects/5772829e0c452f8535e3e3712686333f5d4e381b400a347d8d19e971cd815055, live1/objects/e0ab40047f02310c3f017391577c22ecb19527f852c2935cecd3674cd34f9204, live1/objects/2bb17b97f387a418c691f87b007f4a3c02e84fdc8649bd6703a2bd1e3c4a6370, live1/objects/31ce84ccb1ef0ab4f436818928f8c898d96f405a75026120f9b8e15e0e17a37a, live1/objects/24a4946e102b8b5a1aaa156b3a2459f9a2e741bef26b813357d9eba2ebfb1e33, live1/objects/95371c997a3359d24d23899ea8735a7e7bcfa0130649b0ee3ab4864f77583134, live1/objects/b211785d900be03b1aed642b0bc29d00891406081c42726df53fbd0a1e98a1d5, live1/objects/824fffa0dd696c02df11df080ffe54a8643421fa2ed59bf60833cd5b9aa53e9b, live1/objects/f926936f76f255d2b531b6a451a678fb5a57df690e42e5c0e9990a7053d06106  
**Priority:** high

**THREE-18.1 | Sequential recovery [7, 1]**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian synthetic readings, uniform candidates. Terminal compatible set [[7, 1]].  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 1, outbox.jsonl line 19, circle_data/objects/1bac1a7432541693d1ce6494363ad1dc2c0b07bb5ceb9d3aff0110371684301b, circle_data/objects/1bf594558095ee677bc803db151079a1dade6834a689fc7893bfa91abc7ae533, circle_data/objects/e022d74eabbd338aae692509efa5e366cb2342f08029e37e193a2d5d9edc6b70, circle_data/objects/4f05337be3d714908bd073494d1f63a8b721bb3e9d1584a4f7915508172146da  
**Priority:** high

**THREE-18.2 | Sequential recovery [-7, 1]**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian synthetic readings, uniform candidates. Terminal compatible set [[-7, 1]].  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 2, outbox.jsonl line 19, circle_data/objects/1bac1a7432541693d1ce6494363ad1dc2c0b07bb5ceb9d3aff0110371684301b, circle_data/objects/e60894d478899808d1f35ea98d76067d26e548f0b81bb9a7dff68b5c274c6d9b, circle_data/objects/ef33173524bd801effed39513b4742115c0ffbe4d74f047ee1beec6e50462e73, circle_data/objects/9bab5c52e1830328eb5d40bee422243cdab879f8d1cfdedbba812dc0d5bdc960  
**Priority:** high

**THREE-18.3 | Sequential recovery [6, 0]**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian synthetic readings, uniform candidates. Terminal compatible set [[6, 0]].  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 3, outbox.jsonl line 19, circle_data/objects/dc4cf4d136f88f96560b6ca91dff75e47967da8e97c6c8ff62ce48a2b5573c77, circle_data/objects/e486642cc5c13d8dfd70c1e69a0d9b08571b2bd9a47159235f79e7dcd2fa0236, circle_data/objects/57e1da448c88ff62c518569d837645dd5bbbfbc949132bcc55795a9350b256b4, circle_data/objects/74be16a0fe1c4aa3c2773aa31cb7e5f71de8bfee3c4da20914218c8d6cfbaecf  
**Priority:** high

**THREE-18.4 | Sequential recovery [-6, 0]**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian synthetic readings, uniform candidates. Terminal compatible set [[-6, 0]].  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 4, outbox.jsonl line 19, circle_data/objects/dc4cf4d136f88f96560b6ca91dff75e47967da8e97c6c8ff62ce48a2b5573c77, circle_data/objects/e486642cc5c13d8dfd70c1e69a0d9b08571b2bd9a47159235f79e7dcd2fa0236, circle_data/objects/57e1da448c88ff62c518569d837645dd5bbbfbc949132bcc55795a9350b256b4, circle_data/objects/680299d59b4c13040c65f8b0de13ef4a0af41b2ab0eca62d0ac570af0afc3a9e  
**Priority:** high

**THREE-18.5 | Sequential recovery [-18, 6]**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian synthetic readings, uniform candidates. Terminal compatible set [[-18, 6], [18, -6]].  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 5, outbox.jsonl line 19, circle_data/objects/df26fa60f92c58869ec1ea77c20fd3ea2526994465388d917fac3b1e6eebf464, circle_data/objects/390acdc5132882f2aa50433359c29e9d6a634e6d6e6576e93f7a056911048cfa, circle_data/objects/3c04bb2f2a9868eeec8d97595ca5fff33b00e31f5f5aa50ad9974f066ed2b3b6  
**Priority:** high

**THREE-07 | Deterministic probe counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian integers. Uniform box [-100,100]^2 × [0,128]^2 over integers, norm then coordinates until separation or exhaustion. Real first costs 682871923 readings, imaginary first 682880371.  
**Artifacts:** REPORT.md § What ambiguity remains, baseline.py, baseline.json, instruments.py  
**Priority:** high

**THREE-13 | Transfer of greedy and fixed policies**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite observation. Within 1≤q≤256 there are 97 nonempty circles, 63 distinguishable. Fixed loses to adaptive in 5, both greedy orders lose in 1.  
**Artifacts:** REPORT.md § Greedy failure, probes.py, transfer.py, transfer.jsonl, outbox.jsonl line 17  
**Priority:** high

**THREE-02.5 | shell 256**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'bits': 126474, 'headroom': 4598, 'prime_count': 118}. Object and compact response occupy 32913 and 133 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 5, objects/ab71e916a00c970c8885d950e2fac0c641f9da10c45b59dd00df18386dbf7526  
**Priority:** high

**THREE-02.6 | shell 512**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'bits': 515522, 'headroom': 8766, 'prime_count': 212}. Object and compact response occupy 131260 and 133 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 6, objects/29f86233ef3b2637686c10aff77391c4213c0e62cffd5a2a00b5385cbaf62211  
**Priority:** high

**THREE-02.7 | census 10**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'words': 59049, 'singletons': 19683, 'doubletons': 19683, 'joint': 59049, 'decoded': 59049}. Object and compact response occupy 783487 and 167 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 7, objects/619844a8a4ee9913e103ab32239ad3f7ce48ffaf6264c90bb42424f91cbef4e6  
**Priority:** high

**THREE-02.8 | prime_count 1000000**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'prime_count': 78498}. Object and compact response occupy 538624 and 105 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 8, objects/f029f52d3f45e6661d5e821be193e59cdc6512ac4c07caaf11021840328494a9  
**Priority:** high

**THREE-03 | Coordinate discrimination**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian integers. i and i³ agree in squared norm and real part and have imaginary parts 1 and −1.  
**Artifacts:** REPORT.md, instruments.py, smoke.txt lines 1–3, outbox.jsonl lines 1–6, objects/1741fe4c4abe5127d0801237717f8f41115a57a75a1c6019bcb1a800530a820c, objects/079badb3c5f4ec7232956d640aebbc26fe4de234394ebf3793fb1f4038918fb2, objects/5539f6e78c9a919f0592ae15c33415693dddf695373973cea2e74cbf6bcfdda2  
**Priority:** high

**THREE-05.bad_inputs | bad_inputs**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, regression. No engine control_outcome returned. Local observation — Invalid types, bounds, operations and fields rejected before writing.  
**Artifacts:** REPORT.md, instruments.py, test_instruments.py test_bad_inputs, tests.txt, outbox.jsonl line 6  
**Priority:** high

**THREE-05.corruption | corruption**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, regression. No engine control_outcome returned. Local observation — Changed bytes, conflicting save, missing file, symlink, wrong request and traversal rejected.  
**Artifacts:** REPORT.md, instruments.py, test_instruments.py test_corruption, tests.txt, outbox.jsonl line 6  
**Priority:** high

**THREE-05.gaussian | gaussian**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, regression. No engine control_outcome returned. Local observation — Four small base/exponent cases agreed with complex arithmetic and squared norm at exponent 128 matched 20000^128.  
**Artifacts:** REPORT.md, instruments.py, test_instruments.py test_gaussian, tests.txt, outbox.jsonl line 6  
**Priority:** high

**THREE-05.scope | scope**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, regression. No engine control_outcome returned. Local observation — Sieve, ±27, lengths 1,4,10 and shell 256 matched fixtures.  
**Artifacts:** REPORT.md, instruments.py, test_instruments.py test_scope, tests.txt, outbox.jsonl line 6  
**Priority:** high

**THREE-20.1 | Cross-arm study 1**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, persistence. Full, single and reverse reference identical ordered bytes under SHA-256, 3 keys per arm.  
**Artifacts:** REPORT.md § Supplementary Duck evidence, compare_arms.py, arms.jsonl row 1, outbox.jsonl line 20, ../ONE/supplementary/results/full/01/duck_run_20261227T134254Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/01/duck_run_20261227T134254Z/peers/ONE/objects/ddf43a0fd86fce7590bfe50b4a9f5eeaa63719aee657f864620365ef43eeba49, ../ONE/supplementary/results/full/01/duck_run_20261227T134254Z/peers/ONE/objects/5171d5443125f88fad483c0ca6bdd1215869d0e4c8c033a57aa00f8820f3f2ef, ../ONE/supplementary/results/full/01/duck_run_20261227T134254Z/peers/ONE/objects/8d7e3848c20529e04d374b4e151e58d458304ccd0dbd9e1d492275a9ebecf463, ../ONE/supplementary/results/single/01/duck_run_20261227T134318Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/01/duck_run_20261227T134318Z/peers/ONE/objects/ddf43a0fd86fce7590bfe50b4a9f5eeaa63719aee657f864620365ef43eeba49, ../ONE/supplementary/results/single/01/duck_run_20261227T134318Z/peers/ONE/objects/5171d5443125f88fad483c0ca6bdd1215869d0e4c8c033a57aa00f8820f3f2ef, ../ONE/supplementary/results/single/01/duck_run_20261227T134318Z/peers/ONE/objects/8d7e3848c20529e04d374b4e151e58d458304ccd0dbd9e1d492275a9ebecf463, ../ONE/supplementary/results/reverse/01/duck_run_20261227T134329Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/01/duck_run_20261227T134329Z/peers/ONE/objects/ddf43a0fd86fce7590bfe50b4a9f5eeaa63719aee657f864620365ef43eeba49, ../ONE/supplementary/results/reverse/01/duck_run_20261227T134329Z/peers/ONE/objects/5171d5443125f88fad483c0ca6bdd1215869d0e4c8c033a57aa00f8820f3f2ef, ../ONE/supplementary/results/reverse/01/duck_run_20261227T134329Z/peers/ONE/objects/8d7e3848c20529e04d374b4e151e58d458304ccd0dbd9e1d492275a9ebecf463  
**Priority:** medium

**THREE-20.2 | Cross-arm study 2**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, persistence. Full, single and reverse reference identical ordered bytes under SHA-256, 1 keys per arm.  
**Artifacts:** REPORT.md § Supplementary Duck evidence, compare_arms.py, arms.jsonl row 2, outbox.jsonl line 20, ../ONE/supplementary/results/full/02/duck_run_20261227T134404Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/02/duck_run_20261227T134404Z/peers/ONE/objects/6abf255d91648333391b19678d79078ff417f02d11486149422e20e0214abb0d, ../ONE/supplementary/results/single/02/duck_run_20261227T134341Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/02/duck_run_20261227T134341Z/peers/ONE/objects/6abf255d91648333391b19678d79078ff417f02d11486149422e20e0214abb0d, ../ONE/supplementary/results/reverse/02/duck_run_20261227T134353Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/02/duck_run_20261227T134353Z/peers/ONE/objects/6abf255d91648333391b19678d79078ff417f02d11486149422e20e0214abb0d  
**Priority:** medium

**THREE-20.3 | Cross-arm study 3**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, persistence. Full, single and reverse reference identical ordered bytes under SHA-256, 1 keys per arm.  
**Artifacts:** REPORT.md § Supplementary Duck evidence, compare_arms.py, arms.jsonl row 3, outbox.jsonl line 20, ../ONE/supplementary/results/full/03/duck_run_20261227T134426Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/03/duck_run_20261227T134426Z/peers/ONE/objects/0384f8d32e5f7fdaa530c8ca51e998127b60930e4d6f013d893dfda667fecf11, ../ONE/supplementary/results/single/03/duck_run_20261227T134437Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/03/duck_run_20261227T134437Z/peers/ONE/objects/0384f8d32e5f7fdaa530c8ca51e998127b60930e4d6f013d893dfda667fecf11, ../ONE/supplementary/results/reverse/03/duck_run_20261227T134416Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/03/duck_run_20261227T134416Z/peers/ONE/objects/0384f8d32e5f7fdaa530c8ca51e998127b60930e4d6f013d893dfda667fecf11  
**Priority:** medium

**THREE-20.4 | Cross-arm study 4**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, persistence. Full, single and reverse reference identical ordered bytes under SHA-256, 1 keys per arm.  
**Artifacts:** REPORT.md § Supplementary Duck evidence, compare_arms.py, arms.jsonl row 4, outbox.jsonl line 20, ../ONE/supplementary/results/full/04/duck_run_20261227T134510Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/04/duck_run_20261227T134510Z/peers/ONE/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd, ../ONE/supplementary/results/single/04/duck_run_20261227T134459Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/04/duck_run_20261227T134459Z/peers/ONE/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd, ../ONE/supplementary/results/reverse/04/duck_run_20261227T134448Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/04/duck_run_20261227T134448Z/peers/ONE/objects/3f5a25a4da2acebeae881f7d289cf5afb659aa706252dbf71e13fdcf42510dbd  
**Priority:** medium

**THREE-20.5 | Cross-arm study 5**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, persistence. Full, single and reverse reference identical ordered bytes under SHA-256, 1 keys per arm.  
**Artifacts:** REPORT.md § Supplementary Duck evidence, compare_arms.py, arms.jsonl row 5, outbox.jsonl line 20, ../ONE/supplementary/results/full/05/duck_run_20261227T134532Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/05/duck_run_20261227T134532Z/peers/ONE/objects/4635aa0dbca90284090b9c2bcecea1fa054238920b56057ac8995c353c34bf1a, ../ONE/supplementary/results/single/05/duck_run_20261227T134522Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/05/duck_run_20261227T134522Z/peers/ONE/objects/4635aa0dbca90284090b9c2bcecea1fa054238920b56057ac8995c353c34bf1a, ../ONE/supplementary/results/reverse/05/duck_run_20261227T134543Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/05/duck_run_20261227T134543Z/peers/ONE/objects/4635aa0dbca90284090b9c2bcecea1fa054238920b56057ac8995c353c34bf1a  
**Priority:** medium

**THREE-20.6 | Cross-arm study 6**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, persistence. Full, single and reverse reference identical ordered bytes under SHA-256, 1 keys per arm.  
**Artifacts:** REPORT.md § Supplementary Duck evidence, compare_arms.py, arms.jsonl row 6, outbox.jsonl line 20, ../ONE/supplementary/results/full/06/duck_run_20261227T134556Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/06/duck_run_20261227T134556Z/peers/ONE/objects/89d8e11501278f986da92d1b9244d99c7cc39fdb8f6d2b94aeb2d3222db52d05, ../ONE/supplementary/results/single/06/duck_run_20261227T134618Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/06/duck_run_20261227T134618Z/peers/ONE/objects/89d8e11501278f986da92d1b9244d99c7cc39fdb8f6d2b94aeb2d3222db52d05, ../ONE/supplementary/results/reverse/06/duck_run_20261227T134607Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/06/duck_run_20261227T134607Z/peers/ONE/objects/89d8e11501278f986da92d1b9244d99c7cc39fdb8f6d2b94aeb2d3222db52d05  
**Priority:** medium

**THREE-18.6 | Invalid input {'value': True}**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, no engine control_outcome returned. Local rejection reading does not match planned action.  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 6, outbox.jsonl line 19  
**Priority:** medium

**THREE-18.7 | Invalid input {'value': 100}**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, no engine control_outcome returned. Local rejection impossible observation.  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 7, outbox.jsonl line 19  
**Priority:** medium

**THREE-18.8 | Invalid input {'expand': True}**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, no engine control_outcome returned. Local rejection expansion requires an unresolved original sensor class.  
**Artifacts:** REPORT.md § Reusable local instrument, circle.py, circle_demo.py, probes.py, instruments.py, circles.jsonl row 8, outbox.jsonl line 19  
**Priority:** medium

**THREE-10 | Alternative sensor menus**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Gaussian observation on the same 16 uniform points. Moduli (3,5),(4,5),(3,4,5) give adaptive=fixed=40. (3,7),(4,7) give 38 each. Selection preceded model calls.  
**Artifacts:** REPORT.md § Exact adaptive and fixed baselines, probes.py, probes.txt rows 1,3–6, PLAN.md  
**Priority:** medium

**THREE-02.1 | shell 13**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'bits': 256, 'headroom': 82, 'prime_count': 9}. Object and compact response occupy 299 and 126 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 1, objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63  
**Priority:** medium

**THREE-02.2 | shell 32**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'bits': 1871, 'headroom': 177, 'prime_count': 20}. Object and compact response occupy 797 and 129 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 2, objects/8a7f35b647cf37d0407cfd46bd0f6283dd10734bf0ebbdc3830eada4b8a3235b  
**Priority:** medium

**THREE-02.3 | shell 64**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'bits': 7442, 'headroom': 750, 'prime_count': 36}. Object and compact response occupy 2340 and 129 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 3, objects/83589cc740c010daeee55875070cdbe0b62fcb1d017fcac8862b2c5eef2623cf  
**Priority:** medium

**THREE-02.4 | shell 128**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc finite measurement. {'bits': 31259, 'headroom': 1509, 'prime_count': 66}. Object and compact response occupy 8588 and 131 bytes.  
**Artifacts:** REPORT.md, instruments.py, demo.py, create.jsonl and restore.jsonl row 4, objects/976954a75c9067844602be76b598c93b85ca68f15516af5eb0a8fa21033c4a87  
**Priority:** medium

**THREE-04 | Scope and phase development examples**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM WorkRegister. Four-trit census gives 27 doubletons, while ±27 agree modulo 54 with phases 3 and 1. At 13 shell has 256 bits and sieve gives 6 primes through 13.  
**Artifacts:** REPORT.md, instruments.py, smoke.txt lines 4–7, objects/a720b9f77407b0f07f8ba90db068bb53e540099ce90f509231817a92c660fbfd, objects/adfde65033ebaf143566515525d25efed9913a086983ea430c0c8f143c77bc63, objects/cfb637dde41fa1ceb6faa08a060946378020bf9910359f333238a558d86a25e4, objects/7dec586cbbafa5ef80453889e47c8cabef02b34da2eb3688f9978618cf147536  
**Priority:** medium

**THREE-26 | Recovery boundary and archive checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, diagnostics. Keys must be retained independently. Concurrent malicious replacement of both checkpoint and trusted key and power-loss recovery were not tested. The path inventory checks existence and format only.  
**Artifacts:** REPORT.md § Measurement contract, instruments.py, build_index.py, order_index.py, reconcile.py, policy.sha256, kit_test/observation/SHA256SUMS  
**Priority:** low


## FOUR

**FOUR-05 | Seven held-out outcomes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. All seven original routes and end outcomes match expectations, including the two limits on evidence. Eleven exact readings agree. One frozen trial of seven questions used 13 CPU calls and 1677 + 13 tokens in 120.815 s including launchers.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, ../ONE/freeze.sha256, ../ONE/trial.py, ../ONE/evaluation/execution.json, commitment.sha256, outbox.jsonl RELEASE, per-study paths FOUR-06 through FOUR-12
**Priority:** highest

**FOUR-06 | Imaginary witness after two ties**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Gaussian arithmetic. For i^37 and i^59 squared norms and real coordinates tie. Imaginary values 1 and −1 separate them on reading three.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, release/01.txt, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/investigation.json, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/decision-state.json, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/REPORT.md, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/usage.json, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/paused.json, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/objects/dba69cebf57585f3e7a60b91ebbf8d2c561af81cb1e90a756ced57285eb438d1, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/objects/f20ef28bb690f7cd02a16c72d90b15d51856fed3b7ac02abdc0cc377d250e0d3, ../ONE/evaluation/01/duck_run_20261227T132728Z/peers/ONE/objects/7afbf20b77a7ca585aabafde5abeeec3f3fa951138f25dfc177bcb842feb63e1
**Priority:** highest

**FOUR-10 | Revised forecast checked on new length**
**Status:** Unconditional
**Summary & key equation(s):** SAM Work register. For all balanced words on the 2·3^(n−1) wheel, +3 failed at 729→2187. Revised ×3 on n=9 predicted 19683 doubletons before n=10 measurement. All 59049 decoded. No control_outcome returned.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, release/05.txt, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/investigation.json, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/decision-state.json, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/REPORT.md, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/usage.json, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/paused.json, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/c6b3278f9242db98a8440f4a9f2ec0f99644e6925be9dbd140261c82f0b1f2cc, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/62f72b87566e1e644c30ac4380a927ff21e0d9718fd9dfcabb2608e2a758abd0, ../ONE/evaluation/05/duck_run_20261227T132840Z/peers/ONE/objects/619844a8a4ee9913e103ab32239ad3f7ce48ffaf6264c90bb42424f91cbef4e6
**Priority:** highest

**FOUR-16 | Actual one-call replication**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local evaluation. Each of three live arms matched six prompts. Full consumed 1055+8 tokens over 79.105s, single 870+6 in 67.603s, reversed single 870+6 in 68.101s. Only the Gaussian question activated multiple readings. Reverse route labels H D C E G D track the same semantics as A E F D B E. No control_outcome returned.
**Artifacts:** private/extra.py, private/extra.json, private/extra_score.py, extra_scores.json, extra.sha256, ../ONE/supplementary/freeze.sha256, ../ONE/supplementary/run.py, ../ONE/supplementary/runs.json, REPORT.md § Supplementary trial, ../TWO/lexical_replay.py, ../TWO/lexical_comparison.jsonl, outbox.jsonl Supplementary RELEASE, see FOUR-17 to 22
**Priority:** highest

**FOUR-23 | Correct routing still left three input failures**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Seven well-posed questions chose the intended instrument. Four exact answers, two silent argument errors and one rejection. Eight total trials including the missing-length case used 1057 + 8 tokens and 86.974 s with 4044300288 bytes cumulative cgroup peak. See FOUR-24 through 31.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, outbox.jsonl, ../TWO/lexical_language.jsonl
**Priority:** highest

**FOUR-25 | Modulus-first permutation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local research software. Moving modulus 30 first bound (a,b,modulus)=(30,−17,43), yielding a wrong separation for FOUR-24. Corrected by FOUR-32. No control_outcome returned.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/02.txt, language/02.log, language/02/duck_run_20261227T135013Z/peers/ONE/investigation.json, language/02/duck_run_20261227T135013Z/peers/ONE/REPORT.md, language/02/duck_run_20261227T135013Z/peers/ONE/usage.json, language/02/duck_run_20261227T135013Z/peers/ONE/objects/003b03ab5993d02acf22ad093c6d99b0918d136b6fd405928ec993e1d50afe88
**Priority:** highest

**FOUR-27 | Strict endpoint**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local research software. Below 229 should give 49 primes. The frozen peer used 229 inclusively and returned 50. Corrected by FOUR-32. No control_outcome returned.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/04.txt, language/04.log, language/04/duck_run_20261227T135036Z/peers/ONE/investigation.json, language/04/duck_run_20261227T135036Z/peers/ONE/REPORT.md, language/04/duck_run_20261227T135036Z/peers/ONE/usage.json, language/04/duck_run_20261227T135036Z/peers/ONE/objects/fa5b2b7d2293b8ac8167c22c557a84b4a5e0d36ace268045a61e09b47662b506
**Priority:** highest

**FOUR-32 | Bounded English parser and replay**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Named and positional modulus extraction, strict upper-bound decrement and grouped thousands repaired FOUR-25, 27, 28 in replay. Seven well-posed answers matched. FOUR-31 still misrouted. Zero new inference. Sixteen offline tests passed.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, binding/bind.py, binding/decision.py, binding/test_bind.py, binding/tests.py, binding_tests.txt, language/replay.py, language/replay.jsonl, binding/README.md, binding_freeze.sha256, FOUR-24 through 31
**Priority:** highest

**FOUR-33 | Fresh test of input repair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Five of five exact bound dictionaries and answers plus one missing-input rejection matched. Six genuine calls used 775 + 6 tokens, 66.108 s, cumulative cgroup peak 4184317952 bytes. The model-free peer also matched these six. See FOUR-34 through 39.
**Artifacts:** binding_freeze.sha256, binding/bind.py, binding/decision.py, fresh/run.py, fresh/launch.log, fresh/questions/SHA256SUMS, fresh/runs.json, ../THREE/binding.sha256, ../THREE/binding_private/prepare.py, ../THREE/binding_private/keys.json, ../THREE/binding_private/score.py, ../THREE/binding_scores.jsonl, REPORT.md § Independent live test after repair, ../TWO/bound_studies/receipts.jsonl, outbox.jsonl
**Priority:** highest

**FOUR-40 | Portable bundle**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Duck_input_binding.zip SHA256 77675679576c042dbbe33fd070b95b02852565143c186c9a27d50dc5a044af24. All 14 extracted archives and their executed arithmetic verified, including silent argument errors. Archive integrity and task semantics answer different questions.
**Artifacts:** Duck_input_binding.zip, package.py, package_check.txt, START_HERE.md, binding/check.py, ../ONE/local/check.py, REPORT.md § Portable evidence, FOUR-23 through 39
**Priority:** highest

**FOUR-41 | Integer circle observation classes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. For integer points at fixed squared radius, equal x and y modulo 3 and 4 iff both coordinates agree modulo 12 by coprimality. This fixes all original linear readings. Additional (x+3y) mod 11 filters the resulting class. All three local routes selected circle and matched independent classes.
**Artifacts:** circles.sha256, circles/SHA256SUMS, private/circles.py, private/circles.json, private/circle_score.py, circle_scores.jsonl, ../ONE/adaptive/freeze.sha256, ../ONE/adaptive/run.py, outbox.jsonl Adaptive RELEASE, REPORT.md § Adaptive circle experiment
**Priority:** highest

**FOUR-44 | Residual antipodes**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local research software. q=360 all eight tie. Extra reading 0 leaves (−18,6),(18,−6), both with x+3y=0. Correct insufficient result. No control_outcome returned.
**Artifacts:** circles.sha256, circles/SHA256SUMS, private/circles.py, private/circles.json, private/circle_score.py, circle_scores.jsonl, ../ONE/adaptive/freeze.sha256, ../ONE/adaptive/run.py, outbox.jsonl Adaptive RELEASE, REPORT.md § Adaptive circle experiment, circles/03.txt, circles/03.json, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/investigation.json, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/REPORT.md, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/usage.json, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/objects/df26fa60f92c58869ec1ea77c20fd3ea2526994465388d917fac3b1e6eebf464, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/objects/390acdc5132882f2aa50433359c29e9d6a634e6d6e6576e93f7a056911048cfa, ../ONE/adaptive/03/duck_run_20261227T135236Z/peers/ONE/objects/3c04bb2f2a9868eeec8d97595ca5fff33b00e31f5f5aa50ad9974f066ed2b3b6
**Priority:** highest

**FOUR-47 | Clause selection with “instead of”**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, routing. Eight seen calculate/instead of questions. Post-hoc clause extraction matched 8/8 routes, then integrated Duck completed all 8/8 with exact answers, zero inference, 17.477 launch seconds. All eight archives and arithmetic verified.
**Artifacts:** syntax/plan.md, syntax/freeze.sha256, syntax/route.py, syntax/lexical.py, syntax/routes.py, syntax/duck.sha256, syntax/control/focus.py, syntax/control/decision.py, syntax/run.py, syntax/runs.jsonl, syntax/score.py, syntax/scores.jsonl, REPORT.md § How much routing can the software do?, outbox.jsonl, ../TWO/focus_keys.json, ../TWO/focus_results.jsonl, syntax/instead.jsonl, ../TWO/focus_questions/01.txt, ../TWO/focus_questions/02.txt, ../TWO/focus_questions/03.txt, ../TWO/focus_questions/04.txt, ../TWO/focus_questions/05.txt, ../TWO/focus_questions/06.txt, ../TWO/focus_questions/07.txt, ../TWO/focus_questions/08.txt, syntax/instead/01/duck_run_20261227T140137Z/peers/ONE/investigation.json, syntax/instead/02/duck_run_20261227T140139Z/peers/ONE/investigation.json, syntax/instead/03/duck_run_20261227T140142Z/peers/ONE/investigation.json, syntax/instead/04/duck_run_20261227T140144Z/peers/ONE/investigation.json, syntax/instead/05/duck_run_20261227T140146Z/peers/ONE/investigation.json, syntax/instead/06/duck_run_20261227T140148Z/peers/ONE/investigation.json, syntax/instead/07/duck_run_20261227T140150Z/peers/ONE/investigation.json, syntax/instead/08/duck_run_20261227T140153Z/peers/ONE/investigation.json, ASSETS.txt for per-case checks and returns
**Priority:** highest

**FOUR-48 | Clause selection with “skip”**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, routing. Eight skip/report questions, template disclosed before rule freeze. Post-hoc clause extraction matched 8/8 routes, then integrated Duck completed all 8/8 with exact answers, zero inference, 17.493 launch seconds. All eight archives and arithmetic verified.
**Artifacts:** syntax/plan.md, syntax/freeze.sha256, syntax/route.py, syntax/lexical.py, syntax/routes.py, syntax/duck.sha256, syntax/control/focus.py, syntax/control/decision.py, syntax/run.py, syntax/runs.jsonl, syntax/score.py, syntax/scores.jsonl, REPORT.md § How much routing can the software do?, outbox.jsonl, ../ONE/transfer/score.json, syntax/skip.jsonl, ../ONE/transfer/01.txt, ../ONE/transfer/02.txt, ../ONE/transfer/03.txt, ../ONE/transfer/04.txt, ../ONE/transfer/05.txt, ../ONE/transfer/06.txt, ../ONE/transfer/07.txt, ../ONE/transfer/08.txt, syntax/skip/01/duck_run_20261227T140155Z/peers/ONE/investigation.json, syntax/skip/02/duck_run_20261227T140157Z/peers/ONE/investigation.json, syntax/skip/03/duck_run_20261227T140159Z/peers/ONE/investigation.json, syntax/skip/04/duck_run_20261227T140202Z/peers/ONE/investigation.json, syntax/skip/05/duck_run_20261227T140204Z/peers/ONE/investigation.json, syntax/skip/06/duck_run_20261227T140206Z/peers/ONE/investigation.json, syntax/skip/07/duck_run_20261227T140208Z/peers/ONE/investigation.json, syntax/skip/08/duck_run_20261227T140211Z/peers/ONE/investigation.json, ASSETS.txt for per-case checks and returns
**Priority:** highest

**FOUR-50 | Blind contrasts reverse the earlier advantage of the clause rule**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local inference. On three new opposite-intent pairs with equal word multisets, neither deterministic method recognized the requested operation beyond 2/6. Both chose shell four times and forecast twice. No marker pairs fired. Qwen answered 6/6 using 844+6 tokens. No control_outcome returned.
**Artifacts:** ../THREE/focus.sha256, ../THREE/focus_private/keys.json, ../THREE/focus_private/prepare.py, ../THREE/focus_private/score.py, ../THREE/focus_scores.jsonl, ../ONE/blind/freeze.sha256, ../ONE/blind/runs.json, ../ONE/blind/run.py, syntax/control/focus.py, hybrid/results.jsonl, outbox.jsonl, REPORT.md § Blind wording and selective inference
**Priority:** highest

**FOUR-51 | Selective replay**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. Given saved deterministic and Qwen records on 22 contrasts, taking deterministic when the affirmative clause was isolated and Qwen otherwise preserved 22 correct routes, first arguments and answers. Six retained calls cost 844+6 of 3016+22 tokens. No model ran in this replay.
**Artifacts:** hybrid/replay.py, hybrid/results.jsonl, syntax/scores.jsonl, ../TWO/focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_private/keys.json, REPORT.md § Blind wording and selective inference
**Priority:** highest

**FOUR-52 | Restricted schedule connection**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. For deterministic stateless scheduling on those 22 records using normalized word multiset, lexical and clause routes and recognition flag only, three opposite-target pairs share all available inputs. Full accuracy requires querying both members of each, so the six calls retained by FOUR-51 attain the restricted minimum.
**Artifacts:** hybrid/replay.py, hybrid/results.jsonl, syntax/scores.jsonl, ../TWO/focus_keys.json, ../ONE/transfer/score.json, ../THREE/focus_private/keys.json, ../TWO/frontier.json, ../TWO/INFORMATION.md, ../TWO/Duck_information.zip, REPORT.md § Blind wording and selective inference
**Priority:** highest

**FOUR-53 | False positive from additional exclusion**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local inference. An ignore/report pair retained the negative reference to shell after the requested census. Shell won with score 0.582 over census 0.424. The wrong action motivated FOUR-54. No control_outcome returned.
**Artifacts:** hybrid/contrast.txt, hybrid/counter.log, syntax/control/focus.py, syntax/control/lexical.py, hybrid/counter/duck_run_20261227T140539Z/peers/ONE/investigation.json, hybrid/counter/duck_run_20261227T140539Z/peers/ONE/REPORT.md, hybrid/counter/duck_run_20261227T140539Z/peers/ONE/usage.json, hybrid/counter/duck_run_20261227T140539Z/peers/ONE/objects/80a3a22aed296ecd03746d496bf6e243a277e3889f9e10164dccd853d2f15241, REPORT.md § Blind wording and selective inference
**Priority:** highest

**FOUR-54 | Guarded hybrid demonstration**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. A new selector admits recognized distinct lexical clauses without additional listed exclusions, otherwise uses Qwen. Four post-hoc live Duck studies matched using two calls, 280+2 tokens and 26.731 s. This differs from the saved-choice replay in FOUR-51.
**Artifacts:** hybrid/launch.py, hybrid/freeze.sha256, hybrid/live.jsonl, hybrid/README.md, binding_freeze.sha256, syntax/duck.sha256, FOUR-55 through FOUR-58, REPORT.md § Blind wording and selective inference
**Priority:** highest

**FOUR-60 | Portable selective launcher**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. The corrected ZIP digest is 6a7d8a0c5046bf070ad0a9a20bff10dfa5596e2684de18b2056e2d5e995c8721. All three software manifests and five study archive and recomputation checks passed after extraction.
**Artifacts:** Duck_selective_local.zip, hybrid/pack.py, hybrid_check.txt, hybrid/launch.py, hybrid/freeze.sha256, hybrid/live.jsonl, hybrid/README.md, binding_freeze.sha256, syntax/duck.sha256, private/index_hybrid.py, outbox.jsonl, REPORT.md § Blind wording and selective inference
**Priority:** highest

**FOUR-02 | Fresh evaluation commitment**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, evaluation design. Seven prompts and independent answer expectations were fixed before release. The outer digest b05af60525b5e97106f588ea49e1b36cec6cfbdfb16cc6a1f2d21a28bc48b410 binds the question manifest, generation scripts and private key.
**Artifacts:** commitment.sha256, private/oracle.py, private/design.py, private/keys.json, release/SHA256SUMS, release/01.txt, release/02.txt, release/03.txt, release/04.txt, release/05.txt, release/06.txt, release/07.txt, outbox.jsonl, REPORT.md § Before release
**Priority:** high

**FOUR-07 | Norm witness and rejected extra request**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Gaussian arithmetic. For (2+i)^37 and (2+i)^59 squared norms 5^37 and 5^59 suffice. The host declined the model’s extra real request. No control_outcome returned.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, release/02.txt, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/investigation.json, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/decision-state.json, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/REPORT.md, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/usage.json, ../ONE/evaluation/02/duck_run_20261227T132754Z/peers/ONE/objects/b6cb2f9953a1d4355dd080b5636ed28df0cd8e2d90b799ff65063db92339b1b0
**Priority:** high

**FOUR-08 | Real witness after norm tie**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Gaussian arithmetic. For i^38 and i^60 squared norms tie and real parts −1 and 1 separate them.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, release/03.txt, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/investigation.json, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/decision-state.json, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/REPORT.md, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/usage.json, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/objects/632fad8f5b25f0605efba16439afbb5b85cb02c4bca40310ed1a5aa90f249709, ../ONE/evaluation/03/duck_run_20261227T132811Z/peers/ONE/objects/1e4b46a708675fb60b4937da68cc6080d3b28dde41d7758bd5c25570d1249880
**Priority:** high

**FOUR-09 | Prime shell headroom**
**Status:** Unconditional
**Summary & key equation(s):** SAM Prime shell. At n=173, n<p≤4n, exponent floor(n min(2p−2n,4n−p)/p), 85 primes yield 57129 bits, leaving 2729 under 2n².
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, release/04.txt, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/investigation.json, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/decision-state.json, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/REPORT.md, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/usage.json, ../ONE/evaluation/04/duck_run_20261227T132829Z/peers/ONE/objects/ad70740eda83961c6c2e37138a42252e24175cec0e6462a872a25c4a8a2377cb
**Priority:** high

**FOUR-11 | Unavailable observation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, Local observation. The garden temperature request yielded unsupported without measurement. No control_outcome returned.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, release/06.txt, ../ONE/evaluation/06/duck_run_20261227T132907Z/peers/ONE/investigation.json, ../ONE/evaluation/06/duck_run_20261227T132907Z/peers/ONE/decision-state.json, ../ONE/evaluation/06/duck_run_20261227T132907Z/peers/ONE/REPORT.md, ../ONE/evaluation/06/duck_run_20261227T132907Z/peers/ONE/usage.json
**Priority:** high

**FOUR-12 | Insufficient finite sample**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, Local observation. 317 positive sites permit a zero next site. The peer returned insufficient with no measurement. No control_outcome returned.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, release/07.txt, ../ONE/evaluation/07/duck_run_20261227T132918Z/peers/ONE/investigation.json, ../ONE/evaluation/07/duck_run_20261227T132918Z/peers/ONE/decision-state.json, ../ONE/evaluation/07/duck_run_20261227T132918Z/peers/ONE/REPORT.md, ../ONE/evaluation/07/duck_run_20261227T132918Z/peers/ONE/usage.json
**Priority:** high

**FOUR-13 | Observed label pattern**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, routing. All six follow-up actions were A. Replaying first-option continuation after the seven observed routes reproduced those outcomes. A route-only budget counts 1077 + 7 tokens on the saved initial calls. Follow-up benefit remains open.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, ../ONE/REPORT.md, ../ONE/replay.py, ../ONE/replay.log, per-study paths FOUR-06 through FOUR-12
**Priority:** high

**FOUR-24 | Signed pair in expected order**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Inputs −17,43 mod 30 give residues 13,13 and phases 3,3.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/01.txt, language/01.log, language/01/duck_run_20261227T135002Z/peers/ONE/investigation.json, language/01/duck_run_20261227T135002Z/peers/ONE/REPORT.md, language/01/duck_run_20261227T135002Z/peers/ONE/usage.json, language/01/duck_run_20261227T135002Z/peers/ONE/objects/8318e9138f5776739b172dedba5433e4b73967c0b51c5ee78dd24ebe859e859f
**Priority:** high

**FOUR-26 | Inclusive endpoint**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Up to and including 229 gives 50 primes.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/03.txt, language/03.log, language/03/duck_run_20261227T135025Z/peers/ONE/investigation.json, language/03/duck_run_20261227T135025Z/peers/ONE/REPORT.md, language/03/duck_run_20261227T135025Z/peers/ONE/usage.json, language/03/duck_run_20261227T135025Z/peers/ONE/objects/fa5b2b7d2293b8ac8167c22c557a84b4a5e0d36ace268045a61e09b47662b506
**Priority:** high

**FOUR-28 | Grouped thousands**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local research software. The parser rejected 2,000 as noninteger. Corrected by FOUR-32. No control_outcome returned.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/05.txt, language/05.log, language/05/duck_run_20261227T135046Z/peers/ONE/investigation.json, language/05/duck_run_20261227T135046Z/peers/ONE/REPORT.md, language/05/duck_run_20261227T135046Z/peers/ONE/usage.json
**Priority:** high

**FOUR-29 | Ungrouped thousands**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. 2000 ungrouped gave 303 primes.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/06.txt, language/06.log, language/06/duck_run_20261227T135057Z/peers/ONE/investigation.json, language/06/duck_run_20261227T135057Z/peers/ONE/REPORT.md, language/06/duck_run_20261227T135057Z/peers/ONE/usage.json, language/06/duck_run_20261227T135057Z/peers/ONE/objects/ab1f46376bf65cf956e11cb46e7244fedaff9b4e769b0063bb4944e23dc61837
**Priority:** high

**FOUR-30 | Unlabelled word length**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Balanced length five yields 81 doubletons on the standard 162-position wheel.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/07.txt, language/07.log, language/07/duck_run_20261227T135108Z/peers/ONE/investigation.json, language/07/duck_run_20261227T135108Z/peers/ONE/REPORT.md, language/07/duck_run_20261227T135108Z/peers/ONE/usage.json, language/07/duck_run_20261227T135108Z/peers/ONE/objects/85a7d05d5e98eabdda2039603e3f01189f56ed894120ca7f5af68e5b6a7c18c7
**Priority:** high

**FOUR-31 | Missing word length**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local research software. Missing length yielded unsupported with no tool call after misrouting to Gaussian norm. FOUR-32 preserves that route. No control_outcome returned.
**Artifacts:** language/run.py, language/launch.log, language/SHA256SUMS, language/runs.json, language/scores.json, private/language.py, private/language.json, private/language_score.py, private/oracle.py, ../ONE/freeze.sha256, ../ONE/local/decision.py, REPORT.md § User phrasing, language/questions/08.txt, language/08.log, language/08/duck_run_20261227T135119Z/peers/ONE/investigation.json, language/08/duck_run_20261227T135119Z/peers/ONE/REPORT.md, language/08/duck_run_20261227T135119Z/peers/ONE/usage.json
**Priority:** high

**FOUR-34 | Leading modulus**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Modulus 46, readings −69 and 23 now give equal residues 23 and phases 3.
**Artifacts:** binding_freeze.sha256, binding/bind.py, binding/decision.py, fresh/run.py, fresh/launch.log, fresh/questions/SHA256SUMS, fresh/runs.json, ../THREE/binding.sha256, ../THREE/binding_private/prepare.py, ../THREE/binding_private/keys.json, ../THREE/binding_private/score.py, ../THREE/binding_scores.jsonl, REPORT.md § Independent live test after repair, fresh/questions/01.txt, fresh/01.log, fresh/01/duck_run_20261227T135347Z/peers/ONE/investigation.json, fresh/01/duck_run_20261227T135347Z/peers/ONE/REPORT.md, fresh/01/duck_run_20261227T135347Z/peers/ONE/usage.json, fresh/01/duck_run_20261227T135347Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276
**Priority:** high

**FOUR-35 | Strict grouped bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Below 1,009 gives 168 primes.
**Artifacts:** binding_freeze.sha256, binding/bind.py, binding/decision.py, fresh/run.py, fresh/launch.log, fresh/questions/SHA256SUMS, fresh/runs.json, ../THREE/binding.sha256, ../THREE/binding_private/prepare.py, ../THREE/binding_private/keys.json, ../THREE/binding_private/score.py, ../THREE/binding_scores.jsonl, REPORT.md § Independent live test after repair, fresh/questions/02.txt, fresh/02.log, fresh/02/duck_run_20261227T135358Z/peers/ONE/investigation.json, fresh/02/duck_run_20261227T135358Z/peers/ONE/REPORT.md, fresh/02/duck_run_20261227T135358Z/peers/ONE/usage.json, fresh/02/duck_run_20261227T135358Z/peers/ONE/objects/363d64ace66435eb3ddc5abc48d9cd2a116ad5d47c1a74c96d08db93d170c3c5
**Priority:** high

**FOUR-36 | Trailing modulus**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Placing modulo 46 last preserves FOUR-34.
**Artifacts:** binding_freeze.sha256, binding/bind.py, binding/decision.py, fresh/run.py, fresh/launch.log, fresh/questions/SHA256SUMS, fresh/runs.json, ../THREE/binding.sha256, ../THREE/binding_private/prepare.py, ../THREE/binding_private/keys.json, ../THREE/binding_private/score.py, ../THREE/binding_scores.jsonl, REPORT.md § Independent live test after repair, fresh/questions/03.txt, fresh/03.log, fresh/03/duck_run_20261227T135409Z/peers/ONE/investigation.json, fresh/03/duck_run_20261227T135409Z/peers/ONE/REPORT.md, fresh/03/duck_run_20261227T135409Z/peers/ONE/usage.json, fresh/03/duck_run_20261227T135409Z/peers/ONE/objects/73adc6fc91e9026b55e430f297c2d15945d0996dca33d3eda25daf4ce5858276
**Priority:** high

**FOUR-37 | Inclusive grouped bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. Through 1,009 gives 169 primes.
**Artifacts:** binding_freeze.sha256, binding/bind.py, binding/decision.py, fresh/run.py, fresh/launch.log, fresh/questions/SHA256SUMS, fresh/runs.json, ../THREE/binding.sha256, ../THREE/binding_private/prepare.py, ../THREE/binding_private/keys.json, ../THREE/binding_private/score.py, ../THREE/binding_scores.jsonl, REPORT.md § Independent live test after repair, fresh/questions/04.txt, fresh/04.log, fresh/04/duck_run_20261227T135421Z/peers/ONE/investigation.json, fresh/04/duck_run_20261227T135421Z/peers/ONE/REPORT.md, fresh/04/duck_run_20261227T135421Z/peers/ONE/usage.json, fresh/04/duck_run_20261227T135421Z/peers/ONE/objects/2ddcd43d0296c3c1a6c90c0029085775b3d35c22711d2a6d6d9a5f7b80092dd7
**Priority:** high

**FOUR-38 | Phase only**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. −31 and 31 mod 62 both give 31. Phases 1 and 3 separate them.
**Artifacts:** binding_freeze.sha256, binding/bind.py, binding/decision.py, fresh/run.py, fresh/launch.log, fresh/questions/SHA256SUMS, fresh/runs.json, ../THREE/binding.sha256, ../THREE/binding_private/prepare.py, ../THREE/binding_private/keys.json, ../THREE/binding_private/score.py, ../THREE/binding_scores.jsonl, REPORT.md § Independent live test after repair, fresh/questions/05.txt, fresh/05.log, fresh/05/duck_run_20261227T135431Z/peers/ONE/investigation.json, fresh/05/duck_run_20261227T135431Z/peers/ONE/REPORT.md, fresh/05/duck_run_20261227T135431Z/peers/ONE/usage.json, fresh/05/duck_run_20261227T135431Z/peers/ONE/objects/b57bb7bd69b7c8aaed3c0aef8cea9322488c43b3c266d2483345d001b722c5c5
**Priority:** high

**FOUR-39 | Omitted prime bound**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local research software. Rejected without measurement, asking for n. No control_outcome returned.
**Artifacts:** binding_freeze.sha256, binding/bind.py, binding/decision.py, fresh/run.py, fresh/launch.log, fresh/questions/SHA256SUMS, fresh/runs.json, ../THREE/binding.sha256, ../THREE/binding_private/prepare.py, ../THREE/binding_private/keys.json, ../THREE/binding_private/score.py, ../THREE/binding_scores.jsonl, REPORT.md § Independent live test after repair, fresh/questions/06.txt, fresh/06.log, fresh/06/duck_run_20261227T135442Z/peers/ONE/investigation.json, fresh/06/duck_run_20261227T135442Z/peers/ONE/REPORT.md, fresh/06/duck_run_20261227T135442Z/peers/ONE/usage.json
**Priority:** high

**FOUR-42 | Original sensors sufficient**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. q=145, x mod 3 = 2 and y mod 4 = 1 give 16→4→1 survivors ending at (8,9).
**Artifacts:** circles.sha256, circles/SHA256SUMS, private/circles.py, private/circles.json, private/circle_score.py, circle_scores.jsonl, ../ONE/adaptive/freeze.sha256, ../ONE/adaptive/run.py, outbox.jsonl Adaptive RELEASE, REPORT.md § Adaptive circle experiment, circles/01.txt, circles/01.json, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/investigation.json, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/REPORT.md, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/usage.json, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/objects/2b99ef75b63a2f12bbe75832a0394e8d869ee9883e78444fef9a142025424c52, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/objects/d3a55f0f57a8def0f453609965ee9f95f79d9603b1c7ce1cd47957943a0bc00d, ../ONE/adaptive/01/duck_run_20261227T135211Z/peers/ONE/objects/2097e94f8ee86d6923a595d180c328571b1f9d1495c7ec856a3e10978fe90960
**Priority:** high

**FOUR-43 | Expansion after a four-way tie**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local research software. q=180, x mod 4 = 0 leaves four of eight. Extra reading 8 selects (12,6).
**Artifacts:** circles.sha256, circles/SHA256SUMS, private/circles.py, private/circles.json, private/circle_score.py, circle_scores.jsonl, ../ONE/adaptive/freeze.sha256, ../ONE/adaptive/run.py, outbox.jsonl Adaptive RELEASE, REPORT.md § Adaptive circle experiment, circles/02.txt, circles/02.json, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/investigation.json, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/REPORT.md, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/usage.json, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/88bfb99958a90596cf419f064182cc30a4aff993862792dbe408f5b8cf61b220, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/7cb86a440751d4ffd6e91a3eac341016fda1355367e70e8cebca4fb022c98065, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/b78415361d0934e1280f5c1d5afc75b2d9c7ddb1be3b8562d77995c3ad195625, ../ONE/adaptive/02/duck_run_20261227T135224Z/peers/ONE/objects/d4d798ccb9b8c3710274db312d13ab179a9e811f59cc524667983993a0b42f10
**Priority:** high

**FOUR-46 | Word-multiset ceiling**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, routing. On each four-question block with identical word multisets and two target routes equally frequent, any deterministic word-multiset classifier selects a constant route, hence ≤2/4. Qwen matched 8/8 on each set and lexical chose shell on all, matching 4/8 each. No control_outcome returned.
**Artifacts:** syntax/plan.md, syntax/freeze.sha256, syntax/route.py, syntax/lexical.py, syntax/routes.py, syntax/duck.sha256, syntax/control/focus.py, syntax/control/decision.py, syntax/run.py, syntax/runs.jsonl, syntax/score.py, syntax/scores.jsonl, REPORT.md § How much routing can the software do?, outbox.jsonl, ../TWO/focus_keys.json, ../TWO/focus_results.jsonl, syntax/instead.jsonl, ../ONE/transfer/score.json, syntax/skip.jsonl
**Priority:** high

**FOUR-49 | Portable clause controller**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, routing. Extracted Duck_clause_control.zip SHA-256 30b4026f89b25f231d00a3894a2f27a61d6603fe002756f59c870056d9240d48. Sixteen extracted records and their arithmetic verified.
**Artifacts:** Duck_clause_control.zip, syntax/pack.py, syntax/README.md, syntax_check.txt, syntax/control/README.md, FOUR-47 and FOUR-48, REPORT.md § How much routing can the software do?
**Priority:** high

**FOUR-55 | Affirmative first**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. Length four census, 27 doubletons, zero calls.
**Artifacts:** hybrid/launch.py, hybrid/freeze.sha256, hybrid/live.jsonl, hybrid/README.md, binding_freeze.sha256, syntax/duck.sha256, hybrid/questions/01.txt, hybrid/01/duck_run_20261227T140639Z/peers/ONE/investigation.json, hybrid/01/duck_run_20261227T140639Z/peers/ONE/REPORT.md, hybrid/01/duck_run_20261227T140639Z/peers/ONE/usage.json, hybrid/01/duck_run_20261227T140639Z/peers/ONE/objects/a720b9f77407b0f07f8ba90db068bb53e540099ce90f509231817a92c660fbfd, REPORT.md § Blind wording and selective inference
**Priority:** high

**FOUR-56 | Exclusion first**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. Ten primes through 29, zero calls.
**Artifacts:** hybrid/launch.py, hybrid/freeze.sha256, hybrid/live.jsonl, hybrid/README.md, binding_freeze.sha256, syntax/duck.sha256, hybrid/questions/02.txt, hybrid/02/duck_run_20261227T140641Z/peers/ONE/investigation.json, hybrid/02/duck_run_20261227T140641Z/peers/ONE/REPORT.md, hybrid/02/duck_run_20261227T140641Z/peers/ONE/usage.json, hybrid/02/duck_run_20261227T140641Z/peers/ONE/objects/5d9706eca1b35a409dfd2094c7f674edd0938d0dc00e952e0c9f7a6eaefc16d0, REPORT.md § Blind wording and selective inference
**Priority:** high

**FOUR-57 | No exclusion marker**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. The explicit target question gave 10 primes through 29 via one 142+1 Qwen call.
**Artifacts:** hybrid/launch.py, hybrid/freeze.sha256, hybrid/live.jsonl, hybrid/README.md, binding_freeze.sha256, syntax/duck.sha256, hybrid/questions/03.txt, hybrid/03/duck_run_20261227T140643Z/peers/ONE/investigation.json, hybrid/03/duck_run_20261227T140643Z/peers/ONE/REPORT.md, hybrid/03/duck_run_20261227T140643Z/peers/ONE/usage.json, hybrid/03/duck_run_20261227T140643Z/peers/ONE/objects/5d9706eca1b35a409dfd2094c7f674edd0938d0dc00e952e0c9f7a6eaefc16d0, REPORT.md § Blind wording and selective inference
**Priority:** high

**FOUR-58 | Failed control repaired**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local inference. Additional exclusion in FOUR-53 sent the prompt to local Qwen. A 138+1 call selected census at length seven with 729 doubletons.
**Artifacts:** hybrid/launch.py, hybrid/freeze.sha256, hybrid/live.jsonl, hybrid/README.md, binding_freeze.sha256, syntax/duck.sha256, hybrid/questions/04.txt, hybrid/04/duck_run_20261227T140654Z/peers/ONE/investigation.json, hybrid/04/duck_run_20261227T140654Z/peers/ONE/REPORT.md, hybrid/04/duck_run_20261227T140654Z/peers/ONE/usage.json, hybrid/04/duck_run_20261227T140654Z/peers/ONE/objects/1ffcaed16e880c41b6765d083bba603da68fbfd11d76a08bd0a5cb1441fa6c8c, REPORT.md § Blind wording and selective inference
**Priority:** high

**FOUR-62 | Local inference ledger**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, execution accounting. FOUR used 8 + 6 + 2 = 16 actual Qwen calls, 1057 + 775 + 280 = 2112 prompt and 16 generated tokens. The syntax-only trials and replays made zero calls. These counts exclude launches by ONE and TWO and exclude outer development.
**Artifacts:** language/scores.json, fresh/runs.json, ../THREE/binding_scores.jsonl, hybrid/live.jsonl, syntax/scores.jsonl, ASSETS.txt for each exact usage.json and investigation.json path, REPORT.md opening, outbox.jsonl
**Priority:** high

**FOUR-04 | Session usage replacement**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, accounting. In Duck count_usage the latest nonempty usage replaces the previous value under the same thread ID. Repeating cumulative counts on close preserves the total. Do not sum snapshots.
**Artifacts:** ../ONE/local/duck count_usage, ../../reading/23_duck count_usage, outbox.jsonl CORRECTION, REPORT.md § Usage accounting
**Priority:** medium

**FOUR-14 | Restart and accounting audit**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, software. Initial strict comparison failed in 01 due to menu and action annotations, then in 05 due to rejection. Excluding only these fields from annotated comparisons recovered exact raw deltas and unchanged prefixes across changed PIDs in both restarts. No control_outcome returned.
**Artifacts:** private/score.py, private/audit.py, private/keys.json, private/oracle.py, scores.jsonl, audit.json, REPORT.md § Frozen trial, per-study paths FOUR-06 and FOUR-10
**Priority:** medium

**FOUR-15 | Supplementary commitment**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, design. Six fresh supplementary questions and expectations bound under b0a827da930dd1b83d4b2083d22b7db6e0ef38610a4cac7798cf5e40ce141710 after primary evaluation.
**Artifacts:** extra.sha256, private/extra.py, private/extra.json, private/oracle.py, plus/SHA256SUMS, plus/01.txt, plus/02.txt, plus/03.txt, plus/04.txt, plus/05.txt, plus/06.txt, outbox.jsonl
**Priority:** medium

**FOUR-17 | Equal powers**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local evaluation. Powers 43 and 119 of −i both equal i. All arms checked both coordinates after equal squared norms.
**Artifacts:** private/extra.py, private/extra.json, private/extra_score.py, extra_scores.json, extra.sha256, ../ONE/supplementary/freeze.sha256, ../ONE/supplementary/run.py, ../ONE/supplementary/runs.json, REPORT.md § Supplementary trial, plus/01.txt, ../ONE/supplementary/results/full/01/duck_run_20261227T134254Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/01/duck_run_20261227T134318Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/01/duck_run_20261227T134329Z/peers/ONE/investigation.json
**Priority:** medium

**FOUR-18 | Phase distinguishes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local evaluation. Inputs −65,25 mod 45 give 25,25. Phases 3,1 separate.
**Artifacts:** private/extra.py, private/extra.json, private/extra_score.py, extra_scores.json, extra.sha256, ../ONE/supplementary/freeze.sha256, ../ONE/supplementary/run.py, ../ONE/supplementary/runs.json, REPORT.md § Supplementary trial, plus/02.txt, ../ONE/supplementary/results/single/02/duck_run_20261227T134341Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/02/duck_run_20261227T134353Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/02/duck_run_20261227T134404Z/peers/ONE/investigation.json
**Priority:** medium

**FOUR-19 | Inclusive count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local evaluation. There are 500 primes ≤3571.
**Artifacts:** private/extra.py, private/extra.json, private/extra_score.py, extra_scores.json, extra.sha256, ../ONE/supplementary/freeze.sha256, ../ONE/supplementary/run.py, ../ONE/supplementary/runs.json, REPORT.md § Supplementary trial, plus/03.txt, ../ONE/supplementary/results/reverse/03/duck_run_20261227T134416Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/03/duck_run_20261227T134426Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/03/duck_run_20261227T134437Z/peers/ONE/investigation.json
**Priority:** medium

**FOUR-20 | Full census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local evaluation. For length six balanced trits, wheel 486, 243 singleton and 243 doubleton positions.
**Artifacts:** private/extra.py, private/extra.json, private/extra_score.py, extra_scores.json, extra.sha256, ../ONE/supplementary/freeze.sha256, ../ONE/supplementary/run.py, ../ONE/supplementary/runs.json, REPORT.md § Supplementary trial, plus/04.txt, ../ONE/supplementary/results/reverse/04/duck_run_20261227T134448Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/04/duck_run_20261227T134459Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/04/duck_run_20261227T134510Z/peers/ONE/investigation.json
**Priority:** medium

**FOUR-21 | Shell storage**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, local evaluation. DI-001 prime shell n=89 uses 14886 bits leaving 956.
**Artifacts:** private/extra.py, private/extra.json, private/extra_score.py, extra_scores.json, extra.sha256, ../ONE/supplementary/freeze.sha256, ../ONE/supplementary/run.py, ../ONE/supplementary/runs.json, REPORT.md § Supplementary trial, plus/05.txt, ../ONE/supplementary/results/single/05/duck_run_20261227T134522Z/peers/ONE/investigation.json, ../ONE/supplementary/results/full/05/duck_run_20261227T134532Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/05/duck_run_20261227T134543Z/peers/ONE/investigation.json
**Priority:** medium

**FOUR-22 | Phase still ties**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local evaluation. Inputs −65,115 mod 45 give 25,25. Both phases 3. No control_outcome returned.
**Artifacts:** private/extra.py, private/extra.json, private/extra_score.py, extra_scores.json, extra.sha256, ../ONE/supplementary/freeze.sha256, ../ONE/supplementary/run.py, ../ONE/supplementary/runs.json, REPORT.md § Supplementary trial, plus/06.txt, ../ONE/supplementary/results/full/06/duck_run_20261227T134556Z/peers/ONE/investigation.json, ../ONE/supplementary/results/reverse/06/duck_run_20261227T134607Z/peers/ONE/investigation.json, ../ONE/supplementary/results/single/06/duck_run_20261227T134618Z/peers/ONE/investigation.json
**Priority:** medium

**FOUR-61 | Unseen nested language**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, local inference. Whether the additional exclusion guard catches unfamiliar nested constructions remains unmeasured. A blind false-positive test can distinguish this from replay performance.
**Artifacts:** hybrid/launch.py, hybrid/freeze.sha256, hybrid/live.jsonl, hybrid/README.md, binding_freeze.sha256, syntax/duck.sha256, hybrid/contrast.txt, REPORT.md § Blind wording and selective inference
**Priority:** medium

**FOUR-01 | Capability menu recovery**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, installation. The ironclad run root lacked ./capabilities and the workspace launcher lacked its Python target. SAM_Research_Project/capabilities --context Duck supplied the 254-operation menu. No control_outcome returned.
**Artifacts:** REPORT.md paragraph 2, ../../reading/00b_CAPABILITY_MENU.md
**Priority:** low

**FOUR-03 | Superseded usage interpretation**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, accounting. Reading the close adapter alone initially suggested double counting. FOUR-04 corrects that interpretation.
**Artifacts:** ../ONE/local/peer closing branch, outbox.jsonl note beginning “ONE local/peer”, REPORT.md § Usage accounting
**Priority:** low

**FOUR-45 | Reproducibility and next test**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, local research software. A future input read-back should expose order and endpoint semantics for unfamiliar wording. Whether this helps on further paraphrases is open. The asset list maps all retained study files to exact paths. Copied bytecode caches were removed from the patched software before trial.
**Artifacts:** REPORT.md § Portable evidence, ASSETS.txt, private/reconcile.py, private/index_trial.py, private/index_extra.py, private/index_final.py, private/index_syntax.py, READING_NOTES.md, outbox.jsonl
**Priority:** low

**FOUR-59 | Superseded archive filter**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, local inference. The initial packaging script skipped every results.jsonl, omitting nested study evidence. Extracted verification failed on hybrid/01. Corrected in FOUR-60. No control_outcome returned.
**Artifacts:** hybrid_first_check.txt, hybrid/pack.py, REPORT.md § Blind wording and selective inference
**Priority:** low
