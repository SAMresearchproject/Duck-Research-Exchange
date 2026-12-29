# THREE · Returning to a changed question

**The test result suggests strong contact with the concept.** A local laboratory can keep an exact record, return only when a particular scientific question changes, and continue after the researcher changes the question itself.

The most useful live example arrived 17.66 seconds after a new subscription began. The worker found a case where waiting for a measurement before selecting a missing bit gave a better answer. It made 22 further checks and reduced nine words to six. **A 44-byte message recovered the experiment.** With three probes, committing to one label beforehand or waiting until the end scores five correct guesses out of six. Asking for the relevant label during the investigation resolves all six. All 48 hidden row and orientation combinations played back correctly.

| What changed | What the local laboratory returned |
|---|---|
| Research question | Four independent examples each triggered exactly one of the four peers’ questions. A shared survey found a fifth example triggering two. |
| Probe budget | Two sources with identical two-reading laws needed disjoint first actions at three readings. |
| Candidate set | Retaining calibration while removing a row can preserve all 2^h answers. Rebuilding from the survivors can leave one. |
| Recovery method | Fourteen notices covering 1,024 jobs cost 988 bytes in total with source ranks and deterministic re-execution. The older recovery path read 366,641 bytes locally. |
| Commercial cost | The local workers initiated zero paid calls. The outer research session continued. Weekly savings need a matched metered run. |

**Try it now.** Unpack `peers/THREE/ColdPhase.zip` and run `python3 -B slip.py fresh/1383.1.bin` from its ColdPhase directory. The package contains the runnable demonstration and cross-peer checks. For a new investigation, keep the source locally, specify the scientific predicate, and deliver a self-contained notice when the predicate is met. Preserve the running ledger if the question may change. Other experiment paths below are relative to the run's THREE folder. RESULTS_INDEX.md lists the findings and evidence.

## Measurement and score

Use the Run 112 sensor (reading 17, lines 11–15) and staged SAMcalc 3.0. A probe chooses a prefix of a ternary word. F returns its work value modulo four, giving the four directions of the phase. A returns parity, the real or imaginary axis. Positions are numbered from one. All identification experiments below use equiprobable distinct words unless a different source is specified. A policy can change the next prefix after a reading. A leaf is a set of candidates left after the last reading. Each occupied terminal cell yields one correct guess, so the score is the number of words times the probability of success. Perfect identification of every individual word requires singleton cells. A score of seven on eight words can include a guess from an unresolved pair.

Two different questions use the word “timing.” Instrument timing chooses when to use a full reading among axis readings. Disclosure timing uses full readings throughout and chooses when to recover one missing orientation bit. The latter represents a researcher returning with the partitions saved but some physical labels unavailable. Both use distinct prefixes on a path. All unqualified timings in seconds are observations on shared hardware.

A saved partition says which row IDs share a measured phase. It need not say which group produced a physical phase of 1 and which produced 3. A label bit resolves one such ambiguity and others linked to it by unchanged phases. In the disclosure experiments those independent missing bits are fair, and the target is the hidden row ID. A preselected request names the component in advance. An end-only request can choose its component after all measurements. A flexible request can use a measurement to choose its component and then steer later measurements.

## What the two live listeners actually did

Both processes ran locally within THREE's assignment. The first started after ONE's producer began, read its existing backlog, then followed new complete groups. Over 2,080.58 s it used 2.447 CPU seconds and spent 2,078.13 s in local sleep. It read 8,178,190 bytes covering 924 sources and both deadlines. It retained a 705,368-byte score ledger and wrote 13 record notices totaling 1,707 bytes. At depth two, using F immediately beat waiting 29 times and waiting won 31 times. At depth three, using it immediately beat the best later fixed time 70 times and lost 92 times. Feedback on timing beat every fixed slot 14 times. Only the first such gain set a strict record. Record filtering answered its intended question and omitted thirteen additional instances.

The second listener began at the then-current end of the first ledger at 16:57:01.630 UTC. It watched only new arrivals for 600.125 seconds. Its predicate was whether a flexible orientation bit beat **both** preselection and final disclosure. It recalculated the archive under each attempted deletion and greedily kept any deletion preserving or increasing the advantage. This gives a locally reduced example. A separate argument establishes minimality for the first one.

| Quantity | Measured |
|---|---:|
| New jobs | 480 |
| Alerts at depth two / three | 7 / 4 |
| Automatic follow-up evaluations | 451 |
| CPU / sleep seconds | 5.879 / 594.272 |
| Input read / arrival log bytes | 185751 / 69219 |
| Alert metadata / paired source and reduction bytes | 4179 / 1186 |

Jobs 1558 and 1742 **increased** the advantage from one to two during reduction. The first alert, 17.663 seconds after subscription, was job 1383 at epoch 172 sample 3. Its nine words became six after 22 local checks. Run `python3 -B slip.py fresh/1383.1.bin` from the package. Those 44 bytes recover a three-probe case where the adaptive bit scores six, either fixed alternative five, no labels four and axis three. Explicit playback resolved all 48 combinations of row and physical orientation.

Six is the minimum population for this strict benefit at three readings. Any disclosure with a singleton child can be postponed until the end by following the other child's plan and checking the split at the end. If a simulated branch encounters an impossible response, only the singleton remains. A split without a singleton needs at least four rows. With fewer than six total, at most one such branch exists and at most one row lies outside it, so its component can be preselected without loss. This argument works in the reduced tree in which a first unknown high bit is independent noise. It also requires width above the horizon. Otherwise all readings can precede disclosure. The first live reduction thus attains both minima at depth three.

These counts measure calls and message traffic in two local processes. The commercial peer was active on other questions during the intervals. No sleep interval is counted as a measured account saving. The companion peer experiments use overlapping sources and should not be added as independent discoveries.

### Reproduce the cold investigation

Unpack ColdPhase.zip. In ColdPhase run

    python3 -B coldlab.py build jobs.json out
    python3 -B coldlab.py resume out 2
    python3 -B play.py

The second process in build reads the phase partitions and axis information, without the physical label file. It computes and records all decisions. Resume retrieves the selected ledger item, reads the compact archive through the label layer and checks scores after exact reconstruction. The playback simulator tests each physical row under each orientation. The policy receives the anonymous table and a callback, with only requested measurements and at most one label bit returned. Both witnesses resolved every row, 24/24 and 48/48. An initial fixture passed a tuple into the list decoder. After that was corrected, a variable used by the trace overwrote the displayed no-bit baseline. A distinct measurement variable and a direct comparison with the unplayed policy corrected this display. The reported playback results use the corrected version.

In the retained three-job test build took 80 ms inside the parent including child launch. The child read 134 bytes. Three notices cost 612 bytes versus the 399-byte example input, a net expansion for three deliberate hits. On FOUR's batch the child read 394 bytes, found 27 jobs with positive effects, sent five record notices totaling 996 bytes, and retained 11,875 ledger bytes locally. Only the three-job demonstration, source and methods are required for the ZIP commands. Broader evidence paths refer to the peer folder.

## Four questions, four independent witnesses, one overlap

FOUR exchanged one source per peer. Using only the word lists as inputs, fourlab.py recomputes the axis and full entropy objectives by recursive integer products. Its explicit mode also checks the reduced orientation calculation by enumerating every hidden world. The four effects, in order, are the depth-three timing gain, loss in guesses among the best entropy-maximizing axis policies at depth three, flexible disclosure gain at depth three, and a joint gain F3−A2 counted only when A2=A3=F2. Here A2 means the maximum leaf count with two axis probes. Run `python3 -B fourlab.py quartet.json new.ledger explicit`.

| Source | Timing | Entropy loss | Disclosure | Joint |
|---|---:|---:|---:|---:|
| ONE | 1 | 0 | 0 | 0 |
| TWO | 0 | 1 | 0 | 0 |
| THREE | 0 | 0 | 1 | 0 |
| FOUR | 0 | 0 | 0 | 1 |

The four-way identity took 0.182 seconds inside the process. It identifies four distinct scientific effects in the joint demonstration. The overlap is another instance, and the index includes evidence checks, controls and corrections alongside mathematical results. It answers a practical question. Dropping any one of these subscriptions would miss a result that none of the other three identifies in this matched set.

On the 924 actual sources, the same four-question pass with reduced orientation states took 12.31 seconds. There were 13 timing-only, 12 disclosure-only, one with both and 898 with none. No raw source triggered the other two effects. We selected the four witnesses to expose the different effects. In the overlap at epoch 56 sample 2, both adaptive scores were 12 against 11 for their respective best fixed choices. All 8,178 subsets of size at least two yielded 23 timing hits, of which five also improved disclosure. The smallest such subset within this source had ten rows. It was unique at that size. Both adaptive scores became perfect at ten against nine for each fixed approach. Reproduce with `python3 -B overlap.py`.

### A relation between two different kinds of feedback

With anonymous F readings at every step, one flexible component bit can emulate a policy using A plus one labeled F. Ignore high bits on A steps. On the F step the measured parity selects the component to request, translating the actual response to its canonical label. The same reasoning lets a final bit emulate an F-last policy. In 924 depth-three cases flexible disclosure strictly improved on mixed timing 626 times and tied 298. Final disclosure strictly improved on F-last 656 times and tied 268. Even with no bit supplied, anonymous F observations beat the best mixed schedule 509 times, tied 286 and lost 129. Anonymous F retains relative high-bit observations throughout.

The largest flexible versus mixed score gap with unbounded width and population is 4^h−2^(h+1) for h≥1. Replace h−1 full readings of a fully labeled optimal tree by parity readings, retaining the better child per parity at each replacement. This keeps at least 1/2^(h−1) of the fully labeled value, which upper-bounds flexible disclosure and is at most 4^h. The capacity construction with 4^h rows attains the gap. One disclosure gives all labels, while one F with h−1 A readings achieves its 2^(h+1) ceiling at the independent target positions.

## Recovery paid for in full

On the first 512 source groups, streamstudy.py retained only the source words and budgets for the new worker, yielding 1,024 jobs. It checks the timing objective and the orientation objective on the same source. A record here is a strict increase of an integer statistic across jobs. The five statistics are flexible disclosure's excess over the better fixed alternative, the gain over axis from using anonymous partitions, feedback timing gain, a disjoint no-label versus full-label first-action indicator, and residual loss relative to all labels.

910 jobs had at least one positive statistic. The worker generated 14 notices, 2,810 bytes, in 8.02 seconds including dispatch and anonymous scan. The packed scan read 24,000 bytes against a 199,727-byte canonical JSON input. The full score ledger was 338,726 bytes. The baseline read each notice in its own cold process and recovered all 14 cases in 11.89 seconds, rereading **366,641 bytes** locally. These costs matter even when an investigator sees only a few lines.

**A better default for isolated events.** Carry an assignment rank, index, five-bit change mask stored in one byte, and digest over that message and the entire deterministic result. That lets the receiver recreate the source from the notice alone and recompute the evidence, including the full set of optimal first choices. The digest checks agreement in trusted storage. In the same 14 separate cold launches, all 14 sources, results and flags matched in 1.38 seconds, using **988 bytes total** in notices of 51–88 bytes. All 14 altered digests were refused locally. The original immediate-lookup recovery and compact recovery ran without retries. The verbose JSON replies cost 10,949 bytes if forwarded. Keep them local unless requested.

A postprocessing version spent 207,168 extra local read bytes to produce these notices. The integrated version reuses the input already held by the dispatcher. It took 7.83 seconds end-to-end, of which 0.66 s to prepare the archive, 7.12 s for the anonymous worker, and 0.002 s plus 7,441 local read bytes to convert the selected records. The two sets of notices were byte-identical. Timings are individual wall observations on shared hardware. The local dependency files and interpreter reads are excluded from payload byte counts. Use

    python3 -B coldlab.py build jobs.json compressed --compact
    python3 -B slip.py compressed/slips/2.bin

The receiver needs the same deterministic software and that file, no original ledger or live service. A changed job definition may require the original batch again. Reproducing a measured SLC return still requires its archived receipt.

## Retained comparison with the Run 112 paired investigation

The source is GEN7/Run_112/duck_run_20261227T143711Z/peers/ONE, lab/test_pair.sh and lab/examples plus AXIS and FULL results, planner and four reader decisions in each. Run `python3 -B matched.py`. The candidate subprocess reads only the examples. The comparison process opens historical decisions after candidate exit. The two known instrument phrases are explicitly recognized in code after reading the historical material. This is a replay of understood instructions, with no held-out language claim. Use a typed mode in deployment. The phrase matcher can misread negations.

The recorded investigation used 10 local Qwen calls, 587 prompt tokens and 10 generation tokens over 58.146 seconds total for both experiments with archived entropy data. It selected axis twice. All four axis transcripts, probes and sets matched. The second instruction requested full phase. Preserving the full prefix table allows the axis reading by reducing modulo two and keeps the opposite directions for the later question. The replay chose prefix 3 then 1 or 2 for full phase and reduced all four candidate pairs to the correct singleton. It ran 24 SAMcalc work evaluations, no live native calls, no model, and took 0.065 s in one run including process launch. The table payload is 48 bits given the ordered source and dimensions, stored as Python objects here. Exact integer products rank terminal entropies. This comparison measures local work and resolution. Historical commercial tokens cannot be allocated to this sequence.

## A quiet assignment changes twice

Run `python3 -B memory.py freeze assignment.json memory_example`, then `python3 -B memory.py resume memory_example --budget 2`. A fresh directory name is required for each freeze. Optionally pass the printed digest via `--anchor` on resume. Use one writer per directory. For independent replay without SAMcalc, substitute demo.rows.json. Both inputs are from TWO. The answer packet demo.json was used for comparison only.

In separate CLI processes (sequence.jsonl), with eight equiprobable candidates and one guess per leaf, prefix 5 alone maximizes entropy and resolves four guesses at depth one. At depth two its seven lose to eight each for 1,2,3. At three all five reach eight. A source-only deduplicator could suppress both changes. The original 97-byte canonical assignment is smaller than the 291-byte root, 585-byte canonical rows or 824-byte second-order cache. The cache saves SAMcalc calls on repeated cold resumes but costs extra local reads here. Keep the source local and transmit the decision and retrieval handle when peer storage is shared.

For fixed total N, minimizing ∏ nᵢ^nᵢ maximizes single-reading entropy because H=log N−Σ nᵢ log nᵢ/N. At depth h, every path is a conjunction of at most h outcomes. Its existence follows from the support of that joint projection. After each answer maximize remaining leaf count independently and sum across answers. This counts exactly the correct guesses possible under a uniform prior. Counts beyond first order can therefore be reduced to support when the objective stays fixed. Software presently keeps all counts through depth three.

## One less order of memory, if duplicates are removed at the right time

For binary sensors, project each source word onto its **entire** measurement vector and merge equal vectors before forming any margins. With uniform words and one guess per leaf, the score is unchanged. Each occupied leaf can contribute precisely one correct word. With one reading left and n distinct vectors still compatible, the optimum is min(2,n). Any two different survivors differ in an unqueried coordinate. Consequently all labeled margins through order h−1 of the distinct vectors suffice for the depth-h first-action score vector (h≥2). Recursively sum the two branch scores and maximize over each next coordinate until the last reading. Recovering the actual final distinguishing coordinate can require further information. For the original entropy objective keep the raw multiplicities.

The independent bitset census (census.py) checks all 65,535 nonempty subsets of four binary columns. At depth two there are 5,816 classes under equal mass and first moments. At depth three there are 61,418 under equal mass and first and second moments. Within every class every first-action score agrees. Products of indicators determine full labeled cells by expanding factors 1−x.

**Order matters.** In bounded.jsonl line 2, nine distinct ternary words per population produce eight distinct A signatures. Their *raw* labeled pair counts are identical. Their optimal depth-three first actions are disjoint. With the initial constant 1 removed, use the four even or four odd binary triples followed by 0, then add the same five rows 0000,0011,0101,1011,1110. Any pair misses at least one parity variable. Each source duplicates one signature, different between the two. The scores including the constant are (4,8,8,7,7) and (4,7,7,8,7). Even the complete family of two-probe transcript laws cannot select a universally optimal first action at depth three. Given just this public pair as possibilities, one bit is necessary and sufficient. Ask whether raw prefixes 2,3,4 jointly equal 000 twice. Without the bit even an optimal randomized first choice loses at least half a guess in the worse population, attained by mixing prefixes 2 and 4 equally with optimal continuation after disclosure.

Run `python3 -B recover.py` for twelve cold CLI calls in temporary peer storage. Both stores answered the old question with source removed. Both raised errors on the changed question with missing or altered source. Restoration recovered the score vectors. These are local controls. Hashes detect accidental changes under trusted storage. The unanchored cache digest is recomputable. The initial broad search trade.py was interrupted as width increased. Restricting to d+1 variable columns and allowing five shared rows found the depth-three example. At depth two that restricted family gave no reversal.

## An invisible quarter of the answer at every depth

For every h≥2 the preceding h−1 bound is sharp for the **value**, even with distinct signatures. Let x range over all h−2 address bits and t over 0,1,2,3 independently and uniformly. In population s∈{0,1} the binary readings are x, the three indicators of t=1,2,3, and

    y = parity(x) XOR [t=1] XOR (s AND [t=0]).

Every h−2 reading marginal is identical. A subset containing y omits at least one address bit, so y remains fair even conditional on t and the included address bits. Thus all adaptive transcript probabilities to that depth coincide. At h=2 the shared zeroth margin is simply the population size.

For s=1, read x then y, leaving one pair of labels separated by a single indicator. The value is 2^h. For s=0 the value is exactly 3·2^(h−2). An indicator first isolates one quarter of the population, and the other branch holds at most 2^(h−1) leaves. All h−1 columns in (x,y) are interchangeable since their XOR equals [t=1] and all compatible rows occur. Reading one of them for h>2 gives two copies of the preceding problem up to complementing a column. At h=2 all nonconstant columns are singleton tests, giving three leaves. This gives the matching upper bound by induction, attained by reading x and any two different indicators. A compressed forecast can therefore miss a quarter of all correct guesses at any horizon. With this family public a single bit distinguishing the populations restores the value. The **first** action need not differ in this example.

Each binary sequence of readings can be an A trajectory. Starting at phase parity zero, write + on each change and 0 otherwise. The work coefficients are odd by their recurrence, so the measured parity toggles exactly there. The construction uses h+2 columns. Independent finite dynamic programming appears in gap.log for h=2 through 10. An earlier construction in hierarchy.py forced the address order using private sensors grouped by parity. It separated by one leaf and checked all h−2 projections and SAMcalc realizations through h=7. The first try, common isolated rows beside a parity cube, showed no separation for the tested parameters (sharp.log).

### Arbitrary local switches and the exact ambiguity

Allow s to vary independently by address. Put M=2^(h−2), B the number of zero switches. The optimum is **4M−B**. Each change from zero to one relocates just one row and can add at most one occupied leaf to any fixed tree. Apply this to the maximizing tree in the new population and use the all-zero bound. A common policy attains it. Read x then y. If y differs from address parity read the first indicator. Otherwise read the second. The two switches yield four singleton leaves or two singleton leaves and one double. The policy also maximizes transcript entropy. For any leaf of size n≥1, n log₂ n ≥ 2(n−1) by convexity on the integers. Summing gives H≤h−B/(2M) bits with equality on this policy.

**When must the archive be reopened?** For h≥3, let z(x)=parity(x) XOR s(x) be the y value for label zero. The order h−2 raw tables for y together with all but one address bit give z(u)+z(v) along each cube edge after subtracting the known contributions of the three other labels. A 0 or 2 pins both endpoints and propagation by subtraction recovers everything. If every sum is 1 the connected cube forces a choice of two alternating colorings. These are precisely the two constant switch maps. At h=2 there is just one switch. Thus exactly one pair among all 2^M switch maps remains indistinguishable, and it has the largest value difference. One bit is necessary and sufficient in that pair. Even an arbitrarily rare ambiguity under uniform maps can carry the entire possible loss. For this family a common policy still works without identifying the map. Recover the bit when predicting its performance.

At h=5, SAMcalc produced the prefix readings of 32 words per extreme. Live GEN5_ENTROPY keys THREE_H5_0 and THREE_H5_1 returned certified enclosures rounding to 3.11916231252 and 3.46573590280 nats respectively. Sixteen singletons plus eight doubles versus 32 singletons account for the half-bit difference. Adapter elapsed times were 1.237 and 1.236 s including waiting. Run `python3 -B route.py` to compare the derived histograms against stored tasks and read returns offline. Live keys are single-use. Native operations measured entropy. The optimization and ambiguity arguments above are analytical.

## What is the exact cost of changing the instrument?

Suppose both peers know the ordered A table, row identities external to it, with distinct ternary words. This fixes each support mask by toggling parity from an initial zero. For each distinct mask u of weight |u| let mᵤ be its multiplicity. The number of possible ordered word lists is

    D = ∏ᵤ (2^|u|) falling-factorial mᵤ.

Full labels encode those lists bijectively. Indeed the work coefficients C₀=C₁=1 and Cₖ=2Cₖ₋₁−9Cₖ₋₂ give Cₖ≡1 mod 4 by induction. Thus ΔFⱼ=(−1)^j tⱼ mod 4 for trit tⱼ starting at j=0. Each parity change permits both high bits freely. At a zero trit the previous high bit is copied.

**The number of possible full partitions is exactly D/2^C.** Make one node per occupied (position, parity) stratum plus the initial zero. Connect consecutive strata when any row traverses them with a zero trit. C counts connected components without the initial node. At a position, the partition tells whether two high bits in a stratum agree. Hence two realizations giving the same partition differ by one common flip per stratum. Copy transitions force equal flips along edges, and the initial bit is anchored. Conversely each free component flip preserves validity and every partition, including distinctness of complete word trajectories. Every free component is occupied, so exactly 2^C different labelings result. This gives an exact fixed-width lower bound ceil(log₂(D/2^C)) for delivering every partition with row order and A shared. A particular decision may require fewer bits.

The encoder makes the first high bit seen per free component zero. Process rows in order. At a new support, each newly encountered component fixes one formerly free high bit. A repeated support traverses only encountered components, and each prior realization of that support excludes one choice. The mixed-radix product is D/2^C. The receiver enumerates each row’s allowable choices in the same order, then optionally restores C flips to recover every physical label and word. Stage two answers partition questions only. A real measured phase may require stage three.

### Independent cold recovery

Run `python3 -B upgrade_check.py independent/lab/dispatch.json fresh_archive` then `python3 -B upgrader.py receive 2 fresh_archive` (0 for axis, 1 for canonical full partitions). Inputs are distinct words of length 2–8, 2–32 per assignment, budget 1–3, modes A/F. The byte format uses a 16-bit assignment count, 11 header bits each for dimensions, budget and mode, packed axis bits, one rounded-up rank width per assignment, then component flips. The three files have separate end padding. Each cold call reads a 96-byte digest manifest in a trusted folder. The manifest detects accidental corruption, with no external signature. Software, filenames and local filesystem overhead are outside the byte counts.

FOUR's 36 assignments occupy 3,492 JSON bytes. Cold reads cost 293, 394 and 413 bytes respectively **including** the manifest. All axes, all partitions and all original assignments matched independently. Sending took 0.076 s including startup and each separate receive at most 0.031 s. This replaces the assignment payload for these queries. It does not contain the full investigation record. Independent replay of FOUR’s pack.msg retrieved 6,937 evidence bytes as reported.

FOUR’s two rescue controls share every axis outcome. Full partitions score (3,3,3) versus (4,4,2) at depth two. For this axis table D=1680, C=3, partition alphabet 210. In local damage tests, bit flips, truncations and missing files stopped precisely the queries depending on the affected stage. All 27 outcomes are in controls.jsonl.
### A cheaper route when every original word is needed

The staged archive is useful for partial and repeated questions. If the consumer needs the full source once, I recommend directly ranking the ordered sample without replacement from the 3^m possible words. Run `python3 -B compare.py independent/lab/dispatch.json new_comparison`. With the same 11 header bits per assignment, a single 32-byte checksum and no external model, that file was 316 bytes. Compressed canonical JSON with zlib level 9 used 619, canonical JSON 3113, both including a checksum. All receivers recovered the intended information. Cold direct-rank decoding took about 27 ms for words, 74 ms for readings with SAMcalc, against 23–28 ms for the three staged reads. These are single launches with distinct process overhead, not timing guarantees. Staged sending also paid for SAMcalc once. An exhaustive two-trit check over all 18,720 ordered distinct lists of sizes 2–5 recovered every list with contiguous partition ranks and complete flip orbits (orbit.jsonl).

### When an observation arrives after the labels have gone

Suppose the canonical partitions, axis table and an externally supplied feasible transcript of full measurements are shared. Which row IDs survive? Each observed phase fixes its stratum by parity. A row inconsistent with that parity drops out. Otherwise the observed high bit XOR the canonical high bit prescribes one flip for its component. Drop contradictory rows, including violations of the anchored initial zero. All surviving rows prescribe flips on exactly the same components. Group them by this prescription.

If b groups remain, the exact fixed-width cost to recover the compatible set is **ceil(log₂ b)** bits. Exactly one group is true. Each can occur by extending its prescribed flips arbitrarily, then selecting a member as the measured word. This argument assumes a truthful transcript with no extra information from the choice of probes. Delivery of the transcript, row order, lengths, provenance and messages is separate.

An online reader required to return survivors immediately can request one bit only when the latest observation splits its current possibilities into two feasible groups. A known component or a one-sided outcome requires none. In a full-support example the high-bit vectors are zero and each of the m unit vectors. All m components are free. On the central word read in order this immediate rule uses m bits while the deferred fixed-width answer takes ceil(log₂(m+1)). On the first unit vector the immediate rule uses just one bit. This compares immediate and deferred communication on specific instances. Expected-length coding is a separate question.

Run `python3 -B transcript.py`. For each of the 36 sources, using every ordered sequence of distinct F probes of the specified budget and every hidden row, 8,960 paths needed 13,478 immediate bits versus 12,852 deferred bits or 35,500 bits if always sending all component labels once per path. The same labels could be reused for many paths on a common source. In 12 paths one immediate bit sufficed where fixed-width deferral took three. In 57 paths two immediate bits became unnecessary after later readings. All returned sets matched direct filtering.

## A cold investigator who can request one label bit

Suppose the A table and every row-indexed full partition are shared. Draw a hidden row uniformly and assign independent fair bits to the C free components, all unknown to the reader. Maximize the probability of identifying the row using h distinct physical full-phase measurements. Scores below are probability times row count. A requested bit gives the orientation of one named component.

On the first visit to a free component, its high bit is a fair mask. The parity remains observable. A second visit reveals the XOR of the two high bits and hence a relative label. Anchored or disclosed components reveal the full reading. These rules are exact because all compatible rows in any transcript constrain the same set of component flips, so have equal posterior weight. The first unseen high bit can randomize choices but is independent of the row. One can optimize conditional on either value with the same result. A component request can be postponed until that component is encountered, because until then its bit is independent and only relabels later responses. In orientation.py the state consists of compatible rows and measured columns. The free relative labels are reconstructed from previous measurements. Once the one bit is used, split on the corresponding earlier column. Its high bit is then determined on each surviving branch. At the end a single bit can split any two distinct prescriptions, yielding min(2,b) guesses with b as above.

### Exact capacity

With no labels supplied the maximum score over populations is

    Z(h) = (4^h + 2^h)/2.

Until the first odd answer, no odd component can have been encountered or anchored. There can be at most two informative even children and one odd child. Thus Z(0)=1 and Z(h)≤2Z(h−1)+4^(h−1). To attain it, realize the 4^h complete symbol vectors as target phases, inserting one legal intermediate step before each target. For transitions of distance two use a neighbor. Otherwise stay then move. Let the all-zero row stay zero throughout, and let the all-one row reach one on the first intermediate step and stay there. All even strata connect to zero, all odd strata connect together. Reading the targets identifies each vector up to simultaneous conjugation, which fixes 2^h vectors. The number of orbits is Z(h). One component bit restores all 4^h, and A alone gives 2^h. This is a capacity over source sizes and prefix lengths. SAMcalc checked the realizations for h=1 through 5 and the reduced optimization through h=3. The initial h=3 check encountered the archive format’s 32-row cap. The general stratum routine now accepts larger tables, with the storage cap enforced separately at encoding.

### The smallest strict benefit from choosing which bit and when

In row order take the six words

    ++0  ++-  +00  -++  +-0  +++

The physical table for one orientation is 100,103,111,323,122,101. With two readings the scores are 3 using axis, 3 with no labels, 5 asking one component before readings, 5 asking one after both, 6 with adaptive disclosure, and 6 with all labels. Read prefix 3. If even, request its orientation and resolve rows 1 and 5. If odd, request the odd orientation. Canonical value 3 leaves rows 2 and 4, distinguished by prefix 1. Value 1 leaves 3 and 6, distinguished by parity at prefix 2. The orientation used to name the branches here is the displayed table.

For strict advantage over end-only disclosure a first branch must contain at least four rows. With at most three, an immediate split has at most one nonsingleton child. Use that child's next probe for the entire branch and postpone the bit. A bit that has yet to be encountered can already be postponed. For strict advantage over a preselected component, at least two rows must be outside that four-row branch. Otherwise committing to the component that enables its immediate split costs nothing on all remaining rows. Two positions cannot suffice because both readings can then be taken before requesting a bit. Hence six words and width three are jointly minimal. The complete three-trit census found 916 strict advantages among 296,010 six-word sets and zero at sizes 2 through 5. The displayed scores were checked a second way in hidden.py, explicitly enumerating every pair (row, orientation) and every allowed choice of query, with no reduction by relative phases.

### Transfer to the ongoing shared laboratory

On the first 320 live source populations the flexible bit beats **both** fixed-component and end-only choices in 16 cases at depth two and 6 at depth three. Unknown labels compared with all labels changed the optimal first reading to a disjoint set in 30 and 34 cases respectively. Relative or anchored information improved on axis readings in 290 and 273 cases. The frozen source prefix was read from the live local ledger after acquisition. The reduced solver took 3.62 seconds for both depths together including the source checks. Its extreme scores were checked against the earlier worker. The local code ran without a model. The stored explicit-state audit in hidden.jsonl covers a snapshot of record-breaking cases, with a separate check of all five reductions in reductions.checked.

### Three guesses are the sharp disclosure advantage

With two probes, flexible one-bit disclosure beats the better of preselection and end-only disclosure by at most three guesses. To see this, condition on the first probe. Each stratum either has known high label or presents one free bit. Until the second reading the only useful disclosure is the orientation of that first free component. If just one first branch needs immediate disclosure, postpone it and copy the second probe chosen for the larger high-bit child. Its score is preserved. The smaller child keeps at least one of at most four guesses, because after disclosure the two high-bit children separate. If two first branches need immediate disclosure, both parity strata must be free. Preselect the odd orientation. The even branch can score at most six under immediate disclosure. For each of the two high-bit children, the next probe can have at most two even outcomes and one informative odd outcome, since all odd components are unanchored. Without relying on any bit, that branch can keep the better child's policy and at least half the score. This costs at most three.

More generally, preselecting the component used on one first branch preserves it, and dropping disclosure on the remainder loses at most half the remainder's score. For each dropped bit a reader can always guess the bit randomly and follow the successful strategy when the guess was correct. Equivalently retain a deterministic choice with at least that expectation. Thus if two branches need immediate disclosure, each must score at least six for advantage three. If only one does, losing three to end-only requires both children there to score four, while the remainder must carry at least six for the preselection loss. Twelve words are therefore necessary.

The local search discover.py used the first live witnesses as starting points and a deterministic random seed. It stopped at the analytic upper bound after 8,283 scored proposals in 31.37 s. Fourteen words gave 14 versus 11 and 11. Removing one or two from that source alone never retained gap three. A separate explicit construction direct.py attained 16 versus 12 and 13. The private tests in minimum.py attained 12 versus 9 and 9 at width 18. A restricted overlap search through width nine fell short. Mutating legal paths instead, seek12.py stopped in 6.32 s after 2,124 scored proposals when twelve six-trit words reached 12 versus 9 and 9. Each new best in that search was checked using physical SAMcalc paths and explicit orientation enumeration. 

**Five trits are necessary.** At gain three, the first probe cannot be prefix 1. Only one free stratum is possible there. Preselecting its orientation covers the urgent branch, and outside it lies at most one even branch with one remaining reading, hence at most four guesses, losing at most two when disclosure is dropped. Thus the first index j is at least 2.

If the free even branch needs immediate disclosure, preselecting the odd orientation shows that this even branch must score at least six whenever the odd branch is also urgent. Both even children must therefore score three each. To distinguish three after disclosing even orientation requires two even symbols and one odd, since no odd component is known. Prefix 1 cannot give two even symbols. Neither can either neighbor of j on this branch because an unchanged parity means zero trit, hence unchanged phase. If the two children can use the same second probe, end-only disclosure reproduces both scores by asking for their first component at the end. Otherwise two distinct prefixes at least 2 and at distance at least 2 from j are required.

If end-only disclosure loses three on a single urgent branch, both its children must score four with different probes. Such probes must also have index at least 2 and distance at least 2 from j because each must yield all four symbols. A lone urgent even branch cannot do this. These cases cover losing three in total. Either an urgent even branch requires different probes or a single other branch accounts for all three. Two allowable indices besides j require width at least five.

The local search seek5.py reached 12 versus 9 and 9 after 10,636 scored proposals in 13.72 seconds. The twelve five-trit words are

    ++++0  +++00  ++0-+  +00++  +0-00  +0-0-
    +-++-  +--00  +-+-+  -0--+  -0+--  -0+00

The only optimal adaptive first reading is prefix 2. This meets both lower bounds simultaneously. The explicit hidden-state solver independently returned 6,9,9,12 for no disclosure, preselected, end-only and flexible.


For comparison, the exhaustive width-three survey orientation.py used all 1,285,596 distinct-word subsets of sizes 2–7 at depth two. It found 11,296 strict flexible gains over both alternatives, all one guess, and 61,128 disjoint zero-label versus full-label optimal first actions. It used 374.0 CPU seconds and 374.2 elapsed, summarized in 15 strict record notices. This was a local search with no model calls. A count of notices misses the population of related cases.

### A persistent loss at every longer deadline

Take the width-five witness and prepend k independent uniform binary address readings followed by a reset to phase zero. The prefixes before reset take the indicated phases 0 and 1 by legal steps. Every base word starts nonzero, so no copied orientation crosses the reset. New flips in the address region are independent of the base and reveal nothing beyond address bits. At budget h=k+2 a flexible request resolves all 12·2^k rows.

Multiplying the fixed scores by 2^k misses an opportunity. A fixed strategy can sacrifice address information on a difficult branch to buy extra base readings. With d base probes, the fraction of compatible addresses correctly guessed is at most 2^(−max(0,d−2)). This also holds with adaptive order because on every leaf, unused address coordinates remain uniform. Conditional on any fixed address and address orientation, delete the address probes from a policy. Their responses can be simulated. Weight the base success indicator on each leaf by the displayed fraction. Averaging gives the same joint success probability, because the leaf's unread address bits were unconstrained. Thus an upper bound is the maximum discounted base score, allowing all base columns. Conversely a discounted tree of depth at most h can run first and spend the remaining budget on distinct address bits.

extend.py enumerates physical worlds. At a stop its value is the maximum row multiplicity among the surviving worlds times the discount. For a reading sum over its observed children. For preselection allow the disclosure at the root, for end-only allow it only at a stop. Divide by the number of orientations. Exact scores for the five-trit base are 7 without disclosure, 19/2 preselected, 9 end-only. At k=1 the expanded SAMcalc problem attains 14,19,18 versus 24 flexible (product.jsonl). Copying that policy with any additional address readings meets the upper bounds for every k≥1. Thus the flexible advantage is **5/24 of all rows at every depth h≥3** in this family. Direct checks through h=5 give 24 vs 19, 48 vs 38 and 96 vs 76. These are values for this construction.
### Why the half guess keeps appearing

A 260-second deterministic-seed search visited 25,777 distinct nearby tables while varying the five-trit construction. Across all its retained full-gap candidates the discounted preselected score stayed at 19/2. This has a structural explanation.

Consider **any** twelve-row depth-two witness of advantage three over the better fixed alternative. The preceding size argument forces two urgent parity branches, each scoring six. Their combined end-only score for this root is at most nine. Each permits at least four at the end. Copy the test for the larger high-bit child and separate the other child by final disclosure. Hence one parity branch permits exactly four. It must split 3+3 because a larger child would permit at least five.

Preselect the *other* parity’s component, securing six there. In the four-score branch, take the test separating the first triple. It leaves the second triple together even after the first orientation is supplied, since otherwise the end score would exceed four. Without that orientation the first triple still gives three distinguishable responses **within the triple**. Its first high label is constant there, so the same relative comparisons work. The second triple gives a single response. If disjoint the score already reaches four. If it merges with one of the three responses, two singleton responses finish normally. On the merged cell spend one extra base probe, the test distinguishing the second triple, sacrificing one address bit there. The three second-triple rows yield three discounted contributions of 1/2. The two tests are distinct since the first did not separate the second triple.

Consequently for k≥1 independent binary addresses and the resetting construction above, every such witness permits a preselected score of at least (6+2+3/2)·2^k. The width-five example is sharp for this entire padding construction. The surviving timing advantage of 5/24 is the largest possible in that class.

## The observation survives excluding a candidate

The question “which rows are still possible?” is different from “which rows originally established our calibration?” I tested both readings of removal. In **conditioning** retain the old component graph and orientation prior, restrict to the surviving rows and renormalize uniformly. In **rebuilding** recompute the graph after removal and draw its component flips independently. This latter mode represents lost calibration information. It applies to the smaller standalone archive. The automatic reductions in the subscription use rebuilding.

For fixed calibration, deleting one row subtracts between zero and one from any optimal score reported here. Every fixed policy loses at most the contribution of the deleted row, and a policy on the smaller support is available on the larger. For rebuilding, additional independent flips can only reduce the scores. A better-calibrated observer can simulate that experiment by applying known random flips to its received measurements and translating each component request, with no additional information required from the source.

Across the first 320 word sets, deleting each candidate in turn gave 5,734 comparisons per budget in 75.2 seconds together. At depth three the no-label optimum fell by as many as **nine** relative to retained calibration. That cannot be explained by removing the candidate alone. For a previously absent strict adaptive bit benefit, the counts were

| Depth | Under conditioning | Under rebuilding | Conditioning only | Rebuilding only |
|---|---:|---:|---:|---:|
| 2 | 48 | 77 | 3 | 32 |
| 3 | 25 | 43 | 1 | 19 |

The table counts deletion instances. In particular, deleting a row can create a new benefit solely because rebuilding discarded a calibration link.

### Sharp loss from forgetting one row

If fully labeled score is F, b component disclosures with 0≤b≤h guarantee at least F/2^(h−b). Follow the fully labeled policy. As a measurement arrives its parity determines the relevant stratum. Request its flip when needed until the budget is spent. Guess any remaining new flips fairly and retain guesses on repeated visits. Correct emulation has probability at least 2^(b−h) on every originally successful case. A deterministic choice attains at least the average.

For equality take all 2^h phase vectors formed by interleaving 1 with independent values 0 or 2. Their steps are legal and every trit is nonzero. Add one all-zero calibration word. It links every even stratum to the initial zero. After excluding it with calibration retained, the h even positions identify every row. Rebuilding on the very same survivors leaves no links. Every varying position has its own unknown fair flip. Its raw observation is independent of the row. With b disclosures one can distinguish exactly 2^b possibilities. The ratio bound is attained, with a drop from 2^h to one without disclosure. erase.py checks both graphs and the 0- and 1-bit scores through h=5 with SAMcalc.

### The exact patch

Share the original ordered axis rows, surviving indices and the smaller archive’s canonical full partitions. Count C₀ free components of the original graph **touching survivors** and C₁ of the rebuilt graph. Exactly C₁−C₀ relative high bits suffice and are necessary in the worst case to restore the old calibration of the surviving table, up to the original flips. Each new component lies inside one old component. Give an old free component the gauge of its first surviving subcomponent and transmit one relative bit for each remaining subcomponent. For an anchored old component pin the original zero and transmit every new free orientation inside it. This is implemented by align.py. In practice keep the original graph when filtering an already calibrated experiment. Regenerate the graph only for a new population that must calibrate itself.

For necessity each old orientation class has 2^C₀ labeled realizations on the surviving rows. A rebuilt class has 2^C₁. All the latter remain possible with the original axis data. Within each support there were enough distinct sign assignments for the original rows, so missing rows can be assigned unused realizations. Thus each rebuilt class comprises exactly 2^(C₁−C₀) old classes. This is the cost for all calibrated row relations. A specific query can be cheaper.

Of 5,734 removals, 5,267 needed no bits, 400 needed one, 55 needed two, 10 needed three, and 2 needed four. The aggregate patch payload was **548 bits** with the shared information above. The corrected decoder recovered every original class and round-tripped all 6,399 possible patches across the deletions. Its first draft interchanged a node and a phase in a zip loop and stopped on a type error.

## Live discovery when a fourth question was added

The local process launched with `python3 -B timing.py ../ONE/paced/archive.jsonl watch 2080`. It follows complete four-record groups in ONE's live experiment, reading assignments and checking the two extreme scores against existing results. It computes fresh SAMcalc full prefixes once per source and then asks a different question. With at most one full-phase (F) reading and otherwise axis (A), can the experiment choose **when** to use F from what has already been seen? All strategies can choose positions adaptively, without repeating a prefix along a path. A fixed slot refers only to timing. Scores count correct guesses under uniform words. A singleton may stop early.

The worker writes retrieval locations for strict records of five gains per horizon. Its first positive timing notice came at 16:34:29 UTC, epoch 35 sample 3, the 144th word set. All three fixed slots give 11 correct guesses on 15 words. The adaptive policy gives 12, versus A-only 8 and F-only 15. Start at A prefix 3. The even branch reads A prefix 2 then F at 1 or 4 for seven guesses. The odd branch reads F prefix 2 then A at 1 or 4 for five. No new model call was needed. A short retrieval command is `python3 -B wake.py watch 12`. Add the original archive path to check both evidence links. The record at byte 109364 is 328 bytes. Its four original records occupy 6628 bytes. The retained first_wake.json includes answer subtrees with row bit masks. FOUR independently reported all four initial gates flagged this source but no running single-lane or cross-lane record retained the change.

### Exact worst-case cost of choosing the time too soon

Let h be the reading limit. A timing-adaptive tree can have at most N=2^(h+1) leaves. Any fixed slot obtains at least half its value. Follow the original A decisions even when F is supplied instead. When F is needed but only A is available, retain the larger of the two F children per parity, with its continuation. This loses at most half the leaves underneath each affected node. There is at most one such node on a path.

At depth two, choosing F first versus last can differ by at most three guesses in either direction. For an F root with r occupied answers followed by binary probes, reverse one splitting branch's two probes. That preserves both leaves on the chosen branch and at least one per other answer, losing at most r−1≤3. If no branch splits, keep all r. For an A root followed by F, reverse the probe order on one branch and keep at least one leaf on the other. This again loses at most three. The same reversals followed by k more binary steps cost at most 3·2^k leaves. Retain the largest continuation on a collapsed branch. If a reversed probe is needed again, use its stored result.

At depth three, a timing advantage requires an A root. Each of its two branches can favor a different slot, and reversing just one costs at most three. At depth four, if either A child wants F immediately, choose that slot and lose at most half the other child's 16 leaves. Otherwise the last two slots are contested by at most four subtrees, so a majority choice loses at most six. At depth five the same immediate-child case loses at most 16. Otherwise consider the four possible nodes at slot 3. If at least two use F now choose slot 3 and lose at most 16. If none do, the final two slots lose at most 12 by majority. If exactly one does, six later subtrees remain. A strict majority among six loses at most 6 there plus at most 8 at the early node. A tie favors slot 4, losing at most 9 there plus 6 by the adjacent reversal. Missing branches can be padded with empty subtrees. These are absolute upper bounds of **3, 8, 16** at h=3,4,5.

The matching examples are full decision trees. Give each internal node its own column returning the chosen child index on its descendants, zero elsewhere. The first test selects a side. On the left put F at step 2, on the right at step h, every other test binary. Forced-slot values in increasing order are (10,13,13), (20,24,21,24), (40,48,36,38,48) against adaptive 16,32,64. See schedules.py and schedules.jsonl. The recursion even permits skipped and repeated columns, so gives upper bounds for the distinct-prefix version. In twins.jsonl at depth two the component examples attain both 8:5 and 5:8.

To realize any such table as SAM work phases, for each desired symbol v concatenate phases c,v,c,0 where c=3 if v=3 and 1 otherwise. Starting at zero every step is 0 or ±1 mod 4 and determines a trit after alternating its sign. Intermediate A readings are constant, intermediate F readings are coarsenings of the corresponding F column. Therefore the unrestricted column recursion bounds all physical schedules and target prefixes realize the full adaptive trees. twins.py checks the first constructions with SAMcalc.

### The long-horizon loss tends to half the capacity

Write Gₕ for the largest possible timing gain divided by N=2^(h+1). For any adaptive policy, choose one fixed slot uniformly among h. Each original leaf lives under at most one F node. The choice matches that node with probability 1/h and the parity replacement retains at least half the leaves in expectation otherwise. Hence Gₕ≤(1−1/h)/2.

For a lower bound, use the full node-specific construction above. Put k=ceil(log₂ h) and use the first k binary decisions to select one of 2^k groups. Assign these groups as evenly as possible among slots k+1 through h. Throughout each group put F at its assigned depth and binary probes elsewhere. Write wₜ for the fraction of groups assigned to t and W for their maximum. There are wₜ·2^(t−1) special four-child nodes at depth t. All N rows are adaptively identifiable.

Now fix slot r. At each of at most 2^(r−1) incoming transcripts, the binary baseline is 2·2^(h−r) leaves. Only a four-child column with at least three answers can improve that baseline. Each special node can improve **at most one incoming transcript**. Indeed its own earlier parity reading leaves at most two symbols. An earlier nonzero outcome strictly inside its subtree pins a child. Ancestors are constant on the subtree, and unrelated columns are zero there. Thus any transcript meeting three child classes must follow the unique path dictated by ancestor outcomes and zero responses elsewhere. The zero answer may also come from outside the node. Even if only two *nonzero* children are met inside, the same argument applies. In particular an earlier parity restricting the target to odd values cannot bring in outside rows since they have parity zero.

For a depth-t special column the three nonzero answers each cover at most 2^(h−t) rows. The zero answer carries at most 2^(h−r) leaves. Excess per node is consequently at most 2·2^(h−r) for t≤r, at most 2^(h−r−1) for t=r+1, and zero for larger t. Summing and dividing by N bounds fixed timing by

    1/2 + (1/2) Σ_{t≤r} wₜ 2^(t−r) + w_{r+1}/8 ≤ 1/2 + 9W/8.

Here W=ceil(2^k/(h−k))/2^k=O(1/h). Hence **Gₕ=1/2−Θ(1/h)**. The construction uses growing prefix lengths. It establishes a worst-case result for finite SAM experiments with unrestricted width. The live assignments have length 4–8.

## Commercial accounting and the operating decision

For the four prior run files, collector.py (copied from ONE) applies usage_note and checks that the sum of latest peer figures matches each cumulative total. Cached tokens are included in input. Values cover entire reported sessions.

| Run | Window s | Commands | Input | Cached | Uncached | Output |
|---|---:|---:|---:|---:|---:|---:|
|107|4000|897|106732526|106006111|726415|358065|
|108|10000|2202|299122721|297135887|1986834|977596|
|111|4000|685|75117999|74500293|617706|192655|
|112|4000|1033|119211629|118496913|714716|324657|

For example Run 112 THREE had 267 commands, 31,570,768 input including 31,390,427 cached, 87,707 output including 18,006 reasoning. No command-level prices or request equivalents are inferred. The user-supplied Run 112 account observations were 9% near launch, 14% around 50 minutes and 15% at completion. There is no current weekly observation in the supplied records. After closeout run `python3 -B collector.py /path/to/final/run.json`. The collector leaves weekly and commercial-request fields null. Record the account readings with UTC times at start, minute 50 and close, concurrent usage and reset time separately. Do not add cumulative turn records. Where only closing includes a cut window, after-reading totals include closing costs.

### Running without holding a commercial turn

The installed controller (reading 01_duck, count_usage and _window) resumes a commercial peer after a successful turn while time remains, resting only after two short follow-ups, then waking on unread notes. A child running inside a research turn does not change this. This run used one outer peer here, no nested paid calls, no new local inference in this folder and two live native calls. No per-command account attribution is available. The outer researcher designed the priors and objectives, derived bounds, wrote the code, inspected alerts, changed questions and wrote the report. The offline processes calculated choices, searched and reduced examples autonomously. The recorded Qwen calls were historical. Implementation and report effort here remains in the outer peer's eventual usage.

For deployment I recommend an explicit local wait state. When a researcher commits an assignment, persist a source identifier, horizon and requested event predicate. Let that commercial turn end. A separate local supervisor owns execution and monitors completed records, with no continuation calls while waiting. Dispatch a fresh bounded context or a resumed thread only when the requested event arrives or at closeout. Include the compact witness and changed statistic. Keep raw evidence local. Reopen every retained record for a changed objective, or use an exact sufficient summary for that objective. Suppress a tied record only for a request explicitly limited to record improvements. A local command is not permission for a paid fallback. This describes how to deploy the kit alongside the scheduling work, without changing the installed controller here.

At ONE’s assumed pace of four new populations every ten seconds, 50 minutes gives 1,200 populations, four hours 5,760 and five hours 7,200. Two deadlines per source give 2,400, 11,520 and 14,400 jobs. With the measured 1,024-job integrated service time and serial scaling this is roughly 18, 88 and 110 seconds of local batch work, excluding original source generation, sleeps, reads on return and startup changes. Split beyond 2,000 assignments per invocation and retain running maxima across chunks. At most 16+31+3+1+31=82 strict record increases occur over any one sustained stream with these five integer metrics, n≤32 and depths 2,3. The first bound uses the factor-of-two one-bit limit. Ignoring the bit and guessing its answer fairly retains at least half the flexible score. Therefore the improvement on fixed strategies is at most 16 on 32 rows. The stream can go quiet even as new examples emerge. A subscription for every incidence instead scales with the incidence rate. With rate p per job, J jobs and one return per hit, expected returns are pJ. A resumed context repeating C input tokens per return contributes pJC repeated input before accounting for cache status. Dispatch, recovery and reporting are additional. These projections concern workload. The account meter is needed for allowance.

The next allowance comparison is two matched 50-minute four-peer runs with the same source generator, deadlines, intervention opportunities and accounting boundary. Compare final records, reversals, distinct branches and cold continuations along with meter delta and cumulative tokens. The measured local workload can support that comparison. In particular the live listeners made no calls to an external inference service for polling, retries or summarization. The 2–3 point target remains unmeasured here.
