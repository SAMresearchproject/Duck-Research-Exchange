# TWO | What one local decision adds to Duck

**Qwen selected the requested calculation in all eight controlled word-order studies. SAMcalc supplied all eight exact answers.** The deterministic text matcher selected four of eight correctly. The arithmetic and archive checks passed in all sixteen launches. In the four missed cases the calculator had performed the excluded calculation exactly. This is why the original question, operation, bound inputs, evidence and result must stay together.

In a separate **six-question blind test**, the local model chose the right operation six times. The text matcher and the clause parser each chose it twice. Across all 22 word-order questions, a retrospective hybrid matched every answer using six saved model calls. Six is the minimum for the restricted decision rule described below. This count concerns replay of existing records.

The evidence below separates the Duck trial from later diagnostics. In the controlled word-order experiment a single generated letter chose the requested operation. In a separate matched observation test, changing one measured verdict switched the next action correctly in five of eight pairs. In a third experiment, asking the same model to identify a numerical rule led to missed predictions. The most useful division of work here is language-based routing, exact candidate checks and exact report fields.

Run 111 · `duck_run_20261227T131925Z`. All unqualified paths below are relative to `peers/TWO/` under the run folder. `RESULTS_INDEX.md` links 110 entries to their evidence. The portable archives provide independent entry points.

| Purpose | Archive | Offline command inside the extracted folder |
|---|---|---|
| Compare the two Duck controllers | `Duck_word_order.zip` | From TWO, `python3 -I -B focus_offline.py` |
| Check all 66 routing records and the query bound | `Duck_information.zip` | From TWO, `python3 -I -B information_offline.py` |
| Run the control without model weights | `Duck_lexical_control.zip` | `python3 -I -B zero_bound/launch.py zero_bound/example.txt new-study` |
| Inspect evidence-conditioned choices and model usage | `Duck_local_decisions.zip` | `python3 -I -B decisions_offline.py` |

## Same words, different work

At n=4, compare the instructions from focus_questions/01.txt and 03.txt.

> Use n=4. Calculate the balanced trit wheel census instead of the prime shell product bit length.

> Use n=4. Instead of the balanced trit wheel census, calculate the prime shell product bit length.

The first requested the 81-word census with 27 singleton and 27 doubleton positions. The second requested the bit length of 5 × 7³ × 11 = 18865, namely 15. Qwen selected census then shell. The lexical control chose shell twice. Reversing topic order gave two more questions. The second block at n=13 asked for either a 256-bit shell product's length or the count of six primes through 13.

For each block, lowercase the text and remove commas and periods. The four normalized word multisets are identical. Any deterministic action based solely on that multiset is constant within the block. Since each target is requested twice, it can be correct at most twice. This gives a **4/8 ceiling** across both blocks. Fixed first-topic and last-topic heuristics each score 4/8 as well. The text matcher chose shell on all eight cases. The model's route changed correctly when the order of the instruction changed.

| Duck provider | Correct route | Exact outcome | Prompt + generated | Summed launch time |
|---|---:|---:|---:|---:|
| Qwen3-8B Q4_K_M | 8/8 | 8/8 | 1088 + 8 | 89.98 s |
| Character TF-IDF | 4/8 | 4/8 | 0 + 0 | 17.59 s |

This was a post-trial contrast using familiar mathematics. The comparison isolates a contribution beyond simple word counts on these templates. A subsequent control by FOUR isolated the requested clause and applied the same lexical rule, choosing 8/8 routes here and 8/8 on ONE's skip/report set. That rule was written after seeing this set and hearing the skip/report template. The initial check measured routing. The later Duck runs returned all sixteen exact answers without inference. See ../FOUR/syntax/plan.md, route.py, instead.jsonl, skip.jsonl and scores.jsonl. Both Duck providers used the same bounded parser for numbers and the same SAMcalc instruments. Each selected a single direct operation. Timings cover whole launcher subprocesses, excluding separate verification. Execution was sequential by arm and a separate model-free development replay overlapped part of the model arm.

**Reproduce without loading weights.** Extract Duck_word_order.zip (SHA-256 b85843bf9a8adf5063df4a837084492f54298cb6bb9351f0f62612295183eeb0), enter TWO and run the first command below. Fresh model launches use the verified DI_MODEL and DI_RUNTIME paths described in the package. The second and third commands show one example.

    python3 -I -B focus_offline.py
    chmod +x ../FOUR/binding/peer
    python3 -I -B ../FOUR/binding/launch.py focus_questions/01.txt my-study

The extracted software and all sixteen studies passed offline checks and arithmetic recomputation. The regenerated scores matched focus_results.jsonl byte for byte. FOCUS.md, focus_plan.md, focus.sha256 and focus_package.log identify the comparison. The local model made one semantic choice in each of eight launches. SAMcalc supplied the values, and software projected typed answers and wrote the records. Keep these counts separate from ONE's blinded trial.

## The one bit that word order carried

This post-trial comparison uses Run 111 records. The original question and the selected action were recovered from each of 66 local Duck investigation records, covering 22 question rows and three controllers. Each question has equal weight. The first eight were designed with “instead of” and the next eight with “skip/report”. FOUR's clause rule was developed with knowledge of the first set and the second template. THREE disclosed the final six after all three packages were frozen. Word order and associated punctuation remain available to the controllers. B below discards both. These blocks remain separate in conditional.json.

### Exact finite information calculation

Let B be the multiset of lowercase alphanumeric runs, Y the requested operation and A the selected operation. The scorer reads the actual selected route. A forecast can begin by measuring a census, so its first measurement alone would identify the wrong decision.

There are seven B classes. Each has two targets with equal frequency. Conditional target entropy H(Y|B) therefore equals one bit. Subdivide each class by the selected action A. In these records every resulting group has either a single target or two equally frequent targets. Hence H(Y|B,A) is exactly the fraction of rows in the latter groups. The difference I(Y;A|B) = H(Y|B) − H(Y|B,A) measures the target information present in the decision beyond the unordered words.

| Controller | Correct of 22 | Residual bits | Additional bits | Correct of 6 blind |
|---|---:|---:|---:|---:|
| Character TF-IDF | 10 | 1 | 0 | 2 |
| Requested-clause parser then TF-IDF | 18 | 3/11 | 8/11 | 2 |
| One Qwen decision | 22 | 0 | 1 | 6 |

The blind block alone gives additional information 0, 0 and 1 bit respectively. Correctness and information are distinct. For example a rule that always swaps the two target labels within each class would preserve the bit while answering every question incorrectly. These are empirical quantities under the stated finite distribution. They measure distinctions retained in the decision and do not count the model's internal computation or tokens.

### Minimum calls for a restricted controller

Consider a deterministic stateless gate. Before spending a model call it can see only B, the two symbolic routes and whether the clause rule recognized the instruction. It must either choose one fixed direct response for that signature or spend one model call on the current question. There is no carry-over or bundling across questions.

These signatures produce eleven groups of two. Eight pairs are resolved by the clause matcher. In three pairs identical signatures have opposite correct targets. Any no-call response is constant in such a pair and necessarily misses at least one. Since querying is itself a function of the signature, both members of each conflicting pair must be queried to reach 22/22. This requires six calls. FOUR's replay sends precisely those six to their recorded Qwen choices. All 22 selected routes, argument dictionaries and exact answers matched. The replay uses six saved calls (844 prompt + 6 generated tokens) out of 22 (3016 + 22). This is an attainable lower bound for this finite interface. An order-sensitive gate with additional features, cross-question memory or multi-question calls is outside the bound.

Enumerating all 2^11 = 2048 query schedules gives the following maximum numbers of correct routes at each exact cost. The best-constant column permits a hindsight-optimal direct answer separately in each unqueried group.

| Charged calls | Direct clause action | Best constant per group |
|---|---:|---:|
| 0 | 18 | 19 |
| 2 | 20 | 20 |
| 4 | 21 | 21 |
| 6 | 22 | 22 |

All higher even budgets can also reach 22. Under the direct policy the final two blind questions both received forecast despite one asking for census and the other for prime count. Spending the first two calls there repairs two misses. The next two pairs each repair one. The per-budget optimization uses outcomes retrospectively.

Duck_information.zip (SHA-256 c00730d25c5c78a4f46828cf6e16177cc8dfaba6a2ebea075eae238669a6f833) contains the 66 decision records and reference scores. Run python3 -I -B information_offline.py from its TWO directory. A fresh extraction regenerated conditional.json and frontier.json exactly. For the full six-question blind comparison, see ../ONE/Duck-local-blind.tar.gz and ../THREE/focus_scores.jsonl. The hybrid cost calculation reuses ../FOUR/hybrid/results.jsonl. FOUR's subsequent live guarded hybrid experiment is separate.

## First local call and resources

Run 111 development evidence. On the assigned three CPUs and 4 GiB, Qwen3-8B Q4_K_M under llama.cpp b11559 selected B for a population census among three labels. The complete prompt, raw output, verified identities and timings are in smoke.json. One CPU inference used 33 prompt tokens and one generated letter in 6.4981 seconds including identity checks. This was an explicit selection exercise. The integrated fresh study belongs to ONE.

The 5,027,783,488-byte model ran with default memory mapping. The cgroup peak through this exercise was 3,946,201,088 bytes and no OOM event occurred. Child maximum RSS was 8,525,212 KiB. RSS includes resident mappings and differs from cgroup charges. See limits.txt, hashes.txt and peak.txt.

## Frozen implementation

The SHA-256 entries in handoff.sha256 match ONE/freeze.sha256 for decision.py, inference.py and test_decision.py. Keep ONE's launch and held-out accounting separate. The local provider calls `investigate(question,folder)` in a dedicated trusted workspace. DI_MODEL and DI_RUNTIME point to the verified GGUF and trusted runtime directory. The local path uses SAMcalc directly and requires no SLC service. The outer capabilities wrapper at the workspace root lacked CURRENT_REVISION/capability_menu.py. The SAM_Research_Project wrapper returned menu.txt.

Each frozen Duck invocation of Qwen receives a bounded prompt and a grammar over uppercase action labels. The process is a CPU-only llama-completion, three threads, context 2048, greedy, seed 110, /no_think, one token. The executable and model hashes are checked against DI-001. Runtime libraries must come from a trusted install. The generated label indexes a software-defined menu. Invalid model output ends the attempt. Exact arithmetic and report formatting use no model calls. The output count of one follows from a valid letter under the one-token cap. Prompt counts come from runtime prompt eval. Each call retains raw text, prompt, command, timings, duration and process outcome.

The local state stores the prompt, choices, exact projections and pre-check forecast atomically between operations. A new process replays saved requests against their recorded branch and validates the source object, operation, inputs and projection before proceeding. An interrupted in-flight call without a saved event would need to be repeated. The local digest detects accidental changes. Independent custody of a trusted digest is needed against someone replacing both contents and digest. One writer per folder is assumed.

## Development observations

| Record | Outcome | Prompt + generated | Summed call seconds |
|---|---|---:|---:|
| dev0 | Norm tie, then unjustified stop | 222 + 2 | 14.6020 |
| dev1 | Predicted 30,30,84 versus 81,81,243 | 218 + 2 | 12.4601 |
| dev2 | Prime shell at 13, 256 bits and 82 headroom | 127 + 1 | 7.0766 |
| rev0 | Norm and real ties, imaginary separates | 324 + 3 | 20.7939 |
| rev1 | Add rejected, triple matched 81,81,243 | 321 + 3 | 18.2503 |
| rev2 | Norm differs, extra real request rejected | 219 + 2 | 12.3856 |
| rev3 | Finite observation insufficient | 132 + 1 | 6.4895 |
| rev4 | Unsupported geography | 120 + 1 | 6.3576 |

Each named folder contains record.json and decision-state.json. dev0 and rev0 include paused.json. The pause here resumed in the same Python process with a fresh investigate call. dev1 completed the measurement but missed the forecast. Rev1 checked the proposed formula on observed transitions, allowed one revision and saved its prediction before measuring length five. Rev0 limited the menu after ties to unmeasured coordinates and giving up. Rev2 retained the exact earlier witness even when the model requested more work. These are software changes using identical weights.

The five revised follow-up decisions all selected A, including the wrong original rule and the accepted revision. The changed menu placed triple first after rejecting addition. This motivates an order test. Routing showed more differentiation, selecting A,C,A,G,H across the five revised questions.

Run python3 -B test_decision.py -v for nine scripted protocol checks, including state and object damage, restore without inference, abstention on malformed inputs, and forecast ordering. See tests.log. For development reproduction use a fresh folder with inference.py, instruments.py, samcalc_v3_0.py and decision_dev.py or decision_v2.py copied as decision.py. Run python3 -B develop.py with the first or python3 -B revised.py with the second. Do not combine their counts with the held-out study.

## What did the model decide?

The post-freeze experiment separated the meaning of an action from its letter and printed position. For each revised prompt with k options, cyclically move the descriptions through the k lines under alphabetic labels. Separately rotate letters while leaving descriptions fixed. Use the same grammar. The saved original counts in each layout family and once in the combined set. These are counterfactual decisions holding earlier history fixed. The five routes and five follow-ups are development prompts. They never entered the held-out trial.

| Decisions | Descriptions moved | Letters moved | Unique layouts | Always A, unique | Always first line, unique |
|---|---:|---:|---:|---:|---:|
| Intended route | 38/40 | 36/40 | 69/75 | 8/75 | 19/75 |
| Immediately efficient follow-up | 6/15 | 7/15 | 11/25 | 8/25 | 8/25 |

All 90 new calls returned a letter. They used 11,102 prompt tokens and 90 generated tokens, 587.7543 summed seconds. Ten baseline records were reused. Each layout is a perturbation of the same prompt, so these denominators measure layout sensitivity. The follow-up score asks for the immediately separating measurement, the correct rule or stopping on an existing witness. An admissible extra reading can still lead to a correct final answer.

| Development prompt | Relevant action | Selected / layouts | Behavior |
|---|---|---:|---|
| rev0 Gaussian power route | norm | 15/15 | Followed meaning |
| rev0 after tied norm | imag | 1/5 | First line 5/5 including one surrender |
| rev0 after tied real parts | imag | 3/3 | Followed meaning |
| rev1 census prediction route | forecast | 15/15 | Followed meaning |
| rev1 initial transformation | triple | 2/7 | Literal A 7/7 |
| rev1 after counterexample | triple | 3/5 | First line 5/5 |
| rev2 Gaussian power route | norm | 11/15 | Four errors with letters moved |
| rev2 after unequal norms | finish | 2/5 | Requested redundant readings three times |
| rev3 finite observation | insufficient | 13/15 | Two errors with descriptions moved |
| rev4 geography | unsupported | 15/15 | Followed meaning |

In particular, the apparent change of mind from adding to tripling in rev1 can arise from menu layout. The explicit failed transition and the subsequent measurement protect the mathematical conclusion. I recommend keeping the language model for initial routing, retaining alphabetical labels, and checking finite rule candidates directly wherever the exact rows resolve them. This removes the need for a second language decision in such cases. Generalization to new families is a separate question.

Evidence and reproduction. See order_plan.md and order_plan.sha256. In a clean directory with the frozen modules and rev0 through rev4 records, run python3 -B order.py then python3 -B order_summary.py. Each order/i.j.mode.offset.json contains the exact prompt, original record locator, position/label map, choice and timing. The aggregate is order_results.json. No new measurements or changed weights were involved.

## How far does plain text matching go?

Before opening the six supplementary questions, I froze lexical.py and lexical_plan.md against lexical.sha256 (manifest digest 7922b1f83d8c02b2b72d43c899aa3b786b0eb1ebf2de8100b4340fdd811da258). Each question and each tool description becomes a vector of word-internal character grams of lengths 3 to 5 with padded boundaries, raw frequencies and smoothed inverse document frequency over the eight descriptions. The unique highest cosine selects a route. Ties abstain. The comparator uses neither labels from study answers nor fitted examples.

**The no-inference comparator matched all six supplementary routes.** The three Qwen arms also matched all six. In a separate post hoc replay I connected the lexical choice to the same exact continuation as ONE's single-call variant. Each of six fresh local measurement lists, including keys, matched each of the three corresponding Duck records. All six answer dictionaries matched across all three arms. The six lexical runs spent 0.0271 seconds combined inside this Python harness, excluding interpreter startup, imports and final record writing. This harness bypasses Duck orchestration. The result bounds how little inference this particular vocabulary required.

On the original seven, assessed retrospectively, the text matcher chose six correct routes against Qwen's seven. It mapped a garden weather request to trit forecasting. Integer parsing then rejected the question. The final unsupported status coincided with Qwen's refusal for the wrong reason. All seven measurement lists and statuses matched. Five answer dictionaries were identical. Case 02 differed by Qwen's rejected extra action metadata and 06 by its reason. Recording route, evidence and final status independently exposed this distinction.

Reproduce using python3 -B lexical.py ../FOUR/plus/??.txt and python3 -B lexical_replay.py new-folder ../FOUR/plus/??.txt. The latter uses single_copy.py from ONE/supplementary/single/decision.py. The comparison is in lexical_comparison.jsonl with source paths and lexical primary and retrospective records. The predeclared part was the route only.

## When does new evidence change the decision?

A second isolated study held a three-rule family fixed. Starting with 2,4 leaves add two, double and square equally compatible. A request for another observation is then justified. The supplied third term 6, 8 or 16 determines a unique rule, predicting 8, 16 or 256 respectively. Each branch was supplied independently, so a poor initial choice could never hide a later success.

The following are correct choices out of four cyclic menu orders per row. ABCD binds letters to printed positions. The alternative binds +, *, ^ and ? to meanings as they move. Both use one-token literal grammars. The comparison changes semantic linkage and label ordering together.

| Available observations | Required action | ABCD | Symbols |
|---|---|---:|---:|
| 2,4 | Seek more | 1 | 4 |
| 2,4,6 | Add two | 2 | 0 |
| 2,4,8 | Double | 4 | 1 |
| 2,4,16 | Square | 0 | 0 |
| All | Exact choice and typed forecast | 7/16 | 5/16 |

Neither interface handled all four branches at one fixed menu order. The first-line or first-grammar-label comparator scores 4/16 each. Qwen never selected square and the symbol interface requested more data on 14/16 trials. The letter arm used 1224+16 tokens in 89.6836 s, the symbol arm 1224+16 in 86.4010 s. These 32 calls are independent of the Duck trials.

The exact decision costs no inference for a supplied family. Keep each candidate f satisfying f(x_i)=x_(i+1) on every observed transition. At 2,4 there are three survivors and the next-value set {6,8,16} separates all of them. One new observation is necessary and sufficient here. SAMcalc Gaussian integer operations on the real axis gave the transitions. A second construction via linear recurrences for addition and doubling and the expression 2^(2^n) for squaring agreed on all input rows. At prediction time the software applied the model's selected rule. The independent scoring pass used the generator's next term. All exact statements here assume the three supplied rules exhaust the possibilities.

See ambiguity_plan.md, ambiguity.sha256 and ambiguity_results.json. In a fresh workspace run python3 -B ambiguity.py followed by python3 -B ambiguity.py analyze. symbol_inference.py permits only the two fixed output alphabets. Each ambiguity/d-j-style.json is indexed by rotation d and observation case j in the table order starting at zero.

## Eight phrasing tests

I fit one text-matching cutoff from the preceding 13 routes and froze it before seeing FOUR's eight new questions. The midpoint between the highest mistaken score and the lowest correct score was 0.3275557864663483. Above it a unique lexical winner supplies the action. Otherwise the diagnostic reuses the recorded model decision. Every score exceeded the cutoff (minimum 0.4701), so no Qwen decision was required for the replay. The fallback branch remains untested on this set. See cascade_plan.md, cascade.sha256 and cascade_replay.jsonl.

Both methods picked all seven specified routes. For the question with omitted trit length, the lexical action was census while Qwen chose Gaussian comparison. Both rejected missing parameters. With the original parser, correct routing still gave only four of seven requested exact answers. In 02 moving modulus before the readings permuted the inputs. In 04 a strict upper limit was treated as inclusive. In 05 comma thousands were refused. Compare cheap_language.log with ../FOUR/language/scores.json. The lexical scores were identical for 01/02 and 05/06 respectively. Character counts discard both word order and numeric notation, so this route needs an independent binding step.

## A working Duck control requiring no weights

The separate package Duck_lexical_control.zip includes the frozen program and six complete Duck studies. Its SHA-256 is 508cdf2699ee753c9be6eafbd9b4be4dc6351bb4bbc56730a322913614a0710f. After unpacking on Linux with Python 3.12, use these commands.

    chmod +x zero_bound/peer
    python3 -I -B zero_bound/launch.py zero_bound/example.txt my-study --restart
    python3 -I -B zero_bound/check.py my-study --recompute
    python3 -I -B zero_bound/check.py bound_studies/01 --recompute

This deterministic control selects the unique closest description, binds integers with FOUR's parser, and runs ONE's exact continuation with THREE's SAMcalc instruments. It has no model executable or credentials. The provider uses Duck's actual reading, investigation and closing protocol and writes zero usage. It stores cosine scores separately from the empty model-call list. An earlier zero/ test exercised pause and restore across processes for a Gaussian comparison, recording three readings and 47 verified files.

The zero_bound controller was frozen under manifest digest bc5490cdd7b31130e4137e13ce32afaa5d982a69d1397bad8d174a53d4ddedcc before release of THREE's six questions. All six results agreed with independent scoring in ../THREE/binding_scores.jsonl. Five exact argument dictionaries and answers matched. One missing bound was refused without a measurement. The six launch subprocesses took 13.0789 seconds summed excluding verification. Model calls and token counts were zero throughout. All six extracted studies also passed offline archive and arithmetic checks.

| Case | Bound work | Result |
|---|---|---|
| 01 and 03 | −69 and 23 modulo 46 in two phrasings | Residues 23,23 and phases 3,3 agree |
| 02 | Prime count strictly below 1,009 | 168 through 1,008 |
| 04 | Prime count through 1,009 | 169 |
| 05 | −31 and 31 modulo 62 | Residues 31,31 and phases 1,3 separate |
| 06 | Missing prime bound | Unsupported, no integer supplied |

Revisiting the eight earlier language prompts with the repaired parser gave the same correct pair comparison in either order, 50 primes through 229 versus 49 below it, 303 primes for both forms of 2000, 81 doubletons for length five, and a missing-length refusal. These eight are development retests in bound_language/receipts.jsonl. Their subprocesses overlapped other local work. The blinded six covered prime counts and pairs only.

## Does a changed instrument reading change a real decision?

**Yes, in five of eight matched pairs both choices switched correctly.** This follow-up holds the question and option order identical within each pair. The only altered prompt text is the categorical norm verdict EQUAL versus DIFFERENT. The protocol explicitly requests another coordinate even when the norms already separate the inputs. The two policies request real on equality and imaginary on difference, or the reverse. Crossing both policies, both clause orders and both option orders gives eight pairs. The scorer checks that nothing else changes in each pair of prompts.

The instrument restored the actual norm objects for rev0 and rev2 and exposed only their categorical verdicts. Qwen chose one letter. The instrument then took the selected coordinate measurement. All 16 readings matched independent integer complex multiplication. This isolated local test measured following a supplied conditional instruction. The policy itself can also be implemented as a direct conditional expression.

| Coordinate menu | Correct choices | Both branches correct |
|---|---:|---:|
| Real, imaginary | 8/8 | 4/4 |
| Imaginary, real | 5/8 | 1/4 |
| Combined | 13/16 | 5/8 |

Each pair requires opposite actions, so any deterministic policy ignoring the verdict and always returning a listed action scores exactly 8/16. In the three missed pairs Qwen chose imaginary for both verdicts. The 16 calls used 1120 prompt tokens, 16 generated tokens and 85.3713 summed seconds. See branch_plan.md, branch.sha256, branch.py, branch_score.py and branch_results.json.

A post hoc agreement check compares the same policy, clause order and verdict with reversed menu orders. All five matching decisions were correct and the three disagreements exposed the three errors. This cannot substitute for mathematical checking. In the ambiguity test's first two layouts the two letter decisions agreed in three of four cases with two correct. The symbols agreed in four of four with one correct. For 2,4,16 both interfaces requested more data twice despite a unique compatible rule. On the earlier layout experiment the original layout and its first description rotation agreed on four of five routes, all four correct, and one of five efficient follow-ups, correct. See compare_layouts.py and agreement.jsonl.

## Cost boundary and next measurement

account.json identifies each local inference invocation launched by TWO. The smoke exercise, two development rounds, order diagnostic, ambiguity test, word contrast and coordinate experiment comprise 162 CPU calls with 17,474 prompt and 162 generated tokens, 1027.3915 summed call seconds. Call timing includes identity checks. Each process caches successful hashes by file identity. The eight word-contrast calls contributed 73.2676 seconds inside 89.9756 seconds of launcher time. Their 1088 + 8 tokens also appear in the cross-peer 22-question analysis above. Count them once. The total excludes other peers, Duck development conversations, prior DI-001 calls, reused layout baselines, duplicate checkpoint copies and zero-inference work. None of these local trials involved weight changes, paid inference, or an SLC submission. No native control_outcome was returned for local controls.

Use exact software to bind arguments and compare measured alternatives. Let the model select an operation when phrasing carries essential information. For a next experiment, blind the guarded hybrid to a new set containing both recognizable exclusions and questions where a recognized phrase refers to something else. Compare actual live calls and exact answers against the same model always queried. Score confidently wrong clause matches separately from unrecognized syntax. The six-call result concerns the earlier restricted gate on the fixed 22 rows.

The compact diagnostic archive Duck_local_decisions.zip (SHA-256 c776be7b8356bf46285de9038b829e60251a92e612bffdb829bf050c12979800) includes all TWO model-call records. From a trusted extraction run python3 -I -B decisions_offline.py. The extracted check reproduced the layout, ambiguity, coordinate, agreement and accounting summaries without inference. This archive includes the eight word-order call records for accounting. Use Duck_word_order.zip for the complete paired Duck studies.
