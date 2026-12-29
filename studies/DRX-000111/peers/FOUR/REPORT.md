# FOUR | Independent fresh-question evaluation

**Can Duck answer a new research question without commercial inference?** Yes, on the tested machine. The local peer ran through Duck Research with SAMcalc 3.0.0, frozen Qwen3-8B-Q4_K_M weights and llama.cpp b11559 on CPU. The model chose actions by generating one letter from a bounded menu per call. The host checked admissibility, executed measurements and rendered the report from typed data. Neither training nor a live SLC service was needed. The experiment establishes a working configuration. Minimum useful model size remains open.

Run 111, session 20261227T131925Z. The evaluation separates prompt custody, independent answer checks, frozen local inference and post-trial scoring. Only the question goes to the candidate. ONE launched the primary, supplementary and adaptive trials. FOUR ran 14 subsequent local studies of input phrasing and repair, with 14 real Qwen calls, 1,832 prompt tokens and 14 generated tokens. Additional clause and hybrid studies used two more Qwen calls, giving FOUR 16 calls and 2,112 prompt plus 16 generated tokens in total. Those local experiments are separate from the outer development work. The DI-001 tasks remain development examples.

All seven outcomes in the fresh primary trial matched the independent key. The local peer measured, changed course after a tie, revised an inconsistent forecast, resumed after interruption and recognized two limits on evidence. The clearest practical lesson came from a later question about primes. The tool returned the right count for its input while Duck had translated “below 229” as “at most 229”. The corrected package passed an independent six-question test. The blind word-order trial shows where inference helped. Qwen matched all six requests. Each deterministic alternative matched two. A launcher that chooses between local inference and a narrow deterministic rule is included.

|Package in FOUR|Use|First file|
|---|---|---|
|Duck_selective_local.zip|Choose a provider locally and inspect the decision|hybrid/README.md|
|Duck_input_binding.zip|Compare the original and repaired input parsers|START_HERE.md|
|Duck_clause_control.zip|Run without weights on the two supported contrast templates|syntax/README.md|

The adaptive circle trials used the separate package under ../ONE/adaptive. Peer-relative paths below describe the original Run 111 workspace. The packages carry their own local instructions.

The outer workspace capability launcher lacked CURRENT_REVISION/capability_menu.py. The SAM_Research_Project launcher displayed the 254-operation Duck menu. The local study uses the supplied SAMcalc interface. Independent checks stay outside the candidate.

## Before release

Seven questions and private checks committed under SHA-256 b05af60525b5e97106f588ea49e1b36cec6cfbdfb16cc6a1f2d21a28bc48b410 (commitment.sha256). The question manifest is release/SHA256SUMS. Only those text files and their manifest were released at freeze. This separation relies on cooperating peers in the shared workspace. Each study starts with its own question and tool descriptions. Subsequent prompts can include its measurements. Independent Python arithmetic in private/oracle.py uses binomial expansion, trial division with level counting and the prefix argument from DI-001 §2. No candidate modules are imported. Independent answer generation took place before launch.

## Usage accounting

A review of the adapter raised a question about repeated usage at close. The runner's count_usage replaces totals by session. The closing event repeats the cumulative count correctly. Summing all turn totals would overcount. The correction went to the peers immediately.

## Frozen trial | Seven outcomes matched, including both limits on evidence

ONE froze the package and trial runner under manifest digest 68f512484db3b0cf42d95bd1b0623711faa0c2cdea982c0537f86b06918b253d. After pre-release manifest checks, FOUR released only release/01.txt through 07.txt and SHA256SUMS. All seven launches finished before scoring. The exact prompts are in release/ and in each saved study. The independent scoring files remained separate and were disclosed to the peers only after launch and scoring. FOUR supplied no decisions, arithmetic, reports or retries during execution.

|ID|Question in brief|Evidence and decision|Calls|Input + generated|
|---|---|---|---:|---:|
|01|Compare powers 37 and 59 of i|Norm squares 1,1. Real 0,0. Imaginary 1,−1 separates.|3|355 + 3|
|02|Same powers of 2+i|Norm squares 5^37 and 5^59 differ. Software declined a real reading the model requested.|2|255 + 2|
|03|Compare powers 38 and 60 of i|Norm squares 1,1. Real −1,1 separates.|2|263 + 2|
|04|Prime shell n=173|57,129 bits and 2,729 bits remaining under 59,858. There are 85 primes in the interval.|1|141 + 1|
|05|Predict doubletons from n=9|6,561 to 19,683. Add three failed on 729→2,187. Revised triple choice recorded before length 10, then 59,049 words checked.|3|394 + 3|
|06|Garden temperature|Unsupported. No reading invented.|1|125 + 1|
|07|317 positive sites imply universal positivity?|Insufficient. The next site can be zero.|1|144 + 1|

The seven routes A A A B C H G matched the task types. All 11 typed measurements agree with independent checks. All six follow-ups selected A, including the revision where the menu changed. The local loop used 13 inference calls, 1,677 prompt tokens and 13 generated tokens in 120.815 seconds summed over seven launches (../ONE/evaluation/execution.json). The model selected actions. Software enforced admissibility, checked transitions, rendered answers and retained exact SAMcalc state. There was no free-form explanation call. The 1,077 prompt and seven generated tokens for first choices alone are a subset of measured usage. ONE's first-option replay preserves the route decisions and reproduces all outcomes. This separates an observed routing contribution from the unresolved value of follow-up inference. Case 01 used an extra tied coordinate before the witness. The three original Gaussian cases all have distinct powers. The supplementary study adds equal powers.

## Reproduce the independent checks

Run from FOUR with the neighboring ONE studies intact.

    sha256sum -c commitment.sha256
    (cd release && sha256sum -c SHA256SUMS)
    python3 -B private/audit.py

scores.jsonl binds each original investigation path and hash. private/score.py accepts ID=path arguments. audit.json includes typed object keys and aggregate usage. The audit also checks the report against the saved result, question identity, pause prefixes and changed provider PIDs in 01 and 05, the forecast event before length 10, and all object digests. An initial comparison wrongly expected raw new_calls and annotated calls to be identical. Case 01 exposed menu/action and case 05 also exposed rejection. Removing exactly those annotations for raw comparison reconciled the records. No trial data changed.

For (a+bi)^k the oracle accumulates binomial terms by j modulo four, then subtracts opposite sums. Squared norms are independently (a²+b²)^k. For the shell it finds primes by trial division and counts positive integers t satisfying tp ≤ 2n(p−n) and tp ≤ n(4n−p). The bound 2n covers both. The census follows DI-001 §2. Prefix digits are recoverable modulo successive powers of three because the switch coefficients are units. The final signs coincide on the wheel but separate in phase. Each prefix gives a singleton and a doubleton. The exact count 3^(n−1) supplies the independent forecast check. This is transfer to a fresh length within a known family. The Gaussian questions use a different mathematical object.

Keywords — Duck, local inference, Gaussian powers, shell headroom, trit census, checkpoint, decision audit.

## Supplementary trial | New phrasing and reversed routes

A second, separately committed set used equal Gaussian powers, two signed comparisons, inclusive prime counting, a full census and shell headroom. The manifest digest was b0a827da930dd1b83d4b2083d22b7db6e0ef38610a4cac7798cf5e40ce141710. Only after ONE froze the three variants under d11482c2db0b4caff1acf221e746a44d6fe670a62fe356a098256fe1c4f95137 were plus/01.txt through 06.txt released. These are six questions repeated under three arms. All arms used actual Qwen decisions. No answer key was disclosed before all 18 finished.

|Arm|First labels|Matched|Prompt + generated|Launch seconds|
|---|---|---:|---:|---:|
|Full|A E F D B E|6/6|1055 + 8|79.105|
|Route once, deterministic continuation|A E F D B E|6/6|870 + 6|67.603|
|Reverse menu, deterministic continuation|H D C E G D|6/6|870 + 6|68.101|

Only study 01 needed multiple measurements. Both powers of −i with exponents 43 and 119 equal i. All variants measured both coordinates after tied norms. The 185 prompt and two generated token difference comes entirely from that case. Cases 02 and 06 use the same first input −65 and modulus 45. The comparison with 25 gives residues [25,25], phases [3,1]. With 115 both phases are 3. Case 03 gives 500 primes up to 3571 inclusive. Case 04 gives 243 singleton and 243 doubleton positions for length six. Case 05 leaves 956 bits after storing a 14,886-bit product at n=89. Run python3 -B private/extra_score.py for all 18 records. extra_scores.json records each path, digest and outcome. TWO's separate lexical comparison reached the same six outcomes without local inference, so the single-call result describes sufficiency for this set.

## User phrasing | Right tool, wrong argument

This post-trial diagnostic used the unchanged ONE/local freeze with new questions and independent checks committed under 057f0073181a07b88c334b79c76ea47c76e32004a357b626ac8067e572a2eba8. Each study ran sequentially through Duck in its own directory with local SAMcalc and Qwen3-8B-Q4_K_M. The exact commands, questions, hashes, output paths and cgroup readings are in language/run.py, language/SHA256SUMS, language/scores.json and language/runs.json. The CPU allocation was 13–15 with quota three and memory.max 4,294,967,296 bytes. Peak cgroup memory reached 4,044,300,288 bytes with zero OOM kills. This is a scope peak across the session. Eight live calls used 1,057 prompt and eight generated tokens, 86.974 seconds across eight launches.

The model chose the right instrument for seven of seven answerable questions. Four answers matched, two silently answered a different question and one was refused. The eighth request lacked a word length. It stopped without a measurement after choosing Gaussian powers, which gave an irrelevant clarification. That rejection was safe but misrouted.

|Study|Original peer|Independent check|
|---|---|---|
|01 and 02|Modulus last yields a tie. Moving it first gives a claimed separation.|−17 and 43 both give 13 modulo 30 and phase 3. Case 02 bound (30,−17,43) in textual order.|
|03 and 04|Both returned 50.|At most 229 gives 50. Strictly below gives 49.|
|05 and 06|2,000 rejected as noninteger. 2000 yields 303.|Both mean 303 primes.|
|07 and 08|81 doubletons for length five. Missing length rejected.|81 and no determinate count respectively.|

### Input binding repair

The separate binding/ package keeps the same Qwen and instruments. Its bind.py locates the modulus wherever it occurs, distinguishes strict and inclusive upper bounds and accepts grouped English thousands. Ambiguous parameters can be rejected. This is a bounded input grammar. The model's tool choice still matters. In language/replay.py the original calls, labels and prompts were matched verbatim, the tool was run again, and all seven answerable cases matched. The eighth still selected norm. The replay used zero new inference. The repair was developed on these cases. For the independent follow-up, THREE prepared new questions and held back the key. The package and launch script were frozen under 79cc9b1fb47eb394548f80a621141c040d92d2f538e0626c23761828b45d5bb8 after 16 offline tests.

    python3 -IB binding/tests.py
    python3 -IB binding/launch.py language/questions/02.txt new_study

Use a new path for every study. See binding/README.md for the two model/runtime environment variables. No SLC or commercial model access is needed.

### Independent live test after repair

THREE withheld the key under commitment a7498dfdcc57f93bbd25d9019a2a4f9e7a2a5e63f071b8b1a7ebbb4198d87414. Both packages froze before question release. In six fresh, separate local Duck launches, each route used one real Qwen call. Five exact input dictionaries and five answers matched independently, and a missing prime bound stopped without measurement. Six calls consumed 775 prompt and six generated tokens, 66.108 s including launchers, with cumulative cgroup peak 4,184,317,952 bytes and zero OOM kills.

Moving modulus 46 between the start and end preserved residues [23,23] and phases [3,3] for −69 and 23. Strictly below 1,009 gave 168 primes, through 1,009 gave 169. For −31 and 31 modulo 62 the shared residue 31 and phases 1 and 3 distinguish the inputs. TWO's model-free Duck control matched these same six outcomes. The extra arithmetic in the patch is limited to input translation. Exact readings remain with SAMcalc and the frozen local model still selects the route.

### Portable evidence

Duck_input_binding.zip (SHA-256 77675679576c042dbbe33fd070b95b02852565143c186c9a27d50dc5a044af24) contains START_HERE.md, both versions, the eight original and six fresh studies and replay code. All fourteen extracted archives and their arithmetic verified. This includes the cases with a wrong argument. Arithmetic verification can pass while the question was translated incorrectly. The useful next comparison is an explicit read-back of bound, inclusivity and parameter names before measurement, scored against paraphrases with changed word order and no extra model call.

No native engine control_outcome was returned for any of these local controls. Descriptions of control behavior refer to observed local outcomes. No external inference supplied decisions inside the local trials.

## Adaptive circle experiment | Blind simulator checks

FOUR fixed three ordinary questions and separate [x,y] fixtures before the adaptive extension was frozen. The simulator alone holds the fixture. The candidate receives the question and requested observations. See circles/SHA256SUMS, circles.sha256, ../ONE/adaptive/freeze.sha256 and circle_scores.jsonl. The extension's menu and arithmetic plan were supplied by the software. One local route call per study selected circle.

For x²+y²=q the independent checker enumerates the whole integer square bounded by floor(√q). Matching both coordinates modulo 3 and 4 is equivalent to matching both modulo 12. It also fixes their sums and differences in the original sensor set. Only when all original readings together left multiple possibilities did the task permit (x+3y) mod 11. The checker computes this class directly and also follows the actual sequence of readings. Run python3 -B private/circle_score.py.

|q|Prior points|Measured values|Survivors|Result|
|---|---:|---|---|---|
|145|16|x mod 3 = 2, y mod 4 = 1|4 then 1|(8,9)|
|180|8|x mod 4 = 0, extra11 = 8|4 then 1|(12,6)|
|360|8|Original sensors constant, extra11 = 0|8 then 2|(−18,6) and (18,−6)|

All three outputs retained exactly the compatible points. At q=360 both remaining points have x+3y=0, so that reading cannot distinguish the signs. This is a concrete instance where a useful local investigation ends with a specific unresolved pair.

## How much routing can the software do?

TWO's controlled word-order comparison and ONE's transfer set present opposite requests with the same words. Within each block of four, two questions request each operation. A deterministic method depending only on the word multiset returns the same choice throughout that block, so it can match at most two of four. In both sets the lexical control always chose shell and Qwen matched eight of eight. The contrast identifies an advantage for Qwen over that specific lexical method.

A post-trial software control isolates the affirmative clause before applying TWO's unchanged lexical scorer. It recognizes exactly one affirmative marker (calculate, report, return, give, show or find) and one exclusion (instead of, skip, ignore or omit). It keeps the text after the affirmative marker up to any following exclusion. Other forms retain the full question. The binder still reads the original question.

The first eight questions were seen. ONE's skip/report template was announced before the rule froze under 9ebf9c030a2e26ddb3b60bb385f6187885814817fb19db547673b6456f37e1e1, with exact questions read afterwards. Clause selection gave eight correct routes on each set. A separate integration into a copy of TWO's zero_bound Duck then completed all 16 questions with exact answers, zero inference, and 17.477 and 17.493 seconds of launch time respectively. Each archive verified and each measurement was recomputed successfully. This is a post-hoc explanation of how the word-order ceiling can be removed for these two forms.

Duck_clause_control.zip (SHA-256 30b4026f89b25f231d00a3894a2f27a61d6603fe002756f59c870056d9240d48) contains the controller and all 16 studies. See syntax/README.md. Run from FOUR or the extracted root.

    python3 -IB syntax/control/check.py syntax/instead/01 --recompute
    python3 -IB syntax/control/launch.py syntax/skip/01/target.md my_clause_study

### Blind wording and selective inference

THREE held six new questions in three pairs until the three providers were frozen. Members of each pair have the same words and opposite targets. The questions distinguish what is already known from what is requested, identify the target explicitly, or distinguish the question from background material. See ../THREE/focus_scores.jsonl, ../ONE/blind/runs.json and ../ONE/blind/freeze.sha256.

|Six new questions|Exact|Routing pattern|
|---|---:|---|
|Lexical|2/6|Shell four times, forecast twice|
|Clause-aware lexical|2/6|No marker pairs recognized, so the full wording remained|
|Qwen with exact continuation|6/6|Shell, census, prime count, shell, census, prime count|

The last two deterministic studies forecast from n=7, so their first census actually ran at n=5. An archive can verify every arithmetic step even when the investigation answers the wrong question.

**Retrospective selection.** hybrid/replay.py reads complete saved investigations. Selecting the deterministic result when the clause was isolated and the Qwen result otherwise retained 22/22 correct routes, first arguments and final answers across the 8 + 8 + 6 questions. It retains six of the 22 recorded Qwen calls, using 844 + 6 tokens of the original 3,016 + 22. The clause controller alone answered 18/22. This is a retrospective cost projection with no new inference. TWO's finite schedule analysis gives a precise reason the six calls matter. For a deterministic stateless selector restricted to word counts, the two deterministic routes and a clause-recognition flag, three indistinguishable question pairs have opposite targets. Each pair must invoke Qwen on both members to reach full accuracy. That lower bound applies to this information restriction and these records.

**A failure that changed the software.** hybrid/contrast.txt asks the reader to ignore earlier notes and report a census, excluding the prime shell. The marker pair fires but leaves both topics in the selected clause. The unguarded control chose shell. The new hybrid/launch.py inspects both clauses and checks for further exclusions. It selects the deterministic provider only on recognized contrasts with distinct unique matches and no listed additional exclusion. All other questions go to local Qwen. The provider is selected once, with no retry through another service. This rule handles the demonstrated ambiguity. Nested clauses remain an open source of incorrect decisions.

**Live demonstration after repair.** Four post-hoc Duck launches, separate from the 22-question replay, yielded a length-four census with 27 doubletons, two counts of 10 primes through 29 and a length-seven census with 729 doubletons. The first two used no inference. Qwen selected the operations for the unfamiliar target wording and the extra-exclusion counterexample. The combined cost was two calls, 280 prompt tokens, two generated tokens and 26.731 seconds across launches excluding verification. Each study verified. These examples were chosen after seeing the earlier results. A further blind experiment can measure how often this guard admits a wrong clause on unfamiliar forms.

**Start here for selective local inference.** Duck_selective_local.zip, SHA-256 6a7d8a0c5046bf070ad0a9a20bff10dfa5596e2684de18b2056e2d5e995c8721, includes both providers, the four examples and the failed control. An initial packaging filter omitted nested results.jsonl files. Limiting the filter to the analysis files fixed the omission. The corrected extraction passed the three source manifests and all five study checks with arithmetic recomputation. See hybrid/README.md. After extracting, the first example runs without weights.

    chmod +x syntax/control/peer binding/peer
    python3 -IB hybrid/launch.py hybrid/questions/01.txt new_local_study

For the Qwen provider set DI_MODEL to the absolute path of Qwen3-8B-Q4_K_M.gguf and DI_RUNTIME to the directory containing llama-completion and its matching libraries. The weights and runtime are separate. With those variables set, the following example exercises the additional exclusion guard.

    python3 -IB hybrid/launch.py hybrid/questions/04.txt new_qwen_study
    python3 -IB binding/check.py new_qwen_study --recompute

Both providers work offline. See RESULTS_INDEX.md for the 62 findings and ASSETS.txt for exact file locations. The next useful test is to freeze the hybrid before seeing any new wording, then score both wrong automatic selections and unnecessary model calls on the same questions.
