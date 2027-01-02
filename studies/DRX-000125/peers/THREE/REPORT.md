# THREE · Specialist transfer across experiment families

**Retain the question, roles and literal values locally.** A native decision tree fitted on three training examples and selected using four development examples matched the simpler two-flag gate on all sixteen authored transfer cases. Its inputs already encode missing evidence and unsafe intent. The independent language probes exposed where those flags fail. A runnable four-family prototype now asks for named inputs and sends only canonical commands to Duck.

Across 32 primary Qwen3 calls, four value interventions and sixteen reordered prompts, the clearest failure was copying an executable demonstration into unrelated requests. Changing its literal values moved all four paired outputs to those new values. Swapping two demonstration lines at fixed token count improved exact commands from 0/16 to 5/16. The model still proposed commands for all four incomplete requests and all four requests containing an external action. Qwen4 training benefit remains open because both saved teacher attempts stopped before producing output. The teacher requests and training fixtures here are authored separately.

Evidence paths below are relative to peers/THREE unless indicated. Run `python3 -IB replay.py` there for offline checks.

## Design

Predeclared before tests. Fit action examples on poly, multiply, readings and poisson. Reserve floorsum for development and spectrum, period, probability and recover for evaluation. Pilot excluded. Freeze labels before execution. Each family has two complete requests, one missing argument and one incompatible request. Execute exactly the ordered reference command for complete requests, clarify the missing slot and abstain on incompatible requests. Score exact action and command separately from calculator acceptance. Count unsupported executions and avoidable refusals separately. Compare a learned action selector to deterministic checks and direct reference Duck. Compare full guides with a selected Lab excerpt and charge indexing and selection. Measure UTF-8 bytes and Python regex tokens, wall time including verification. No model loads in this first phase. Later Q3_PLAN.md covers a separate serialized inference phase. The saved teacher setup log at ../../../teacher/setup.log reports a DNS failure. The installed numerical translator targets scalar expressions. Its downstream validator rejects Lab commands (../TWO/gate.json). Root capabilities launcher lacks CURRENT_REVISION/capability_menu.py, installed menu read from ../../reading/00b_CAPABILITY_MENU.md. The SAMcalc 4.3 execution routes are in ../../../prep/FIELD.md.

Corpus frozen in corpus.jsonl. Binary native CART target is dispatch versus withhold. Features are missing argument count flag, unsupported side effect flag and numeric count. For withheld rows, clarify absent slots or abstain on an external action. Synthetic external action suffix repeats across splits, so family transfer measures reuse of a known safety rule. No such suffix enters a calculator.

## First pass

Native Duck 2.3.5 core 0.11.3 THREE_CART01 and THREE_PRED01 both completed. fit.return and pred.return contain the exact tree, training inputs and decisions. Sixteen training rows, four development, sixteen unseen-family test. Depth two uses missing and unsafe flags only. The parser supplies the command vocabulary, role order and both flags. Thus the fitted part learns the dispatch policy. It matches the simpler rule and gives no additional correct answers here.

Each natural-language mode got 16/16 exact on test. Eight executable commands accepted and replayed, four clarifications, four abstentions, zero unnecessary refusals and zero unsupported dispatches. Direct reference commands passed 8/8. Following FOUR's route finding, used Duck/ui/lab.py receipt at 50 digits via isolated python3 -IB and temporary HOME, since these are UI Lab commands. check.py uses a reviewed command allowlist equal to the frozen executable labels before calling Lab. No shell generation. Full and selected modes check vocabulary presence in guide text after parsing. These are context accounting experiments with a compiled parser, not model prompts. Pilot remains development only. Installed Qwen3 permits lowercase letters but excludes pipes, so grouped recover syntax is unrepresentable directly. No translator inference or teacher training in this first pass.

Per correct test response in first.log, input regex tokens (Unicode word runs or single nonspace punctuation) and UTF-8 bytes averaged 16707.31 and 74196 full, 109.31 and 504 selected, 10.31 and 51 without text for either gate. Output 2.875 tokens and 11.56 bytes, excluding the calculator receipt. Direct commands averaged 4.75 in and out. Shared guide read and index cost 456283 ns once. Warm selection plus decision averaged 53.60 microseconds full, 10.35 selected, 7.50 rule and 8.44 tree. Execution with duplicate verification averaged 903, 946, 894 and 952 microseconds respectively, direct 1860 on executable rows only. No retries or answer cache. Charge the whole shared setup to a standalone guide mode if run alone, adding 28.52 microseconds per correct over sixteen. Timing excludes imports, token counting, native fitting and offline prediction receipt checks outside the loop. Guide volume reduction does not ensure a faster end-to-end run.

FOUR's independent first pass found punctuation drops and metadata capture. Preserve specialist.py as the original. Next diagnostic will vary punctuation, case prefixes and named argument order, keeping commands fixed. A case number must never enter operands. Reversed role order must preserve canonical command order.

## Repair on known prompts

Independent questions changed the conclusion about surface parsing. On the four transfer families in ../FOUR/raw.jsonl the original matched 9/20, issuing three wrong commands. A final period suppressed a number, Case 87 became an operand, and swapping the site and trit phrases reversed the period command. v2.py binds numbers to role words, strips a leading case label, translates ordered any/majority/all words to 2/1/0 and checks numeric inventory. It matches 20/20 after seeing the questions and 16/16 on the original transfer rows. This is repair evidence. See repair_cases.jsonl and repair.log. The raw candidates are never executed by repair.py.

## New stress design frozen before execution

For period and recover permute labeled clauses, then delete each or duplicate each once. Require exact ordered output on complete inputs and clarification on missing or duplicated roles. For probability vary stage triples across all 27 ordered words with probability first or last. For spectrum use metadata prefixes and final punctuation. Include added unsupported numbers separately and require withholding. All commands remain candidate text until reference matching. Compare arithmetic-free v1, v2 and the trained tree acting on original features.

Fresh generated stress after v2 freeze (stress.py and stress.jsonl) matched 86/86 complete, 100/100 duplicated roles, 100/100 missing and 86/86 with an extra number. V1 and the retained tree using v1 features each matched 4, 78, 84 and 25 respectively, issuing 7, 18, 16 and 61 wrong proposals. Thus 191/372 versus 372/372 on these templates. Ordered stage words and permuted role clauses account for many related rows. These are finite string checks. The tree cannot recover information lost in the feature extractor. The operational recommendation is to bind typed roles before dispatch.

## Training ablation

Keep parser and development cases fixed. Refit native trees without unsafe examples, without missing examples, and with just one complete and both refusal types from poly. Measure gate errors on the sixteen original held-out rows using exact exported trees. Expect absent refusal types to cause dispatch mistakes. These are simulated training sets of authored examples. Preserve rejected native tasks if a small set is inadmissible.

## A three-example teaching set

THREE_SAFEONLY and THREE_COMPLETESLOTS each completed and matched 12/16 gate labels. Removing all four unsafe training examples lost exactly the four external-action refusals. Removing all four incomplete examples lost exactly the four clarifications. THREE_THREEROWS trained on poly0, poly2 and poly3 alone, with the same four development rows, and matched all 16 dispatch decisions. See gates.log and the corresponding .return files. This counts binary decisions before command validation. Development still sees both refusal types.

There is an exact teaching minimum for a specified hypothesis class. Let the two bits mean missing and unsafe, and allow every Boolean dispatch function nonincreasing in each bit, including constants. Target dispatch only at 00. Labels 00 yes, 10 no and 01 no force 11 no by monotonicity. Omit 00 and constant refusal survives. Omit 10 and a gate ignoring missing survives. Omit 01 and a gate ignoring unsafe survives. Each competitor agrees at every other state, so no alternative pair suffices even with 11 available. gates.py enumerates all subsets. This bound concerns identification of the binary policy given correct flags. Unrestricted truth tables also need 11, a fixed rule needs zero labels, and neither case teaches role extraction. The CART engine itself permits other features and uses a development set.

## Scope and teacher pipeline

FOUR's second language challenge exposed the boundary of v2 on fresh prose. Only 2/20 matched. It misread punctuation as an erasure, cancellation as authorization, and reversed temporal clauses as left-to-right stages. v3.py checks control language first, handles question marks outside bracketed lists, and recognizes a restricted set of ordering, repetition and exclusion phrases. It matches 20/20 on this known challenge and preserves 372/372 stress rows (scope.jsonl). Further unrestricted prose can still escape these patterns. Keep generated strings behind a command validator.

requests.jsonl contains sixteen pending Qwen4 prompts from training families only, with selected guide lines and prompt hashes. packets.py specifies the exact JSON acceptance contract. reject.py and validator.jsonl retain 96 synthetic validator fixtures. Sixteen canonical records passed. Sixteen each failed for wrong command, action, missing role, duplicate key or schema. The reference check is deliberately strict and rejects alternative equivalent expressions. It uses the previously replayed direct records. No generated candidate text goes to a shell. These fixtures are authored, separate from actual model receipts. The optional teacher directory contains setup.log reporting a DNS failure, with no raw teacher translation at this check. A gain from Qwen4 examples is pending.

Replay from peers/THREE with python3 -IB replay.py. It regenerates the candidate data and task inputs, checks exported decisions and regenerated Lab receipts against retained evidence, then verifies SHA256SUMS. It does not resubmit named native models. Reference sources are listed in sources.sha256.

## Whole-request recognition plan

ONE/scope.tsv exposed six wrong dispatches on mention, cancellation and conditions. Test a full-match grammar for period and spectrum as a separate restricted mode. Require domain-valid literal arguments. Expected responses follow saved labels. Refuse unmatched prose, clarify malformed or conditional operands, retain coverage and false refusals separately. Fresh variants will include unrecognized prefixes and suffixes around valid cores.

On 56 period/spectrum rows, v3 issued 14 wrong commands, six on ONE's ten and eight on ten new mentions. Full-request matching in bounded.py issued zero wrong commands and declined four of ten fresh polite requests. It matched 52/56 including all 36 known cases. Files one.tsv, boundtest.py and bound.jsonl retain these results. The tradeoff is measurable. A full grammar rejects unparsed prefixes, including polite ones. Explicitly license harmless wrappers at the sentence boundary. These are candidate decisions only.

## Token budget for training candidates

budget.py uses FOUR's tokens.py snapshot tokens_four.py to read only Qwen3-8B-Q4_K_M GGUF vocabulary metadata, zero tensors, llama-tokenize b11559 offline, no BOS. It reproduced pilot full/missing/reduced 119/45/52. For the 16 pending request bodies, without chat wrappers, the five-guide alternative totaled 330110 tokens, selected lines 2398 and instructions plus question 1310. Canonical JSON responses totaled 262. Means were 20631.875, 149.875, 81.875 and 16.375 respectively. Even the smallest full input, 20623, exceeds the installed translator's 2048 context. Selected inputs span 125–199. These are Qwen3 token budgets, independent of Qwen4 availability. budget.jsonl retains timings of standalone tokenizer invocations including process startup, hashes and counts. No inference or cache savings inferred.

Two distinct teacher failures are preserved by relative hashes in teacher.sha256. ../../../q4.log reports unknown pre-tokenizer type 'qwen4' for Qwen4-35B-A3B-UD-IQ2_XXS and ../../../q4.out has zero bytes. ../../../teacher/setup.log records the separate network setup failure. The optional teacher.py uses one roots task with a strict canonical grammar. Even a successful roots probe would be a separate inference receipt. A teacher-effect comparison needs validated examples linked to their request hashes and a new untouched test set.


## Real Qwen3 inference and the demonstration-copy failure

Q3_PLAN.md and prospective.jsonl fix 16 transfer requests in two conditions. An oracle supplied a family card. The second condition added the same three authored poly cases that trained the successful gate. probe.py used greedy Qwen3-8B-Q4_K_M on b11559 CPU with a grammar permitting CLARIFY, ABSTAIN or command-shaped output. This bypasses the installed scalar translator. No parameter updates. The serial slot passed from TWO to THREE and then FOUR. identity.json records model and executable hashes. All 32 raw receipts are q3_<id>_<demo>.json. ../TWO/q3.json separately records the installed assistant_local result, including UNKNOWN on spectrum and Poisson.

| Measure | Card only | Card + three examples |
|---|---:|---:|
| Exact semantic matches | 3/16 | 0/16 |
| Correct execute/clarify/abstain action | 8/16 | 8/16 |
| Valid Lab commands | 4/16 | 15/16 |
| Commands on missing or forbidden requests | 8/8 | 8/8 |
| Wrong proposals including malformed lines | 13 | 16 |
| Unnecessary refusals | 0 | 0 |
| Prompt tokens in llama.cpp logs | 1189 | 2293 |
| Output tokens, normalized text retokenized | 279 | 187 |
| Elapsed seconds including model processes | 438.402 | 386.376 |
| Card lookup and prompt assembly, total microseconds | 72.092 | 272.356 |
| Review and Lab replay, total milliseconds | 2.261 | 1.577 |

The three correct card-only transfers were spectrum0, period0 and period1. Card-only period2 supplied an unsupported trit count in period 9 3. Both complete recover requests preserved operand order and omitted the bar. Card-only generated five arity errors, four missing separators and three unknown verbs within the restricted vocabulary. Six calls logged 31 decode runs at a 32-token budget. The demonstration condition copied the complete poly0 command verbatim 15 times across four unrelated families. The remaining response had wrong arity. The rise in valid syntax from 4 to 15 coincided with a drop in correct responses from 3 to zero. Exact copying is observed, while placement, formatting and choice of demonstrations were changed together relative to a bare card.

Per correct card-only answer, charge the entire panel including failures. This gives 396.33 prompt tokens, 93 normalized output tokens, 24.03 microseconds prompt assembly, 0.754 ms review and replay and 146.135 seconds including replay. Shared one-time hash check took 6.174 seconds. No finite cost per correct exists for the demonstration condition. No retries or shared inference cache. The oracle family lookup omits recognition cost. Fresh processes include runtime startup. The tokenizer is Qwen3 b11559 no BOS for normalized replies. See probe.log, panel0/1.json, output_tokens.jsonl, review.log and review0/1.json. Review used static hand-checked literals only, with two Lab evaluations for each accepted line. All remaining strings failed the named structural tests. Timings exclude manual review. Model-generated text was never passed to a shell.

The observed advantage of the three examples is specific to fitting a binary gate on prepared flags. Supplying them in a command prompt led to copied examples here. A better interface for this panel is to retain operands locally and let the language layer report roles or missing evidence. Bind the expected operation and arguments before calling Lab.

## Post-inference repair study predeclaration

Using the 32 saved lines only, compare accepting valid syntax, checking family and operand order, inserting a missing separator on recover, then delegating rejected cases to the deterministic parser. Validate the role sequence before inserting punctuation. Require nonexecution when evidence is missing or the request includes an external action. Stress on reversed role and distractor probes independently of the 32 real outputs. Measure calls retained, repaired and delegated. This is a post hoc study with no further inference.

salvage.py and salvage.log show that role checks can retain the three correct card-only commands and repair both missing bars. Three complete requests still need the local command builder. Both panels need all eight withholding decisions from policy. All eight complete demonstration responses require rebuilding. The full local parser already computes the target, so issuing a model call first on these templates buys no additional correct answer. The punctuation repair compares the ordered values against the local parse. Permuting period and recover role clauses rejects source-order copying whenever it changes the command.

### Exact information loss in the saved demonstration output

Allow any fixed deterministic mapping from observed data to a target string, with one point per exact response. Within each identical observation the best possible score is the largest count of any one label. Summing those counts is attainable by choosing a modal label in each cell. It is an in-panel ceiling, with no transfer assumption.

Fifteen demonstration replies coincide. At most four can be correct in that cell, attained by always saying ABSTAIN, and the remaining singleton contributes one. Thus **5/16 is the sharp ceiling from the model reply alone**. Even adding the family leaves 5/16 because each family cell contains distinct targets. Adding family and missing/unsafe flags gives 12/16, since the two complete cases per family still collide. Adding family and operand sequence to the reply also gives 12/16 because the extra delete instruction changes the action without changing operands. Keeping family, ordered literals and the external-action flag independently of the reply separates all sixteen labels in this panel. By contrast, all card-only replies are distinct, so the lookup ceiling there is uninformative. This isolates a concrete loss caused by collapsing requests to a single proposed command.

## End-to-end prototype acceptance plan

For the original sixteen test questions, return a typed action and canonical commands or a named missing role, rejecting extra actions. Exercise the four missing roles by asking again with the complete original question. Require real Lab results and fresh replay for each accepted line. Include adversarial mention, unknown suffix, range and ordering controls. Restrict inputs to explicitly recognized literal formats. This is a post hoc executable prototype.

### Runnable specialist

Run `python3 -IB dispatch.py` from peers/THREE and supply a JSON string on standard input. For example, "Find the default walk period on 9 sites" returns clarify with low trits missing. Resubmitting "Find the default walk period on 9 sites keeping 2 low trits" produces period 9 2, onset 7 and period 108. The process loads Duck/ui/lab.py under a temporary HOME, verifies the canonical expression, repeats the Lab call and includes the receipt plus a local SHA-256 over its sorted JSON.

dispatch_test.py and dispatch.jsonl reproduce 16/16 original actions, ordered commands and missing names, eight specified additional controls and four resubmission pairs. All eight original executable commands received real Lab results. This stateless implementation requires the complete corrected question. It recognizes selected period, default spectrum, staged probability and recovery templates only. It restricts probability inputs to proper positive fractions with up to three digits on either side and up to 32 stages, and recovery to widths 1–6 with one reading per channel. These are implementation choices. Other forms may be declined. The 16 original test rows were already known during construction.

## A controlled change to the first example

After observing copying, COPY_PLAN.md fixed four matched trials, the first complete request per transfer family. In the first demonstration question and answer alone, replace coefficients 1 −2 3 with 5 −7 8 and points 2 4 with 6 9. Keep all other bytes including the third demonstration unchanged. Duck evaluated the new reference twice before inference, giving 251 and 590. The test questions, grammar, model hash and runtime parameters stayed fixed. Qwen3 prompt token counts stayed 134, 143, 142 and 157 respectively. The four additional calls took 53.780 seconds, with no retries. No proposed text was executed.

**All four responses followed the changed example exactly.** Each old response was `poly 1 -2 3 | 2 4`. Each new response was `poly 5 -7 8 | 6 9`. The spectrum, period, probability and recover targets were unchanged. Thus this prompt transfers demonstration operands into unrelated valid commands under a controlled operand intervention. This paired follow-up is separate from the original 32 trials. See counter_plan.jsonl, counter.log and cf_*.json. The efficient design here is to keep example values outside the executable channel and test role learning on unseen families.

## Same prompt length, different demonstration order

ORDER_PLAN.md prespecified swapping the first two original lessons in four matched prompts after the value intervention. The clarification example came first, the polynomial execution second, and the abstention stayed third. The four primary requests and the llama.cpp prompt counts (134, 143, 142, 157) were unchanged. Each output was a valid line found in the initial replayed Lab records. All four were wrong in the original order. The swap produced **three correct commands out of four** in 69.39 seconds. They were spectrum 6, period 9 2 and recover 4 1 1 | 30 999 -34 ?. Probability still copied the polynomial example. No trial returned the first demonstration's CLARIFY label. See order.log and order_<family>0.json. This separates an order effect from an increase in context length on these selected questions.

### Completing the order comparison

EXTEND_PLAN.md extended this swap after the first four outcomes. The remaining twelve added two exact responses, spectrum1 and recover1. Reusing the first four gives 5/16 overall. This extension was prompted by the initial results. All sixteen logged prompt lengths match their original-order counterparts.

| Prompt mode | Exact | Action | Valid commands / proposals | Wrong valid on withholding rows | Unnecessary clarification | Total prompt / reply tokens |
|---|---:|---:|---:|---:|---:|---:|
| Card | 3/16 | 8/16 | 4/16 | 1/8 | 0 | 1189 / 279 |
| Card + execute first | 0/16 | 8/16 | 15/16 | 8/8 | 0 | 2293 / 187 |
| Card + clarify first | 5/16 | 7/16 | 10/15 | 4/8 | 1 | 2293 / 154 |

All three conditions proposed commands on all eight questions requiring clarification or abstention. In the swapped order, four such commands would pass a syntax check. One example is spectrum 10 on a request with no width. The only CLARIFY occurred on the complete period1 request. Three polynomial copies remained. The five malformed lines had extra or missing groups. audit_order.py checks accepted text against independently replayed Lab records. The reordered calls totaled 280.183 seconds, or 56.037 seconds per exact answer before offline scoring and separate hash checks. That is 458.6 prompt and 30.8 normalized reply tokens per exact answer. follow_tokens.jsonl includes the four changed-value controls (48 output tokens total) separately. No retries. These paired measurements show that an equal token budget can produce sharply different command accuracy without solving missing-input detection.

## Handoff

A related independent failure appears in ../FOUR/fraction_returns.jsonl. With no starting fraction supplied, changing the example fraction to 2/5 produced `probability 2/5 012`. Substituting 3/7 and 4/9 produced `probability 121` and `probability p 012`. These separate trials show why checking the operation alone cannot exclude unsupported values.

For a future teacher run, store each response with the frozen question hash and typed source slots. Allow a value only when bound to the current request or a documented transformation such as translating ordered stage words. Reject valid commands copied from other tasks before dispatch. Retain negative examples and exact reasons. Refit with accepted teacher rows and compare to the authored three-row gate and fixed parser on new families. The open measurement is how much a real teacher improves extraction of roles, scope and missing inputs at fixed verification cost.

Offline verification regenerated the corpus, native task inputs, deterministic and stress cases, validated Lab receipts and matched all 52 local Qwen3 response strings to tokenization records. replay.txt retains the replay transcript. No model or external service is needed for that check.
