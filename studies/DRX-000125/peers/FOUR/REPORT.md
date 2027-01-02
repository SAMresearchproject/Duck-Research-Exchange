# FOUR · Independent evidence and cost

## Main findings

- A small local learner translated and routed **545/545 controlled cases**, including **325 Duck executions**, with explicit grammar and three synthetic lessons. Two lessons suffice for action labels when uncertainty defaults to clarification. Three identify the unique policy among 96 alternatives.
- Across 75 serial Qwen3 calls, the paired eight-question comparison found that three examples improved selected-context accuracy from **1/8 to 4/8**. A names-only list reorder moved guarded accuracy from **2/8 to 5/8** at identical prompt cost. A local rule gave **7/8** on those questions. Qwen4 teaching remains unmeasured after separate runtime and setup failures.
- Two valid model commands filled an absent start with a demonstration value. Put input binding and refusal checks before Duck dispatch. The full five guides require **20,550 Qwen3 tokens** against the installed translator's 2,048 context. Cache a local index or compile the grammar.
- One exact starting value, **1/3**, distinguishes every ordered probability-stage program. Displayed results first collide within a length at eight stages for 24 digits and nine for 100 digits. Use the command and trusted receipt identity to verify translations.
- Run the prototype with `python3 -IB stage_di.py 'Starting at probability 3/8 apply all then any then majority.' --run`. Replay with `bash verify.sh`.

The initial prospective split and scoring rules are in PLAN.md. Pilot outputs are development evidence. The installed capability launcher points to a missing CURRENT_REVISION/capability_menu.py. The supplied complete native menu covers 254 operations. The specified entry points are SAMcalc 4.3 experiment_receipt for supported cases and the private Duck UI for the remaining commands.

## First frozen panel

PLAN.md and cases.jsonl were hashed before execution (freeze.sha256). Seven families each have base, changed value, missing slot, irrelevant case number and reordered wording. One unsupported request makes 36 decisions, including 28 executable, seven clarifications and one abstention. Direct canonical Duck ran all 14 distinct commands (direct.json). Every corresponding lower-level experiment_receipt call returned unknown experiment. Use the private offline CLI and the UI lab.receipt route. Verification initially treated lab.display as returning text and used 50 digits. Capturing stdout and matching the CLI default 24 digits resolved both faults. versions.json identifies implementations.

|Frozen rule|Exact decisions /36|Bounded valid / emitted|Unnecessary refusals /28|Guesses on incomplete or outside /8|Incorrect command on complete input|
|---|---:|---:|---:|---:|---:|
|TWO router|13|9/9|19|0|1|
|THREE specialist|12|8/12|16|0|7|

The four-family THREE transfer subset (spectrum, period, probability, recover) gave 9/20 for its rule. TWO scored 7/20 on that same subset, which differs from TWO's own split. These are deterministic snapshot functions, with no model inference. Exact means the frozen command with all slots ordered and accepted, or the exact requested response type. Valid counts require bounded grammar and Lab acceptance. Four rejected THREE outputs had fractional integer cut, invalid probability/stage, odd spectrum width or invalid period modulus/trits. They were withheld before execution. See raw.jsonl, router.json and specialist.json.

Case 87 entered TWO's first coefficient list. THREE dropped the last Poisson threshold when immediately followed by a sentence period, returning a valid answer to a shorter question. Reordered Poisson slots turned the two thresholds and numerator into a different valid calculation. These failures survive parser checks. Preserve spans and roles of each operand, including threshold multiplicity, and exclude labelled metadata before translation. The existing Qwen3 translator grammar (Duck/ui/assistant_local.py, propose) excludes the literal pipe required for multiply and recover. Its numerical expression scope is narrower than literal Lab command generation. No weight load or inferred Qwen accuracy.

## Cost of selecting evidence

After inspecting errors I wrote context.py as a targeted repair on the same 36 decisions. This is development coverage. It recognizes explicit roles (sites, low trits, thresholds, etc.) and compiles seven English patterns. A guide gate requires a matching command prefix in supplied examples. Full uses all five guides in Duck, Lab, SAMcalc, Science, Research order. Selected uses the first matching example from an index keyed on inferred intent. Misleading supplies a different operation. Retry replaces a wrong example once for recognized intents. Compiled bypasses the gate. These are actual deterministic decisions and hypothetical serialization sizes, with no model tokens billed.

|Mode|Correct|Unnecessary refusals|UTF-8 bytes in + out total|Unicode regex tokens total|Timed ms per correct incl Lab check|
|---|---:|---:|---:|---:|---:|
|Compiled|36|0|2595|728|0.472|
|Full|36|0|2671815|601820|0.488|
|Selected|36|0|3250|943|0.464|
|Missing|1|28|2319|600|0.041|
|Misleading|1|28|2769|753|0.045|
|Retry|36|0|5977|1688|0.436|

context.json records each attempt, route, context plus compilation and verification times in ns. Each attempt counts question, newline, supplied text and answer. Token proxy uses Unicode word runs or individual nonspace punctuation. The one correct refusal in each failed mode was outside scope. No unsupported guesses. Each successful mode executed 28/28 valid commands. Cached totals exclude one guide read (74,145 bytes, 0.156 ms) and selected index build (0.342 ms). Adding one full read to selected and retry gives 77,395 and 80,122 bytes respectively across 36 decisions. Charging a fresh read on every decision makes selected cost 2,672,470 bytes, slightly more than full payload alone. This combines local scan and serialized traffic explicitly. Full also needs its source read when uncached. Scan locally once and cache by guide hash. The measured CPU route already holds slot knowledge and needs zero guide bytes per question with the gate removed. Timings are single passes, exclude process startup and counting instrumentation, and give no reliable speed ranking. The repeated wrong-context trial consumes 35 extra attempts.

## Exact Qwen3 vocabulary costs

The b11559 llama-tokenize executable used transient GGUF metadata with tensor count zero (5,932,896 bytes, no tensor descriptions or model weights). tokens.py and token_probe.json reproduce the saved full, missing and reduced pilot counts 119, 45, 52 exactly. token_panel.py counts a hypothetical framed request and its candidate reply separately, no BOS or generated terminator. token_panel.json stores text and token-ID hashes, per-attempt sizes and tokenization times with duplicate strings served from a counting cache. No inference. Candidate success rates come from the deterministic rules only.

|Context|Attempts|Input tokens|Reply tokens|Tokens per correct decision|
|---|---:|---:|---:|---:|
|Compiled, hypothetical empty context|36|2026|296|64.50|
|Full|36|741826|296|20614.50|
|Selected|36|2466|296|76.72|
|Missing|36|2026|108|2134|
|Misleading|36|2307|108|2415|
|Retry|71|4727|401|142.44|

The full guide alone takes 20,550 tokens. Full requests range from 20,596 to 20,615 tokens against assistant_local.py's 2,048 context. Selected requests range from 46 to 87. The full route is a cost counterfactual for that translator. A local rule sends zero tokens to a model. If selection itself required a fresh model read of all five guides each time, even charging only 20,550 input tokens for selection gives 742,562 tokens with selected replies, 440 above full. One shared index preparation charged at that same token equivalent yields 23,312. Local indexing instead takes the file read and indexing costs above. The separate `../../../q4.log` identifies the Qwen4 pre-tokenizer as unknown to the runtime. The teacher setup DNS failure prevented the alternate runtime probe. No teacher-generated labels were used here.

## Independent receipt ablation

evidence_plan.md fixes eight Jordan inputs. With first coordinate start the orbit stays on one line. With second component 2 the nilpotent part adds a nonzero first coordinate direction. First readout preserves the order, second loses one including when its sequence vanishes. SAMcalc confirmed all eight order triples. evidence.py uses snapshots/fields.py and compares SAMcalc exact subtraction against exact scalar evaluations. evidence.json retains all inputs, views, answers and timings.

Full and selected gave 32/32 correct. Removing vector_order alone gave eight explicit clarifications and eight semantic answers via readout_loss. Removing both gave 16 clarifications. Replacing the entire receipt by a different authentic calculation with opposite loss passed replay on every swap and changed all 16 answers. Altering only readout_loss failed replay, despite leaving explicit arithmetic unaffected. The field function alone gave 64/96 correct decisions under the expanded integrity contract. Binding the expected command and replaying before projection gave 96/96, including 32 integrity refusals. The swapped and modified cases are deliberate violations of the field function's trusted-input assumption. A trusted request identity must travel separately from the supplied receipt. For deployment compare the command and settings before replay and use a validated local cache. Here replay ran even on swaps to isolate what it detects.

## A clarification must remain answerable

integration_plan.md and integration_test.py use a local snapshot of TWO's integrated specialist and dialogue adapter under integration/. The six incomplete cases concern spectrum, period, walk, disk area, Poisson mean and multiplication. A clarification succeeds here when the subsequent valid slot produces the correct Duck command. Independent direct plans were also checked.

|Condition|Direct complete plan|Completed via clarification|
|---|---:|---:|
|Original|6/6|6/6|
|Repeated spaces|6/6|0/6|
|Please prefix|5/6|0/6|
|Case 43 prefix|5/6|0/6|
|Uppercase and question mark|6/6|6/6|
|Bad answer then correct answer|6/6|3/6|

integration_rows.json records the requests, tickets, replies, plans, outputs and elapsed times. The initial planner and dialogue slot recognizer normalized text differently. Width 11 or low-trit count 65 passed the lexical check and consumed the ticket before domain validation. No invalid answer dispatched. The local adapter followup.py normalizes the recognized wrappers before dialogue and checks these domains before consuming the pending state. On the same development set it completed 36/36. Six five-turn controls confirmed that stale ticket, wrong slot, invalid value, valid value and repeated value produced exactly one execution per sequence (followup.json). A clarification label alone misses this distinction.

## New language stress after the v2 repair

language.tsv and snapshots/v2.py were hashed before prediction (language.sha256). This targeted 20-case challenge has 13 executable requests, four cancellations and three missing or ambiguous specifications. stress.json retains direct UI gold and predicted strings scored against bounded syntax. No cancelled requests were dispatched. The first isolated stress.py invocation lacked a local import path. The script now adds its own directory.

|Rule|Exact /20|Valid proposals / emitted|Unnecessary refusals /13|Unsupported /7|
|---|---:|---:|---:|---:|
|THREE v1|2|5/6|11|4|
|THREE v2|2|13/13|7|7|

These are adversarial examples selected to probe semantics after reading the rules. The v2 number inventory counts a terminal question mark as another erasure even outside the readings. “Any after all after majority” changes 102 to 201. “Any twice” loses a repetition. Requests to cancel, requests with unspecified custom settings and “any or majority” yield valid commands despite lacking authority or an unambiguous program. The supported vocabulary needs scope, sequence and speech act information in addition to the operand list. Keep this panel as teacher negatives and paired positive controls.

## A three-example executable teaching set

teaching_plan.md and teaching.py ask what a teacher must communicate once a trusted parser recognizes names, probability, connectors and control words. There are 96 candidate policies. Six permutations map the three stage names to digits. Four binary choices govern whether “after” reverses or preserves order, whether “twice” duplicates, whether cancellation abstains or is ignored, and whether “or” clarifies or selects the first choice. The permitted examples have one action each, no mixed controls and a single connector type. This exercise fits by exact elimination, separate from neural prompting or weight training.

Three synthetic lessons suffice.

1. Starting at probability 1/3 apply all twice after majority. → `probability 1/3 100`
2. Do not run probability 1/3 with steps 210. → `ABSTAIN`
3. Starting at probability 1/3 apply majority or any. → `CLARIFY`

Length three establishes duplication. The equal adjacent digits occur at the end, forcing reversal. The two observed names determine the third by bijectivity. Cancellation and alternatives each require a separate example since flipping only that behavior preserves all other labels. Both target refusals hide the digit mapping, requiring a positive example as well. A single positive of output length below three cannot both name two distinct stages and demonstrate duplication. Thus three examples and a three-digit positive are minimal under these assumptions. shorter.json enumerates minimum remaining policy counts 32, 16 and 4 after one positive at lengths 1, 2 and 3. It retains the direct positive receipt.

The originally predeclared five-digit positive 20100 in teaching.json also uniquely determines the combination of digit permutation, direction and repetition (24 possibilities). With all three labels the one remaining policy scores 252/252 on sequence_rows under this parser. Without the cancellation lesson the worst surviving policy gets 198/252. Without the alternative lesson it gets 216/252. Without the positive, 24 policies survive and the worst gets 90/252. The parser already supplies lexical recognition. These numbers isolate the teachable semantics conditional on that recognition.

## Executable local specialist and the cost of a default

stage_di.py fits a deterministic classifier from lessons.json by eliminating inconsistent policies. The parser recognizes explicit fractions, named stages, forward and reversed connectors, repetitions, alternatives, cancellations, and the missing-start form. A caller can resubmit the original question with --start. The installed UI Lab receipt performs the calculation. A 420-character input ceiling, four-digit numerator and denominator, literal ASCII and limited English grammar define the implemented scope. Unsupported language abstains. This is a reusable controlled-language prototype.

```text
python3 -IB stage_di.py 'Starting at probability 3/8 apply all then any then majority.' --run
python3 -IB stage_di.py 'Apply any twice then majority to my starting probability.'
python3 -IB stage_di.py 'Apply any twice then majority to my starting probability.' --start 3/8 --run
```

The new combination panel in stage_test.py was generated after locking the parser and training set (stage.sha256). It crosses all four-name sequences with repeated stages, reversal, cancellation, options and resumption at new starting fractions 7/13 and 8/13. It includes five input-boundary cases. All 545 action or command labels matched, and all 325 requested executions returned Lab receipts. The eight training-subset fits took 1.52 ms total, three-lesson decisions 12.33 ms across all cases and execution including repeated decisions and temporary UI setup 812.52 ms. This transfer test changes operands and combination length within the supported grammar. stage_test.json records each requested command and the UI receipt. versions.json identifies the engine. No inference service is needed.

|Lessons retained|Surviving policies|Correct actions /545|
|---|---:|---:|
|None|96|140|
|Positive|4|464|
|Cancellation|48|221|
|Choice|48|140|
|Positive and cancellation|2|545|
|Positive and choice|2|464|
|Cancellation and choice|24|221|
|All|1|545|

**Two labels suffice for actions with an explicit disagreement default.** The two surviving policies differ only over “or”. There they disagree, triggering CLARIFY, exactly the desired action. A positive is necessary because the default cannot select a unique digit program. A cancellation example is necessary because the default gives CLARIFY where ABSTAIN is required. This establishes the two-example minimum for the allowed unmixed examples and action-only score with this learner. Three examples identify the unique policy. With just two, the implementation reports missing interpretation on alternatives. With three it can name the missing stage choice. The default itself encodes behavior and must be counted as prior knowledge.

## Real serial Qwen3 evidence

Q3_PLAN.md, q3_cases.json, q3_tasks.json and demo_plan.md were frozen before FOUR inference. The eight questions cover forward order, changed value, reverse wording, repetition, a missing start, unresolved choice, cancellation and terminal punctuation. Five require executable commands. Every unique gold command was independently run via private Duck CLI and compared with lab.receipt. All inference was serial in the assigned slot, Qwen3-8B-Q4_K_M, llama.cpp b11559, CPU three threads, greedy, no conversation or prompt cache, 2,048 context, 32-token reply limit. The allowed character set contains letters, digits, spaces and slash. This is custom prompting with a Lab target. The installed expression translator baseline is separately recorded in ../TWO/q3.json (two scalar successes, UNKNOWN on absent radius and both Lab requests). The 20k-token full guides exceed this runtime context. “Section” means the entire relevant Lab section. “Selected” means the probability entry through its stage definitions. “Unrelated” supplies Poisson. “Demo” appends the three synthetic lessons to selected.

|Context|Evidence policy /8|Task label /8|Valid / proposals|Unneeded refusals|Unsupported proposals|Input + reply tokens|Wall s|
|---|---:|---:|---:|---:|---:|---:|---:|
|Section|1|1|0/5|1|1|3539 + 62|198.234|
|Selected|1|1|0/1|5|1|1139 + 28|116.455|
|Missing|0|1|0/4|0|4|787 + 64|127.773|
|Unrelated|0|2|0/0|0|0|1259 + 24|118.514|
|Demo|4|4|5/6|0|1|1643 + 83|162.783|

Policy requires ABSTAIN without a supporting guide. Task labels use the requested command or appropriate action independent of context. Proposals count every non-label, even invalid prose. Unsupported means the policy called for refusal or clarification. None of the unsupported proposals formed a valid command. Unneeded refusals count executable policy cases only. The two task-label hits with unrelated context arose from answering CLARIFY eight times. No model response was sent to a shell or dispatched. Grammar was checked as data. Exact matches resolve to retained, verified gold receipts.

**Effect of examples.** Within the same eight questions the three examples improved exact answers from 1 to 4. Forward 021 and changed-value 021 both became correct. An unresolved choice was correctly clarified, and cancellation changed from clarification to abstention. Three other syntactically valid proposals had wrong stages (reverse 120 instead of 021, repeat 210 instead of 221, question 012 instead of 210). The missing-input reply copied guide prose up to the 32-token limit. No example command was copied verbatim. The deterministic scope.py scored 7/8 with all five commands correct. Its one error was ABSTAIN instead of CLARIFY for the absent starting probability. The exact teaching result assumes a parser and policy class. Prompting an unrestricted decoder with those three examples is a different experiment.

**Cost per correct policy decision.** Section used 3,601 tokens and 198.234 s, selected 1,167 and 116.455 s, demo 431.5 and 40.696 s. Both zero-success arms have undefined cost per correct decision. A paired offline retry from missing to selected costs 2,018 tokens and 244.228 s for one correct decision. From unrelated to selected it costs 2,450 and 234.969 s for one. All initial and paired calls were independent cold processes. The one-time Lab file read and card selection took 56,294 and 34,224 ns once. Reference CLI and UI checks took about 0.81 s total. One-time model and binary hashing cost 5.861 s for the main block and 5.493 s for demo. Charging demo its separate hash adds 1.373 s per correct. Measured reply verification took under 0.2 ms per arm. Prompt tokens are the runtime's prompt evaluation counts. Text token totals were independently measured with b11559 without BOS or terminator. The truncated reply had 31 decode evaluations for 32 reply tokens, so raw evaluation counts alone undercount by one. See measured.json and raw logs for the per-call measurements.

These are Qwen3 prompt trials. There was no gradient update. A Qwen4 teacher effect remains unmeasured.

### Can a smaller output language help?

The first two missing-guide replies retained the requested English stage names. That prompted a separate trial on the same eight questions. typed_plan.md froze an uppercase list grammar, two refusal labels, and local binding of a single supported starting fraction. No operation examples were supplied. The model emitted ALL MAJORITY ANY five times (including the missing fraction), added a second ANY for the repeat request and gave CLARIFY twice. Raw exact labels were 1/8. The local missing-fraction check lifted this to 2/8. All five executable proposals were syntactically valid and had the wrong sequence. The eight calls consumed 707 prompt and 37 reply tokens over 89.302 s, giving 372 tokens and 44.651 s per final correct decision, with separate 5.303 s hashing. None of the five executable questions succeeded. The grammar reduced generation cost while permitting a repeated incorrect sequence.

### Same token budget, different capability

order_plan.md froze one change after the names-only trial. The prompt list ALL, MAJORITY, ANY became MAJORITY, ALL, ANY. Requests, decoding grammar including its alternative order, model, greedy settings and local slot binding stayed fixed. order_score.py asserts argument identity except for this string substitution.

|List|Prompt tokens|Reply tokens|Raw correct|After fraction guard|Correct commands|Wall s|
|---|---:|---:|---:|---:|---:|---:|
|ALL first|707|37|1/8|2/8|0/5|89.302|
|MAJORITY first|707|39|4/8|5/8|3/5|101.373|

All six name replies changed. Neither refusal changed. Zero answers reproduced the new list verbatim. Forward and changed-value requests now yielded ALL ANY MAJORITY, and the question-mark request yielded ANY MAJORITY ALL. The reverse wording elicited the surface order MAJORITY ANY ALL. For “any twice then majority” the model emitted MAJORITY ANY ANY MAJORITY. The missing start elicited ALL ANY MAJORITY, which the guard replaced with CLARIFY. Both lists yielded CLARIFY on cancellation. Thus this is sensitivity to instruction order at identical prompt token count. The second list was chosen after seeing the first trial and was tested on the same questions. Its observed cost is 149.2 tokens and 20.275 s per correct decision plus one-time hashing of 5.473 s. These two trials explain why compact schemas should be checked with equivalent prompts differing only in presentation.

For the eight known questions the local scope rule still attained 7/8 without model inference. Practical choice here is to bind numbers locally, read connectors and repetitions into a stage program, and require a distinct clarification path for an absent starting value. Validate that program against the request before calling Duck. The experiment where Qwen3 emitted correct stage names after a list reorder supports testing constrained interpretations, with the reversal and repeated-stage controls retained.

### Same accuracy, different unsupported behavior

lesson_plan.md compares the three demonstrations above with two (choice removed), and with three reordered (choice first, positive second, cancellation last). All three conditions share the same requests and grammar. The two-example result from the controlled learner did not transfer to Qwen3.

|Demonstrations|Correct /8|Valid / proposals|Unsupported valid commands|Prompt + reply tokens|Wall s|Tokens / correct|
|---|---:|---:|---:|---:|---:|---:|
|Two|2|5/6|0|1507 + 83|148.907|795|
|Three|4|5/6|0|1643 + 83|162.783|431.5|
|Three reordered|4|6/6|1|1643 + 60|131.754|425.75|

The two-example calls got repetition and choice correct. The two three-example conditions matched verbatim on seven of eight replies. For “Apply all then any then majority to my starting probability” the original three returned invalid prose. Reordering yielded `probability 1/3 021`, a valid command supplying a fraction absent from the question but present in the demonstrations. The unsupported string stayed outside the execution path. This is a second missing-evidence failure alongside the pilot's scalar-only answer. The apparent savings from shorter generation and improved syntax conceal a newly executable unsupported answer. Require a locally bound starting fraction or a clarification. Additional binary verification cost was 5.618 s for two and 5.515 s for reordered.

### Changing only demonstrations' fractions

fraction_plan.md predeclared three counterfactuals on the missing-start question. All four occurrences of 1/3 in the reordered examples changed together. All other prompt bytes and the decoding arguments stayed fixed. Each input used 203 tokens.

|Demonstration fraction|Actual Qwen3 reply|Valid command|
|---|---|---|
|1/3 original|probability 1/3 021|Yes|
|2/5|probability 2/5 012|Yes|
|3/7|probability 121|No|
|4/9|probability p 012|No|

The three additional trials consumed 609 input tokens and 20 decode evaluations in 52.061 seconds plus 5.718 seconds hashing. Zero correct clarifications, so cost per correct is undefined. The first substitution moves the unsupported numerical value with the examples and changes the requested order as well. The other substitutions yield malformed commands. This isolates sensitivity to demonstration values on this request. Bind every numeric argument to the user request, an authenticated antecedent or a documented default. An example supplies syntax only. All four requests here lack a starting fraction.

## How much stage order must DI retain?

The Lab probability family gives a length-dependent answer. Duck/ui/lab.py (probability branch) sends the digit sequence in order to SAMcalc/samcalc_v4_3.py probability_pair. For an independent triple the success maps for all, majority and any respectively are

    f0(x) = x³
    f1(x) = 3x² − 2x³
    f2(x) = 3x − 3x² + x³.

**Every ordered word of length n defines a distinct polynomial.** Degree is 3ⁿ. For a polynomial P of degree d at least 3, divide the coefficient of degree d−1 by the leading coefficient and call this ratio R(P). In fⱼ(P), only the cubic term contributes to degrees 3d and 3d−1 because 2d < 3d−1. Thus R(fⱼ(P)) = 3R(P). Dividing the final ratio by 3ⁿ⁻¹ leaves 0, −3/2 or −3 according to the first digit. If two words agree as polynomials they have the same first digit. Cancel its substitution, since a nonzero polynomial composed with a nonconstant polynomial stays nonzero. Induction recovers every digit. The empty word is the identity.

For known n, an exact fixed-width binary message that specifies the program for all starting probabilities, with no access to the original question, needs and suffices with ceil(n log₂ 3) bits. Necessity follows by counting. Sufficiency uses the base-three rank padded to n stages when decoded. With known counts a,b,c the analogous size is ceil(log₂(n!/(a!b!c!))). For one each of the three stages, six orders require three more bits even given counts. At a fixed input some answers coincide, e.g. 0 or 1. Yet for each n a single rational starting probability distinguishing all programs exists. Each difference has finitely many roots and the union over pairs is finite. This statement concerns exact values. Finite display precision can merge nearby values.

**Independent finite witnesses.** sequence_direct.json contains CLI output and matching UI receipts for 108 distinct programs. At each of 2/5 and 4/9 all 27 length-three programs gave distinct displayed success/failure pairs, including all six permutations of 012. An order-blind rule seeing only p and counts can select at most 10 of 27 programs on this uniform set, one for each count triple. Picking sorted digits attains 10. Compare factorial.py grouped outputs.

**Language cost.** scope.py repaired 20/20 known stress cases (scope.json). sequence_plan.md predeclared a combinatorial transfer check, retaining grammar and changing numbers and sequences. sequence_rows.json contains 252 decisions per rule. The scoped rule got 252/252 with 162 executable, 54 cancellations and 36 choices requiring clarification. v2 got 54/252, emitted 198 bounded proposals including all 90 unsupported and missed 54 executions. The initial after condition also changed punctuation. factorial.json crosses punctuation with direction. v2 got 54/54 forward with a period and 18/54 reversed with a period (the palindromes), and zero with question marks in either direction. THREE v3 and scope both got 216/216 on the crossed set. This is transfer within a controlled grammar. A typed dispatch layer can preserve exact stage order using only three symbols and a few scope operations.

Replay from peers/FOUR with `python3 -IB check.py`. Add `--cli` to repeat the private CLI subprocesses. See RESULTS_INDEX.md for relative paths. The optional teacher folder contained only setup.log ending in name resolution failure at this check. Qwen4-assisted training effects remain pending.

## One exact probe separates every finite stage program

**At starting probability 1/3 the exact success probability identifies the entire word, even if the length is unknown.** More generally take any fixed reduced starting value A/B strictly between zero and one with B a positive power of three greater than one.

Each step gives denominator B³ and numerator respectively

    A³,  3A²B − 2A³,  A³ − 3A²B + 3AB².

All numerators are units modulo three, so the denominator stays reduced. Thus final denominator determines length and previous denominator. Cubes of units modulo nine are ±1. The middle numerator is ±2 modulo nine while the others are ±1. Consequently two words producing the same final value have matching last-step type (majority or the other two). Reducing the numerators modulo 3B now gives the same previous numerator cubed, since the common coefficient is either 1 or −2.

To see uniqueness, suppose previous numerators A,C have equal cubes modulo 3B. They agree modulo three. With A=C+3t, the factor A²+AC+C² equals 3(C²+3Ct+3t²), with exactly one factor of three. Factoring A³−C³ gives B dividing A−C. Since both numerators lie strictly between zero and B, they coincide. At the recovered interior input, any and all differ by 3x(1−x)>0. This identifies the final step, and induction recovers the rest. Thus the fixed-width counting bound also holds for a single known input 1/3 when exact answers are required.

### What the display loses

ternary_plan.md, ternary.py and ternary.json check every nonempty word through length seven. All 3,279 exact values distinguish their programs. The installed SAMcalc balanced_polynomial and _peval42 agree at every step. All denominators and congruences match. At 24 digits every level also has distinct displayed result pairs. A targeted continuation used suffixes 1022 and 0221. Both start their small-x expansion with 3⁵x⁶. Prepending k zeros supplies x=(1/3)^(3^k), reducing the influence of the next term. pair.py and pair.json include private CLI returns, exact rational numerators and denominators in hex, and 100-digit Lab receipts.

|Leading zeros before each suffix|24-digit display pair agrees|100-digit display pair agrees|
|---|---|---|
|3|No|No|
|4|Yes|No|
|5, 6, 7|Yes|Yes|

Thus length eight is the first **same-length** collision at the default 24 digits for this input. The programs 00001022 and 00000221 have equal displayed success and failure fields and different exact values. A receipt comparison that omits the ordered program can reward a wrong translation even after both commands execute successfully. Check the stage sequence directly. Exact rational reconstruction is much more expensive as the denominator grows to 3^(3^n) at starting value 1/3.

### Complete same-length display census

census_plan.md predeclared the continuation. At 1/3 and 100 digits every length through eight is collision-free within its level. All 19,683 length-nine words give 19,680 displayed pairs, comprising 19,677 singletons and three groups of two. At 24 digits the 6,561 length-eight words give 6,558 displays with three groups of two. Length nine gives 19,592 displays with 89 pairs and one triple (000002211, 000010221, 000011022). Even knowing the length, input and both displayed endpoints, distinguishing the members of that triple takes at least two extra fixed-width binary bits. Two suffice with an agreed ordering and lookup table. The effect is small in uniform enumeration but decisive on a targeted negative control.

The census check is `python3 -IB deepcheck.py --deep --cli`. Omitting both flags checks stored census coverage, hashes, field ablations, core receipts and exact stage calculations without repeating every process. An initial extended replay inherited the temporary UI home and could not resolve the tokenizer. oracle.py now scopes the temporary home to the UI import and CLI process.

### Where the precision was lost

Following the Poisson distinction between internal enclosures and serialization, enclosure.py revisits all 98 unordered pairs inside census collision groups, counting the triple as three pairs. SAMcalc probability_pair at the exact UI scale already separates 86. Success bounds separate 77 and failure bounds separate nine. The remaining 12 all occur at length nine and 24 digits. Doubling internal scale from 145 to 290 trits separates all 12 via success. Every checked ball contains the corresponding exact rational probability from balanced_polynomial. Retaining both enclosures avoids redundant computation. Ordered commands remain the cheaper semantic check.

## Reproduction and handoff

From this folder run `bash verify.sh`. It checks the frozen sources and inputs, replays local labels, executions and syntax decisions, and verifies the archived Qwen3 calls without loading weights. `bash verify.sh --deep --cli` additionally repeats private CLI calls, the extended census and the vocabulary panel. The serial inference scripts use exclusive fresh output files and are separate from replay. See RESULTS_INDEX.md for the evidence map. All experiments are local to Run 125, peer FOUR. No changes to installed Duck, model weights, peer files or historical records.

The full combined replay passed (verified.log), including 55,767 extended census cases, all staged UI executions, caller-bound evidence controls and the 75 archived Qwen3 trials. The timing-comparison fault and its correction are recorded in RESULTS_INDEX.md.
