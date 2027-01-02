# ONE | What survives a turn?

**A mechanical receiver can remember an arbitrarily long trajectory using a 39-state auxiliary register that stops writing after seven contacts.** This is sharp when the decoder receives the terminal tile, work register, parity, lag and contact count. With initial phase supplied, 13 states suffice and are necessary. This uses the deterministic SAMcalc 4.1.0 receiver of Foundations p. 5. Its unknown input is an initial mechanical state. The result does not assume that an arbitrary external trit stream follows that dynamics. See “How much memory preserves the whole mechanical history?” and ONE-046–047 for the construction and replay. Even without an elapsed count, a writer advancing on its own after the seventh sample needs exactly 152 states for the reduced receiver, or 1368 for the full one. With external time at the writer the minimum final alphabets shrink to 150 and 1350 (ONE-030–032).

There are two other ways to ask what survives. On a fixed ring, which histories yield identical work readings? On a turning tile, which measurements recover all eight original signs? The second question has a short experimental recipe. Measure one original face and run three copies at the same setting in three different orientations, observing trit and action. With the original face trusted, seven fixed fresh contacts suffice and are necessary to correct one arbitrary bad contact. These are ONE-018–025.

**The starting phase can arrive after recording ends.** With elapsed count known, a writer measuring only trits can omit offset 1 and retain just 13 states if the decoder will receive the phase. With joint trit and action readings the writer needs only four contacts, for example 0,2,4,6. The lower bounds follow from short lists of pairs of possible histories. See ONE-047–054 for all 25 optimum schedules across the four measurement settings. Later sections connect the ring census to hidden marks and polynomial drift (ONE-037–044).

## The fixed ring (ONE-001–017)

**For every ring length and every integer wheel size m≥3, at most 21 trit histories give the same complete set of rotated switch readings.** For m≥5 the sharp bound is 11. Only ten moduli m≥3 ever lose information. A wheel with more positions can lose distinctions preserved by a smaller one. Of all wheel sizes and lengths, only modulus seven at multiples of eight saves a raw site measurement in the worst case by letting the record choose the site. In that case a fixed nonlinear auxiliary trit also succeeds where every affine ternary checksum fails.

The observable is a list of work residues, one for each consecutive starting position on a static ring. Use n≥4 and the ordered four-trit window at each position with wraparound. The switch is A(a,b,c,d)=−23a−21b+9c+27d from Foundations rev5 pp. 1–3. The standard four-bearing octahedral scan supplies n=4. The longer arrays and alternate residue wheels are proposed mathematical constructions. A history here is a word of trits, so two signs in agreement have already been merged. All observations have known bearings and no noise unless an error budget is explicitly discussed.

## Complete ambiguity and measurement table

For each row put g=gcd(n,L). Entries in the last three columns correspond in order to the listed g values. Omitted cases, including every unlisted m≥3, have a single history and require no extra readings.

| m | L | g | maximum histories | fixed sites | adaptive sites |
|---|---|---|---|---|---|
|4|4|1,2,4|3,5,21|1,2,3|1,2,3|
|5|6|2,3,6|3,7,10|1,2,3|1,2,3|
|7|8|8|3|2|1|
|8|4|1,2,4|3,3,11|1,1,3|1,1,3|
|10|6|2,3,6|3,3,5|1,2,2|1,2,2|
|14|8|8|2|1|1|
|16|4|1,2,4|2,2,9|1,1,2|1,1,2|
|20|2|2|3|1|1|
|32|4|4|4|2|2|
|40|2|2|2|1|1|

Cost is the minimum worst-case number of additional noiseless trit site reads to recover the original word exactly. Fixed sites depend only on m,n. Adaptive sites may depend on all switch readings and prior answers. Precomputation and the n switch reports are common inputs and excluded from the site count. The fixed count always works by taking consecutive sites starting at zero.

**Why a tiny table covers unbounded lengths.** For 3 dividing m, A mod 3 gives the first trit. Otherwise for m≥5 the last coefficient 27 is invertible. For a difference word in [−2,2], any three consecutive entries determine at most one legal successor. Form the 125 vertices of triples and draw a shift edge for each of 625 windows with work divisible by m. A cyclic difference must run around a directed cycle. Since |A|≤160 on these differences, only m≤160 require inspection. Larger m require exact zero, excluded by reduction modulo three. blind.py and blind.log enumerate every nonzero cycle up to rotation and give its exact work gcd. The listed L is a common multiple of the cycle lengths for that m. Earlier blind_initial.log stopped at an empty successor path. The corrected enumeration skips empty paths.

For m=4 the equation is (1−T)(1+T²)d=0 modulo four, with T forward shift. Multiply by 1+T to obtain period four modulo four. Although +2 and −2 coincide, each original trit is uniquely determined by its own residue. Thus in every case differences repeat modulo m with period g. Restricting candidate words to the first g positions embeds any fiber into one for a length-g cyclic block. Every such block fiber occurs by repeating its members. More precisely, repetition embeds the block fiber into a longer one. On a repeated word, any additional candidate must repeat too. A queried coordinate outside the first block gives a translated residue of its corresponding first-block trit, with translation constant across the known fiber. Hence neither fixed nor adaptive worst cost can increase, and repetition gives the reverse inequality.

universal.py and universal.log group at most 3⁸ words per case by SAMcalc work table, then test all site subsets in size order. adaptive.py and adaptive.log evaluate the exact decision tree recursion. A singleton costs zero. Otherwise minimize over splitting sites the quantity one plus the largest branch cost. A nonempty fiber of size three need not allow a single site to distinguish all three, as m=10,g=3 demonstrates.

**Binary exception.** Modulo two every ±1 string yields identical reports, so n raw sites are necessary and sufficient. Let h=gcd(n,4), k=n/h. The binary support indicator is observed by summing each four consecutive bits mod two. Its kernel consists of period-h blocks with even four-window sum, by subtracting adjacent sums. The maximal trit fiber has size 2^n+1 for h=1, (1+2^k)² for h=2 and 1+6·2^(2k)+2^n for h=4. To see maximality, each indicator carries weight two per occupied site. Summing over a kernel coset gives the count. Translate by the all-ones kernel vector, so the one-site weights become (2,1). Expand the coset indicator by binary character orthogonality. Every coordinate contributes either 3 or 1 before the coset signs, so the zero coset maximizes the sum. Counting its blocks gives the formulas.

## A nonlinear trit repairs a periodic blind spot

Read SAM switch work modulo seven from every cyclic four-trit window. **The entire ring is recoverable unless its length is a multiple of eight. At those lengths one extra ternary symbol computed from just two sites restores everything. No single ternary linear checksum, even one using the whole ring, can do this.** This makes the receiver's choice of how to combine readings decisive at fixed message size.

Use n≥4 ordered trits in {−1,0,1}, fixed while measured, with known starting bearing and exact reports. At n=4 these are rotations of the octahedral scan in SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf pp. 1–3 and Fifteen.pdf pp. 1–2. Longer rings and other moduli are mathematical extensions. One must have work before reduction to the original wheel to take arbitrary residues. The observation is the ordered vector y_i=A(x_i,x_{i+1},x_{i+2},x_{i+3}) mod m where A(a,b,c,d)=−23a−21b+9c+27d.

## Why eight appears

Write T for the forward shift. Modulo seven the switch is −(T−5)(T²+3T+1). Here 5 has order six, and the quadratic divides T⁴+1 since (T²+3T+1)(T²−3T+1)=T⁴+1 modulo seven. The coprime factors therefore divide T²⁴−1. Every invisible difference repeats after 24 steps. It must also have ordinary integer entries between −2 and 2. Enumerate all 343 initial triples in centered residues and extend by d_{i+3}=2d_{i+2}−2d_i modulo seven. Discard sequences hitting ±3. Besides zero the entire list consists of rotations of

    (−2,−2,1,−1,2,2,−1,1)
    (−2,−1,−2,0,2,1,2,0).

Both have least period eight. Each is realizable since every allowed difference can be lifted independently to two trits. This establishes the exact length criterion. A constructive decoder tries the 27 trit triples, iterates the same recurrence subtracting y_i, rejects nontrits and checks cyclic closure. This takes O(n) work with fixed alphabet.

## The fibers and the extra measurement

At n=8k there are exactly eight triple fibers and 4(16^k+36^k)−24 double fibers. Every other occupied fiber is a singleton. Each difference gives a product of (3−|d_i|) ordered lifts, hence 16 or 36 per block. Divide the ordered total by two and subtract three pairs for each triple. To count triples, restrict any fiber to the first eight sites. Distinct members remain distinct and form a single length-eight observation class by periodicity of differences. Direct grouping of 6561 inputs gives 6169 singletons, 184 doubles and eight triples. Each triple spans both endpoints at every site. Thus its differences allow only that same triple on every successive block. Repetition attains all eight. An earlier peer note used an incorrect squared-distance bound of six per coordinate. The triple (−1,−1,1) contributes eight. The enumeration and corrected handoff supersede that argument.

An adaptive receiver can query one raw trit after decoding. Each triple separates at four sites and each double differs somewhere. One fixed raw site fails by rotating the second pattern to put zero there. Two adjacent fixed sites suffice. Better still, fix a single extra report from a=x₀,b=x₂. Send 1 if exactly one is zero, 2 if both are nonzero and a=−1, and 0 otherwise. The length-eight grouping verifies distinct reports in every fiber, hence in all lengths by restriction. Three possible messages are necessary because of the triples. Two input sites are necessary for fixed preprocessing because a single site can agree. This counts auxiliary symbols and sites given the complete indexed mod-seven record. It assumes direct access to the two original trits at encoding.

The distinction has a short algebraic explanation. Let B_i be left rotations of the second pattern. The first pattern is exactly B₂−B₃, and B_{i+4}=−B_i. A successful linear checksum must take nonzero values on all B_i and unequal values on adjacent ones. With just two nonzero values this forces alternation, contradicting the sign change after four shifts. For the nonlinear checksum the projected absolute differences at 0,2 either contain exactly one 1 or equal (2,2). In the former case exactly one zero status toggles, in the latter both signs flip and both sites remain nonzero. Either changes the checksum.

Every F₃-linear checksum folds to eight coefficients by summing over indices modulo eight. Of 6561 coefficient choices the numbers missing 1,2,3,4,5,8 of the eight unsigned difference directions are 1296,1944,1944,648,648,81. Even an affine constant cannot help. seven.py and seven.log give the recurrence, graph and coloring search. fiber_check.py and fiber_check.log independently group actual SAMcalc work values and test the formula and linear obstruction. seven_initial.log records the unsuccessful binary search.

## Error correction from repeated quarter turns

A fixed pair of rings can lose two of four readings and still give all four difference trits. Each surviving reading needs only nine possible messages. This reaches the counting minimum. A single arbitrary corrupted message can also be corrected.

Foundations rev5 pp. 1–3 defines the trits, positive rotation and switch work. Fifteen pp. 1–2 uses a wheel plus phase to distinguish 81 trit words in one scan. Here reset the work calculation at each of four known consecutive starting bearings. Assume unchanged rings and indexed reports. From the existing wheel reduce modulo 27. Subtract and divide by three successively, using coefficients −23, −7, 1 at their respective stages, all units modulo three. This reads the first three trits x,y,z. Send (x,y+z) in F₃². A mod 81 was an initially sufficient input but is unnecessary.

For adjacent surviving positions 0,1 the messages give x₀,x₁ directly, then x₂ and x₃ in order. Opposite survivors 0,2 give x₀,x₂ and then x₁,x₃. Rotations exhaust the cases. Thus distinct records differ in at least three slots. An isolated change affects exactly three. Two surviving messages must distinguish 81 words, hence a uniform alphabet needs at least nine symbols even with position-dependent deterministic encoders. This cost counts transmitted symbols with fixed indexing, four scans and preprocessing available, excluding acquisition and setup. Equal-sign lifts remain unresolved.

SAMcalc 4.1.0 face_scan supplied all 81 work values (scan.py, faces.json). Overlapping four-trit windows on longer rings are a proposed mathematical extension. The raw-residue results and terminating boundary control follow below.

## A longer ring changes the value of the phase

Use cyclic indices with n≥4 and local A₄ on every consecutive quadruple. The simple wheel encoder above has distance exactly three for every n. For a difference with one nonzero trit there are three changes. For two nonzero trits there are two direct changes and the predecessor of the first of a pair following a gap of at least two zeros gives a further change when n≥5. Three or more differences are directly visible. No local postprocessing of A mod 54 can do better. Flip a single trit from −1 to 1. Its last-slot contribution changes by 54, leaving at most three changed reports.

With full switch information send instead
    (x−z−w, y+z+w) modulo 3.
Even A mod 63 alone suffices by an exhaustive 81-word consistency check (verify.py, verify.log, first line is the whole table). Distances are 3 at n=4,5 and 4 thereafter. For n=4 through 9, enumerate nonzero F₃ differences through that lookup. Minimum-weight counts are 32,20,120,70,56,54 respectively (verify.log lines 2–7). For n≥10, weight ≤3 requires three consecutive zero outputs. These imply y=−x and z+w=x at each start, so the first four inputs alternate, forcing x=0, and then all six vanish. Cut there. For first and last nonzero indices a,b the outputs starting at b and b−1 are nonzero by independence of the first two columns. The output at a−3 is nonzero. If a−2 cancels then the next input equals minus the first, so a−1 cannot cancel because column two is independent of the equal last two columns. When a=b the a−2 output cannot cancel. Thus four distinct changes occur. An isolated change attains four.

These distances are optimal for fixed nine-symbol reports. Any n−d+1 survivors must encode 3^n possibilities, bounding d by floor(n/2)+1. Four-window locality also bounds d by four. At n=6 even arbitrary deterministic local encoders need at least nine symbols to reach four. The scan for linear rules (linear.py, linear.log, front.py, front.log) enumerates all 130 rank-two row spaces by reduced echelon form. Only four meet both n=4 and n=6 bounds. The smallest compatible residue wheels for them are 71,63,81,81. The first rule shared with peers (x−z+w,y−z+w) works by the same argument, with constant instead of alternating first four entries. The second lowers the required wheel size.

## Testing arbitrary lookup tables

The native menu and SAMcalc face_scan supply no constrained partition search over switch residues. nonlinear.cpp uses the saved 81 SAMcalc operands in work.txt in lexicographic trit order. Task: choose one fixed memoryless table from work mod m to nine labels, identical at every bearing and for both lengths 4 and 6, attaining respective distances 3 and 4. Labels may be nonlinear. No side information or inter-window state.

Both lengths saturate the counting bound. Thus every projection to two slots at length four or three at length six is bijective. In particular every color occupies exactly nine local words. The nine words abab each give equal opposite outputs on a four-ring, so each anchors a different color. A one-coordinate local change must change color since a single trit change on a six-ring has just four possible affected slots.

Enumerate each anchor's class as a union of whole residue fibers of total size nine, excluding one-coordinate conflicts. Count monochrome pairs at separations 1,2 on four-rings (one each) and six-rings (nine each, equivalent to 3,9 on prefixes of length 5,6). Count monochrome triples at every six-ring projection including slot 0 (one each). Combine disjoint classes recursively, checking both orders of every pair by the same pair counts. At a leaf test all six-ring triples including 0 for injectivity. Rotation supplies the rest. The nine classes exhaust 81 words. These steps discard no admissible table.

**The minimum modulus is 63, including arbitrary nonlinear tables.** exact.cpp and exact.log exhaust 2 through 62. A single residue is trivially insufficient. Log rows give modulus, then single or anchor conflict, or class counts in anchor order stopping at zero, or none after the combination search. FOUND gives labels in lexicographic input order. Reproduce with g++ -O3 exact.cpp -o exact and ./exact < work.txt. An earlier search (nonlinear.cpp, nonlinear.log partial, full.log complete) incorrectly imposed a seven-letter pair count with independent endpoints. It was discarded and the entire search rerun without that filter. cyclic.cpp instead checks actual cyclic separation three. The initial partial Python class test (classes.py, classes.log) checked only monochrome conditions, insufficient for a full table.

There is a direct reason 63 works. Modulo 9 read x and y by successive division. Modulo 7 add 2x to the work to obtain 2z−w. This integer is between −3 and 3 and hence uniquely recovered. Its negative modulo three is z+w. Thus the wheel transmits exactly the needed sum without having to distinguish z from w individually. This also gives an implementation independent of the table search.

## Raw residue wheels without preprocessing

For a fixed modulus output A mod m at each starting bearing. The table gives the smallest m≥2 attaining each minimum Hamming distance for all 3^n inputs at the indicated length. Distances at least 2,3,4 allow respectively detection of one error, correction of one error, and correction of one error together with one flagged erasure. All counts concern symbol substitutions, with fixed synchronization.

| n | ≥2 | ≥3 | ≥4 |
|---|---|---|---|
| 4 | 9 | 15 | 81 |
| 5 | 9 | 12 | 30 |
| 6–9 | 7 except 9 at 8 | 12 | 15 |
| 10–12 | 7 | 11 | 15 |
| ≥13 | 7 except 9 at multiples of 8 | 11 except 12 at 14 | 13 |

spectrum.py and spectrum.log give a finite all-length certificate. Vertices are the 125 possible difference triples. Shift by one, charging one when the four-trit window difference has nonzero work residue. For every destination and exact cost 0–3 keep a bit set of starting vertices, initially the diagonal at cost zero. Shift and union these sets across edges. Ignore the all-zero starting vertex when reading the diagonal since every nonzero cyclic word can be rotated to a nonzero triple. Zero self-loops are allowed for these starts. The first diagonal cost is the distance, with absent cost reported as four by the isolated-change bound for n≥4. When the complete arrays repeat the deterministic recursion repeats forever. Each log line gives modulus, length of transient prefix, then digits starting at n=1 with the remaining suffix repeated indefinitely. Rows 2–109 cover every smaller modulus needed. The earlier periods.py capped distances at free stream distance, so it was replaced for short cycles.

For contrast a terminated stream includes every window touching the finite word, using zero trits outside. scan.py runs shortest nonempty return from the zero triple with the zero self-loop removed, giving distance four first at m=10. The same m misses alternating cyclic differences since the alternating sum of weights is −20. scan.log columns after modulus give stream distance and appended trits, the n=4 minimum and witness, then the least cycle avoiding the zero vertex (all lengths including short periods). Cyclic and terminated models answer different questions.

## Evidence and interpretation

DRX-000123 ONE. Run PYTHONPATH=$PROJECT/samcalc41/SAMcalc python3 -B scan.py from this directory first. SAMcalc 4.1.0 face_scan on the canonical lift of each four-trit word supplies faces.json. A direct coefficient assertion checks all 625 difference windows. The selected SAMcalc 4.1.0 library supplies face_scan, OctahedronTile.rot and ReceiverState.step. The installed menu has no direct switch-specific cyclic code, residue partition, bounded-difference graph, mechanical transcript search or online table synthesis operation. These use the stored library outputs and separate finite combinatorics. No native controller jobs or declared control_outcome fields were used.

The observation proposal requires repeatable signed switch work, aligned starts and unchanged trits. Test the receiver by preparing two lifts differing by the second period-eight pattern, recording the indexed residues and the additional two-site checksum. The model predicts identical modulo-seven reports and unequal checksum values. A receiver retaining exact work distinguishes them already. Distinguish a receiver error from a changed ring by separately recording the prepared trits before and after the scans. This is a mathematical prediction. No such physical measurement was made. As in SAM_Beneath_the_Floor_Above_the_Ice_20261213_rev6.pdf p. 19 §6.4 the question concerns what survives a chosen readout. The arithmetic model has no assumed mapping to the clocks of SAM_Volume_I_Second_Draft_Complete.pdf ch. II p. 8 or the fitted and prospective sharing comparisons of Space_Accumulation_Dark_Energy_PDU_20261215_rev5.pdf p. 1.

## A second receiver can use work alone

The two-site checksum need not require direct access to the trits. Here is an alternative using a single additional reduction of work at the first bearing. Given all mod-seven reports at length 8k, put an edge between residues of A₀ mod m whenever two distinct candidates in one fiber realize them. A loop forbids recovery. Every edge at length eight repeats at length 8k and every longer edge restricts to length eight by ONE-002. Sending a label computed only on that residue succeeds exactly when the labels properly color this graph.

The absolute work differences are 21,28,49,70,91,119. Thus m=2,3,4,5,7 have loops. Modulo six works and is available on an existing 54-wheel. Yet its graph is complete on six vertices, so **all six messages are necessary if the encoder sees only that residue**. Modulo eight permits three labels, in order 02011102 for residues 0 through 7. This is the smallest modulus allowing a ternary message in that model.

What if the mod-six encoder also receives a selector g(y₀) computed solely from the first mod-seven report? Exactly four selector states suffice and are necessary for ternary output. For y₀=0,…,6 take selectors 0011203 respectively. The four output tables on residues 0,…,5 are 001102, 010212, 001012 and 010220. To see necessity, merge any two of the four contexts 1,3,4,6. In pair order 13,14,16,34,36,46 the merged graphs contain cliques on 0235,1245,0123,1235,1245,0134 respectively. They cannot use three labels. The selector is internal encoder information. The decoder already knows y₀. This distinction separates acquisition cost from transmission cost.

encoder.py and encoder.log tabulate edges, assignments and clique witnesses using fiber_check.py. side.py and joint.py with matching logs are preliminary searches for residue-only and jointly informed tables. independent.py and independent.log separately checked all 108 raw distance sequences by minimum-cost matrix recursion using the original integer coefficients, including equality at every claimed recurrence endpoint.

## How often a receiver needs help

The maximum fiber and its probability answer different questions. For every m≥3, let P be the chance that the observed record admits another trit history. Two natural independent sampling rules give **sharp uniform bounds**:

- Uniform trits give P < 18(2/3)^(n/2).
- Independent fair upper and lower signs give P < 12(3/4)^(n/2).

The latter makes zero twice as likely as either signed trit. These are assumed distributions. In each case the ratio to the displayed right-hand side tends to one at m=4, n=4k as k grows. Both the exponential base and the constant matter. At m=7,n=8k the exact uniform-trit probability is (8·36^k+8·16^k−24)/3^(8k). At each exceptional modulus and fixed g as k=n/g grows through applicable lengths, conditional on a uniform trit history being ambiguous the probability of exactly two candidates tends to one.

**Derivation and reproducible certificate.** For each row of the opening table take all distinct differences modulo m within the length-g fibers, including zero. Call this list K. At a word of length gk, gather the symbols present in each column i mod g into a nonempty set S_i. An offset d in K survives precisely if S_i+d_i lies in the trit alphabet modulo m in every column. These conditions are sufficient by linearity of the switch and repetition. Counting surviving offsets therefore gives the exact fiber size r.

For each fixed support of size one, two or three, the number of length-k columns having exactly that support is 1, X=2^k−2 or Y=3^k−3·2^k+3. Multiply and sum by r. histogram.py computes by successive intersections of bit masks. In histogram.json a triple [a,b,v] under key m,g and r contributes v X^a Y^b words. Divide by r for the number of fibers. rates.py and rates.log verify totals and divisibility through k=14 and give the largest exponential contribution among ambiguous words. In each row this leading term comes only from r=2. For weights w=(1,2,1) use instead the support weight sum over nonempty B⊆S of (−1)^(|S|−|B|)(sum of w on B)^k. weighted.py checks the unweighted specialization against the first implementation, then computes weighted.json. Entries x:y under r contribute y·x^k sign assignments whose trit history has r candidates.

Let D(k) be the sum over r>1. sharp.log and weighted_bound.log list its (base, coefficient) pairs. At m=4,g=4 the leading terms are 18·36^k and 12·144^k respectively. To certify the inequalities, expand D(k)²−C² B^(gk) with (C,B)=(18,6) or (12,12). After equal bases are combined the largest remaining coefficient by base is negative. Check successive k from one until this negative term alone dominates all positive terms, which then holds forever by base comparison. sharp.py and weighted_bound.py perform these exact integer checks. The second column in each log is the first dominance index. Divide by the total 3^n or 4^n after taking the square root.

## The running receiver can identify 256 tiles with three adaptive contacts and two signs

The earlier scans held the tile fixed. Foundations p. 5 specifies a second experiment in which the register selects the next column and the trit selects a rotation. Here the unknown is the full initial byte. SAMcalc 4.1.0 ReceiverState.step supplies the entire transition, including the **action** measured in half units (action_twice). Assume access to exact per-contact action, signed trit, or both, as indicated. The sign probes read original bits numbered 0–7, least significant first. A physically calibrated delay proportional to action could supply that measurement only if the scale and background were known. No physical timing data are assumed.

Use identical fresh copies or exact restoration at each start. Each start selects (B mod 4,e,k mod 4) freely. At each subsequent step the control is internal. B′ mod 4 = B + (−1)^e m mod 4, while the action offset is k−B mod 4. Hence 32 start settings suffice and higher register digits do not change these observations. Mechanical costs count calls to step, including zero-turn commands. Setup, copying and precomputation are excluded. Adaptive runs may interleave starts, retaining each copy's progress, and schedule reads according to every earlier answer. Minimize worst-case original sign reads first, then worst-case mechanical contacts subject to that cap.

| Observed | Minimum signs | Contacts with fixed plan | Contacts adaptive |
|---|---|---|---|
| action and trit | 2 | 4 | 3 |
| action | 3 | 4 | 3 |
| trit | 2 | 6 | 6 |

A fixed plan in each row follows. Each tuple lists starting phase, parity, lag mod 4 and number of consecutive steps. Read original bits 0,2 for the joint and trit cases and 0,2,4 for action only.

- Joint (3,0,2,1), (1,0,0,2), (2,0,0,1).
- Action (3,0,2,1), (1,0,3,1), (3,1,3,2).
- Trit (3,0,0,2), (1,0,0,2), (2,0,0,1), (0,0,0,1).

**What long observation still misses.** For every setting jointly, even infinite traces of both fields leave exactly {0,51,204,255} and {136,187} as nonsingletons. The first group is uniform on each Y ring, selects Y and incurs zero action. Byte 15 also incurs zero action by selecting Z on uniform Z rings. It joins the four under action alone. The pair 136,187 has a closed graph of 88 paired states with equal outputs (dark.py, dark.log). Only Y and Z are selected there. Trit alone additionally merges {32,253}, {68,119}, {128,247}. These groups give the sign lower bounds even for adaptive strategies. If e must equal k mod 2, the joint case additionally merges {68,119}. See augmented.log for all restrictions including zero parity and lag.

**Search and checks.** machine.py stores 8192 SAMcalc transitions in machine.json in lexicographic setting then byte order, with rows [next index,action_twice,trit]. distinguish.py starts with one label and refines by current measurement and previous successor label until stable. This is exact equality of all future observations by induction. labels.json and distinguish.log retain the result. designs.py finds that four fixed starts attain the respective complete partitions and no three suffice, even with arbitrarily long traces. Its printed unit per start denotes one full trace. designs_initial.log had a display error on restricted settings caused by assuming 32 arrays, corrected in designs.log.

augmented.py and augmented.log enumerate subsets of starts and fixed sign positions using byte XOR masks. The minimum fixed signs for one trace are respectively 4,4,5 in table order, even allowing unlimited duration. single.py and single.log give matching minimum worst adaptive sign counts after one trace. With two traces the fixed minima become 2,3,3. Trit reaches two with three starts. augmented_initial.log is a stopped partial scan. Additional signs can reduce the number of starts because only the remaining pairs need separation.

contact.py and contact.log minimize total steps for fixed plans. For each sign subset at the cap, cover the remaining unequal byte pairs by prefix tests with cost equal to length. Branch on every test separating a chosen uncovered pair, memoizing residual sets and budget. Duplicate separation masks retain the cheapest test. Paying twice for prefixes of one start never helps because the longer subsumes the shorter.

adapt_machine.py with arguments both, action and trit tries every next available measurement, including nonsplitting contacts that advance a copy, and requires every answer branch to succeed within the remaining budgets. Branches with more candidates than possible transcripts are pruned. Duplicate starts at identical progress add no information. The trit lower bound also follows directly on the all-zero byte. Every observed zero trit equates two original bits under a known permutation. A raw sign anchors one bit. Fewer than eight such constraints leave an unanchored component free to flip. Thus six contacts are necessary with two sign reads.

The three named logs and *_tree.json files preserve the searches. replay.py independently walks the policies through the SAMcalc library for every byte, verifying all six plans (replay.log). An initial replay used tie order by restricted rather than full outcome masks and stopped on a branch-count assertion. The corrected replay uses the original global order and exports *_policy.json with explicit branches, original byte leaves, and probes [setting,step number] or [bit,index]. Branch tuples list observed fields in table order, action first for joint. The policies establish worst-case budgets. Their average costs have not been optimized.

## One external rotation choice changes the measurement budget

Permit a known octahedral rotation on each fresh copy before starting the same dynamics. This is an extra intervention with real setup cost, here excluded from counted contacts. **One raw bit and three fresh contacts now recover all 256 tiles, with the same setting B=2,e=k=0 every time.** Read original bit 0. Prepare copies by X, XZX, ZZZ respectively, each letter one positive quarter-turn in left-to-right order. Read action_twice and trit once on each. joint_decoder.json is the entire inverse table. The lower bound of one original bit follows from the two uniform tiles, which give identical mechanical observations at every orientation.

This recipe has a specific geometry. The three sampled trits compare original bit pairs (1,2), (4,5), (3,7). The untouched vertices of these comparisons are antipodes 0,6. Exhausting the 24 rotations in triples for each common setting, fixing bit 0, leaves exactly two unordered triples per parity, all at phase 2 and lag 0 modulo four. The second triple YY, YZ, XXXZ reverses all three pairs. Rotations act transitively on vertices, so the bit choice is representative. The actions contain information beyond the three trit comparisons. A pure comparison scheme with one bit needs seven contacts by the zero-branch argument, achieved by measuring any spanning tree of the cube under preorientation.

**Three contacts are necessary even adaptively with one bit.** orient_continue.py tests the more informative joint mode. At the first decision either fix the queried bit to 0 by rotation symmetry (even the answer-zero branch fails), or absorb the first orientation into the unknown and try every first setting. After this contact try every fresh rotated measurement or continuation. A remaining bit can split any pair of distinct bytes, so at the last measurement we need branch sizes at most two if the bit remains and one otherwise. Also test taking that bit before the last measurement. The joint output has at most 20 possible values per known setting, including on continuation since the prior trit fixes the updated setting. Both lists of successful roots are empty (orient_continue.log, joint row). The action-only lower bound follows by information inclusion. orient_adapt.py tests the restriction to fresh contacts only.

**If action is the sole contact output**, three adaptive fresh contacts suffice with a single bit even at zero initial parity and lag (orient_zero.json). The exact fixed fresh-contact minimum is four. One plan uses original bit 0 and orientation/setting pairs identity (0,0,0), X (2,0,2), XZ (2,1,2), ZX (3,1,2). For the lower bound fix bit 0 by symmetry and index all 16256 pairs agreeing on it. emit.py stores one residual equality mask per distinct test in masks_action.bin with labels tests_action.json. action_search.cpp intersects all triples with no empty intersection, then finds a four-test solution (action_search.log). This fixed lower bound concerns single contacts on fresh copies only. orient_single.py records failure of adaptive action-only at the single common setting (2,0,0).

orientation.py obtains rotations.json via OctahedronTile.rot. orientation.log records residual classes for one additional axis. geometry.py and geometry.log give the common-setting enumeration (initial list-as-key type fault corrected to tuple). orient_fixed.py and orient_both.log give a direct search. Partial Python action search orient_action.log was replaced by the compiled intersections. orient_policy.py, orient_zero.py and orient_single.py use exact branching on remaining bytes and budgets. orient_verify.py and orient_verify.log independently replay all bytes for both fixed plans and the two successful adaptive action policies through SAMcalc, including each rotation. The interventions distinguish histories in the specified discrete dynamics. Experimental implementation would need reproducible initial tiles and separate access to the signs, rotations and contact outputs.

## One arbitrary faulty contact

Keep bit 0 reliable, use a fixed plan of preoriented fresh copies, and count each contact as one message. An erroneous contact can replace the entire joint pair. **Seven joint reports are necessary and sufficient to correct one error.** Use the following orientations and settings in order.

| Rotation | B mod 4 | e | k mod 4 |
|---|---:|---:|---:|
| XZZZ | 3 | 1 | 3 |
| XZX | 2 | 1 | 0 |
| XZ | 2 | 0 | 0 |
| XX | 2 | 0 | 3 |
| X | 2 | 1 | 2 |
| identity | 3 | 0 | 3 |
| XXY | 1 | 1 | 2 |

Among the 16256 pairs agreeing at bit 0 the Hamming counts at distances 3,4,5,6,7 are 150,671,1925,5022,8488. Filter by the bit, then choose the unique byte within distance one. Two flagged erasures also work. A pair at distance ≤2 would have intersecting radius-one balls. This model protects the reported values, assuming the selected rotations and initial states are implemented correctly.

**Lower certificate.** Enumerate 768 tests from the 24 preorientations and 32 settings. For each test store the bit mask of pairs agreeing on its report. A six-contact plan of distance three must have every pair in at most three masks. exact6.cpp enumerates nondecreasing indices with repeats. After the first triple, discard any subsequent test containing a pair already seen three times. After adding a fourth, impose the new triple constraints as well. After the fifth, the last test must also avoid pairs in at least two of the first four that the fifth contains. Every sorted six-test plan is included unless excluded by a necessary constraint. The run exhausted 75,792,640 initial triples and reached 2,078,331 four-test prefixes after the additional filters with no solution (exact6.log). Shorter plans could be padded so they are excluded too.

For action alone eight reports suffice. In rotation/setting notation they are XYY/101, Y/112, XXZX/200, XXZ/301, XZ/300, YYZ/303, Y/313, identity/201. The distance-three count is 82. robust_verify.py and robust_verify.log evaluate both plans through SAMcalc and save fault_both.json and fault_action.json as decoding tables. Tests and masks are generated by build_masks.py with argument both or action. Compile exact6.cpp with g++ -O3 -march=native and feed masks_both.bin on standard input.

Local search was useful for designs but insufficient to set minima. local.cpp underweighted unresolved pairs by optimizing only those one step short, corrected by improve.cpp which considers all deficient pairs. joint6.log, action7.log, improve6.log and improve7.log leave positive deficits and are not exclusion certificates. joint7.log and action8.log yield the displayed feasible designs. robust.py and dual.py examined frequency bounds and a heuristic weighting (dual.log), insufficient to settle the exact cost.

**Eight is also necessary for action alone.** sort_tests.py action orders the 768 tests by orbits under the three rotations fixing the original anchor bit. The first test in any sorted seven-test multiset can be carried to the first member of its orbit while preserving the anchor and relabeling tile pairs. Thus choose its index a from 0,3,…,765. Enumerate nondecreasing a,b,c,d. A pair missed by four tests cannot be missed again. Intersect allowed remaining tests for all such pairs. After e add the constraints for pairs missed by e and at least three of the first four. After f add constraints for pairs missed by f and at least three of the first five. An allowed g would complete the plan. There is none.

exact7.cpp reads ordered.bin. Invoke with arguments f 9 768 for f=0,3,6 (here f is the start of the index slice). exact7_0.log, exact7_3.log and exact7_6.log exhaust 1,657,130,345 + 1,631,570,070 + 1,606,306,625 = 4,895,007,040 sorted four-test prefixes. robust_audit.py and robust_audit.log verify every joint and action mask against machine.json, the symmetry orbits, order.json, binary input and the slice counters. Only deterministic fixed fresh-contact plans with an exact original sign and a single arbitrary contact error are covered.

## How much memory preserves the whole mechanical history?

At the end of a long run suppose we can inspect the tile, register, parity and lag and know the number h of contacts. The running state alone may have **39 different initial states**. Yet an auxiliary register with exactly 39 states, updated only by the first seven measured trits, suffices to recover the entire initial state and thus every intermediate step. If the initial phase is available to both encoder and decoder, exactly 13 states suffice. These costs are worst-case cardinalities for arbitrary h. The step number, lookup tables, terminal measurement and supplied phase are not charged to auxiliary memory.

**Endpoint reduction.** On the 8192 reduced states let F be the mechanical update. Its successive images decrease to 2408 states at step 20 and have equal size at step 21. F is therefore a permutation on that last image. The initial-state partition by endpoint never changes after 20. The maximum fiber first reaches 39 at h=14, or 13 at h=16 with known initial phase. This supplies both lower bounds. The result lifts to the full mechanical register. The high information B mod 27 advances by multiplication by 65, a unit, independently of m. Recover its initial value by inverse powering. Combine with phase by the coprime moduli 27 and 4. The initial lag follows by subtracting h modulo 36. Conversely all reduced candidates for a common endpoint admit the same terminal high information and full lag by choosing those initial coordinates accordingly. An optional unchanged account passes through. The experiment ranges over all initial register values, with no imposed prehistory.

**Streaming construction.** Begin in state 0. At zero-based step j<7 find [old state, measured trit, next state] in table j of online_False.json. Freeze after the seventh update. For known starting phase first select that phase's seven tables in phased_random.json. Only reachable entries matter. To construct these tables, color the possible pairs (old state, current trit) at each step. Two must differ in color if their histories end together at step 20 and all remaining trits through step 6 agree. Once histories agree on the remaining suffix, merging them would be permanent. Different colors preserve separation by induction. The tables are feasible colorings. No minimality of a greedy coloring is assumed.

check_online.py independently walks SAMcalc ReceiverState.step from every reduced start. check_online.log gives h, number of distinct endpoints, maximum multiplicities without and with phase, and distinct augmented records in both schemes. Both final columns equal 8192 at every h=0,…,20. Stability then supplies every later h. Decoding can enumerate the 8192 possible starts by forward simulation, keeping the unique endpoint and memory match. The 39 and 13 state bounds concern retained information, not decoder runtime.

**Which records to keep.** At duration h≥20 first-indexed sample offsets start at 0. For adaptive queries the endpoint is already known and a stored transcript is accessible at arbitrary indices. This is a different task from streaming.

| Record queried | Fixed offsets, initial phase unknown | Fixed offsets, phase known | Adaptive worst counts, unknown / known |
|---|---|---|---|
| Trit | 0,1,2,3,4,5,6 | 0,1,2,3,4,6 | 5 / 3 |
| Joint action and trit | 0,1,2,4,6 | 0,2,4,6 | 3 / 3 |
| One field per query, either field allowed | trits 0,1,6 and actions 0,2,3,4 | trits 0,6 and actions 1,2,3,4 | 4 / 3 |

Each listed fixed set has minimum cardinality. All histories sharing an endpoint after 20 agree forever after that time. For every pair sharing the endpoint and any supplied phase, collect the measurement indices on which they differ. A fixed schedule must hit every set. Remove redundant supersets and branch on every possible member of the first remaining set, recursing on unhit sets. For adaptive cost recurse in each endpoint fiber by the same splitting rule as ONE-014, minimizing over measurements. recover.py and recover.log give the fixed optima and adaptive depth distributions.

**A limitation of action alone.** Even the full action trace leaves 6928 classes among 8192 states, maximum multiplicity three. With known initial phase it leaves 8187 classes, exactly five doubletons. All five start at phase 2 with odd parity. At lag residue 0 the bytes are (95,189), at 1 they are (219,245) and (246,249), and at 3 they are (92,172) and (246,249). The first seven action samples preserve the entire distinction available to action. If only the worst multiplicity matters, four samples at 0,1,2,4 already bound it by three, or three samples at 0,2,3 by two with phase. Fewer cannot attain these bounds. For comparison the full trit trace allows reversing each contact. Recover the previous phase by subtracting the signed trit term, invert the known axis rotation, and decrement lag and flip parity.

inverse.py, inverse.log, side_memory.py, side_memory.log, endpoints.py and endpoints.log retain these counts and exhaustive schedule comparisons. compress.py and compress.log also give terminal-only colorings (colors_* files) of the 394 possible seven-trit words and the selected joint traces without knowing the endpoint at encoding. online.py and online.log give the 39-state streaming solution. The first phase-conditioned greedy route overshot 13 (online_True.json, phased.py and phased.log), and random tie-breaking alone in phased13.py did not yield the final table. phased_random.py allows additional early labels, producing phased_random.log and the verified tables.

**The decoder alone can hold the initial phase.** A second 13-state online table long13.json takes only trits, through the first 20 steps and then freezes. The table has no input for the initial phase. The decoder uses that phase and the endpoint. long.py constructs it by permitting different future trits out to step 20 to separate histories, and check_long.py with check_long.log verifies it through the SAMcalc library, including shorter horizons. The 13 lower bound still applies. This trades processing time for removing phase access at encoding.

The initial seven-update decoder-only phase search missed width 13. ONE-050 below resolves this question. online_search.py and online_search.log, graph.py and graph.txt (394 traces, 1564 conflicting pairs), memory.cpp and memory.log with transitions13.txt, and evo.cpp with evo13_full.log and evo13.txt did not reach zero conflicts. The first wider trials indexed beyond 39 transition slots and were discarded (overflow14 and overflow15 logs and tables). wider.cpp uses 48 slots. verify_evo.py and verify_evo.log check the corrected evo14 and evo15 tables. Width 15 works for seven updates. lengths.py and lengths.log record limited randomized trials for lengths 8–16 without a width-13 solution. No lower bound on required update count follows from these misses.

For one attempted width-13 table, clique.py finds a 16-clique among its last-step inputs. This blocks that prefix assignment. search13.cpp and search_41.log through search_43.log record additional local searches with conflicts remaining (ONE-045).

### Minimum sampling and memory together (ONE-047)

For known duration the fixed joint schedules in the table attain **both minima simultaneously**. Read five joint samples into 39 states, or four into 13 states with phase supplied at both ends. With only trit sensors use seven samples and 39 states or six samples and 13 states with phase. For instance the phase-informed joint writer uses every second sample from offset 0 through 6, ignoring all others. Each cost is separately minimal for h≥20. The same devices work for every shorter run stopped early.

sparse.py and sparse.log use the suffix conflict construction restricted to selected offsets. Each sparse_*.json contains [offsets,tables]. Select tables[p] for shared phase p (True) and tables[0] otherwise (False). Begin at 0 and use successive [old,letter,new] rows only at the stated offsets. A joint letter is 3·action_twice + trit + 1 and a trit letter is the signed trit itself. check_sparse.py and check_sparse.log verify sparse_both_True.json, sparse_both_False.json and sparse_trit_True.json independently via ReceiverState.step on all 8192 starts at all h=0,…,20. The remaining trit case is online_False.json above.

### Four joint samples even if the phase arrives late (ONE-048–049)

On the joint channel the writer **never needs to see the starting phase** to attain the 13-state, four-sample bound. The decoder may receive the phase with the terminal state. The complete family of optimum four-sample schedules is

    {a, 2, 4, b}     a ∈ {0,1},  b ∈ {6,7,8}.

Every one of these six has a 13-state implementation. Thus a writer can miss the first contact altogether or read its last sample two contacts later. The choice of schedule is fixed in advance and known to both ends. schedules.py compares every four-subset of 0,…,19 to the pairwise differences, with known initial phase at decoding. Any later samples are useless in distinguishing common endpoints for h≥20. schedules.log, both_schedules.json and trit_schedules.json include the eight minimum six-trit schedules under the same side information.

A greedy search failed for each of the 14 schedules (sparse_late.py, sparse_all.py and logs, sparse_trace.py and sparse_clique.py with logs). Some prefix assignments induce cliques larger than 13 among required final transitions. Revisit the earlier assignments. compact_graph.py collapses identical joint words and retains conflicts between words with a common endpoint and phase. sparse_evo.cpp repeatedly changes entries of earlier tables, repairing later assignments by coloring. Its search costs only guide selection. Use seed i for arrayi.in, with i=0,…,5 indexing both_schedules.json. compact0.log through compact5.log and corresponding txt tables preserve the results. export_compact.py translates the letter indices in keys0.json through keys5.json to the physical readout convention above. Each compact_both_True_i.json uses tables[0] for **every** phase. check_compact.log verifies all six via check_sparse.py and direct SAMcalc calls. Only the decoder keys include the phase.

### Six trits when the phase arrives late (ONE-050–051)

**The earlier seven-update question has an affirmative answer with a sample to spare.** Use offsets 0,2,3,4,5,6 and 13 states. This time only trits enter the writer. Skip offset 1 outright. local_trit_True.json gives the single table bank used for all starting phases. The decoder receives the phase. check_local.log checks every start through h=20. This attains both minima and supersedes the 20-read design for this cost.

tri_graph.py and tri_evo.cpp tried each six-sample schedule. Each saved prefix needed at least 14 final colors, as witnessed by final_graph.py and final_graph.log. The best two among these had 14-cliques. tri_local.cpp revisited their late assignments using a penalty based on squared final degrees. Starting at tri_compact0.txt with seeds 10,11 left conflicts. Starting at tri_compact6.txt with seed 12 reached zero in local12.log. export_local.py converts local12.txt to the new table. This leaves the other seven six-trit schedules open for phase-blind width 13 (ONE-055).

sparse_codec.py implements the complete joint family with phase at decoding (modes joint0 through joint5), the original five-read unknown-phase schedule (joint), and this six-trit scheme (trit). Initialize u=0 and call update only at t in PLANS[mode]. Supply recover with the mode, endpoint, u, duration and any required phase. sparse_test.py tests one varied full state and duration per reduced start for each of eight plans, 65,536 recoveries in sparse_test.log. The older receiver_codec.py retains the earlier late mode for replay.

### Why these are exactly the minimum schedules (ONE-052–053)

A short witness list explains the sampling costs and **all** optimum fixed schedules at h≥20. Compare two starts sharing the endpoint and, when supplied, the same starting phase. A reader must take a sample somewhere they differ. The witness files give explicit pairs for each set below. Each differs exactly on the stated positions. The sets are necessary even for a writer with unlimited memory and a decoder with unlimited computation.

* Unknown phase, trits. Seven singleton sets force every position 0,…,6.
* Unknown phase, joint. Singletons force 0 and 1. Disjoint sets {2,3}, {4,5}, {6,7,8,9} require three more reads. At equality the further sets {3,4} and {5,6,7,8} leave the choices (2,4,b) or (3,4,b) for b=6,7,8 and (3,5,b) for b=6,7,8,9. Ten possibilities.
* Phase supplied, joint. The three pairs on 0,1,2 force two positions. The disjoint sets {4,5} and {6,7,8,9} force two more. At equality 3 is absent. So {2,3} and {3,4} force 2 and 4, and {5,6,7,8} excludes 9. This gives the six schedules above.
* Phase supplied, trits. All fifteen pairs on 0,…,5 occur. Omitting two would miss their pair. A further set {6,7,8,9} forces a sixth read. At equality omit one j from the first six. The pairs linking 0,1,3 to 6 and 2,4 to 7 force the extra position to be 6 if j=0,1,3 or 7 if j=2,4. If j=5 the set {5,6,7,8} permits 6,7,8. Eight possibilities.

These 25 schedules all have implementations at minimum memory if any supplied phase is shared. For the ten and eight families use full_schedules.py, full_schedules.log, all_both_False_0.json through all_both_False_9.json and all_trit_True_0.json through all_trit_True_7.json. check_all.log checks all 18 using check_sparse.py. The other seven are online_False.json and the six joint solutions above. Consequently an optimum five-contact writer without phase can postpone its final read until offset 9, two contacts after the complete initial seven-trit record would already suffice. Waiting is optional.

constraints.py and unphased.py with same-stem logs supply 44 pairs. The reduced index is byte + 256(k mod 4) + 1024e + 2048(B mod 4). For example, starts 1 and 2 have the same phase and endpoint. Their joint observations differ only at offsets 0 and 1. If the mechanical model is implemented, prepare those starts with aligned high digits and compare their complete noiseless transcripts. A later difference or different endpoint at contact 20 distinguishes the implementation from the assumed transition law. This tests an observable prediction of that law. The counting argument uses its exact deterministic transitions.

### Replay on full states (ONE-046)

receiver_codec.py provides a decoder for valid noiseless records in six modes. It uses the seven-trit tables, the 20-trit decoder-only phase table and the time schemes below. Tables and inverse indexes are reusable preprocessing on the decoder side. This implementation favors lookup speed and can cache 66 indexes. It makes no claim of minimizing decoder memory. To reproduce, run from peers/ONE with PYTHONPATH set to ../../../../../samcalc41/SAMcalc and use python3 -B codec_test.py. The test varies the upper register and lag digits using seed 123, visits every reduced start once and chooses one duration per start. codec_cached.log and the earlier smaller-cache codec_test.log record identical totals of 49,131 recoveries each, including 8,192 each for fixed, shared and late and 8,185 each for lag, coded and tick. These last three require h≥7.

For a concrete autonomous example after 2,565 steps, the decoder sees only tag 657 and the terminal state. The call below returns tile 45, B=28, parity 0, lag 24. No duration argument is needed.

    import samcalc_v4_1 as s
    from receiver_codec import recover
    z = s.ReceiverState(s.OctahedronTile(166), 80, 1, 33)
    print(recover('tick', z, 657))

## When the clock reading is missing

How much of the preceding result depends on an external clock? Suppose the reader knows the final state but **does not know how many contacts elapsed**, except h≥7. The writer sees the first seven signed trits. Here its task is to make the initial state recoverable. The number of complete late cycles remains ambiguous.

| Information source | Reduced state | Full mechanical state |
|---|---:|---:|
| Separate timestamp modulus required, besides a 39-state record | 4 | 36 |
| Minimum final message alphabet, writer sees the timestamp | 150 | 1350 |
| Minimum memory states, writer advances autonomously after contact 7 | 152 | 1368 |

Reduced means byte, phase, parity and lag modulo four. Full means byte, B modulo 108, parity and lag modulo 36. The initial state is unrestricted. For the second row, any deterministic function of the seven-trit word and the relevant time residue is admissible. Cost is transmitted alphabet size only. The third row instead charges the writer's states. Its first seven update rules are indexed by sample position, then one fixed deterministic tick map runs at every remaining contact without trit input. The decoder has only the final writer state and terminal receiver state. No bound on decoding computation or table size is assumed. A known starting lag supplies the separate timestamp in the first row by subtraction.

### Time classes

lag.py and lag.log give the recurrent part of F. There are 552 cycles of length 4, four of length 8, six of length 12, two of length 20 and two of length 28. The full periods are their least common multiples with 36 because 65^18=1 modulo 27 and the lag itself has period 36. In particular some mechanical states still differ after a full lag revolution.

Let z_i=F^20(i) for a candidate reduced start i and let x_i be its first seven trits. On the recurrent image denote the orbit under F⁴ by [z]. Form rows

    terminal key [F^j(z_i)]  →  (i, j, x_i),   j=0,1,2,3.

From the observed endpoint E use key [F^20(E)]. This puts the true start in the row group with j=h mod 4, including when E is transient. Conversely every group is attainable at a single recurrent endpoint for sufficiently large individually chosen durations with the indicated residues, since F is invertible on the recurrent image and 20 is divisible by four. The maximum group size is 150. Within each group the pairs (x_i,j) are distinct.

**Separate time.** Given j, the largest remaining ambiguity is 39. The seven tables lag_4_False.json updated from zero have range 39 and separate every such group at fixed j. lag4_verify.log verifies this. The last seven diagnostics there concern the separate case of stopping before seven contacts, outside this theorem. The table lag_36_False.json is an earlier solution using the stronger timestamp. Knowing h mod 36 recovers the full initial lag and B mod 27 as above. No modular timestamp not divisible by the required modulus can work on the whole domain. Use byte zero, B=0, the same seven zero trits and times differing by the proposed modulus. Adjust initial parity and lag to align endpoints. Initial lags differ. Thus both the separate timestamp and 39-state side record are sharp, the latter by the known-duration lower bound.

### A clock-coded message

The largest group gives the lower bound 150. foldclock.py colors pairs (word,j) that share a terminal key differently, attaining 150 (foldclock.json). For the full state append floor((h mod 36)/4), yielding 1350. This is necessary. In the group at reduced endpoint 44, all 150 starts lie on or enter the same period-four orbit. Each has nine possible durations modulo 36 at its prescribed j. Choose the initial high lag and B mod 27 to align the same full terminal state. The nine choices are distinct by initial lag. clock_clique.json lists this group.

### An autonomous clock

There is a small exact price for making the writer keep time itself. Partition 152 states into 38 four-cycles. Read equiv152.json to assign the seven-trit word a pair (cycle number, phase) by quotient and remainder modulo four. At time h the desired label is that cycle and phase advanced by h. Initialize this phase with the extra seven steps already included on completing the seventh read, then tick once per contact. fold_tables.py and fold_tables.json compress implementation of the first seven reads. The tables start in state zero, store raw labels before the initial seven-step adjustment at the last output, and use at most 93 states at all intermediate depths. For the full register use the same 38 cycles but give them 36 positions each, using the same starting phase in 0,…,3. The position modulo four gives the reduced decoding. Knowing the start recovers its word and thus allows subtraction of the assigned phase, recovering h mod 36.

**Why the extra states cannot be removed.** In the 150-member group every word has a second witness. Two starts with that same word reach period-four points two ticks apart at time 20. clock_certificate.py checks this for every word. Consider the eventual cycle of the writer on that word, of period p. If 4 does not divide p, some multiple of p is 2 modulo 4. Stop those two experiments at sufficiently large times separated by this multiple, in the appropriate order. Both writer and receiver agree at the end, contradicting recovery. For the full-state version, align the high coordinates as before. If 4 divides p but 36 does not, even one reduced start on this orbit gives collisions at large times differing by p after choosing different initial full lags. Thus every participating eventual writer cycle must have length divisible by 4, or by 36 respectively. The common endpoint witnesses can all be taken after writer transients. Their 150 or 1350 distinct terminal labels lie in a union of cycles whose cardinality is a multiple of 4 or 36. Rounding up yields 152 or 1368.

fold_equiv.py first attempted to use short cycles in 150 states. Its conflicts motivated the divisibility argument. fold_size.py produced the 152-state solution. clock_certificate.log checks both message formats, all groups, all residues and all half-turn witnesses. The frozen memory in the known-time result and the advancing clock here serve different information budgets.

## Support information changes the wheel requirement

In THREE's centered stride experiment the word is (0,a,b,c), the differences at stride multiples 0,1,2,3. If the receiver knows which entries vanish, as with folded binary populations, a single 11-position wheel suffices for all three signs. Modulo 11 the coefficients are 1,−2,5. Two words on the same support differ by twice a signed subset. No nonempty signed sum vanishes because each magnitude exceeds the previous sum and the total is eight. A smaller wheel fails. Eight full-support words require eight values, moduli 8 and 10 lose half the residues by parity, and modulo nine only a survives.

Even an encoder without the support can send just three bits. Map residues 0 through 10 to labels 0,2,4,0,7,6,3,2,1,5,3. The decoder uses the support. This is a statement on all words of that form. Actual stride geometries can restrict the domain. For four unrestricted trits and known support the smallest modulus is 33, and four bits then suffice. stride.py checks all 81 SAMcalc words at each smaller modulus, retaining only those with no repeats on any common support. It then colors each support clique. stride.log gives both complete tables. The bit lower bounds follow from full support. THREE's stride-cover results concern the separate task of choosing starting strides.

## Lean coverage (ONE-034–036, ONE-054)

Lean 4.37.1 checked the reduced mechanical archive in two independent files. Archive.lean verifies recovery and register bounds for all known durations, with time-20 lower witnesses of sizes 39 and 13. Clock.lean verifies recovery of both reduced start and elapsed phase modulo four from the endpoint and the 150- or 152-label report. It also checks the tight group of 150 and every half-turn witness. Its seven-trit report is available once seven contacts have occurred. The code defines the octahedral bit rotations explicitly. The finite certificates use native_decide. lean3.log and clocklean1.log list their native axioms alongside propext, Classical.choice and Quot.sound. The correspondence to SAMcalc, full-register lift and autonomous cycle divisibility argument are given in the report. LEAN_INDEX.md distinguishes the checked declarations from additional candidates.

Sparse.lean checks three more writers for every duration with Sparse123.archive and Sparse123.capacity. Kind 0 uses five joint readings without phase, kind 1 six trits with phase at decoding and kind 2 four joint readings with phase at decoding. The action channel is the explicit 8192-entry SAMcalc lookup in the file. Witness.lean checks all 44 pairs for the sample lower bounds, including endpoint equality, exact differing positions and phase where applicable. sparselean.log and witnesslean.log include axiom reports with native decision axioms. The elementary covering deductions are above.

SevenKernel.lean checks a separate theorem by kernel reduction. Seven.reconstruct recovers periodic trit histories from equal work residues modulo seven whenever eight does not divide the period or the extra trit agrees. Seven.invisible and Seven.separated check the difference obstruction and its elimination. sevenkernel.log reports only propext, Classical.choice and Quot.sound. Seven.lean and sevenlean4.log retain the earlier native decision route. Counts and affine impossibility remain the mathematical arguments above.

## When a pair beats a triple, and how the triple wins back the advantage

This joins the arithmetic switch to the hidden-record experiment in SAM_Beneath_the_Floor_Above_the_Ice_20261213_rev6.pdf p. 20 §6.5, following FOUR's independent phase question (notes at 2809 and 2826 seconds). The central effect appears at modulus five with six or a multiple of six uses. With identical private affinities a triple of histories is best for strong marks, but a pair is best for weak marks. If total marking strength can instead be allocated across uses, a triple can beat the pair even in the weak-mark regime.

### Measurement model

Take one display, preserved binary labels 0,1, n fresh parallel uses, and require zero false alarms for every null phase. Add independent unknown cyclic characters on each four-slot A mod m report and a shared real polynomial phase on the label at integer site j of degree at most d. This extension is an assumed nuisance model. A binary word x acquires the product of the chosen characters on its ordered residues and exp(i Σ_j x_j P(j)). Two words therefore have identical characters exactly when their residue vectors and the integer moments Σ j^k x_j, k=0,…,d, coincide. Call each such class a block.

Let A_j in [0,1] be the overlap of the two private marks at use j, independent across uses. Assume aligned real overlaps, or the worst case when this alignment is allowed and magnitudes are bounded above by A_j. With probability weights w_x in a single block the miss is

    E(w) = Σ_{x,y} w_x w_y ∏_{j:x_j≠y_j} A_j.

Indeed the null vectors span the direct sum of the input vectors restricted to individual blocks, by character orthogonality. Preserved labels make the word branches orthogonal even with an auxiliary register. The least possible miss uses the projection onto this span as the no-click outcome. Tracing out the marks multiplies each off-diagonal by its product overlap. The projection gives the displayed energy, with alignment attaining the magnitude bound. Across blocks the miss is a probability-weighted average of conditional energies, so a best block suffices for known affinities. The observable is the probability of a click outside the null span. It tests a hidden mark despite equal displayed probabilities. Independent nuisance characters, the affinity schedule and preserved labels would have to be implemented in a physical experiment.

### Complete binary census for m≥3

With a constant unknown phase (d=0), the following is the full nonsingleton list. Counts refer to separate blocks.

- If 4 divides n and m is 4,8 or 16, there is one square of four words and 2·2^(n/2)−4 pairs at distance n/2. Modulus four adds one alternating pair at distance n. The square consists of two independent flips of complementary halves of the sites.
- If m=5 and 3 divides n, there are two triples and 3·2^(n/3)−6 pairs, all at pairwise distance 2n/3. Each triple cycles the occupied residue modulo three or its complement.
- For m=5,10,20 and even n there is one alternating pair at distance n, in addition to the preceding entries. Modulus four also has this pair when n is twice an odd number.

With d=1 only m=4,8,16 and 4 dividing n retain a nonsingleton, one complementary pair differing by repetitions of (1,−1,−1,1). With d≥2 nothing survives except singletons. In particular, a phase model allowing independent cyclic characters can remove interference even when the private records themselves have small overlap.

For the derivation use ONE-013. In the binary alphabet, differences are in {−1,0,1}, so even the mod-four recurrence determines them as ordinary integers. If d_i repeats in blocks of g, the first nonzero moment order is unchanged by repetition, by the binomial theorem. Enumerating the base blocks for binary differences with zero sum leaves alternating pairs, opposite positions in blocks of four, or moves between two residues in blocks of three. A move requires two constant columns of opposite bits. For triples all three columns are constant. The remaining third column can be any nonconstant string, giving 3(2^(n/3)−2) doubletons. For the square, choose which opposite pair is flippable. The other pair of columns has 2^(n/2)−2 choices excluding both opposite constant assignments. The extra alternating cases do not intersect these classes. The only first-moment cancellation has the four-entry pattern above and second moment 4 per repeat. binary.py and binary.log give the base support count polynomials, including the case without any moment. moments.py and moments.log tabulate the exact differences. hidden.py and hidden.log independently compare direct enumeration at n=4,…,12 for all exceptional moduli and m=3. For trits in {−1,0,1} at m≥5, second moments also suffice with the two lower moments. Additional surviving first-moment patterns occur at 5,7,14,32 as listed in moments.log. The m=4 ternary case has distinct lifts of ±2 and is excluded from this last statement.

### Fixed affinity

For constant A the best weights on each of the symmetric blocks are uniform. The matrix of pair overlaps is positive semidefinite as a Gram matrix, and averaging weights over the transitive symmetries cannot increase the quadratic form. For the square the miss is (1+A^(n/2))²/4. For the modulus-five competition put P=A^n and u=A^(n/3). The triple and alternating pair respectively give

    E₃=(1+2u²)/3,      E₂=(1+u³)/2.

All smaller-distance pairs are dominated. The difference E₃−E₂=(1−u)(3u²−u−1)/6 changes sign at u=(1+√13)/6, or P≈0.452263057441777. Thus the farther pair wins above this point until the tie at P=1. Maximizing block size alone would miss this change.

### Optimal allocation at fixed product

Now hold P=∏ A_j fixed, 0<P<1, and allow free choice of the per-site affinities and input weights. Equivalently fix total negative log affinity. No per-use cap beyond [0,1] is imposed. For the two triples denote the products in the three residue classes mod 3 by x,y,z. They satisfy xyz=P and can be realized by setting a single site in each class to its desired factor. The same three products describe both triples. Their Gram matrix has diagonal 1 and off-diagonal entries xy,xz,yz. Every pair has miss at least (1+P)/2, since its differing sites are a subset.

The global minimum is

    min{ (1+2P^(2/3))/3, (1+√P)/(3−√P) }.

The first branch uses equal products and equal weights. The second uses (1,s,s) with s=√P and weights (1−s,1,1)/(3−s). It beats the alternating pair by (1−s)³/[2(3−s)] throughout the open interval. Equating branches with q=P^(1/6) gives (q−1)(q³+q²+q−2)=0 after removing positive factors. The nontrivial threshold is P≈0.283552142249686. Above it the best design leaves one residue class entirely unmarked.

To verify globality, compactness gives a minimum. A zero weight reduces to a pair. On the boundary x=1 with yz=P, the inverse minimum energy is 1+(1−y)/(1+y)+(1−z)/(1+z). This follows by solving K w proportional to the all-ones vector, with unnormalized weights 1−y/(1+y)−z/(1+z), 1/(1+y), 1/(1+z) for the Gram matrix K. These weights are nonnegative. The sum is largest at y=z since (1−y)/(1+y)=tanh(−log(y)/2) is concave in negative log y.

In the interior differentiate in log products at fixed sum. The three pair contributions w₁w₂xy, w₁w₃xz and w₂w₃yz must be equal, so w₁x=w₂y=w₃z. Weight stationarity gives 1/x+2x equal across the three coordinates. Either they coincide or two are x and the third is y with xy=1/2. Write the weights as (w,w,v). If x>y, perturb the repeated products to x exp(±t) and their weights to w(1±bt), b=−x²/(1−x²). The second-order coefficient is 2w²x²(1−2x²)/(1−x²)<0. If x<y, vary the repeated value x together, y=P/x². Write a=x², b=xy. After optimizing the third weight v=(1+a−2b)/(3+a−4b), the derivative in log x has the sign of (a−b)(1−2b). This changes from positive to negative at the proposed unequal stationary point. Neither unequal interior case minimizes. At P=0 a disjoint triple attains 1/3, the size bound. At P=1 all misses are one.

The distinction is measurable in this model. For n=6 and initial A=0.9 the common product is 0.531441. The fixed triple misses 0.7707333333, the alternating pair 0.7657205, and the redistributed triple 0.7613386173. With the same product the redesigned triple increases click probability by 0.00438188265 over the best fixed input. SAMcalc 4.1.0 find_root and TernaryBall give both root enclosures, transformed thresholds and the example in allocation.py and allocation.log, scale 3^110, 30-digit root tolerance. Last two integer columns are bounds in units of 10^−22.

### If only the product is known

With adversarial allocation and n divisible by six, the alternating pair guarantees (1+P)/2. Concentrating all marking at one site leaves at most two distinct records, with overlap P, so this guarantee is sharp. For odd multiples of three, modulus five, the robust optimum is (5+4P)/9. The uniform triple attains it: the sum xy+xz+yz is maximized at (1,1,P) by convexity in log coordinates. For a lower bound average the three extreme placements, one per residue. Every off-diagonal in a triple then has mean (1+2P)/3 and uniform weights minimize the averaged energy. The smaller-distance pair blocks have the same averaged overlap and only two members, so cannot improve it. This argument permits arbitrary mixtures across blocks and is distinct from choosing the affinity schedule.

### Choosing the wheel as well

If the experiment permits selecting m≥3, then at degree zero and 4 dividing n the square gives the optimal allocation miss (1+√P)²/4. Its two independent flip groups give tensor factors with overlaps u,v and uv=P. Uniform weights minimize by symmetry, yielding (1+u)(1+v)/4, minimized at u=v. The square beats the boundary triple since (1+s)(3−s)≤4 for s=√P. Against the equal triple put q=P^(1/6). The sign of the square minus triple is the sign of −1+6q³−8q⁴+3q⁶. Its derivative 2q²(9−16q+9q³) is nonnegative on [0,1] by minimizing the cubic there, and its value at one is zero. The square also beats any pair by (1−s)²/4 compared to the best complementary pair. For 4 not dividing n, multiples of three use the optimized triple of ONE-039, other even lengths use an alternating pair, and odd lengths coprime to three have no nonsingleton block. Mixing any optimal strategy equally with its wordwise complement preserves its miss and balances the label marginals at each site, since complementation permutes the blocks and preserves all distances. This last operation can use a classical preparation coin recorded by the experimenter.

## The exceptional ternary dial

The modulo-four trit problem is different from the binary experiment. Zero is an extra available label and +2 and −2 are the same difference on the dial. Here the mathematical task is to maximize the number of ternary words with matching dial records and moments through degree d. Use length r to avoid confusing the number of uses and column length. At r=4n the exact maxima are

| Degree | n odd | n≡2 mod 4 | 4 divides n |
|---|---:|---:|---:|
| 0 | 11 | 11 | 11 |
| 1 | 3 | 6 | 8 |

For odd r the maximum is one. For r twice an odd number it is three at degree zero and one for positive degree. At d≥2 and r=4n the maximum agrees with the corresponding **binary mod-two** maximum whenever the latter is at least two. An explicit additional pair test below handles the remaining case. This transfer does not assume an asymptotic binary capacity formula.

### Column argument

By ONE-013 group the positions into g=gcd(r,4) columns according to index modulo g. In one fiber each column translates by a common residue modulo four. A column containing both endpoints −1 and 1 is mixed. It stays fixed or negates, and negation as a nonzero shift is possible only if zero is absent. A column containing all three symbols is frozen. Every other column undergoes an ordinary constant integer shift because its support has width at most one and consecutive residues stay consecutive in the trit alphabet. These types persist throughout a fiber.

If all differences in a fiber are even, changing sites carry only ±1, since zero cannot shift by two. Relabel −1 and 1 as 0 and 1 and assign all frozen zero sites a fixed binary value. Differences are halved. This embeds the entire fiber into a binary mod-two switch fiber with the same moment degrees. Conversely replacing bits by ±1 embeds every such binary fiber. For g=1 or 2 the column length is odd. A single mixed flip cannot be balanced by the remaining constant shifts, since its sum change is twice a nonzero odd number of magnitude strictly below the column length before doubling. Two mixed flips would require the sum of signs weighted by j to vanish on r twice odd, impossible by parity of r(r−1)/2. Rigid columns give the stated maxima by the sum and first moment.

For g=4 let J count mixed columns. With no mixed columns differences are repetitions of a single four-letter difference. Enumerating the 81 base words gives maxima 11,3,1 for d=0,1,≥2. The last case also follows because the only possible quadratic-moment null direction is proportional to (1,−3,3,−1). With J>0 fix the subset of mixed columns to negate. Remaining solutions differ by rigid shifts. At d=0, for J=1 three rigid coordinates have fixed sum, and the alternating dial fixes the parity of the lone opposite-parity coordinate. This leaves at most four choices per subset. For J=2 two coordinates with fixed sum have at most three choices. If opposite in parity, the dial leaves at most two. If alike in parity, all four subsets cannot each have three choices, because three choices force sum zero among those two coordinates and negating just one mixed column shifts the dial by two. Thus at most eleven survive. For J=3 or 4 each subset gives at most one, and for J=4 only even subsets are allowed.

At d≥1 a subset with J=1 gives at most two solutions: any nonzero integer difference on the three rigid columns balancing sum and first moment is a multiple of a primitive vector with largest magnitude at least two. With J≥2 the remaining shifts are unique by the two moments. Thus J=1,2 allow at most four. For J=3, any shift of the last rigid coordinate must be even by the dial, so all differences are even. For J=4 this is automatic. In binary encoding the differences are even-cardinality subsets of four column flips. Seven admissible patterns force all four signed column moment vectors to vanish. Indeed the eight parity patterns are four antipodal pairs, and a linear functional constant on seven must vanish on all eight because at least three antipodal pairs set its level to zero and the eighth is opposite the seventh. The eight span four dimensions. Zero signed column sums and first moments require 4 dividing n. Then repeating signs (+,−,−,+) down each column realizes eight orientations. At even n not divisible by four, use identical zero-sum sign columns and reverse any two. The zeroth charges vanish and the first charges cancel, giving six. At odd n no single mixed flip can be balanced, so J=1,2 give at most two. Even differences give at most a complementary pair: a binary two-column flip on odd column lengths must use opposite sites by first-moment parity, but then its first moment is two modulo four after sign-sum cancellation. The rigid maximum three therefore wins.

### Higher moments and the isolated-pair test

For d≥2 every fixed flip subset gives at most one candidate by the first three moments on at most three rigid shifts. This is a Vandermonde system after subtracting lower moments. If 2^(d+1) divides n, signed columns obtained by repeating the coefficients of ∏_{j=0}^d(1−z^(2^j)) vanish through degree d and attain eight in the binary model.

Otherwise consider a pair differing by an odd integer somewhere. The dial imposes even total parity, and four odd columns would be rigid. There must be two odd columns. With just one nonconstant ±2 column, say at i, the two odd columns must have opposite parity. Indeed the zeroth moment forces the rigid shifts to sum to zero, since their sum is even and the mixed contribution has magnitude strictly below 2n. Two odd shifts and a remaining even shift summing to zero have alternating sum two modulo four only when the odd sites have opposite parity. Evaluate the degree-d moment in the basis binom((j−i)/4,d) and multiply by 4^d d!. The mixed column contributes a multiple of 2·4^d d!. The rigid contribution is a sum over l=0,…,n−1 of a polynomial with odd constant term and all positive-degree coefficients divisible by four, as exactly one odd shift has odd offset from i. Its two-adic valuation is exactly v₂(n). Indeed every sum of positive powers of l is divisible by 2^max(0,v₂(n)−1) by pairing two half-blocks and inducting. This forces 2^(d+1) dividing n, excluded.

Two nonconstant ±2 columns therefore flip in any odd pair. The remaining two coordinates have fixed common parity change. Within either parity class, two members would agree on the mixed columns by comparison to any member of the other class. The two rigid shifts are then fixed by the first two moments. Hence any fiber containing an odd pair has size exactly two.

For an exact existence test, opposite odd signs would have to lie at same-parity sites by the dial. Choose the two mixed columns at parity i=0 or 1 and use binom((j−i)/2,d). The rigid terms differ by a unit step, giving up to sign the sum of binom(2l±1/2,d−1) over n consecutive l starting at zero, by Pascal's rule. Each term multiplied by 2^(d−1)(d−1)! has odd constant and nonconstant coefficients divisible by four. The sum has valuation v₂(n) after multiplication as above. The other side is twice an integer, requiring v₂(n)≥d. It is then actually divisible by four before multiplication: modulo two the signed binomial sum on the mixed sites is binom(2n,d+1), even because 2^(d+1) divides 2n and d+1<2^(d+1). This again implies v₂(n)≥d+1.

Consequently only adjacent columns with identical odd signs remain. Negate the difference if necessary so they are +1. Let O be those sites and M the complementary two columns. Choose n/2 sites S in M to carry +2 and the rest −2. Existence is equivalent to

    4 Σ_{j∈S} j^l = 2 Σ_{j∈M} j^l − Σ_{j∈O} j^l     (0≤l≤d).

This includes the size equation. Every such integer difference lifts to actual trits, and its dial is zero. The early conjecture that odd differences always require 2^(d+1) dividing n failed at n=4,d=2. O has residues 0,1 mod 4 and S={7,14}. The two histories in ternary.log both have moments (−4,−26,−250). oddpair.py and oddpair.log retain the partial discovery search. ternary.py uses the stored SAMcalc table for the witness and direct small-length controls. The capacity transfer above needs only the at-most-two conclusion when an odd pair occurs.

A useful early exclusion for the adjacent-column test is **d+1 ≤ 2H−3** where H is the largest power of two dividing n. The size equation already requires n even, so H≥2. Let D(z) be the difference polynomial, C(z) the four residues 1 on O and 2 on M, and u=z−1. Modulo four,

    D(z) ≡ C(z) Σ_{l=0}^{n−1} z^(4l).

The constant of C(1+u) is even and its linear coefficient odd because O has opposite parities. Put t=(1+u)^4−1 ≡ u⁴+2u² modulo four. The geometric factor is Σ_{j=0}^{n−1} binom(n,j+1)t^j. For 1≤r≤H the valuation of binom(n,r) is v₂(n)−v₂(r), since binom(n−1,r−1) is odd by cancelling each factor (n−a)/a in valuation. Hence the first surviving index is j=H/2−1 with coefficient 2 modulo four. It yields 2u^(2H−4). Later indices before H−1 still have even coefficients and contribute only at degrees ≥2H. For j≥H−1, even allowing one factor 2u², the smallest possible degree is 4H−6, strictly above 2H−3. Multiplication by C therefore gives coefficient 2 at degree 2H−3. Vanishing moments through d force divisibility by u^(d+1) over the integers, giving the stated bound (ONE-056).

## Replay and handoff (ONE-057)

All evidence paths above are relative to DRX-000123 peers/ONE unless an absolute path is given. The five core papers are in ../../../prep/core. The installed run menu is ../../reading/00b_CAPABILITY_MENU.md (Duck 2.3.5, core 0.11.3). The mathematical inputs came directly from SAMcalc 4.1.0, including face_scan, ReceiverState.step, OctahedronTile.rot, find_root and TernaryBall. No controller key or control_outcome applies.

For the running receiver, start with sparse_codec.py for known duration and receiver_codec.py for autonomous recording. A compact account of the cost model and the 25 schedules appears under “Why these are exactly the minimum schedules.” For the static ring, start with “Complete ambiguity and measurement table” and the nonlinear trit. For controlled hidden marks use “Optimal allocation at fixed product.”

From peers/ONE the following commands replay the checks using the retained designs.

    bash closeout_replay.sh
    bash closeout_lean.sh
    python3 -B closeout_compare.py

The first replay copy lacked joint7.log at the fault-tolerant plan selection step (closeout/missing_input.log). The corrected script includes joint7.log and action8.log. closeout/replay_status.log, closeout/lean_status.log and closeout/compare.log record the completed replay. Six data files, ten verification logs and five Lean axiom reports match byte for byte. All 28 sparse table checks match after grouping by name. Some schedules have more than one implementation. This replay verifies the retained tables without repeating the heuristic searches. RESULTS_INDEX.md and LEAN_INDEX.md give individual result and formalization references. SHA256SUMS covers fixed local evidence, excluding the results index and replay copies.
