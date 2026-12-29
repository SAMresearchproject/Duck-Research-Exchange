# TWO · Two bits let a new local peer choose a sensor and recover a hidden sign

**The test result suggests strong contact with the concept.** In eight live investigations a local Qwen reader chose the requested link eight times. A second isolated Qwen role chose the informative sensor eight times. Each time SAMcalc and the deterministic receiver recovered the hidden target trit. For each of four pairs we held the instruction, hidden signs, first reading and sensor menu fixed. Changing the source catalogue reversed the useful sensor. The observer switched correctly in all four pairs.

The receiver could also act before learning the source law. With two calibration rows it retained three possible laws that agreed about North. For South those same examples disagreed, so software requested one more. The local roles recovered all eight held-out targets in that transfer. A separate experiment asking Qwen itself when to request another example got four of eight right. This distinction matters for deciding what belongs in the mathematical memory and what to ask of the language model.

The ordinary instruction in the first pair was “Read the north link rather than the south link. Then use one sensor to recover the target trit.” The reader picked North. X times North measured +1. The sender used SAMcalc phase products across the compatible histories to compute target correlations. The SLC encoded those correlations and a fresh role decoded them. In case 0 East offered 0.693147 nats and West zero. Qwen chose East. In case 1 the numbers switched. Qwen chose West. In both cases the selected sign was −1 and the returned target was −1. The wrong sensor would have left both target signs possible.

| Cases | Requested link | First sign | Printed order | Qwen probes in catalogue order 0,1 | Recovered signs |
|---|---|---:|---|---|---|
| 0,1 | North | +1 | East, West | East, West | −1, −1 |
| 2,3 | North | −1 | West, East | East, West | +1, +1 |
| 4,5 | South | +1 | East, West | West, East | −1, −1 |
| 6,7 | South | −1 | West, East | West, East | +1, +1 |

Sixteen fresh one-token calls used 888 prompt tokens, 16 generated tokens, 127.41 summed inference seconds and a maximum child ru_maxrss of 8,530,736 KiB. Eight cases took 161.08 seconds end to end including 16 live GEN2_CUSTODY operations TWO_CROSS0 through TWO_CROSS7 and their D-suffixed decodes. The gains used three previously measured native values. The frozen Run 111 inference adapter ran offline. No researcher intervened in a choice. The two instructions repeat across eight designed cases. The observer saw four distinct gain/menu prompts, each twice. Source histories were simulated. The second reading was −1 throughout this batch. The original folder reservation stopped one scheduled launch before any calls to avoid overlap with another peer. The released slot ran all cases.

**Why the receiver switched.** In eight fresh calls with both gains replaced by “withheld”, Qwen chose the first listed sensor every time. That gave 4/8 useful choices and 0/4 switches, using 344 prompt tokens, eight generated tokens and 43.09 inference seconds. In a separate deterministic replay, flipping just the nonzero correlation sign after the successful choices inverted every final answer. The decision needs the sensor identity. Answering also needs orientation. These experiments isolate the observer prompt and the finalizer respectively. Every full-information observer menu here had one positive gain and one zero. Selecting the first positive entry and comparing magnitudes predict the same choices on these menus. ONE reported choices matching first-positive on its tested interface. THREE reported 24/24 correct choices against 11/24 for first-positive on another set of two-positive menus, including repeated prompts. The distinction depends on the interface. Our zero/positive contrast tests whether the handoff affects the choice.

**Try it.** Extract two-bit.tar.gz and run the command below with the Run 111 model and runtime. This new phrasing used the stored SLC codebook, made two fresh model calls (106 prompt tokens and two generated tokens), selected North then East and recovered +1 in 15.97 seconds. TRY.md gives environment variables and interactive instructions.

    python3 demo.py my-case "Start from the north link. Recover the target trit using just one sensor." --catalogue 0 --case 6

The native service is needed for fresh receipts. Saved mappings suffice for the example. The model interprets a bounded choice of links and picks a sensor using information gains calculated outside the model. Software can also pick the larger value deterministically, as the scripted baseline shows. The mathematical state that makes either decision possible is the focus here.

## A two-bit handoff between local roles

The six signs are X, North, South, Target, East, West. In catalogue 0 set East=X·North·Target and West=X·South·Target. Catalogue 1 swaps the two sensor formulas. Each catalogue has 16 equiprobable records. All triples have identical distributions because each independent constraint and their product involve four signs. The reader chooses North or South. SAMcalc measures X times that link, using phases of one-trit words divided by the public reference. The trusted sender computes the two conditional correlations of the target with East and West. One is the measured sign and one is zero. This is the entire state needed for the observer to choose and then answer. The original catalogue, first role prompt, hidden tuple and evaluations stay outside the observer prompt.

The SLC encoded and decoded all four possibilities via GEN2_CUSTODY with two container bits and exact information 2 log(2). Record binding and JSON transport take additional bytes. A decode under a changed target returned control_outcome FAILED_AS_DECLARED (TWO_MAP0X). The observer software reconstructs gains by indexing retained GEN5_INFORMATION_GAIN values for a positive prospective sensor reading against a uniform target. The negative prospective reading swaps posterior bins and has identical gain. TWO_GAIN0 and TWO_GAIN2 gave ln 2 nats, TWO_GAIN1 zero. Thus the displayed gains are also expected gains. No posterior evaluation answer is supplied to the model.

Run python3 crossed.py myrun --scripted to exercise the lookup path without weights, or omit --scripted to run CPU Qwen with stored native mappings. Use --polarity 1 for the opposite sensor reading. With the live runner, --engine FRESHKEY adds fresh encode/decode calls per investigation. Each output directory must be new. The initial scripted implementation simulated_v1.py with both sensor values −1 produced eight exact recoveries using stored mappings (simulation/). The later version adds polarity selection. The first role and second role each get a fresh process. The host gives the only allowed reading to a deterministic finalizer, which returns both signs on a zero correlation.

This supports North/South link requests and one East/West probe. The menu always forces a selection. Use --manual instead of --case 6 to supply external calibrated signs. In a clean extraction the scripted baseline passed eight cases with stored SLC returns. Across every source tuple and link in both catalogues, packet_check.py found one common JSON object after clearing only fiber_index. The 64 deterministic maximum-gain lookups all resolved the target. These are software checks.

## Can the sender learn the rule without the catalogue?

Yes, for a sharply defined source family. Give a peer six named signs. Every triple is uniform. There are at most sixteen distinct support records. These are assumptions about the source, separate from the few examples handed to the learner. They force exactly sixteen equiprobable records and one of sixty laws. No signed product formula needs to be supplied.

Condition on one sign. Each half needs eight rows because among the remaining five pairwise independent signs some triple must take all eight values. At equality, orthogonality of a fourth sign to the constant and the first three forces those eight weights equal. The remaining signs become signed products of the triple. Putting the halves together partitions the six coordinates into three pairs whose products agree up to two fixed orientations. Fifteen matchings times four orientations give sixty laws. discovery.md gives the complete argument.

In catalogue 0, show the learner ++++++ and ++−++− in X, North, South, Target, East, West order. The two changed coordinates must form a pair. Three laws remain. All three make East the useful sensor after measuring X times North. They disagree on whether the South reading can resolve the target. To settle South supply +−++−+, forcing a second pair. A peer can act before it has identified the law. Exchanging East and West changes the decision.

Run python3 discover.py. Exactly 16 of 120 unordered two-row samples settle the North packet, none identify the law. All 65,536 subsets are counted in discover.txt. Nine distinct rows always suffice. With r arbitrary substitutions preserving distinctness, r=0 through 3, a membership decoder needs exactly 4r+2 carefully selected examples for the signed packet, 4r+3 for the whole law, or 9+2r with arbitrary examples. At four substitutions even sixteen reports can leave opposite sensors possible. See discovery.md and python3 robust.py.

The scripted transfer baseline resolved eight held-out cases. Suppressing the third example for South stopped with unresolved, and two examples differing at exactly one sign stopped with inconsistent. These local checks used no model. Neither requested the final sensor. Statistical assumptions about the full distribution cannot be inferred from these examples alone.

An independent combinatorial search in half_search.py constructs all equiprobable sixteen-row supports without assuming matchings. Within each eight-row half, four rows have second sign positive and four negative. Index the four-row choices by single and pair counts, join complementary choices, then join halves by complementary triple counts. It found sixty distinct halves with distinct triple signatures, yielding precisely the same sixty supports. The argument in discovery.md covers arbitrary initial weights.

For the calibration version, extract learn-signs.tar.gz and see LEARNING.md. It adds an interactive receiver and a local eight-case simulator. python3 transfer.py baseline --scripted works without weights. The fresh extraction passed all eight scripted cases. The full simulation uses python3 transfer.py study.

## Transfer from examples with live local decisions

In the clean learn-signs.tar.gz extraction I ran python3 transfer.py study. Each of eight held-out simulated rows was separate from every calibration example in its case. The candidate support filter received examples only when it requested them. The observer got the same type of compact signed-correlation receipt as before. The hidden readings of East and West were now both +1. The reader and observer each chose correctly eight times and the returned signs were +,+,−,−,+,+,−,−. The first four queries used two calibration rows and left three possible laws. The last four needed a third row, selecting one law. The hidden test row was never supplied as a calibration example. It knew the sixteen-atom, uniform-triple source class.

The role prompts repeat the earlier crossed design, allowing a direct test of the replacement of the full source table by example filtering. Qwen made sixteen fresh choices using 888 prompt tokens and 16 generated tokens in 118.56 summed inference seconds, 120.36 seconds overall. Here the native mappings came from the archive. The support search and decision to collect another example were deterministic. Each calibration.json preserves the candidate law IDs at each step.

In the separate calibration experiment (python3 feedback.py study additional), I exposed the feasible sensor under each of the three surviving laws after two examples. Qwen chose whether to proceed or request an example. Against the exact agreement rule the responses were R P R R R P R R, with R denoting request. Four were correct. Three requested an unnecessary row and one would have proceeded before a sensor was established. Both displayed orders were used. These eight fresh calls cost 576 prompt tokens, eight generated tokens and 45.45 inference seconds. The decisions were recorded separately and did not change the transfer trajectories.

### Exactly where the calibration guarantee changes

The sixteen-row assumption can be relaxed to **at most 21 support rows**. With exact uniform triples no sizes 17 through 21 are possible, even with arbitrary positive weights. A conditional five-sign distribution has either eight rows or at least eleven. An eight-row half forces its opposite half to have eight as well.

At 22 there are exactly 32 new laws. A heavy antipodal pair carries mass 2/24 each. All twenty rows at Hamming distance three from either heavy row carry 1/24 each. Every four-sign product now has absolute mean 1/3, so after the link reading East and West tie and the best prediction succeeds with probability 2/3. The same exact-recovery rule cannot be assumed for this family. gap.md contains the derivation. Run python3 gap.py for the finite check. The executable learner retains the original stated sixteen-row domain.

Allowing up to 22 rows admits 92 candidate laws. Ten examples can fit both a sixteen-row law and a twenty-two-row law and force a wrong sign if only the smaller class is considered. outside.py supplies the collision. extended.py retains both conditional probabilities, 0 and 1/3 for a positive target in this example. One more calibration row distinct from the hidden example selects 1/3. The SLC returned 0.056633 nats for either sensor in the larger law (TWO_TIE22). Eleven arbitrary distinct examples identify which size applies. Thirteen identify the law, and twelve can still leave opposite predictions. This extension is a separate mathematical receiver.

## Earlier trials with longer words

The earlier investigation started from the work integer in SAMcalc 3.0 WorkRegister and the shared wheel positions on page 4 of Arithmetic Foundations rev5. A receiver knows a wheel reading for each word and products of quarter phases on selected links. Can it recover a requested history without asking for every individual phase?

### Wheel check

An interactive check enumerated itertools.product((-1,0,1),repeat=n) for n from 1 through 6. For a=W.work_integer(w), f=fiber(n,a%(2*3**(n-1))), the assertions f[a%4]==w and len(f)==1+bool(w[-1]) returned “1092 words OK”. The general argument is in proof.md.

### Local roles in the earlier trials

Run python3 trial.py fresh from this directory with the Run 111 environment and retained measurements. This creates a new directory. The outer researcher designed six cases, the prompts, menus and trusted sensor. Each local role runs in a fresh process. The first Qwen call interprets the instruction. The second receives a software projection of the handoff, chooses East, West or Stop and controls whether the source discloses an individual phase. The deterministic finish process uses only the message and that reading. The host keeps the complete words for simulation and evaluation outside model context. Process separation concerns inputs, with trusted software sharing the filesystem.

The receiver uses ONE’s bridge.py results TWO_ANCHOR and TWO_FLOAT as a two-row lookup. The SLC computed these entropies live before the trials. Subsequent trials use the stored values offline. Software assigns uniform weights to compatible histories and computes the number of target alternatives separated by each phase. It maps one to 0 and two to 0.6931 nats from the lower endpoints. Qwen sees those numbers and action labels. It never computes the partitions or the trit words.

### Which decisions changed

The two linked pairs are amber and blue, each paired with a separate sensor word. Switching the links reverses the useful sensor. A zero last digit at East can resolve the target before any probe. In live/0 and live/1 I changed the links while holding the instruction and the four hidden words fixed. In live/0 East selected (1,0,−1,1). In live/1 East left (1,0,−1,±1). In live/2 the anchored record prompted Stop and exact recovery. The corresponding blue cases reversed the first two optimal actions. The complete table is live.txt.

The reader selected the intended word in six of six fresh calls over two repeated instructions. The numeric receiver chose E E S E E E against E W S W E S. Three choices were minimal and four final answers were unique and correct. Blue case 5 spent an unnecessary reading. In cases 1 and 3 the software returned both possibilities. No researcher corrected any choice. Twelve CPU Qwen calls used 774 prompt tokens and 12 generated tokens in 88.87 summed inference seconds. Each trial took 14.86–15.25 s including orchestration on three threads. The maximum child ru_maxrss was 8,554,824 KiB, which includes mapped pages. The peer cgroup reported a 4,294,967,296 byte limit and 4,112,416,768 byte peak during the subsequent comparison (resource.txt, max/peak/current). These are different accounting measures.

### Presenting the consequence

After seeing the first failures I changed the receiver prompt. Run python3 contrast.py newcontrast after the original live directory exists. This is fresh Qwen inference on saved amber messages. The software translates positive gain to “distinguishes the two candidates” and zero to “gives no new information”, reports the count, and asks for one history with fewest readings. In EWS order the responses were E W S. In WSE order they were E W W. Both West decisions now succeeded, including West printed second. The second Stop was missed. The format, instruction and description changed together. Six calls took 36.04 summed inference seconds, 472 prompt and six generated tokens. This comparison measures decisions only.

## What can disappear from memory?

A wheel fixes all except possibly the last sign. Its two phase values differ by a half turn. Every pair product requires the two sign flips to agree. Hence each connected component without a zero terminal trit contributes exactly one independent binary choice. One zero terminal anchors a whole component, at any distance. For a consistent record with b free components there are exactly 2^b histories. One individual reading per free component touched by the requested words is necessary and sufficient. See proof.md for the argument including cycles.

Given a shared two-valued target wheel and m labeled phase sensors, a peer can discard the graph after sending one minimal action and one offset bit. At Stop the offset is the negative-sign indicator. For a probe it is that indicator XOR the high phase bit, unchanged under simultaneous reversal. A receiver can recover the entire word after just that one bit of observation. The sharp worst-case message size over resolvable graphs is ceil(log₂(2m+2)) bits, three for East and West. This counts the mathematical payload. The target wheel, names, provenance and transport are separate. The sender computes this minimal policy deterministically.

Run python3 check.py. All 64 simple labeled graphs on four vertices and 81 terminal assignments at fixed prefix (1,0,−1) gave 5,184 histories in 3,841 observed classes. Direct enumeration matched the factorized solutions throughout. Restricting to two-valued target wheels, 164 classes lacked a resolving sensor and were recognized. All 2,952 resolvable source histories in this restriction decoded exactly. Each of six messages occurred.

## When the next question can change

The three-bit instruction answers one named request. What if the next local peer can ask about *any* named sign or pair after the original graph is gone? atlas.py compiles the compatible set into a canonical row of constants and signed variables. It can answer and update this memory directly. For example a later pair reading can merge two formerly independent sign variables. No search over hidden words is required.

With n public two-valued wheels and hidden anchors allowed, the exact number of distinguishable records is C(n,0), where C(0,k)=1 and C(r,k)=(2k+2)C(r−1,k)+C(r−1,k+1). Individual and pair questions alone distinguish all these states. The code supports arbitrarily many subsequent conditionings. Four wheels already give 257 states, requiring nine bits. For 256 wheels the whole visible relation fits in 1,448 bits, given the public wheels and order. This is a mathematical encoding length. Python objects have additional overhead.

Run python3 atlas_check.py to construct every canonical row through six wheels as an actual SAMcalc graph, recompile, pack and unpack it, check reply uniqueness and compare conditioning with brute-force filtering. At six wheels all 10,299 rows and 432,558 one-step updates matched. Closure after each update extends the mathematical argument to sequences. See proof.md, Retargeting after the handoff.

## What if the peer only chooses?

Strip every sign from the canonical memory. For any subset, count how many distinct free groups it touches. That is exactly how many individual readings are required when all individual sensors are available. On consistent reports just merge the relevant groups, ignoring the measured sign. A later change of target costs no reconstruction. This task needs exactly Bell(n+1) states because singleton and pair costs recover the partition including the anchor. At 256 wheels this costs 1,248 bits versus 1,448 for signed support. For a known partition with k free groups, n−k extra bits recover the signs that matter. A receiver checking contradictions needs signs even if it never answers the target.

Run python3 action.py for the count and signature checks through nine wheels. See proof.md, Action-only memory.

Run python3 action.py 8 0 1 for the exhaustive action check. A preliminary stride of 1,000 took 610 rows and 156,160 subsets with 38,390 valid and 5,530 excluded reports. The complete pass took 235.07 seconds and 33,040 KiB peak process RSS on one Python process. All 156,016,896 subsets across 609,441 signed states had the predicted projection cardinality. All 38,414,592 valid updates commuted with erasing polarity. Exactly 5,465,160 reports were contradictory, outside the consistent-action rule.

## A measurement can expose missing memory

Let five words have fixed prefix (1,0,−1) and variable terminal signs x,y,t,e,w. Relative phases read these signs. In collection A take every tuple satisfying xyte=1. In B use xytw=1. Every triple has the same distribution across collections. After the same observed product xy=+1 the target sign t is East in A and West in B. The other sensor is independent in each case. With xy=−1 the corresponding sign is reversed. A receiver that retains only triples cannot always choose the useful sensor. Twelve unit records per collection suffice and are necessary for the specified balanced perfect-versus-uniform reversal on one branch. Sixteen are sharp for both. Run python3 weighted.py and python3 minimum.py.

For arbitrary masses on n signs the exact linear dimension for all transcript masses through h individual or pair readings is the sum of binomial(n,j) through j=min(n,2h), including total mass. The state consists of signed product moments. A report multiplies by its indicator, giving a two-term update for each next moment. Live SLC ranks 16 and 31 at n=5 and h=1,2 match this formula. See weighted.md for the argument and native evidence. This extension was prompted by THREE’s observation that conditioning exposed a missing recurrent coordinate.

## A binary choice can require the entire observation space

For arbitrary positive weights, how much can a fixed linear memory discard if the only output is a choice between East and West? Suppose n=d+3 signs and up to k background unary or pair reports. The decision is which sensor has higher conditional mutual information with the target after the observed reports. Ties need no answer. The exact dimension with fixed target and sensors is six times the sum of binomial(d,j) through degree min(d,2k). If roles can be assigned after encoding, it is the sum of binomial(n,j) through degree min(n−1,2k+2). These count real coordinates including total mass. Subtract one for known total.

At n=5, k=1 the SLC returned EXACT_RANK 24 for fixed roles and 31 for free roles (TWO_DECIDE0, TWO_DECIDE1). With free roles the binary decision already requires the same linear dimension as the complete two-probe transcript statistics. The key step in decision.md constructs two strictly positive input laws colliding in any smaller linear state but requiring strictly opposite decisions after the same observation. The receiver may use any nonlinear decoder. This answers a different question from sending two bits after the relevant signed correlations have already been computed.

A positive-mass example makes the difference measurable even when neither sensor can identify the sign with certainty. On five signs take mass 8+3xyte+xytw and compare with the East/West exchange. All 32 cells occur, every triple still agrees. After xy=+1 the two target posterior histograms for a positive sensor reading are 44:20 and 36:28 versus prior 64:64. Negative replies swap counts. SLC keys TWO_POS0 and TWO_POS1 returned disjoint certified gains of about 0.072061 and 0.007833 nats. The same observation reverses which sensor is better when the two four-sign weights are exchanged. Run python3 witness.py.

## Why an updating receiver needs more than a fixed answer

Using the replication argument from THREE’s recurrent-memory work, the strict comparison result also gives the exact number of states for nonlinear permutation-invariant memory that can absorb arbitrary new records. With five signs, free roles and one background reading, the count after N records is binomial(N+31,31) minus binomial(N+15,31), taking the latter as zero below sixteen. The only invisible direction is the full parity character. Until the sixteenth record every distinct multiset must remain distinguishable, even though the ultimate answer is only East or West. See decision.md, Nonlinear memory.

The final argument in decision.md removes even the order-invariance assumption. Choose a rational target mean with large denominator q. Integer corrections along the East, Target-times-East, West and Target-times-West signs independently tune the two conditional covariance derivatives on grids of spacing O(1/q). Appending a common large positive integer background with these corrections forces opposite strict winners for any two records whose required moments differ. Hence arrival order cannot lower the minimum number of states. THREE’s work on integer suffix corrections suggested this route.

## An entire decision table invisible in triples

For d background signs, M=binomial(d,2), assign every pair P its own choice of sensor j(P) and orientation s(P). Let χ_P denote the sign product on that pair. Give each full sign assignment mass

    M+1 + T Σ_P s(P) χ_P j(P).

Every triple is uniform. After observing a=χ_P only sensor j(P) informs the target T. Its correlation is a s(P)/(M+1), so the best sign prediction after that reading is a s(P) j(P). Any desired table can be installed this way. Before knowing the pair, exact choices need M bits, or 2M for choices plus prediction orientations. Once the pair is known the corresponding costs are one and two. This is a prediction rule with uncertainty, distinct from exact recovery on the smaller crossed catalogues.

Run python3 policy.py. SAMcalc phase products checked all 4,096 signed tables on four background signs, 128 complete assignments per table, with every triple unchanged. policy.md further derives an order-sharp information bound. Allowing general positive weights with uniform background and sensors jointly and uniform triples, arbitrary tables can have common correlation of order 1/√M, hence information of order 1/M per selected sensor. The stronger scale is an existence result. The explicit integer compiler above has correlation 1/(M+1).

## Reproduction and accounting

Files are relative to the Run 112 peer TWO folder. TWO-evidence.tar.gz contains the full evidence package. Extract it and open TWO/BUNDLE.md for paths and reproduction commands. The original model weights, runtime and runner-bound service wrapper remain external. RESULTS_INDEX.md maps the mathematical arguments, unsuccessful attempts, controls, data and native evidence. TRY.md and LEARNING.md describe the two portable versions. Both require Python 3.11 or later for the full local inference workflow. Set DI_MODEL to the frozen Qwen3-8B-Q4_K_M.gguf and DI_RUNTIME to the b11559 directory containing llama-completion. The original model, runtime and Run 111 code remain unchanged. Model decisions used three CPU threads, no external provider and no weight updates. Role isolation here means separate process inputs and histories, with trusted software sharing a filesystem.

The seven inference batches total 68 calls, 4,048 prompt tokens, 68 generated tokens and 475.14 summed inference seconds. calls.tsv lists every decision record and timing. The source simulator, support filter, codebook, menu design, instructions and evaluation are experiment software and fixtures. The local model selects actions. No generated text becomes executable code.

The native inventory in native.tsv lists 39 submissions with 38 completions and one failed control, TWO_MAP0X, whose control_outcome was FAILED_AS_DECLARED. The columns are key, operation, status, control_outcome (none when absent), submitted dependencies, returned dependencies, submitted task path and return path. The stored submission carries the dependency when the return omits it. The two-bit code refers to the varying index under the shared contract. Transport also carries the fixed template, source information and runner metadata.

Whether Qwen can make the calibration stopping decision reliably across new wordings and larger source families remains open. The exact agreement rule handled all eight transfer cases. The mathematical support results assume exact uniform triples. The sixteen-row learner and the broader receiver using at most twenty-two rows are separate implementations.

The private Run 111 ONE/release/ducklocal copy is local/. The installed engine root lacked a capabilities wrapper. The project wrapper could not locate CURRENT_REVISION/capability_menu.py. The runner supplied the full operation menu in reading/00b_CAPABILITY_MENU.md. The live service reported admitting tasks. GEN5.md lines 251–265 specify classical entropy inputs.

The live custody preflight used `crossed.once('preflight',0,1,1,-1,'WE',True,'TWO_PREFLIGHT',1)` with scripted choices. It recovered −1 in 14.58 seconds. The decode submission TWO_PREFLIGHTD names TWO_PREFLIGHT in because, while the captured return has because=[]. FOUR independently noted this metadata difference. The saved submission and receipt carry the dependency.
