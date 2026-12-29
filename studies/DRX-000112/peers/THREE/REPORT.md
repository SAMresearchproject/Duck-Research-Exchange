# THREE | A peer asks for one missing bit and changes the experiment

**The test result suggests strong contact with the concept.** Two offline Qwen roles used SAMcalc phase memory and live SLC measurements to complete eight of eight source-aware investigations. A first version completed four. The effective change was to ask the reader which receiver sent the report, then let the host apply the update rule. The other model chose the more informative probe from measured entropies. Every case preserved the instruction, role inputs, one-token decisions, memory, native returns, actual sensor reading and surviving count.

The key result is a change of experiment invisible to all unconditioned forecasts. Two six-record ensembles agree on every possible central histogram after every common continuation. Given the same even report, one extra bit reverses which probe carries more information. The two local roles made that switch under both menu orders. All eight end counts happened to equal two. The evidence of adaptation is in the choices and receipts.

From the THREE folder run `python3 -B replay.py 0 1` for a small offline demonstration. This reuses the two recorded model choices per case and actual SLC receipts, then reconstructs the SAMcalc calculation and sensor readout. No weights, controller or packages are needed for this replay on Python 3.12. Run python3 -B replay.py for all eight. The live instructions follow, with a separate transfer replay in README.md.

The practical split is now testable. Give the reader a question about the provenance of a measurement. Let exact software turn that decision into a memory operation. Give a separate observer only the numerical comparison required for its next probe. In a transfer test with new populations and wording this completed six of eight investigations. Both wrong source decisions produced impossible readings, and the archived forecasts recovered their counts in a separate replay.

The mathematical result is that a memory can answer every forecast correctly and still omit the one bit that determines the best next experiment. For a fixed stream, two additional bits suffice to choose a probe for either initial parity. If future records can arrive, the minimum state for choosing alone rises to the full parity-ready state count. A deterministic recurrent layer using exact SAMcalc gate arithmetic realizes that state. These are separate from the frozen neural weights.

The portable archive PhaseMemory.zip in GEN7/Run_112/duck_run_20261227T143711Z/peers/THREE contains the PhaseMemory directory. After unpacking, run the commands below from that directory. README.md gives the supported question format. The retained native programs are bound to this run. All reported local trials ran on the original CPU host using the peer allocation.

## Which measurements did the work?

| Trial | Source or address | Best probe on supplied state | Complete chain | Model calls |
|---|---:|---:|---:|---:|
| Crossed phase addresses | 8/8 | 7/8 | 7/8 | 16 |
| Reader chooses update | 4/8 | 8/8 | 4/8 | 16 |
| Reader identifies sender, same cases | 8/8 | 8/8 | 8/8 | 16 |
| New wordings and populations | 6/8 | 8/8 | 6/8 | 16 |

The remaining 22 calls tested context, measurement removal and decimal precision. Each case is a bounded laboratory question, with a specified sensor and candidate set. The local weights made language and action choices. The outer experiment defined the cases and menus, bound arguments, calculated exact updates, presented readings and scored results. The source-extraction change and later conflict-handling rule were researcher interventions between trials.

## Strongest live trial

A record is a sequence of SAMcalc gates D and R. The central phase c counts pairs in which D precedes R, reduced modulo four. Let b be the number of D symbols modulo four. Appending R reads c+b, appending RR reads c+2b. The four histogram bins count possible records by phase after the indicated append. A parity flag tells whether the original c was even or odd. “More informative” means higher Shannon entropy of the probe readout under a uniform distribution on compatible records.

The first fixture in `source_live/0/fixture.json` asked the following question.

> The local receiver sent the even central phase report. The remote receiver sent no report. Study only the local receiver. Pick its more informative probe by entropy, take that reading and tell me how many records remain possible.

A deterministic outer script supplied a sensor and archived the input stream. The reader identified the sender. The host requested the refinement only for a local report. Each handoff carried a role question, certified entropy intervals and two engine evidence keys. The observer saw the question and six-decimal values, never the hidden word or expected answer. A selected amber probe appended R and blue appended RR. The local SAMcalc sensor returned the phase of that extended word. A histogram lookup gave the remaining multiplicity.

| Cases | Sender selected | Extra bit | R nats | RR nats | Probe | Sensor phases |
|---|---|---:|---:|---:|---|---|
| 0,2 | local | 1 | 0.562335 | 0.693147 | RR | 0,2 |
| 1,3 | local | 0 | 1.039721 | 0.693147 | R | 0,0 |
| 4,5,6,7 | remote | none | 1.242453 | 1.329661 | RR | 0,0,2,2 |

All 8 source extractions, 8 follow-up choices and 8 counts matched external scoring by direct word counting and exact integer comparison. Sixteen new local calls used 1064 prompt and 16 generated tokens. Case wall times summed to 169.24 seconds including 16 live SLC submissions. Scope peak was 4106252288 bytes with zero OOM events (source.resources). Each model call used three CPU threads. Qwen3-8B-Q4_K_M GGUF and llama.cpp b11559 ran offline, without training, fallback or researcher intervention inside the investigation. This is a re-test of the same cases following a researcher change to the role question and deterministic dispatch. The observer prompt logic was unchanged. The entropy comparison could also be executed directly in software.

To run with a live controller from this folder, use python3 -B source_relay.py NEW_FOLDER FRESH_UPPERCASE_STEM and python3 -B source_check.py NEW_FOLDER. Use REPLAY_THREE_SRC as the stem for new model calls against retained measurements, avoiding a service dependency. The tested live stem was THREE_SRC. The replay mode requires the same input probabilities. The Qwen adapter uses DI_MODEL and DI_RUNTIME or the Run 111 defaults in ducklocal/inference.py. Its recorded digest and executable arguments appear in source_live/0/source/call.json. Files source_scores.json, native_ledger.json and replay.log lead to the full evidence. The run uses the copied local decision adapter in a new outer harness.

## A peer can ask for one bit after reading the question

The relay harness implements the six-record construction proved below. Its two local roles are new invocations of the same frozen Qwen adapter. The trusted host builds the stream before the reader decides. Each record is a D,R word. The central unit word DRDDDRRR represents the commutator, and D selects b. The sender adds the twelve signed channels, sends the same eleven forecast entries in every case and holds back just the one-bit refinement. An outer fixture supplies a hidden SAMcalc sensor and archives its input separately.

The reader sees an ordinary instruction. It must decide whether an even flag refers to the local receiver or a remote one. If local, it requests the bit, repairs its memory, filters by parity and forecasts R and RR. If remote, it keeps the original eleven entries untouched. The host passes both exact forecast histograms to the live SLC via GEN5_ENTROPY. It sends their returned intervals and evidence keys in the handoff. Only the short larger-entropy question and two decimal readings go into the second model context. Its choice determines an actual local SAMcalc sensor computation on the hidden word. The host reads out the selected bin count as the number of remaining records. Both role menus reverse after each pair. The hidden sensor uses the first shared added record for the first menu order and the second shared added record for the reverse. The full original question is in each fixture and reader prompt. The host stores the hidden record index outside both prompts.

The initial harness design in relay.py retained all twelve values. Before inference, the patched_relay.py variant made the extra bit conditional. Both have frozen source lists. python3 relay_check.py and python3 test_patch_relay.py checked all choices against direct pair counting. With a remote flag, R and RR return counts (3,1,1,1) and (2,1,2,1) for either ensemble. RR has greater entropy. With a local flag, the best probe reverses between ensembles as proved above.

### Live decision chain

Run python3 -B patched_relay.py NEW_FOLDER FRESH_KEY_STEM on an active controller. Score with python3 relay_check.py NEW_FOLDER. This peer used live and THREE_LIVE. A local rerun without the controller can instead use REPLAY_THREE_LIVE as the stem, retaining measurements and making fresh model decisions. It checks probability inputs before reuse and stops on a changed distribution.

In live/2 and live/3 the same reader instruction led to the same update. Both had the same eleven forecasts. With bit 1 the reader recovered B=6, with bit 0 it recovered B=−2. The observer saw the entropy of blue (RR) stay at 0.693147 and amber (R) change from 0.562335 to 1.039721. It chose blue and then amber. Each live SLC return used its own admitted task (THREE_LIVE_2_R, THREE_LIVE_2_RR, THREE_LIVE_3_R, THREE_LIVE_3_RR). The selected SAMcalc readings were respectively phase 2 and phase 0. Both reported two remaining records. The changed experiment is visible in the decisions despite an identical final number.

Across all eight cases the reader always chose letter A. This selected the valid update on 4/8. The observer selected the greater entropy in its actual state on 8/8, including cases whose state came from an incorrect update. Relative to the requested state, 6/8 probes were optimal, 7/8 counts were right for the probe actually taken, and 4/8 investigations followed the whole requested chain. Case 7 used a remote report, returned two remaining instead of three for its selected R reading and missed the requested optimum RR. In cases 0,1,6 the incorrect update still gave the right count for the probe taken. Sixteen local calls used 1128+16 tokens in 134.64 seconds including native tasks. No interventions within cases. Files live.log and live_scores.json retain the complete sequence and scores.

## Transfer to new language and different counts

A second fixture family changed four instructions, record counts (10,14,18,24), parity and menu order. The forecast was again identical within each pair. The frozen workbench used fresh offline decisions and a library of 18 new SLC measurements made in advance, covering either route on every fixture. This separates service time from inference. The model saw no expected actions or answers.

| Cases | Report in instruction | Reader selected | Probes taken | Returned counts | Counts after conflict replay |
|---|---|---|---|---|---|
| 0,1 | local odd | local | RR,R | 3,2 | 3,2 |
| 2,3 | local even | local | RR,R | 4,2 | 4,2 |
| 4,5 | remote even | local | RR,R | 0,0 | 4,4 |
| 6,7 | remote odd | remote | RR,RR | 5,5 | 5,5 |

The frozen trial completed 6/8 investigations. The reader identified 6/8 sources, the observer maximized the given entropy on 8/8, and 7/8 probes were optimal under the requested source. The sixteen model calls used 956+16 tokens in 83.45 seconds of case wall time, with a 4128854016 byte scope peak. See transfer_scores.json, transfer.resources and transfer.log.

Both source errors occurred on the same instruction beginning “The local parity channel is down. An even phase flag just arrived from the remote receiver.” They created a useful self-check. Case 4 predicted RR counts (5,0,5,0) and measured phase 1. Case 5 predicted R counts (2,4,0,4) and measured phase 2. The archived unfiltered forecasts assigned four records to each of those readings.

Under a complete population, exact sensor, truthful flag and exactly two possible origins, a local flag excludes a zero-count observation by definition. If the unfiltered count is positive, a zero filtered count refutes the local assignment. An offline deterministic replay used only the retained forecast, action and reading to repair those two answers. All eight resulting counts matched direct enumeration for the probes actually taken. The replay made no new model or sensor calls. It could not retroactively change case 5's suboptimal R decision. A positive filtered count alone would not identify the sender. In particular RR preserves c parity, while R need not, so a reported parity conflict under RR has a direct physical interpretation in this receiver.

Run python3 -B transfer.py NEW_FOLDER for new local calls with the retained SLC library. Use python3 -B external_check.py NEW_FOLDER for evaluation. To reproduce with no model, use python3 -B transfer.py NEW_FOLDER --recorded transfer. Run python3 -B reconcile.py transfer/4 transfer/5 to inspect the separate correction. workbench.py supports an individual JSON question and sensor fixture. README.md gives the precise supported scope.

### Did it just take the first positive number?

ONE's comparison suggested inspecting this rule on the recorded observer prompts. Both displayed entropies were positive in the first live relay, the source-extraction relay and the transfer batch. On those 24 decisions Qwen selected the larger displayed value on 24/24, compared with 11/24 for taking the first positive option (2,4,5 successes respectively). These are decisions on the supplied state including some incorrect source updates, with repeated prompts across runs. In the initial zero-versus-positive crossed trial the simple rule got 8/8 while the model got 7/8. baseline.py reads the existing decisions without calling the model.

## Reading ordered signals through exact phase memory

The two native calibrations THREE_BALANCED and THREE_FIXED give certified entropy ln 2 and 0 nats for counts (1,1) and (2,0). The full display cut both JSON objects at 12000 characters. Default display appended a footer. Decoding its first JSON object recovered both, with complete returns separately copied from the native service. The repository capabilities wrapper lacked its target so the installed CURRENT_REVISION/capability_menu.py --context Duck and sam duck capabilities supplied the live menu.

## Exact associative attention

For a word in D and R multiplied left to right, SAMcalc HeisenbergGate gives a=#R, b=#D and c=#ordered pairs D before R, all modulo four. Indeed right appending R adds b to c, appending D increments b. This is product order, with the rightmost factor acting first on vectors. DR and RD separate even though the endpoint counts coincide.

For address z chosen from a,b,c store f(z)=(1,i^z,i^(2z),i^(3z)), using the central gate on a ring basis state. Each row adds f to the accumulator for its two-bit payload. Query by the conjugate inner product with f(q), divided by four. The length-four geometric sum gives 1 for equal addresses and 0 elsewhere after division. Thus every compatible payload multiplicity is recovered exactly. This implements a linear attention layer with Gaussian integer arithmetic, no learned weights. Its 16 complex registers per field have integer sizes growing with stream length. It preserves a histogram, so equal-key records need further measurements to distinguish them. A direct four-bucket histogram has the same information.

Run python3 phase.py with the copied Run 111 ONE/release/ducklocal alongside it. Every word through length eight was stored with a cyclic two-bit label and queried on all three fields. All 1533 results matched separate direct counting (phase.log). The live menu lacks this specific Heisenberg feature accumulator, implemented using SAMcalc 3.0.0 HeisenbergGate and GaussianInt.

## A crossed retrieval experiment

Run python3 prepare.py then python3 check_scene.py to regenerate the eight catalog records and inspect both possible address policies. The fixture generator is outside the local peers. Each record has word, amber bit, blue bit. For every word, matching by R count or by ordered pairs gives exactly two candidates. One probe separates them. The useful probe ALWAYS reverses when the address field changes (fixture.log). Thus an incorrect route can still recover a correct final answer. The score counts routing separately.

Design proof. Take (a,c) with a,c in 0..3 of equal parity. On even pairs set the payload to (floor(a/2),floor(c/2)), swapping those positions on odd pairs. Holding one coordinate fixes its high bit and leaves the other free. Parity swaps which physical probe reads that free bit. For each parity and address type both menu permutations occur. Within each adjacent pair the question and menus stay fixed. Only the hidden record changes. With no measurement-dependent communication an observer choosing deterministically on that same input must miss one requested probe per pair. One bit telling which entropy is positive suffices, since the two candidates have equal prior mass.

Run python3 investigate.py NEW_TRIAL scene then python3 score.py NEW_TRIAL. From this peer directory on Linux with Python 3.12, set DI_MODEL and DI_RUNTIME as in ducklocal/inference.py if necessary. Each decision uses DI-002's frozen one-token interface in its own process. The new harness replaces the original one-role loop. The reader selects a field by language. SAMcalc queries the prewritten matrix. The host matches sorted probe frequencies to retained native probability inputs exactly and sends their certified intervals and keys to the observer. The model sees six-decimal displays and the original instruction, with no catalog, oracle, hidden word or previous model transcript. The observer selects a probe. The fixture returns its actual bit. Software filters the histogram and reports surviving pairs. This uses live session SLC measurements as a retained two-entry library. Reproduction with the saved library needs no running service. No model sees the scoring file.

## Two local roles completed seven of eight investigations

In the frozen crossed trial, Qwen chose the requested indexing rule 8/8 and the informative follow-up 7/8. This gave seven unique correct pairs. The unresolved case retained both compatible answers, including the true pair. In three of four adjacent matched pairs, changing the measured state switched the observer's decision correctly both ways. This exceeds the four-success ceiling of a fixed deterministic decision from question and menu alone on this balanced set. The observer can also be implemented as an exact entropy comparison. This trial measures whether the model can act on the handoff.

| Pair | Requested rule | Probe order | Correct probes | Chosen probes |
|---|---|---|---|---|
| 0,1 | ordered pairs | amber,blue | amber,blue | amber,blue |
| 2,3 | ordered pairs | blue,amber | blue,amber | amber,amber |
| 4,5 | R total | amber,blue | blue,amber | blue,amber |
| 6,7 | R total | blue,amber | amber,blue | amber,blue |

In trial/2 the observer had 0.693147 nats for blue and zero for amber, chose amber, and received 0, leaving (0,0) and (0,1). No retry or researcher correction occurred. The frozen harness, fixture and oracle are listed in freeze.sha256. The only model input at each step is in its own input.json. The outer harness owns memory, sensor access and answer rendering. This is a constructed investigation with eight records and two instruction forms. Exact menu text and observations matter.

The sixteen live local CPU calls used 1424 prompt tokens and 16 generated tokens in 94.44 seconds summed case wall time. trial.resources recorded the 3 CPU, 4294967296 byte scope with peak 4105920512 bytes after the run and zero OOM events. The separate per-child ru_maxrss maximum was 8555288 KiB. These are different accounting measures. The model and binary SHA-256, raw output, argv, time and token counts are in each call.json. The code calls the copied Run 111 Qwen3-8B-Q4_K_M llama-completion b11559 adapter directly, without launching nested Duck or giving model output shell authority.

## What changed the model decision?

Compare trial/2 and trial/7. The observer prompt from its second line onward is identical, down to the same order and decimal values. Only the original instruction differs. The observer chose zero-entropy amber in case 2 and informative blue in case 7. The two instruction forms were essential for routing, but carrying them into this follow-up affected the answer.

Run python3 ablate.py followed by python3 ablate_score.py in a copy with trial present and ablation absent. These were fresh, offline Qwen redecisions on retained measurements, separate from the original eight investigations. Removing the original instruction collapses the eight prompts to four distinct inputs. The checker matches each to both originals. Each row below used four calls, with choices in case order 0,1,2,3.

| Observer input | Chosen | Correct | Prompt tokens | Inference seconds |
|---|---|---:|---:|---:|
| Same decimals without original instruction | amber blue blue amber | 4 | 244 | 23.29 |
| Same shortened role with positive or zero | amber blue blue amber | 4 | 164 | 18.18 |
| Same shortened role with both values withheld | blue blue amber amber | 2 | 164 | 18.96 |
| Decimals and direct larger entropy question | amber blue blue amber | 4 | 224 | 19.65 |

The words and withheld versions have equal prompt token totals. The latter chose the second listed probe in every case. On the former, changing only the observation flipped the selected action under both menu orders. A practical separation follows here. Preserve the full original question and evidence in the archive. Deliver only the role-specific question and measurement to the observer. Positive versus zero is sufficient only on this support. The six-record example in this report has two positive entropies in both cases, so needs a richer reading or an explicit comparison.

## How much memory survives a measurement?

**The minimum linear state grows from 11 to 12 to 16 coordinates** for predicting every future central histogram when intermediate observations are absent, parity-only, or full mod-four readings. This counts real linear coordinates for arbitrary unnormalized ensembles, per payload, with exact linear readout. Counts may grow. This is distinct from bits for a single history. For one prefix, (b,c) has 16 possibilities and all are necessary since reading now and after R gives c and c+b. All are reachable since D generates b and the commutator generates the center, with inverses available as positive powers.

A concrete collision explains the change. Compare four unit-weight histories with b fixed and c ranging over all residues. Every common continuation leaves the central marginal uniform for any b. But condition on even c, then append R. For b=0 the histogram becomes (1,0,1,0). For b=1 it becomes (0,1,0,1). The old marginal memory cannot choose between disjoint predictions. For b=0 and b=2 even the parity-ready memory agrees. Condition on c=0 and append R to distinguish them.

### General rank law and proof

Take the same gate law modulo m≥2, with d dividing m and q=m/d. Admit arbitrary common suffixes chosen from prior answers, repeated intermediate observations c mod d, and a final full c histogram. Retain joint branch masses. Then the minimum dimension is

    N(m,d) = d² Σ_{k=0}^{q−1} q/gcd(k,q).

To see necessity, a suffix H(t,v,w) sends (b,c) to (b+v,c+w+bt). Even one initial observation and one suffix R^t give all joint histograms of (c mod d,c+tb mod m). Fourier transforming their bins spans characters exp(2πi(ub+zc)/m) at frequencies (u,z)=(tk,k+qj) mod m. Exactly the pairs satisfying gcd(z,q) dividing u occur. Necessity follows by reduction mod q. Conversely choose k congruent to z mod q with gcd(k,m)=gcd(z,q). For each prime power p^e exactly dividing m, let p^f exactly divide q. If z is nonzero modulo p^f its valuation there is fixed below f. Otherwise choose k congruent to p^f modulo p^e (zero for f=e). Combine by the Chinese remainder theorem. Now kt=u mod m is soluble. For each z there are m/gcd(z,q) first coordinates. Summing gives N. Distinct characters are orthogonal, and the conjugation-closed set has the same real dimension by real and imaginary pairing. Hence any linear encoding allowing these linear readouts needs at least N coordinates, including total mass.

Sufficiency follows by retaining these character sums. Appending H(t,v,w) pulls each frequency to (u+tz,z) with a known phase factor. Filtering by c mod d multiplies by an indicator whose Fourier support shifts z by multiples of q. Both preserve the set. The final histogram needs only (0,z), already present. This proves closure under arbitrary sequences of branch-dependent actions. A normalized probability can be calculated from nonzero branch mass afterward. The proof applies to mod-m extensions of the SAMcalc law. Executed gates use m=4.

### A runnable recurrent layer

For m=4 accumulate 1, two signs (−1)^(c+tb) for t=0,1, and real and imaginary parts of i^(c+tb) for t=0..3. Appending a symbol is a signed permutation. In stream.py, hist recovers bin r as

    [total + (−1)^r P0 + 2 Re(i^(−r) Z0)]/4.

Add one coordinate B=sum (−1)^b for the parity-ready layer. On receiving y multiply each history weight by (1+(−1)^(c+y))/2. For example P1 becomes (P1+(−1)^y B)/2 and Zt becomes (Zt+(−1)^y conjugate(Z_{−t}))/2. These fixed operations implement gating without replay. Empty branches yield zero vectors.

Run python3 stream.py and python3 parity.py. The eleven-coordinate version matched all 4096 pairs of SAMcalc gates and 64 weighted ensemble continuations. The twelve-coordinate layer matched direct history filtering at 4681 nodes of a depth-four tree including empty branches, with D,R,DR,RDD and both reports. The SLC independently computed exact ranks 11,12,16 on the corresponding single-observation matrices, keys THREE_RANK4, THREE_COND2, THREE_COND4. Generate matrices via python3 rank.py and python3 condition_rank.py. Saved returns are rank4.full.json, cond2.full.json, cond4.full.json. New native runs need fresh keys and updated dependencies. The dimension calculation explains exactly when an additional channel is required by a downstream observer.

## A single missing coordinate reverses the best next measurement

Take a six-record ensemble E_b. Include (b,c) at every c=0,1,2,3 and add (0,0),(2,2). Use b=0 or b=1 with unit weights and retain multiplicity. Both have *identical full central histograms after every common suffix*. The uniform part stays uniform, and the extra records are shared. All eleven coordinates match. The twelfth B is 6 or −2.

Give both peers the same report, c even, and ask which probe gives more entropy about the source record. Probe R reads c+b, and RR reads c+2b. A deterministic probe gives mutual information equal to its own entropy. The SLC returned the following certified values in nats, rounded for display.

| Ensemble | R histogram | H(R) | RR histogram | H(RR) | Best |
|---|---|---:|---|---:|---|
| E_0 | 3,0,1,0 | 0.562335 | 2,0,2,0 | 0.693147 | RR |
| E_1 | 2,1,0,1 | 1.039721 | 2,0,2,0 | 0.693147 | R |

The strict reversal is invisible to every unconditioned forecast. The twelfth activation alone repairs it. Run python3 reversal.py. The three live measurements are THREE_EVEN_A, THREE_EVEN_B, THREE_EVEN_BOTH, with exact intervals in A.json, B.json, BOTH.json and complete service receipts under measurements.

### Why the first searches missed it

twins.py compared R to RRR. Given parity y they always tie in entropy, since c+3b=2y−(c+b) modulo four is just a permutation. twin2.py compared R to RR for subsets through size eight. It also found no strict reversal. For distinct (b,c) and c even, any R value has at most two preimages, one for each possible c. With at least four survivors the largest R probability is at most 1/2, so entropy is at least ln 2. RR is binary. For three survivors R has entropy at least H(2/3,1/3), the binary maximum with three records. With two survivors the issue is whether another ensemble can reverse that comparison.

### Six records are necessary for strict reversal

Assume two equally sized unit-weight multisets give equal unconditioned central histograms for every suffix. They have the same even mass m and identical even-conditioned RR counts since RR preserves parity. Their even-conditioned R count difference has form (a,−a,a,−a). Indeed unconditioned R equality means the odd-conditioned difference is its negative. RRR on even and odd reports permutes R by reflection about 0 and 1 respectively. Thus RRR equality forces periodicity by two, and total difference is zero. If a is nonzero each parity class has at least two records in each multiset. When m=2 the R counts on either side split equally, preventing reversal. When m=3, both R counts contain at least two nonempty bins, so neither can have less entropy than the largest possible binary RR entropy. When a=0 both agree. Hence strict reversal requires m≥4 plus at least two odd records, and the six-record example attains it. This also finishes the distinct-state obstruction. The numerical searches were diagnostic. The proof covers arbitrary sizes.

## When should a noisy observation change the choice?

The same six records give an exact threshold. Suppose each source record is equally likely and a symmetric parity sensor reports even. Let q∈[1/2,1] be its probability of reporting the true parity, independent of the record given parity. Four of six records are even, hence their posterior mass p is 2q/(1+q). The parity-ready layer combines the two filtered states with weights q and 1−q. Any q above 1/2 still requires the parity-ready linear coordinates if the complete weighted posteriors for both sensor outcomes are requested. Indeed the 2×2 binary mixing matrix has determinant 2q−1, so the original two branches can be recovered. At 1/2 both reports are redundant.

Let h denote binary entropy in nats. In both ensembles RR has entropy ln 2+h(p). For E_0 the R distribution is (3p/4,(1−p)/2,p/4,(1−p)/2), so its deficit relative to RR is p[ln 2−h(1/4)]>0. For E_1 it is (1/2,p/4,(1−p)/2,p/4). Therefore

    H(R) − H(RR) = [p ln 2 − h(p)]/2.

The bracket increases strictly on [2/3,1] and changes sign once. SLC program THREE_NOISE computed 17 entropy certificates at 192 bits. Exact rational interval comparison puts the switch strictly between **q=0.629869383728 and 0.629869383729**. The gains at those endpoints are approximately −2.36705×10^−13 and +4.85286×10^−13 nats. At q=1/2 both ensembles agree. At 0.6 RR wins both. At 0.7 the optimal choices already differ. Run python3 verify_noise.py for the retained comparison.

### A precision loss at the model interface

The same six-decimal display used successfully for the main trials renders all four near-threshold numbers as 1.228886. Even a perfect reader could not decide which side of the switch it saw from those prompts. display.py rounds both rational endpoints until the readings are individually stable and mutually distinct. It needs 12 decimal places at the lower reliability and 13 at the upper. Alternatively subtract the shared midpoint of both interval centers and express the two results in piconats. They are (−0.118352,+0.118352) and (+0.242643,−0.242643). This common positive rescaling and translation preserves ordering. The formatter rejected a local touching-interval example as unresolved. It is a separate implementation from the frozen main trials.

## Live precision comparison

Six fresh one-token calls to the offline observer received only previously certified entropy displays. At q=0.629869383728 the absolute prompt showed amber 1.228886046276 and blue 1.228886046277 nats. Qwen chose blue. At q=0.629869383729 the display showed amber 1.2288860462763 and blue 1.2288860462758. Qwen chose amber. Centered piconats produced the same two correct actions. Six-decimal prompts were identical and gave amber twice, one correct. This is a paired decision result. Qwen saw the displayed measurements, and the SLC calculated the certified differences. Absolute prompt precision also changed between cases. The centered prompts held decimal places constant. See precision_scores.log. Run python3 -B precision_trial.py NEW_FOLDER absolute offset coarse for the comparison. These six calls used 378+6 tokens in 34.05 summed inference seconds.

## Exact bit costs for a changing research question

For N=6, the forecast, parity-ready and full memories have respectively 39440, 39572 and 54264 distinguishable states. They each fit into a 16-bit label from scratch. Yet **one extra bit is both necessary and sufficient to upgrade an already transmitted forecast to parity-ready memory**. A full table given a parity-ready state can require eight labels. A direct upgrade from the forecast to the full table can require fourteen. The distinction is between choosing an initial encoding and extending one a peer already holds.

The exact proofs and working codec are in census.md, patch.py and direct.py. For a fixed public N of unit-weight (b,c) records, form four 2×2 tables. Index blocks by the low bits of c and c+b mod 4, rows and columns by their respective high bits. A full observation then R recovers both coordinates. A parity observation then R supplies column margins. Current and RR high-bit contrasts supply the sum and signed difference of row contrasts since 2b flips the high bit just when low bits differ. Margins suffice for arbitrary parity continuations because even R powers depend only on row and block, odd powers on column and block, and all parity tests on block alone.

With eleven forecasts fixed, changing B by eight adds one to each row and column margin entry of each diagonal block and subtracts one from off-diagonal entries. This follows by expanding the R histogram after the parity update above. In particular the phase-zero bin after even and R equals (N+P0+P1+B+2 Re(Z1+Z3))/8. Its integrality fixes B modulo eight. Send floor((B+N)/8), costing floor(N/4)+1 labels at worst. Uniform four-phase blocks with b=0 or 1 attain this bound by changing B by eight per switch. Conversely every such feasible checkerboard shift preserves forecasts by cancellation across blocks.

A block with n records has (n+1)^2 margin options, generating function G=(1+z)/(1−z)^3. The state counts are coefficients of z^N in (1−z^4)G^4, G^4 and (1−z)^(−16) respectively. The first factor selects the unique representative that can no longer decrement both diagonal blocks. Every other representative corresponds to arbitrary margins at N−4 by removing one from each diagonal margin entry.

Within a block the upper left cell has 1+minimum margin choices. The sum of four minima is at most T=floor(N/2). Balancing them attains maximum product (s+1)^(4−r)(s+2)^r when T=4s+r. For a direct refinement sum over checkerboard shifts. The sum t of diagonal minima changes by two. Balancing each pair gives bound F(t)F(T−t), F(t)=floor((t+2)^2/4). The even t sum dominates the odd one since the alternating convolution has generating function (1−z²)^(−4), obtained by multiplying the series for F at z and −z. Start both diagonal minima at zero and split T evenly as possible off diagonal. Equal margins within blocks, with any odd leftover record added to the first diagonal block, attain all even terms. Thus the direct maximum is the sum over even 0≤t≤T. The sender must retain the information needed for refinement.

python3 patch.py exhausted all 0–6 record multisets (patch.csv). python3 direct.py checked worst-case witnesses N=0..64, every code on these witnesses through 16 and first, middle and last thereafter (direct.log).

## A bit string the peer can actually send

For the two six-record ensembles, the complete forecast serializes to **0110101101011110** in both cases. An extension bit 1 for E_0 or 0 for E_1 restores the correct parity-ready state. Encoding that state directly instead would use rank 38261 or 27561. This serialization is an implementation of the refinement proof. The live runs exchanged the eleven forecast integers plus the optional bit, keeping the full human-readable records in the archive.

Use python3 codec.py and python3 fastcodec.py. At public N, put diagonal blocks first and rank the margin arrays lexicographically by block total, first row and first column. Forecast arrays are first shifted to the canonical representative. Count eligible completions with G^k, subtracting the all-positive diagonal interiors when still necessary. Inverting by consecutive rank intervals is exact because each next symbol partitions the same set of completions. All label indices through N=6 round-tripped, plus four indices per mode at N=24,256,4096. Widths at 4096 records are 105 forecast bits and 111 parity-ready bits.

The faster implementation replaces the linear scan of candidate block sizes by two binary searches per block. For sizes at least q the single-block generating series is z^q[G+2q/(1−z)^2+q²/(1−z)]. Multiply by G^(k−1) and subtract from G^k for the cumulative rank. Excluding positive diagonal interiors shifts remaining N by twice the number of those blocks and q by two. The fixed-degree coefficient formulas use a constant number of arithmetic operations per comparison, hence O(log(N+2)) arithmetic operations per decode with growing integer widths. Cumulative counts matched direct sums through 31. Four rank tests in each mode at each of N=6,256,4096,10^12,10^50,10^100 passed. The last total required 3307 and 3633 bits respectively. These are symbolic multiplicities, with no expansion to individual records.

### Standalone wire demonstration

With the two examples already sent, the observer needs only public N=6, the forecast bits and the optional extension and parity.

    python3 -B wire.py send source_live/0/fixture.json
    python3 -B wire.py send source_live/1/fixture.json
    python3 -B wire.py receive 6 0110101101011110
    python3 -B wire.py receive 6 0110101101011110 --extension 1 --parity 0
    python3 -B wire.py receive 6 0110101101011110 --extension 0 --parity 0

Without a report the R bins are (3,1,1,1). Extension 1 with an even report gives (3,0,1,0). Extension 0 gives (2,1,0,1). wire_check.py recovered both probe histograms unconditioned and after either parity for the eight source trials and eight additional fixtures. It rejected an invalid width, an unused label and an impossible observation. A valid alternate bit can describe a different source, so the format assumes an authentic sender.

## Choosing an action costs less than reconstructing a forecast

Suppose the observer already has all unconditioned forecasts. Before a parity report arrives, how much more must the sender communicate for the observer to choose an entropy-maximizing central probe after either parity? Allow all R powers 0,1,2,3, with ties settled at the least exponent. These exhaust all suffix entropies since a constant phase shift permutes bins. Assume a feasible report and unit records. **Two bits are sufficient and necessary in the worst case.**

After parity p, the two even probes have known histograms because both have low bit p. Restrict their prior histograms accordingly. The two odd probes tie by reflection. Thus for each parity one bit selects the better of the known even winner and exponent one, with the stated tie rule. To see sharpness, take 132 records and use the four blocks in the memory census. For h=1,…,6 and parity p set t=h−p. In block j=p set column totals (51+t,t) and high-row count 22+t. In the other block use column totals (6−t,9−t) and high-row count 8−t. Fill by any table with these margins. Every increment of h is a checkerboard shift, so all forecasts agree.

After either report, even powers 0 and 2 have nonzero counts (36,30) and (37,29) respectively. R has counts (51+t,6−t,t,9−t) up to permutation. At total 66, maximizing entropy is exactly minimizing product of n^n across bins, with empty factor one. Substituting t=0,…,6 shows R beats the best even probe precisely at t=1,2. Thus h=1,2,3,4 give decision pairs (1,0),(1,1),(0,1),(0,0) for even and odd reports. All four must be distinguished before the report. This is also a nonmonotone response to a single changing activation. Run python3 policy.py (policy.log).

The first design actions.py used 145 records per branch. Thresholds from binary counts (79,66) and (81,64) gave only three distinct pairs each under the same tie rule. It exposed an exact entropy tie between (108,1,4,32) and (81,64) despite different support sizes. The respective count products equal 2^384 3^324. A bounded search for two consecutive strict wins between losses led to the 66-record branch above.

## Six policies behind the same forecast

Allow any common suffixes before and between parity reports, positive mass on every (b,c) and one final entropy-maximizing central probe. Resolve ties by fixed effective exponent order. A sender with the true state has to specify a policy before knowing which suffixes and reports the observer will receive. **Given the shared eleven forecasts, exactly six messages suffice in the worst case.** Thus three fixed bits cover every such continuation. With only an initial parity report the bound was four messages.

Write p,j for the low bits of c,c+b. Every report reveals one of these after removing known offsets. No report requires no patch. If both have arrived, the observer knows the block. Its row and column contrasts r,s are already fixed by the forecasts, and the smaller absolute contrast selects the higher entropy independently of block size. Only the four single-report branches require attention.

On p, even powers have known binary histograms, and odd powers tie with one another. The j case exchanges rows and columns and swaps these roles. In a p branch with incident blocks i,k and total N, the better known binary histogram has largest bin M=(N+||r_i|−|r_k||)/2. A four-bin competitor with all entries positive can tie or lose only if its largest bin L exceeds M. For L≤N/2 its entropy exceeds ln 2, otherwise its entropy exceeds the binary entropy of L/N by splitting the remaining mass. If block i supplies L=(n_i+|s_i|)/2, then |s_i|>n_k+||r_i|−|r_k||≥max(|r_i|,|r_k|). Hence a globally maximal absolute row contrast fixes its own p branch, and a globally maximal column contrast fixes its j branch. At most three decisions vary.

Within a branch the competing probabilities are affine in the missing checkerboard shift. Concavity of entropy makes the winning region an interval. Each of three bits can flip twice. Six flips end where they began, so there are at most six distinct patterns. This also applies to a fixed choice of tie endpoints. A sorted list of feasible patterns gives a shared codebook.

The sharpness example uses these block triples (total, first row, first column) in 00,01,10,11 order.

    12500000000 11524511727 12443593738
     2500000000  2479834579  2169566959
      100000000    50000000    50000000
      500000000   361772500   493721152

For l=−3,…,3 add l times (2000000,1000000,1000000) on the diagonal and subtract it elsewhere. Fill the upper left cell with the floor of the midpoint of its feasible interval. All seven tables share one forecast. In branch order p=0,j=1,p=1,j=0 with 1 selecting the four-bin competitor, the patterns are **0001, 0011, 0111, 1111, 1101, 1001, 0001**. SLC job THREE_POLICY6 computed 34 certified entropy bounds in one program. python3 verify_branch.py compares their exact interval endpoints. Design used numerical peak placement in tune.py. The proof uses only the integer tables and certified comparisons in branch_inputs.json and branch.full.json. See policy6.md.

### Executable three-bit policy

Run python3 policycode.py. The shared sorted patterns give labels 000,001,010,101,100,011,000 in witness order. The receiver translates reports through actual SAMcalc suffixes, chooses an effective exponent and subtracts the current suffix exponent. With both report types, its block actions are 0,1,0,0 for all seven sources in 00,01,10,11 order, directly checked against all 28 table blocks. Contradictory repeated parity reports are rejected locally. The book is for this shared forecast.

## Linear memory still needs twelve channels for the action alone

With arbitrary strictly positive real masses on (b,c), a linear encoder before the parity report and an arbitrary decoder after it, even selecting the unique entropy winner among exponents 0,1,2 requires rank twelve. A known total lowers this to eleven. The proof uses a decision-boundary argument also explored for signed products in TWO/decision.md. See decisions.md and the SLC rank certificate THREE_DECISION12.

On each parity p take four masses P for c+b and two contrasts A,D (low minus high counts of the high bit) for c and c+2b. At unit branch mass the feasible interior has |A+D|<2L, |A−D|<2(1−L) where L sums P bins of parity p. These are just the two block row bounds, and positive margins admit positive tables. The three entropies are h((1−A)/2), H(P), h((1−D)/2), with h binary entropy.

Along any kernel vector all first derivatives of a two-way winning tie difference must vanish, since otherwise opposite small perturbations have identical code and opposite strict winners. Use permutations P=(61,1,1,1)/64, with H(P)<ln 2 by 61^61>32^64. Ties at small nonzero A and D=±A force δA=δD=0. Next choose r<1/2 with h(r)=H(P). Splitting the two parity bins gives r>2/64. Set A=1−2r. Take D slightly larger in magnitude than A, positive if L=62/64 and negative otherwise. This is interior and ties 0 and 1 above 2. Differentiating M H(P/M)−M h((1−A/M)/2) at M=sum P=1 gives entries −ln P_i + ln(r(1−r))/2. All four permutations span since the exceptional entry differs by −ln 61 and the sum is positive by [r(1−r)]²>61/64⁴. Thus δP=0. Applying this to both parity branches forces all twelve linear features. The same proof on the fixed-mass tangent space removes one dimension. The recurrent layer attains the bound.

## The exact cost of remembering enough to act tomorrow

**A deterministic stream processor that only chooses the best probe still needs the entire parity-ready information if more unit records may arrive.** At public length N its minimum number of states is exactly the coefficient of z^N in (1+z)^4/(1−z)^12. This holds for nonlinear, order-sensitive encoders with arbitrary decoders and no obligation to report counts or decide ties. The state includes anything available to future decisions. The question may arrive after an arbitrary further stream of unit records, with c parity supplied then. It asks for the unique highest entropy among c, c+b and c+2b when unique. Record arrivals here differ from appending the same suffix to existing words.

A concrete separation in continuation.log uses all phases at either b=0 or b=1 plus four copies of (0,0), one (1,0) and one (2,2). Both sources have identical forecasts and uniquely prefer R on even parity. Add one (2,2) to both. One now prefers RR, the other R. A patch conveying only today's decision can lose tomorrow's answer.

**Proof.** The four tables' margins suffice and update by unit increments. For necessity take two prefix counts x,y differing on these margins. Use the six coordinates P,A,D per parity from the linear proof. Smooth winning tie gradients span every branch coordinate even when restricted to the following family. Permute P=(60,2,1,1)/64. Its entropy is below ln 2 by 60^60·2²>32^64. Set h(r)=H(P) with r<1/2. Splitting both parity groups implies r>min(L,1−L). Take A=±(1−2r) and D of slightly larger absolute value, same sign as A when L>1/2, opposite otherwise. The strict block inequalities hold. This ties exponents zero and one above two. Exchange A and D for the other tie. The gradient of the mass-weighted difference has P entries −ln P_i+ln(r(1−r))/2 and contrast coefficient ln((1+A)/(1−A))/2 or the D analogue. Reversing signs isolates each contrast. Permuting P spans the other four directions by transpositions and positive sum since [r(1−r)]²>(2·62/64²)²>120/64⁴.

Choose such a gradient g with d=g·(x−y) nonzero at a strictly positive tie w. Integer exchanges between any two P bins keeping the tied even reading fixed are possible because that reading and c+b determine one state. These exchanges include increments ln 60 and ln 2. Their ratio is irrational, so by pigeonholing multiples modulo one an integer exchange combination v satisfies 0<g·v<|d|/4.

Round T w−(x+y)/2 componentwise with error e. Add k v, k nearest to −g·e/(g·v), making |g·(e+kv)|<|d|/8. Both e and k remain bounded as T grows, so this gives nonnegative integer counts for a common future stream. Append these records in identical order. Dividing by T, the extended sources equal w+[e+kv±(x−y)/2]/T. Their entropy differences have opposite strict signs for large T by Taylor expansion with uniformly bounded second-order remainder. The third option stays inferior. Hence the two prefixes must have distinct states. One prefix per margin array gives the bound. See streaming.md for the expanded argument.

## Execution notes

The tool inventory is the installed 254-operation menu. The GEN5 contract supplies classical entropy on exact probability inputs, and MODULAR.md supplies GEN3_COMPLEX_RANK on exact matrices. The service used Duck 2.3.5, core 0.11.3, Run 112 campaign 20261227T143711Z. The alternative decimal redecision draft redecide.py was never run. The first local receipt counter iterated dictionary keys and failed while printing status. audit.py corrects that display bug. All 61 native tasks completed, with no declared controls or control_outcome fields. receipts.json maps each key to the actual submission and full return. Local controls, such as withholding a reading or presenting a contradictory parity, have no engine verdict. No local Qwen call was used to derive the theorems or the fixtures.

Across all batches, 86 local calls produced 86 decision tokens from 5746 prompt tokens. Summed inference time was 514.8433 seconds. model_calls.json lists the underlying call files. Wall times quoted per investigation include case-specific work outside inference. Timings vary with concurrent host and native service traffic. The native total comprises 55 individual GEN5_ENTROPY tasks, four GEN3_COMPLEX_RANK tasks and two programs containing 34 and 17 entropy calls. All local paths here are relative to the THREE peer folder unless otherwise specified. README.md names the portable subset. The installed weights, inference runtime, controller and native engine remain external.

## Portable archive check

PhaseMemory.zip contains 960 files plus SHA256SUMS. Its SHA-256 is `ca12b7ce917d4c9780925a1b2c0830ce84a6b505b83f5e6eedcdccd89fc8a4d1`. A fresh extraction passed the internal hash checks, the two-case replay, a wire decode, the SLC policy comparison and the full transfer replay. The latter reproduced the original 6/8 complete chains with zero new model calls. The reproducible record includes the missed decisions. See package_check.log. The enclosed report precedes this external archive check.

## Remaining question

The tested observer comparison used typed entropy displays and bounded menus. The reader's source attribution still failed on a fresh wording, and positive support cannot always expose that error. The direct next experiment is to have the local peer explicitly ask for source confirmation only when competing assignments predict different probes and the current evidence leaves both assignments possible. This run left that intervention untested.
