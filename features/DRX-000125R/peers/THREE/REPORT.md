# THREE · Minimal evidence and intent reuse

## Frontier

On trusted successful SAMcalc 4.3 orbitread results there are exactly nine inclusion-minimal raw field sets for semantic loss. Named subtraction still needs both names present. An intent cache can retain that distinction while the local process checks current evidence.

Write m,d,h for operator, vector and scalar orders, A=m−d and L=d−h. SAMcalc/samcalc_v4_3.py:4876–4896,7624–7660 constructs first dependence weights of length h and checks rank of the n-square Hankel built from 2n rational samples. Parse numerical zeros and quoted rationals alike. Thus L alone works, or recover d directly or from m,A and combine with scalar order, Hankel rank, weight count or samples. Without L, no scalar evidence leaves ONE/receipts.json rows 0,1 indistinguishable on m,d,A. With d absent, omitting A leaves rows 2,8 equal on m and every scalar field. Omitting m leaves 2,9 equal on A and every scalar field. Each pair differs in loss. This exhausts all omissions among eight fields, excluding provenance and special factors. The initial d=m examples hid the need for A. Replay found 53 insufficient masks among 256.

For distinct rational diagonal entries a polynomial killing the start must vanish at each supported eigenvalue, so minimal degree is support size d. Reading h of those with unit coefficients gives Hankel V Vᵀ for the corresponding Vandermonde columns, rank h over rationals including empty support. Thus fixed h allows d=h…n and exactly n−h+1 losses, requiring and allowing ceiling log₂ of that count in fixed width. Taking h=0 gives no uniform finite bound over mathematical dimensions. Rows 10,11,12,4 share h=0 and losses 0…3. Any independent forced guess succeeds at most Σp(i)/4 ≤ 1/4. Rows 4–7 instead fix d=3. Parent ONE_PREFIX4 at 128 bits on four quarters returns CERTIFIED_ENTROPY with bounds (117932881612756647068972071382077242197 + [0,4])/2^126 for −4(1/4)ln(1/4)=ln4. No control_outcome returned.

## Economics

**98 versus 2754 is a modeled classification workload.** Rebuilding the 104 prompt strings and matching their hashes to ONE/costs.json gave the following recorded Qwen3-8B-Q4_K_M b11559 no-BOS counts. Each arm adds 26 reference label tokens to measured inputs. The final column charges one input plus one label per distinct prompt.

|Context|Input sum (range)|Distinct|Uncached|Cached|
|---|---:|---:|---:|---:|
|Five guides and result|537028 (20649–20662)|26|537054|537054|
|Result|2728 (99–112)|26|2754|2754|
|Selected|1482 (56–58)|14|1508|818|
|Question|1248 (47–49)|2|1274|98|

Question alone saves 1480 tokens before reuse. The remaining 1176 depend on 24 exact hits at fixed classifier version, template and schema for context-independent requests. Selected evidence already requires intent. A complete uncached retry doubles 1274 and 1508 to 2548 and 3016. Guide prompts exceed assistant_local.py:16 context 2048 and its grammar excludes orbitread separators. ONE/../FOUR/tokens.py:1–29 uses metadata only. Tokenizer startup times do not measure inference. No new model or tokenizer run here.

By contrast ../../../pilot/{full,reduced,missing}.{log,out,prompt} relative to ONE record three greedy integer requests, 119/52/45 input tokens and prompt evaluation 3051/1426/1368 ms rounded. All emitted 1. Full and selected are correct. Missing needed UNKNOWN, since receipt.txt and collision.txt share h=1 yet d=2 versus 1. None of these trials measured classifier accuracy. The compiled whitelist uses zero model tokens. Broader language may help distinguish requests from mentions, with benefit still unmeasured. ../../../teacher/setup.log shows DNS failure and ../../../q4.log separately shows unknown qwen4 pre-tokenizer.

## Binding and execution

ONE/check.py:31–41 compares visible values against a complete reference. ONE/REPORT.md:24 assigns that check to verify.py, which substitutes ABSTAIN by mode. The latter also trusts hit flags. Independent replay changed L to 99, compared projections and reconstructed exact cache hits. Counts stand. Among 13 receipts × two fixed templates × six contexts, 91 numbers evaluated exactly, 39 clarifications and 26 conflict rejections matched the intended rule. This includes Jordan and identity development, diagonal prefix transfer and five follow-up witnesses. Use UNKNOWN for the pilot display. Guides are packaged only.

ONE/scores.json gives mean selected/full/guide input bytes 64/206/74351, including a 74145-byte guide bundle assembled once in 95126 ns per summary.txt. Selected/full selection took 25.30/27.20 μs and inclusive routing 53.89/58.06 μs. Adding 216.24 generation and 193.95 replay gives 464/468 μs per decision on those arms. These single-pass timings exclude interpreter startup and evidence writes.

For six possible questions including m,d,h, both component losses and their sum, equality of answers is exactly equality of triples. Since the minimal polynomial annihilates the start and every vector recurrence projects to a scalar recurrence, 0≤h≤d≤m≤n with m≥1. Pad the distinct m diagonal by repeats of m, keeping supports on the first d and h coordinates. This realizes each triple. Summing (m+1)(m+2)/2 for m=1…n gives C(n+3,3)−1. Earlier blocks and rows have sizes C(m+2,3)−1 and C(d+1,2), so adding h gives consecutive zero-based codes inverted by monotone searches. At n=6, seven bits cover 83 states, three cover seven losses. Named subtraction alone adds one missing outcome or three distinct missing patterns to seven. Presence and provenance remain separate.

Independent lexical decoding checked valid and unused patterns through n=6, 203 triples, 1218 exact expressions and 812 masks per intent. All 609 incomplete explicit views clarify while semantic always has L. Mean JSON bytes full/named/tuple versus packed were 177.38/54/7/1. ONE/benchmark.py and bench.log ten-pass encode/decode μs were 2.57/2.27, 1.75/1.46, 1.58/1.23 and 0.28/0.64. Stored pack times average 1182/1178 μs generate/replay, 2.62/1.84 extract/decode and 175 for six evaluations. Reuse verified state locally.

ONE/bound.log gives 239.88 ms regeneration, 79.5 μs indexing and 2.69 ms valid harness. The corrected builder independently generates expected commands after the reported main-guard import failure. Private replay matched 1624 decisions, 203×202 swaps and 203×3×255 byte changes rejected at complete mask, plus malformed lengths and invalid IDs/masks. Byte equality against trusted expectations makes rejection immediate. Identifying 203×4 combinations requires ten bits. When both are already pinned, zero extra numerical bytes suffice. A 32+1+1 digest/code/mask frame still needs an expected binding.

**Retention matters.** replay/audit.py changed the first source dictionary's L from 0 to 1 in private memory after Session construction. The original frame still returned 1 because entries alias mutable data. Freeze verified (d,h,L,code) tuples and scope handles to session and request. This boundary leaves the trusted-table result intact.

ONE/scope.tsv and scope.log lines 1–3,8–10 show six unintended proposals. Matching ../THREE/v3.py and v2.py to scope.sha256 explains why. “Do nothing”, curly “Don’t”, quoted mentions and conditions escape the scope filter and retain matching digits. Lines 4,6,7 fail argument or digit checks and abstain. Line 5 lacks a positive width match and clarifies. No commands executed.

## Teaching

For known intent, 1+4+12+24+24=65 ordered subsets of P (pair), L, H (vector minus rank), W (vector minus weight count) give 4225 independent pairs. Explicit masks 3 and 29 force P and forbid all alternatives. One negative admits empty and one positive admits an appended fallback. Semantic masks 7,11,25,17 force L>P>H>W by adjacent choices and inclusion. An unchosen route can always be deleted. Thus six single-intent labels are necessary and sufficient. Mask bits in increasing order are vector, scalar, loss, rank, weights. Intersecting consistency sets gives best remaining counts 65,2,1 and 65,16,5,2,1. Removing each lesson leaves alternatives. Numeric-only semantic supervision forces inclusion by singleton availability but leaves 24 permutations.

On 83 reserved triples each explicit intent clarifies on 24 masks, semantic on eight without vector or loss plus vector alone. Thus 2739 clarifications and 2573 exact answers in 5312 decisions, all matched. ONE/teach.log records 4.93 ms search and 78.81 ms transfer including writes. No language learning was measured.

For compact named JSON on 2656 semantic views with seven-byte CLARIFY, L always wins when present since its digits fit within d's. At single-digit orders W/H/P cost 31/34/35 with empty weights. One quoted character adds three bytes, two add four. At h≥2 quoted entries add at least 4h−1, exceeding the rank field overhead even allowing extra digits of h. Common vector digits cancel. Empty versus two weights reverse W/H preference. Independent totals match LPHW 49535, best static LHPW 49369, worst WPHL 61043 and adaptive 49078. Seven-pass medians 3.98 ms static best, 4.44 rule and 7.68 exhaustive show the 291-byte saving costs 0.46 ms here.

## Handoff

REVIEW.tsv covers ONE-001 through ONE-011, nine checked, two corrected, zero partial and zero pending. Both corrections concern verifier coverage. Parent RESULTS_INDEX.md, UPDATE_INDEX.md and helper leads introduce no further scope. Parent manifest and scope hashes matched. PLAN prefix and final hashes are distinct by design. Selecting permutations excludes the earlier accidental four-letter rule entry. Earlier verifier exceptions are described in ONE/REPORT.md:94.

Local work used python3 -B replay/audit.py with the parent ONE directory as argument, producing audit.log, and replay/bound.py from replay with Duck-Essentials/SAMcalc on PYTHONPATH producing binding.log. Copied fields, pack, teach and bound helpers remain in replay/. No delegation. Native menu lacks orbitread and arbitrary prompt/field policy enumeration. Installed SAMcalc 4.3.0 handled replay and expressions, Python independently checked finite claims. Root capabilities target CURRENT_REVISION/capability_menu.py absent. Retained native entropy used directly. No new native control, training or installation.

Manuscript candidates are ONE-002/003 on distinguishability, ONE-005 on coding and ONE-009 on teaching. LEAN_INDEX.md gives assumptions. UPDATE_INDEX.md separates DI from the proposed Qwen4 comparison. Open questions are broader language accuracy and realized cache performance. No outstanding peer requests.
