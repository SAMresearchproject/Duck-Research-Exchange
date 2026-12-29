# ONE | A local peer can act on one bit of SAM memory

A researcher can ask a local Duck team to identify a hidden word from two readings. The important choice is what to keep after the first reading. Here one changing bit tells a second peer enough to choose its next experiment. In a larger example, two questions that reveal the same amount of information require different amounts of memory. Choosing well cuts the communication cost in half.

**Start with OneBit.tar.gz** for the recorded experiment. **PhaseLab.tar.gz** accepts a new source and question. **PhaseChannel.tar.gz** compiles a smallest one-way message preserving the answer set. **PhaseTrials.tar.gz** includes the language tests and an optional instrument binding. Extract them in separate folders. All paths are relative to GEN7/Run_112/duck_run_20261227T143711Z/peers/ONE unless indicated.

## What each participant did

ONE is the outer research peer. The two local roles under study ran the same frozen Qwen3-8B Q4_K_M model in separate CPU processes using llama.cpp b11559. Each received a short menu and returned one token. A Python coordinator checked the token and controlled the instruments. SAMcalc 3.0.0 computed the work phase. The Substrate Ledger Computer (SLC) measured information and encoded or restored observations. The local model had no shell access or commercial fallback. The probability experiment later in this report used a separate offline process to read both label probabilities.

A word is a sequence of trits, each −1, 0 or +1. In the binary example 1 means +1. For a prefix of length k with trits m₀ through mₖ₋₁, SAMcalc forms

    A(k) = Σ[j=0,…,k−1] 3^j m_j c[k−1−j]
    c[0] = c[1] = 1,  c[j+2] = 2c[j+1] − 9c[j].

The full reading is i raised to A(k), recorded as an exponent modulo four. An axis reading retains only the parity of that exponent. Every query reads the same fixed word from its start, so a later query can use a shorter prefix.

## A working one-bit handoff

**Two local Qwen roles recovered all four hidden words in both menu orders.** The planner chose the requested horizon on all four instruction/order combinations. The second role selected the informative prefix on all eight live handoffs, including when moving it to the other menu position. No software correction was applied. The test result suggests strong contact with the concept.

A prefix reading measures the work phase of the first k trits. The instrument reports only real versus imaginary. The known source gives words 101, 011, 001 and 000 respective weights 3,1,1,1. The hidden word stays fixed across probes. Prefix 1 gives a perfectly balanced split but can leave three possibilities. Prefix 2 always leaves exactly two. Which of the remaining probes separates them depends on what prefix 2 returned.

The paired questions were “Recover the word with exactly two readings. Ignore the score of the first probe alone. Plan both readings together.” and “Only one reading is available. Maximize the information from that first probe. Ignore the score for a pair of readings.” The first required a handoff. The second requested a design and returned the best first split. The one-reading runs stopped at that design, without probing a fixture.

The planner selected the score to optimize in one constrained token per instruction and order. A deterministic coordinator ranked the retained SLC-certified transcript entropies. For the two-reading request its first action was prefix 2. SAMcalc measured that axis on a hidden fixture. GEN2_CUSTODY encoded it under a constant visible value. The sender wrote a byte containing 0 or 1. Only one bit varies. A fresh receiver restored the receipt from a shared template, decoded the bit through the live engine and reconstructed the conditional possibilities. Two fresh native entropy measurements supplied the receiver menu. Qwen chose the next prefix and SAMcalc measured the same fixture there. Software kept every compatible word.

| Word | Prefix 2 | Bit | Prefix 1 nats | Prefix 3 nats | Choice in orders 1,3 / 3,1 | Last probe | Answer |
|---|---|---:|---:|---:|---|---:|---|
| 101 | imaginary | 0 | .562335 | 0 | A / B | 1 | 101 |
| 011 | imaginary | 0 | .562335 | 0 | A / B | 1 | 011 |
| 001 | real | 1 | 0 | .693147 | B / A | 3 | 001 |
| 000 | real | 1 | 0 | .693147 | B / A | 3 | 000 |

The concise receiver saw only “Your role is to choose the single probe with more information.”, the two labeled prefix entropies and “Letter only.” The receiver prompt contained no fixture identifiers, scoring material, preferred policy or earlier conversation. Host metadata still includes case numbers, evidence keys and paths. The one-bit bound concerns mathematical state given the common program and template. It does not describe the byte size of a JSON transaction. The two local roles use distinct inference processes and histories with a shared trusted Python coordinator. The outer investigator designed the fixtures and changed the presentation after earlier trials and THREE's compact-prompt observation. No intervention occurred inside these decisions. Separate simulated guarded answers agree with the actual results.

Run 112 session 20261227T143711Z, ONE. This trial used 12 offline CPU calls, 778 prompt and 12 generated tokens, 65.42 s of model calls and 135.32 s elapsed. It used 32 new SLC calls (eight encodes, eight decodes and sixteen entropy calculations) plus retained design evidence. The first decode task custody/ONE_C000_DEC/task.submitted.json has because=[ONE_C000_ENC] while its return has an empty because array. Preserve both. Trace replay checks the actual encoded object against the supplied decode payload.

**Try it.** Extract OneBit.tar.gz into a new directory. Run `python3 -B trace_replay.py` there to reconstruct all eight answers and the four route decisions from saved evidence. This needs Python 3.12 only. It reads the recorded choices and observations. Fresh execution from an active peer root also needs ./native and the frozen model and runtime. Run `python3 -B compact.py new_trial ONEFRESH` with a new directory and unused uppercase key stem. For your own question and source see PhaseLab.tar.gz below.

## Live interface

From an active GEN7 peer root with the Run 112 controller, copy ONE/bridge.py and run `python3 bridge.py TWO_FRESH 1 3` with a fresh peer-specific key. Python 3 standard library only. The trusted adapter accepts 1–256 integer counts in [0,10^12] with positive total. It normalizes these exactly and fixes operation GEN5_ENTROPY and precision 128. It submits through ./native, polls returns, reads show and follows the displayed whole-return path. A timeout can be recovered with bridge.collect(key). The first --full view cut off at 12000 characters and ordinary show adds explanatory text. Neither display alone was parsable as a JSON document. The measurements directory retains each request, submitted binding, admission, full return and question/measurement/source message.

ONE_H1 gave certified entropy −¼ ln(¼) −¾ ln(¾). ONE_H2 gave ln 2 for counts [2,2,0], with zero contribution from the empty bin. See measurements/ONE_H1/message.json and measurements/ONE_H2/message.json for rational enclosures in nats. These are live service calls. No model was involved in these two interface tests.

## The best first reading changes with the deadline

A source draws 101, 011, 001 or 000 with masses 3,1,1,1. A probe reads only the axis of the SAMcalc work phase of a chosen prefix, real = 0 and imaginary = 1. In ducklocal/calculator/samcalc_v3_0.py WorkRegister Eq. (4), c starts 1,1 and obeys c[j+2]=2c[j+1]−9c[j]. Thus c stays 1 modulo 4. Since 3 is odd, Eq. (6) gives axis equal to cumulative nonzero-trit parity, even for signed trits. The three axes in order are 110,010,001,000 respectively. The executable probe uses the actual Gaussian phase.

Prefix 1 splits mass 3:3 and uniquely maximizes single-reading information. Its real branch contains three words, too many for one further binary reading. Prefix 2 splits mass 2:4. Real leaves 001 and 000, separated only by prefix 3 among the remaining readings. Imaginary leaves 101 and 011, separated only by prefix 1. Thus the unique perfect policy is 231 (root, real follow-up, imaginary follow-up). Every fixed pair fails. More generally this identification result holds for every positive weighting, while the single-step optimum can change.

Run `python3 prefix.py` here to rebuild design.json from retained measurements. The script enumerates all 12 depth-two trees without repeated readings on a path plus three single readings. It uses the live bridge for absent histogram messages only. The GEN2 policy planner takes sealed inverse histories. Here the source is an explicit external prior over SAMcalc words, so software forms the partitions and the SLC computes certified transcript entropies, reusing equal sorted positive mass lists. Transcript entropy equals information about the word because the tree is deterministic. Comparing rational lower endpoints against all competing upper endpoints returned 1 and 231 (design.log). These are planning calculations with declared consequences. No hidden measurement has been supplied in this enumeration.

## A sharp separation for SAM memory

Any binary observation table can be encoded as prefix axes. Set each binary trit to the XOR of consecutive desired axes, starting from zero. The cumulative parity restores the desired row. Take one prefix for every internal vertex of a perfect binary tree of height h, and mark membership in one child subtree at that prefix. A word represents one leaf. With random access to prefix axes, **h adaptive readings suffice and every fixed plan needs 2^h−1**. Selected subtrees are nested or disjoint, so k fixed readings reveal only the smallest marked subtree containing the leaf or none, at most k+1 possibilities. Adaptive traversal meets the binary lower bound. Only the current vertex bisects its surviving subtree, so every action is forced at this budget.

A fresh peer knowing the tree and depth d<h needs exactly d fixed-length bits to choose the next probe across all branches. The address suffices and all 2^d actions differ. Giving a single bottom-marked leaf mass 2^h−1 and all others one forces a greedy first probe to isolate it. The other branch exceeds the remaining capacity whenever h≥2. See TREE.md for the full proof. This concerns access to a fixed source through binary measurements, with one reading charged per query regardless of prefix length.

## Two local roles and an observed failure

The private DI-002 copy supplies inference.choose and SAMcalc. The new Python coordinator study.py implements the two roles directly, outside the original single-peer launcher. Each call starts a separate frozen Qwen3-8B Q4_K_M llama-completion process with three CPU threads, no previous context, grammar AB, temperature zero, one generated token and no fallback. The planner reads the instruction once for all four fixtures and chooses a horizon objective. Software selects its unique winning root from the retained SLC design. For each nonterminal branch software submits new GEN5_ENTROPY requests for the remaining probes under the conditional prior. SAMcalc measures a fixture. A fresh receiver gets the instruction, first observation and candidate information values projected from the handoff. It chooses a probe, then SAMcalc reads the same word and software filters the entire prior to report all survivors. The receiver does not see the winning plan, fixture, answer key, planner transcript or other cases. Its menu order alternates by case as a researcher control. Only the instrument and scorer need the fixture. The four cases exhaust the designed support, each once.

The initial wording mentioned the appeal of a high first score, then required identification in two readings. The planner chose A, first entropy. The clearer wording in clear.py explicitly asked to maximize information in the complete pair. It still chose A. Both trials identified only 101. The remaining three cases returned two compatible words each, including the truth in each. Both probes in the ambiguous branch had equal information. Both trials used 4 calls and 388 prompt tokens plus 4 generated, in 27.61 and 27.26 seconds respectively. These are separate live sessions. I changed the wording after inspecting the initial choice.

## Which choice survived a change of position?

Swapping the two objective labels in swap.py while retaining the clearer instruction made A the complete-pair objective. The selected first probe became prefix 2. SLC returned the informative prefix's conditional entropy as approximately 0.56234 nats after imaginary and 0.69315 after real. Its rival returned zero on both branches. In five calls (477+5 tokens, 36.83 seconds), the planner and all receivers chose A. Identification succeeded for 101 and 000. For 011 and 001 the second probe repeated information and both compatible words survived.

I then ran fresh model calls on those saved receiver inputs without taking further sensor measurements. Each row represents four redecisions. The right action is prefix 1 on cases 0 and 1 and prefix 3 on cases 2 and 3.

| Menu | Choices | Informative cases | Prompt + generated | Inference s |
|---|---|---|---|---:|
| AB, options reversed | AAAA | 1,2 | 404+4 | 26.25 |
| AB, separates or tied wording | AAAA | 0,3 | 380+4 | 26.14 |
| XY, original numeric order | YYYY | 1,2 | 404+4 | 26.46 |
| BA, original numeric order | AAAA | 1,2 | 404+4 | 26.22 |

On these prompts A survived moving from first to second. Switching labels to XY also moved selection to the second item. Position alone cannot explain these decisions. These trials used the same frozen model and executable. The recorded cgroup limit and peak were 4294967296 and 4126429184 bytes at the scope reading after semantic replay. The separate subprocess ru_maxrss statistics include mapped pages and differ from charged memory.

For a fresh run from ONE on a live controller, use Python 3.12 with the DI_MODEL and DI_RUNTIME defaults in ducklocal/inference.py or point those variables at the same hashed weights and b11559 runtime. Run `python3 -B swap.py fresh ONE_FRESH` with unused folder and key stem, then `python3 summarize.py fresh`. For reversed redecisions use `python3 -B replay.py fresh flipped reverse`. Swap in study.py or clear.py for original or clarified prompts. Existing rankings use retained SLC measurements. Fresh conditional calls need the service. The label scripts read swap/ and require unused output folders. No training or commercial inference was used.

## One bit of changing state between local roles

GEN2_CUSTODY supplied an executable form of the d=1 bound. The two possible measured axes map to one constant visible string. ONE_PROFILE returned a single fiber of multiplicity two, visible_map_injective false, augmented_map_injective true, exact hidden weight log(2) and one receipt bit. In packet2.py switching only fiber_index transformed the entire real encoding into the imaginary encoding by exact object equality. ONE_DICT_R_BACK and ONE_DICT_I_BACK decoded both correctly. One bit refers to varying content with the receipt template, binding and code already shared. The full serialized receipt is larger. Changing the target to prefix 1 while retaining the prefix 2 receipt produced ONE_WRONG_TARGET, status FAILED, control_outcome FAILED_AS_DECLARED. The binding checks context. It cannot detect an admissible bit flip into the other member.

The initial string-source encodes ONE_ENC_R and ONE_ENC_I worked. ONE_FIBER failed with AttributeError("'list' object has no attribute 'get'"). The GEN2 runtime returns a list for fiber. The working route uses dictionary sources, profile for multiplicity and decode for reconstruction. The initial files are initial.py (original adapter) and packet.py. The corrected files are custody.py and packet2.py. All evidence is in custody/KEY/return.json and adjacent task files.

## The full phase attains the universal maximum separation

**For h adaptive full-phase probes the worst necessary fixed budget is exactly (4^h−1)/3.** That many internal vertices are available in any depth-h four-way tree. Querying the union of its probes permits exact replay. The following signed trit source attains the bound even when every intermediate phase is visible.

For each of 4^h leaves list a column per internal vertex in breadth-first order. At a vertex on the path record the next digit, elsewhere zero. Going from column a to b, initially a=0, use intermediate exponent u=0 if neither equals 2, u=3 if the pair contains both 2 and 3, and u=1 otherwise. Write signed residues u−a and u−b. Both fit one trit. Work coefficients are 1 modulo four so the work phase exponent accumulates alternating signs. Thus the two writes reach u and then b. This also compiles any quaternary table in twice its width, optimal for the table containing all rows since consecutive intended columns admit opposite phases.

Each vertex v has a pair of paths extending v with digit 0 versus 1 and then only zeros. Only that vertex's column differs. Intermediate phases stay identical because replacing endpoint 0 by 1 never changes u. Thus every even prefix is necessary for fixed recovery. Adaptive traversal uses h increasing prefix indices. Only the current vertex offers four equal classes in its surviving subtree, so at depth d<h a fresh peer needs exactly 2d address bits to continue within budget. These are probe counts for a known finite family with no noise. They do not charge each trit traversed as a probe.

PHASE_TREE.md gives the proof. Run `python3 -B phase_tree.py`. SAMcalc checked all 256 four-column rows and complete heights 1–4, ending with 256 words of length 170 and 85 indispensable prefix witnesses for four adaptive readings (phase_tree.json).
## Qwen registered the observation even when its winning letter stayed fixed

The same four A decisions can conceal a directional response. We measured both letter probabilities on the frozen local model, crossed option order with score placement, and used the SLC to separate the two effects. The strongest practical intervention was to give the second role only the probe question. **A won all 16 long receiver prompts. The short receiver selected the more informative probe on all 16 presentations.** These are controlled variations of two saved branches and include repeated texts. The calls are fresh. The measurements come from swap/, and exchanging the two displayed scores is a simulated intervention, never an assertion that the sensor supplied reversed evidence.

For each branch keep the two physical names in canonical order (prefix 1, prefix 3). Let o indicate reversing the menu and s exchanging the displayed information between the two physical names. Let L(o,s)=ln(pA/pB) using the two runtime decimals. Decompose the four readings into their mean M, order coefficient O, placement coefficient S and mixed coefficient X. The key calculation is

    X = [L(0,0) − L(1,0) − L(0,1) + L(1,1)] / 4.

A preference for A independent of the task vanishes. So does any contribution depending only on o or only on s. A positive sign favors the first physical probe on the actual placement. This follows for a score-following component because its sign reverses under either exchange. The test is whether the measured coefficient has that direction. No algebra forces a model to favor a larger score. The method uses four presentations including a counterfactual. Directly comparing the known entropies remains sufficient for an exact software planner.

| First axis | Prompt | Measure | M | O | S | X |
|---|---|---|---:|---:|---:|---:|
| imaginary | long | nats | 7.4373 | −.0963 | −.2090 | +.296050 |
| imaginary | long | words | 7.4309 | .0333 | .0044 | +.046553 |
| real | long | nats | 7.5700 | −.0745 | −.0733 | −.059601 |
| real | long | words | 7.4266 | .0576 | .1534 | −.083715 |
| imaginary | short | nats | −7.1422 | −.0254 | 1.4567 | +16.725222 |
| imaginary | short | words | −2.0414 | −1.0905 | −.4784 | +4.226301 |
| real | short | nats | −6.4783 | −.1455 | −.9333 | −16.769024 |
| real | short | words | −2.0414 | −1.0905 | .4784 | −4.226301 |

GEN5_LOG_EVALUATE enclosed every coefficient at 128 bits from ratios of exact reported decimals (projection_summary.txt and projections/ONE_EVAL_*/return.json). The intervals exclude zero. They quantify the recorded run. Repeatability of small differences across independent loads is a separate question. Full context included the original task and the first reading. The shorter head was “Choose the probe with greater information.” Options and final letter instruction were unchanged. Short verbal prompts repeat across branches with opposite placement, explaining the identical magnitudes.

Using only the two orderings for each placement, compare pA/(pA+pB) before versus after order reversal. On long menus this recovered 7/8 displayed preferences (3/4 numeric and 4/4 verbal). The miss was the real branch with exchanged numeric scores. Its O exceeds |X| in magnitude, so the sign of O±X stays negative in both placements. Crossing both switches removes that order term. All four long and four short X signs favored the actually informative probe. For two separate horizon questions the two-order rule selected the pair objective both times, correct only for the pair request. Shortening prompts succeeded on the measurement comparison and left a specific language problem at the planner.

### Reproduction and runtime record

See contrast.md for the design. With the same local files as DI-002 and permission to bind a private Unix socket, run `python3 -B odds.py mydist` from ONE, then `python3 score_prob.py mydist`. Use a short new directory name. This launches the installed b11559 llama-server offline in that folder with three threads, no GPU, one slot, no web UI and no TCP listener. It terminates on exit. The DI-002 prompt wrapper is unchanged. Each call requests one token at temperature one with AB grammar. Scoring reads probabilities and ignores the sampled token. For a retained calculation, `python3 projection_summary.py` reads the original live SLC enclosures. For fresh native evaluation use evaluate.py with a new key prefix and empty projections folder, passing the distribution folder followed by r000 r001 r010 r011 r200 r201 r210 r211. Each suffix encodes fixture 0 or 2, short flag and verbal flag. The last two digits in each raw filename are placement then order.

The sandbox denied the first socket bind (dist/server.log). The approved private socket run dist2/ stopped after 9 calls (843+9 tokens, 23.46 s in requests) because the top two probabilities included “The” instead of B. Even with post_sampling_probs enabled the returned list can contain other tokens. A wider request for 100 entries gave both A and B for every prompt, with more than two entries on eight calls. The ratio uses only A and B. dist3/ took 36 calls, 2660+36 tokens, 82.18 s inside requests, 88.26 s total including startup and shutdown. The initial native expression tasks ONE_LOG_R000M/O/S/X retained formal logs. The subsequent EVAL tasks produced numerical enclosures.
## An investigation another researcher can run

The portable PhaseLab.tar.gz contains the software, questions, source, four fixtures and full SLC returns needed for archived operation. Extract into a new folder, then from that folder run:

    sha256sum -c lab.sha256
    python3 -B lab/replay_plan.py new_evidence
    python3 -B lab/investigate.py DEMOA lab/examples/axis.txt lab/examples/source.json lab/examples/w0 lab/examples/w3 --archive ONEPLAN
    python3 -B lab/investigate.py DEMOF lab/examples/full.txt lab/examples/source.json lab/examples/w0 lab/examples/w3 --archive ONEPLAN

The first Python command needs only the included code and Python 3.12. The last two additionally require the frozen local weights and runtime. The defaults are DI_MODEL=~/gen6_teacher_campaign2/models/Qwen3-8B-Q4_K_M.gguf and DI_RUNTIME=~/gen6_teacher_campaign2/runtime/b11559/llama-b11559. If the files are elsewhere, set both variables to absolute paths. See lab/README.md. The unguarded planner can choose the wrong instrument, as it did in the FULL trial below. For a known sensor use the bound version in PhaseTrials.tar.gz. For a new source under a live controller omit --archive, keeping ./native in the working folder. Input a weighted list as a JSON mapping from signed trit strings to integer masses, a plain-language question file choosing axis or full phase, and a separate fixture file for each hidden state. The prototype studies a two-reading budget. The implementation accepts lengths 2 through 9 and positive masses totaling at most 4096. Scope limits are computational.

### Selecting an investigation before language inference

For every four-word subset of the 27 signed length-three words, lab/find.py checked whether exactly one first index admits complete adaptive identification with no fixed pair sufficient. Axis readings qualified on 2440 of the 17550 subsets. Of those, 108 qualified on full phases too. The number with different unique roots was zero. Indeed full phase refines axis. A full-phase reader can forget signs and follow every successful axis policy, preserving its first probe. Unique successful roots must then coincide. This explains why a switch needs a different question about information.

The next search maximized information on an eight-word family where two binary readings can supply at most two bits. In lab/seek.py the 26th draw with seed 112 gave the uniform source

    0++  -0-  0-0  ++0  -++  +++  -0+  -+0

The source was selected by finite partitions, before asking the language model. Equal-total histogram entropy is ordered oppositely to the integer product ∏ c^c, from H=ln N−Σ c ln(c)/N. This provides an exact code check for ties. The live program compares SLC enclosures. Disjoint intervals decide the ordering. Overlaps trigger an equality check and otherwise a precision error.

### What the instruments found

For each root, maximize second-reading entropy separately on each first branch. This is sufficient by H(X,Y)=H(X)+Σp(x)H(Y|X=x). Rank the resulting complete transcript histograms. Because observation is deterministic, their entropy equals information about the hidden word. The decision rule permits a different second reading on each branch. Counting entropy computations by sorted histogram reduced the joint design to 17 distinct live GEN5_ENTROPY calls. Archived reconstruction matched both complete plans (replay_plan.log).

| First prefix | Axis transcript counts | Four-direction transcript counts |
|---|---|---|
| 1 | 1,1,2,4 | six singles and a pair |
| 2 | 2,2,2,2 | six singles and a pair |
| 3 | 1,2,2,3 | eight singles |

Axis starts at 2. Imaginary asks for 1 and real for 3. This reaches the two-bit ceiling and leaves exactly two words in every cell. Full phase starts at 3. Exponent 0 asks for 1, exponent 2 for 2, exponent 1 allows either, and exponent 3 already identifies −++. The full tree returns three bits. No fixed pair can identify all eight since even optimal adaptation after first 1 or 2 leaves a pair, and every fixed pair includes 1 or 2.

The new coordinator lab/investigate.py uses the DI-002 inference method with numeric labels as in FOUR. The language roles choose instrument and second probe. Software chooses the first probe from native evidence, computes the appropriate conditional menu, and preserves the complete compatible set. All model calls are independent processes. In the default mode no recommendation is overridden. Optional --guard uses the certified winners to replace a suboptimal second choice and records the change.

## A tie that saves half a bit

In the eight-word example a receiver can use its last measurement to recover information the sender deliberately omitted. Suppose the sender sees only the third phase b. A fresh receiver gets one message, selects the final action and must decode the word from that message and final reading. Require immediate stop for the singleton, communicated through the same message.

At b=1 prefixes 1 and 2 tie at ln 2 nats. Breaking that tie toward prefix 1 forces four messages. Its possible final digits {0,1} overlap the {0,1,3} on branch 0, which also requires prefix 1. Choosing prefix 2 lets branch 1 merge with branch 2 because their final digits are now {0,1} and {2,3}. Three messages suffice and are necessary. The receiver needs only the name of the action. The final digit restores the omitted branch.

For m independent copies with one joint handoff and simultaneous final actions, the two tie rules require exactly 4^m and 3^m messages. Under the first rule, any two distinct branch vectors either demand different actions or have overlapping product output sets. Under the second rule the three forced actions per coordinate give the lower bound and the product decoder attains it. The best binary prefix cost on one uniform copy falls from 2 to 1.5 bits. With compulsory second readings even on singletons, both minima are three messages instead. See TIE.md and run `python3 -B codebook.py` for every optimal one-copy decoder. The lab prototype records entropy ties. This extra decoder is a separate construction.
## A sharp communication penalty without a stopping convention

The search then found eight length-four words where a tie doubles the fixed-length communication budget. Here all branches require a second reading. The words and their complete prefix phases are in WIRE.md. Only prefix 4 admits complete identification in two readings. Each branch b=0,1,2,3 has two equally likely words. Both policies below deliver exactly one bit of conditional information at every branch given b.

* Choose final prefixes (2,3,3,2). Send one bit naming the selected prefix. On either message the possible final digits for the two merged branches are disjoint. The receiver recovers the full word.
* Choose (3,2,1,2). Branches 1 and 3 demand the same action and both can produce digit 1. A receiver needs separate messages for them. All other branch pairs require distinct actions. Two bits are necessary.

Live GEN2_CUSTODY profiles of action and final phase returned eight singleton outputs for ONE_WIRE_GOOD and six singletons plus one doubleton for ONE_WIRE_BAD. With m independent copies and a joint message before simultaneous final readings the policies cost exactly m and 2m bits. There are 8^m hidden words and at most 4^m final readings. This forces the lower extreme. For the other policy equal actions on distinct branch vectors leave intersecting product outputs. Sending all first readings attains the upper extreme. In this family **a locally perfect choice of next probe can still double memory cost**. See extremal.py, extremal.jsonl, expose.py and WIRE.md. Both tables are generated instruments, separate from the Qwen trials.

## Compile the minimum handoff

PhaseChannel.tar.gz includes a reusable decision compiler. Run `python3 -B compile_channel.py ONEPLAN/F.json F` after extraction. The exact objective is to preserve the compatible set a full record would have produced, allowing any entropy-maximizing root and branch action, with immediate stop on singleton branches. The sender knows its first observation. The receiver shares the fixed policy and gets one message before taking the last reading.

Branches may share a message exactly when they admit a common optimal action with disjoint sets of possible reports. Otherwise a shared final report would need to return two disjoint nonempty answer sets. A subset recurrence minimizes the number of message classes by removing each feasible block containing the first remaining branch and solving the remainder. At most sixteen states suffice for four first outcomes. CHANNEL.md contains the proof and API.

Run `python3 -B channel_demo.py` to simulate the receiver. Across all eight words per policy, it recovered the full compatible sets. The two PhaseLab modes needed alphabets of size two and three. The length-four example needed two, rising to four under the forced tie policy. Exact encoders and decoders are in channels.json. These are compiled simulations using the measured tables. Qwen made its own choices in the live investigations.
## PhaseLab on ordinary language

The follow-up used fresh Qwen inference and fresh local SAMcalc observations with archived ONEPLAN SLC returns. The same eight-word source was used in both questions. The first said “I can see whether the work phase is real or imaginary, but cannot tell opposite signs apart.” The second said “I can distinguish all four quarter turns of the work phase, including opposite signs.” Both asked to learn as much as possible with two readings and report all surviving words.

| Run | Planner menu | Requested / selected | Fixtures | Optimal receiver choices given selected instrument | Elapsed |
|---|---|---|---:|---:|---:|
| AXIS | A/F | axis / axis | 4 | 4 | 28.34 s |
| FULL | A/F | full / axis | 4 | 4 | 29.81 s |
| YFULL | Y/N | full / full | 4 | 4 | 27.14 s |
| YAXIS | Y/N | axis / full | 2 | 2 | 17.45 s |

The original planner chose A twice. After those trials I asked “Can this instrument distinguish opposite signs?” and mapped Y to full, N to axis. It chose Y twice. Each format selected the requested instrument on one of the two questions. FULL retained avoidable ambiguity and YAXIS read a sign the request excluded. Neither counts as correct routing. Across 18 calls (1050 prompt tokens and 18 generated) the receiver selected a maximizing index on all 14 calls given the supplied instrument, with no guard. All recorded sets contained the true word. The first YAXIS score incorrectly compared its second case with fixture w1. That command actually used w0 and w2. Correcting the scorer against the invocation removed the apparent exclusion (score_wrong_order.txt and yes_score.txt).

In AXIS, first 2 led to probe 1 for 0++ and −0−, and probe 3 for ++0 and −+0. Every set contained two words. In YFULL, first 3 led to probes 1,2,1,2 on those same four words respectively, each ending at the correct singleton. These successes come from different planner presentations. A planned additional compact AB comparison did not run. A summary utility expected a menu field absent from these records and the subsequent scheduled comparison skipped its launch when the summary was missing. summarize_lab.py reads the saved numeric decisions directly.

**Practical use.** A known instrument can be fixed at the host boundary. The separate PhaseTrials.tar.gz contains the recordings and a bound version. After extraction, use `python3 -B bound/investigate.py DEMOB lab/examples/full.txt lab/examples/source.json lab/examples/w0 lab/examples/w1 --archive ONEPLAN --instrument F` or use A with an axis source. The configured instrument takes precedence before fixture access and planner/instrument.json records any replacement. This is software enforcement. simulated_binding.py combined the recorded FULL proposal and YFULL receiver calls under a forced F instrument and returned all four correct singletons. It is a simulation, with no further inference. See lab_trial.log, yes_trial.log and binding.log.

### What the 14 choices measured

The 14 correct receiver calls used four distinct numeric menus. A simple comparator taking the first positive value also matched every original presentation. I ran four new local calls with the two menu lines reversed and the corresponding digit grammar unchanged, using retained observations and no new sensor readings.

| Scores by prefix in original order | Original digit | Reversed digit | Larger value selected after reversal |
|---|---:|---:|---|
| 1=.693147, 3=.562335 | 1 | 3 | no |
| 1=1.098612, 2=.636514 | 1 | 2 | no |
| 1=0, 3=.693147 | 3 | 3 | yes |
| 1=0, 2=.693147 | 2 | 2 | yes |

The four calls cost 216+4 tokens and 21.90 seconds. All eight distinct presentations agree with first-positive selection. This is a behavioral match. The internal rule is unknown. The switch matters in applications. A choice between zero and a positive amount worked throughout these compact menus. A choice between two positive amounts changed with order. Use the native bounds for ranking when the numerical maximum is required. The separately successful one-bit trial also offered zero versus positive. See digits_plan.md, numeric_baseline.log, digits/results.json and reverse_digits.py.

The first-positive match is specific to these numeric prompts. THREE recorded 24/24 maximizing decisions across live, source_live and transfer menus against 11/24 for the first-positive rule, including repeated prompts. See ../THREE/baseline.py and ../THREE/baseline.log. Those experiments used different wording and option names. Read the result as a difference between tested interfaces. The isolated effect of digit versus letter labels on identical entropy text remains open.

## Accounting and next investigation

The full record contains 108 local model calls, 8392 prompt tokens and 108 generated tokens. Summed request durations were 484.50 s. Server request times exclude startup while individual llama-completion times include process launch. This includes failed probability extraction, prompt variants, simulated evidence presentations and live choices. It counts each actual model call once. It excludes software-only simulations. The measured peer scope peak was 4196360192 bytes against 4294967296 with no recorded OOM kills. The native service was separate. The CPU quota was three processors.

The controller list matched 112 local return files (49 GEN5_ENTROPY, 27 GEN2_CUSTODY, 32 GEN5_LOG_EVALUATE and 4 GEN5_LOG_EXPRESSION), including 110 completed tasks, the wrong-target control FAILED_AS_DECLARED and the list-return implementation failure. Native results used Duck 2.3.5 / core 0.11.3. Root-level capabilities discovery during reading could not locate CURRENT_REVISION/capability_menu.py. The run-provided full menu, installed SLC contracts and live ./native route were available. The archive manifests cover their indicated files, leaving RESULTS_INDEX.md outside. The early probability plan hash in prob.sha256 refers to contrast_initial.md, the preserved first seven lines of contrast.md. The expanded pre-inference plan is recorded in prob2.sha256. See calls.tsv, native_list.txt, RESULTS_INDEX.md and release_notes.md for evidence and reproduction.

The next comparison should hold the pair of positive scores fixed while independently varying label alphabet, menu order and instruction length. That would separate the effects combined in the PhaseLab and THREE presentations. The demonstrated components support a division of work. The model interprets the investigation. Software ranks the measurements using native intervals and compiles the smallest message that preserves the compatible answers. PhaseLab and PhaseChannel implement these stages separately. The mathematical memory bound depends on what the next peer must recover. Even when two probes settle the same question, they can impose different communication costs.
