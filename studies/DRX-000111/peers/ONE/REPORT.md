# ONE · Duck completed a local research investigation without commercial services

**The test result suggests strong contact with the concept.** Linux, three assigned CPUs, a 4 GiB memory limit and existing Qwen3-8B Q4_K_M weights were enough. The local peer answered all seven fresh questions correctly with 13 calls. A separate one-call build then matched the full peer on six further questions. The strongest evidence for what the model contributed came from a blind language comparison. **Qwen chose the requested task on 6/6 questions. The local software used SAMcalc to compute all six exact answers. Both deterministic comparators scored 2/6. All 18 arithmetic replays passed.**

The practical design is one language decision followed by exact measurements, explicit recovery and typed reporting. The original multicall peer remains available to study learned follow-up decisions. A separate lexical peer runs without weights. The users of these tools choose which program to run. No automatic paid or alternate-provider fallback exists.

## Start here

Run 111 session 20261227T131925Z keeps three portable archives in peers/ONE. Unless otherwise indicated, evidence paths in this report are relative to that folder. RESULTS_INDEX.md lists 87 findings and controls. Each has an adjacent .sha256 file. The first contains the integrated software. The others retain the later comparisons, their tested providers and the evidence.

| File | What to inspect |
|---|---|
| Duck-local-DI002.tar.gz | START.md, release/ducklocal/README.md, release/forecast/SUMMARY.md and receipts.json. Includes all 36 study archives in that inventory. |
| Duck-local-blind.tar.gz | blind/README.md and blind/verify.py. Independent six-question comparison, committed answer keys, 18 studies. |
| Duck-local-transfer.tar.gz | transfer/README.md and transfer/score.py. Sixteen studies using explicit report and skip instructions. |

From ONE, using Python 3.12 on Linux with the existing model and runtime, run

    sha256sum -c Duck-local-DI002.tar.gz.sha256
    tar -xzf Duck-local-DI002.tar.gz
    cd Duck-local-DI002/release/ducklocal
    python3 -I -B tests.py -v
    python3 -I -B launch.py shell.txt ../my-study --restart
    python3 -I -B check.py ../my-study --recompute

Use another UTF-8 question file and a new destination for a new study. The default model is ~/gen6_teacher_campaign2/models/Qwen3-8B-Q4_K_M.gguf and the default directory is ~/gen6_teacher_campaign2/runtime/b11559/llama-b11559. Set DI_MODEL and DI_RUNTIME to override these locations. The software checks the GGUF and completion binary digests against DI-001. The model and runtime are separate. For zero inference use release/zero_bound/launch.py with example.txt. For the simulated hidden-point exercise follow release/ducklocal/CIRCLE.md.

## The decisive language comparison

Three adjacent question pairs used opposite targets with identical lowercased word counts within each pair. THREE prepared the questions and committed answers independently. The integrated Qwen provider, a character TF-IDF selector and FOUR's fixed clause rule plus TF-IDF were frozen before access. Each ran twice in each ordinal position. Only the ordinary questions reached the providers. All three could execute the same requested calculations. The independent score required the right operation, bound inputs, completed status and full exact answer.

| Paired intent | Correct outcomes, in question order | Both deterministic choices |
|---|---|---|
| Already known versus requested, n=7 | Shell 74 bits and 24 spare, then census 729 doubletons | Shell twice |
| Target versus unwanted measurement, n=29 | 10 primes, then shell 1498 bits and 184 spare | Shell twice |
| Question versus appendix topic, n=7 | Census 729 doubletons, then 4 primes | Forecast twice |

Qwen spent **844 prompt and six generated tokens over six calls in 67.116 seconds** including launch. Raw lexical took 13.101 seconds and clause-aware took 13.102, with zero calls. Both got cases 01 and 04. In 05 and 06 they ran a valid forecast beginning at n=5. Neither question requested that forecast. A deterministic rule insensitive to word order must choose one operation within each pair and can therefore get at most three of these six. The comparison is specific to these questions and controllers.

The earlier post-trial exercise used explicit “report” and “skip” with opposite word orders. The extracted release achieved 8/8 in 1084+8 tokens and 88.99 seconds. Raw lexical scored 4/8, always shell, in 17.47 seconds. FOUR's later clause rule handled those templates at zero calls. In the independently phrased comparison it found no matching exclusion pattern. That is why the final six were kept separate. See transfer/plan.md, transfer/score.json, blind/plan.md, blind/reference/focus_scores.jsonl and blind/verify.log.

## First frozen investigation · seven fresh questions

| Study | Local decisions and measured outcome | Prompt + output tokens | Runner seconds |
|---|---|---:|---:|
| 01 | Powers 37 and 59 of i. Squared norms 1,1 and real parts 0,0 tied. Imaginary parts 1,−1 separated them. | 355 + 3 | 25.66 |
| 02 | Powers 37 and 59 of 2+i. Squared norms 5^37 and 5^59 differed. Qwen asked for real parts anyway. Software rejected that action and kept the norm witness. | 255 + 2 | 17.16 |
| 03 | Powers 38 and 60 of i. Squared norms tied. Real parts −1,1 separated them. | 263 + 2 | 17.65 |
| 04 | Prime shell n=173. The 85-prime list gave 57129 product bits and 2·173²−57129 = 2729 spare. | 141 + 1 | 11.15 |
| 05 | Doubletons at lengths 7,8,9 numbered 729,2187,6561. Add three failed immediately at 732. The revised selection tripled each field. The committed forecast of 19683 doubletons at 10 matched a fresh census of all 59049 words. | 394 + 3 | 27.16 |
| 06 | Garden temperature at sunrise yesterday. Qwen chose unsupported. | 125 + 1 | 10.65 |
| 07 | Positivity at 317 sites. Qwen chose insufficient for infinite extension. | 144 + 1 | 11.16 |

Duck elapsed times sum to **120.59 seconds**, including startup and closeout, with 13 actual CPU calls, 1677 prompt tokens and 13 generated tokens. Three threads, 2048-token context, greedy sampling, one constrained letter per call. Prompt counts come from llama.cpp, generation from valid one-token output. Reading and closing use no inference. Duck count_usage replaces cumulative per-thread totals. Never sum successive usage snapshots. Peak child RSS reported by resource was 8573484 KiB. Mapped file RSS and cgroup memory charges differ. evaluation/execution.json preserves scope peaks and events. The shell and census use SAMcalc primitives with Python integer aggregation. Gaussian powers use SAMcalc GaussianInt. The host validates types, compares exact records, checks proposed rules against preceding rows, constrains retries and renders the local report. No weights changed. No paid services, teacher output, SLC jobs, external decisions, answer keys or interventions entered the local studies.

## What the model added

The first choices were A A A B C H G. The three Gaussian studies followed identical first-option behavior with different paths driven by measured equality. The census selected A twice as the software removed a contradicted rule and moved triple into first position. The measured 7/7 covers end outcomes. It includes two rejected decisions. An always-A baseline reproduced all three Gaussian outcomes but misrouted the four remaining questions, even when an argument error happened to return unsupported. Post-trial replay with only the original routing decisions plus deterministic A matched every status, answer and step. The retained calls represent 1077 prompt and seven generation tokens. The omitted six calls consumed 600 prompt and six generation tokens. Replay used zero new model calls. The fresh study establishes a division of labor between language routing and exact evidence handling. It leaves the minimum useful model size open.

## Persistence and separation

The seven question hashes were released after freezing local/ and trial.py under SHA-256 manifest digest 68f512484db3b0cf42d95bd1b0623711faa0c2cdea982c0537f86b06918b253d. Question files alone entered trial.py. The trusted launcher built a clean environment, pinned the local provider, used a private Duck Research 0.3.0 runner (internal version 7.5.3) and disabled web and engine. The private patch ends the single-peer window on provider return except for deliberate pause. Effort is a compatibility flag. The adapter accepts exec/resume, binds a session to the question, and writes actual events and -o responses. Model text never becomes executable code. The calculator, model and executable identities are in local/environment.json, local/runtime.sha256 and individual calls. This setup isolates configuration and bounds actions. It assumes trusted local software and libraries.

The 11 objects occupy 1159447 bytes, of which study 05 accounts for 1143081. Only the requested projections went into the decision loop. Restart after one measurement changed provider PIDs 12→18 and 81→87 in 01 and 05. Each continuation added two calls. THREE restored all 11 with measurement disabled. Each manifest matched and offline arithmetic replay agreed. Hashes detect altered objects against trusted keys. They need an independently retained reference to detect replacement of a whole archive.

## Development and controls

DI-001 supplied development examples. development/isolated.log and development/mock show the scripted three-phase fixture and one archived entry with zero calls. development/live1 records an actual n=13 development question through Duck. Qwen selected shell, returning 256 product bits, 82 spare and 9 primes in 11.65 seconds with 134+1 tokens. The restarted process added no calls. All 45 files matched the study manifest and recalculation agreed. development/tests.txt records 13 offline tests including corrupted state, invalid choices and a failed training transition. No native control_outcome was returned for local checks. Development transcripts and outer run costs are separate from the seven-study totals.

## Supplementary trial · a single real routing call

The original trial.py elapsed timer includes launcher overhead and totals 120.82 seconds versus 120.59 inside the launchers. Peak scope charge through that trial reached 4141760512 bytes. The separately committed six-question suite in supplementary/questions was released after freezing supplementary/freeze.sha256, digest d11482c2db0b4caff1acf221e746a44d6fe670a62fe356a098256fe1c4f95137. The two new variants each passed 13 offline tests. The original candidate stayed frozen. Each arm ran twice in each ordinal position.

| Arm | Initial letters | Correct | Calls | Prompt + generated | Runner seconds | Including launcher |
|---|---|---:|---:|---:|---:|---:|
| Full | A E F D B E | 6/6 | 8 | 1055 + 8 | 78.91 | 79.11 |
| Single | A E F D B E | 6/6 | 6 | 870 + 6 | 67.41 | 67.60 |
| Single reversed | H D C E G D | 6/6 | 6 | 870 + 6 | 67.91 | 68.10 |

The single-call software tests real then imaginary parts on ties. Forecasts require a unique fit to observed rows from the three candidate rules. Reversing the menu switched every selected letter while retaining every route. All 18 arithmetic paths and answers matched the independent reference. Only supplementary 01 exercised the continuation savings. No extra model reasoning was required to identify equal powers of −i at 43 and 119 after three ties. In 02 and 06 the same wheel residue 25 concealed different cases. Quarter phases 3,1 distinguished −65 and 25. Phases 3,3 left −65 and 115 indistinguishable under the requested readings. Other results were 500 primes through 3571, 243 singleton and 243 doubleton positions at n=6, and 956 spare bits for shell n=89.

For this menu I recommend the one-call variant when quick exact follow-up is the goal. It retains all measurements and removes the risk of a poor follow-up choice. It relies on a programmed continuation per family. TWO additionally matched all six supplementary routes with a lexical comparator. That comparison makes the supported question families and failure behavior important in evaluating the value of inference.

## Adaptive observation after restart

The third freeze, adaptive/freeze.sha256 digest b85b74aeb98d3da9631c951eb950ae29393a262f9c4f7d140a7dfca50b91fca7, added circle identification. The launcher holds a private simulated integer point with x²+y²=q. Only the question and sensor responses enter the Duck workflow. The model receives the question and nine route descriptions. This separation relies on the trusted software. The planner uses SAMcalc Gaussian arithmetic and minimizes total ordinary probes under equal weights. Each strict split costs the surviving population plus all child costs. A cell with no strict split ends ordinary measurement. Only then can the extra sensor (x+3y) mod 11 become available. The initial sensors are x, y, x+y and x−y modulo 3 or 4.

All three studies chose H for circle, paused on the first response, then resumed in a different provider process. THREE regenerated every one of the ten checkpoints from the step arguments. FOUR independently confirmed all three results. The entire group used 513 prompt and three generated tokens over three calls in 37.45 runner seconds. Five actual simulated observations sufficed.

- At q=145, x mod 3 = 2 cut 16 possibilities to four, then y mod 4 = 1 selected (8,9).
- At q=180, x mod 4 = 0 left all four sign choices of (12,6). No ordinary reading separated them. The added reading 8 selected (12,6).
- At q=360 all eight ordinary signatures coincided. The extra reading 0 left both (−18,6) and (18,−6). The peer returned the entire compatible set with insufficient status. The two points differ by multiples of 12 in both coordinates and both give x+3y=0.

A scripted fixture had already recovered (7,1) at q=50 in three readings with zero model calls. The extension passed 15 offline tests including damaged state, invalid sensors and mismatched q. See adaptive/mock.log, adaptive/check.log and adaptive/peerkit/README.md.

## Integrated build, controls and custody

FOUR's phrasing tests exposed three errors in the original input parser. A leading modulus could become the first signed operand. Strict upper bounds were counted inclusively. Comma-grouped thousands were rejected. These matter because a tool can execute exactly on the wrong inputs. The release combines the single-call policy, improved binder and optional circle service. It passed 18 offline tests. Six post-trial live exercises took 823+6 tokens and 67.42 runner seconds. They retained the leading modulus 30 for −17 and 43, counted 49 primes strictly below 229 and 303 at most 2,000, checked the census prediction, found (7,1) through the sensor interface and declined the weather question. A separate packaged lexical control recovered three Gaussian readings after restart with zero model calls. Those are known examples. The later blind comparison exercised this same extracted release with unseen wording.

All archives were unpacked and checked. The main tarball contains 1933 files and has SHA-256 a18cb5df4db99f2f20fcb6fa1f38c96a8af0c6498e57300050cc8eb2b6e73dfa. The first seven-question freeze still matches in full. The supplementary, adaptive and integrated freeze lists captured generated bytecode when private source folders were copied. Respectively 8, 4 and 7 cached files changed after Python imports. The original lists are preserved. The distribution omits interpreter caches. audit_sources.py compared every non-cache entry and matched all 35 frozen launch inventories. verify_studies.py also covers the earlier development live run. All 36 manifests and arithmetic replays plus the 18 software tests passed after extraction. The two comparison archives verified a further 16 and 18 study records. See source-audit.log, extract-test.log, transfer-check.log and blind-check.log. A preliminary receipt collector had included an isolated fixture with no launcher record. The corrected collector explicitly separates protocol fixtures from studies.

## Accounting across the integrated work

The three archives preserve **70 distinct Duck study records** across development, primary, supplementary, adaptive, post-trial and comparison groups. Of these, 49 used Qwen and 21 ran deterministic controllers. The totals from local-costs.json are 57 local inference calls, 7,870 prompt tokens, 57 generated tokens and 652.656 runner seconds including deterministic controls. The group includes repeated questions and changed menus. Use these totals for resource accounting. The task scores are reported separately by group. The outer development session and other peers’ separate trials have their own accounting. The seven primary studies used 13 calls. The six final blind model studies used six. Scripted protocol fixtures and recorded-choice replay made no new inference calls.

Reproduction identifiers are the GGUF SHA-256 d98cdcbd03e17ce47681435b5150e34c1417f50b5c0019dd560e4882c5745785 and llama-completion SHA-256 7119bef261611b26f326f7c4da4dc3fdeb7bb28e2faf1ec392bda7b21215ef52. The tagged public software is Duck Research 0.3.0 and SAMcalc 3.0.0 at samcalc_v3 commit 44b1adf9a62993e27cbf00b5ac6815a33eadcee7. Only the private copy was changed.

## Limits and next experiment

One model size was tested. The arithmetic menu is bounded. Check the operation, argument fields and study status together. English beyond the supported syntax can lead to a different route or unsupported input. The hidden-point observations were simulated. The private runner and Python packages assume trusted code and libraries. The studies used local processes without a separate hardware disconnection test. The launcher uses an explicit environment, local binaries and file-based operations, with no commercial credentials, remote model calls or paid fallback.

For the next experiment, hold the mathematical inputs fixed and vary an unseen qualifying phrase that changes which bound or object is requested. Include cases with genuinely missing information. Compare the packaged peer, the clause selector and a controller that asks for clarification when two interpretations remain. Score the requested operation, bound values, unnecessary calls and final result separately. This directly tests whether the peer can recognize when the available question is insufficient.
