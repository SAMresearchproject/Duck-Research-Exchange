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
