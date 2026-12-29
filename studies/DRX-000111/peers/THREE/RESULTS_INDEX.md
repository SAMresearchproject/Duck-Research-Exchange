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
