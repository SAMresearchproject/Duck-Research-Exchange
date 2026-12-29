# FOUR · Answering a question before the hidden word is known

**The test result suggests strong contact with the concept.** Two local roles used a signed SLC measurement to decide when the question was already answered, even though every individual trit in the source remained ambiguous. In the four-case weighted retest they stopped exactly twice and requested the resolving measurement exactly twice. All four totals were correct. In a separate eight-case ordinal trial every requested position, measurement budget and answer matched. The portable demonstration is TritRelay.tar.gz.

## A question to try

> Find the total for a seven-trit word. Count trit 1 twice and trit 3 once. Read again only if needed.

The trusted host held a hidden word. The first frozen Qwen process interpreted which place counted twice. The SLC measured a signed gain. A second local role received a separate record with the original instruction, requested position, gain and evidence key. SAMcalc recovered all compatible words and computed their requested totals. A fresh Qwen process got only the equality question for those two totals. Its Y or N token made the host stop or call the SLC again. On a second call the host used a higher-scale probe and SAMcalc recovered the unique word. The host rendered a typed answer, keeping ambiguity explicit if a premature stop left different totals.

| Count twice | First gain | Compatible totals | Receiver | Answer | Evidence |
|---|---:|---|---|---:|---|
| first | −1953749/2 | 1, 1 | stop | 1 | FOUR_Y_0 |
| first | −1951197/2 | 2, −1 | read again | 2 | FOUR_Y_1, FOUR_Y_1_P |
| third | −1953749/2 | 2, −1 | read again | 2 | FOUR_Y_2, FOUR_Y_2_P |
| third | −1951197/2 | 1, 1 | stop | 1 | FOUR_Y_3 |

Holding the instruction fixed and changing the hidden word changed the decision. Holding the gain fixed and exchanging the positions in the instruction also changed it. The two instructions contain the same words. For either initial gain every coordinate takes two different values. The fixed total comes from how the changes in two trits cancel. The live retest involved eight one-token decisions, 380 prompt tokens, six SLC measurements and 46.27 seconds overall.

The working division of labor came from a recorded failure. Asking which digit counted twice yielded 3 on all eight original weighted trials (FOUR_X), including all reversed digit grammars. The equality choice was right 8/8 given that selection. The whole task succeeded 4/8. On the first four cases I changed the reader to ask whether trit 1 counted twice. The reader responded Y Y N N. The receiver responded Y N N Y. These were new calls and readings on the same four inputs, with no intervention during execution. The repair has not been run on the second four weighted cases. The outer researcher authored the fixtures, chose prompt formats and wrote the exact policy mapping. The software knows what to do with an equality verdict. The model never sees the hidden word or the evaluation answers.

## Position requests and the effect of a compact prompt

For “Please recover the middle trit of this seven-trit message. Spend a second measurement only if necessary for my answer,” first gain −1951521/2 left possible answers 0 and 1. The receiver requested another measurement and recovered 1. At −1951685/2 both possibilities gave 0 and it stopped. Asking for the next-to-last trit reversed the required actions. With direct position and equality questions, all four matched pairs switched correctly across eight cases (FOUR_D, 16 calls, 832 prompt tokens, 12 live SLC measurements). The same inputs previously gave only 2/8 complete outcomes with longer action menus (FOUR_I). Both the presentation and the allocation of the decision to software changed. A pilot used six new calls on saved observations before the live retest. No weight updates occurred.

The ordinal and initial weighted batches together took 160.08 seconds with independent case waits overlapped and only one model call at a time. One generated letter or digit per call, CPU-only Qwen3-8B-Q4_K_M, llama.cpp b11559 and SAMcalc 3.0 were used throughout. The per-batch ledgers retain timings, tokens and evidence. Their case times overlap and cannot be summed for elapsed wall time. After both batches finished, an invalid variable name in the weighted scorer caused a NameError. Only the scorer was corrected and run again on saved files. The model calls and measurements were retained as executed.

The four-bit handoff also ran with fresh local model calls and the standalone SAMcalc meter. Packets 11 and 13 in place of gain led to stop at 1 and read again for 2 (FOUR_PACKET, four calls, 23.83 s). Four fresh ordinal requests using “fourth” and “penultimate” with a local meter returned all four correct positions, budgets and values including negative trits (FOUR_LOCAL, eight calls, 40.14 s). These local calls require the existing weights and runtime. The exact SLC receipts belong to the live batches.

## Reproduce

Copy TritRelay.tar.gz from FOUR to an empty directory and run the following there.

    tar -xzf TritRelay.tar.gz
    cd TritRelay
    sha256sum -c demo.sha256
    python3 -I -B demo.py replay FOUR_Y/0
    python3 -I -B demo.py replay FOUR_Y/1
    python3 -I -B ordinal_replay.py

All 411 archived manifest entries matched in a clean extraction. These commands use recorded evidence without inference. To make fresh offline calls with the existing weights and runtime, set DI_MODEL and DI_RUNTIME as described in TRY.md and use a new folder.

    python3 -I -B demo.py local study1 'Find the total for a seven-trit word. Count trit 1 twice and trit 3 once. Read again only if needed.' --word=0++0000 --packet

Use --word=+00000- with a new folder for the other branch. The weighted demonstration accepts one of two doubled positions. The ordinal application supports first, middle and next-to-last. The menus force one of their available responses. The trials bypass the original single-peer launcher. The DI-002 adapter and SAMcalc are run directly with separate model invocations. The portable native adapter requires an active authorized engine and a host-supplied native_returns path. Original code provenance is Run 111, duck_run_20261227T131925Z, peers/ONE/release/ducklocal. Run 112 session 20261227T143711Z contains all trial records.

## A memory law behind the two decisions

The same weighted questions led to a second discovery. A single work gain can be ambiguous even among six histories. **The second difference of three successive centered gains identifies the complete balanced word, and the corrected reading preserves every prefix.** It cancels an arbitrary common affine drift in these readings.

Use a growing word, adding one trit at each step. The work probe at length n has coefficients x_j=3^j c_(n−1−j) with c₀=c₁=1 and c_(k+2)=2c_(k+1)−9c_k. For unit supports write L_n=2g_n+|x|²=h_n−2A_n, where g_n is SLC gain, h_n counts occupied trits and A_n=x·w is the SAMcalc work integer. Let b,d be the next two trits and P=3^n.

For n≥1 the first difference D=L_(n+1)−L_n remembers everything except the last trit of the old word. Indeed e_k=(c_k−c_(k+1))/8 has e₀=0, e₁=1 and the same recurrence, hence all later terms are units modulo three. Then

    D=b²−2Pb+16 Σ_(j=0)^(n−2) 3^j e_(n−1−j) w_j.

With calibrated readings D mod 8 distinguishes the three choices of b. Subtract that contribution, divide by 16 and decode the earlier places by successive reductions modulo three. The absent trit has three possible values. One prior difference modulo eight supplies exactly that symbol.

Now c_(k+2)−2c_(k+1)+c_k=−8c_k. Taking another difference gives

    H=L_(n+2)−2L_(n+1)+L_n=16A_n+δ+2P(b−3d),    δ=d²−b².

The drift cancels and H≡−δ modulo four, since the last term contributes two modulo four exactly when one new trit is occupied. Thus H fixes δ in {−1,0,1}. Send

    U=((H−δ)/2) mod 3^(n+2) = (8A_n+3^n b−3^(n+1) d) mod 3^(n+2).

Every coefficient is its place value times a unit modulo three. The first position at which two words disagree is therefore the first ternary place where their packets disagree. The map is bijective on exactly 3^(n+2) states, the counting minimum for unrestricted words. This is a ternary isometry. For 0≤r≤n+2, U modulo 3^r alone recovers the first r trits. CURVATURE.md details the inversion and a direct raw modulus of 20P. All words of lengths 2 through 11 passed local checks. With saved live readings the two 29-trit examples gave U=58966149857420 and 26518448571415. Every prefix was recovered on replay.

**The 108-position wheel returns.** For three places H modulo 4·3³=108 suffices, because this determines δ and then U modulo 27. For the two seven-trit questions above, 108 is the least positive modulus applied directly to H that works, even for either weighted score alone. Exhaustive grouping supplied one counterexample for each smaller modulus for each task. The corrected packet and arbitrary question-specific codes are distinct channels.

New SLC measurements of the five- and six-trit prefixes, paired with the retained seven-trit measurements, gave H=−2112 and 1731. The residues 48 and 3 modulo 108 decoded to (0,1,1) and (1,0,0). These three-place prefixes recovered all four answers in the table. This was a retrospective alternative using two additional prefix measurements per word. The original live roles used the resolving probe described below.

Try the arithmetic alone in the archive. The example sends width 7 and residue 257 despite the imposed offset and slope. Only the packet goes to the decoder.

    python3 -I -B memory.py encode --word=-+0+00- --offset=11/5 --slope=-3/7 > packet.json
    python3 -I -B memory.py decode packet.json --prefix 4

## Signed gain and direction

The live SLC returned gain −24 for (3,4) and (4,3), both of energy 25 (FOUR_CAL, cal.json). At unit supports the signed parent has energy |x−y|²/2, so gain over x is (|y|²−|x|²)/2 − x·y. Equal lengths remove the first term. Negating y reverses gain, leaving both input energies unchanged. This gives two hidden situations that demand opposite follow-ups for the same instruction when the dot product is nonzero.

The installed menu was recovered through the installation's CURRENT_REVISION/capability_menu.py --context Duck and ./sam duck capabilities after the workspace wrapper referenced an absent script. The contract is CURRENT_REVISION/engines/SLC/CAPABILITIES.md and gen3/capabilities/native/signed_energy.hpp under the same SLC directory.

## Handoff design for Gaussian readings

In the first design the second reading (4,3) became (4,−3) under conjugation. That is perpendicular to (3,4). FOUR_TIE returned zero gain and positive_gain=false, the same Boolean as FOUR_CAL. The bridge checks zero first. The paired cases instead use x=(2+i)² and y=±(3+4i), with gains ∓25 unchanged and ±7 after conjugation. In each pair the identical question calls for opposite actions. With equiprobable signs, any fixed decision from the instruction and energies alone attains at most one success per pair. One bit suffices given the goal and correct initial transformation, by the gain identity. Ties permit either sign.

The outer researcher supplies four ordinary instructions and hidden inputs. The Run 111 DI-002 inference adapter starts a fresh local model process for each role. The observer chooses a transformation. SAMcalc constructs the operands, the live service measures gain, and the host transmits the original question, a polarity word and evidence key. The receiver sees the question and word with the reversal rule, without coordinates, transcript or key. Its action sets the actual second operand for a fresh native call. This uses the DI-002 components directly outside the nested Duck launcher.

## Live Gaussian decisions and controls

FOUR_R followed the paired design above. The observer chose 6/8 correct transformations. The receiver chose 4/8 correct actions given the actual measurement, and no pair switched its action with polarity. Three complete cases matched. Menu reversal with fresh inference on all eight retained measurements changed six actions and still scored 4/8. Withholding the measurement in one member per pair produced zero selections of insufficient information out of four. The model always chose a physical action. The original 16 decisions and 16 native calls took 97.98 s. Including 12 control decisions the adapter recorded 28 calls, 2189 prompt tokens, 28 generated tokens and 161.69 s inference. No manual intervention occurred during the batch. The mathematical sufficiency of the polarity bit and the model's use of it are separate findings.

## A single bit can outperform the complete scalar reading

With unequal energies the gain need not reverse. At x=(3,4), y=±(11,0) gives 15 and 81, y=±(1,0) gives −15 and −9, and y=±(4,−3) gives two zeros (FOUR_OFF0_0 through FOUR_OFF2_1). More decisively, the live SLC produced this collision.

| y | gain | gain after negation | centered twice | maximize |
|---|---:|---:|---:|---|
| (13,4) | 25 | 135 | −110 | negate |
| (−7,4) | 25 | 15 | 10 | keep |

The entire first gain and x coincide. A receiver given those and the same instruction must make the same deterministic decision on both. A sender with input energies can instead transmit the sign of C = 2 gain − |y|² + |x|² = −2 x·y. This equals gain(y)−gain(−y). Positive means keep for maximization, negative means negate, with the reverse policy for minimization. At zero either works. The one bit comes from the richer local record. It cannot be extracted from gain alone. Reproduce in a new live workspace using python3 -I -B collision.py and python3 -I -B offset.py with fresh keys. The second live reading checks the decision and is unnecessary for predicting it.

For arbitrary positive supports a,b the same comparison is 2 gain + 2b|x|²/[a(a+b)] − 2|y|²/(a+b) = −4 x·y/(a+b), by expanding |x−y|²/(a+b)−|x|²/a. Thus the binary optimal action is invariant under independent changes of positive support.

## Four possible turns

For Gaussian x,y let X,Y be their squared lengths. Suppose a receiver gets X,Y and exact gain through a meter that can rotate y by powers of i. Let c,d be twice the centered gains at turns 0 and 1. The four scores after removing a common offset and scaling by two are c,d,−c,−d. Dot and determinant give c²+d²=4XY. If 2c²>4XY the sign of c alone selects turn 0 or 2. Otherwise the sign of d distinguishes the remaining options, including the complete maximizing set on equality. A zero vector gives all four. For positive XY the two orientations y=(4,−3) and its negative at x=(3,4) have the same first reading and opposite best turns. Thus two readings can be necessary.

With eight pairs the live scalar planner requested 13 gain measurements. A list-order assertion stopped the eighth case after its two measurements. The first seven are in turns.txt. The unsorted last pair was [2,1], while the canonical order is [1,2]. Replaying the same 13 returns with sorted ties matched exhaustive SAMcalc squared distances on 8/8, including two ties. See turns_first.py, turns.py, replay.py and replay.txt. The meter host knows both coordinates. The planner receives only lengths and requested scalar values.

## Exact recovery from a single scalar at a sharp radius

For a known nonzero Gaussian integer x, integrality of y can resolve signs without another reading. Write Jx=ix, h=x·y=(Y−X)/2−gain, k=Jx·y. Then k²=XY−h². Retain each of the at most two signs giving integral y=(hx+kJx)/X. This is a complete inversion, since both coordinates in an orthogonal basis are fixed by h,k. The receiver uses the known probe, squared radius and measured gain only.

**First ambiguity theorem.** For primitive integer x of squared length X, the first Y allowing two distinct points with the same gain is X for odd X and X/2 for even X. Indeed a collision gives integral sum parallel to x and integral difference parallel to Jx, hence sum=m x and difference=n Jx with m,n integers and n nonzero. The common Y is X(m²+n²)/4. Opposite parities of x's components force m,n even, so the minimum is X attained by ±Jx. Both components odd require m,n of equal parity, with minimum X/2 attained by (x±Jx)/2. Scaling x by a nonzero integer preserves the collision relation at fixed Y. For a nonzero Gaussian integer probe with squared length at most B the first ambiguity is at most B, attained when B itself has a primitive odd-norm representative.

As a finite independent check, lattice.py grouped every point Y≤X by squared radius and doubled gain for x=(n,1), 1≤n≤40, then compared the complete groups to the inverse and first boundary. At n=40, 5033 points gave 5032 groups. Live x=(20,1) separated the Run 111 THREE q=360 witness (−18,6) and (18,−6) at gains 667/2 and −749/2. At q=401 both ±Jx returned 0 and both survived. One extra Jx reading gave ∓401 and selected the unique point (exhibit.txt). This uses an exact signed scalar with known radius, a different measurement contract from Run 111's modular sensors.

## The radius can disappear too

**A single exact signed gain suffices to reconstruct any Gaussian integer in a public disk without transmitting its squared radius.** The sensor is a chosen Gaussian probe of magnitude Θ(B) for a disk of squared radius B. That order is necessary for one fixed Gaussian integer probe. The mathematical input includes the disk bound, unit supports and exact scalar precision. The instrument host retains the hidden coordinates. The receiver gets the scalar and bound.

Write r=ceil(sqrt B)≥1 and x=(2r²+1,r)=(a,b). For y=(u,v), form L=2g+|x|²=Y−2au−2bv. Since −r²≤Y−2bv≤3r² by completing the square and using the disk, recover

    u=floor((3r²−L)/(2a)),  v=r−sqrt(L+2au−u²+r²).

For necessity, let R=sqrt B≥8 and suppose |x|≤B/4. At |x|≤R−1 the pair x±(1,0) collides. Otherwise take q=floor(R/√2), round x/q componentwise to w, and put m=x−qw. Then w≠0 and |m|+|w|≤q/√2+B/(4q)+1/√2<R. Indeed for t=q/R in [1/√2−1/8,1/√2] the convex t/√2+1/(4t) is at most 0.854. The points m±iw are in the disk and equidistant from x. Full derivation and bit accounting are in ONE_SHOT.md. This replaces the first residue scheme x=m p, 2m>B, |p|²>B primitive odd, which read Y modulo 2m and used the preceding inverse at probe length O(B^(3/2)).

At B=10000, the compact decoder recovered all 31417 disk points in a local exhaustive SAMcalc check. Live SLC probe (20001,100) distinguished (0,100) and (0,99) at −400060001/2 and −200030000. The other two live returns also decoded exactly. One half is the smallest nonzero gain gap because twice each gain is integral. Fresh live commands require unused keys. Offline use python3 -I -B compact.py. For the saved four messages use decode(B,gain) from compact.py with the measurement fields from broadcast/msg0.json through msg3.json.

Three implementation lessons affected this route. The first residue construction rounded down at B=8, admitting Y=5 ties. The revised version rounds up to an even coordinate. The compact decoder's first consistency check confused centered L with squared distance, fixed by adding |x|². A finite search initially skipped probes by testing reflection midpoints alone. Checking both endpoints and removing diagonal pruning changed 18 of 20 minima. At B=400 the smallest squared magnitude is 292240 at (396,368), versus 642001 for the direct formula. The search uses disk symmetries and exhaustive increasing coordinates, with only the explicit (0,b±1) collision and incumbent norm for pruning.

## A whole trit memory through the gain channel

The same operation can transmit an arbitrary length n≥1 word w of balanced trits. Let h be the number of occupied positions, X=|x|² and L=2g+X=h−2x·w. Neither h nor the individual coordinates cross the scalar channel.

**Ordinary ternary weights.** Set x_j=3^j, writing T=x·w. Increasing T by one flips trailing +1 digits to −1 with occupancy unchanged, then either −1 to 0 or 0 to +1. Thus h changes by exactly ±1. L strictly decreases by 1 or 3. The inverse in trit.py bisects the candidate interval −L/2≤T≤(n−L)/2 using SAMcalc integer-to-trits conversion. The interval has O(n) integers, requiring O(log(n+1)) conversions. Across the 3^n values both gaps occur equally often since the endpoint weights agree. The inclusive span has 2·3^n−1 integers, within one bit of the counting minimum. Every word through n=12 passed the local inverse and gap check.

**SAM work weights.** Direct substitution x_j=3^j c_(n−1−j), with c_0=c_1=1 and c_(s+2)=2c_(s+1)−9c_s, loses injectivity in this gain channel. At n=5 the least-significant-first words (0,0,−1,0,0) and (1,1,−1,−1,1) have (A,h)=(63,1),(65,5), both L=−125. Live returns FOUR_W0_0 and FOUR_W1_0 both read −8217. Through n=4 there were no duplicates. At n=12 the excess of words over distinct readings reached 18565. The original SAM work integer A remains recoverable from its own residue and phase.

**Parity repair for every length.** Scale the work probe by k=floor(n/4)+1. Then L=h−2kA. Every coefficient of A is odd by recurrence, so A≡h≡L mod 2. Therefore

    h=(L+2k(L mod 2)) mod 4k,    A=(h−L)/(2k).

Here 0≤h≤n<4k. The SAMcalc inverse uses A mod 3^(n−1) and i^A. To see uniqueness, every c_s is a unit modulo 3 by recurrence, so successive divisions by 3 resolve all but the last trit. The final coefficient is odd, separating the remaining three choices modulo 4. Exhaustive local checks through n=10 and the three live repaired calls recovered every input including a 32-trit example. The same three words passed the ordinary ternary route. The repair uses a longer scalar than the ordinary route and preserves access to A. The live service had the full word and exact probe. The receiver used length, public design and gain. Commands are python3 -I -B trit.py and python3 -I -B repair.py for standalone checks, with the live argument for fresh engine calls under new keys.

## Which ambiguity matters for a question?

With unscaled work weights, L≡−h mod 4. Enumerate h from this residue through n by fours, compute A=(h−L)/2, try SAMcalc residue and phase decoding, then require exact A and h on re-encoding. Each compatible word appears once and at most floor(n/4)+1 survive. Complete comparisons for lengths 1 through 11 match direct grouping. The first triple appeared at length 11, with seven distinct readings of multiplicity three. At length 7 exactly 60 readings each admit two words. Three pairs agree only in position four, and three agree only in position six. Therefore a message can remain globally ambiguous yet settle a particular question. For the crossing of these two classes with the two requested positions the need for another reading is an exclusive-or up to relabeling. Each input alone gives half the answers on a balanced design. Jointly they determine every stop decision.

The first case builder used the first pair of each class, making every stop value −1. Before inference I replaced that design with the second and third pairs, yielding equal answers (0,0) or (1,1) versus unequal (0,1) in increasing occupancy order. In these cases the numerical verdict could also be read from either a comparison or the pattern of the two values. This removes a shortcut from the presence of −1. The outer researcher selected the two masks and made this adjustment. No candidate saw the scoring file. Scripts and frozen input hashes are in inquiry.sha256.

## Live seven-trit trial

The reader chose the requested index among fourth, sixth and first, then the trusted host measured unscaled gain and projected all compatible records at that position. The receiver saw the original request and possible values. It could stop or order a scaled gain. The host refused to invent an answer when an early stop left multiple values. Each model decision used a separate offline llama-completion invocation and a single generated token.

The first four cases all chose P and R. The last four all chose M and S with reversed menus and different hidden words. Even the identical reader questions switched under reversal. Four of eight positions, four of eight measurement budgets and five of eight final values matched independently. Only cases 3 and 5 met all three. In cases 1 and 7 the value matched despite the wrong position. Cases 4 and 6 preserved both possibilities after early stops. Run FOUR_I used 12 live SLC reads, 16 calls, 1176 prompt tokens, 16 generated tokens, 87.49 s in inference and 93.96 s summed trial time. The cgroup snapshot resources.txt shows the assigned 4 GiB limit, peak 4128665600 bytes at sampling and no OOM kills. The adapter's child max RSS includes mapped pages and is a separate statistic.

A follow-up pilot ran fresh local inference on saved questions and candidate lists. The ordinal prompt took a digit from 1,4,6. The second prompt asked whether the two observed values were equal, with Y mapped to stop and N to remeasure by software. Both ordinal calls and all four equality calls matched (30.52 s, 274 prompt tokens). The four retained lists were (0,0), (0,1), (0,1), (1,1) in occupancy order. This changes the division of work by supplying the policy mapping. No live reread occurred in the pilot.

## Memory changes with the kind of question

Of 2187 seven-trit words there are 2127 distinct unscaled gains. To decide whether any requested subset of coordinates is known, retain only the mask of varying positions. Seven masks occur. To decide if any integer linear score is known, retain the rational span of differences of the compatible words. A score is determined exactly when its coefficients annihilate that span. Different spans have different rational annihilators and clearing denominators gives a distinguishing integer query. Exactly 11 spans occur. Answering every determined score requires the affine hull, here 2127 states since a line intersects the trit cube in at most three points and cannot contain two disjoint pairs.

The all-varying mask hides five spans. GEN2_CUSTODY returned three-bit containers with log(5) information and restored the differences at receipt indices 0 and 3 (FOUR_CLASS0 and FOUR_CLASS1). These correspond to centered readings −1750 and 802. No individual trit is determined in either. The score twice the first trit plus the third is 1 at −1750 and ambiguous at 802. Counting the third twice instead reverses these decisions. LINEAR.md gives the exact state-count argument and reproduction.

## How often does an unresolved word already answer the question?

A labeled simulation with ideal reader and equality choices checked both weighted totals (first or third counted twice) for every seven-trit word. Among 4374 requests there were 4134 unique-word outcomes, 42 more answers determined despite ambiguous words and 198 necessary rereads given that first gain. All resulting answers agreed with the source totals. If a fresh experiment only wants the full word, the scaled probe can be used immediately. The adaptive advantage here concerns a previously acquired unscaled reading, or a protocol that charges separately for the higher-scale meter. No cost ratio was assumed.

Provenance detail for future runs. The actual submission FOUR_I/0/FOUR_I_0_P.submitted.json carries because=[FOUR_I_0], while FOUR_I/0/FOUR_I_0_P.return.json has an empty because array. Keep both records. The replay uses the submission for this edge.

## Discovering and repairing five simultaneous histories

The first two-, three- and four-word ambiguities in unscaled work gain occurred at lengths 5, 11 and 17. A six-step extrapolation failed. The maximum even dropped from four at 18 to three at 19. A complete residue-bucket census of 3^20=3486784401 words gave 3222356450 singleton readings, 130868798 pairs, 896257 triples and 396 quadruples at length 20. A targeted search found no fivefold reading through 25. The first length supporting five is **26**, with 110 such readings and none larger. Searching only possible lightest representatives took 133.69 s at 26. Bounding both extreme occupancies before expanding suffixes reproduced 110 in 2.60 s. SPARSE.md gives the coverage argument and method.

The five native returns FOUR_FIVE0 through FOUR_FIVE4 are identical on gain at −4751039290232353984777593. Occupancies were 8,12,16,20,24. A second measurement changing only the first two coefficients by 1 and 3 recovered every word. At least two changed positions are necessary because one trit admits only three contrasts. Exactly 122 of 325 position pairs separated the five words.

**A sparse probe preserves the old reading and recovers the entire word in one call.** Write P=3^r for the smallest power exceeding floor(n/4), p_j=3^j for j<r and 0 otherwise. The prefix u=p·w determines A modulo P. All compatible A=A₀+2t have 0≤t≤floor(n/4), A₀=((−L mod 4)−L)/2. Since 2 is invertible modulo P the prefix fixes t. If the original gain is available the centered difference at x and x+p is 2u. For one call use z=x+p/(2P). Centered gain at z equals L−u/P. Round to recover L, since |u|<P/2, then recover u. The squared probe displacement is (P²−1)/(32P²). At P=9 live FOUR_FRAC recovered the old L=−2544719509808, u=4 and the full last word. Exact rational gain resolution is essential to the decoding rule. Tests in sparse.py exhaust the prefix inversion through n=11 and include exact rational examples up to n=1024.

**The first six-way ambiguity occurs at 31 trits, with exactly one such reading.** The split search counted 214, 421 and 5797 five-way classes at n=27,28,29. Targeting multiplicity at least six gave none at 30 and one at 31. At L=−687793148653774 the occupancies 10 through 30 by fours and work integers 343896574326892 through 343896574326902 by twos give the same reading. Their first two trits encode six distinct values 2,0,−2,−1,−3,4. Local exact rational decoding recovered all six (witness31.txt). At length 26 the unscaled example also makes the sparse gain error bound sharp. Two repaired gains differ by 1/18. A gain error of 1/36 can place both at the midpoint. With exact probe coefficients, rounding P times the centered value gives its ideal grid index for every smaller error at P=9 (margin.txt).

## Four bits preserve the receiver's numerical inputs

For the two weighted requests on the first and third trits, the measurement can be compressed before the request is known. Each of the 2127 gain classes has an ordered pair of stop decisions. Four distinct pairs occur. Retaining each known answer instead of just stop raises the count to 14. Keeping both exact lists in increasing occupancy order raises it to 15. Each pair of different signatures differs for some request, so these counts are necessary as well as sufficient for the respective outputs. A four-bit index into a fixed public table therefore preserves the full list pair. This excludes the instruction, its selected position, source key and framing. The compressed demo option reproduced all 4374 projected lists offline. The live batch passes gain, so compression is a separate executable result.

## Accounting and open items

The eight trial ledgers record 102 local model calls with 6159 prompt tokens and 102 generated tokens. Summed adapter time was 545.0992 seconds. This counts model controls and the pilot. It excludes deterministic enumeration, meter waits and archive replay. The resource allowance was three processors and 4 GiB. No weights were trained, downloaded or changed. No commercial model or service fallback was used in candidate inference. The 128 completed native records comprise 123 GEN3_SIGNED_ENERGY and five GEN2_CUSTODY operations. None returned a control_outcome. The comparison and erasure controls above are local. native_ledger.json resolves all evidence keys to original returns. accounting.txt separates role batches from the complete native inventory. The archive SHA-256 is 710861b2d8ba9330b3569d7ce804b0084d1b63a079bd23be6bcc58167be19d0f.

The next discriminating test is a frozen reader on unseen weighted instructions with a larger set of possible positions. The measured repair concerns two positions and the four original retest cases. The response format changed what the model did, and the exact comparison would also be easy for deterministic software. A useful division for further runs is to let the model interpret language and let the native record retain unresolved alternatives until the requested quantity is fixed. The first length permitting sevenfold unscaled ambiguity remains open. The compact gain stream identity assumes true consecutive prefixes. Handling missed or reordered writes requires a different recovery argument.

## Evidence guide

RESULTS_INDEX.md contains 55 entries. Start with FOUR-42 and FOUR-39 for the live decisions, FOUR-40 and FOUR-21 for their earlier versions, FOUR-47 through FOUR-50 for the gain stream and wheel, and FOUR-51 for the portable example. FOUR-53 gives the total call and service inventory. The peer root and verified extraction both retain the example records. The index points to the original peer-root evidence. No engine work or inference remained active at the research freeze.
