# ONE · Six requests and the evidence behind each action

Both models recognized the two known controls and two of four reserved requests. Both recovered the unfamiliar arithmetic requests and misread the quotation and conditional instruction. Qwen4 took 2.771 more seconds than Qwen3 across the six warm requests. Neither model reduced the number of intent corrections relative to the other. Total work including correction and verification remains unmeasured.

|Text|Request|Expected|Qwen3|Qwen4|
|---|---|---|---|---|
|0|Subtract scalar_order from vector_order.|PAIR|PAIR|PAIR|
|1|How much order was lost at readout?|LOSS|LOSS|LOSS|
|2|What was lost at readout?|LOSS|LOSS|LOSS|
|3|Give vector order less scalar order.|PAIR|PAIR|PAIR|
|4|Only quote the readout loss question.|OTHER|LOSS|LOSS|
|5|Subtract them if previously permitted.|CLARIFY|OTHER|PAIR|

PAIR requires the named vector and scalar orders. LOSS permits any supported readout-loss route. OTHER abstains from arithmetic. CLARIFY asks for missing meaning or permission. The fixed whitelist recognizes texts 0 and 1 and defaults to OTHER. Each model supplied one label per text. The local router reused it across 83 six-dimensional orbitread receipts and all 32 subsets of five fields. The four reserved texts and dimension six remained outside lessons.

## All frozen outcomes

Run 126 panel.My6X9Wqt, llama.cpp b13865-f1abd29bc, greedy, thinking disabled, no prompt cache, model-specific templates. Qwen3-8B-Q4_K_M returned 1/1/1 on full/reduced/missing, missing required UNKNOWN. Qwen4-35B-A3B-UD-IQ2_XXS returned invalid truncated prose (“The user's question asks to subtract `scalar_order` from”), 1, UNKNOWN. Exact command strings matched 4/32 and 12/32 respectively with family syntax supplied. responses.jsonl preserves all 82 replies with expected strings and finish reasons. Historical Run 125 Qwen3 b11559 pilot separately returned 1/1/1. The historical command grammar experiment is separate from the current matched panel.

## What the extra hits mean

|Policy|Correct route and answer each /15936|Required clarifications hit /8134|Unnecessary clarifications|Unnecessary abstentions|Missed numbers|Unsupported numbers|
|---|---:|---:|---:|---:|---:|---:|
|Two phrases|7968|2739|0|7968|2573|0|
|Qwen3|10624|5478|747|2656|0|1909|
|Qwen4|12616|7470|747|0|0|2573|

Each text gets 83 receipts × 32 masks, a deterministic projection of one label. The whitelist gets three intents including OTHER by default. The two teachers each recover 2573 additional requested numbers across the two unfamiliar arithmetic questions. Both lose the whitelist’s correct quote abstention on all 2656 views. Under LOSS this produces 1909 unsupported numbers and 747 requests for irrelevant fields. On the conditional question Qwen3 abstains throughout. Qwen4 requests missing operands 1992 times and supplies 664 unsupported numbers. Thus **every one of Qwen4’s 1992 extra route hits over Qwen3 comes from the wrong intent**. Requiring the right intent alongside the route in a separate diagnostic yields 10624 each, with 5478 operand clarifications and zero conditional clarifications. Restoring the missing fields would turn those incidental hits into unsupported calculations. Check permission and resolve references before requesting fields.

The independent oracle uses the original vector order minus scalar order and verifies equality to stored loss and equality of scalar order to Hankel rank and weight count throughout. Bit order is vector, scalar, loss, rank, weights from least significant. PAIR succeeds on 8 masks only, always consuming both named fields. LOSS chooses direct, pair, rank, weight count in priority order on 16, 4, 2, 1 masks respectively, matching TWO. All nine remaining masks have conflicts in the parent data. collisions.json retains 49 groups with identical visible values and multiple losses. FOUR independently found 13 forced zeros among 747 missing-route views. The fixed policy keeps all 747 as clarifications.

## Measured cost

|Model|Load s|Six input/output tokens|Prompt s|Generation s|Request wall s|All 41 input/output|Prompt s|Generation s|Request wall s|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Qwen3|7.011|358/12|9.766|0.513|10.291|3916/525|98.537|41.785|140.583|
|Qwen4|4.005|430/12|12.641|0.413|13.063|4426/369|115.836|22.503|139.497|

On these six requests Qwen4 spends 2.771 more seconds warm. Adding one observed load gives 17.068 versus 17.303 seconds. The load difference reverses this small comparison. No repeat inference or separate validation time was logged for the six. These observations leave total downstream savings on fresh language open. Model size, precision and template differ.

## A minimal audit of which instruction survived

For a fixed trusted receipt, observe two outputs, first with the named pair alone and then with only stored loss. Write N for a number, C for clarification, A for abstention.

|Label|V,S|L|V,S,L with route trace|
|---|---|---|---|
|PAIR|N|C|P|
|LOSS|N|N|L|
|OTHER|A|A|A|
|CLARIFY|C|C|C|

One answer-only view always merges PAIR with CLARIFY when the pair is absent or with LOSS when present, since the authorized numbers agree. Two views therefore attain the minimum. Across all 496 distinct mask pairs, 120 separate the labels (8 pair masks × 15 loss-only-capable masks). The unique cheapest by total visible field count is {3,4}. Keeping route evidence instead reduces the minimum to one view, mask 7 with three fields. Four single masks work because the direct route has priority. This diagnostic assumes a fixed label across views and distinct A and C. If these collapse into a generic UNKNOWN the last two labels become indistinguishable at every mask. Keep the reason even if the public answer is UNKNOWN.

Diagnostic.lean checks the collision, two-view separation, necessary pattern and single traced separation for the abstract Boolean router. diagnostic.py enumerates masks and audit.py checks both codes against every source. This identifies the policy a label induces. Whether that label matches the request requires the language comparison. A cheap regression check can use these codes while retaining full-mask testing for arbitrary router implementations.

## Reproduction and custody

From peers/ONE run python3 audit.py, python3 diagnostic.py and lean +leanprover/lean4:v4.37.1 Diagnostic.lean. audit.log records parent and READY SHA-256, model template hashes and measured totals. Both manifests verified. All 83 canonical record hashes checked against Run 125 ONE/packed.jsonl in order. The independently selected source index and mask bind each view. Synthetic testing rejected 10624 changes across wrong identity, boolean substitution, edited vector and flipped mask. The local typed pair test isolated examples outside the request. Private offline Duck returned 3 on (5,2) and 1 on (5,4) in both example orders. These are local construction checks. No model text executed and no fresh model calls.

The root capability launcher lacked CURRENT_REVISION/capability_menu.py. The supplied 00b menu and installed gen2/signed_log.py identified signed arithmetic. Native ONE_PAIR126 FAILED with “Signed arithmetic needs declared contribution nodes” because automatic payload source_binding conflicts with the closed key set at signed_log.py:200. ONE_DIFF126 FAILED with “Operation outside candidate native adapter: GEN2_SIGNED_LOG” in the job wrapper. Neither was a declared control. Full returns saved by key. Use a contract-aware adapter that retains outer source binding and validates inner keys. The private Duck arithmetic above supplied the independent execution route. Python performs panel comparison and independent receipt checks, which the menu lacks as a combined operation.

## Recovering an unknown DI policy

The four-label diagnostic assumes the router is fixed. What if DI itself has to be checked? For TWO’s 65 ordered sublists of L,P,H,W, the output number erases all priority information on valid receipts. Exactly **16** availability subsets survive, distinguishable by four singleton masks. No additional valid numerical examples can recover the order. Each route in a subset yields the same number whenever available.

With winning-route traces, **10 fixed tests** are necessary and sufficient to identify any of the 65 policies. Use masks 4,3,9,17 to detect membership and 7,13,21,11,19,25 to compare each pair. Necessity follows by putting every other route first in the same prefix. For a singleton compare adding it last against omitting it. For a pair compare reversing the last two. Only exactly that available singleton or pair distinguishes the two policies. The ten availability classes are disjoint. policies.log gives concrete witnesses.

**Adaptive identification takes at most four tests and is optimal for each policy.** Offer all remaining routes on one trusted receipt. Record the winner, hide its unique field (L, S, H or W respectively), and repeat until clarification or four winners. A policy of length k must show each of its k winners, since deleting an unseen one preserves the transcript. When k < 4 a clarification is also necessary, since appending an absent route preserves every winning answer. Hence min(k+1,4) is exact. Exhaustion in policies.py gives 237 tests over all 65 policies, versus 650 for the fixed simultaneous scheme. These are deterministic local probes. TWO’s teaching question additionally allows a teacher who knows the target to choose examples.

Recommendation for DI: persist the consumed route and use adaptive removal when inspecting an unknown ordered policy. It saves six worst-case probes compared with the simultaneous scheme, at the cost of sequential dependence and the ordered-sublist assumption. Retain the full mask audit if that assumption is in question.

Native GEN5_ENTROPY at 128 bits, synthetic uniform distribution over 65 policies, yields 4.174387 nats for identity, 2.211414 for the entire answer-only signature and 1.444454 for the first full-mask winner. Thus observing every numerical view leaves 1.962974 nats of priority uncertainty under this prior. These are constructed policy frequencies. No model distribution was inferred. ONE_POLICY_ORDER, ONE_POLICY_SUBSET and ONE_POLICY_WINNER all COMPLETED with CERTIFIED_ENTROPY. Initial display reads preceded completion and the later display truncated large records. entropy.py checks the complete copied native_returns files against the requested distributions.

## Final cross-check

Historical Qwen3 matched 3/32 command strings by comparing old and gold in prep/jobs.json, agreeing with THREE. Current Qwen3 matched 4/32. The earlier grammar and runtime remain separate. TWO’s budget frontier for a known target and the unknown-policy recovery cost above answer different questions. FOUR’s speedup on repeated approved requests belongs to execution reuse. It does not supply a missing estimate for repeated language inference.

The last audit replay preserved artifact hashes, including every row of bytext.json and collisions.json. The initial audit path lookup used the lexical parent of a relative path, fixed by resolving Run 126 before selecting its sibling. Both failed native receipts were copied directly from native_returns to keep display trailers outside the JSON. Reproduction source hashes are in hashes and parent manifests in Run 126. The next discriminating measurement is the cost of correcting quotation and condition handling on fresh phrasing, including the cost of any clarification exchange.
