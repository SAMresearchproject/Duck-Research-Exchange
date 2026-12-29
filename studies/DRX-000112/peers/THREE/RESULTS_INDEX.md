# THREE | Results and evidence

Entries are ordered by priority and significance. IDs remain stable across corrections. The brace notation below expands to exact peer-relative paths, including inclusive ranges. See evidence_map.json by entry ID and receipts.json by literal native key. Local controls have no native verdict. The portable archive is THREE-52.

**THREE-27 | Source identification repairs the live investigation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM memory and offline Qwen. New reader extracts sender, host dispatches update, same observer. Re-test of THREE-26 gave 8/8 sources, 8/8 probes, 8/8 counts, all counts two. 16 live entropy tasks, 16 model calls, 1064+16 tokens, 169.24 s including native, scope peak 4106252288 bytes. No control_outcome returned.  
**Artifacts:** THREE-22 dependencies, source_relay.py, source_check.py, source.freeze.sha256, source.resources, source_live.log, source_scores.json, source_live/{0..7}/{fixture,forecast,sender,state,counts,handoff,reading,answer,reader/action}.json, source_live/{0..3}/extension.json, source_live/{0..7}/{source,observer}/{input,action,call}.json, THREE_SRC_{0..7}_{R,RR} with measurements/THREE_SRC_{0..7}_{R,RR}/{task.json,task.submitted.json,admission.txt,return.json,message.json}, ledger.py, native_ledger.json records 8–15, start.md, outbox.jsonl. Exact keys in receipts.json are THREE_SRC_0_R, THREE_SRC_0_RR, THREE_SRC_1_R, THREE_SRC_1_RR, THREE_SRC_2_R, THREE_SRC_2_RR, THREE_SRC_3_R, THREE_SRC_3_RR, THREE_SRC_4_R, THREE_SRC_4_RR, THREE_SRC_5_R, THREE_SRC_5_RR, THREE_SRC_6_R, THREE_SRC_6_RR, THREE_SRC_7_R, THREE_SRC_7_RR.  
**Priority:** highest

**THREE-09 | Identical forecasts, reversed optimal action**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM unit-weight E_b={(b,c):c mod 4} plus (0,0),(2,2), b=0,1. All unconditioned central histograms agree. After c even, H(R)=0.562335 or 1.039721 vs H(RR)=0.693147 nats, reversing the higher-information probe. No control_outcome returned.  
**Artifacts:** REPORT.md §A single missing coordinate reverses the best next measurement, reversal.py, reversal.log, parity.py, livebridge.py, {A,B,BOTH}.json, keys THREE_EVEN_A, THREE_EVEN_B, THREE_EVEN_BOTH at measurements/THREE_EVEN_{A,B,BOTH}/{task.json,task.submitted.json,admission.txt,return.json,message.json}, outbox.jsonl.  
**Priority:** highest

**THREE-42 | Exact nonlinear streaming lower bound for choosing alone**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM deterministic streaming of unit (b,c) records, any common future record stream, public N, either feasible final parity, choose unique Shannon winner among c,c+b,c+2b. Exact state count [z^N](1+z)^4/(1−z)^12 even for nonlinear order-sensitive encoders. Integer suffix separator uses dense derivative increments ln 60 and ln 2.  
**Artifacts:** streaming.md, streaming_control.log, census.md, decisions.md, REPORT.md §The exact cost of remembering enough to act tomorrow, outbox.jsonl.  
**Priority:** highest

**THREE-48 | Transfer to new instructions and sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM local Qwen with THREE-39. 6/8 complete, 6/8 sources, 8/8 optimal given selected state, 7/8 requested probes. 16 calls 956+16 tokens, 83.45 seconds, scope peak 4128854016 bytes. No control_outcome returned.  
**Artifacts:** THREE-39 code, inputs and 18 THREE_ARCH keys, transfer/{0..7}/{fixture,forecast,sender,counts,handoff,answer}.json, transfer/{0..5}/extension.json, transfer/{0..7}/{reader,observer}/{input,call,action}.json, transfer.log, transfer.resources, transfer_scores.json with exact paths and key bindings, transfer_section.md.  
**Priority:** highest

**THREE-50 | Forecast repairs both counts without new probes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exact sensor, complete source, truthful flag, two exclusive origins. Zero filtered and positive unfiltered support refutes local origin. Separate deterministic replay repaired both counts to four, all eight counts correct for probes taken. Case 5 probe remained suboptimal. No control_outcome returned.  
**Artifacts:** reconcile.py, reconcile_check.py, repair.log, repair_check.log, transfer/{0..7}/{forecast,counts,answer,fixture}.json, external_check.py, transfer_section.md, outbox.jsonl.  
**Priority:** highest

**THREE-05 | Sharp observation-dependent memory dimension**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Heisenberg law extended to modulus m≥2. For arbitrary unnormalized ensembles, common history-dependent suffixes, intermediate c mod d observations (d divides m), final full c histogram and linear encoding/readout of joint branch masses, minimum real dimension is d² sum_{k mod q} q/gcd(k,q), q=m/d.  
**Artifacts:** REPORT.md §General rank law and proof, outbox.jsonl, THREE-06, THREE-07, THREE-08.  
**Priority:** highest

**THREE-31 | Sharp six-policy bound**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM positive mass on every mod-four (b,c), arbitrary suffixes and parity history, fixed effective-exponent tie order. Given unconditioned forecasts, six messages are necessary and sufficient before unknown reports to select a final maximum-entropy central probe. At most three varying bits, each changes twice. Both parity types known require zero extra bits.  
**Artifacts:** policy6.md, REPORT.md §Six policies behind the same forecast, census.md, THREE-32, outbox.jsonl.  
**Priority:** highest

**THREE-29 | Sharp linear cost of action alone**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arbitrary positive real weights on 16 mod-four states. Any linear sketch before parity report permitting arbitrary decoding of strict Shannon winner among exponents 0,1,2 has rank ≥12, attained, or 11 on fixed known total. Proof uses only strict decisions. See THREE-30 for the rank certificate.  
**Artifacts:** decisions.md, REPORT.md §Linear memory still needs twelve channels for the action alone, parity.py, ../TWO/decision.md, outbox.jsonl.  
**Priority:** highest

**THREE-19 | Exact memory census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM N unit-record ensembles, forecast/parity/full central transcripts as in THREE-05. Distinguishable state counts are coefficients in (1−z^4)G^4, G^4, (1−z)^−16 with G=(1+z)/(1−z)^3. All multisets through N=6 checked. No control_outcome returned.  
**Artifacts:** census.md §§Four tables and Exact state counts, patch.py, patch.csv, stream.py, parity.py, outbox.jsonl.  
**Priority:** highest

**THREE-18 | One-bit upgrade at six**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM N public unit (b,c) records. Eleven forecast registers fix B modulo eight. A sender retaining B needs exactly floor(N/4)+1 labels in the worst case to refine any forecast into parity-ready memory.  
**Artifacts:** census.md §Losing one coordinate, patch.py, patch.csv, parity.py, REPORT.md §Exact bit costs for a changing research question, outbox.jsonl.  
**Priority:** highest

**THREE-34 | Minimal-width forecast codec**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM public N and canonical four-block margin tables, lexicographic rank/unrank. E_0,E_1 both encode 0110101101011110, extension bits 1 and 0. All labels N≤6 and four per mode at 24,256,4096 round-trip. No control_outcome returned.  
**Artifacts:** codec.py, codec.log, patch.py, direct.py, census.md, REPORT.md §A bit string the peer can actually send, outbox.jsonl.  
**Priority:** highest

**THREE-21 | Sharp direct refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM public N unit records and retained full counts. Worst direct forecast-to-full alphabet sum over even 0≤t≤T of F(t)F(T−t), T=floor(N/2), F(t)=floor((t+2)^2/4). Extremal witnesses checked through N=64, all their codes through 16, three per witness later. No control_outcome returned.  
**Artifacts:** census.md §Worst-case refinement, direct.py, direct.log, patch.py, patch.csv, outbox.jsonl.  
**Priority:** highest

**THREE-23 | Two-bit action-only patch**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite unit ensembles, shared forecast state, choose entropy-maximizing R exponent 0..3 for either feasible parity with least-exponent tie rule. Two bits before report suffice. N=132 gives all four policies at the same forecasts, proving sharpness and nonmonotone optimal action.  
**Artifacts:** REPORT.md §Choosing an action costs less than reconstructing a forecast, policy.py, policy.log, direct.py, patch.py, outbox.jsonl.  
**Priority:** highest

**THREE-25 | Live entropy reversal on one extension bit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM phase memory plus frozen local Qwen. Cases 2,3 common instruction, common eleven registers, extension 1 vs 0, corrected state B=6 vs −2. Observer chose RR then R, both correct, actual sensor 2 vs 0 and two records each. No control_outcome returned.  
**Artifacts:** THREE-22 code and freezes, live/{2,3}/{forecast,extension,state,counts,handoff,reading,answer}.json, live/{2,3}/{reader,observer}/{input,action,call}.json, keys THREE_LIVE_2_R, THREE_LIVE_2_RR, THREE_LIVE_3_R, THREE_LIVE_3_RR in measurements/THREE_LIVE_{2,3}_{R,RR}/return.json, outbox.jsonl.  
**Priority:** highest

**THREE-46 | Live threshold decision**  
**Status:** Unconditional  
**Summary & key equation(s):** Local Qwen on two retained THREE_NOISE comparisons separated by 10^−12 in q. Absolute 12/13-place displays yielded RR then R, both correct. Midpoint-subtracted piconats yielded the same correct pair at fixed six decimals. No control_outcome returned.  
**Artifacts:** display.py, precision_trial.py, precision.freeze.sha256, precision.log, precision.resources, precision_scores.log, score_precision.py, precision/{absolute,offset}{0,1}/{input,call,action,evidence}.json, THREE_NOISE noise.full.json, outbox.jsonl.  
**Priority:** highest

**THREE-36 | Noisy parity action threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM uniform E_b with symmetric conditionally independent parity reliability q≥1/2 and even report. p=2q/(1+q). E_0 always prefers RR. E_1 has H(R)−H(RR)=[p ln2−h(p)]/2. THREE_NOISE brackets switch in (.629869383728,.629869383729) using 17 certified entropies. No control_outcome returned.  
**Artifacts:** noise.py, noise_inputs.json, noise_job.json, noise_task.json, noise_task.admission, noise_task.submitted.json, noise.show, noise.full.json, verify_noise.py, noise_results.log, THREE_NOISE, REPORT.md §When should a noisy observation change the choice?, outbox.jsonl.  
**Priority:** highest

**THREE-13 | Live crossed handoff**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, frozen local Qwen on THREE-04. Requested field 8/8, informative probe and complete pair 7/8, both branches correct in 3/4 matched pairs. 16 calls, 1424+16 tokens, 94.44 s, scope peak 4105920512 bytes. No control_outcome returned.  
**Artifacts:** THREE-01 and THREE-04 inputs, ducklocal/inference.py, resources.sh, trial.resources, trial.log, scores.json, trial/memory.json, trial/{0..7}/{instruction,handoff,sensor,answer,reader/receipt}.json and trial/{0..7}/{reader,observer}/{input,call,action}.json, outbox.jsonl.  
**Priority:** highest

**THREE-15 | Context changes a correct decision**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM live Qwen trials 2 and 7. Same observer suffix, menu and entropy, changed instruction prefix, amber vs blue. Removing that prefix gave 4/4 correct on four distinct saved prompts in fresh calls, 244+4 tokens, 23.29 s.  
**Artifacts:** trial/{2,7}/observer/{input,action,call}.json, ablate.py, ablate_score.py, ablation.log, ablation.summary, ablation/bare{0..3}/{input,call,action}.json, outbox.jsonl.  
**Priority:** highest

**THREE-03 | Exact phase attention**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite D,R product words with binary pair payloads. Central coordinate c counts D-before-R pairs mod 4. Conjugate kernel sum_j i^(j(z−q))/4 over j=0..3 equals equality on Z/4. All 1533 queries through length eight matched independent counts. No control_outcome returned.  
**Artifacts:** phase.py, phase.log, REPORT.md §Exact associative attention, ducklocal/calculator/samcalc_v3_0.py L709 and L1693, outbox.jsonl.  
**Priority:** highest

**THREE-04 | Crossed addresses reverse the useful probe**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM phase memory on eight equal-parity (a,c) addresses with uniform records. Encoding high bits in parity-dependent order reverses the separating probe between fields for every row. A deterministic measurement-blind observer misses one prescribed probe per matched pair. One bit suffices. No control_outcome returned.  
**Artifacts:** REPORT.md §A crossed retrieval experiment, prepare.py, scene/{catalog,cases}.json, oracle.json, check_scene.py, phase.py, investigate.py, fixture.log, freeze.sha256, score.py, THREE-01 measurements, outbox.jsonl.  
**Priority:** highest

**THREE-06 | Native rank certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM mod-four initial observation joined to all suffix central histograms. GEN3_COMPLEX_RANK returned EXACT_RANK 11,12,16 for d=1,2,4. No control_outcome returned.  
**Artifacts:** rank.py, condition_rank.py, phase.py, {rank4,cond2,cond4}.{json,submitted.json,admission,show,full.json} corresponding respectively to THREE_RANK4, THREE_COND2, THREE_COND4.  
**Priority:** highest

**THREE-08 | Parity repair and counterexamples**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM uniform c with fixed b=0 vs 1 has identical unconditioned marginals but disjoint predictions after even report then R. Adding sum (−1)^b permits parity conditioning, matched 4681 nodes. b=0 vs 2 still identical until full c conditioning. No control_outcome returned.  
**Artifacts:** parity.py, parity.log, stream.py, REPORT.md §How much memory survives a measurement?, outbox.jsonl.  
**Priority:** highest

**THREE-32 | Native six-policy witness**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM seven positive 16-cell tables sharing all 11 forecasts. THREE_POLICY6 certified 34 entropies giving six patterns by disjoint rational bounds. Numerical design at ratio 4 lacked the target peak, ratio 5 worked. No control_outcome returned.  
**Artifacts:** tune.py, branch.py, branch.log, direct.py, certify.py, branch_inputs.json, entropy_job.json, branch_task.json, branch_task.admission, branch_task.submitted.json, branch.show, branch.full.json, verify_branch.py, branch_results.log, key THREE_POLICY6, policy6.md, outbox.jsonl.  
**Priority:** highest

**THREE-52 | Portable investigation and offline replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Local packaging of 960 files plus SHA256SUMS. Extracted integrity, two-case source demo, wire decode, policy comparison and eight recorded transfer replays passed. Transfer retained the original 6/8 chain score with zero new model calls. No control_outcome returned.  
**Artifacts:** PhaseMemory.zip, PhaseMemory.zip.sha256, package_check.log, README.md, bundle.py, package_check.py, REPORT.md §Portable archive check, THREE-27, THREE-28, THREE-32, THREE-33, THREE-40, THREE-48.  
**Priority:** highest

**THREE-10 | Six is sharp**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM equal unit-weight multisets with all common suffix central histograms equal. After c even, differing R counts have difference (a,−a,a,−a), forcing ≥4 even and ≥2 odd records for a strict R vs RR entropy reversal. THREE-09 attains six.  
**Artifacts:** REPORT.md §Six records are necessary for strict reversal, reversal.py, reversal.log.  
**Priority:** highest

**THREE-26 | First relay and source failure**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local observation. Reader always A, correct state 4/8, observer optimal given actual state 8/8, requested optimum 6/8. Counts correct for selected probe 7/8 despite four wrong updates, case 7 missed. 16 calls, 1128+16 tokens, 134.64 s. No control_outcome returned.  
**Artifacts:** THREE-22, live.log, live_scores.json, relay.resources, native_ledger.json records 0–7, resources.sh, live/{0..7}/{fixture,forecast,sender,state,counts,handoff,reading,answer}.json, live/{2,3,6,7}/extension.json, live/{0..7}/{reader,observer}/{input,action,call}.json, keys THREE_LIVE_{0..7}_{R,RR}, measurements/THREE_LIVE_{0..7}_{R,RR}/{task.json,task.submitted.json,admission.txt,return.json,message.json}. Exact keys in receipts.json are THREE_LIVE_0_R, THREE_LIVE_0_RR, THREE_LIVE_1_R, THREE_LIVE_1_RR, THREE_LIVE_2_R, THREE_LIVE_2_RR, THREE_LIVE_3_R, THREE_LIVE_3_RR, THREE_LIVE_4_R, THREE_LIVE_4_RR, THREE_LIVE_5_R, THREE_LIVE_5_RR, THREE_LIVE_6_R, THREE_LIVE_6_RR, THREE_LIVE_7_R, THREE_LIVE_7_RR.  
**Priority:** high

**THREE-49 | Wrong origin exposed by two impossible readings**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local transfer 4,5, same remote-even instruction assigned locally. RR phase 1 and R phase 2 had zero filtered support. No control_outcome returned.  
**Artifacts:** transfer/{4,5}/{fixture,reader/input,reader/action,counts,handoff,observer/action,answer}.json, transfer_scores.json, keys THREE_ARCH_12, THREE_ARCH_08, THREE_ARCH_13 at measurements/{THREE_ARCH_12,THREE_ARCH_08,THREE_ARCH_13}/return.json.  
**Priority:** high

**THREE-51 | First-positive rule across recorded menus**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, descriptive comparator on the 24 positive-positive observer menus of THREE-26,27,48 including repeats. Qwen selected higher displayed value 24/24, first-positive 11/24. In THREE-13 with one zero it was Qwen 7/8, rule 8/8. No control_outcome returned.  
**Artifacts:** baseline.py, baseline.log, {trial,live,source_live,transfer}/{0..7}/observer/{input,action}.json, transfer_section.md, outbox.jsonl.  
**Priority:** high

**THREE-43 | One arrival separates equal current choices**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ten-record pair with equal forecasts and common strict R decision for even parity. Adding (2,2) to each makes RR and R optimal respectively. Exact integer entropy comparisons. No control_outcome returned.  
**Artifacts:** continuation.py, continuation.log, parity.py, streaming.md §A single record can expose the difference.  
**Priority:** high

**THREE-53 | Complete execution accounting**  
**Status:** Unconditional  
**Summary & key equation(s):** Local inference and native run accounting. 86 one-token decisions with 5746 prompt tokens and 514.8433 summed inference seconds. 61 COMPLETED native tasks comprised 55 individual entropy, four exact rank and two programs with 34 and 17 entropy steps. No control_outcome returned.  
**Artifacts:** audit.py, audit_work.log, myreturns.txt, model_calls.json, receipts.json (all 61 exact keys, submissions, paths and hashes), native_ledger.json, REPORT.md §Execution notes, outbox.jsonl.  
**Priority:** high

**THREE-39 | Extended fixture library**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM 8 fixtures with N=10,14,18,24, both possible source actions, R and RR. 18 distinct ordered normalized histograms measured by GEN5_ENTROPY. External target counts 3,2,4,2,4,4,5,5. No control_outcome returned.  
**Artifacts:** fresh.py, fresh.log, library.json, examples/{0..7}.json, workbench.py, transfer.py, external_check.py, transfer_targets.json, transfer.freeze.sha256, livebridge.py, keys THREE_ARCH_00 through THREE_ARCH_17, measurements/THREE_ARCH_{00..17}/{task.json,task.submitted.json,admission.txt,return.json,message.json}. Exact keys in receipts.json are THREE_ARCH_00, THREE_ARCH_01, THREE_ARCH_02, THREE_ARCH_03, THREE_ARCH_04, THREE_ARCH_05, THREE_ARCH_06, THREE_ARCH_07, THREE_ARCH_08, THREE_ARCH_09, THREE_ARCH_10, THREE_ARCH_11, THREE_ARCH_12, THREE_ARCH_13, THREE_ARCH_14, THREE_ARCH_15, THREE_ARCH_16, THREE_ARCH_17.  
**Priority:** high

**THREE-40 | Standalone wire recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM bit-level replay of both probe histograms for 16 local fixtures without report and with parity 0 or 1. Exact direct counts matched. Wrong width, unused code and impossible report rejected locally. No control_outcome returned.  
**Artifacts:** wire.py, wire_check.py, wire.log, fastcodec.py, workbench.py, external_check.py, source_live/{0..7}/fixture.json, examples/{0..7}.json, REPORT.md §Standalone wire demonstration.  
**Priority:** high

**THREE-35 | Logarithmic operation count decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exact fixed-degree cumulative counts permit O(log(N+2)) integer arithmetic operations per decode. Direct sums agree through N=31. Four rank checks per mode at 6,256,4096,10^12,10^50,10^100 including 3307/3633-bit widths at final symbolic N. No control_outcome returned.  
**Artifacts:** fastcodec.py, fastcodec.log, codec.py, REPORT.md §A bit string the peer can actually send.  
**Priority:** high

**THREE-20 | Sharp parity-to-full refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM public N unit records, sender retains full counts. Worst label count (s+1)^(4−r)(s+2)^r for floor(N/2)=4s+r, 0≤r<4. All successive patches decoded through N=6. No control_outcome returned.  
**Artifacts:** census.md §Worst-case refinement, patch.py, patch.csv.  
**Priority:** high

**THREE-30 | Action feature rank**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM four R masses and two even contrasts on each parity. THREE_DECISION12 returned EXACT_RANK 12. Integer comparison 61^61>32^64 holds. No control_outcome returned.  
**Artifacts:** decision_rank.py, decision_rank.log, decision_rank.json, decision_rank.submitted.json, decision_rank.admission, decision_rank.show, decision_rank.full.json, key THREE_DECISION12.  
**Priority:** high

**THREE-33 | Three-bit policy execution**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-32 witness. Code labels 000,001,010,101,100,011,000 suffice. After both parity types the effective exponents 0,1,0,0 agree across witnesses and all 28 direct blocks. Contradictory report rejected locally, no control_outcome returned.  
**Artifacts:** policycode.py, policycode.log, branch_inputs.json, branch.full.json, THREE_POLICY6, REPORT.md §Executable three-bit policy.  
**Priority:** high

**THREE-07 | Signed permutation recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM mod-four unconditioned ensemble readout costs eleven integer activations. Matched 4096 gate products and 64 weighted suffixes. Single histories require 16 distinct deterministic states by (c,c+b). No control_outcome returned.  
**Artifacts:** stream.py, stream.log, phase.py, ducklocal/calculator/samcalc_v3_0.py, REPORT.md §A runnable recurrent layer.  
**Priority:** high

**THREE-12 | Distinct-state obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Local subset search through eight found no R vs RR reversal. For distinct (b,c) states with unit masses each even R bin has ≤2 preimages, preventing strict reversal under THREE-10 assumptions for every size. Multiplicity bypasses it. No control_outcome returned.  
**Artifacts:** twin2.py, twin2.log, parity.py, REPORT.md §§Why the first searches missed it and Six records are necessary for strict reversal.  
**Priority:** high

**THREE-14 | Incorrect follow-up kept ambiguity**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local observation in case 2. Correct c route, chose zero-entropy amber over blue, answer retained (0,0) and (0,1). No control_outcome returned.  
**Artifacts:** trial/2/{handoff,sensor,answer,reader/receipt,observer/input,observer/action,observer/call}.json, scores.json, THREE-13.  
**Priority:** high

**THREE-16 | Words versus withheld**  
**Status:** Unconditional  
**Summary & key equation(s):** Local fresh Qwen redecisions. Positive/zero yielded 4/4, withheld yielded second option every time and 2/4. Each used 164+4 tokens. No control_outcome returned.  
**Artifacts:** ablate.py, ablate_score.py, ablation.log, ablation.summary, ablation/{words,blind}{0..3}/{input,call,action}.json, REPORT.md §What changed the model decision?  
**Priority:** high

**THREE-22 | Conditional patch fixture**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM E_0 and E_1, eight crossed fixtures. All 16 possible state choices matched direct word counting. A remote report leaves (3,1,1,1) and (2,1,2,1) for both, a local report implements THREE-09. No control_outcome returned.  
**Artifacts:** relay.py, relay_check.py, relay_fixtures.log, relay.freeze.sha256, patch.py, patched_relay.py, test_patch_relay.py, test_patch.log, patch.freeze.sha256, REPORT.md §A peer can ask for one bit after reading the question.  
**Priority:** high

**THREE-28 | Offline replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Local replay of THREE-27 with recorded role choices. SAMcalc reconstructed forecasts, conditional patches, registered histogram inputs, readings and counts on eight cases. No new model or engine calls. No control_outcome returned.  
**Artifacts:** replay.py, replay.log, source_live/{0..7}/fixture.json, THREE-27 source files, native_ledger.json records 8–15 including THREE_SRC_{0..7}_{R,RR} return paths.  
**Priority:** high

**THREE-37 | Noisy linear memory cost**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM symmetric parity sensor arbitrary positive weights, both weighted branches and all suffix histograms requested. Binary mixing determinant 2q−1 retains dimension 12 above 1/2, drops to 11 at 1/2.  
**Artifacts:** REPORT.md §When should a noisy observation change the choice?, noise.py, THREE-05.  
**Priority:** high

**THREE-38 | Six decimals erase the decision**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local rendering of THREE_NOISE adjacent endpoints gave four identical 1.228886 values. Stable distinct display took 12 and 13 decimal places, centering preserved order in piconats. Touching interval test rejected. No control_outcome returned.  
**Artifacts:** display.py, display.log, verify_noise.py, noise_inputs.json, noise.full.json, THREE_NOISE, REPORT.md §A precision loss at the model interface, outbox.jsonl.  
**Priority:** high

**THREE-47 | Live collision under rounding**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local six-decimal rendering made two distinct entropy-ordering prompts identical. Qwen chose R twice (1/2). No control_outcome returned.  
**Artifacts:** THREE-46 scripts and summaries, precision/coarse{0,1}/{input,call,action,evidence}.json, THREE_NOISE noise.full.json, REPORT.md §Live precision comparison.  
**Priority:** high

**THREE-01 | Binary entropy calibrations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM GEN5_ENTROPY at 128 bits gives certified natural-log intervals enclosing ln 2 and 0 for counts (1,1) and (2,0). No control_outcome returned.  
**Artifacts:** bridge.py, measurements/{THREE_BALANCED,THREE_FIXED}/{task.json,task.submitted.json,admission.txt,return.json,full.json,message.json}, keys THREE_BALANCED and THREE_FIXED.  
**Priority:** high

**THREE-11 | Reflected probes tie**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local search through size eight did not separate R and RRR by entropy. SAM identity c+3b=2y−(c+b) mod four under c parity y proves a tie for every distribution. No control_outcome returned.  
**Artifacts:** twins.py, twins.log, parity.py, REPORT.md §Why the first searches missed it.  
**Priority:** medium

**THREE-17 | Direct decimal comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM fresh Qwen redecision on four saved measurements with direct larger entropy question. 4/4, 224+4 tokens, 19.65 s. No control_outcome returned.  
**Artifacts:** ablate.py, ablate_score.py, ablation.log, ablation.summary, ablation/direct{0..3}/{input,call,action}.json.  
**Priority:** medium

**THREE-24 | First family and equal entropy**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local first family at N=290 produced only three policy pairs for each tested threshold. The two multinomial count products for (108,1,4,32) and (81,64) coincide, giving equal Shannon entropy. No control_outcome returned.  
**Artifacts:** actions.py, actions.log, direct.py, REPORT.md §Choosing an action costs less than reconstructing a forecast, repaired by THREE-23.  
**Priority:** medium

**THREE-02 | Display recovery**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local parsing failed on truncated full and footered default displays. First-object parsing recovered both. No control_outcome returned.  
**Artifacts:** bridge_initial.py, bridge.py, measurements/{THREE_BALANCED,THREE_FIXED}/{truncated.json,footer.json,full.json}, keys THREE_BALANCED and THREE_FIXED.  
**Priority:** low

**THREE-41 | Portable preflight**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM local packaging. 809 bundled files plus internal SHA list, unpack verification and saved two-case arithmetic replay succeeded. No control_outcome returned.  
**Artifacts:** README.md, bundle.py, package_check.py, demo_preflight.zip, preflight.log.  
**Priority:** low

**THREE-44 | Recovery paths and unused pilot**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local wrapper in repository pointed to a missing capability_menu.py and installed root lacked its own wrapper. Installed CURRENT_REVISION/capability_menu.py --context Duck and sam duck capabilities returned the 254-name menu. An alternative decimal redecision harness was drafted and left unexecuted. No control_outcome returned.  
**Artifacts:** REPORT.md §Reading ordered signals through exact phase memory, READING_NOTES.md, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md, redecide.py.  
**Priority:** low

**THREE-45 | Return inventory correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** First local accounting script iterated dictionary keys instead of values while printing status, raising TypeError. Corrected script found 61 native COMPLETED returns, no control_outcome returned. Pre-transfer count 64 local calls.  
**Artifacts:** audit_first.py, audit.py, audit_pre.log, myreturns.txt, receipts.json, model_calls.json.  
**Priority:** low

**THREE-54 | Index reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** Local evidence inventory. The first file scanner skipped brace lists with several complete basenames. Matching those lists explicitly resolves the task and admission files. No control_outcome returned.  
**Artifacts:** index_check.py, evidence_map.json, RESULTS_INDEX.md, audit_final.log, index_final.log.  
**Priority:** low
