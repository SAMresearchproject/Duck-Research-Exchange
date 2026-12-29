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
