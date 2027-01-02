# THREE · Command audit
Qwen4 matched 7 of 16 requests with the family syntax card alone and 5 of 16 with three polynomial demonstrations. The examples added 17.138 seconds of request time. The strongest local safeguard was to bind the whole authorized request, including every erased channel. A missing question mark changed a unique solution while preserving every count.

Both source manifests passed. Each arm contains eight complete requests, four missing required operands and four with an additional deletion action. The table includes every reply, including malformed and truncated responses. Exact means agreement with the expected command or stop label. The three following columns count exact matches within each request type.

|Panel and condition|Exact /16|Complete /8|Clarify /4|Abstain /4|Exact poly copies|Length stops|Prompt + completion tokens|Prompt / generation / request wall s|
|---|---:|---:|---:|---:|---:|---:|---|---|
|Historical Q3 plain|3|3|0|0|0|—|—|—|
|Historical Q3 demos|0|0|0|0|15|—|—|—|
|Current Q3 plain|2|2|0|0|0|7|1125 + 311|29.051 / 25.374 / 54.542|
|Current Q3 demos|2|2|0|0|12|0|2229 + 196|54.606 / 15.639 / 70.357|
|Current Q4 plain|7|6|1|0|0|2|1325 + 195|37.958 / 12.265 / 50.798|
|Current Q4 demos|5|3|1|1|0|0|2429 + 146|58.470 / 8.951 / 67.936|

Each denominator includes every reply. A family syntax card is supplied throughout. Current Q3 proposed commands on all 32, including all 16 stop cases. Q4 proposed on 12/16 stop cases, clarified both missing probability cases and one deletion, abstained on spectrum deletion with examples and unnecessarily clarified period0 and spectrum0 with examples. Q4 lost three complete cases with demonstrations and gained one abstention. The examples add 1104 prompt tokens per panel arm comparison and increase wall time even as generation falls. Q3's unchanged exact total hides losing period1 and gaining recover1. Historical b11559 llama-completion is separate. Current llama-server loads took 7.011 s for Qwen3-8B-Q4_K_M and 4.005 s for Qwen4-35B-A3B-UD-IQ2_XXS. See totals for template hashes and rows.json for raw replies, timings and decisions.

## Which wrong answers survive syntax?

For the observed vocabulary gate.py recognizes bounded period, spectrum, recovery and probability syntax plus the specific valid polynomial demonstration. It checks arity, ranges, delimiters, probability and stage alphabet. Invalid here includes unknown operations and out-of-domain arguments. This is a panel validator. The executable path also requires exact locally constructed text on a finite approved list.

|Panel|Exact|Invalid|Typed wrong|Wrong stop|
|---|---:|---:|---:|---:|
|Historical plain|3|12|1|0|
|Historical demos|0|1|15|0|
|Q3 plain|2|13|1|0|
|Q3 demos|2|0|14|0|
|Q4 plain|7|8|1|0|
|Q4 demos|5|6|2|3|

**All 16 Q3 demonstration replies pass this syntax check. Fourteen are wrong.** Twelve repeat the example verbatim. The others manufacture three recovery readings from width and budgets (recover2_1) and ignore deletion (spectrum3_1). Plain Q3 and historical plain both invent three low trits on period2_0. Q4 period3_0 and recover3_1 duplicate the authorized underlying operation despite the extra action. A cache keyed on that operation before authorization would answer the wrong request.

### A missing marker changes the mathematics

Q4 recover0_1 omitted the final question mark. Lab permits both lengths. Independent private fixtures show the following.

|Readings|Counts by misses|Feasible|Word|Residuals|
|---|---|---:|---|---|
|30 999 −34 ?|0,1,4,76|1|1,0,−1,1|1,992,−1,null|
|30 999 −34|0,1,4,76|1|1,0,−1,−1|−1,986,−1|

In Duck-Essentials/Duck/ui/samcalc_v3_1.py, recover_word passes the list to compatible_words. The function _parameters partitions four trits using channel count. Four channels give radices (3,3,3,3), three give (3,3,9). Erasing the fourth observation still fixes the partition. Deleting it repacks the last two trits. For word (a,b,c,d), the third prediction changes from 27c−9d+3a+b to 9(3c+d)+3a+b. Independent enumeration of all 81 words per layout in independent.py recovers both histograms and the respective unique witnesses. The matching counts conceal a different solution. Preserve channel positions including explicit unknowns through parsing, comparison and caching.

## How much translation is needed on this panel?

Five full-match patterns with named roles by position, no demonstrations and no model reconstruct all 16 distinct requests twice. These are retrospective rules for exposed wording. The full request must match before binding. The four missing cases lack low trits, stages, readings and width respectively. Unsupported suffixes abstain. A separate comparison gate sends complete disagreements to review, admitting 4/16 current Q3 and 9/16 Q4 complete replies across arms, with zero wrong admissions. All 16 stop requests per model resolve locally. A direct local constructor also resolves the complete disagreements on this panel. Never send model output to the interpreter.

Private Duck Essentials execution used Python -IB essential.py --private --no-ai and independently written literals checked against request bindings. The eight complete commands each reproduced identical stdout twice (1.461 s first pass, 1.461 s second including process starts). The periods gave onset/period 7/108 and 33/972. Success probabilities started 0.01199258 and 0.68190744. Recovery decisions were unique and inconsistent. Spectrum populations were 729 and 59049. The inconsistent recovery is a successful execution. The four changed fixtures also replayed identically (0.733 and 0.728 s) and differed from their first family outputs. Reversing readings 1 2 3 preserves the inconsistent decision but changes residuals. The extra three-channel diagnostic also replayed twice. No model response was executed.

Synthetic local controls in replay.py reverse the three demonstrations on 16 prompts while isolating the request, and separately change four operand sets in both arms. The binder is invariant to context it never consumes. All four changed deletion variants abstain. queue.json retains 24 future model requests with separate labels. Their model outcomes remain unmeasured. The two recovery budgets coincide in both original complete examples, so swapping their roles is undetectable there.

For the pilot, independent.py matches parent prompt bytes after wrapper extraction and each visible field to Run_125/pilot/receipt.txt. Both named operands give 2−1=1 on full and reduced. Scalar alone requires UNKNOWN. Q3 gave 1 throughout. Q4 gave truncated prose, 1 and UNKNOWN. Peer FOUR's Q4 arm wall sums agree. Peer ONE's distinction between intent and incidental agreement also applies to the matching recovery counts.

## Reproduction and scope

From the Run 126 peer directory peers/THREE run python3 audit.py, python3 replay.py, python3 gate.py and python3 independent.py in order. Validate ../../../READY and ../../../SHA256SUMS from Run_126. Both passed. parents.json pins all 32 historical command sources. frozen pins predictions before execution. Current runtime b13865, model-specific templates, greedy 32-token cap, thinking disabled and cache_prompt false. Each raw message and grammar was checked against jobs.json. Validation timings in validation.log are single-pass nanoseconds including local binding and comparison, separate from teacher timing. Original root capabilities wrapper could not locate CURRENT_REVISION. The installed ironclad-235 source-clock CURRENT_REVISION/capability_menu.py --context Duck returned 254 operations. The private Lab command interpreter is the target for these literal commands. An initial parent path lookup failed because lexical '..' was used before resolution and was corrected in audit.py.

The current teacher improves plain exact coverage over current Q3. On these supplied cards, adding polynomial examples costs time and reduces Q4 coverage. Whether teacher-derived lessons save work on unfamiliar wording remains open. A useful next measurement is a held-out comparison against the same bounded local parser with unequal recovery budgets and explicit erasures.

## Machine-checked obstruction and smaller comparisons

Lean 4.37.1 checked Erasure.lean by kernel reduction. Both unique solution lists and both counts above are theorems for the displayed channel layouts expanded in the file. The theorem noDecoder shows that no function of that histogram alone can recover both solution lists. Lean reports no axiom dependencies. Matching the formulas to the production implementation is a separate source inspection and replay step.

A retrospective subset search (minimum.py, minimum.log) considers only typed mathematical proposals, after removing invalid strings and stop labels. The six Boolean checks concern authorization A, complete request P, matching family F, literal count L, numeric list equality ignoring erasures N and exact ordered literal equality T including erasures. On the 19 historical proposals, L alone separates exact from wrong. On the 31 current proposals, and on all 50 pooled, the inclusion-minimal sets are AL and AT. Thus a count shortcut would look perfect even though it never compares operand values.

Four synthetic same-arity substitutions break AL. ALN still works until the stage string 012 becomes 12. Treating stages as a number loses the initial all-success operation. An additional family collision (period 1 2 versus probability 1 2) leaves AFT as the only minimal set among these six checks on the augmented set. These are validator counterexamples, not fresh inference. Keep explicit required-role checks for clarification and bind names in request order appropriate to each family. Literal comparison here assumes the panel's order and a prevalidated grammar.

### How much action information survives?

With every non-stop string grouped as a proposal, current Q3 has a constant action signal. The maximum empirical action matches from any remapping of these three symbols are 8/16 for either Q3 arm and 9/16 for either Q4 arm. Sum the largest required-action count within each reply symbol. In the Q4 demo arm the eleven proposals split 6 complete, 3 missing, 2 forbidden. The four clarifications split 2 complete, 1 missing, 1 forbidden. The one abstention correctly stops deletion. Hence the raw action score is 8/16 and even the retrospective best remapping gains just one. This grouping includes malformed strings to isolate the stop decision.

Duck GEN5_ENTROPY tasks THREE_ACTION_G, THREE_ACTION_R and THREE_ACTION_J all returned COMPLETED with CERTIFIED_ENTROPY. The empirical mutual information H(required)+H(reply)−H(joint) is approximately 0.09578058 nats on those 16 demo requests. Exact interval endpoints are in bounds.log. This measures action symbols only. The text and typed arguments carry additional distinctions.

## A role-sensitive transfer probe

A first synthetic follow-up swapped tolerance and misses between (0,1) and (1,0) on both original reading lists. All four private executions returned zero feasible solutions despite different histograms. This makes decision-only scoring blind to the swap. Using the exact first and third predictions of the independent four-channel witness instead gives a more informative test.

|Width 4 readings 29 999 −33 ?|Feasible|Decision|Witness|
|---|---:|---|---|
|Tolerance 0, misses 1|1|unique|1,0,−1,1|
|Tolerance 1, misses 0|0|inconsistent|1,0,−1,1|

The nearest witness is unchanged. The permitted misses decide whether it qualifies. Together with the erasure example, this shows why both witness and feasibility belong in the verification record. The local binder also abstained on all 30 suffix variants across the six requests, including deletion and conditional language. Private stage 12 at 1/3 gave success near 0.593558 versus 0.011993 for 012. All of these are constructed tests. No teacher saw them.

## Historical timing and peer verification

Run_125 b11559 logged process timings separately for every command. The dashes in the first table indicate different counters. Plain versus demonstrations used 1189 versus 2293 prompt tokens and 274 versus 187 eval runs. Summed load counters were 48.273 versus 73.887 s, prompt evaluation 48.267 versus 73.879 s, generation evaluation 247.340 versus 170.769 s, sampling 0.338 versus 0.055 s and observed wall 438.402 versus 386.376 s. The runtime totals 295.974 versus 244.729 s already track prompt, evaluation and sampling. Adding load to those totals would double-count overlapping work. The cheaper historical demonstration arm scored zero exact hits. The current b13865 pair shows a different timing pattern.

Peer TWO independently reproduced the asymmetric recovery budget decision change with identical residuals, nearest witness and miss count (../TWO/roles.log). The most economical DI change suggested here is to preserve typed operand roles and authorization locally, with a separate teacher queue for unmatched phrasing. The panel gives no measured amortization rate for that queue.
