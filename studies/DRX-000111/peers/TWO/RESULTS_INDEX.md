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
