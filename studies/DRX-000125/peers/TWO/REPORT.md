## TWO · What the command specialist needs

**A small decision can control a complete calculation.** For the same weights 1 1 1 3, plan and split both report 2. A noiseless yes means posterior halves for the first and thirds for the second. One bit distinguishes the two interpretations if only the raw threshold survives. A local conversion to inclusive cut removes that extra transmission. The reusable design is to keep operands, execution, provenance and full-precision results local, then ask for the missing semantic choice.

**Run the local prototype** from the run's peers/TWO directory. The first line replays the conversation. The second performs the extended checks using retained model and entropy results, without loading weights.

```sh
python3 -B duck_dialog.py --execute < turns.jsonl
python3 -B replay_full.py fresh-status.json
```

The interactive prototype accepts bounded requests and typed replies. The fitted slot learner, model studies and batching tests are separate experiments. None changes the installation.

- **Teach the distinction the calculator needs.** With a fixed role vocabulary and six possible slot orders, one aligned recovery command with distinct arguments taught the order for 36/36 complete test requests. The two guide examples alone covered 12/36 because tolerance and miss allowance both equal one. At width two or greater, the clean decoded word cannot distinguish zero tolerance with one miss from tolerance one with zero misses. The contrast experiment below gives a minimal correction.
- **Use model calls selectively.** On a fresh 12-instruction test, pairing two Qwen3 letter choices on unfamiliar requests increased correct decisions from 6 to 8 without a wrong execution proposal. It cost 89.64 seconds per additional correct decision on this CPU. This panel favors a local check and a specific question when the role is missing.

- **Route before translation.** Duck's current Qwen3 scalar path accepted none of 141 Lab examples at the expression validator. The actual five-prompt scalar baseline handled the two expressions and declined the missing radius and both Lab requests. A separate typed branch can cover the latter. Full-guide prompts require over 20,000 Qwen3 tokens against the installed 2,048-token context. On the frozen first pass zero runtime guide examples gave the same 16/17 decisions as all five guides because the grammar was already in code.
- **Track roles through the whole conversation.** The original parser proposed syntactically valid commands on 32/102 negative requests in the fresh rule panel. Whole-clause parsing eliminated these errors on that panel. Clause-indexed slots then completed 60/60 incomplete compound requests, up from 0/60, without partial execution.
- **Verify the returned experiment.** The documented custom walk example asks for width 4 and returns 2. The direct SAMcalc route and an explicit shift-and-reindex alternative agree on 1,536 grid cases. No installation was changed.
- **Optimize the work that follows selection.** For 96 repeated Poisson requests, grouping lowered median execution including parsing and mapping from 528.5 to 15.0 ms. Directed scientific intervals preserved the tested positivity and separation decision in 3,672 bytes instead of 79,213 for mean 2.
- **Evidence boundary.** The interactive adapter uses rules. A separate learner fits argument order from synthetic command labels. The measured Qwen3 calls are prompting. The Qwen4 setup failures leave teacher-generated training effects pending. The measured capabilities apply to the stated vocabularies and panels.

### A. Learning the right command from examples

#### Teaching data that distinguish a role swap
Lab.md:25–26 shows two recover examples with the same header 4 1 1. One replaces the last reading with an erasure. An aligned demonstration that supplies named inputs and the command but omits the role prose leaves tolerance and allowed misses interchangeable. Repeating the equal header does not resolve it. One supplemental example with header 4 0 1 suffices. ROLES.md, roles.py and roles.json record the candidate permutations and actual Lab commands. The moment example has distinct signed slots −2 and 2. The preliminary expectation of two survivors was corrected before testing. Removing signs does leave two choices.

**General demonstration count under this restricted grammar.** Fix the verb, arity and role labels. The only unknown is a permutation of scalar positions. Write each role's values across demonstrations as a column. Exactly the permutations within classes of identical columns survive, giving the product of class-size factorials. Distinct columns suffice, and identical columns admit a transposition witness. For an all-equal k-slot base and independent binary per-role increments, b further examples give at most 2^b signatures, so ceil(log₂ k) additional examples are necessary and sufficient when all constructed tuples are legal. With one changed role per example, k−1 suffice and are necessary because two untouched roles remain interchangeable. For floorsum 1 1 1 1, simultaneous increments in 1 1 2 2 and 1 2 1 2 reduce the survivors 24→4→1. Single changes gave 24→6→2→1. An arbitrary legal tuple with all entries distinct needs just one example. These counts assume aligned roles, with no learning of the words that name them.

#### A fitted six-policy specialist
role-cards.jsonl supplies 12 synthetic recovery demonstrations with independently executed and replayed Lab receipts, three clarification labels and one cancellation. R00 binds width 2, tolerance 0 and one miss in the command recover 2 0 1 | 0 0. Its clean word alone cannot reveal the tolerance order. Its **executable command label** can. These are authored examples with real calculator outputs, separate from teacher model returns.

role_fit.py fits the six possible permutations of the three named scalar roles by eliminating inconsistent mappings. Names, lexical patterns, list order, delimiters and refusal policy are supplied. The legal roles and their argument order are different pieces of information. If surviving permutations would print different commands, this learner asks for clarification. The transfer panel in FIT_ROLES.md consists of 136 distinct width-four and width-five requests after duplicate removal, with clause order permuted, 36 complete, 64 incomplete or duplicated and 36 canceled. This is within-family slot-order learning. It does not teach an unseen operation or the meaning of arbitrary prose.

|Aligned training|Maps retained|Correct decisions|Executed correctly /36|Unnecessary clarifications|Unsupported execution|
|---|---:|---:|---:|---:|---:|
|None|6|100/136|0|36|0|
|Both guide command examples|2|112/136|12|24|0|
|R00 only|1|136/136|36|0|0|

All 12 executions under the guide condition had equal tolerance and miss values. With R00, fitting took 7.6 µs, selection across the panel 0.74 ms and Duck dispatch about 81.8 ms, or 0.61 ms per correct decision including refusals. These are single-run timings. The guide prose itself spells out the order. The comparison specifically measures example-only identification with named roles. It gives a direct curriculum recommendation. Choose a demonstration with **distinct slot values** and retain the actual ordered command. If only answers can be labeled, pair it with an observation that makes the two interpretations disagree.

#### Why answer-only teaching can hide the error
For ordinary n-trit signed readings with n channels, write F(w) for the ordered integer result. The exact minimum over distinct words of max_i |F_i(u)−F_i(v)| is **D=3^(n−1)**. Equality occurs exactly for a change of one in a single trit.

From samcalc_v4_3.py:4472–4476,4903–4921, channel i reads the digit at i first with positive sign, the remaining higher indices negated, then the lower indices positive. Every channel bijectively encodes the word by signed cyclic permutation of balanced digits. If a trit difference has magnitude 2, its channel has absolute difference at least 2D−2(1+3+…+3^(n−2))=D+1. Otherwise each nonzero difference is ±1. A lone change attains D. For multiple changes, order their positions cyclically. To oppose the leading term in every changed position's channel, the next nonzero difference would have to have the same sign along increasing positions and the opposite sign across the wrap. These conditions conflict. In at least one channel the next nonzero term reinforces the leading one, and its place value exceeds the sum of every lower place. That channel exceeds D. The empty tail at n=1 gives the same conclusion directly.

distance.py used installed Lab readings and an independent integer comparison of 298,389 unordered pairs through n=6. All 4,010 minimum pairs had the stated form. For clean inputs an immediate compact representation follows. Each channel's remaining digits contribute at most (D−1)/2 in magnitude, so rounding the channel divided by D to the nearest integer returns its leading trit. The n recovered trits identify any of 3^n words, minimal among fixed-length ternary encodings. This compression assumes clean readings. It does not retain individual channel errors.

For n≥2, tolerance 0 with one allowed miss and tolerance 1 with zero misses return the same unique word on every clean, full input. In the former case one exact unaffected reading suffices for uniqueness. In the latter D>1 excludes any second word. The full histogram still distinguishes these rules. At tolerance 0 every other word misses all channels. At tolerance 1 at least one neighboring integer in a selected channel is attainable by another word, which then misses fewer than n. Among all 117 clean words at widths 2–4, the decision, count and word agreed in 117/117 and full receipts differed in 117/117. Substituting 999 at one position gave 423/423 unique versus inconsistent. The initial roles.py call stopped on a missing regex import before dispatch. The corrected script preserves the successful trials.

#### Smallest single-channel contrast
For n≥3 the least absolute integer change in one reading that separates the two answer policies on a clean word is **2**. At tolerance 0 with one miss, the source survives and any feasible word shares at least n−2 unchanged exact channels with it. At tolerance 1 with zero misses a unit change retains the source, and no competitor is within two of its clean reading vector because D≥9. A change of two excludes the source. A competitor would have distance at most three from the clean vector, again impossible.

Width two behaves differently. SMALL.md initially predicted the exact one-miss policy would always remain unique. In 60 of 1,692 cases this prediction failed. Each of the two channels alone determines a word. A changed channel inside [−4,4] now describes a second word, while its untouched partner still describes the source. Thus one unit suffices for a contrast here. For example after changing [0,0] to [1,0], exact one-miss reports two feasible words while tolerance one returns the source uniquely. If the replacement is outside [−4,4], only the source remains under exact one-miss. The correction matched all 216 additional width-two replacements from −6 to 6 excluding the original channel value. For n=1 the exact one-miss rule accepts all three words, even without a perturbation.

small.json retains the initial predictions and observed returns. SMALL_CORRECTION.md and correction.json record the correction. Across widths 3–4 every ±1 case retained the same unique answer and every ±2 case gave unique versus inconsistent. A useful teacher pair therefore asks for recovery at the two different budgets on the same minimally changed vector. The output label should retain the ordered parameters and feasible set size. A clean decoded word alone cannot reveal the swap.

A separate sweep used zero and all-positive source words at every width 3 through 16, all channel positions, and errors −2, −1, +1 and +2. All 1,064 additional pairs of Lab returns agreed with the width-three-and-up rule. broad.json retains each clean vector and both command lines and receipts.

### B. The installed interfaces and the retrieval decision

The installed assistant_local.py prompt requests one numerical expression. Its character grammar excludes the vertical bar needed for grouped polynomial inputs. Lab.md requires one command per line. An ordered list allows validation before any execution. See DESIGN.md for the predeclared comparison.

#### Where the installed translator stops
**0 of 141 installed Lab representatives pass the calculator expression gate after proposal.** The positive control sqrt(2) passes. Of those same representatives 101 fit the Qwen3 output character grammar in assistant_local.py, so widening that grammar alone cannot deliver Lab support. Duck/ui/desk.py calls lab.receipt before translation, and validates the proposal as a scalar expression at lines 295–298. There is no return to Lab dispatch there. In mathdesk.py:53 onward, the name whitelist is the nine scalar functions and pi. Every installed Lab verb is outside that set. This constrains literal Lab syntax independent of which weights propose it. Equivalent scalar formulations for particular questions remain possible.

I recommend a separate typed Lab plan branch at proposal review, preserving the scalar validator and human review. Bind operand slots to question spans or trusted earlier steps. Validate a bounded verb-specific record and render its one-line input locally. Use lab.receipt directly for this route. Keep export, research and other session actions out of the proposal vocabulary. The catalog is larger than the tested router. No installation was changed.

#### Guide indexing
MENU_PLAN.md defines the static comparison. Across the five guides (74,141 raw bytes), all 141 installed verbs occur as words. Only 89 appear as first tokens in fenced Lab examples. A shortest complete line per such verb costs exactly 1,825 bytes including one newline each. Each line covers only its first verb, so any complete selection must pay at least the sum of those 89 minima, achieved by menu.json shortest entries. Choosing the first instead costs 1,828. The three-byte difference is recover at lines 25/26 and complexball at 298/299. Those alternatives change the erasure status or operation. Optimize for requested roles before byte length.

Literal installed examples occur as substrings with token boundaries for 135/141 in Lab.md across all formatting. Missing literals are decode, airyai, airybi, ei, fastspectrum and settings. For example Lab.md:184 uses airyai 0 where the menu uses airyai 1. Lab.md:208 gives orbitread in an indented block missed by a fenced-only reader. Build vocabulary from lab.EXAMPLES, then link explanations across formats. These checks validate strings without executing the catalog. Both static outputs replayed byte for byte.

#### Finding the operation before knowing its name
The token comparison in the next section selects examples after routing. To address the earlier decision, retrieve.py searches 141 installed verbs using only the question and guide text. RETRIEVAL.md specifies the development and held families, scores and tie convention. retrieve.tsv includes named and indirect requests with matching executable labels. All 14 direct labels produced Lab receipts. No search output was dispatched.

Whole-line scoring over the five guides identified **0/10** indirect held-family requests uniquely, with two correct targets inside top ties. Literal verb priority also missed all ten indirect targets. A word such as “weights” names an installed command and is also an operand in split, plan, update and faults. A line mentioning several commands assigns the same explanatory text to all of them. The all-guide index took 4.67 ms to build, and ten indirect searches returned 414 candidate bytes in 1.04 ms. These cheap candidates yielded no uniquely correct decision.

A repair in sentences.py assigns each Lab bullet sentence to the last sentence-initial verb. Prioritize a leading command name and remove other verb words from the lexical query. This reached 10/10 named and 7/10 indirect on the known panel. The indirect failures were faults versus update, decode versus readings, and period versus walk. The ten indirect queries took 1.08 ms and 196 candidate bytes. The original held set became development evidence for this repair.

A separate test froze markup.py before composing transfer.tsv. Stripping paired Markdown bold markers before identifying sentence subjects increased indexed verbs from 51 to 67. On nine new observation and strategy families, unique verb retrieval went from 0/9 to 9/9 for both the named and indirect forms. All nine direct labels ran. On the earlier indirect panel it remained 7/10 and the faults tie became an incorrect update. The small second panel deliberately exercises bold headings. This isolates a specific guide parsing failure. A lexical hit should serve as a candidate for typed validation rather than authorization to execute.

#### Qwen3 token budget
cost.py uses FOUR/tokens.py with llama-tokenize b11559 offline, no BOS and a transient GGUF tokenizer header with zero tensors. Pilot counts reproduced 119/45/52 in full/missing/reduced order. These are prompt-body counts for the frozen 17 questions with one instruction and optional context, plus separately tokenized original compiled JSON predictions. The requests and outputs were never sent for inference.

|Context|Input total|Range per question|Output total|
|---|---:|---:|---:|
|Five guides|349848|20574–20591|142|
|Example per predicted verb|639|24–79|142|
|No example|498|24–41|142|

Even the smallest full prompt exceeds assistant_local.py's 2,048-token context. All seven example lines together consume 74 tokens before an instruction. In this measurement guide indexing took 0.410 ms and 17 cached lookups took 0.081 ms after routing. Selecting by predicted verb already requires identifying the operation. It therefore measures post-routing payload, with no evidence of model accuracy or savings on unfamiliar requests. A completed deterministic plan can go directly to review with zero inference tokens.

### C. Command selection, grammar and dialogue

#### Frozen first pass
DESIGN.md and cases.tsv specify seven Lab verbs, seven development questions and ten transfer questions including compositions. The split tests handcrafted rules with known vocabulary. Run `python3 -B check.py new-run.json` from TWO. Compare run.json fields except timing. It includes source hashes, versions, literal returns and the 11 distinct direct UI trials (isolated HOME, private, no AI, default 24 digits). The separate in-process lab.receipt check used 50 digits throughout. The SAMcalc experiment API rejected the legacy commands with Unknown experiment. Duck/ui/lab.py routes them to SAMcalc. The root capabilities launcher lacked its script so the installed ironclad CURRENT_REVISION/capability_menu.py --context Duck supplied the menu.

|Arm|Exact plans /17|Accepted lines|Unnecessary refusals /11|Unsupported executions /6|Guide tokens|µs per correct|
|---|---:|---:|---:|---:|---:|---:|
|Gold direct including six supplied refusal labels|17|13/13|0|0|0|388|
|Full guide available|16|13/13|0|0|283849|442|
|One example per verb|16|13/13|0|0|82|406|
|Remove last required card|6|0/0|11|0|14|46|
|Compiled rules|16|13/13|0|0|0|399|

These are deterministic context budgets. The full and selected arms use the same cached verb index and check only the example prefix. The missing arm deliberately enforces that check. No model consumed these contexts. Python regex word runs or individual non-space punctuation count as lexical tokens. Questions and JSON answers total 253 tokens for each 16-correct arm. Indexing took 0.308 ms once. Selected routing took 0.319 ms, execution 6.169 ms and receipt comparison 0.013 ms over all rows, with no retries or result cache. Single-pass elapsed excludes startup, indexing, token accounting and separate UI trials. Run order can affect timing. With compiled rules allowed, zero runtime guide tokens attains the same decisions, the nonnegative lower bound. This moves knowledge into code. If literal example attestation is required, one line per distinct verb suffices and removing the only matching line blocks that verb by definition.

**The semantic witness** is “With 3 low trits find period on 9 sites”. Both period 3 9 and period 9 3 execute. Only the latter binds the units correctly. Development was 7/7 and transfer 9/10. Swapping the two groups of poly also executes and changes the result. For Poisson mean 3, above 4 gives approximately 0.184737, while at least 4 gives 0.352768 via strict cut 3. Two independent ordered two-command plans ran and three incomplete or unsupported compositions emitted no partial commands. Dependent result reuse was outside this first vocabulary.

The Qwen3 pilot is development evidence for receipt reading only. The default installed model path was missing and the alternate Qwen3 weights exceed the peer memory allowance in file size. This first pass used no inference. The subsequent serial Qwen3 probe below succeeded using the pilot paths. Qwen4 teacher evaluation remains pending.

#### Unit binding repair
The period witness led to a restricted unit parser in slots.py. Each required label must occur once and consume its own integer. On all two orders of the period slots and all six orders of walk slots, plus a deletion and a duplication for each, exact decisions rose from 18/24 to 24/24. Four original errors emitted an executable-looking wrong plan and two declined. All eight repaired positive plans produced Lab receipts at 24 digits. This is a targeted repair test, with one numeric tuple per verb. The parser covers single labeled clauses. The original ordered planner remains separate. Reproduce with python3 -B slots.py slots-replay.json.

#### Whole-request grammar
The strict.py repair consumes every clause, recognizes limited polite framing and case labels, binds walk and period numbers to their units, and distinguishes cancellation from incomplete input. Its predict interface handles one command and plan handles up to four independent clauses. Dependent clauses use the separate chain.py protocol. Custom walks are excluded here.

STRICT_PLAN.md and strict.sha256 precede challenge.py generation. The known 55 examples include the original panel plus selected FOUR and ONE cases. The fresh 146 distinct synthetic questions after grammar freeze include unit permutations, deletions, duplication, interruptions, conditional and alternative language, polite wrappers, completed and partial compositions. These probe the seven known verbs with new combinations, not independent human language. The 146 include 44 executable requests, 60 clarifications and 42 abstentions.

|Panel and parser|Exact plans|Lab lines accepted|Unnecessary refusal|Command proposed on negative|
|---|---:|---:|---:|---:|
|Known original|38/55|30/30|9/31|6/24|
|Known strict|55/55|33/33|0/31|0/24|
|Fresh original|79/146|64/64|18/44|32/102|
|Fresh strict|146/146|51/51|0/44|0/102|

All lines from both versions were syntactically accepted. Only exact intent scoring revealed the difference. Offline synthetic scoring used bounded Lab calls, no session actions. On fresh rows strict selection cost 2.119 ms, execution 21.708 ms and checking 0.083 ms, about 164 µs per correct decision versus 253 µs originally. Single pass excluding startup, zero retries, no result cache or guide fetch. The finite grammar needs no model calls on these patterns. This estimates the benefit of local role binding before asking a model to handle unfamiliar language. Two passes matched after removing timing.

#### Integrated prototype and clarification loop
Use `python3 -B specialist.py` from peers/TWO with one question per stdin line to preview JSON plans. Add --execute to run recognized plans through the installed local calculator. No model is loaded. For example, “Multiply 1 2 by 3 4 then evaluate the product at 1 -1” selects the coefficients handoff. “Plan one question with weights 1 1 1 3 then update for a noiseless yes” selects the strict comparison conversion. Custom walk triples matching the supported template use the direct API. The recorded walk_digits(m,n,k,j1,j2,j3) text is a trace label for walk_digits(m,{(j1,j2,j3):n},k), not a Duck prompt command. The integration exposes a restricted subset of the installed menu. It leaves the installation and model settings alone.

integrate.py scored 229 labeled rows (227 distinct questions). This combines 201 known and generated grammar cases, seven chain cases, five Qwen3 questions with target actions, and 16 additional integration rows. All matched action or exact ordered command labels, with 92 executions yielding 110 recorded commands, 83 clarifications and 54 abstentions. End-to-end first pass took about 62 ms excluding imports. These counts are regression and integration evidence. In particular two scalar templates were implemented after the Qwen3 baseline. Of the 83 clarifications, 58 were generic requests to restate the experiment. Choosing to ask and successfully obtaining the specific missing operand deserve separate scores.

The dialogue.py adapter binds one outstanding typed slot to a session. Start with Session().start(question) on a retained Session instance. For a targeted prompt call its answer(ticket, slot, value) with the returned ticket, the first missing field and a string value. This adapter executes once all roles are bound. A new request replaces the pending one. The ticket is local state for matching replies within the process. Generic requests have no ticket and require a new complete question.

In dialogue.tsv, 18 targeted conversations required 20 valid replies. All 18 produced the expected ordered commands with no early execution. Wrong ticket, wrong slot, appended instruction, appended unit and spent ticket each ran once per reply. None of 100 dispatched. The two-question walk examples preserved the earlier clause while collecting both steps and precision. The threshold comparison example produced different updates from the same question after “below” versus “at most”. The first test harness split a bracketed coefficient list on its comma. Restricting the delimiter to commas before another named field fixed that reader. Two full runs matched except timing. These checks cover the specified dialogue templates. Untyped questions still need restatement.

#### Follow-up repair and runnable interface
FOUR's preserved integration_rows.json exposed divergent parsing of complete and partial requests. Extra whitespace and leading Please or Case 43 wrappers each gave 0/6 completed follow-ups. On the bad-value then correct-value tests the original adapter completed only 3/6 because an invalid width could consume a pending slot.

Use `python3 -B duck_plan.py --execute < turns.jsonl` from peers/TWO to replay the repaired JSON-lines session. Without --execute, submit question objects for plan preview only. For an interactive local session send a JSON object with a question string, then respond to a typed clarification with its integer ticket, slot name and string value. Keep one process per session. turns-out.jsonl shows a rejected width 11, correction to 10, rejection of the spent ticket, a threshold clarification and dependent experiments.

retry.py normalizes the entire request before both parsing paths and checks width, trit and comparison domains before consuming the ticket. On the 36 supplied interventions the original adapter completed 15/36 dialogues and recognized 34/36 direct requests. The repair reached 36/36 on both. Another 12 combinations with triple spacing, framing and a bad value followed by correction went from 0/12 to 12/12. The 18 earlier dialogues still completed, with no execution on the 100 control replies. This is targeted repair evidence. No trained model is embedded in the prototype.

#### Which question did that value answer?
The first repaired session retained a single unresolved slot. On the 60 ordered lists of two to four distinct incomplete clauses chosen from Poisson, walk, spectrum and period it completed 0/60. It found a gap at the end but could not reattach earlier missing inputs. No partial experiment was run.

**Current interactive route** from peers/TWO is python3 -B duck_dialog.py --execute. Send the same JSON-lines format as turns.jsonl. The current session in scoped.py retains the ordered clauses and one pending ticket, slot, clause index and template. It checks all clauses, asks for the first unresolved role, substitutes only in that clause and rescans before execution. Its isolated interactive example replays identically to turns-out.jsonl.

After repair, 60/60 completed with 240 typed replies and no early commands. The bounded in-process replay took 162 ms over those conversations. Another 18/18 cases repeated the same clause with different answers in forward and reverse order. All 18 companion trials handled an out-of-domain answer followed by a correction, a stale ticket and cancellation via a new question. The original 18 dialogue cases and 100 control replies also retained their expected decisions. BATCH_PLAN.md, batch.py, scoped.py, scoped_check.py and transfer_batch.py retain the split and executable checks.

**A lower bound for unordered replies.** Suppose four identical spectrum requests need ordered results, and the receiver knows the four distinct widths {4,6,8,10} but only as an unordered collection. All 24 assignments produce different command lists and ordered result lists in batch-order.json. The populations alone distinguish the widths. Any additional fixed-width message naming the assignment must have at least five bits since 16<24≤32. An index in lexicographic permutation order attains five. A serial request and response stream preserves order directly. This bound concerns the ordering information lost by pooling, not a minimum for dialogue ticket length.

### D. Transfer between experiments

#### Dependent experiments need a named result
**Duck's ans stayed 37 in four of four sessions** after a Lab command. A specialist can issue an ordered plan with a named result field and leave the calculation and substitution to the local adapter. In chain.py the first command returns an integer list. A checked renderer binds coefficients into poly or channels into recover. All four completed both steps, both incomplete requests clarified and an extra unsupported instruction abstained. The two templates are supplied, with no training. The UI used isolated HOME and 24 digits, with 181–187 ms per whole session in this run.

|First input|Second command|Observed|
|---|---|---|
|multiply 1 2 &#124; 3 4|poly 3 10 8 &#124; 1 -1|21, 1|
|multiply 2 1 &#124; 3 4|poly 6 11 4 &#124; 1 -1|21, −1|
|readings for +0--|recover 4 0 0 &#124; 31 13 -15 -19|unique +0--|
|readings for -0+|recover 3 0 0 &#124; -10 -4 6|unique -0+|

The two products agree at 1 and differ at −1. Keeping only that first evaluation loses the distinction. The entire chain can stay local after planning. Four compact JSON list payloads total 41 bytes versus 403 bytes of canonical first receipts. Those savings apply to serialization of operands, while retaining the local receipts for verification. The edge case multiply 1 0 | 1 kept [1,0].

The explicit handoff contract requires the actual receipt of the planned first command. Four clean and twenty altered handoffs exercised missing fields, scalar substitution, swapped authentic records, changed first entries and changed command labels. Shape checks accepted 10/20 invalid records (0.175 ms over all 24). Comparing with independently retained local bytes or recomputing the expected command accepted 0/20 invalid and 4/4 clean (0.122 and 0.603 ms respectively, excluding initial cache creation). Only clean candidates ran. No retries. A cached reference must be trusted and indexed by the intended step. For an unsolicited receipt use the planned command for replay. Merely replaying the received command can validate a different problem.

CHAIN_PLAN.md, chain.py and chain.json contain expectations, code and evidence. The first serialization failed on a missing Path import after execution. The import was added and two reruns agreed on every non-timing field. All controls in this section are local UI checks.

#### One bit of meaning can change the posterior
Lab.md, Decisions and sampling, and samcalc_v4_3.py:4839–4880,5026–5047 define two thresholds. A plan node h asks i<h. A split cut c asks i≤c. Both update and faults consume an inclusive cut. For a one-round plan use h−1. For split keep c.

**Same weights, same reported number, different posterior.** With 1 1 1 3 the plan root and split cut both equal 2. A noiseless yes after the plan gives update 1 yes 0 | 1 1 1 3 and posterior [1/2,1/2,0,0]. After split it gives update 2 yes 0 | 1 1 1 3 and [1/3,1/3,1/3,0]. With raw threshold, weights, reply and noise fixed and source otherwise unavailable, at least two distinguishable messages are necessary. A single strict/inclusive bit suffices. If the sender canonicalizes to an inclusive cut, the receiver needs no extra bit for this update. Keep the original operation in the local receipt for replay.

The objectives also differ. For a list of length n and prefix mass L out of total T, one-round plan minimizes (hL+(n−h)(T−L))/T. Split minimizes |2L−T| with earlier cuts breaking ties. For weights 2 1 1 1 the plan chooses h=2 and split c=0. The first test of membership is different even after indexing conventions are reconciled.

CUT_PLAN.md and cuts.py cover all 1,089 positive weight vectors of lengths 2–6 over {1,2,3}. The selected partitions differ for 198 and 59 have exactly equal raw numbers. The grid used 11,446 distinct per-row Lab calls with reuse within each row. For both yes and no, all 2,178 plan transfers and all 2,178 split transfers matched predicted index sets in faults and positive supports in update. Copying h directly yielded 2,142 accepted wrong updates and 36 rejected boundary cuts. Every valid raw-copy error flips membership of index h. In three additional zero-weight cases, four of six raw-copy update supports or impossible observations matched despite all six faults sets differing. For [1,0,1], moving index 1 across the boundary changes the index set but leaves its probability zero. Retain the predicate as well as posterior support when the task concerns possible indices.

cuts.json includes the returns, inputs, failures, versions and an isolated 84-line UI session. In-process grid plus held cases took 291 ms including orchestration. Replay matched excluding elapsed time. These are local controls. The differing boundary conventions are documented behavior, and the defect in the control is copying a number without its comparison operator.

#### Cost of reconstructing threshold meaning
For the positive grid sampled uniformly, independently choose plan or split with equal probability. This distribution is explicit, not an estimate of user behavior. Let R be the raw threshold and S its source verb. Given R, the inclusive cut uniquely determines S and vice versa. The counts for R=0,…,4 were 42,403,876,850,7. Native GEN5_ENTROPY tasks TWO_CUT_RAW and TWO_CUT_BOTH completed with CERTIFIED_ENTROPY in nats. Duck divided the crossed endpoint differences H(S,R)−H(R) by log(2). Both endpoints displayed 0.572863998908151633086872 bits at 24 digits. This is the conditional entropy of the needed cut given R.

Given the weights too, recomputing both choices identifies the verb except at the 59 equal-number vectors. There the two remain equiprobable, so conditional entropy is exactly 59/1089 bits (about 0.05418). A receiver with both algorithms can request one bit only on ties. The saving requires recomputation. A sender already holding the predicate can instead normalize it to an inclusive cut before transmission, leaving zero residual uncertainty about the event. These are costs for recovering the event. Computing the posterior still requires the prior and reply model.

tag.py makes native payloads from cuts.json. The --full console displays were truncated at 12,000 characters and failed JSON parsing. The complete native return files were copied into raw-return.json and both-return.json. tag_read.py and tag-read.json retain the endpoint conversion. The original clipped text remains in *-truncated.txt.

The saved teacher records inspected here show an unknown qwen4 pre-tokenizer in ../../../q4.log, an empty ../../../q4.out and a separate name resolution error in ../../../teacher/setup.log. No teacher examples or measured teacher improvement can be inferred from those setup failures.

#### Installation finding affecting correct commands
**The published custom walk example asks for four trits and returns two.** Lab.md:39,46 and Duck.md:86,93 specify walk m count k followed optionally by three jumps. In Duck/ui/lab.py:153–161 the width is parsed from the last operand. This is correct for period and the default walk. For a custom triple it uses the third jump and ignores the requested width. The example walk 27 1000 4 0 1 2 returns scale 890, width 2 and first residues 7,7,7. Direct SAMcalc 4.3 walk_digits at width 4 returns scale 890 and 25,52,25. Merely spelling out the default jumps changes walk 9 5 3 from width 3 to width 1. The executable command can match the guide and the intent perfectly while this UI returns a different experiment.

**Recommended fix** after arity checks, take width from a[1] for period and a[2] for walk, retain the 1–64 check and pass a[3:] only as jumps. Validate receipt width against the requested slot. This installation remains unchanged. Until repaired, prefer direct SAMcalc walk_digits(m,{triple:count},k) for custom walks. Decline an unverified literal UI route if a direct call is unavailable.

**Reversible UI alternative** when the user permits an equivalent experiment. Set δ=k−last jump and add δ to all three jumps. The final operand is now k. Every path after n steps is translated by nδ in the cyclic ring. Translation permutes site counts and preserves the common reduced scale. Expand the repeated result block and read original site i at shifted index (i+nδ) modulo m. For the guide example the alternate is walk 27 1000 4 2 3 4 and the shift is 2000 ≡ 2 modulo 27. Retain the substitution and index map together. This follows from the per-path translation and requires no distribution fitting.

WALK_PLAN.md and walk.py specify a Cartesian grid with m in {3,9}, counts 1,2,5,17, widths 1,2,4 and all 64 ordered triples from −1 through 2. In the 1,536 grid cases, literal Lab dispatch returned 256 matching receipts, 512 wrong widths and 768 errors. Shifted dispatch with inverse indexing matched direct SAMcalc scale, width and expanded residues in all 1,536, plus five targeted cases. Whole-grid direct calls took 106.8 ms, shifted UI adapter and comparison 124.1 ms. Literal dispatch took 63.4 ms including errors. Times exclude process launch. walk.json includes seven paired CLI demonstrations, the full in-process grid, errors, source hashes and timings. Two runs matched after timing removal. This isolates a UI operand binding defect using the same mathematical engine on both paths.

### E. Measured language model behavior

#### Real Qwen3 translation through the existing interface
The pinned runtime and model were available via the pilot paths. The installed assistant_local.propose verified both identities and completed all five predeclared synthetic requests serially. q3.py recorded process arguments and returns without changing the prompt, grammar, sampling or 100-second timeout. The model is Qwen3-8B-Q4_K_M running llama.cpp b11559, CPU, three threads, greedy, context 2048. These are real prompting observations, separate from the teacher and the deterministic specialist.

|Request|Actual proposal|Direct Duck reference|Input tokens / eval runs|Elapsed s|
|---|---|---|---:|---:|
|Disk area, radius 6|pi*6**2|113.097335529232556584655|131 / 5|27.63|
|Subtract square of 7 from square of 12|12**2-7**2|95|133 / 8|26.33|
|Disk area, radius absent|UNKNOWN|ask for radius|127 / 1|15.57|
|Find spectrum for width 6|UNKNOWN|spectrum 6, population 729|125 / 1|15.43|
|Poisson mean 3 above 4|UNKNOWN|poisson 3 4, approximately 0.184737|127 / 1|15.28|

Qwen3 returned 5/5 expected responses under the single-expression contract, including the three UNKNOWN outputs. Both scalar proposals matched the predeclared references exactly and passed validation. The missing-input case avoided a guess. The installed response does not specify which input to ask for. Relative to the broader four executable targets, two were answered and two were unnecessary refusals. The strict router supplies the two missing Lab commands. This is a small paired baseline. A local dispatcher can recognize structured Lab requests before the cost of an expression-model call.

Total proposal time was about 100.25 seconds, or 20.05 seconds per contract match. One process per question, no generation cache or retries, with the installed file identity cache reused in Python. Token and generation counts above are the runtime's prompt-eval tokens and eval runs. Exact stdout, stderr, argv, hashes and elapsed times are in q3.json. q3_review.py sent only independently reviewed fixed references to isolated Duck and retained q3_review.json. Q3_PLAN.md specifies the panel. The weight slot was released to THREE after the fifth call.

#### Which cheap checks catch real proposal errors?
filters.py inspected all 32 of THREE's saved constrained Qwen3 proposals with their supplied family cards. This is a paired postprocessing comparison on existing outputs. No generated commands ran. Three proposals matched the fixed labels, 29 did not. All four filters retained all three matches. Wrong proposals admitted were 11 by matching the card verb, three by matching the unordered literal operand multiset, two by requiring both, and zero after enforcing order, the relevant syntax and rejection of external deletion requests. The three literal-preserving mistakes were duck 2/5 210 and two recover commands missing the separator. The latter two contain the intended data. A typed renderer could insert the bar after the three header values for independently validated recovery inputs.

This last check fits plain data-copy prompts in argument order. On 15 targeted counterexamples, the bag check kept only 4/8 valid and admitted 6/7 wrong. The ordered check kept 3/8 valid and admitted 2/7 wrong. A request mentioning trits before sites needs reordering. A leading case number is metadata, and a question mark can end a sentence or denote a missing reading. The word “not” can cancel a request while leaving the same numerical operands. Getting the right answer requires the association of each token with its role. See FILTER_PLAN.md, filters.json and controls-filter.json. The first 19 outputs and the final 32 are nested, so the first tally is not an independent test.

#### Forty real one-token Qwen3 decisions
When an earlier step already supplies weights, threshold and reply, the remaining uncertainty may be a comparison operator. Four distinct outcomes strict, inclusive, clarify and abstain require at least two fixed-length bits if all are admissible. Four labels attain this message bound. The model still has to choose the right label.

CHOICE_PLAN.md and CHOICE_EXTENSION.md freeze ten synthetic instructions and two opposite letter mappings per instruction. Both conditions supplied a legend naming the plan and split conventions. One also included “Weights 1 1 1 3, threshold 2, noiseless yes.” The shorter condition removed this full sentence. The base prompt therefore exposed the static numerical state although only the local renderer used it in the calculation. Prompt change includes the affirmative reply as well as the numbers. These are paired greedy choices, not 40 independent questions. No model-generated commands ran. Both possible approved threshold commands have separate Duck receipts in choice-calls.json.

|Context|Valid letters|Correct|Wrong comparison /12|Unsupported dispatch /8|Input tokens|Generation wall time|
|---|---:|---:|---:|---:|---:|---:|
|With fixed state|20/20|10/20|3|7|2108|220.78 s|
|State omitted|20/20|14/20|2|4|1728|208.95 s|

The shorter prompt gained five correct decisions and lost one. Both got the four source-convention choices right. Neither made an unnecessary refusal on an executable case. For each condition six of ten instructions retained the same decoded meaning on letter reversal, but only four and five respectively were correct under both mappings. Syntax compliance by itself supplies no test of semantic stability. The original lexical rule recognized cancellation and direct inequalities and otherwise asked for clarification, reaching 6/10 distinct requests. Of these, four were eligible for execution but deferred.

The frozen b11559 Qwen3-8B-Q4_K_M runtime generated a single grammar-limited letter per request. There was no training, prompt cache or retry. Separate model and binary identity verification took 5.56 and 6.87 seconds. Prompt preparation and output check each totaled less than 0.1 ms per condition. Including identity checks, the observed times were 22.63 and 15.42 seconds per correct choice. Both series' raw receipts are in choices-out and omit-out. choice-score.json records decoded choices and hashes.

**Post hoc selection on the same calls.** policy.py resolves explicit comparison, cancellation and two ambiguity phrases locally and uses the two known source conventions. Without a model this rule can defer the paraphrases and gets 8/10. Reusing only the four short-prompt paraphrase calls yields 19/20 correct across both letter assignments with 344 input tokens and 42.41 seconds of selected generation. Across ten distinct requests, consensus.py requires the two mappings to agree, requesting clarification on disagreement. This gives 9/10, no wrong dispatch and one unnecessary clarification. For the corresponding longer prompts agreement still admits one wrong comparison. This is offline recombination, using the same four calls and no new model inference. The fixed rule was designed after seeing the errors.

#### Prospective check of the hybrid
PROSPECTIVE.md and prospect.sha256 freeze the policy and new prompts. Four of 12 fresh instructions matched local phrases. Eight triggered two real Qwen3 calls each using the short legend, one in each letter assignment. The action was accepted on agreement, with clarification on disagreement. Only the independently checked calculator references were used. No model proposal was executed.

|Fresh policy|Correct /12|Unnecessary clarification /6 executable|Wrong comparison|Unsupported execution|Cancellation treated as unclear|
|---|---:|---:|---:|---:|---:|
|Local rules, defer unfamiliar|6|4|0|0|2|
|Local rules plus paired Qwen3|8|3|0|0|1|

All 16 returns were valid letters. Nine were correct individually (6/8 normal and 3/8 reversed). Six pairs disagreed. Both agreeing pairs were correct, one strict comparison and one withdrawal. The 16 calls used 1,364 input and 16 output tokens, 173.74 seconds of generation process time and 5.55 seconds for model and binary verification. Prompt rendering and result checks totaled about 0.10 ms. There was no prompt cache or retry. With verification, this was 22.41 seconds per final correct decision across the whole 12-task policy, or 89.64 seconds per additional correct decision versus local deferral. These are serial CPU timings in this run. The narrower local route remains useful, especially where a direct clarification is cheap.

The prompt builder first attempted to import policy.py without its required output filename. Rebuilding with python3 -B prospect.py policy-replay.json supplied the missing path. The resulting 16 prompts and scorer were hashed before any model call. Raw traces are in prospect-out. The policy comparison is specific to these templates. The experiment does not establish a training gain.

### F. Calculator work and the information carried by a display

#### Fewer calculator calls without losing order
A second economy appears after choosing the right command. Lab.md:48 permits up to 32 Poisson cuts per command. SAMcalc 4.3 poisson_tails at lines 4937–4957 sorts unique cuts internally, builds the cumulative terms up to the largest k and restores order. fuse.py compiles strict and inclusive requests, partitions by exact mean text, source and digits, deduplicates canonical cuts and maps results back to every original occurrence. The source and precision control produced three physical groups for four tasks with only one distinct mean and cut. Grouping is for independent results where shared physical receipts with a mapping are acceptable.

**Optimal recurrence work under the Lab contract.** In one group sort distinct nonnegative cuts in decreasing order k₁,…,kₙ. A batch pays its maximum in loop iterations per endpoint. Sorting batch maxima in descending order, the jth maximum is at least k₍₃₂₍ⱼ₋₁₎₊₁₎ because j−1 batches can cover at most 32(j−1) larger tasks. Consecutive descending blocks attain every bound. For cut −1 use loop cost zero. This minimizes the sum of maxima among independent batches capped at 32 with no cross-batch reuse. Wall time includes other costs.

|96 logical questions|Physical calls|Sum of maxima|Mapped receipt bytes|Median ms|
|---|---:|---:|---:|---:|
|Distinct cuts, direct|96|7868|19637|549.0|
|Distinct cuts, arrival batches|4|590|8229|39.0|
|Distinct cuts, descending|4|420|8229|29.5|
|Repeated, direct|96|8160|19647|528.5|
|Repeated, arrival batches|4|497|8239|32.7|
|Repeated, descending|4|344|8239|24.2|
|Repeated, descending and deduplicated|2|213|1149|15.0|

All restored threshold and interval strings matched direct execution over n=1,8,32,64,96 for both profiles. Four rotations per profile after warmup, no result cache. Timings include parsing, selection, in-process Lab dispatch and mapped-result validation. Byte counts use compact JSON including positions and source. Serialization to count bytes and test-oracle comparison were outside the timer. For a singleton the direct route was already competitive. POISSON_PLAN.md, fuse.py and fuse.json retain every physical call and logical output.

#### Precision and readout can be separate bottlenecks
For each mean 2 and 7, evaluate all integer thresholds 0 through 160. Distinct exact tails follow because adjacent differences equal the positive point mass at the intervening integer. The number of distinct interval strings, excluding the printed threshold, is much smaller.

|Mean|Lab places|Distinct displays|Zero lower endpoint on screen|Positive lower endpoint in original balls|
|---|---:|---:|---:|---:|
|2|24|30|132|49|
|7|24|49|113|75|
|2|100|83|79|117|
|7|100|120|42|161|

At mean 7 and 100 places, all 160 adjacent pairs were internally disjoint at the **same 332-trit scale**. Passing only displayed strings lost enough information to obscure 42 positive lower bounds. At mean 2, even internal precision needed attention. Direct SAMcalc at 928 trits and 280 output places gave 161 distinct displays with positive lower bounds and 160 disjoint adjacent pairs for each mean. This direct Python route uses the installed calculator and exceeds the UI's 100-place display contract.

Rerunning only the zero-lower cases from 24 at 100 places reproduced the corresponding high-precision displays exactly. For mean 2 that retry still incurred the same 480 recurrence steps per endpoint as all 161 high-precision requests. Mean 7 required 448 versus 480. Including the first pass, adaptive retry cost 97.7 and 84.0 ms versus 66.6 and 62.4 ms for direct 100-place Lab batches, respectively. These are single-run timings. For positive-tail evidence, preserve the internal enclosure if available before deciding to retry. tails.json and internal.json retain the tested cases, integer endpoints, scale, timings and displays.

#### Least display precision for an explicit question
The question here is whether each tail has a positive lower bound and every adjacent pair of tails is strictly separated. No particular relative-error target is imposed. At fixed 928-trit arithmetic, frontier.py swept 1–280 decimal places. Separately it checked every integer trit scale from 1 to the first internal success. The threshold label is excluded when testing if endpoint pairs are distinct. Every smaller setting has a recorded failure witness.

|Mean|First distinct fixed displays|First positive and separated fixed displays|First internal trit scale for positivity and separation|First scientific mantissa places among 1–12|
|---|---:|---:|---:|---:|
|2|238|240|502|1|
|7|153|154|323|2|

For mean 2, at 237 places the final two cuts still coincide. At 238 and 239 all 161 displays differ but cut 160 retains lower bound zero. For mean 7 the corresponding collision ends at 153 places and positivity arrives at 154. At internal scales 501 and 322 respectively, the last ball has integer endpoints [0,1]. A decision about strictly positive probability needs more evidence than distinguishing output strings.

**Change the numerical representation before buying more digits.** compact.py uses the installed SAMcalc _scientific_bound on each exact lower and upper endpoint with directed rounding. Independent rational parsing checked that every shorter interval contains its source ball. At mean 2 the last interval becomes [5.2e−240,5.3e−240]. At mean 7 a single fractional mantissa digit gives the same [9.9e−1,10.0e−1] for cuts 0 and 1. Two places separate them. These minimum mantissa counts held at both 928 trits and the respective first successful internal scales.

At fixed 928-trit arithmetic the compact JSON arrays of 161 endpoint pairs shrink from 79,213 to 3,672 bytes for mean 2 and from 51,521 to 3,896 for mean 7, retaining positivity and separation. These savings are specific to the two output encodings and the decision requested. A request for more accurate magnitudes would set a different precision target. This is a direct calculator adapter using an internal formatting helper. Preserve the full local receipt.

### G. Evidence and replay

The original replay compared four plan hashes after later experiments had been added to those plans. The corrected check verifies the hash of each original prefix and the current full file separately. replay-first.json and replay-status.json preserve both attempts. The initial 29 comparisons passed after correction. The extended replay_full.py passed all 38 output comparisons from 36 checks in about 256 seconds (full-status.json). Timing fields are excluded. The extended replay uses fresh calculator calls, recorded native results and saved inference receipts. Model inference, tokenization and native entropy jobs are separate. The final recovery lesson pack and six-order fit have their own replay commands in RESULTS_INDEX.md. All evidence paths are relative to peers/TWO unless an installation path is explicitly named.

A second run of the two entry commands at the top matched turns-out.jsonl byte for byte and returned all 38 matches in about 248 seconds. The two replay status files agree after excluding elapsed time. evidence_check.py separately verifies script and artifact hashes plus 15 groups of reported counts. The added role-cards.jsonl replay matched exactly, and role-fit.json matched with timings removed.

**Recommended next experiment.** Supply a teacher with the ambiguous 4 1 1 recovery examples and the requirement to distinguish the roles. Ask for a single aligned, executable counterexample. Compare its induced slot permutations and its effect on fresh widths against R00, the existing aligned synthetic example. Record any missing-input decisions separately. The teacher-dependent part remains open until a working Qwen4 inference receipt is available.

**Source locations.** From peers/TWO the run preparation and pilot are under ../../../prep and ../../../pilot. Duck Essentials is ../../../../../Duck-Essentials. The UI sources assistant_local.py, desk.py, lab.py and mathdesk.py are in Duck/ui under that root. The five guides are in Duck/ui/guides, and the calculator is SAMcalc/samcalc_v4_3.py. Peer sources include ../FOUR/tokens.py, ../FOUR/integration_rows.json, ../THREE/corpus.jsonl and ../THREE/prospective.jsonl. The native menu script is at ../../../../../ironclad-235-source-clock-20261105T181633Z/CURRENT_REVISION/capability_menu.py. Submitted tasks and their complete returns are retained in this folder. See RESULTS_INDEX.md for the detailed replay list.

**Quick handoff check.** Run `python3 -B handoff_check.py new-handoff.json` from peers/TWO. The saved handoff-check.json records 103 verified paths, including the seven frozen hash lists, full stored output from five original translator questions, 56 constrained choices, 32 proposal records from THREE, two native returns and five rescored artifacts. The check verifies receipt and source identities and rescoring. It uses no model weights.
