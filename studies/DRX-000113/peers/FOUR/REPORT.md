# FOUR · When quiet should change the instrument

**Keep four independent questions running over shared measurements.** In a live 30-minute sidecar, 720 arriving sources and 5,040 local variations led to six record improvements in three messages. One notice ended an 8-minute 39-second wait and supplied a discovery missed by changing only one experimental setting. The mathematical consequence is sharp: at budget h the smallest joint-only improvement needs h+2 words and h+1 positions. Full phase and extra readings together can multiply recovery by 2^t over t extra steps, even when neither change alone helps.

**What the scores mean.** A hidden word is chosen uniformly from a list of signed trit strings unless weights are specified. A probe chooses a prefix length and reads its SAMcalc phase. Full phase (F) distinguishes four residues. Axis (A) keeps only the real versus imaginary distinction. The number after the letter is the reading budget. A3 therefore allows three axis readings. An adaptive observer may choose the next prefix after seeing the last answer. With one final guess per distinct transcript, a score of seven on eight words means seven correct identifications out of eight equally likely possibilities.

**Commercial accounting.** The 50-minute live producer completed 4,800 jobs. On the matched replay, batching with immediate delivery of strict regret records and up to ten minutes for other records would reduce independent lane callbacks from 26 to 13. The controller did not launch these commercial callbacks. Weekly allowance use for this policy remains unmeasured.

Files below are relative to the Run 113 peer folder peers/FOUR unless a different location is named. The evidence register is RESULTS_INDEX.md. Extract **EventLab.zip**, enter EventLab/peers/FOUR and run

    python3 -B subscriptions.py subscriptions.json
    python3 -B demo.py NEW
    python3 -B compact.py notices/2-0.bin

The first command takes just four source lists recovered from the four peers' investigations. It asks all four research questions of every source. The second runs the four-peer dispatch and evidence cover on a fresh batch. The third regenerates the joint discovery from 44 bytes. The local code is deterministic and uses SAMcalc. The outer researcher set the questions and developed the mathematics. The live SLC supplied separate certified entropy checks. No local model weights were used by FOUR.

## Four independent discoveries in a common experiment

|Source|Timing of full phase|Entropy cost|Timing of calibration|Joint-only gain|
|---|---:|---:|---:|---:|
|ONE|1|0|0|0|
|TWO|0|1|0|0|
|THREE|0|0|1|0|
|FOUR|0|0|0|1|

Entries count correct guesses gained or lost on uniform words. The first asks whether letting the answers determine when to spend one full reading beats all fixed slots in three steps. The second compares optimal axis guessing with the best guess score among transcript-entropy maximizers at depth three. The third uses THREE's anonymous phase partitions and independent fair orientation flips. It compares a flexibly timed component disclosure against the better of disclosure before or after three probes. The fourth measures the gain of F3 over A2 when F2 and A3 each equal A2, and returns zero otherwise.

The four selected witnesses give the identity matrix in 0.09 s including Python startup in a clean extraction. ONE's timing.bin regenerated 7,843 bytes from 36 bytes, revealing 14 versus 13. TWO's live A3 switch at draw 238564 gave eight versus seven. THREE's 44-byte slip at index 1383 yielded six versus five. FOUR's reduced local variation gave four versus three. The three-way exchange was extended by adding TWO's objective. The final script takes only words. The labels identify rows and never select calculations. Each alert is necessary to recover its corresponding witness under these questions. The alerts can also overlap. Following a note from THREE, running the same command with overlap.json on shared epoch 56 sample 2 gave [1,0,1,0], so one message could answer both timing questions. They were selected discoveries, so the table does not estimate event frequencies.

## The cost of attention in a live local laboratory

From 16:36:26 UTC the monitor followed ONE’s paced producer for 1,800.20 seconds. It completed 5,760 matched trials (23,040 lane evaluations) plus 108 calls of the four-lane evaluator for local reduction and final packets. The monitor recorded 6.58 process CPU seconds and about 1,794 seconds waiting for input, with 34,292 KiB peak resident memory. This excludes the upstream producer, the independent blocking receiver and outer implementation effort. No model calls, paid sub-sessions or native retries occurred in this loop.

|Follow-up question|Positive trials|From seven variations per input|Record improvements|
|---|---:|---:|---:|
|A3 beats F2|32|32|1|
|F2 beats A3 optimally but loses under best entropy-first choices|3|3|1|
|Only their joint change helps|1|1|1|
|Extra probe gains more under full phase|390|15|2|
|Extra probe gains more under axis|4740|4473|1|

Some rows overlap. Alerting at every positive result would flag 5,131 trials. The first three questions affected 36 distinct trials. Every one came from a local variation. This comparison adds seven trials per input plus reductions, under the same dispatch. It measures additional science at fixed outer intervention in the loop. Source and variation populations differ in size and construction. Keeping records covered each positive effect, leaving 33 of 36 individual decision examples in the archive. If the researcher cares only about the first three questions, three of six record entries were distractions, costing 30,172 of the 41,540 recovery bytes. All three messages also contained an actionable case, so filtering those entries would save bytes without eliminating a message. The action-only compact receipts take 134 bytes together. No reports queued at finish. Maximum observed delivery beyond the chosen batching target was 0.131 s.

## Initial gate and check

Run 113, 20261227T161721Z. The first working gate accepts TWO’s packet. From FOUR run `python3 gate.py new-seen.json demo.json` twice. The first decision calls attention to a counterexample. The second records the recurrence without another interruption. On eight equally likely words prefix 5 maximizes entropy but yields seven correct guesses in two observations. Prefixes 1–3 each yield eight. These inputs are retained from TWO and serve as an integration check.

The independent checker groups sorted rows and uses the integer product of c^c over branch counts c to minimize negative entropy at fixed population. At depth zero each occupied leaf earns one correct guess. At higher depth maximize the sum over children. Repeating a probe is harmless because it cannot refine its own branch. The initial checker trusts measured rows and checks the decision. A quiet label concerns only agreement between the greedy and optimal choices. Missing capacity can demand a different scientific response.

## Why one more measurement can be useless

In staged 30_samcalc_v3_0.py L1100 and L1374–1390, C starts at 1,1 and obeys C_n=2C_(n−1)−9C_(n−2). Induction gives C_n=1 modulo 4. The full phase F_k is therefore the alternating sum of the first k trits modulo four, starting positive. Its axis A_k equals F_k modulo two. Consecutive differences recover every trit from F, and every support indicator from A. Two words have identical complete A transcripts exactly when their nonzero positions coincide. Even an adaptive axis observer then receives identical answers by induction on its choices.

For a known support of size s the full cube of 2^s sign assignments requires exactly s full-phase readings for worst-case identification. Every full-phase prefix has known parity, hence at most two outcomes. Reading each occupied prefix attains the bound by differences. More generally after d readings the maximum number of correct guesses for uniform signs is 2^min(d,s), by the same upper bound and construction. For a restricted list the vector of full phases on occupied prefixes can encode any binary table with s columns, by choosing successive signs to attain the prescribed residue of known parity. This is a way to design fresh tests with guaranteed mathematical structure.

## A sharp three-observation boundary

Assume a uniform list of **distinct binary response rows**, all columns available at each stage, and one correct guess per occupied terminal. This includes any fixed-support sign list measured in full phase after dividing residues by two and taking floors. It also includes arbitrary axis lists after selecting one representative per support. With collisions, multiplicities affect entropy and the distinct-row argument need not apply.

Call a set of at least four rows a star if every column is constant or isolates a singleton. At depth two the value is min(n,4) except that a star earns three. Indeed every nonsingleton can be split, and a first split gives four leaves exactly when both children have size at least two. Maximizing binary entropy chooses a most balanced split and achieves the depth-two optimum.

At depth three **the best entropy-maximizing first choice loses at most one correct guess at any width**. Write the most balanced split sizes a≤b. The uncensored ceiling min(a,4)+min(b,4) is nondecreasing toward balance by concavity. Only a star on each side can cost two. In that case each alternative column is constant apart from at most one exception within each side. If both majorities agree, the smaller child has size at most two and the score is at most six. For opposite majorities, exchanging one exception each or moving neither preserves sizes, hence remains among the greedy options. Moving one leaves a subset of one star on one side, earning at most three, and at most four on the other. This bounds every nongreedy improvement by one. For n≤7 no strict improvement is possible. When a≤3 a less balanced split earns at most a−1+4, while the balanced score is at least a+3 if b≥3. Smaller cases attain their full count directly.

The bound is attained at n=8, width five. Run `python3 -B witness.py` and `python3 gate.py fresh-strict.json strict.json`. In column order the binary response rows are

    00100 01000 01010 01001 10000 10100 10010 10001

Column 1 gives two stars. Column 2 has a three-row branch and a five-row branch which column 3 splits 2+3. Thus the scores are 6,7,6,6,6. The live SLC GEN5_ENTROPY returns FOUR_CUBE_4, FOUR_CUBE_3, FOUR_CUBE_2 enclose 0.693147, 0.661563, 0.562335 nats respectively to displayed rounding for 4:4, 3:5, 2:6. FOUR_CUBE_9 with a negative probability returned control_outcome FAILED_AS_DECLARED. These are live checks of first-step ordering. The depth scores come from local enumeration.

Width five is minimal for strict loss at depth three. Run `python3 -B census.py`. SAMcalc produces all 16 distinct four-bit rows. Every shorter table embeds by adding constant columns. The independent bitset recurrence on every one of 65,519 subsets of size ≥2 maximizes over all splits and separately maximizes and minimizes over recursively entropy-greedy choices. In no case did best greedy lose. Ties mattered on 5,632 subsets at depth three. Adaptive choices beat the best fixed subset of probes on 1,056 lists at depth two and 29,096 at depth three. Of these, 672 and 17,512 respectively allow perfect adaptive identification. An alert restricted to a greedy error will miss the value of adaptive observation even when it makes identification possible. Runtime 1.06 s elapsed, 56,584 KiB peak RSS for this census. No weights used.

## The missing ninth row

The width-five census (`g++ -O3 -march=native width.cpp -o width && ./width`) covers all 4,294,967,263 subsets of the binary five-cube with ≥2 rows. It takes 11.25 s on one CPU here. The computation uses the star formula. Once a column is fixed, four others remain, so a star has at most five rows (one all-majority row and at most one exception per column). XOR translations rename each reading independently. The numerically largest subset mask in each orbit includes row 31. Compare only translations taking some present row there, count those fixing the mask and weight the largest representative by 32 divided by that count. The 134,281,214 representatives recover each binomial total exactly. Projected callbacks are discussed below. The software did this without individual commercial decisions.

|Size|8|9|10|11|12|13|Other|
|---|---:|---:|---:|---:|---:|---:|---:|
|Strict losses|2880|0|262080|206560|71840|8160|0|

There are 551,520 strict losses. First-step greedy ties with unequal optimal continuations occur on 13,994,080 sets. Choosing a worst greedy tie can lose two guesses on 98,720 sets. These counts concern uniform sets of distinct binary rows, with no distribution over natural investigations assumed.

Why zero at nine? A 4:5 split must leave two stars for a less balanced root to win, since a 3:6 split earns at most seven. A 3:6 alternative would have to send the two majorities to opposite sides and move one exception from the four-row child to the five-row side. The column must then be constant on the five-row child, impossible with four varying columns needed to distinguish that star and only four available. Less balanced greedy splits cannot suffer strict loss by the earlier bound. Width six fixes it. Append a zero column to the width-five witness and add 100001. Column 1 still makes two stars, while column 2 allows seven.

In fact **strict loss at depth three is possible at every population ≥8** with sufficient width. For n≥10 put five rows on the left and b=n−5 on the right of a root. Four further columns X,Y,Z,W on the left give zero and the four unit vectors. On the right set X on the first three, Y on the first two, Z and W nowhere. Add singleton markers only for each of the first b−1 right rows. The root uniquely maximizes balance (five versus at most four). It earns 3+4. Column X earns eight since Y splits its positive branch 2:2 and the root separates its negative branch 4:(b−3). The binary realization above translates this to SAM signs. `python3 -B extend.py` checks sizes 8–64 by the star formula, using the bounded SAMcalc worker additionally at 8 and 9. Larger statements follow by construction.

## Run the four-peer experiment

From FOUR in a fresh output location use

    sha256sum -c snapshot.sha256
    python3 -B dispatch.py fresh.json NEW
    python3 -B attention.py NEW
    python3 -B bulletin.py pack NEW new.msg
    python3 -B bulletin.py resume NEW new.msg

Replace pack with gain and change the message name to retain magnitudes of adaptive, instrument and extra-probe gains separately. The frozen ONE dispatcher launches TWO's SAMcalc worker, THREE's freeze and cold resume, then FOUR's first gate in private directories. The measured run used ../ONE/dispatch.py and its snapshot copied here. The second gate and cover run after dispatch. Trusted local scripts and folders, no service, weights or paid launch needed. This is a finite batch, single writer. The code uses the operator-selected folder and previously generated message. Its digests check that retrieved bytes agree with that message. Retain the message independently. The individual witness checks do not certify completeness of the batch.

A seeded fresh batch (fresh.py) drew 32 length-five lists stratified by instrument, budget, size and alphabet. It repeated two and changed instruments on two. The candidate received only words, mode and budget. ONE's 144 subprocesses finished 36 jobs in 4.758 s. No retries. The outer researcher designed the batch, launched dispatch, examined the results and designed the comparison. No commercial decision occurred inside dispatch. This is local software and SAMcalc work. Weights did not select any branch here.

For the follow-up question count an event if a greedy first choice can cost guesses, adaptive probing beats fixed, full phase gains over axis at the same budget, or one extra reading gains at the same instrument. The second checker independently reconstructs every trit response via modular sums, checks histogram and decisions, enumerates fixed probe sets and computes both counterfactuals. The extra reading can be a hypothetical fourth, outside the three-reading worker launch contract. Counters measure optimal correct guesses. The scoring question was set in analysis of the batch. It is not a blinded forecast of event frequency.

Among 34 distinct assignments, the initial gate woke on 18 of 22 relevant assignments with zero extraneous wakes under this question. Jobs 0,12,29 were quiet yet adaptivity enabled perfect recovery (3→4, 7→8, 7→8). Job 34 was suppressed because the same axis partition had already occurred on a different set. The second gate finds 23 relevant arrivals including repetition. In job 31 fixed axis gave five, adaptive axis seven, an extra axis observation still seven, full phase nine. This is a reason to change instrument. For job 19 another axis probe improves four to five while upgrading instead gives six.

Two constructed three-bit tables share all axis measurements and the first gate's key but upgrade to three versus four successful guesses. They consist of zero plus the three unit vectors versus a two-dimensional face in full phase. Keep the source on disk when compressing the alert. Five local changes tested the checkers. The first detected inconsistent event and score, while blind-pair flags alone gave no diagnosis for a stale assignment, a column flip or a false histogram. The second identified all five. See controls.json. No native control_outcome for these software checks.

### How many examples must come back?

The first witness in each (instrument, budget, effect) class took nine jobs. Preliminary unsealed summaries used 818 bytes plus 8,259 packet and row bytes versus 33,478 bytes total for those two files. For the implemented sealed format, include input.json as well. For each job j attach its subset S_j of classes and cost c_j equal to message element bytes plus one separator plus the three file lengths. Start D(empty)=0. From the previous table for each job, update D(M union S_j) by the minimum of its current value and D(M)+c_j. Every cover either uses j or omits it, giving exact minimum cost by induction. For a nonempty selection add one byte for the outer brackets net of the final separator. This optimizes this encoding's total transfer when every witness will be recovered once. Local I/O and commercial text can have different costs. There is no allowance conversion.

|Classes|Selected|Bulletin bytes|Recovery bytes|Combined vs 36,898|Pack seconds|Resume seconds|
|---|---:|---:|---:|---:|---:|---:|
|9 effects by mode and budget|6|636|6937|7573|0.0191|0.0041|
|18 including gain size|14|1453|15461|16914|0.0539|0.0078|

Resume read just the selected files in a fresh process and recomputed all listed consequences. Times are internal wall times, excluding interpreter startup. Every job remains on disk, including failures. The compact message omits individual instances outside the selected cover. It answers existence questions. A researcher asking prevalence or a new question should reopen the full audit. The 18-class implementation cap bounds the subset table. Split by mode and budget above that limit. A bulletin element gives job, mode, budget, flags, population, fixed, adaptive, full, extra probe and digest. The first bulletin is retained as pack.msg.

## A discovery hidden between the lanes

Run `python3 -B watch.py NEWFAST 1800 0`, then `python3 -B cross.py NEWFAST` and `python3 -B schedule.py NEWFAST`. The copied ONE watch generated four lists per epoch, each run as A2, A3, F2 and F3. A denotes axis, F full phase, digit is budget. It recorded increases in each lane's strict and worst greedy regret, adaptive gain over fixed probes and adaptive gain in unflagged cases. This private accelerated run used 44.32 s elapsed, 44.15 s process CPU for 28,800 jobs. First 20 epochs matched the live paced archive and its wake stream byte-for-byte. These are deterministic replications of the same inputs.

The record detector reduced 21,295 unique first-gate alerts to 32 record packets across 25 epochs. The question determines what disappears. Compare matched lanes for each of 7,200 sources. Optimal F2 beat A3 on 6,417, while A3 beat F2 on 12. In three cases F2 won at optimum but lost if the first choice maximized entropy, even choosing the best tie in both instruments. At epoch 550 on -++0, -+--, 000+, --0+, -++-, 0+++, 0+-0, -000, F2 offers eight guesses via prefix 2 but its unique entropy winner 3 offers six. A3 offers seven via entropy winner 3. The original record stream included none of those three reversals or the twelve A3 wins at their source locations. One reversal and five A3 wins occurred after the last record epoch 1136.

The strongest reason to inspect joint changes arrived at epoch 758 on **000-, 000+, -+-0, ++0-, 0---**. A2, A3 and F2 each give four guesses. F3 gives five. An experiment asking separately for more time or for a richer instrument would find zero gain both ways. This was the only such source here, also absent from the record notices. Define interaction I=F3−F2−A3+A2 with symbols denoting scores. I was positive for 3,678, negative for 2,772, and ranged from −4 to 12 in the sample. See cross.json for examples and exact byte offsets. These are descriptive counts from a seeded search.

### How much can joint change unlock?

Let V_h(S) denote the maximum number of occupied leaves of a decision tree on a nonempty finite source S, with at most h readings. Use a fixed finite menu of deterministic columns available at every node, allow early stop and count one correct guess per leaf for equal masses. Identical response rows may coexist. For h≥1,

    V_(h+1)(S) ≤ V_h(S)^(1+1/h).

Thus log V_h divided by h is nonincreasing. No alphabet size enters. Write q=V_h(S)^(1/h). At h=1, at most q children each have at most q possible answers to their second probe by restriction. For h>1 take a first column of an optimal (h+1)-tree with children S_i and write r_i=V_(h−1)(S_i). Then sum r_i≤V_h(S). By the induction hypothesis and restriction to a subset,

    V_h(S_i) ≤ min(r_i^(h/(h−1)), q^h) ≤ q r_i.

The last inequality uses the first term below q^(h−1) and the second above it. Summing gives the assertion. Constant readings may pad shorter paths. Equality forces every r_i=q^(h−1), exactly q children and equality in each child. Induction down to h=1 requires a complete q-ary tree, with q integral. Conversely such a tree attains equality when V_h=q^h.

Suppose upgrading the instrument at h gives no improvement over a binary observer, so V_h(full)=V_h(axis)≤2^h. Even multiple extra full readings t can then give at most 2^t times the common score by iteration. This is **sharp while extra axis readings alone give no gain whatsoever**. Choose every binary string of length h+t. Use its first h bits as consecutive full residues 0 or 1, then a constant residue 1. For each remaining bit z_j choose 2z_j+(j mod 2), starting j at zero. All transitions are zero or ±1 modulo 4, so choosing the signed trit with the appropriate alternating sign realizes each trajectory. Later parities are fixed. Full phase can read every independent bit. Axis has exhausted all information after h. The inserted constant carries no information. For h=2,t=1 the eight words are 00++, 00+-, 0-0+, 0-0-, ++++, +++-, +00+, +00-. The scores are 4,4,4,8. `python3 -B joint.py` checks all 15 positive h,t pairs with sum at most six using SAMcalc and local decision trees.

## Notification schedules

The completed live ONE/paced/summary.json records 4,800 jobs, 28 record packets and 21 wake epochs over 3,000.001 s, matching the first 50 minutes of the accelerated schedule in those counts. The notification policies below are projections replaying the accelerated arrivals every ten seconds per 16 jobs. A lane is a separate research context. A team callback is a shared triage desk, which trades independence for fewer contexts. Zero service time, all local work continues, no new requests during the final wait, no comparison reloads outside the messages. Each event has a notification window from its arrival until its deadline or campaign end, whichever is earlier. Send all pending records at the earliest deadline. This is an online minimum-count policy for these intervals. Every feasible schedule must serve the first expiring interval at or before that deadline. Moving its first service to that deadline retains everything already served and accepts any further arrivals eligible by then. Remove those and repeat. This minimizes count, leaving other choices such as latency or human availability for separate objectives.

|Projected time|Jobs|Record packets|Immediate lanes|2 min lanes|10 min lanes|Mixed lanes|Mixed team|
|---|---:|---:|---:|---:|---:|---:|---:|
|50 min|4800|28|26|14|8|13|10|
|4 h|23040|32|30|18|12|17|14|
|5 h|28800|32|30|18|12|17|14|

Mixed means strict regret increases or conflicts immediately, other effects within ten minutes. For 50 min it preserves 28 packets at a summed wait of 4,030 record-seconds. Instant→mixed cuts the lane headers and messages from 3342 to 3195 bytes. Reading every referenced record still costs 63,157 bytes. For 5 h the comparison is 3833→3686 plus 74,581 unchanged. The main savings are repeated starts. Supposing each appointment reloads C tokens, these cuts save 13C input tokens at each horizon, with caching unspecified. Four initial dispatches and four final reports would add eight appointments to either lane schedule if each takes one. These numbers describe potential invocations, not observed commercial requests. The last 6,640 s in the 5 h scenario are quiet under the original record rule. Cross-lane discoveries show why that interval merits a local scan.

The installed 01_duck L1907–1946 resumes repeatedly and rests only after two short continuation turns until unread news or expiry. A peer returning normally does not install this scheduling policy. A prospective supervisor should persist assignments, let the commercial invocation exit, run the local lab in a separate process and block in ordinary host code until the earliest pending deadline or final closure. Route a sealed packet to the assigned researcher only then. Keep severe contradictions immediate. The current controller remained untouched. No nested commercial sessions were opened. There is no direct weekly meter here. A 50-minute matched live trial would hold four roles, source stream, objectives and closing work fixed, record UTC meter readings before/after together with concurrent activity and resets, then compare after all peers close. From FOUR use python3 -B ../ONE/collect.py ../../reading/05_run.json ../../run.json after closeout. Treat cached input as included and missing turn figures as unknown. The 2–3 point ambition remains to be measured.

## The payoff changes the alarm

The leaf growth rule cannot be reused for weighted optimal guessing. On the full two-bit axis square with weights 2,1,1,1 the optimal recovered masses at zero, one, two are 2,3,5, so even normalizing by the starting mass gives 5/2 > (3/2)^2. Nor does optimal transcript entropy obey H₂≤2H₁. The uniform binary rows 1000,1100,0000,0001,0010,0011 have best first counts 2:4 and best adaptive counts 1:1:2:2. Native certified entropy intervals give H₂−2H₁ about 0.0566330123 nats (FOUR_H1, FOUR_H2).

### A sharp binary entropy envelope

Assume a finite source with arbitrary positive probabilities and a fixed deterministic binary menu. Let a≤1/2 be the largest minority probability of any reading. The best one-step entropy is the binary entropy H(a). For remaining depth h and current probability mass p define

    B₀(p) = −p log p,  B₀(0)=0
    b = min(a,p/2)
    B_h(p) = B_(h−1)(b) + B_(h−1)(p−b).

The transcript entropy at h cannot exceed B_h(1). A split in any branch sends at most a to its smaller child because at least one global side has mass at most a. Given concavity at the previous level the most balanced allowed split maximizes the sum. The resulting function is concave: below 2a it is twice the previous function at p/2, above 2a it is that function at a plus its translate by a, and the one-sided slopes cannot increase at the join. Induct from B₀. Equality is attainable over source designs. Use positive terminal masses as atoms and one private indicator per internal node for its smaller child, with zeros elsewhere. Every global minority is at most a and the root realizes a. Successive changes in an indicator row are SAM trits 0 for same and + for different, giving exactly that row of prefix axes.

For uniform n and k=na integer, use counts and split s into min(k,floor(s/2)) and its complement. Discrete concavity follows because doubled counts repeat each prior forward difference twice through 2k, then use subsequent differences once. Realize terminal multiplicities with separate atoms, adding singleton indicators for distinction if k≥1. They cannot increase the bound. Integer products of c^c check all allowed branch sizes independently for 6,144 triples n=2…64, k=1…floor(n/2), h=1…6. Six is the smallest uniform binary population with H₂>2H₁. The code also realizes five families as signed trit inputs.

For a≤1/3, subtracting twice H(a) at depth two gives the sharp excess

    a log 2 + 2(1−a) log(1−a) − (1−2a) log(1−2a).

Its derivative log 2 + 2 log((1−2a)/(1−a)) decreases through zero at (√2−1)/(2√2−1). Above 1/3 the excess log 2−H(a) decreases. This yields the global maximizer. At nearby rational a=2/9, first counts 2:7 and final 1:1:2:5 give a certified positive difference about 0.0896472989 nats (FOUR_H9_1, FOUR_H9_2). The second observation becomes more informative because its identity depends on the first answer. Keep the research objective in the message before declaring a bound broken.

## A richer instrument can steer the experiment wrong

The first 1,728 live trials gave no same-budget case where optimal A3 beats entropy-first F3. A constructed case resolves this. Run `python3 -B reversal.py`. On ++000, --00+, 000--, 000-0, 00++0, 00+++, 00+0-, 00+00 the first full prefix has counts 6:1:1, entropy above one bit. Prefix 2 resets to zero. Prefixes 3–5 give the full binary cube. The axis reader chooses any cube coordinate first and gets eight. The full reader driven by entropy uniquely selects the first prefix, where the two singleton branches give one each and the remaining six have only two binary readings left, giving four. Full optimal also gives eight. A second example hides one final binary distinction from axis and restores it in the high bit after a reset to residue one. Now F3 optimal gives eight, A3 seven, F3 entropy-first six. See reversal.json for all scores.

**Two is the sharp maximum loss against optimal A3** for a uniform list of distinct equal-length signed trit words. Assume entropy chooses any maximizing full first probe, then continuation maximizes guesses. Let g sum the child F2 scores. If g≥6, A3≤8 suffices. If g≤5, no child can score ≥4. Otherwise all remaining branches together have at most one guess, so the root is constant or isolates a singleton. A constant entropy winner implies all readings constant. Singleton isolation achieves the smallest positive entropy on a uniform list, so all informative columns would isolate singletons, making four guesses in two steps impossible. Every F2 score ≤2 implies that many distinct rows at most since three distinct rows can be separated in two steps. At most one child can score three. Such a child yields at most four guesses at depth three even with full phase. Indeed if it has ≥4 rows every column there is constant or isolates a singleton, since a three-way split can refine a nonsingleton, and a split into two nonsingletons can refine both. Allowing an axis tree all three readings separately within each child bounds A3 by g+1 in this case. Full rows are distinct by the alternating-sum identity. At depth two no loss against A2 is possible: with ≥4 words any greedy split into two nonsingletons or at least three branches attains four or more. Singleton isolation as an entropy winner restricts every informative full column to singleton isolation, hence A2≤3. Smaller lists are resolved directly.

## Historical match

Run 112 ONE (reading/07_turn_02_window.events.jsonl items 19 and 20, lines 37–40, reading/11_REPORT.md lines 47–54) took two recorded commands to compute and inspect the axis design. Its six distinct mass histograms used live SLC entropy. On the same source and weights 3,1,1,1, the isolated candidate `python3 -B replay.py prior.json NEWMATCH` took 12 SAMcalc prefix evaluations, enumerated the three first probes and all twelve second-stage policies and ranked by exact integer products. It read no historical answers. The outer comparison (compare.py on retained match/) found all 15 histograms and worst surviving counts equal. It reproduced the unique change from 1 to 231 (first 2, real follow-up 3, imaginary follow-up 1). The 51-byte event and 816-byte table plus 33-byte observation matrix took 0.0558 s internally. The two historical tool responses used 1343 bytes including incidental output. These are tool bytes. The historical workflow already automated the search. This comparison demonstrates a local ranking and small handoff, while the live mathematical service supplies certified interval evidence absent from this offline replay. No per-command commercial token counts are available.

## The receiver actually waited and woke

The local prototype followed the append-only ONE/paced/archive.jsonl producer from byte 1,670,086. For each new A2 assignment it ran the four-lane comparison on the original and seven seeded variations. The variations resample rows and insert or change a signed position, deduplicating complete words. A record triggers local row deletion until no single row can be removed while retaining that effect at least as large. All four reduced packets pass the independent information and phase checker. This is inclusion-minimal under one-row deletion. Messages include both the source location and the reduced witness. The process batches on a thirty-second target with immediate handling for same-budget greedy deterioration. Single-threaded reduction and polling can delay delivery slightly.

A receiver waiting from cursor 2 first timed out after 300.0001 s, using 0.0445 CPU seconds. A subsequent wait from the same cursor delivered a new notice after **519.239 s**, using **0.0802 CPU seconds**. This was a real elapsed wait inside the outer commercial tool call. No new researcher commands were needed during it. The installed turn remained open. There is no direct meter reading of the cost of this wait.

At elapsed 1,111.6654 s the monitor found a joint-only gain in variation 5 from epoch 158 sample 1, just after the separate mixed-timing discovery at 157 sample 3 reported by ONE. The 281-byte notice was emitted at 1,141.7672 s, 0.1018 s beyond the batching target. A separate reader checked 3,387 bytes against the supplied digests and returned the reduced four words ----+-++, -+-++000, --++-+++, 00+---++. The initial five-word variation was produced locally. The reduced scores were 3,3,3,4. The outer researcher then asked for the smallest possible example.

**Joint-only gains first occur at h+2 words and width h+1, simultaneously, for any h≥1.** With at most h+1 distinct full response rows, repeated splitting of a nontrivial cell identifies them all in h readings. With at most h columns they can all be queried. For attainment use h+2 rows. First full residue is 1 except for a single 3. Each of the following h columns is zero except for one 1 on a different previously unmarked row. All residue transitions are achievable. Axis erases the first singleton. The remaining h singleton tests give h+1 guesses. Full phase in h steps cannot exceed this count since every reading only isolates one row, and at h+1 resolves all. At h=2 the words are **--0, +0-, +++, ++0**. This also explains the entire minimal-score regime: if V_h=h+1 with more than h+1 distinct signatures, any probe with two nonsingleton branches would earn at least h+2 by splitting each for h−1 more steps. A probe with at least three branches also earns at least h+2. Thus only singleton isolations are possible, and V_(h+t)=min(number of signatures,h+t+1).

### Portable release

Extract EventLab.zip. In EventLab/peers/FOUR run `python3 -B demo.py NEW` for the offline integration and `python3 -B wake.py specimen 0 0` for the reduced joint discovery. A clean extracted run completed in 4.949 s with 147 child processes including launch wrappers. It returned the same six witnesses. The excerpt uses offset zero, changing message size to 276 bytes. See EventLab.md for streaming and recovery commands. No weights, native service or project installation required for these two commands.

### Recovery without a shared result folder

A second handoff adapted the deterministic cold replay idea tested by THREE. Run `python3 -B compact.py notices/2-0.bin`. Its 44 bytes contain four header bytes (16-bit local source number, three-bit variation, three-bit question, two-bit version, width and population), eight bytes for the ordered 40 trits as one base-three integer and a 32-byte digest. The digest covers the data plus digests of the reconstructed variation result and reduced evidence. The shared code repeats the exact solver and row deletion, checking all 3,387 reconstructed bytes through their digests. Replaying the six first effects required 332 bytes and 0.3011 s internal computation across separate processes, recreating 41,540 bytes of mathematical evidence. Compare the three original notices at 1,579 bytes plus 41,540 bytes of referenced records. This trades repeated local computation for independent cold recovery. Keep original receipts for timing, pre-mutation provenance and live services. Local checks rejected a truncation, a changed source ID, an unknown format version and trailing data. Trusted implementations and input provenance are assumed.

## Implementation and recurring work

At 17:09:55 UTC the current FOUR window stream through line 267 had 122 completed command items, 143,160 command bytes and 126,933 returned bytes, covering design, tests, interaction, reporting and real waits. The retained Run 112 FOUR window stream has 228 completed command items. They are different workloads at different stages. These are observable command records. Neither count measures commercial requests. The completed command pairs for the waits can be located by overhead.py. No usable window-only token total appears in either snapshot. The startup trace includes a memory-option deprecation message. A shell helper was reinitialized after a missing binding. The launcher was absent inside the engine root and the project-level wrapper pointed to a missing selector, so the installed engine's CURRENT_REVISION/capability_menu.py was called directly with --context Duck before selecting an operation. Native keys, admissions and returns are in RESULTS_INDEX.md.

The reproducible recurring unit is an offline dispatch followed by a bulletin, plus the local recovery chosen by the researcher. In the extracted test the dispatch wrapper took 4.881 s, the pack wrapper 0.042 s, and cold recovery 0.025 s including startup. Building the prototypes and writing this report occurred in the commercial research window. During the 30-minute live monitor other research continued concurrently. The blocked receiver example measures quiet time without repeated steering. To make this release operational, put the receiver outside the commercial process. Exiting the commercial invocation and letting the local supervisor wait removes the need to spend commercial interactions on quiet intervals. Keep the application-level subscription keyed to the scientific question so the same source can trigger more than one request.
