# TWO | A rotation with 21 possible carries

A rotation can read two integers one pair of balanced trits at a time, starting at the units. Each trit is −1, 0 or 1. The pair gives a real and an imaginary digit. For the calculator’s built-in 3–4–5 rotation, exactly 21 different reminders of the past suffice, however long the input. Each reminder is a point inside an octagon.

**Keywords** balanced ternary, rational rotation, Gaussian integers, finite transducer, lattice points, entropy, hidden state, Fisher information, almost periodic sequences, collision statistics, discrepancy, systematic sampling, integer schedules.

For example, rotate 1 by U=(3−4i)/5. Its lowest digit is i since 5 is −1 modulo 3. Save (U−i)/3=(1−3i)/5. Feeding zeros continues the expansion. At any stopping point the emitted prefix Y and carry c give the exact rotated input prefix UX=Y+3^k c after k steps. Read Y as a residue modulo 3^k in each coordinate. The saved carry accounts for the entire difference from the exact rotation.

## Try the first digit in Puck

Enter these three scalar requests separately.

    trits 3
    trits -4
    trits 5

Read the rightmost symbol in each answer. The residues are 0, −1 and −1. Dividing the first two by the third modulo three gives the pair (0,1), or i. These are documented Puck inputs. The tested Python example below continues from one digit to the full set of possible carries.

## Try it with the engine alone

Save this Python example in a folder with the staged SAMcalc 3.0.0 module, or use it from the peer folder as shown. The only external file it needs for the calculation is the engine. The example uses its exact Gaussian arithmetic and balanced residue operation. The list grows as new carries appear, so the loop stops precisely when every known carry has been explored.

```python
from importlib import import_module
from sys import path
path.insert(0, '../../reading')
s = import_module('02_samcalc_v3_0')
G = s.GaussianRational.from_ints
def digit(x):
    return s.bal3(x.numerator * (1 if x.denominator % 3 == 1 else -1))
states = [G(0)]
for c in states:
    for i in (-1,0,1):
        for j in (-1,0,1):
            z = c + s.U345 * G(i,j)
            y = G(digit(z.re), digit(z.im))
            t = (z-y)/3
            if t not in states:
                states.append(t)
print(len(states), states[7])
```

The output is `21 1/5-3/5i` (first_steps.txt, TWO-197). For this rotation all denominators stay prime to three. The factor inside digit uses the fact that both nonzero residues modulo three are their own inverses.

## Three experiments to try

1. **See the memory.** Run `python3 carry.py`. Start with row zero. Input (+1,0) selects the eighth entry of its nine-element list and takes the machine to state 7. The state is all that the next digit needs. TWO-01 proves the count for every reduced rotation, and TWO-04 counts closed walks directly from the rotation integers.
2. **Hide a bias for exactly two pairs.** Set a=5, b=4, so U=(9−40i)/41. Give each real trit equal probability and the imaginary trits probabilities (1,4,1)/6, independently at each step and across axes. In stationary operation every one of the 81 two-pair output words is equally likely. Three pairs expose the bias, while either axis alone stays perfectly uniform forever. In the last three rows of delayed.txt, the distance from uniformity is zero, zero, then 16641513149/8920386195840. This distance is half the sum of absolute differences between probabilities. See `python3 delayed.py` and TWO-53–54. The 177-state machine is the smallest rotation in the primitive family that hides every such marginal law for two pairs (TWO-110).
3. **Read parity with one rotation per length.** Run `python3 fifth.py`. At length ℓ use n=3^ℓ, take b nearest to 2n/5 and set a=n−b. Starting at row three compare the last number to 0.05. The next four readings to three decimals are 0.097, 0.022, 0.074 and 0.019. The reading falls above that mark on odd rows and below on even rows. This number measures the response to changing how two otherwise uniform trits are paired. TWO-119 proves the switch persists forever. TWO-120 constructs a response for any chosen period, and TWO-123 bounds the block length needed.

The same carry calculation underlies the three experiments. A fixed carry permutes the possible next trit pairs. An observer who cannot see that carry must average several possible input histories. The arrangement of those histories determines which signals survive. The octagon describes the possible carries. Grouping them by fractional coordinates reveals small pieces of a square grid. In the bias experiment, ternary digit boundaries divide the output square into nine boxes.

## How much information can a rotation conceal?

The answer depends on which records survive. Suppose someone gives us the incoming digit pairs and the emitted pairs, but removes the initial carry. Even a fixed probe can reveal it (TWO-07). Now take away the input. At stationarity with completely uniform independent inputs, every output word is equally likely. Change only the imaginary input probabilities. Each individual output axis still looks exactly uniform, however much history is collected. The dependence between them carries the evidence of the change (TWO-53).

There is a precise cost to postponing that evidence. To hide every full-support imaginary digit law through ℓ pairs, keeping the real input uniform and independent, the smallest primitive rotation needs 2n(n+1)−3 states for n=3^ℓ. The first two sizes are 21 and 177. The built-in U345 is the first member of the optimal family (TWO-110).

A different loss happens when a logger keeps records paired but replaces all output names by anonymous identifiers. Suppose the question is whether the pairing is genuine or random. In the stationary experiment of TWO-127, if there are K possible output words, one fixed unknown renaming increases the necessary sample order by a factor of √K. Repeated identifiers still reveal enough to reach this order. The exact statistic in TWO-130 weights these repetitions by how the input digits differ.

## From a calculator to a sampling instrument

Suppose each visit to a carry increments a counter. Can we discard the pairing between its coordinates? Two separate histograms leave four invisible ways to move counts around the 21-state example. A third histogram of coordinate sums recovers the full population. The first proof uses squares on a grid. A closer look reveals why even very large rotations can be handled locally. Carries sharing fractional coordinates form groups of at most six sites. No bin in any of the three histograms mixes groups (TWO-08–18).

Now reverse the experiment. Specify a desired average population, such as a rational expected number of visits to each carry. Can we realize it with whole counts while keeping all three histograms accurate? For an integral grand total, each draw can preserve the total exactly and miss every bin by less than 7/5 counts, or 4/3 for U345. Both ceilings are sharp. If Q is the least common denominator, Q draws suffice even for the best instance-specific unbiased accuracy (TWO-162–171). These are schedules of population counts. A schedule need not trace a single consecutive walk through the rotation.

Even a short systematic sample of that cycle can be controlled. With a suitable ordering, every equally spaced batch misses each site by less than two counts. Across all shortest optimal cycles, optimizing solely for the worst such sample leaves a universal bound between 7/5 and two. The lower endpoint comes from an exact four-slot example (TWO-195). The upper endpoint is sharp under simultaneous variance optimization (TWO-181). The sampling results use additional combinatorial and rational arithmetic, starting from the support found by the engine.

For a concrete choice between objectives, put five rare labels around a repeating schedule. They arise from the six-site rectangle in TWO-199. Keeping four specified pairs of labels adjacent gives the smallest average sum of squared errors. Spreading the labels to reduce the largest possible error costs 25 percent more average loss at prime periods of at least 47. At some composite periods an extra compromise appears, determined by the period modulo 120 (TWO-201).

## Reading by question

| Question | Main results | Offline entry point |
|---|---|---|
| What survives if the two coordinates are recorded separately? | TWO-07–23 and TWO-134–145, sharp uniform errors 2ε normalized and 9ε/4 with unrestricted totals. See TWO-143 for each rotation | `python3 templates.py` |
| Which operations on memory can input words realize? | TWO-24–38, including the full action count | `python3 all_actions.py` |
| How many probes identify a hidden operation? | TWO-39–44, including faulty readings | `python3 panel.py` |
| How does hidden state affect long observations? | TWO-45–71 and TWO-101–112 | `python3 hinges.py` |
| Which rotations are least sensitive to changes in pairing? | TWO-72–86, sharp minimum ratio 109/37 | `python3 boxes.py` |
| Can one calculation cover an entire progression? | TWO-87–100, exact degree-four law from the first term | `python3 block_response.py` |
| What happens across all small designs with a fixed delay? | TWO-113–118, persistent odd-even separation | `python3 family_peak.py` |
| How does a finite measurement compare to the limit? | TWO-119–126, cancellation of the leading error | `python3 cusp.py` |
| How expensive is losing the names of output words? | TWO-127–133, a sharp matching test | `python3 names.py` |
| How can we round a carry population while keeping three views accurate? | TWO-146–183, sharp deterministic and unbiased bounds, finite cycles | `python3 unbiased.py` |
| How should a repeating population be sampled? | TWO-178–196, exact variance and a worst-case lower bound of 7/5 | `python3 sparse4.py` |
| What does reducing the largest sampling error cost on average? | TWO-198–201, three or four exact choices by period | `python3 composite.py` |

The result IDs follow discovery order. Later sections refine earlier ones. Except where a wider case is stated, the parameters are integers a>b>0, coprime and of opposite parity. The rotation is U=(a−bi)/(a+bi)=(A−Bi)/h with A=a²−b², B=2ab, h=a²+b². Counts from a specified initial state and probabilities under stationary operation answer different questions. Fisher information throughout refers to derivatives at the uniform input unless a different experiment is specified. All reported discoveries are results of this exploration without a claim of historical priority. File references are relative to the TWO peer folder. GUIDE.md separates Puck inputs from Python, CAPABILITIES.md classifies the operations and RESULTS_INDEX.md locates evidence and controls. UPGRADE_INDEX.md lists eight proposed additions, starting with a resumable Gaussian digit trace. handoffs.md maps the exchange notes to the final proofs.

**Notation by topic.** A trit is one of −1, 0, 1. A pair of trits represents the real and imaginary coordinates of one digit. A carry is the exact residual passed from one digit position to the next. The fractional class of a carry is the pair of coordinate remainders modulo one. A view is a histogram of one specified coordinate or of their sum. A bin counts all sites with one particular value of that reading. The norm h of the Gaussian denominator is a squared length. In digit-block calculations M usually denotes 3^k. In the scheduling sections Q denotes a period and M the number of sampled positions.

## How a rational rotation stores the past

### TWO-01 | Counting the memory exactly

Write U=p/q with coprime Gaussian integers of equal length. The ternary digit operation requires q invertible modulo 3 (automatic since 3 is Gaussian prime and p,q are coprime with equal norms). For a digit d in {−1,0,1}² emit the balanced representative y of c+Ud modulo 3 and save (c+Ud−y)/3, beginning at zero. This is a permutation on digits for each c. Let S be the open unit square centered at zero. The integer w=qc after k digits satisfies

    pX−qY=3^k w,    X,Y ∈ 3^k S ∩ Z[i].

Indeed the update telescopes, and the congruence determines Y uniquely within the square. Hence w lies in pS−qS. Conversely for any lattice point there, take an interior real solution px−qy=w. For M=3^k choose X congruent to M times a fixed Gaussian Bézout solution’s first coordinate modulo q and within |q|/√2 of Mx by nearest lattice rounding. Then Y=(pX−Mw)/q is integral and within the same distance of My. For all sufficiently large k both are interior. This gives reachability. Distinct carries produce distinct continuations even on zeros, since identical output through every length would make their numerator difference divisible by every power of 3. Thus the count is minimal for deterministic low-first synchronous output.

For p=a−bi and q=a+bi with a>b>0 coprime of opposite parity, the four generating segments have vectors p,ip,q,iq. They are primitive and pairwise nonparallel. The centered polygon has integral vertices since the sum of these vectors is even coordinatewise. It has eight boundary lattice points. Its area is the sum of absolute pair determinants (each added segment sweeps its length times the perpendicular width of the earlier sum). This gives 2(a²+b²)+2(a²−b²)+4ab. By Pick’s formula the number of states is **4a(a+b)−3**. In particular (2,1) gives 21. See carry.py and carry.txt for every transition in lexicographic digit order.

### TWO-02 | How often does the reminder vanish?

Let v_k count input prefixes by state in carry.txt order, with v_0 concentrated at zero. Multiply on the right by the transition multiplicity matrix T at each step. The first four rows of counts printed below the transition list satisfy v_4−9v_3=v_2−9v_1 componentwise. Multiplication by T propagates this identity forever. Thus v_k is a sum of modes 9^k, 1 and (−1)^k for k≥1. At state zero the counts 1,13,121 give (9^k−3)/6 for every k≥1. Under independent uniform pairs the limiting probability vector is (v_3−v_1)/720. In units of 1/120 its entries are

    20 3 8 3 8 8 3 8 3 12 12 12 1 1 12 1 1 1 1 1 1

TWO-03 measures its entropy in nats via GEN5_ENTROPY, key TWO_CARRY_LIMIT in entropy.return (exact rational enclosure). This measures the carry alone.

### Reproduction

Run python3 carry.py from the peer folder with ../../reading/02_samcalc_v3_0.py present (SAMcalc 3.0.0, SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a). The staged module imports directly. Gaussian arithmetic and bal3 are built in. The menu has no balanced Gaussian digit transducer, so Python composes those operations and counts paths. The live menu was read via the installed CURRENT_REVISION/capability_menu.py --context Duck after the root wrapper could not find its script. Native entropy uses Duck 2.3.5 core 0.11.3 at 192 bits.

**Reading the archive.** All eight native submissions completed. For each stem below, the input is stem.json, the submission receipt is stem.submitted.json and the saved native view is stem.return. No native return included a control_outcome field. Local controls are identified separately. The saved views can include a trailer following the JSON object, so read the leading object as in verify_decoder.py.

| Result | File stem | Key | Operation |
|---|---|---|---|
| TWO-03 | entropy | TWO_CARRY_LIMIT | GEN5_ENTROPY |
| TWO-14 | rectangle | TWO_RECTANGLE | GEN3_COMPLEX_PRODUCT |
| TWO-46 | ALPHA | TWO_MEMORY_ALPHA | GEN5_LOG_EXPRESSION |
| TWO-46 | BETA | TWO_MEMORY_BETA | GEN5_LOG_EXPRESSION |
| TWO-46 | evalALPHA | TWO_EVAL_ALPHA | GEN5_LOG_EVALUATE |
| TWO-46 | evalBETA | TWO_EVAL_BETA | GEN5_LOG_EVALUATE |
| TWO-52 | biasINPUT | TWO_BIAS_INPUT | GEN5_ENTROPY |
| TWO-52 | biasOUTPUT | TWO_BIAS_OUTPUT | GEN5_ENTROPY |

Run `python3 record_check.py` offline to check the index structure, file references and receipt metadata. The saved inventory in record_check.txt covers 201 entries, including intermediate derivations, diagnostics and controls. The number of entries differs from a count of independent theorems.

**Evidence notes.** The index distinguishes intermediate attempts even when the proof below incorporates their corrections. TWO-16 is the overinclusive shape search in TWO-13 and TWO-17 the saved-return parser correction in TWO-14. TWO-23 is the independent group budget counterexample in TWO-21. TWO-27 records the stopping exceptions in TWO-25–26. TWO-34 is the finite closure in TWO-33 and TWO-35 the corrected periodic enumeration in TWO-32. TWO-61 is the failed three-bin test in TWO-59. TWO-78 records the off-line exceptions in TWO-77.

### TWO-04 | Counting every closed path without building the machine

The octagon also determines *time*. Set h=a²+b², A=a²−b², B=2ab for the same coprime opposite-parity pair as TWO-01. With rows indexed by starting states and columns by ending states, the digit multiplicity matrix satisfies for every k≥1

    tr(T^k) = 9^k + 2·3^k + 2 Σ_{d in (h,A,B)} (gcd(3^k−1,d)−1).

For U345 at k=4 this gives 6561+162+14=6737 closed paths with specified starts. See spectrum.py and spectrum.txt for independent path counting using the composed SAMcalc transition rule at five rotations, k=1 through 12. Columns after each parameter header give length, observed trace, formula, residual after the first two terms. Python handles graph bookkeeping and the integer comparison.

**Derivation.** Set m=3^k−1. A closed path based at w requires pX−qY=mw, with four scalar coordinates ranging from −m/2 to m/2 inclusive. Conversely if this yields an interior integral w, the equation uniquely forces the output Y by reduction modulo 3^k. All intermediate carries are reachable by prefixing a path to w. Integral w on the boundary must be one of the eight vertices by primitivity. Each vertex has exactly one preimage, since a strictly exposing linear functional forces all four extremes. Subtract eight from the number of solutions modulo m.

The four columns of the congruence are p,ip,−q,−iq. Each scalar residue occurs once with an extra copy at m/2. Translate all by m/2, preserving the congruence because p−q is even. Expand the product of four weights (1+indicator of zero). With no fixed zeros the count is m² because the columns span the integer plane by Gaussian coprimality. With one fixed zero any remaining triple still spans it: its three minors have absolute values h,A,B of gcd one. This gives 4m. With two fixed zeros each surviving pair has primitive first column, so integer row operations put it along the first axis at unit length. The second coordinate then gives gcd(m,absolute determinant) solutions, each fixing the first coordinate uniquely. Each determinant occurs twice. Three fixed zeros give four solutions in total by primitivity, and four fixed zeros give one. Combining terms and subtracting eight yields the formula.

**Full spectrum with multiplicities.** Remove all factors of 3 from each d to get d*. Multiplication by 3 permutes the nonzero residue classes modulo d*. Its kth power has gcd(m,d)−1 fixed points. Thus all positive power traces match those of one block 9, two blocks 3, and two copies of each such permutation. Add 2Σ(d−d*) zero eigenvalues to match dimension since h+A+B=2a(a+b). Newton identities determine the characteristic polynomial. In particular U345 has four zero eigenvalues. This argument gives algebraic multiplicities, with the behavior of powers addressed next.

### TWO-05 | Why beginning at zero saves a whole order of error

For any start w and finish t the path count equals

    9^k π(t) + 3^k L(w,t) + periodic remainder,

for all sufficiently large k. Here π(t)=area{z in S : Uz−t/q in S}/h. The remainder has period dividing the least common multiple P of the multiplicative orders of 3 modulo h*,A*,B* (order one for modulus one). L(0,t)=0. Thus uniform independent digits from zero have absolute probability errors O(9^−k), while some nonzero starts have errors of order 3^−k.

**Derivation.** Write M=3^k and choose Gaussian integer solutions pX_s−qY_s=s, linearly in s by Bézout. The paths correspond exactly to lattice points z satisfying

    Mt_X − X_w + qz ∈ MS,     Mt_Y − Y_w + pz ∈ MS,

where t_X=X_t and t_Y=Y_t. This parametrizes the whole solution set by coprimality. At w=0 the polygon scales exactly with M, with area M²π(t) by changing variables to the normalized input. Any fixed w shifts its supporting lines by constants. Each vertex is eventually affine in M because intersections and feasibility tests are affine and there are finitely many. Area by the shoelace formula is eventually quadratic with the same leading term. Each vertex modulo the integer lattice is eventually periodic in k with period dividing P: the slope denominators divide twice a pair determinant by Cramer's rule. The factor two is harmless since A,h are odd and B even, but **for even B use modulus 2B*** unless the half-offset cancels. In fact for any pair the two line equations for twice the slope have odd right sides. For even determinant the primitive normals agree modulo two, so both Cramer numerators are even. For odd determinant the extra factor two has order one. This establishes the stated P.

Here is why the lattice count differs from area by an eventually periodic bounded quantity. Tile the plane with unit squares centered at lattice points. Only tiles touching the boundary contribute to the difference between center count and area. Along a single edge the primitive integral normal has half-integral noninteger offset, since M is odd. Translation by a primitive tangent vector preserves the tile pattern. Over one period the signed discrepancies sum to zero: inversion about a point of the line with doubled coordinates integral maps the lattice to itself and exchanges the two sides. Such a point exists by primitivity. More explicitly, group the centers whose tiles meet the infinite line into translation orbits under the tangent. Each orbit contributes one center per half-open projected period, and inversion pairs orbit contributions with opposite signs. No center lies on the line. Cut off a fixed sufficiently long distance at each vertex so the remaining edge strips see only one line. This is possible for growing edges by fixed angles and positive limiting polygon area. Edges of bounded length are constant up to translation and may be included in the corner regions. Whole periods cancel, and the leftover strips and corner patterns depend only on endpoint coordinates modulo the lattice and fixed directions (the tangential length modulo a period follows from the two endpoint classes by primitivity). Consequently they repeat. This gives the claimed expansion, with no linear area term at w=0.

Finally T acting on either coordinate function of w gives 3 times that function: both input and output digit sums vanish by permutation. Hence a nonzero starting coordinate retains exactly 3^−k of its value in expectation and cannot converge faster in all probabilities. The expansion also excludes nontrivial Jordan blocks for every nonzero eigenvalue. For actual computations one may safely start the periodic formula after the zero eigenvalue multiplicity in TWO-04, since only the nilpotent part can delay it.

### TWO-06 | Ten rotations and one output

Suppose only the final stream matters after r≥1 successive U345 rotations. The same modular prefixes are obtained by U345^r, since each pass respects every power of three. Take a>b to be the sorted absolute coordinates of (2+i)^r. The numerator and denominator remain coprime because their bases are. Thus a,b have no common rational prime, have opposite parity by odd norm, and neither vanishes since the norm exceeds one and the coordinates are coprime. Sorting and changing signs introduces at most conjugation and a unit, both digit relabelings. The exact minimal state count is again 4a(a+b)−3, of order 5^r since a²+b²=5^r. At r=10 this is 41,791,789 versus 16,679,880,978,201 formal tuples of ten individual registers. These are sizes of state alphabets. A streaming implementation can store individual registers without allocating the product table. The comparison makes no assumption that all tuples are reachable. See cascade.py and cascade.txt, giving r,a,b,minimal count,formal tuple count. Graphs were explicitly built for the sorted parameters through r=3.

## How to recover the lost coordinates

### TWO-07 | A two-tick memory reader

The 21 reminders can all be read by feeding two zero pairs. For example if the two outputs are i then 1−i, their balanced value is Y=3−2i. Multiply by 2+i to get 8−i. Centering each coordinate modulo 9 gives −1−i. Divide by 2+i to recover the initial carry (−3−i)/5. The complete dictionary is in probe.txt (carry, output value, numerator).

More generally use the parameters of TWO-01. After any known k-pair probe X, the original numerator w satisfies

    w ≡ qY−pX (mod M),   M=3^k.

The largest possible absolute coordinate of w is a+b−1. Indeed the projection of pS−qS on either axis has radius a+b, and all integral points strictly between the ends on the axis belong by reflection symmetry and convexity. Therefore the least worst-case length is **ceil(log₃(2(a+b)−1))**. Centered residues suffice. For any smaller M two axis points differ by M and force the same output on any common probe. Even adaptive choices coincide until a difference appears. At (4,1) and (4,3) the first two outputs give 77 possibilities in both cases, yet the second rotation needs a third pair. See probe.py and probe.txt for seven cases, reporting parameters, state count, distinct zero responses by length and distinct real coordinates.

If future inputs are hidden independent uniform pairs, every output word is equally likely for every start by the digit permutation. Thus the probe information depends entirely on knowing the input.

### TWO-08 | One axis forever

With only the real output and known inputs one can distinguish exactly 2a(a+b)−1=(N+1)/2 classes among N states, regardless of adaptive input selection given unlimited time. Indeed the real output prefix is the balanced residue of Re(c+UX), independently of the other component of c. Distinct real parts eventually separate even with zero input.

Put D=a(a+b). The carry lies in K=US+S, on the lattice (1/q)Z[i]. Its real coordinate is t/h for integer t=ax+by with w=x+iy. The open horizontal projection has radius (1+(A+B)/h)/2=D/h. For each integer |t|<D the whole vertical line at t/h has a lattice progression of spacing one by coprimality (the solutions differ by multiples of iq). The vertical section of K has length strictly greater than one, since the horizontal coordinate can be made as the sum of interior projections from the two squares, giving an open interval of positive length from US plus a unit interval from S. Thus all 2D−1 values occur. Each has at most three states since the total vertical span is less than three. Imaginary readings obey the same law by quarter turn.

### TWO-09 | How much do separate histograms forget?

Suppose we have many runs with an arbitrary distribution on the possible carries. We keep both exact coordinate histograms but discard which readings belonged together. There are exactly **h−1 independent invisible changes** in the joint law, measured as the dimension of the real kernel of this marginal map. Every change is a combination of adding equal amounts at opposite corners of a unit square and subtracting at the other two. Small changes in any such direction are feasible at a strictly positive distribution.

A square with vertices c,c+1,c+i,c+1+i lies in K precisely if its center lies in US. Indeed requiring the four vertices to satisfy each strict supporting inequality for K subtracts the support of the closed unit square from its right side. The inequalities left are those of US plus redundant axis bounds. Multiplying by q, allowed centers become points of q(1+i)/2+Z[i] inside pS. Translating by the negative shift makes a lattice square of area h with primitive sides, since p and q have opposite-parity coordinates in the same positions. Pick’s formula gives h−1 interior points.

To see completeness, use the bipartite graph of real and imaginary readings with one edge per state. Zero marginal changes are circulations after orienting edges real to imaginary. They are spanned by alternating cycles, by eliminating each non-tree edge with its fundamental cycle. Within a component all real coordinates have a fixed fractional part and likewise all imaginary coordinates, since lattice points on one horizontal or vertical line are spaced by integers. No chordless cycle can have length above four: order its real vertices numerically. The two neighbors of each imaginary vertex must be consecutive in that order or an intervening vertex gives a chord by convexity and integer spacing. A simple cycle on three or more real vertices cannot use only consecutive pairs on a line. Splitting at chords therefore leaves rectangles. Each rectangle tiles into permitted unit squares by convexity, and the alternating changes telescope. These unit changes are independent: in any finite nonzero combination the lexicographically earliest lower left corner with nonzero coefficient survives.

The graph consequently has exactly h components by edges minus vertices plus components, using TWO-08. For U345 there are four invisible changes. The calculation in fibers.py records the counts of single, double and triple real fibers, number of squares, number of distinct lower-left fractional pairs and h. A tempting stronger pattern fails (TWO-10). At (5,2) the 28 squares occupy only 24 fractional pairs. Distinct changes can share a component.

### TWO-11 | Recover every pairing frequency with the minimum number of extra counts

For U345 imagine sorting repeated readings by real part and separately by imaginary part. The two frequency tables lose four degrees of freedom. Save just four more counts and the whole joint frequency table can be recovered. In general keep one count for each lower-left corner (x,y) of a unit square from TWO-09: how often was the sum of coordinates x+y? This uses h−1 extra bins, **optimal among additional real linear measurements on arbitrary probability distributions**, by the kernel dimension. The data must refer to the same population. Only frequencies are recovered, not record order.

Why do these bins work? No two lower-left corners have the same sum. Their centers lie in US of diameter strictly less than √2 between any two points. A nonzero difference preserving the sum is r(1−i), with r(a+b) and r(b−a) integral by multiplication by q. Since gcd(a+b,a−b)=1, r is integral, impossible. A unit square change of weight v alters the sum histogram by v,−2v,v at consecutive positions s,s+1,s+2 beginning at its lower-left sum s. Thus the selected count matrix in ascending order is triangular with diagonal one. Its inverse is particularly simple. The entire set of starts has span less than √2, so only s−1 can precede s within its integer progression. For residual counts R the coefficient is R(s)+2R(s−1), taking unselected positions as zero. Consequently with exact margins a selected-bin error of at most ε per bin changes each inferred coefficient by at most 3ε.

First produce any signed table with the given margins on a spanning forest of the reading graph. Eliminate each leaf by assigning its remaining margin to the sole incident edge and subtracting that amount from the neighbor. Component totals agree for compatible data. Subtract this table’s diagonal counts before solving for the square coefficients. All steps preserve integrality. In particular for a single alternating square the two unit-mass pairs on opposite corners have identical margins but their sum readings are either s,s+2 or s+1 twice.

The offline demonstration tomography.py uses SAMcalc for the reachable support and Python for sparse histogram and graph operations absent from the menu. It reconstructs counts (j²+3j+4) mod 23 in discovery order j starting at zero. For seven rotations both full and selected-bin modes recover every entry, including 249 observations on 21 states at (2,1). See tomography.txt (full) and compact.txt (both modes, selected counts checked by assertions). Each numeric line gives a,b, support size, sample size, histogram sizes and equality. TWO-12 adds one to the zero sum bin in full mode and records the resulting inconsistency. Compact mode assumes compatible input and omits checks of unreported bins.

### TWO-13 | Three noisy views, a sharp guarantee independent of size

The real, imaginary and sum histograms can even come from separate samples of the same law. There is a fixed linear estimate of every carry probability whose maximum absolute error is at most **twice the largest bin error**, uniformly in a,b. It reads N selected bins in total, allowing the selection to drop some marginal bins. A noisy linear estimate can be negative or fail to sum to one. The bound concerns the raw estimates. TWO-11 remains useful when one already has both complete margins.

**Small independent pieces.** Group carries by their fractional coordinate pair. Every bin of each of the three projections belongs to just one group. For x or y this follows by the unit spacing in TWO-08, and for x+y by the integer r argument in TWO-11. A group is a translated subset of a 3 by 3 grid since K has coordinate span below three. Opposite diagonal extremes cannot occur since the distance between two points of K is strictly below 2√2. This leaves at most seven points.

**Why seven fails.** A seven-point shape has the central cross and two adjacent corners. Rotate axes by quarter turns to put its full rows at the bottom. The resulting 2 by 1 rectangle has center (X,Y) with a seventh point at (X,Y+3/2). Write u=A/h, v=B/h, R=(1+u+v)/2. The axis and rotated-axis projections of K all have radius R. The four corners imply

    |uX−vY| < (1−u)/2,   |vX+uY| < (1−v)/2.

Thus |Y| < (u+v−2uv)/2, whereas the seventh point needs |Y| > 1−(u+v)/2. This requires u+v−uv>1, impossible as (1−u)(1−v)>0. The group size is at most six.

**Finite constructive proof.** Translate minima to zero. For each size n from 1 through 6 take every n-subset of {0,1,2}² with both coordinate minima zero and no pair at squared distance 8. This includes possible shapes even when the geometric restrictions would remove some. The counts by size are 1,10,34,56,49,22. Form the zero-one matrices of bin membership for x,y,x+y, stacked vertically. Among choices of n rows take an invertible submatrix minimizing the maximum absolute row sum of the inverse. The exact enumeration in shapes.py and verify_decoder.py finds a value at most 2 in all 172 cases, checking the inverse product entry by entry. This gives the error bound by the triangle inequality. The preliminary wider search (shapes.txt) included four seven-point shapes with cost 5/2, motivating the geometric exclusion. The menu lacks this discrete subset search. Python Fraction handles the tiny auxiliary linear systems and the SLC independently checks the extremal example.

### TWO-14 | Why two is best possible

At (a,b)=(5,2) the group with fractional pair (28,12)/29 is a 3 by 2 grid translated by (−30,−17)/29. In order (0,0),(0,1),(1,0),(1,1),(2,0),(2,1), change weights by

    Δ = (−1,1,0,−1,2,−1).

Its total vanishes and its three concatenated histogram changes are (0,−1,1 | 1,−1 | −1,1,1,−1). Perturb a strictly positive law by ±εΔ for sufficiently small ε. The unperturbed histograms are admissible readings for both laws at bin error ε. Their distance in maximum coordinate is 4ε, so even a nonlinear estimator must incur error at least 2ε on one. This is a worst-case deterministic error statement.

For the six bins x=0, x=1, y=0, x+y=0,2,3 in translated coordinates the installed GEN3_COMPLEX_PRODUCT computed the inverse times incidence matrix at 128 bits. Every entry is exactly the corresponding identity entry (TWO_RECTANGLE, rectangle.return, verify_decoder.txt). The first local parser (TWO-17) tried to consume the runner’s trailing description as JSON and raised Extra data at line 463. Reading only the leading JSON object resolves the format issue without changing the return.

### TWO-15 | Separate sampling

Suppose each view uses n independent draws within that view from the same law. For failure probability δ in (0,1), the maximum estimation error is at most

    sqrt(2 log(2N/δ)/n)

with probability at least 1−δ. Apply the two-sided Hoeffding bound 2 exp(−2nε²) to each of the N preselected indicator averages, take their union and use TWO-13. Cross-view independence is unnecessary. In stable.py, Python Random(115) provides a reproducible sampling illustration with 10,000 draws per view for each of eight rotations. The counts from TWO-11 set the population probabilities after normalization. Each line of stable.txt gives a,b,N,maximum empirical bin error and maximum reconstruction error. The first line gives 7697/830000 and 1641/332000. These are individual observations. The original sampling script checked the wider 5/2 bound, and the sharp bound follows from the smaller shape family above.

### TWO-18 | A three-diagram proof and direct decoder

The entire uniform factor-two bound can be obtained by hand. This version reads up to six bins per fractional group. TWO-13 gives a choice with exactly N bins overall. Translate each group by its coordinate minima. If one coordinate span is at most one, swap axes as necessary to place it in a 3 by 2 rectangle. If both spans equal two, place the center at the origin of a local grid, writing (X,Y) for its location in K. With u,v,R from TWO-13 and d=R−1, we have |X|,|Y|<d. Two opposite corners cannot occur by diameter. If adjacent corners occur, rotate the geometric picture by quarter turns to place them at the bottom. At the bottom right and bottom left respectively the rotated supports give

    uX−vY < −d,    vX+uY > d.

Consequently Y>(u+v)d>d, impossible. This leaves a cross with at most one corner. Simultaneously reversing both local axes, which just reverses the sum labels, puts any corner at lower left or upper left. Missing cells are filled with zeros.

Write X_j,Y_j,D_j for local coordinate and sum bins. Empty bins are known zeros. In each case three unknowns are recovered from their three pair sums. For a+b=P, a+c=Q, b+c=R, use a=(P+Q−R)/2 and cyclic permutations.

* Rectangle {0,1,2} × {0,1}. Read cells (0,0),(2,1) directly from D₀,D₃. Cell (0,1) is X₀−D₀. Cells (1,0),(1,1),(2,0) have pair sums X₁,Y₀−D₀,D₂ in that order.
* Cross with lower-left corner. Center, east and north are D₀,X₁,Y₁. West, south and corner have pair sums D₋₁,X₋₁,Y₋₁.
* Cross with upper-left corner. East and south are X₁,Y₋₁. North is D₁−X₁. West, corner and center have pair sums X₋₁,Y₀−X₁,D₀.

Each pair-sum solution uses at most four bins with half weights. Every other cell needs at most two bins with unit weights. This gives 2ε directly. The offline implementation templates.py uses no matrix search. Nine exact table reconstructions through 1,561 states are in templates.txt.

### TWO-19 | What if an estimate must be a probability law?

The raw decoder is linear. A general fallback is to project its vector onto the probability simplex in Euclidean distance, equivalently clipping after subtracting a common threshold chosen to give sum one. If the raw sup error is r then thresholds −r and r bracket a solution by comparison with the true law. Hence the constrained sup error is at most 2r, or 4ε here. TWO-14 still requires at least 2ε. TWO-20 records this preliminary interval. TWO-21 resolves the normalized case. A preliminary local test in envelope.py considers only perturbations on the six-cell rectangle with all bin changes in [0,2]. Enumerating invertible active sets at the vertices gives a sum of individual coordinate maxima of 12. This restricted test omits normalization and arbitrary signs of bin error.

### TWO-21 | Sharp recovery as a genuine probability distribution

For three **nonnegative normalized histograms on the possible bins** of x,y,x+y, known maximum bin error ε, and some common underlying law p within that error, one can always output a probability distribution within 2ε of p in every state. This resolves TWO-20 for normalized observations. TWO-14 already gives sharpness since its central observations are themselves normalized. The estimator need not exactly reproduce noisy data.

Work in the fractional groups of TWO-18. Write A for the three stacked incidence matrices in one group and y for its reported bins. Compute minima l_i and maxima u_i of each coordinate over all nonnegative local weights z with |Az−y|≤ε. No local normalization is imposed. This compact set contains the true restriction p. The direct decoder in TWO-18 gives u_i−l_i≤4ε by applying it to differences. Therefore each interval

    [max(0,u_i−2ε), l_i+2ε]

is nonempty. Any selection from these intervals is within 2ε of every compatible law. To obtain sum one, start at the lower endpoints and distribute the deficit in order up to each upper endpoint. The important step is that the summed lower bounds are at most one and the summed upper bounds at least one.

**The accounting identity.** For ε>0 let r=(y−Ap)/ε in each group. The quantity C=Σ_j r_j/9 sums to zero over groups because all three histograms have total one. We show locally that

    Σ_i max(0,u_i−2ε) ≤ Σ_i p_i + ε C ≤ Σ_i(l_i+2ε).

When ε=0 the exact formulas already suffice. Here is the finite rational certificate for positive ε, including the linear inequalities so the computation can be reproduced independently.

For the right inequality choose for each i a local minimizer z^i and let d^i=(p−z^i)/ε. Then −1−r ≤ A d^i ≤ 1−r. It suffices to bound Σ_i d^i_i + C ≤ 2n for n local sites. In certificate.py use the actual site subset of a template, all sites selected, and bin variables b=1−r. This check allows arbitrary signed changes.

For the left inequality choose I where u_i>2ε and for i in I use d^i=(z^i−p)/ε with z^i a local maximizer. Pad missing cells and missing bin residuals by zero in a six-site template. Set b=1+r. For j outside I put t_j=p_j/ε. The checked inequality for |I|≥2 is

    Σ_{i∈I} d^i_i − Σ_{j outside I} t_j − Σ_j (b_j−1)/9 ≤ 2|I|
    subject to 0≤b≤2, b−2≤A d^i≤b, t_j≥0, d^i_j≥−t_j for j outside I.

For I empty, nonnegative observations imply C≥−Σp_i/(3ε). For singleton I={i}, average the three inequalities on bins containing i. Each other site shares at most one of these bins, so d^i_i≤1+Σ_hit r_j/3+Σ_outside t_j/3. Subtract C and Σ_outside t_j. The hit terms contribute at most 3·(1/3−1/9)=2/3. Non-hit negative residuals contribute at most Σ_outside t_j/3 by nonnegative observations. The resulting bound is ≤5/3, sufficient.

**Certificate details.** For the right side the same program uses I equal to the entire actual subset and b=1−r, reversing the residual sign. The three templates each give 63 nonempty subsets and 57 selected sets of size at least two for the left side. In all 360 linear programs certificate.py splits signed variables into positive and negative parts. For each maximum c·x under Bx≤f, x≥0 it constructs a rational dual vector y'≥0 with Bᵀy'≥c and checks f·y' against the bound. Thus weak duality suffices independently of the search algorithm. The installed menu has no general simplex linear optimizer. Python Fraction handles these finite certificates. In certificate.txt each row gives template, size, right count and maximum excess, left count and maximum excess or analytic. All numerical excesses are nonpositive.

**How the weight was found.** The initial rectangle enumeration TWO-20 suggested summing coordinate maxima. Allowing arbitrary residuals in limits.py exposed an exception: the upper-left corner cross reached 13 rather than 12 for the sum of six increases with bin changes in [0,2]. That local counterexample led to retaining the signed residual instead of discarding it. The preliminary dualtest.py searches over the residual coefficient. It leaves singleton cases to the separate argument above. The final certificate uses 1/9 throughout.

**Sampling demonstration TWO-22.** Run python3 probability.py. It uses a feasibility shift and then separate exact coordinate optimizations, with SAMcalc producing the support. At 10,000 draws per view, seed 115 and ε=1/50, both examples return minimum zero and total one. The maximum errors are 149/6225 and 1/25 for (2,1) and (5,2). See probability.txt for actual noise, assumed bound, reconstruction error, minimum and sum. For a probabilistic choice of ε use a union bound as in TWO-15 over all reported bins (at most 3N), since this algorithm uses all three complete views.

## Which transformations an input word can perform

### TWO-24 | The memory that survives every input

Consider feeding the same k digit pairs to every possible starting carry. How many different final carries survive? Call this the word’s rank. For U345 it can never fall below five. Feeding two zero pairs reaches five, and exactly nine of the 81 two-pair words do so. Those same two ticks can therefore read the full initial state in the output (TWO-07) while erasing as much as possible internally.

Let M=3^k, H=A+B, L=H−1=2D−1−h. The permanent part is w modulo q. The update w'=(w+pX−qY)/M permutes the h residue classes, since 3 is invertible modulo q. These are exactly the fractional groups in TWO-18. In coordinates scaled by h, either component t runs from −D+1 to D−1. Write B₁+iB₂=(A−iB)X and use b for the appropriate component B₁ or B₂ in the following scalar formula. With y the balanced output coordinate in [−(M−1)/2,(M−1)/2],

    f(t)=(t+b−hy)/M,    hy ≡ t+b mod M.

Increasing t by h increases y by one except at a wrap. Hence f(t+h)=f(t) except where

    t+b ≡ h(M−1)/2 mod M,

when f jumps by h. Candidate lower endpoints t form the L consecutive integers from −D+1 to D−1−h. Call the wrapping ones cuts. Each cut separates actual states in a common fractional group because the same real fractional part fixes the other fractional part, and every projected coordinate is present. Each group has at most three consecutive levels per axis and M≥3, so at most one cut per axis in a group.

Consequently rank h requires and suffices that both axes have no cuts. As the inputs range over the M² words the two offsets modulo M run independently over all residues (determinant h²). Exactly **max(0,M−L)²** words have minimum rank. The first possible length is the least k with 3^k>L. Zero input works then: twice the cut equation requires 2t+h divisible by M, impossible since this is odd with absolute value ≤L−1.

### TWO-25 | The same squares count surviving distinctions

For cut sets C₁,C₂ the exact rank is

    h + |C₁| + |C₂| + number of unit squares with scaled lower corner in C₁ × C₂.

Indeed each group stays separate. With two cuts it has either three or four occupied quadrants because it is connected in the row-column graph (TWO-09 gives h components and there are h nonempty groups). Four quadrants occur exactly when there is a unit square crossing both cuts. To see necessity, use the templates of TWO-18. in the rectangle template all four occupied quadrants force the two neighboring columns at the cut to be full, by horizontal convexity on each of the two rows. In the cross template four quadrants require the quadrant opposite the center to contain the one extra corner. The center and adjacent arms then form the square when those arms are present. If an arm is missing, that quadrant beside the corner is empty since no other corner exists. This applies also to subsets of the templates.

A uniform word therefore has expected rank **h+2L/M+(h−1)/M²** by the h−1 squares in TWO-09. For M>L the census becomes particularly simple.

| Rank | Number of words |
|---|---:|
| h | (M−L)² |
| h+1 | 2L(M−L) |
| h+2 | L²−h+1 |
| h+3 | h−1 |

The demonstration reset.py propagates sets of states by actual digit transitions for seven rotations through length four. It independently predicts the entire histogram by counting cuts and squares. In reset.txt parameter headers give a,b,h,L,squares and each row gives k,M,zero-word rank and (rank,frequency) pairs. Short zero inputs need not minimize rank (TWO-27). For (3,2) one zero pair leaves 25 states and four other inputs leave 24.

### TWO-26 | How many distinct actions can arbitrarily long words perform?

Two words of the same length have the same action if they send every start to the same final carry. Ignore emitted outputs for this question. For all sufficiently large k the number of distinct actions is

    h(h²+2H−2) + 2L(h²+H−2) + L².

This counts **581** actions for U345 and **8757** for (3,2), even as the number of words grows without bound. The actual permutations on the permanent classes depend on k.

**Proof.** Work in the scaled output plane. The offset point z=(B₁,B₂)/M lies in the rotated square P=hUS, shrunk by factor 1−1/M with its boundary included. Draw the half-integer grid (lines at integers plus 1/2). For large M each axis has either no cut or one. With no cut the h distinct consecutive output levels have integer center m. More explicitly if b=mM+r with |r|≤(M−H)/2 then |f(t)−m|≤(h−1)/2 by the scalar formula and integrality. All h residues occur. The remaining offsets are precisely

    b=(m+1/2)M−(t+h/2)

for the L candidate cut positions t. Their distance from the grid line is at most (H−2)/(2M). In this case the levels run from m−(h−1)/2 to m+1+(h−1)/2: the scalar bound confines them there, and the cut produces a duplicated residue at distance h. Thus the image projection identifies the center or grid line. The action also identifies the cut via f(t+h)−f(t). Its residue permutation and this data determine the full action, since the only repeated output residue is separated by that cut.

* Neither axis cut. The possible centers are the integer points of P+S since the open unit cell must meet P. Conversely each such cell contains an open patch of P. In that patch for large M one can realize every X modulo q by rounding on a fixed lattice coset in the input plane. There are h distinct residue translations because p is a unit modulo q. The polygon P+S has integral vertices, eight primitive edges and area h²+2H+1 by the segment formula. Pick gives h²+2H−2 centers.
* One cut. Say the first component is cut. Its exact b fixes the residue translation since the real component modulo h determines the fractional group. For any vertical open unit grid segment meeting P, each of the L cut labels can be realized for large M: the equation A Re X+B Im X=b has integral solutions since gcd(A,B)=1, and along that line successive second components differ by h². After scaling the mesh tends to zero, so an interior patch suffices. No additional segments arise for large M. Only finitely many labels are possible, and any limiting segment must meet the closed square. A segment touching only at an endpoint would have to hit a vertex of P, since the sides are primitive between half-integer grid vertices. Vertices are extreme in x or y. Extreme x is impossible for the cut line since the input setback is H/(2M), greater than the maximum cut displacement. At extreme y the segment extending outside P is impossible since the uncut coordinate stays strictly inside that extreme. There are H−1 interior vertical grid lines and h²−1 grid vertices in P by Pick after translating by a half grid. Each such vertex splits a segment, giving h²+H−2 segments per orientation.
* Both axes cut. There are L² words by independent offsets. They give different actions because each action identifies both cut labels and grid lines, fixing both offsets exactly, hence X.

In images.py exact transformations are composed and deduplicated one digit at a time. The first pass images.txt stopped when the minimum-rank sections were saturated. That missed eight actions at k=4 for U345 and eighty at k=6 for (3,2). The extended pass saturation.txt reaches the totals at lengths five and seven respectively. Columns give parameters, k, distinct actions, distinct minimum-rank centers, distinct minimum-rank actions and frequency of translation counts per center. The demonstration stops at the first equality. The eventual formula is derived above.

### TWO-28 | Exactly when the last action appears

Set u=min(A,B), v=max(A,B), H=A+B. At length k≥1 the count in TWO-26 is attained **if and only if**

    M=3^k = v h² + u r + v s,     r,s nonnegative integers.

Equivalently M≥v h²+u((u⁻¹ M) mod v), using the least nonnegative residue. All longer lengths then work, since the excess threshold is below uv. For U345 the offset is 100. The first possible power is 243. For (3,2) the offset is 2028 and 2187 works. The proof explains the gaps just above the offset for odd square sizes beyond powers of three.

**Grid coordinates.** Use the action labels of TWO-26. For M<H there are fewer than H² words, already too few. For M≥H we refine the one-cut argument. Begin at the leftmost vertex of P, with horizontal coordinate −H/2. Its rising edge has displacement (B,A). Number interior vertical grid lines by i=1,…,H−1 from that vertex. For a cut on line i the horizontal offset relative to the scaled vertex is iM+δ with

    δ=1−H/2+j,     j=0,…,H−2.

It comes from two half-integer coordinates r+1/2 and s+1/2 measured inward from the input corner, with r,s integers in [0,M−1]. Thus

    iM+δ = A(r+1/2)+B(s+1/2),
    vertical offset = −B(r+1/2)+A(s+1/2)
                    = [A(iM+δ)−h²(r+1/2)]/B.

At fixed horizontal offset, before restricting the input square, vertical offsets form one progression of step h². For i≤B the upper endpoint of the ideal vertical slice relative to the left vertex is Ai/B. There is no extra segment above the ideal slice: the displacement beyond the scaled endpoint is at most [A(H−2)−h²]/(2B)<H/2, whereas an uncut coordinate must lie at least H/2 inward from either end of its scaled segment. The other edges obey the same argument by reflections and exchange of A and B. Extreme vertical lines cannot carry a cut by the setback argument of TWO-26. Thus the earlier count is an upper bound for every M≥H.

**Nearest segment condition.** Put d=Ai mod B using values 1,…,B (zero replaced by B). The highest open segment begins at (Ai−d)/B. To reach its scaled lower end plus H/2 the least nonnegative allowed r must satisfy

    dM ≥ BH/2 − Aδ + h²(r+1/2),     Ar ≡ iM+1−H+j mod B.

Here we imposed just the upper supporting side r≥0. This necessary test will also suffice when the other sides are included. The maximum right side over j occurs at the first j giving r=B−1. Indeed this j lies in [0,B−1] and the penalty for a smaller r is at least h², exceeding A(B−1). At that first j the right side is Bh²+A(B−1−j). When d=1 the unique i has Ai≡1 mod B and B−1−j equals iM mod B. This gives precisely the stated condition when B=v. The orientations with A and B exchanged yield the other condition with A in place of B, automatically satisfied since (v−u)h²>uv. For d≥2 even the maximum right side is below 2v h².

**Why all sides fit.** At M≥vh² each uncut segment interval has width M−H≥h². For every vertical line the ideal slice has length at least h²/(AB)≥2: the length is concave between extreme lines and equals that value one unit from either end. The top and bottom segments are therefore distinct. For each segment take the first point of the vertical progression at or above its lower end plus H/2. The upper supporting side test above guarantees it does not exceed the active upper bound for any segment, by monotonicity. The inactive upper side gives the same test with its own ideal height, which is at least the active one. More explicitly the two ideal heights are Ai/B and A−B+B(H−i)/A. For the second use the right vertex and exchange A,B. For either side the derivation with its own d holds for all i, including the continuation past its edge, since only that single half-plane is imposed. The bottom tests similarly put the last progression point below the upper end minus H/2 above both lower bounds. For the top segment use its first point, for the bottom its last, and for intermediate segments either one. These choices satisfy the opposite constraints since the bottom last point is below the top first point. This supplies every single-cut label.

**Uncut cells.** It remains to realize each residue translation in every allowed open cell. Write s=a+b. Each center m lies strictly inside P+S and its slack on either axis and on each integral oblique normal is at least one: the support values (H+1)/2 and (h²+H)/2 are integers. The sufficient inequalities

    2M ≥ sH+H+hs,     2M ≥ sh²+(H+hs)H

place Mm in (M−s) closure(P) + (M−H−hs) closure(S) by the same supporting lines. Take a real input giving the first summand, and round to the desired coset modulo q using the centered square fundamental region. The coordinate errors are at most s/2 on input and hs/2 on the scaled output since (A−iB)q=hp. The rounded input has absolute coordinates ≤M/2, hence ≤(M−1)/2 by integrality. The output stays within (M−H)/2 of Mm as required. For h≥13 both inequalities follow from M≥vh², s≤√(2h), H≤√2 h, 2v≥√2 h and (1+√2)√(2h)+2≤√2 h. The only smaller case is h=5, where M=3^k≥100 implies M≥243. For general odd M coprime to 5 the second inequality works from 115 onward and synthesize.txt checks all six smaller eligible odd sizes from 100 through 113. Double cuts already give distinct actions for M≥H. This completes the count.

### TWO-29 | Boundary checks

threshold.py uses SAMcalc to form the rotation parameters. Independently of the threshold formula, it intersects the actual lattice progression with both extreme segment intervals and all four input constraints. This checks the bottleneck at 15 rotations, each at the last failing and first successful powers and a bounded band of odd sizes coprime to h near the offset. The band deliberately studies the geometry with odd side M even when no ternary word has that size. In threshold.txt columns are a,b,A,B,h,offset,first successful k,number checked and failures at or above the offset. The comparisons agree for 1,758 cases including 1,223 failures above or at the offset. These counts concern the selected band and are not a frequency estimate.

### TWO-30 | Programming a carry action

The offline program synthesize.py constructs a word instead of searching all words. Specify a cell center and real offset residue mod h for an uncut action. For one cut specify vertical grid line m+1/2, adjacent segment center n and the cut position t. Rotate by a quarter turn to handle horizontal cuts. For two cuts supply their two lower positions. The helper offset intersects the feasible vertical interval with the progression B₂ ≡ −B A⁻¹ B₁ modulo h². The cell function scans only horizontal offsets in the requested residue. Two cuts directly prescribe both offsets modulo M, so Gaussian division followed by centered reduction gives the unique input. The digit conversion and execution use the original SAMcalc engine.

At k=5 for U345 the program produces 185 distinct uncut transformations, 545 including single cuts and 581 in all after adding double cuts. It verifies distinctness by running each word from every starting carry. Examples are 2−30i (rank 5), 33+5i (rank 6), and 73−25i (rank 7). See synthesize.txt for the balanced digit strings, displayed high first. Pad on the left to five positions before reading from the right.

### TWO-31 | Which memories last forever under repetition?

Choose a length-k word X and feed it again and again. Set M=3^k, m=M−1, W=A−iB=p², z=WX/m. Mark the point z in the closed rotated square P=hUS with its boundary included. A carry c lies on a cycle **exactly when the point T=hc lies in the closed axis-aligned square of side h centered at z**. Here and below only reachable carries are considered. This turns an unbounded time question into a geometric test.

In one block the scalar update on each coordinate is T'=(T+mz−hy)/M with |y|≤m/2. The distance outside the closed interval z±h/2 shrinks by a factor at least M until entry, which occurs in finite time by discreteness. Inside, the map is injective: equality of outputs implies the starting coordinates differ by multiples of h. Within the interval a nonzero such difference requires opposite endpoints, each of which stays fixed (its output digit block is an extreme). A finite injective self-map is a permutation. This establishes the test.

Modulo the permanent h classes the real coordinate acts by the affine permutation t ↦ (t+Re(WX))/M mod h. Every class occurs on the cycles because the full state space projects onto these classes and the induced map is bijective. A duplicated class in the recurrent square must differ by h on an endpoint coordinate. That endpoint is fixed, so its class is fixed. If another coordinate changes in that class it also has to switch endpoints, which is impossible. Thus the entire cycle structure is that affine permutation plus extra fixed points.

**Counting extra points.** Call an axis active when its z coordinate is half-integral (integer plus 1/2) and strictly between −H/2 and H/2. Each active axis adds a point. If both are active and the four corners of the recurrent square belong to the scaled lattice p Z[i], add one more.

Here is a direct justification including boundary cases. With no tied coordinate each residue has a unique lift. A half-integer coordinate gives one tied residue, with its two possible lifts differing by h. For interior z every lattice point in the recurrent square belongs to the open carry region hK=P+hS. Each tied residue therefore gets both lifts, or four when both ties occur in the same class. For z on the boundary, a point can be excluded only if its displacement maximizes a common supporting normal of P and hS. Along a slanted side this requires a tied corner, hence z is a half-grid vertex. Such vertices on the boundary of P are just its four vertices by primitive sides. At a vertex the extreme coordinate has one inadmissible endpoint at ±D. The other coordinate is strictly interior and tied. Both its lifts survive by using the inward extreme on the first coordinate: indeed all four possible corner lifts are in the scaled lattice since W=p² and p has opposite-parity components. Equivalently the outward extreme loses its entire projected level, leaving two lifts of the one tied class. This accounts for all cases.

### TWO-32 | Exact census under repetition

Let g(d)=gcd(m,d), J=m+g(A)+g(B)−1, V=g(h²)−1 and Q=g(h)−1. The numbers of length-k words with each recurrent state count are

| Count | Words |
|---|---:|
| h | M²−2J+V |
| h+1 | 2(J−V) |
| h+2 | V−Q |
| h+3 | Q |

Translate the input square to integer pairs in [0,m]². A real half-grid hit means Ax+By=0 modulo m in the translated coordinates. Counting residues gives m solutions by coprimality, with extra copies g(A),g(B),1 from including both endpoints on each axis. Remove two extreme vertices to get J. The same holds vertically. Joint hits require W times the translated pair to vanish modulo m. Its matrix has primitive first column and determinant h², giving g(h²) solutions on the residue square by integer elimination. With one coordinate zero both must vanish by coprimality. The zero pair corresponds to the four excluded vertices. This gives V. The corner-lattice condition asks instead that p times the translated pair vanish modulo m: after division by p the translation contributes an integral Gaussian shift when combined with an h-square corner, since p and q have matching parities. The determinant is now h and the same count gives Q.

The offline script periodic.py checks the recurrent sets by repeated image restriction, the fixed count against the affine residue formula and the whole census. periodic.txt covers lengths 1–3 before adding the census assertion. periodic4.txt covers 1–4 at four rotations. A setup indentation error in the initial script was fixed before any numeric output. The h+2 row is empty for all those short examples. For U345 at k=20 it occurs: z=(5−i)/2 gives X=1324978072+1185506696i, with seven fixed carries in retract.txt.

### TWO-33 | Count all one-step retractions

A nonempty action F is idempotent when F²=F. There are **4h²+4H−7** such actions. This excludes the empty word. Each corresponds to an open grid cell, open edge or grid vertex meeting the interior of P.

Indeed an idempotent equals its own arbitrarily high powers. For the repeated word its projected class permutation must be the identity. The long-power output in each coordinate is the nearest representative to z in that starting residue class. At a tie take the side of the starting coordinate: the permitted output interval has center z+(T−z)/M^r and radius h(1−M^−r)/2 at repeat r, so the sign resolves the tie when the two possible representatives are h apart. At an extreme half-grid line only the inward lift survives. Thus a boundary point gives the same action as a neighboring interior face: along a side move slightly inward while keeping any tied coordinate fixed, and at a vertex keep the nonextreme tie. This gives the upper bound by the face counts in TWO-26. Distinct faces produce distinct actions because their output level ranges identify each center or tied line.

Conversely at sufficiently large lengths with M≡1 modulo h², every cell is attainable with identity permutation by TWO-26. For any open edge use its half-integer coordinate z₁ and the cut t=z₁−h/2, so the first offset is (M−1)z₁. Its translation vanishes modulo h and the synthesized action maps each class to the unique centered lift on the uncut axis and keeps the two endpoints on the tied axis. It is idempotent. For any interior grid vertex z take X=(M−1)z/W. This is integral since h² is odd and divides M−1, which is also even. It is inside the allowed input square. The same reasoning applies to both axes. Arbitrarily large such lengths exist because 3 is coprime to h. The counts by rank are h²+2H−2, 2(h²+H−2), h²−h and h−1 respectively, using the h−1 special corners of TWO-09.

The independent finite closure in retract.py starts with the identity, appends all nine input digits to each new transformation, and counts those fixing their entire image. U345 gives 37,60,20,4 by rank. At (3,2) the counts are 201,368,156,12. See retract.txt. The number of distinct nonempty actions of all kinds was 2781 and 34853 respectively.

### TWO-36 | Count the entire family of programs

For U345, 581 distinct actions at every sufficiently long fixed length expand to 2,781 across all positive lengths. The counts differ because the permanent permutation rotates through different phases, and some short actions never recur. Here is a formula requiring no transformation graph.

Keep W=A−iB, H=A+B, L=H−1. Let e(n) be the return period of multiplication by three starting at 1 modulo n. Define a set of L² labels C=(x+iy)/2 where x and y independently range over the odd integers from 2−H to H−2. Write

    d(C) = e(lcm(h, h²/gcd(h², Ax−By))).

The number occurring at arbitrarily large lengths is

    e(h) [h(h²+2H−2) + 2L(h²+H−2)] + Σ_C d(C).

To this add the following exceptional counts for each M=3^k, k≥1, stopping as soon as M≥H and M>AB−H.

1. When M<H add M²−max(0,2M−L)².
2. For labels with |x|,|y|≤2M−H add one if either |Ax−By| or |Bx+Ay| is strictly greater than h² and its excess is divisible by 2M.

**Why the labels suffice.** The scalar map f of TWO-24 can be read from any transformation since each scalar starting level occurs. Its jumps f(t+h)−f(t) identify every cut. On a cut-free axis the output comprises h successive integer levels. With exactly one cut t the middle of the two endpoint levels is the half-integer V=(b+t+h/2)/M, where b is the corresponding offset component. Indeed f(t)=V−h/2 and f(t+h)=V+h/2. All outputs lie between those endpoints: for any input l the scalar formula gives f(l)−f(t)=(l−t+h((M−1)/2−y_l))/M, and the single cut means −M<l−t<h+M. Integrality gives the bounds. The permutation of residues and the cut tell which repeated lift to use because the levels in the same residue class are consecutive in steps of h. The slope modulo h determines k modulo e(h), independently of translations.

For zero or one cut in total, at each such slope all the cell or edge labels eventually occur by TWO-28. The cut fixes the translation for an edge, since b=M V−(t+h/2) on the cut axis and the other fractional coordinate is determined. Reduction of a half-integer expression uses the inverse of 2 modulo odd h. These are the terms multiplied by e(h).

For a cut on each axis put C=(t₁+h/2)+i(t₂+h/2). The half-grid vertex V is determined by

    M V = W X + C.

For each label, the cut residue pair determines a unique input word at that side length. Both cuts are singletons precisely when |x|,|y|≤2M−H, by excluding cut indices shifted by ±M. This condition is automatic at M≥H. If a cut set has more than one element, successive indices are M apart, determining the length itself. Both axes then have cuts, so the offsets modulo M determine the whole word. This explains exceptional term 1: when M<H the number of singleton residue choices per axis is max(0,2M−L).

**Interior vertices and periods.** In the half-grid modulo W there is a unique solution class for V since M is coprime to h, and each class has a unique representative inside P unless it meets the boundary. The only boundary half-grid points are the four congruent vertices. This boundary class is impossible: it requires C/W to have both coordinates half-integral. Its modulus is less than one because |C|≤(H−2)/√2<h. The only candidates are ±1/2±i/2, forcing an absolute coordinate H/2 of C, outside the label range. Thus each label has one interior solution at a given length, whether or not the word reaches it at that length.

Two lengths give the same interior vertex iff (M'−M)C is zero modulo W (clear the factor two, coprime to h). Multiplying by the conjugate of W shows this is equivalent to h² dividing (M'−M)(Ax−By). The other component follows since A is coprime to h and A²+B²=h². Together with equality of slopes this gives exactly d(C) recurring actions. The vertex and label fix the translation. Distinct vertices are distinguished by the two output ranges.

**Exterior vertices.** Use a normal n from ±(A,−B), ±(B,A). Then

    n·V−h²/2 = [n·C−h²/2−h² r]/M

for some integer 0≤r≤M−1 measuring the distance of the input coordinate from its outward extreme. Thus an exterior hit requires n·C−h²/2 to be a positive multiple of M, at most AB−H. Conversely if this holds then h²r is divisible by M, so r=0 and the vertex is exterior. Two normals cannot qualify since |C|<h/√2. This proves exceptional term 2. Such an action cannot repeat at another length: for the same exterior V and C the positive excess fixes M by the displayed equality with r=0. This finishes the formula.

### TWO-37 | The longest shortest word

How many pairs suffice to program any attainable action? Let s be the first successful length in TWO-28. Among cell and edge actions the maximum shortest length is exactly s−1+e(h). All slopes have occurred with full availability by then. For sharpness choose the failed edge label from the d=1 test of TWO-28 at M=3^(s−1) on the side with denominator v. Its offset index j lies in [0,v−1]. At any earlier length with the same slope the side size is at most M/(h+1)<h² since 3^e(h)≥h+1 and M<vh²+uv. Even putting r=0 in the nearest-segment inequality requires at least h² for these j. Shorter sides below H cannot give single-edge actions. Thus this particular missing action must wait for the next occurrence of the slope.

For each double label the following finite rule gives its maximum shortest length. Let K be the first k with 3^k≥H and 3^k>AB−H. Before K, mark residues k mod d(C) when that label passes the singleton test and avoids the exterior test. For each unmarked residue take its first occurrence from K onward. For the global maximum, retain the larger of d(C) and these first occurrences for each label. At least d(C) indices are necessary to cover all its residues. Any marked residue already has a witness before K, as does every exceptional action. Since K≤s, all these early witnesses are covered by the cell and edge bound. Taking the maximum over these terms and s−1+e(h) therefore gives the exact answer. In particular the answer is at least e(h²), using C=(1+i)/2 since gcd(A−B,h)=1. The search in diameter.py scans backward only until it finds an unmarked residue beyond d(C).

### TWO-38 | Independent closure and examples

The script all_actions.py gives a,b,total,cell-and-edge count, pairs (period,label count), and triples (M,multiple-cut count,exterior count) in all_actions.txt. For U345 it finds 2180 cell and edge actions, eight labels of period 4, twenty-eight of period 20, and nine exceptional one-pair actions. For (4,1) it predicts 433398 transformations, including eight exterior exceptions at length three and four at length four.

For an independent check closure.py builds the reachable graph by breadth-first appending all digits to each actual SAMcalc transition map. Python byte translation performs the finite compositions. Removing vertices of indegree zero repeatedly leaves exactly those reachable from a cycle, hence exactly the actions available at arbitrarily large lengths. closure.txt includes the empty word at length zero in the removed list only. For (2,1), (3,2), (4,1) the totals, exceptions and maximum shortest lengths match. The latter are 21, 41 and 276. In diameter.txt the columns are a,b,s,e(h),e(h²),cell-and-edge bound,double-label contribution,overall answer and a maximizing double-label triple (x,y,period).

### TWO-39 | Identify an unknown program by final states

Imagine a device that runs the same unknown nonempty input word each time. Set an initial carry and read the final carry. The goal is to learn what the device does on every starting state. Words with the same action are equivalent. The device may be reset to any reachable carry. For U345 one fixed panel of **12** starting states is necessary and sufficient. With feedback **7** probes suffice and 6 cannot work.

**Fixed panels.** Each axis of the final carry depends only on that axis of the initial carry, by the scalar update in TWO-24. Thus covering every real and imaginary starting level suffices. To see necessity, fix any sufficiently long length where all cell and edge labels occur. Consider the vertical segment at coordinate 1/2 centered at height 0 and its adjacent cells with centers (0,0) and (1,0), all meeting P. Choose a real residue translation so that the desired starting level t maps to the one output residue with two possible lifts around the line, namely (1±h)/2. The translation on the other axis is then fixed. The two cell actions send all levels of this starting residue to the lower and upper lifts respectively, agreeing everywhere else. The edge actions realize every division between consecutive levels of this residue: for cut t₀ in that residue, the required offset (M−h)/2−t₀ gives exactly the chosen translation. They use the lower lift up through t₀ and the upper thereafter. Adjacent choices in this ordered list differ on precisely the chosen single level. Horizontal edges give the other axis. Thus an omitted level leaves two actions indistinguishable.

This is the minimum edge cover problem for the graph in TWO-09. Each component has at most six edges, so panel.py examines subsets of each independently. U345 has four complete 2 by 2 squares requiring two probes each and a five-site cross requiring four. The state indices (zero based in carry.txt) of one panel are 13,15,18,19,1,7,2,8,3,4,5,6. The script checks distinct response signatures on all 2781 actions and on the 34853 actions at (3,2), where the minimum panel has 32 states. See panel.txt for more examples. The general fixed cost is Θ(h) since the 2D−1 real levels alone are necessary and there are 4D−3 states.

### TWO-40 | The seven-probe experiment

The exact recursion in adaptive.py begins with the full action list. A candidate set of size at most one is solved. Otherwise at depth budget k>0 try every starting state whose outputs split the set, accepting a choice if every response subset is solved with k−1. Failure at zero budget for larger sets completes induction. Largest subsets are visited first for efficiency. No geometric assumption enters this decision tree. The recorded run adaptive.txt rejects budgets 3 through 6 and accepts 7. Replaying the tree, 25,160,858,1366,372 actions finish at depths 3,4,5,6,7 respectively. These counts refer to this particular worst-case optimal tree.

### TWO-41 | The sharp leading cost of feedback

For the same exact final-state access, as h grows through the primitive rotations the optimal worst-case number is

    (3/2) log₂ h + O(1).

The factor 3/2 comes from the spacing of a rotated square lattice. At first we can bisect two unknowns in one probe. Once their ranges are much smaller than the lattice spacing, an adversary can make every probe answer just one useful comparison.

**Upper bound.** Work in scaled coordinates T=hc. Two probes whose real levels are 0 and 1 determine the permanent affine permutation modulo h, including its slope M⁻¹. Use the zero carry for the first probe. For the scalar response at starting level t put c₀=b/M (offset component divided by M) and let r be the known output residue. The response is the nearest integer congruent to r modulo h to

    c₀+t/M.

Indeed the update leaves distance at most h(M−1)/(2M). Thus its comparisons have thresholds r+h(j+1/2) shifted by −t/M. The initial zero response bounds each c₀ in a length-h interval. For any desired pair of unshifted thresholds the closest available pair is within √(h/2) in Euclidean distance: the residue pairs fill p Z[i] modulo h and the thresholds are its translate by (h/2,h/2). Every such residue pair can be requested via its unique starting fractional group, using any state in that group.

Let M₀ be the smallest positive-length power of three with the observed slope. All larger possibilities are at least 3(h+1), since the period multiplier is at least h+1. If M₀<2D call this the short possibility. For all lengths the shifts have size at most E=D/M₀. Bisect both intervals with the available pair nearest their midpoints, retaining a safety width E on the indicated side of each comparison. Each length goes to at most half its old value plus √(h/2)+E. After at most (1/2)log₂ h+O(1) probes the widths are O(√h+E). If E<√h, bisect individually using the nearest scalar threshold (distance at most 1/2) for another (1/2)log₂ h+O(1) probes per axis **in total including the final search below**. Specifically first shrink each to O(1+E) in log₂(√h/(1+E))+O(1) steps. For E≥√h this stage is unnecessary, and the joint stage can stop after log₂(h/E)+O(1) probes.

If a short length remains possible, its b values are constrained modulo h by the observed permutation. The O(1+E) intervals then leave O(1) choices on each axis, since their spacing is h/M₀ and E≥1/2 in this case. Differentiate these finitely many short actions with a constant number of probes, keeping at most one. These probes do not need to reject a remaining long action.

For all long possibilities M≥2D, the order of the shifted thresholds on one axis is fixed independently of M. Distinct unshifted values differ by at least one and the shifts differ by less than one. Ties are ordered by decreasing t. Each integer unshifted level has at most three tied starting levels by TWO-08. Thus the remaining long responses on an axis are specified by a single insertion position in a common sorted list of O(1+E) relevant thresholds. Binary search takes log₂(1+E)+O(1) queries per axis. If search answers are incompatible with long actions, keep the short candidate. Otherwise one final distinguishing probe suffices for two different remaining actions. When E≥√h the total is bounded by log₂(h/E)+2 log₂(1+E)+O(1), which alone could exceed the claimed rate. In this regime the long candidates must instead continue the joint search after isolating the short candidate: their shifts are below 1/2, so reducing width O(E) to O(√h) costs log₂(E/√h)+O(1), followed by two individual searches of (1/2)log₂ h+O(1) each. In both regimes the stated upper bound follows.

**Lower bound.** Restrict to a single saturated length and fix the permanent permutation. The uncut actions alone include every integer center in a square of side proportional to h inside P, for example [−h/4,h/4]². Each probe reports on each axis the representative of its prescribed residue nearest the center. This gives at most one threshold per coordinate in the square. For the first floor((log₂ h)/2) queries an adversary keeps the larger interval on each axis, retaining a rectangle containing a square of side proportional to √h. Choose within it a smaller square of side c√h with c a sufficiently small positive constant. The possible pairs of thresholds lie on a translate of p Z[i] with spacing √h, so at most one pair lies in this smaller square. Shrink one side by a constant factor to exclude that pair. There are still Ω(h) possible integer centers. Every subsequent probe can now split at most one coordinate, giving only two outcomes. At least log₂ h−O(1) additional probes are required. This lower bound applies even with word length and permanent permutation given.

### TWO-42 | Exact fault tolerance for fixed panels

Let b₀ denote a nonnegative integer budget of arbitrary wrong final-state answers and e a budget of marked erasures. Queries can repeat. For a fixed panel the exact cost is

    (2b₀+e+1) times the minimum panel size of TWO-39.

Indeed the minimum Hamming distance of the response words is precisely the minimum number of times any one real or imaginary starting level is covered. If two actions differ on a level then every query covering it separates them. Conversely TWO-39 gives a pair differing only on that level. Distance at least 2b₀+e+1 is sufficient by deleting erasures and using the triangle inequality. Below this distance one can erase up to e differing answers and split the remaining disagreements into two sets of size at most b₀ to produce a common transcript.

For completeness a bipartite graph without isolated vertices has an independent set as large as its minimum edge cover. Take a maximum matching. From unmatched left vertices follow alternating paths along unmatched edges left to right and matched edges right to left. Unreached left vertices and reached right vertices cover every edge, with exactly one endpoint of each matched edge and no unmatched vertices by maximality of the matching size. Their complement is independent of size |vertices|−|matching|. Adding one incident edge per unmatched vertex to the matching gives an edge cover of this same size. Each probe can cover at most one independent vertex, giving the claimed multiplicative lower bound. Repeat the optimal noiseless panel and take a majority of surviving answers per probe for equality.

U345 therefore needs 36 fixed probes for one wrong answer or two erasures. robust.py finds two actions differing only at the panel entry for state 2, and tests a substitution and separately a pair of erasures in each triple for every action (33,372 checks of each kind, robust.txt). The proof handles faults in arbitrary positions.

### TWO-43 | Adaptive error cost

Under TWO-39 access, for each fixed b₀ and arbitrary e, the worst-case adaptive cost is

    (3/2)log₂ h + b₀ log₂ log₂ h + e + O_{b₀}(1).

The logarithmic correction is charged once across the whole search. Erasures add exactly e to the optimal worst-case budget: repeat each erased query, and for the lower bound erase the first e queries. The following argument therefore counts received answers.

**A weighted comparison rule.** Put Q=max(4,ceil(log₂(h+1))). In an ordered search with n candidates give each candidate weight Q^(−j) after j contradictions, starting at 1 and discarding it after b₀+1. Ask at the weighted median. We also allow approximation within a bounded number of candidate bins: when a candidate straddles an uncertain threshold, count either answer as compatible. Let W be total weight and w the largest individual weight. On either answer,

    W_new ≤ (1+1/Q)W/2 + C w

for a fixed C, since the median discrepancy and ambiguous strip use only boundedly many bins. While w stays fixed, iteration reduces W to at most C' w within log₂(W_initial/w)+O(1) steps for sufficiently large C'. Indeed the geometric sum of additive errors is bounded by 3Cw, and replacing 1/2 by (1+1/Q)/2 costs O(1) steps over O(log h) queries.

At that point check each of the boundedly many heaviest bins directly using 2b₀+1 repetitions of each of two boundary comparisons and take majority. For exact comparisons this tests equality of an index. For approximate comparisons put boundaries far enough outside the bin that a true point inside always passes. Passing locates the target within a bounded enlargement, sufficient for the next stage. If none passes, discard this entire heaviest level. The next weight is smaller by a power of Q. The sum of the logarithmic weight drops is at most t log₂ Q if the true target suffered t wrong answers in the stage: it was never discarded, and its weight never fell below Q^(−t). Thus the cost is

    log₂ n + t log₂ Q + O_{b₀}(1).

There are at most b₀+1 verification rounds. With two simultaneous comparisons run both weight systems per probe, using the larger completion time and pausing both for the bounded verification work. A wrong pair can affect both systems, but their parallel time uses the maximum, bounded by the number of wrong pairs in that stage.

**Applying the rule.** Learn the permanent permutation by majority on the first two probes of TWO-41. In the joint search divide each length-h interval into bins of width comparable with max(√h,E), where E is as in TWO-41. Requested median pairs are rounded to available lattice points within √(h/2), and unknown shifts are at most E. Only boundedly many bins per axis straddle the resulting uncertainty strip. For an individual coarse stage use bins of width max(1,E), with rounding error at most 1/2. For boundary verification on one axis the thresholds are available at every half integer, so placing them beyond the bin by E+2 suffices. A bounded enlargement changes the next stage size by only a constant factor. Use majority for the bounded set of short alternatives and final pair distinction. For long-only stages use shift bound 1/2 and the final exact insertion comparisons in TWO-41. If only a short alternative is correct, the long-only search may have no compatible target. Cap the complete procedure at the proved total worst-case budget including its bounded verification allowance and return the surviving short alternative on timeout. When the long alternative is correct, all stages contain their true targets and the cap suffices. This preserves the noiseless leading cost, with the sum of t over successive stages at most b₀.

**Matching obstruction.** Use the lower-bound rectangle in TWO-41, saving all wrong answers until the restricted binary portion of the search. It still contains at least c h possible actions for some constant c>0. At every later node there are at most two truthful symbols across these actions. Choose a binary answer alphabet containing both (add any second symbol if necessary). With l remaining queries each action can generate Σ_{i=0}^{b₀} binomial(l,i) distinct binary transcripts by flipping at the selected positions. Pad early stops with ignored queries. Distinct flip sets differ at the first changed answer, and different actions must have disjoint transcript sets for exact identification. Hence 2^l ≥ c h Σ binomial(l,i), giving l≥log₂ h+b₀ log₂ log₂ h−O_{b₀}(1). Add the initial half logarithm.

### TWO-44 | Testing the comparison component

weights.py implements exact weighted integer search with conservative majority checks. weights.txt covers n=21,37,257 with the indicated fault budgets, all choices of b₀ flip positions among the first 25 calls and a scheduled erasure at call 27 if reached. Columns give n, budget, cases, maximum calls and maximum verification rounds. This is a finite component test. For actual carry data, chain.py constructs the 581 length-five U345 actions, restricts to zero output at the zero start and finds 11 distinct ordered real response profiles. Each separating comparison is implemented as a final real-state threshold on a listed starting carry, checked against all profiles. Outer sentinels are constant comparisons. All 11, 209 and 1881 cases in chain.txt recover the correct index for budgets 0,1,2 with flip positions drawn from calls 1 through 19. The small examples use conservative verification and do not optimize the constant. The joint noisy search in TWO-43 is an analytic construction.

## How the input law changes what can be remembered

### TWO-45 | What a stream of inputs can tell you

Imagine watching the input of the 3–4–5 rotation and trying to guess its current carry. One pair of digits gets you to a one-in-five chance. Seeing the entire input history cannot improve this best guess. Yet every additional pair lowers the average Shannon uncertainty. The difference comes from *which* alternatives are ruled out.

Use a stationary carry C under independent uniform input pairs. Its positive distribution π is the limiting distribution of TWO-05. Every fractional group has mass 1/h: the group walk averages permutations, is irreducible since all classes are reachable from zero, and therefore has the unique uniform stationary law. Future inputs are independent of the starting carry. For any particular length-k input block ending now, the group masses are still 1/h by permutation. A split can affect at most one group per cut. There are at most 2 ceil(L/3) cuts for any k≥1. This is less than h since H≤√2 h for h≥13, and at h=5 the bound is four. Some group therefore stays intact, with its whole probability 1/h concentrated at one final state. No state can have more. This establishes the pointwise best success probability **1/h** even if the starting distribution is replaced by any law uniform on groups and independent of the block. For U345 the unobserved best guess was 1/6.

For an infinite stationary past the same conclusion follows directly: the probability of a block retaining any cuts tends to zero by TWO-24. Almost surely some finite suffix already maps every initial group to a single state, after which earlier inputs cannot change the resulting uniform distribution on h states. Thus the infinite-past conditional entropy is log h. The same reasoning applies on observing only the outputs: the inverse transducer uses rotation 1/U and carry −C/U, with independent uniform driving outputs because every input-to-output digit map is bijective. In particular each stream separately consists of independent uniform pairs.

### TWO-46 | Exact finite-history information law

Let H_k denote the conditional entropy in nats of the current carry given the previous k input pairs, averaged over those pairs, M=3^k. For every k≥1,

    H_k = log h + α/M − β/M².

Inside each initial fractional group g use its normalized stationary masses. At each possible vertical cut let R be the binary question of being above that cut on the real axis. Define I similarly for each imaginary cut. Then

    α = (1/h) Σ_g (Σ_R H(R) + Σ_I H(I)),
    β = (1/h) Σ_g Σ_{R,I} mutual_information(R,I).

Indeed a group has at most one active cut on each axis. Its final state inside the permuted group is exactly the tuple of the answers to the active questions. Each cut occurs with probability 1/M. Across axes any pair occurs with probability 1/M² by TWO-24. Adding the entropies of the single cuts and subtracting mutual information when both are present gives the law. Each axis has at most two candidate cuts per group, so 0≤β≤α by bounding each mutual information by the mean of its two entropies. Since α>0, the conditional entropy strictly decreases at every step k≥1.

At U345 the live SLC gives, with intervals of width 10^−12 starting at the displayed lower endpoints,

    H(C) = 2.629861397293…     α = 1.028263723018…     β = 0.007047858887….

These are directed decimal truncations of both rational bounds, see bounds.py and bounds.txt. TWO-03 supplies H(C). The exact rational log combinations in ALPHA.json and BETA.json were retained under TWO_MEMORY_ALPHA and TWO_MEMORY_BETA. GEN5_LOG_EVALUATE then used those returned references at 192 bits under TWO_EVAL_ALPHA and TWO_EVAL_BETA (evalALPHA.return and evalBETA.return). Each evaluation returned CERTIFIED_LOG_EVALUATION.

### TWO-47 | If the fractional class is also known

Given the final class and the last k input pairs, the best guess succeeds on average with probability

    1 − 7/(15M) + 1/(30M²)    for U345, k≥1.

The same cut calculation applies with each conditional partition valued by its largest mass. Start at one per group, add the change for each single split divided by M and the joint change beyond those two single changes divided by M², averaging over groups. Exact coefficients for three rotations are in memory.txt. The distinction between conditioning on the class and averaging without seeing it matters: taking a maximum over all states and summing the within-class maxima are different operations. TWO-48 records the initial local check that exposed the distinction.

**Reproduction.** memory.py uses two count vectors separated by the period from TWO-05 after the nilpotent bound of TWO-04. Their difference is proportional to π. It checks positivity and stationary balance exactly. For k=1 through 4 at (2,1),(3,2),(4,1) the code directly enumerates every input word and compares formal log coefficients and both guessing tasks to the formulas. The initial implementation compared a single maximum with a sum of group improvements. At (2,1), k=1 the integer discrepancy was 164 in the guess field alone. The corrected implementation checks 1/h separately and sums the group maxima for the second question. evaluate.py initially used a nonexistent native_result field. Switching to returned.result_ref fixed the local input builder before submission.

### TWO-49 | Two uniform streams with an exact joint memory length

Write Z_j for the observed pair of Gaussian input and output digits at time j. Then

    H(Z₁,…,Z_k) = k log 9 + H(qC mod 3^k).

Indeed the inputs are uniform and the output block for fixed inputs is in bijection with the initial numerator residue by TWO-07. This identity saturates its excess over k log 9 at H(C) after exactly K=ceil(log₃(2(a+b)−1)) pairs. The stationary paired process has Markov order exactly K. A K-pair suffix determines the carry entering that suffix and hence its final carry. At any shorter length the collision in TWO-07 has positive probability since every carry occurs. For the same observed suffix distinct initial carries imply different final carries by telescoping. Their future laws differ because a fixed known future input of length K separates them. Thus a shorter suffix cannot determine the conditional law of the future.

The mutual information of paired past and paired future equals H(C): both sides recover the boundary carry, and independent future inputs make the sides conditionally independent given it. By contrast, inputs alone on one side and outputs alone on the other share zero information, since a future output block is uniform for each starting carry and future inputs are fresh. The U345 paired process therefore has two-pair memory even though both individual streams are white. In stream.txt the first example moves from 9 to 21 distinct residue classes after the second pair. The script checks all input blocks through the exact memory length for four rotations. Columns are a,b,k,words,residue count,state count,largest residue weight,total weight.

### TWO-50 | Any full-support bias changes what can be recovered

Keep the input digit pairs independent and identically distributed over all nine possibilities with every probability positive. Use the stationary carry law, which exists uniquely because the positive transition graph is unchanged. Uniform pairs conceal the fractional class even after infinitely many outputs. **Every nonuniform law allows recovery of the current carry from past outputs alone with exponentially decreasing error.** This includes laws invariant under translations along a line of the digit plane.

Use the inverse machine with state v=−c/U and common driving output digit y. For two possible states the corresponding input digits x and x' differ modulo 3 by the state difference δ=v−v'. The output likelihood vectors are permutations of the input probabilities. Their affinity (sum of the square roots of paired likelihood products) is at most one, with equality precisely if δ modulo 3 belongs to the translation stabilizer of the input law. This stabilizer is a proper subgroup of the two-dimensional digit plane over the three-element field. Consequently it is either zero or a line.

Build a matrix indexed by unordered distinct state pairs. For each y send the square root likelihood product to the successor pair, omitting transitions where the successors agree. Its row sums are at most one. From every pair there is a positive path to a loss of mass:

* In the same fractional group, a sufficiently long zero word merges the states by TWO-24 applied to the inverse rotation.
* In different groups both scalar differences are nonintegral by TWO-08 applied to the inverse. The update is δ'=(δ−(x−x'))/3. If both residues vanish the difference divides by three until a nonzero residue appears. For an axis stabilizer the transverse difference similarly divides by three as long as its residue vanishes, and must eventually have nonzero residue. For a diagonal stabilizer a nonzero residue on the line has both components nonzero. Choose x freely by varying y. Varying only its real component can change the balanced difference x−x' by three on that axis alone. The two resulting next residues differ by a unit on that axis, so at least one lies outside the diagonal line. Different fractional groups never merge.

Finiteness therefore gives some power with maximum row sum ρ<1. To bound decoding error, sum over output words and competing initial-state pairs that end differently. For each observed word the mass outside its most probable final state is bounded by the sum of pairwise geometric means of the unnormalized path probabilities ending differently (grouping by final state only decreases that sum). Thus for n outputs the average error is at most the sum of square roots of initial pair masses times ρ raised to floor(n/power). The initial pair weights here are products of the two stationary probabilities. Summable errors imply eventual correctness almost surely by the first Borel–Cantelli lemma. The inverse exists on histories up to probability zero. Its convergence rate can depend on the bias.

### TWO-51 | An infinite memory transition

The output of every such nonuniform full-support law has infinite Markov order. Any finite output suffix leaves all fractional classes possible with positive conditional probability by full support and the permutation action. Different classes have distinct future output laws: they never merge, so the affinity argument makes their long output laws asymptotically distinguishable. The full output past determines the carry by TWO-50 and hence its future law. No finite suffix suffices.

Nevertheless the output entropy rate is exactly the input digit entropy. Conditioned on the initial carry, a block is a bijection of input words, and dropping that conditioning costs at most H(C) for the entire block. The single-output entropy is strictly larger than the rate for nonuniform inputs: the output probabilities mix translated input laws, all residue translations occur at positive stationary probability (the origin and one-step reachable carries need not alone suffice, but the numerator octagon contains all nine balanced pairs), and strict concavity gives the increase.

### TWO-52 | Exact affinity and guessing experiments

bias.py uses the U345 transition table. Weights are squares of integer amplitudes, normalized by their sum, so all affinity operations use rational numbers. The stationary vector is found by exact linear elimination on the balance equations, and finite posterior success is summed over output words. The four examples in bias.txt are uniform, imaginary-axis bias, diagonal bias and independent equal biases on both axes. For the axis and diagonal cases the worst pair overlap is still one after two digits but falls to 5/6 and 23/27 respectively after three. Uniform input retains overlap one through the twelve tested steps. With both axes biased the maximum falls to 5/6 at step two and optimal carry recovery after five outputs is 1428044159/1625028480. The live GEN5_ENTROPY returns TWO_BIAS_INPUT and TWO_BIAS_OUTPUT give input rate 1.735126456962… and single output entropy 2.190240616910… nats for the last case. Both endpoints truncate to these values at twelve decimal places (biasbounds.txt).

### TWO-53 | Each axis can stay perfectly uniform while their joint history reveals the bias

Take independent real and imaginary trits, uniform real and any full-support nonuniform imaginary law. **Each output axis by itself is an iid uniform trit stream, independent of the entire imaginary input stream.** Both axes together have infinite Markov order. Even their joint length-k blocks are exactly uniform whenever 3^k divides A or B. This hides bias for arbitrarily many initial lengths: take a=(3^ℓ+1)/2, b=(3^ℓ−1)/2 for ℓ≥1, so A=3^ℓ and the parameters are primitive.

Here is the geometry. At a stationary time write ξ and η for past input and output streams respectively, with the latest digit weighted 1/3, the preceding one 1/9 and so on in each coordinate. Telescoping gives η=Uξ−C. The fractional part of C is uniform over the h classes independently of the entire past input. Indeed every finite past block permutes a uniform incoming class, and the uniform group law is stationary and unique (the group walk remains irreducible). The h points modulo one are precisely the multiples of (A,−B)/h, since U generates all classes by coprimality. The real part of ξ is uniform on the centered unit interval, independent of its imaginary part z. Consequently, conditional on the imaginary input stream, the output point modulo the unit lattice has the law

    η ≡ (A,−B) t + (B,A) z/h,     t uniform on [0,1).

The independent uniform fractional shift joins h adjacent intervals of length 1/h into a full period. Each projection is uniform since A,B are nonzero integers. Balanced length-k prefixes correspond to the M=3^k equal centered bins per coordinate, with ties of probability zero. Conditional on the second real-valued output coordinate, the first is uniform on B equally spaced points, by coprimality. Thus if M divides B it is uniform in the M bins. Interchange coordinates for M dividing A. This establishes all the stream statements, since any finite set of times belongs to a finite block.

### TWO-54 | A one-dimensional detector for the first departure

Write R,S for the two output block integers and X_i for the imaginary input block. The exact statistic

    B R + A S ≡ T + h X_i (mod M),    T=B Re C + A Im C

retains the entire departure from uniformity. Indeed the uniform real input translates the output uniformly along every fiber of this statistic: the direction (A,−B) has order M and the linear form is onto. Total variation from uniformity on the M² output pairs equals that on these M bins. Here T is integral, given by b Re w + a Im w for w=qC. Its magnitude is strictly below D=(h+H)/2 by the carry geometry. For **rational** nonuniform full-support imaginary probabilities the distribution of h X_i has no zero Fourier coefficient on this cyclic group. Each digit factor is a weighted sum of 1 and a conjugate pair of roots of 3-power order. With unequal side weights its imaginary part precludes cancellation except at 1, which gives a nonzero factor. With equal side weights a zero would require rational cosine. Twice the cosine is an algebraic integer, hence integral if rational. Among 3-power roots the only negative rational cosine is −1/2, forcing all weights equal. Thus the output is uniform precisely when T is uniform modulo M, by Fourier inversion. In particular M>2D−1 guarantees detection since T then has too few values. For arbitrary real weights this Fourier step cannot be assumed: at angle 8π/9 equal side weights 1/(2−2cos(8π/9)) and central weight given by normalization yield a zero. The geometric uniformity theorem TWO-53 uses no rationality condition.

For the imaginary distribution (1,4,1)/6, delayed.py collapses the stationary calculation to 2D−1 values. It checks directly that every two carries with equal T have the same outgoing T weights. Generally the next T is determined by T, the imaginary digit and the observed pair via the displayed identity before reduction (subtract the observed statistic and divide by 3). The observed pair conditional on that imaginary digit is uniform on the corresponding three-element fiber. Hence T alone is a Markov state. Exact enumeration in delayed.txt gives U345 total variation zero at one pair and 77/1536 at two. At (5,4), the 9–40–41 rotation, all 81 two-pair probabilities are identical. At three pairs the variation is 16641513149/8920386195840.

### TWO-55 | The geometric delay is generically sharp

For each fixed primitive rotation let ℓ be the exponent of 3 dividing AB. At k=ℓ+1 the output is nonuniform for all full-support imaginary digit laws outside a proper algebraic subset of their probability triangle. The argument needs only one limiting example, because the finite stationary balance equations have a unique solution in the interior and Cramer’s rule makes every block probability a rational function of the weights there.

Let the imaginary digit tend in probability to zero. Then z in TWO-53 tends to zero in probability, and all bin probabilities converge to those on the line η=(A,−B)t modulo one, since grid boundaries have zero line measure. For a bin centered at (r,s)/M the probability is
             
    (1/M) Σ_j φ(Br+As+jM),

where φ is the density of the sum of independent uniforms of lengths B and A centered at zero. To verify this, use the area-preserving torus coordinates whose first row is (B,A) and whose second row completes it to an integer matrix of determinant one by Bézout. The uniform conditional measure on the zero fiber is the line above. The density of the first coordinate at zero contributed by the bin equals its area 1/M² times M times the periodized density shown. Continuity follows by transverse intersection of the line with both bin directions.

Subdivide the two uniform intervals into A and B unit pieces. Each pair of centers sums to a half integer because A and B have opposite parity. The remaining two unit uniforms give a triangular density whose integer samples put weight 1/2 at each neighboring integer. Thus the discrete probabilities φ(j) are the convolution of two consecutive uniform lists of lengths A,B and a fair two-point list, up to translation. Its Fourier coefficient at frequency one modulo M is nonzero when M divides neither A nor B, since M is odd. This gives a nonuniform limiting example and hence nonuniformity for nearby full-support laws. The argument supplies the claimed proper algebraic exception set, without settling every individual irrational law.

### TWO-56 | Why a vanishing digit factor needs separate treatment

For symmetric side weights p the one-digit average at angle θ is 1−2p+2p cos θ. At θ=8π/9 this vanishes for p=1/(2−2cos θ), a positive full-support example with irrational weights. Thus dividing by the digit factor could discard a possible exception. TWO-58 treats this case for U345. TWO-108 settles the digit-root mechanism for all primitive rotations.

### TWO-57 | A short polynomial that measures bias

The exception question in TWO-56 admits a smaller description. Let J be a digit taking values 0,1,2 with the input imaginary probabilities in that order. Put Z=Σ_{j≥1} J_j/3^j with independent copies, so Z=z+1/2 in the notation of TWO-53. Let R be unbiased stochastic rounding of hZ: at t+f, integer t and 0≤f<1, choose t+1 with probability f and t otherwise. Define

    P(x)=E x^J,    Q(x)=E x^R,    U_n(x)=(1+x+…+x^(n−1))/n.

The bias detector of TWO-54 has, up to integer translation, the following probability generating function evaluated modulo x^M−1:

    U_A(x) U_B(x) Q(x) ∏_{j=0}^{k−1} P(x^(h·3^j)).

To derive it, condition on the older imaginary fraction z. The conditional output phase in TWO-53 is uniform on the line Bη₁+Aη₂=hz modulo one. The probability of T=d is φ(hz−d) by slicing the centered square as in TWO-55. The independent centered unit-uniform pieces of lengths A,B give a triangular density at integer samples, which performs exactly stochastic rounding after translation by the two unit-piece centers. Their summed centers form a shift by a half integer and h is odd, so replacing hz by hZ leaves an integer shift. This yields U_A U_B Q. The remaining factors are the independent incoming imaginary block. The polynomial Q has degree at most h and Q(1)=1.

At any primitive Mth root with M>maximal power of 3 dividing AB, the two uniform factors are nonzero. A nonuniform real input law can eliminate at most 2·3^(k−2) of the 2·3^(k−1) primitive roots via the digit factors: cancellation needs equal side probabilities, and any two zeros of P are conjugates of a single order 3^j, j≥2. Each root then has 3^(k−j) primitive lifts at length k. Uniformity would require Q to vanish at the remaining roots. Consequently **4M/9>h guarantees detection**, for arbitrary full-support nonuniform real weights, provided k>v₃(AB). For laws with no root cancellation the stronger condition 2M/3>h suffices.

### TWO-58 | No exceptional bias for the built-in rotation

At U345, M=9, h=5, the generic six roots already exceed degree five. The only possible cancellation occurs at the digit roots exp(±8πi/9), requiring side probability p=1/(2−2cos(8π/9)). Since h=5, these eliminate the conjugate pair with exponents ±1 for x. The other four primitive roots would force divisibility of Q by

    (1+x³+x⁶)/(1−2cos(2π/9)x+x²).

The digit law is symmetric, so Q has symmetric coefficients. The remaining linear factor must be proportional to 1+x. Evaluating at 1 gives the required leading coefficient (2−2cos(2π/9))/6, exceeding 0.07798518.

But this coefficient is E max(5z−3/2,0). Given the first three balanced digits, their weighted contribution z₀ leaves a symmetric tail supported on [−1/54,1/54]. By convexity the conditional expectation is bounded above by the mean of the two endpoint values at z₀±1/54. SAMcalc at 64 fractional trits, using native_pi, native_cos, TernaryBall and trits_to_int over the 27 words, bounds the overall expectation above by 0.07059093 (exception.py, exception.txt). This rules out the remaining case. **Two pairs reveal every nonuniform full-support imaginary law with independent uniform real input at U345.**

### TWO-59 | Reduce the whole question to nine bins

Q can be computed or bounded without the full carry graph. Its probability vector is stationary for

    R_new = stochastic_round((R + hJ)/3)

with J independent and fresh rounding. Conditional on hZ, rounding first to integers and then through this update preserves the final probabilities, since each coarse rounding probability is piecewise linear with its breakpoints at integer values of hZ. The real identity Z_new=(Z+J)/3 then gives stationarity. The exact solver rounded.py uses this transition to inspect R modulo 3. Its printed values in rounded.txt are rounded for display. In the three-bin control (TWO-61) at h=5, the middle probability goes from 0.4 under uniform weights to 0.25 under (1,4,1)/6. Continuity gives a symmetric law between them with R uniform modulo three, so a three-bin test of R alone cannot exclude all biases. Stationarity is unique: coupling the same digits and uniform rounding draws contracts expected absolute distance by 1/3 each step. This also gives continuity, or one may use the original bounded digit series.

Here is a sufficient nine-bin test for every first possible length. Write

    F_k(x)=Q(x) ∏_{j=0}^{k−2} P(x^(h·3^j)),     k≥2.

The maximum of |F_k| over primitive roots of order 3^k is nondecreasing in k. Indeed for y primitive of order 3^(k−1), take the three cube roots x of y. The expected y-power after rounding n/3 is a convex combination of x^n with weights |1+x+x²|²/9. Expanding the square and summing over the cube roots verifies this separately for n modulo three. Thus Q(y) is the corresponding weighted sum of Q(x)P(x^h), and the remaining factors of F_{k−1} are common to the three lifts. This gives the assertion for k≥3.

At k=2, F₂ is the distribution polynomial of R+hJ. If two of its probabilities modulo nine, in the same residue class modulo three, differ by δ>0, its primitive maximum is at least δ/2 by discrete Fourier inversion. Hence at the first open length k=1+v₃(AB), M=3^k, the output total variation from uniformity is at least

    δ |P(exp(2πi/3))| / (AB M²).

Indeed each uniform factor at a primitive root has magnitude at least 2/(M times its list length) by the sine formula. The omitted last digit factor has the displayed magnitude. A Fourier coefficient at a nontrivial frequency is at most twice total variation. The factor |P(exp(2πi/3))| is √(3/2) times the Euclidean distance of the digit law from the uniform vector. This turns a finite triangle calculation into a bound valid even for arbitrarily small biases.

### TWO-60 | A finite proof over the whole continuum of weights

The nine-bin contrasts can be certified on an entire triangle of input probabilities at once. Index a vector by possible values r=0,…,h of R. For a fixed t form the expected difference of the indicators of r+hJ congruent to t and t+3 modulo nine. At each r take the minimum over the three vertices of the triangle. This is a lower bound throughout the triangle by linearity. Apply the stochastic rounding transition of TWO-59 to the lower vector and again take the componentwise minimum over vertices. Repeat. Positivity of all entries at any step guarantees a strictly positive stationary contrast for every law in that triangle: the genuine transition is order preserving, and integration against its own stationary law preserves the true contrast.

If a contrast fails to give a positive bound try another t. If none works, split the triangle into its four midpoint triangles. The initial triangle is the entire probability simplex including its edges. All operations use integers: at subdivision depth d the three vertices have denominator D'=2^d. The initial vector denominator is D', multiplied by 3D' per transition. The algorithm finishes only after every leaf has a strict witness, or explicitly flags an incomplete cover at the depth limit. This finite interval calculation uses Python for the simplex search and SAMcalc Gaussian arithmetic for rotation parameters. The supplied native menu has no probability-simplex subdivision operation.

At h=5 the 91 leaf certificates give δ≥43/1572864. At h=13 the 118 leaves give δ≥13190635331039/230844665274826752. See margins.py and margins.txt (ten transition steps allowed). This gives a second route for U345 independent of the trigonometric exception bound. The lower margins are certified guarantees and need not be optimal.

### TWO-62 | Extending the cover

The first 17 rows of covers.txt include every primitive opposite-parity pair 1≤b<a≤8 plus (9,2) and (9,4). Every row has a complete cover at a cap of 14 transitions and 15 subdivisions along a branch. Hence all those rotations have exact first detection 1+v₃(AB) for every full-support nonuniform imaginary digit law, closing the exceptional question of TWO-56 on that range. Rows give h, transition cap, numbers of triangles visited at successive depths and final leaf count. The repeated h=65 corresponds to two different rotations. The bound on depth controls computation only. It is not a restriction on the input probabilities.

### TWO-63 | Extending the certified range

The first Python sweep covers.txt ended with 17 rows. To complete the remaining a≤10 cases, triangle.cpp implements the same lower-vector calculation in C++17. With at most 18 transitions per contrast and D'=2^d, d≤20, it stores each lower bound in units of 2^−40. The initial probabilities have exact dyadic representation. Each transition uses the lower integer quotient after dividing by 3D', explicitly correcting negative truncation. Floors only decrease the bounds. The largest absolute intermediate in the dot product is at most 3·2^60 since vertex coordinates sum to D' and rounded vectors stay within [−1,1]. The computation therefore fits signed 64 bits. This is an auxiliary verification program for the simplex calculation, with the same SAMcalc parameters.

Compile with g++ -std=c++17 -O3 triangle.cpp -o triangle and run ./triangle 5 13 145 101 109 149 181. The first two cross-checks reproduce the 91 and 118 leaves. The other five complete (9,8) and (10,1),(10,3),(10,7),(10,9). All are covered (triangle.txt). Under TWO-53 the detection threshold holds for every full-support nonuniform imaginary law at every primitive pair through a=10. The contrast cover itself includes the closed triangle. Columns give h, completion status, certified leaves, maximum subdivision depth and minimum margin in units of 2^−40. A separate sweep.py groups rotation parameters by h.

### TWO-64 | A weak bias can be far harder to see than a fixed one

For the built-in rotation only **one twenty-fifth** of the input Fisher information per imaginary trit survives in the long-block limit at the uniform law. Yet for any fixed nonuniform imaginary bias the output has the full input relative entropy rate against uniformity. Taking the small-bias limit first or last gives different answers.

Keep the independent real trits uniform. Give the three imaginary trits probabilities (1+θ f_j)/3 with Σ f_j=0, f nonzero, and θ in a neighborhood of zero. Put σ²=Σ f_j²/3. Use stationary initialization at each θ. Let I_n be Fisher information at θ=0 in n output pairs, meaning the expected square of the derivative of the log probability. The following formula holds for every primitive rotation in TWO-07.

Let S be the sum of three independent uniforms on consecutive integer lists of lengths A,B,2 starting at zero, and S' an independent copy. For M=3^k set d_M equal to the shorter cyclic distance between S and S' modulo M. Then

    ρ_k = 1 − (9/(2M)) E min(d_M,M/3),
    I_n = (σ²/h²) Σ_{k=1}^n ρ_k.

**Derivation.** The detector in TWO-54 loses no information since the conditional distribution along each fiber is uniform for every θ. At zero bias the carry term T has, up to translation, the law of S plus a uniform integer on 0,…,h−1. Indeed hZ in TWO-57 is uniform on [0,h], giving rounded probabilities 1/(2h) at the endpoints and 1/h inside. The dependence of the carry distribution on θ contributes zero derivative at θ=0: for every fixed carry the independent incoming uniform imaginary block already gives a uniform scalar observation. The finite stationary law is differentiable by the same balance argument as TWO-55. Thus it suffices to average the sum of the input digit scores conditional on the null observation, keeping the null carry law fixed.

Consider the score of digit k from the low end. It depends only on the observation modulo M, since conditional on any additive offset the incoming imaginary integer is uniquely determined modulo each power of three. Remove S and the fixed translation for now. With a uniform h-point offset, for observed integer w in [0,M) the h equiprobable inverse cases have incoming integers

    floor((w+l M)/h),   l=0,…,h−1.

These cases enumerate offsets with multiplicity by division with remainder. Their top trits in ordinary shifted digits are floor(3(w/M+l)/h). Thus if h=1 modulo 3, each trit occurs floor(h/3) times with one extra copy of the top trit of w. If h=2 modulo 3, each occurs ceil(h/3) times except for one missing copy of the reflected top trit. After centering, the mean score is therefore a three-step function of w, equal to f or its negatively reversed version divided by h. Balanced-to-ordinary conversion adds a fixed translation at each modulus, immaterial to its energy.

Averaging over S shifts that function. Each level has mean zero over the three extensions of any fixed lower residue, so distinct levels are orthogonal at the uniform observation. The normalized autocorrelation of three equal step intervals at shift d is 1−9d/(2M) up to M/3, then −1/2 up to the halfway point. This follows from Σ f_j f_{j+1}=−Σ f_j²/2 with cyclic indices. Averaging this correlation at S−S' yields the formula.

For 3^k≥3(H−1), ρ_k=1−9 E|S−S'|/(2·3^k) exactly. Earlier ρ_k vanish through k=v₃(AB) and are strictly positive thereafter: the three-step function has nonzero primitive frequency one for every nonzero real centered f, and the uniform lists do not cancel that frequency once neither A nor B is divisible by M. In particular the first detectable length is sharp locally for **every** rotation without a bound on h.

### TWO-65 | The two orders of limits

Let D_n(θ) be output divergence from independent uniform pairs over n times and D(θ) the imaginary digit divergence from uniform. The entropy-rate argument of TWO-51 gives

    nD(θ)−log N ≤ D_n(θ) ≤ nD(θ)

by conditioning on the initial carry with N possible states. For θ≠0 the ratio D_n(θ)/(nD(θ)) therefore tends to one. For fixed n, Taylor expansion on the finite alphabet at the strictly positive uniform law gives a ratio limit I_n/(nσ²) as θ→0. Taking n→∞ next yields 1/h² by TWO-64. Thus the two iterated limits are exactly 1 and 1/h². This describes a statistical property of the stationary rotation. No numerical precision policy is involved.

### TWO-66 | Exact computations of weak-signal response

Run python3 fisher.py. SAMcalc convolve at scale zero builds the three list product and its autocorrelation as singleton intervals. The formula uses just this finite difference distribution even for lengths much larger than the support. For h=5,13,17,29 the script separately compares the null carry distribution with the stationary transition counts and directly averages the digit scores over all offset and word possibilities through five pairs, for three linearly varied score vectors. It also evaluates the formula for h=41 and through eight pairs for every example. In fisher.txt columns are k,ρ_k,I_k/σ². U345 at length two gives 67/7200. The (4,1) rotation first responds at the same length with just 1/979200. Equality of onset length alone does not determine signal strength.

### TWO-67 | Completed weight sweep through h=350

The directed triangle algorithm covers every primitive rotation with h≤350, namely 55 parameter pairs across 46 distinct h values. All therefore have first detectable bias at 1+v₃(AB) under TWO-53. The job for a wider range stopped after the parameter line for h=313. The saved continuation begins with that same header and finishes all cases through 350. Count the shared header once. The smallest recorded margin in a completed row is a lower bound for that row, not an optimized signal measurement. The reproducible single command after compiling triangle.cpp is python3 sweep.py 350 ./triangle. Larger h remain outside this certificate.

**How to read the split run.** Use sweep.txt lines 1–82 for completed pairs of header and result through h=305. Line 83 only announces h=313. The same header is line 1 of continuation.txt, where line 2 gives `313 covered 171904 11 286`. Read all ten lines of that file, ending at h=349. No result is counted twice. The controlling field is the word `covered` in the second column. The C++ program can print `incomplete` after exhausting its depth budget and still exit normally. The wrapper checks process failures, so the text field is essential. An incomplete row would leave that norm unresolved. All 46 retained result rows say `covered`.

### TWO-68 | The transition between the two limits

How much of a weak change can an observer see? A fixed nonzero bias eventually gives the full divergence rate, while infinitesimal bias retains only 1/h² locally. At the transition scale θ=t/√n the missing information has a precise form: the observer must distinguish h possible phases of one noisy signal.

Use TWO-64 notation, with h fixed, and put u=tσ. Define the circular correlation

    g(x) = 1 − (9/2) min(distance(x,ℤ),1/3),
    Γ_d = average of g(3^j d/h) for j=0,…,e(h)−1.

Let Z₀,…,Z_{h−1} be centered jointly Gaussian with covariance Γ_{r−s}. Under uniform observations the likelihood ratio of the biased n-block converges in distribution to

    L(u) = (1/h) Σ_r exp(u Z_r − u²/2).

In particular the output divergence tends to E[L log L] and its chi-square divergence tends to

    (1/h) Σ_d exp(u² Γ_d) − 1.

The latter for U345 is (exp(u²)+4 exp(−u²/5))/5−1. This law is independent of the direction of the centered three-component bias after scaling by σ.

**Derivation.** Work with the scalar statistic of TWO-54 shifted by a known constant to use ordinary digits 0,1,2. Under the null let w be uniform modulo 3^n. Conditional on any initial offset T=r the likelihood ratio is

    L_r = ∏_{k=1}^n (1+θ f_{j_k(r)}),

where j_k(r) is digit k from the low end of the unique input integer satisfying hX=w−r modulo 3^n. The unconditional likelihood mixes these ratios with the stationary probabilities of T. Its class modulo h is uniform even at nonzero bias: T=b Re w₀+a Im w₀ for carry numerator w₀, and this is an onto residue map with kernel qℤ[i] by substitution and index h. The class law is uniform by permutation and full support.

For every r the digit sequence under the null is iid uniform. Jointly the score vector at step k is a bounded martingale difference given lower observed digits: varying the next observed trit permutes the three possible input trits for every offset. For two offsets the mean normalized cross product is g(d_k/3^k), where d_k represents (r−s)/h modulo 3^k. This is the same three-step correlation as TWO-64. As k grows the argument is within O(3^−k) modulo one of −(r−s)3^(−k)/h, with the inverse power taken modulo h in the numerator. Averaging gives Γ_{r−s}.

For clarity, the conditional covariances concentrate about those means. Given the lower k−1 trits of one inferred input integer, the other is a fixed translate modulo 3^(k−1). The shift of the next trit depends on whether that translation wraps. Thus the conditional normalized covariance is 1 or −1/2 on either side of one threshold in the lower integer. Given the first l<k−1 digits, the remaining values are uniform on a progression, so the conditional mean differs from its unconditional mean by at most (3/2)·3^(l−k+1). Summing the resulting geometric covariance bound gives variance O(1/n) for each averaged entry. The bounded-increment martingale central limit theorem now applies to every linear combination: increments divided by √n vanish uniformly and the predictable variance converges to its stated constant. This also establishes positive semidefiniteness of Γ. Equal residues modulo h have limiting correlation one.

Taylor expansion of log L_r gives u times the normalized score minus u²/2 plus a term tending to zero in probability, by the iid second moment law and n|θ|³→0. The finite offset support, with total mass 1/h in each class, gives the displayed mixture. Each third moment E L_r³=(E(1+θ f)^3)^n stays bounded for fixed t. Convexity supplies uniform integrability for L log L and L². Taking Gaussian exponential moments gives the chi-square formula.

### TWO-69 | Exact information lost in the transition

Take unit vectors v_r with Gram matrix Γ and a uniform label R among h choices. Observe a standard Gaussian vector shifted by u v_R. Its mixture likelihood under zero shift is L(u). By the chain rule,

    E[L log L] = u²/2 − mutual_information(R, observation).

All shifts are distinct for u≠0 since Γ_d<1 off zero. The loss tends to log h as |u| grows, by nearest-mean decoding with vanishing error. Near zero the common mean direction has squared norm (1/h)Σ Γ_d=1/h², giving E[L log L]=u²/(2h²)+o(u²). Indeed multiplication by 3 permutes the residues and averaging g over the h equally spaced shifts gives 1/h² by summing the two linear pieces and plateau (h is coprime to 3). The quadratic likelihood expansion is justified by Gaussian exponential integrability.

The fraction E[L log L]/(u²/2) is nondecreasing in u². Independent Gaussian observations with squared signal strengths s and t combine by orthogonal projection into a single observation of strength s+t plus independent noise. For a fixed extra strength t the gain about R is the entropy of the extra observation conditioned on the old one minus the noise entropy. This decreases with old strength because weaker observations are randomized degradations of stronger ones. Thus mutual information is concave in strength, vanishes at zero and has nonincreasing ratio to strength.

### TWO-70 | Beyond the transition

For any θ→0 with nθ²→∞, the finite-block loss nD(θ)−D_n(θ) tends to **log h**, without taking a Gaussian limit first. Here D(θ) and D_n(θ) are as in TWO-65. By the entropy chain rule the loss equals the mutual information of T with the observed scalar block. Conditional on T the scalar is a bijection of the imaginary input. The class T mod h becomes recoverable, whereas information about the choice within that class vanishes.

For different classes compare the two inferred input words on a common observation. Their difference has numerator d over h. On matching successive observed digits, the updated numerator has the form (d+h(i−j))/3 for inferred digits i,j, and remains bounded by a constant depending only on h and the offset support. It stays nonzero modulo h. If d is divisible by 3 the inferred digits agree and d divides by 3. Therefore every fixed sufficiently long group of steps contains an unequal shift. Its likelihood affinity is the sum of square roots of the digit probabilities paired by a nonzero cyclic shift, at most 1−cθ² for sufficiently small θ with c>0 by Taylor expansion and nonconstant f. The pairwise affinity hence tends to zero exponentially in nθ². The same finite pair bound as TWO-50 gives class error tending to zero, so the information about the class tends to log h.

Within a class the competing inputs differ by an ordinary bounded integer. After a bounded number of low trits the remaining difference is zero or a single carry ±1. Its continuation requires an extreme digit at each step, with probability uniformly below one near θ=0. Thus the expected number of positions with a nonzero digit shift is bounded. The chain rule for divergence between the two offset laws charges O(θ²) for each nonzero shift and zero otherwise. By convexity the information given the class is at most the weighted average of those within-class divergences, hence O(θ²). Together these statements yield the claimed loss.

### TWO-71 | A block with more than 10^61 pairs

The transition is computable without generating the words. Set C_n(d) to the uniform-null inner product of two conditional likelihoods with offsets differing by d. By translation C_n(d)=C_n(−d), C₀(d)=1. For input probabilities p_i and ordinary digits i,j,

    C_{n+1}(d)=Σ_i 3 p_i p_j C_n(|d+h(i−j)|/3),   j ≡ i + d/h mod 3.

The sign convention chooses the second inferred input to differ from the first by d/h. Conditioning on the first low digit gives the recurrence. For 0≤d≤h+H−2 it stays within that range. Average against the distribution of the absolute difference of two independent stationary offsets and subtract one to get the exact chi-square divergence. That distribution comes from TWO-57 and autocorrelation. This uses an (h+H−1)-square transfer matrix rather than a list of size 9^n.

In crossover.py, SAMcalc convolve builds the offset and difference weights, BallMatrix.matmul powers the transfer, and native_exp evaluates the limiting formula. All interval calculations use 256 fractional trits. For f=(1,−1,0), θ=3^−j and n=9^j the limit uses u²=2/3. At j=64, n=9^64, the finite intervals and limiting intervals fall inside the same decimal bins:

| h | lower endpoint | bin width |
|---|---:|---:|
| 5 | 0.08968546344529313452 | 10^−20 |
| 13 | 0.03137507853948847630 | 10^−20 |

The finite and limiting values need not coincide. In crossover.txt the last two numeric endpoints on each example line are integers in units 10^−20 rounded outward. The separate n=7 rows use j=1 and are checked by direct enumeration of all 3^7 scalar words with integer weights. This is a certified computation of a distribution statistic, not a simulation of 9^64 time steps.

## How the rotation responds to weak signals

### TWO-72 | The rotation distinguishes marginal bias from pairing bias

For a weak perturbation of the nine digit-pair weights, the calculator is sensitive to *how* the input departs from uniformity. In U345 a change that preserves both trit marginals but alters their pairing retains four times the local information of a marginal change in the long-block limit. There is already a response to pairing in a single output pair, where the marginal response is zero.

Write the stationary iid input probabilities as (1+θ f(x,y))/9 for a centered real array f on the nine balanced pairs. All local information statements below evaluate derivatives at θ=0. Split f into its row mean, column mean and remaining interaction. Denote the sum of the first two variances by V and the interaction variance by J, under uniform weighting. For a block of n output pairs,

    I_n = Σ_{k=1}^n [V α_k + J β_k],    α_k → 1/h²,    β_k → D_pair.

Here α_k is ρ_k/h² of TWO-64. The new coefficient D_pair is computed from h points. Put w_i(x) equal to the periodic triangular interpolation weight at i=0,1,2: write 3x=j+r with integer j and 0≤r<1. Give indices j,j+1 modulo 3 weights 1−r,r and the third weight zero. Define

    G(x,y) = (3 Σ_i w_i(x) w_i(y) − 1)/2,
    D_pair = (1/h) Σ_{j=0}^{h−1} G(aj/h,bj/h).

**Why only two coefficients?** At uniformity the inverse input block for each initial carry is a translate of the same uniform word in Gaussian residues, with offset v=−C/U. As in TWO-64, differentiating initial weights contributes zero. The output score is the average of the translated input scores over the stationary initial law. Different digit levels are orthogonal by zero conditional means. On one level the centered real arrays are the orthogonal sum of four two-dimensional spaces: centered functions of x, y, x−y and x+y modulo 3. The last two span all zero-margin perturbations. For a fixed translation of the integer word, the top-trit changes are additive shifts determined by the lower digits and the translation. Conditional on the lower digits the top pair is uniform, so different spaces still have zero cross product. Within one space a nonzero trit shift gives normalized correlation −1/2 and zero shift gives 1. In a scalar translation by d modulo M=3^k the chance of each change equals the interpolation weight at d/M. The two axes have independent lower digits. This gives G for a difference, G with the second sign reversed for a sum, and G with one argument zero for an axis.

Explicitly draw two independent null offsets v,v'. In each axis form the residue of v−v' modulo M by inverting the denominator, and divide by M to get x,y. Then β_k=E G(x,y) and α_k=E G(x,0). Quarter-turn symmetry of the stationary law makes the two axes equivalent and likewise the two interactions. As in TWO-68 the residues divided by M differ by O(1/M) on the circle from multiplication of the fractional difference by the integer −M⁻¹ modulo h. The fractional differences are uniform over (1/p)ℤ[i] modulo ℤ[i], generated by (a,b)/h, and this multiplier permutes them. Continuity gives the formula.

**Checks.** axes.py sums all stationary offset differences for four rotations at seven levels through k=40. It independently enumerates all input words from all U345 states through k=3 to check scores 3 indicator(x=0)−1 and 3 indicator(x=y)−1. At k=1 U345 gives (0,1/64), and at k=2 it gives (67/7200,359/3600). See axes.txt. In direction.txt the two rotations (7,4) and (8,1) have the same h=65 but D_pair=356/65³ and 2237/65³.

### TWO-73 | A sharp directional bound

For this family D_pair≥1/h² and limsup h D_pair=1/2 as h tends to infinity. Thus changing dependence is at least as visible locally as changing a marginal, and can be more visible by a factor asymptotic to h/2.

On the unit torus put F(x)=exp(2πi floor(3x)/3) and Ψ(x,y)=F(x) conjugate(F(y)). The real part of its normalized translation correlation is G by the same trit-change rule. Averaging this correlation over the subgroup generated by (a,b)/h gives the squared norm of the subgroup average of Ψ, since that average is an orthogonal projection. Pointwise the sum is h cube roots of unity. It cannot vanish because 3 does not divide h, and its squared absolute value is a positive integer. This gives the lower bound.

For the upper asymptotic write Λ={(m,n)∈ℤ² : am+bn=0 mod h}. The orthogonal generators (a,b),(−b,a) have determinant h and span Λ by the index. The squared Fourier coefficients of F are 27/(4π²m²) at m=1 modulo three and zero otherwise, by integrating the three constant intervals. Projection keeps precisely the frequencies in Λ. Quarter turns cycle the four nonzero residue pairs modulo three with neither coordinate zero. Hence

    D_pair = [729/(64π⁴)] Σ_{(m,n)∈Λ, 3∤mn} 1/(m²n²).

Consider h times this sum in the sector |m|≤|n|. For fixed m, admissible n form one progression of step h before the exclusion modulo three. Each nonzero lattice point has squared length at least h. Thus |n|≥√(h/2) in this sector, and all but the nearest progression point contribute O(1/h) to Σ h/n² by the convergent inverse-square sum. This gives a uniform summable bound O(1/m²) on columns, including ties. The diagonal |m|=|n| contributes o(1) after scaling by h since |m|≥√(h/2).

Fix a finite cutoff on |m|. Points with |n|>K√h contribute O(1/K²)+o(1) after scaling. All remaining points in this finite strip are collinear for large h: the determinant of any pair is O(K√h) for fixed cutoff and must be divisible by h. On the line take a primitive generator (m₀,n₀) of its intersection with Λ. If either coordinate is divisible by three nothing remains. Otherwise the full line bound is

    h/(m₀² n₀²) · 2 Σ_{j≥1, 3∤j} j^−4 ≤ (1+o(1)) · 2(1−3^−4) π⁴/90,

since |m₀| is bounded and n₀²≥h−m₀². Remove K and the cutoff using the tail bounds. The other sector contributes the same amount, giving at most 1/2 after the Fourier prefactor. For b=1, even a not divisible by three, the lines generated by (a,1) and (−1,a) alone attain this limiting bound. This derivation uses the classical identity Σ j^−4=π⁴/90.

### TWO-74 | A residue switch inside one family

For b=1 and a positive even, let r=bal3(a). The exact answer is

    h³ D_pair = 3h−2                       if r=0,
    h³ D_pair = (h²+4h+r a−3)/2           otherwise.

Thus along a divisible by six the ratio to marginal response tends to three, whereas on the other even residues it grows like h/2. Both sequences approach the same zero rotation angle.

**Finite polynomial argument.** Multiply the h-point formula in TWO-72 by h³. For each j the two interpolation vectors after multiplication by h are piecewise linear in the integer residues and h. We justify a degree-six interpolation separately on each residue modulo three. Put a=3m+r₀ for r₀=0,1,2. Apart from j=a² write j=at+s with 0≤s,t<a. Then aj modulo h is as−t modulo h. By periodicity classify the unwrapped values 3(as−t)/h and 3(at+s)/h by their floors. The first only needs tests against k=0,1,2, the second against k=1,2.

For the first, a(3s−ka)≥3t+k is automatic if 3s−ka≥3 and impossible below zero. At values 0,1,2 it cuts t at floor((a(3s−ka)−k)/3). For the second test, 3s≥a(ka−3t)+k is automatic if ka−3t<0 and impossible if ka−3t≥3. At the other three values it cuts s at ceil((a(ka−3t)+k)/3). Thus split each coordinate into intervals at those cuts and at the exceptional singleton positions. Every half-open endpoint is an affine integer function of m: multiples of m plus constants between −3 and 3, including 0 and a. For example singleton positions have the form (ka+d)/3 or (ka−d)/3 with d=0,1,2 when integral. Add one for the end. The ordering is fixed for m≥8. On each rectangle the two scaled interpolation vectors are polynomials of total degree at most two in (m,s,t). Summing their product and the h² term over two affine ranges raises degree by at most two by the ordinary power sums. The last j=a² contributes a polynomial of degree at most four since the two residues h−a and h−1 stay in the top interval for large a. This establishes degree at most six.

Seven evaluations per residue suffice for m≥8. directional_law.py uses SAMcalc GaussianInt.mod and norm_sq with exact rational summation. The even values a=24 through 64 provide seven per residue. The smaller even cases are evaluated directly and a=66 gives a further check. In directional_law.txt the last two columns are computed h³ D_pair and the displayed formula.

### TWO-75 | An exact calculation for a lattice larger than 10^200

The h-point directional sum in TWO-72 can be evaluated in O(log h) arithmetic operations. Bit cost depends on integer size. The saving comes from summing whole pieces of a folded line simultaneously. SAMcalc supplies the Gaussian norm and balanced residue. The native menu and calculator have no weighted floor-sum operation for this rational line, so floor_response.py implements the recurrence with Python exact integers.

Permute the first coordinate residue to x=0,…,h−1. The second becomes y=cx mod h for c=b a⁻¹ mod h. Split each axis at ceil(h/3),ceil(2h/3). The scaled interpolation weights on each of the nine rectangles are affine. Their products need only sums of 1,x,y,xy. For prefix x<I,y<J put F=floor(cx/h), G=floor((cx+h−J)/h). The indicator of y<J is 1+F−G. Multiplying the indicator by F gives F+binom(F,2)−binom(G,2), since G−F is zero or one. Use y=cx−hF and inclusion-exclusion. Only binomial moments of total degree at most three remain.

Write S(i,j;n,m,a,b)=Σ_{x=0}^{n−1} binom(x,i) binom(floor((ax+b)/m),j). First divide a,b by m with remainder. Restore the quotient terms by Vandermonde’s identity and express polynomials in x in the binomial basis by forward differences at zero. This preserves total degree. With 0<a<m, 0≤b<m, n>0, j>0 and Y=floor((a(n−1)+b)/m), the reduced recurrence is

    S(i,j;n,m,a,b)=binom(n,i+1)binom(Y,j)−S(j−1,i+1;Y,a,m,m−b+a−1).

Indeed expand the second binomial as a sum over levels t=0,…,Y−1. The excluded x form a prefix of length ceil(((t+1)m−b)/a), giving the subtracted term. Zero a or Y makes the reduced positive-j sum zero and j=0 is the ordinary hockey-stick sum. The modulus steps are Euclidean divisions. The fixed collection of moments shares one recursive call per level per prefix.

floor_response.txt records all 186 direct comparisons for primitive a≤30 as one passed assertion count, followed by four large examples. Columns are a,b,h,h³D_pair and number of distinct moment calls. At a=10^100,b=3^170 the lattice has more than 10^200 points and the computation used 2776 distinct calls. The a=10^40,b=1 case also checks the independent TWO-74 formula. The demonstration uses default Python recursion limits. An iterative stack would extend it to longer Euclidean chains.

### TWO-76 | All positive limiting peak heights

The possible positive limits of h D_pair along primitive rotations with h→∞ are exactly

    1/(2r),  where r is a sum of two integer squares,
    3 does not divide r, and the exponent of 2 in r is even or one.

For example 1/2, 1/4, 1/8 and 1/10 occur. The superficially plausible 1/16 is missing because r=8 has exponent three. Zero occurs along the multiples-of-six family of TWO-74.

**Derivation.** Group the Fourier sum of TWO-73 into lines and their quarter turns. A primitive lattice line generator has the form

    (m,n)=(ai−bj,bi+aj),   gcd(i,j)=1,    m²+n²=h d,    d=i²+j².

Here primitive means in Λ, not necessarily primitive in the ambient integer plane. When 3 divides neither coordinate, all its multiples and their quarter turns contribute exactly 1/(2m²n²) to D_pair by summing the inverse fourth powers. Otherwise they contribute zero.

If h D_pair stays bounded away from zero, the finite-strip and tail argument in TWO-73 supplies a nonzero contributing point with bounded |m| and |n|=O(√h), after a quarter turn. Pass to its primitive generator. Then d is bounded. On a subsequence i,j,m are fixed, up to signs. Since a>b>0, the limiting ratio b/a=i/j requires 0≤i≤j with j>0. All other directions contribute o(1) after scaling, by the same strip argument: for any larger fixed strip cutoff the determinant forces collinearity with this generator, and the excluded tails tend uniformly to zero. The resulting limit is 1/(2d m²). Here 3∤m and 3∤d by coprimality. If d is even then i,j are both odd, d has exactly one factor of two and m must be odd. Otherwise d is odd. This gives the stated restrictions.

Conversely take any allowed r and divide the two coordinates of a sum-of-squares representation by their gcd |m|. Order their absolute values as i≤j. The condition on the exponent of two forces |m| odd when i,j are both odd. Solve ai−bj=m along its integer line (a,b)=(a₀,b₀)+t(j,i). For i=0 choose m negative so b>0. For i=j take m positive so a>b. For interior slopes either sign works. For each odd prime dividing m skip the single parameter residue making both coordinates zero modulo that prime. If d is odd choose the one parity giving a+b odd. For even d it is automatic. Avoid the one residue modulo three making n=bi+aj zero since n increases by d per step. These independent conditions leave an infinite progression by the Chinese remainder theorem. Every sufficiently large member is primitive and gives the desired limit.

### TWO-77 | How often do large responses occur?

Fix a positive cutoff parameter R. Count primitive rotations with h≤X and h D_pair≥1/(2R). Up to a bounded number depending on R alone, they are exactly the union of the lines in TWO-76 satisfying d m²≤R, m nonzero and 3∤mn. Each such line qualifies at every admissible point because its contribution after scaling is

    h/(2m²n²)=1/[2m²(d−m²/h)] > 1/(2d m²).

Infinitely many additional points would give a subsequence with the fixed generator of TWO-76 and limiting height at least 1/(2R), contradicting exclusion from the union. Distinct listed lines intersect in at most one point. On each signed line with admissible sign as above the count is

    √(X/d) · (2/3) · parity_factor · ∏_{odd primes p dividing m}(1−1/p) + O_R(1),

where parity_factor is 1 for even d and 1/2 for odd d. This follows by counting the allowed parameter residues from TWO-76 along a segment of parameter length √(X/d)+O_R(1). Sum over both signs at interior slopes and one sign at boundary slopes. Thus above any attainable fixed positive threshold the count grows on the square-root scale in X.

**Finite exceptions (TWO-78).** peaks.py identifies all seven unsigned labels through R=16. It evaluates one large rotation on each line with a≥10^25 and checks 0<2r h³D_pair−h²<10^−40 h². In peaks.txt the census rows give X,R,line count,actual count,excess and up to three last exceptional pairs. At X=10000 the counts for R=1,2,5,10 are 33,79,140,186. For R=5 there is one extra pair (5,4). For R=10 there are nine. The finite counts show why the bounded-exception term matters. The large example rows give i,j,|m|,r,a,b and the exact positive residual.

### TWO-79 | The least visible pairing change

How close can a change in pairing come to being as difficult to observe as a marginal change? For equal input variance under TWO-72, the ratio of limiting information rates is R=h² D_pair. Its exact minimum over the whole family is **109/37**, attained at (a,b)=(6,1), the 35–12–37 rotation. In fact every such rotation obeys

| h modulo 9 | Lower bound on R |
|---|---:|
| 1 | 3−2/h |
| 2 | 7/2−2/h |
| 4 or 5 | 4 |
| 7 | 7/2+2/h |
| 8 | 3+2/h |

The bound only uses how evenly a translated lattice can fill nine boxes. It strengthens the lower estimate of TWO-73 and is exact throughout b=1, 6 dividing a by TWO-74.

**Derivation.** Translate the h torus points (aj/h,bj/h) by a uniform point of the unit torus. Let C_{rs} be the nine occupancies after splitting each axis into thirds. The unnormalized two-dimensional order-three Fourier transform of the table has constant term h. Each of the four nonconstant axial modes has squared magnitude one since a projected axis has counts q or q+1, q=floor(h/3), differing from equal occupancy by a single extra or missing point. Each of the other four modes has expected squared magnitude R by the subgroup projection of TWO-73 and quarter-turn symmetry. Parseval therefore gives

    h²+4+4R = 9 E Σ C_{rs}² = 81 E C_{00}².

Condition on the numbers u,v of projected levels in the two selected intervals. These counts are independent, each q with probability (3−r)/3 or q+1 with probability r/3 for r=h−3q. Within each fixed size the interval starts uniformly on the circular h-grid by translation symmetry. Thus the conditional mean of C_{00} is μ=uv/h. For any integer count c the product (c−t)(c−t−1) is nonnegative with t=floor μ. Consequently

    E[C_{00}² | u,v] ≥ (2t+1) μ − t(t+1).

Substitution in the four cases gives the table. For instance for h=9k+1, q=3k the three floors for q²,q(q+1),(q+1)² divided by h are k−1,k,k. The general computation is in boxes.py. Because h is odd, a sum of squares and prime to three, h≡1 modulo nine requires h≡1 modulo 36 and thus h≥37. The remaining bounds exceed 109/37 (in the second row h≥5 suffices). At 37 the representation with a>b>0 is unique, and TWO-74 gives equality.

**Exact equality test.** Every rectangle made of u consecutive horizontal and v consecutive vertical levels, u,v in {q,q+1}, must contain either floor(uv/h) or ceil(uv/h) lattice points. Conversely this property suffices. The excess above the tabulated bound is 81/4 times the expected product (C_{00}−t)(C_{00}−t−1). The need for near-perfect balance explains why even rotations of the same norm can differ.

### TWO-80 | Finding the bound

The preliminary floor-moment survey low.py found exactly 13 examples with R<3 among 1314 primitive pairs through a=80, all (6k,1). A second route in roots.py measured the squared magnitudes of sums of cube roots of unity. It fixes the horizontal shift by reindexing points and samples all h vertical offsets in units of 1/(3h), which suffice for the squared magnitudes since shifting by a third only changes phase. Its coordinate output (x,y) denotes x+yω with ω=exp(2πi/3) after a common phase normalization. At h=37 the four values have counts 21,8,4,4 and total squared magnitude 109. The individual sums vary, so the useful invariant came from including both axis counts in Parseval.

In boxes.txt all 1314 examples meet the lower bound and the final list gives those achieving equality in their residue row. These are U345 and the 13 examples above. At h=37 the 12 by 12 windows contain three or four points, the 12 by 13 windows four or five, and the 13 by 13 windows four or five. TWO-81 proves that this list exhibits all equality families.

### TWO-81 | Complete classification of the least visible rotations

The pattern in TWO-80 holds without a size cutoff. **The nine-box lower bound is sharp precisely at (2,1) and (6m,1) for positive integers m. The latter are exactly the rotations with R below three.** We keep the primitive hypotheses of TWO-72.

First, hR is an integer congruent to h modulo three. Indeed the mixed Fourier mode in TWO-79 is a sum of h cube roots. Subdividing each shift axis into 3h intervals gives a constant mode on each open cell. Translation by a lattice point shifts the horizontal cell index by a multiple of three, and translation by a third shifts it by h while changing only phase. Since h is prime to three, every horizontal index reduces to zero. Vertical shifts by thirds leave h equally weighted indices. Thus hR is a sum of h squared absolute values. Each equals x²−xy+y² for a sum x+yω and is congruent to (x+y)²≡h²≡1 modulo three. This excludes equality for h≡2,7 modulo nine by half-integrality.

Write q=floor(h/3). For h≡4,5 modulo nine, all allowed rectangles must have counts k,k+1 with k=floor(h/9). With h≥13 we have a≤q. The grid contains (0,0) and (a,b). Shrink [0,q] × [b−q,b] to [1,q] × [b−q,b−1] on the circular grid. Both points disappear, impossible for counts differing by at most one. At h=5 the direct value R=4 gives equality.

It remains to analyze h=9k+ε with ε=±1. Reflect the vertical axis if needed so the grid is (x,cx) modulo h with 0<c<h/2, c≡±b/a and c²≡−1. Put t=3k. Count the points in columns 0 through t−1 and t rows starting at j, calling the result f(j).

* For ε=1, f takes values k−1,k. Extending to column t must restore at least k. Thus every deficient window includes row ct.
* For ε=−1, f takes values k,k+1. Removing column t−1 must give at most k. Thus every excess window includes row c(t−1).

In either case f equals k outside t consecutive starts. Its forward difference has support in an arc of span t. Yet that difference is exactly

    1_S(j+t) − 1_S(j),   S = {cℓ mod h : 0≤ℓ<t}.

Multiplying the support by c⁻¹=−c gives the symmetric difference of two length-t intervals separated by circular distance d=||ct||_h, where the bars mean distance to the nearest multiple of h. Since t<h/2 this includes an interval of length L=min(t,d). Hence the original support includes L successive points at step c. Inside an arc of span t each increment must be +c because the other increment c−h has magnitude greater than t. Consequently (L−1)c≤t. Since 3t≡−ε we have 3d≥c, and also 3t≥c. This forces

    c²−3c ≤ 3t ≤ h+1.

If c²+1≥2h, then c²−6c≤3, so c≤6. Here h≥17, leaving only c=6 under that assumption, and 37 has no such proper divisor. Hence c²+1=h. The lifted grid lattice has orthogonal basis (a,±b),(∓b,a) with determinant h, since both generators satisfy the congruence and the grid has index h. The vector (1,c) of squared length h must therefore be a signed basis vector. This forces (a,b)=(c,1). TWO-74 now gives equality exactly when six divides a.

Finally the only row allowing R<3 is h≡1, and there hR≥3h−2 with next possible value 3h+1 by the congruence. This proves both assertions.

### TWO-82 | Window alignment control

The initial local diagnostic equality.txt positioned the arc endpoint at ct for both signs and used a row origin of zero in the trimming example. The (3,2) trim lost only one point and the (4,1) derivative showed eight positions outside the chosen arc. Correcting the endpoint for ε=−1 and the row origin to b−q gives a loss of two and six outside positions respectively. See equality.py and equality_fixed.txt. The derivative columns give c,d,support size,number outside,(d−1)c,t. Use min(t,d) in the proof even when d exceeds t. No native control_outcome was returned for this local diagnostic.

### TWO-83 | Counting what a trim must erase

A failed attempt to bound the number N of grid points in [1,q]² directly led to a stronger inequality. For h=9k+r with r=4 or 5, q=3k+1, the TWO-79 estimate improves to

    R ≥ 4 + 9k/(2h).

For instance at norm 41 the guaranteed ratio rises from 4 to 182/41, the exact value. Here is why even a shortage of points in that particular square costs information.

Use the same uniform circular grid starts for an outer square [0,q]² and an inner square [1,q]², translating both together. Divide the TWO-79 penalty by two, writing P(z)=(z−k)(z−k−1)/2. Both squares have probability weight at least 1/9 in the mixture over side lengths, so

    R−4 ≥ (9/2) E[P(outer count)+P(inner count)].

Every time two points disappear the sum of penalties is at least one. One point must lie on each deleted edge away from their intersection, since every row and column has exactly one grid point. Their difference has coordinates (u,−v) with 1≤u,v≤q. By quarter-turn symmetry there are exactly N possible such vectors. Each gives h placements by translation along the lattice and no placements overlap, by uniqueness on each edge. This contributes N/h to the expectation.

If N<k, also consider the h translates with the shared deleted corner on the lattice. Only one point disappears there and the inner count equals N. Its penalty is at least k−N. Thus even when the first contribution falls short, these disjoint starts make up the full difference. This gives the asserted bound for every size.

### TWO-84 | What failed in the short-vector count

trim.py used the TWO-75 rectangle sums and exact responses on primitive a≤100. Among the 337 pairs in residue four, N−k ranges from −9 to 11. Among the 341 in residue five it ranges from −10 to 10. Thus N≥k fails in both classes. The first column of the sorted rows in trim.txt is 2hR−8h−9k, followed by N−k,a,b,h. Each class also has a list excluding consecutive a,b. The first class has minimum residual 27 and the second has zero exactly on the 33 consecutive pairs with a≡2 modulo three. No native control_outcome was returned for this local check.

### TWO-85 | A second infinite family of sharp rotations

For every integer m≥0 take (a,b)=(3m+2,3m+1). Then h≡5 modulo nine and

    hR = (9h−5)/2.

This attains TWO-83 at every such m. For a finite polynomial proof use the grid slope c=2a−1=6m+3, since ac=h+b. Here 2h=c²+1. Index the horizontal levels j=ct+s with 0≤t<(c−1)/2 and 0≤s<c, followed by t=(c−1)/2 and 0≤s≤(c−1)/2. The vertical coordinate is cs−t modulo h. As in TWO-74 we need the floors of 3j/h and 3(cs−t)/h. For the former test thresholds n=1,2 and for the latter n=0 through 5. Their comparisons are respectively

    c(6t−nc) ≥ n−6s,       c(6s−nc) ≥ 6t+n.

Only values δ=−5 through 0 of the first parenthesis or δ=0 through 3 of the second require a further cut. Split at each such singleton when integral and at its successor. The additional cuts are ceil((n−cδ)/6) in s or floor((cδ−n)/6)+1 in t respectively. Every endpoint, including the original ranges, is affine in m with integer slope and constant between −4 and 4. Integrality of each singleton is fixed since c≡3 modulo six. Hence ordering is fixed from m=9 onward. Each scaled interpolation product on a resulting rectangle is polynomial of total degree at most four and summation adds at most two degrees. Seven values at m=9 through 15 therefore prove the identity for all m≥9. diagonal.py evaluates the original SAMcalc Gaussian grid for m=0 through 17, including all earlier cases and two further checks. diagonal.txt gives m,a,b,h,N,hR and predicted hR. This proof establishes attainment. TWO-86 proves uniqueness in residue five.

### TWO-86 | A forced empty strip gives uniqueness

**Equality in TWO-83 holds exactly for the consecutive family of TWO-85.** In particular the bound is strict in residue four. The key to the converse is that an extreme count in a square forces points on all four sides.

The cases h<85 are in the complete TWO-84 sweep (a≤9 suffices). For h≥85 we have q≥3a since h−2≥9√h. Write c for the signed slope b/a modulo h, allowing a vertical reflection and thus either sign. Put L=q in residue four and L=q+1 in residue five. Choose the reflection so s=cL modulo h has representative 0<s<h/2. This is possible because 3L≡±1 and c is invertible. Write P for grid points (v,u) with both coordinates in [1,q]. This set contains either (a,b) or (b,a) by the choice of reflection.

Under equality, both mixed rectangles (q by q+1 and its transpose) always have count k or k+1. So does the more heavily weighted square, inner in residue four and outer in residue five. Indeed all their extra weights were discarded in TWO-83 and their penalties are nonnegative. Now for any (v,u) in P use the outer square [0,q] × [−v,q−v]. Its left and bottom sides have points (0,0),(u,−v) by quarter-turn symmetry. Trimming those sides loses two.

* In residue four, the outer count is at least k+2. Removing the top alone must lose a point by the mixed count. Removing both top and left must lose two by the inner count. Thus the top point has horizontal coordinate in [1,q].
* In residue five, the inner count is at most k−1. Extending the inner square upwards by one row must gain a point by the mixed count. Again its horizontal coordinate lies in [1,q].

In either case the required row is L−v. Its horizontal coordinate is u−s modulo h since c⁻¹=−c. Hence u>s for every (v,u) in P, with no wrap possible into [1,q]. In particular s<a. This is the forced empty strip.

For residue four c≡−3s, so (3s,1) belongs to P, impossible. For residue five c≡3s. Write 1+9s²=nh. If n≥3 then 3s²≥h−q (both sides integral and h=3q+2). Choose the least positive j with 3sj≥h−q. Then j≤s and 3sj<h since 3s≤q. The point (h−3sj,j) belongs to P, again impossible. Thus n≤2 and n=1 is excluded modulo nine. The vector (1,3s) has squared length 2h. In the orthogonal lattice basis of TWO-81 its two coefficients must each be ±1. Its first coordinate then forces a−b=1. Finally 3s=a+b gives a≡2 modulo three, as claimed.

## How to calculate an entire progression at once

### TWO-87 | Looking past the two sharp families

After excluding the TWO-81 and TWO-85 families, next_low.py orders the remaining primitive pairs through a=120 by exact R separately for each h modulo nine. In next_low.txt each header gives residue and sample size, followed by eight rows a,b,hR,h,R (last column rounded). The first eight in residue one all satisfy a−3b=1. Those in residue two satisfy a−2b=−1. In residue four they have b=2. These are precisely the kinds of lines that generate large peaks in TWO-76, but here one frequency coordinate is divisible by three. What information remains when a whole line disappears?

### TWO-88 | Removing a peak leaves a bounded response

Fix coprime integers i,j with j>0 and 0≤i≤j. Take primitive rotations tending to infinite h on the line

    M=ai−bj fixed and nonzero,    N=bi+aj,    M²+N²=d h,   d=i²+j².

In R the contribution of the line (M,N) and its quarter turn is exactly h²/(2M²N²) if neither coordinate is divisible by three and zero otherwise. **The entire remainder is O(1)** with constant depending only on M,i,j. This strengthens the o(h) consequence of TWO-76 along each such progression.

Use the Fourier lattice of TWO-73 with coordinates (x,y). For points off both lines, in the strip |x|<h/(2N), the nonzero determinant My−Nx is a multiple of h. Hence |y|≥h/(2|M|). For each x the y coordinates have spacing h, so the sum of h²/y² there is bounded uniformly. Summing 1/x² proves boundedness in this strip. The other strip follows by rotation and the two strips are disjoint on the remaining contributing points for large h. Elsewhere both coordinates divided by √h are bounded away from zero. On that scale the lattice has minimum separation one, so unit boxes have uniformly bounded occupancy. The summand is the inverse product of the two squared scaled coordinates, giving a convergent double sum over boxes. This proves the claim.

### TWO-89 | The smaller rotation hidden in the limit

Suppose now 3 divides N. Define T(j,i) by the same TWO-72 grid calculation as R, allowing even d and the axis pair (1,0). Then

    lim R = T(j,i) + 2    for |M|=1,
    lim R = T(j,i) + 5    for |M|=2.

For example, along (a,b)=(10+9t,3+3t) the response tends to 14/5+2=24/5. Along (7+12t,4+6t) it tends to 4+2=6. The second term measures information that would be missed by simply substituting the limiting angle.

**Interior.** Write (x,y)=(au−bv,bu+av). In the region outside both strips of TWO-88, for fixed u,v the scaled coordinates tend to (X,Y)/√d with X=ju−iv,Y=iu+jv. The exact identities

    d x = N X + M Y,    d y = N Y − M X

show that 3∤xy iff 3∤XY, since d is prime to three. Every surviving fixed pair eventually lies outside the strips because the scaled cutoff tends to 1/(2√d). The box argument of TWO-88 makes the tails uniformly small outside large discs, and the rotation preserves radius. Thus the limiting interior sum, including the prefactor of TWO-73, is T(j,i). That Fourier identity needs only coprimality for the grid and quarter-turn invariance, so it also applies to the even norms here.

**Edges.** In the vertical strip fix x and the nonzero integer ℓ=(My−Nx)/h. Then y/h tends to ℓ/M. Inverting the basis gives

    u=(ix+bℓ)/M,   v=(jx+aℓ)/M.

For |M|=1 every pair is allowed. For |M|=2 the two congruences require exactly x≡ℓ modulo two, since (a,b) and (j,i) are nonzero proportional vectors modulo two. In either case 3∤xy is equivalent to 3∤xℓ. The strip summand is bounded by 4M²/(x²ℓ²), so we may sum its limit. The two strips together give

    2 [729/(64π⁴)] M² Σ 1/(x²ℓ²)

with these restrictions. For |M|=1 the sum is (8π²/27)² by the inverse-square identity. For |M|=2 the even part in each coordinate carries one quarter of its weight and the odd part three quarters. Matching parity retains 10/16 of the product. The two answers are 2 and 5.

split_limit.py uses SAMcalc Gaussian grids for T and the exact TWO-75 calculation for seven progressions at t=0,10,10^8. In split_limit.txt each group starts with a,b,j,i,M,N,T. The steps in units of (j,i) are 6,3,3,6,6,6,6 respectively. Rows show t,R,limit and the signed difference rounded for display. The limits are 3,9/2,24/5,6,6,96/13,9.

### TWO-90 | Two finite grids give the constant term on every fixed line

Keep the hypotheses of TWO-88. Let (a,b) progress by multiples of 3|M|(j,i) through primitive rotations. The bounded part of R after subtracting the exact TWO-88 peak has a **rational limit**, computed from just two finite grids of sizes determined by d and |M|. This includes active peaks. Even a single fixed line can have several limits. For example with b=3 the progressions a=10+18k and a=16+18k have no peak and tend respectively to 5 and 8.

For an integer matrix H with columns U,V and D=|det H|>0 define

    G(H) = [729/(64π⁴)] D² Σ 1/(z₁² z₂²),
    z=H(u,v),  z₁z₂≠0,   3∤(au−bv)(bu+av).

Then the limit is

    G([[j,−i],[i,j]]) + 2 G([[a,−b],[−j,i]]).

Use the starting a,b in this expression. The first matrix describes the interior of TWO-89. For fixed u,v it has the same limiting scaled coordinates, with the original exclusion modulo three retained. If either limiting coordinate vanishes the point is eventually outside the interior because the scaled cutoff tends to a positive constant. The same box domination applies.

For the vertical edge, the second matrix sends (u,v) to (x,ℓ). Holding (x,ℓ) fixed and increasing (a,b) by t(j,i) changes its inverse coordinates by (tiℓ/M,tjℓ/M). This preserves integrality and the exclusion modulo three when 3|M| divides t (here the bars around M denote absolute value). Excluding ℓ=0 removes the peak line. For each remaining fixed pair with x nonzero, the point eventually belongs to the vertical strip. The bound and limit from TWO-89 apply unchanged. Rotation supplies the identical horizontal edge contribution. Every primitive sequence on the line splits into finitely many classes of this kind.

**Finite evaluation.** Put n=3D, B(r)=6r²−6nr+n² for 0≤r<n. For 0≤r,t<n set p=(r,t)·U and q=(r,t)·V. Use W(z)=2 when n divides z and −1 otherwise. Then

    G(H) = 9D/(64 n⁴) Σ B(r)B(t) W(ap−bq) W(bp+aq),

summing only where D divides p and q. Indeed the allowed points form four cosets of 3Hℤ². Representatives before applying H are ±(a,−b)±(b,a), with independent signs, because h is invertible modulo three. Character orthogonality on the quotient of order 9D gives a factor 1/(9D) and exactly the two W factors from summing the signs. The annihilating characters have frequencies (r,t)/n as above by the adjugate formula. For each axis the nonzero inverse-square Fourier sum at r/n is π²B(r)/(3n²), obtained by integrating the quadratic twice by parts for its Fourier coefficients. Multiplying gives the displayed rational sum. The supplied implementation scans n² pairs per grid. Its cost is independent of distance along the progression.

grid_limit.py evaluates twelve examples, including two with active peaks. Each group of grid_limit.txt gives a,b,j,i,M,N,interior,both edges,total limit. The next three rows give k, exact R minus the peak, and signed deviation from the limit in floating display, using step 6|M|(j,i) and k=0,10,10^12. All final deviations are below 10^−8 by exact rational comparison.

### TWO-91 | The ninefold normalization control

The first local implementation used 81D instead of 9D in the numerator. It missed the factor nine from the quotient order. At (6,1) the long progression then gave a predicted limit of 27 against the exact TWO-74 limit of 3. The assertion stopped the run at the first example. grid_normalization.txt preserves that output. Correcting the normalization gives interior 1 and edges 2 in grid_limit.txt. No native control_outcome was returned.

### TWO-92 | Two samples recover an entire tail exactly

For any primitive starting pair of TWO-88 use step 6|M|(j,i) and retain a>b>0. Let C be the TWO-90 constant, m=|M| and e=1 if 3∤MN, otherwise e=0. **Once N>24m², the exact formula is**

    hR = e (N⁴+3m²N²)/(2m²d³) + C h + w N + z.

Only w and z remain to be found. Any two distinct samples in this range determine them. Without calculating C, three samples suffice after removing the known quartic term. For example on a=10+18k,b=3 the answer for a>216 is hR=5h−4a−18. On a=16+18k,b=3 it is 8h+8a−18 in the same range. The cutoff is sufficient and need not be minimal.

**Proof of polynomial behavior.** The h grid points used by TWO-72 can equivalently be enumerated as (x,y)=(au−bv,bu+av) in [0,h)² for integer u,v. The congruence grid has exactly that lattice by the index. Use instead (X,Y)=(ju−iv,iu+jv), running over a fixed index-d lattice. Its membership depends only on the two residues modulo d. As in TWO-89,

    d x=N X+M Y,   d y=N Y−M X,   dh=N²+m².

Inverting shows |X|,|Y|≤N+m, so work inside [−2N,2N)². For the x coordinate test 3x≥kh with k=0,1,2,3. This is

    N δ + 3M Y ≥ k m²,    δ=3X−kN.

Outside |δ|≤9m the sign is fixed by δ since |Y|≤2N and N>24m². Inside, isolate each integral singleton X=(kN+δ)/3 and cut Y at (km²−δN)/(3M). Use the analogous cuts with −M for y. Membership of each singleton in the integers is constant along the progression because N advances by 6md. Add the bounding endpoints and singleton successors.

All raw cut locations are affine in N, with slopes in (1/(3m))ℤ and intercepts of absolute value at most 3m+1. Distinct slopes are separated in position by more than 8m before adding the intercepts, so their order is fixed for N>24m². Equal slopes are ordered by intercept. This statement uses real boundaries with strict or inclusive endpoints as required. One can partition into the open intervals between consecutive distinct cuts and their singleton endpoints. On each residue modulo d the first allowed integer above a cut and the last below it are affine along the progression since every cut advances by an integer multiple of d. Endpoint inclusion likewise stays fixed. An empty open interval gives a zero length sum, since the first and last allowed levels then differ by exactly one step in reverse order.

On each resulting rectangle the scaled trit interpolation weights are linear in x,y,h and hence of total degree at most two in N,X,Y. Their products, including the h² subtraction, sum by power sums to polynomials of degree at most six. This gives polynomial hR by TWO-72. Now the exact peak in hR is e h³/(2m²N²), differing from the displayed quartic expression by O(1). TWO-90 therefore makes the polynomial remainder after subtracting that expression and Ch equal to o(N²). It must be affine, proving the formula.

**Reproduction.** extrapolate.py computes C and the two coefficients on the twelve progressions of TWO-90. It checks three more exact evaluations per progression, at indices start+2, start+100 and 10^60, with the independent floor-moment route of TWO-75. extrapolate.txt gives a,b,j,i,start,C,w,z, where start is the first nonnegative index above the cutoff. The formula describes the full tail even when the tested indices are far apart.

### TWO-93 | The cutoff disappears in every small test

below.py tried to falsify extension of TWO-92 back to index zero. For primitive a≤19 and auxiliary (j,i)=(1,0),(1,1),(2,1),(3,1),(3,2), skip M=0 and points already above the cutoff. Subtract just the leading quartic monomial and extrapolate a quadratic backwards from three consecutive points above the cutoff. In below.txt the columns give j,i,number tested,number of disagreements and up to three exceptions. All 364 comparisons agreed. The control returned no native control_outcome. This led to a different proof that avoids ordering the cuts altogether.

### TWO-94 | Exact decomposition from the first term

The smaller grids in TWO-90 determine **the full answer at any size, without samples**. In particular the polynomial of TWO-92 holds from the first term. For any primitive rotation and any coprime 0≤i≤j, j>0 with M≠0 use the two matrices

    A = [[j,−i],[i,j]],    B = [[a,−b],[j,−i]].

The second row of B has changed sign from TWO-90 for the odd weights below. Put K=729/(64π⁴). Beside G(H) of TWO-90 define J(H) by replacing 1/(z₁²z₂²) with 1/(z₁ z₂³) and taking symmetric sums in the first coordinate. Then

    hR = e(N⁴+3M²N²)/(2M²d³) + C h + w N + z,
    C = G(A) + 2G(B),
    w = 4J(B) + (4M/d)J(A),
    z = −(2M²/d)G(A).

Here e=1 if 3∤MN and zero otherwise. Thus every nonparallel auxiliary direction gives a different decomposition of the same response. In particular taking j=1,i=0 reduces a calculation on a grid of size a²+b² to grids of indices 1 and b.

**Proof.** Retain (x,y),(X,Y) from TWO-90. On XY≠0 and 3∤xy the exact partial fractions are

    h³/(x²y²)
      = hM² [1/(x²X²) + 1/(y²Y²)]
        + 2NM² [1/(x X³) + 1/(y Y³)]
        + d(N²−M²)/(X²Y²)
        + 2dNM [1/(X Y³) − 1/(X³ Y)].

For example the two terms at the x pole follow from My=Nx−hX. At the y pole use Mx=hY−Ny. Substitution of dx=NX+MY and dy=NY−MX and clearing denominators verifies the identity.

Extend each term on the right to every allowed point where its own denominators are nonzero. At X=0, the terms involving y,Y survive. Subtracting those from the original left side using x=MY/d and y=NY/d leaves

    d (N⁴/M²+3N²)/Y⁴.

Here (u,v) is an integer multiple of (i,j), so Y is d times that multiplier. The other axis gives the same correction by rotation. Both axes are excluded if e=0. Otherwise sum over nonzero multipliers prime to three. The factor 2K times their inverse fourth power sum is 1/2, giving exactly the quartic expression.

For the remaining sums quarter turns exchange the first two paired terms and turn 1/(X Y³) into −1/(X³ Y). Since d(N²−M²)=d²h−2dM², collecting terms gives C,w,z above. To see these coefficients are constant on the progression, A is fixed and the exclusion on u,v is unchanged. For B the first coordinate becomes x+tX when (a,b) advances by t(j,i). The allowed image is periodic modulo 3|M| in each coordinate by the adjugate formula, hence the same image whenever t is a multiple of 3|M|.

**Convergence detail.** First truncate on discs in (u,v), preserving quarter turns. For an invertible H these become centered ellipses in the z coordinates. On row z₂=l the first coordinate runs in an interval centered at a fixed multiple of l with symmetric half-width. The allowed first coordinates form a periodic set. For fixed l the shift of center changes the symmetric harmonic sum by a quantity tending to zero. Uniformly the difference is O(1+log(2+|l|)) by summing over at most O(1+|l|) unmatched integers at each end. Symmetric sums themselves are uniformly bounded by grouping opposite signs into full periods with zero mean difference. Multiplication by |l|⁻³ gives summable domination. Thus the disc sums give the stated symmetric convention.

### TWO-95 | Rational odd weights and a direct demonstration

Use the same n,p,q,W and restricted r,t of TWO-90. The extra finite sum is

    J(H) = 27D/(32 n⁴) Σ (2r−n) t(2t−n)(t−n) W(ap−bq) W(bp+aq),

omitting r=0. Indeed the symmetric first-power Fourier sum is −2πi times the periodic sawtooth r/n−1/2, with value zero at the jump by symmetry. This follows by integrating the linear function for its Fourier coefficients and using midpoint convergence. Integrating twice gives the third-power sum (4π³i/3) times B₃(t/n), where B₃(s)=s(s−1/2)(s−1). Apply the same character filter as in TWO-90.

Run `python3 exact_grid.py`. It checks the formula against the independent floor-moment calculation for primitive a≤16 over six auxiliary directions, skipping parallel cases. exact_grid.txt gives j,i and counts totaling 327. The finite grids use additional Python character arithmetic and SAMcalc Gaussian norms. Their size depends on d and |M|, with no h-sized enumeration.

### TWO-96 | Compressing both character grids into eighteen floor sums

A grid of determinant D in TWO-94 admits only 9D of the 9D² candidate frequency pairs. Even those 9D terms can be grouped into **nine weighted floor sums**. Two grids give all three coefficients C,w,z in O(log(2d)+log(2|M|)) Euclidean recursion steps, followed by a bounded number of arithmetic operations per progression member. Integer sizes still grow. This gives an alternative to the three-sample interpolation of TWO-92 and exposes both contributions separately.

Write H with columns U,V and second row (j₀,k₀). Both matrices have primitive second row. Take integers l,r with lj₀+rk₀=1 and set c=−lU₁−rV₁ modulo D in [0,D). The two character restrictions in TWO-90 reduce to the single congruence t≡cR modulo D for frequency pair (R,t). Necessity follows by the same linear combination, sufficiency because U₁+cj₀ and V₁+ck₀ are multiples of the determinant. Thus all pairs occur exactly once as

    R = 3x+ρ,   t = (3cx+t₀) mod n,   t₀=cρ+Dλ,
    n=3D,   0≤x<D,   ρ,λ in {0,1,2}.

For fixed ρ,λ both W factors are constant. Advancing x by one changes p,q by multiples of 3D, even across the wrap. Put y=floor((3cx+t₀)/n). Each numerator product in TWO-90 or TWO-95 is a polynomial of total degree at most four in x,y. In the odd sum remove R=0 explicitly by adding n times t₀(2t₀−n)(t₀−n) before the common weight when ρ=0. In that case t₀=Dλ lies in the required range.

Use the binomial moments of TWO-75 with total degree four. For a polynomial P the multiplier of moment (i,j) is the forward difference Δ₁^i Δ₂^j P(0,0), by the binomial expansion in each variable. The same floor reciprocity preserves total degree, so the Euclidean descent still applies. compact_grid.py implements this extension in Python because weighted bivariate floor sums are absent from the calculator and runner contracts. SAMcalc supplies the Gaussian norm in the final evaluation.

**Workload.** compact_grid.txt records agreement on hR,w,z with the explicit grids of TWO-95 for all 327 cases. Next it compares the compact formula to TWO-75 at progression indices 0,1,10^100 using step 6|M|(j,i). The starting quadruples (a,b,j,i) are (10^50,3^61,7,4) and (10^80,7^60,10^40+1,10^40). Coefficient setup required 502 and 957 distinct degree-four moment calls respectively, counting cache misses with a fresh cache per quadruple. The final hR values have 506 and 581 decimal digits. The output gives index, digit count and first 20 digits, with equality checked on the full integers. This comparison measures call counts and exact agreement. TWO-99 measures wall time and the first crossover on three workloads.

### TWO-97 | A nonprimitive test pair

The original input for the second example was (10^80,5^60). These share a factor of 5^60. compact_initial.txt stops after coefficient setup because the primitive-input assertion in floor_response.fast rejected the comparison. No native control_outcome was returned. The corrected example uses 7^60. The low-level coefficient routines assume the stated primitive input domain.

### TWO-98 | Hybrid recovery with one grid and two samples

The interior grid alone gives z in TWO-94. After removing z and the known peak polynomial, two samples determine C and w uniquely. Indeed the two rows are (h₀,N₀) and (h₁,N₁), with determinant (N₁−N₀)(M²−N₀N₁)/d. Since a>b>0 and j≥i≥0, N>|M|, so distinct forward samples always suffice. This offers a route when the interior grid is small and two measurements already exist. routes.py implements this solve as the two method.

### TWO-99 | When setup pays for itself

For one response the direct floor calculation won on each tested workload. For a sequence, preparing both compact grids paid for itself by the third query in all three examples. The numbers below are cumulative median milliseconds including setup.

| Starting (a,b,j,i) | First grid win over direct | Direct, 16 queries | Both grids, 16 | Interior + two, 16 | Three samples, 16 |
|---|---:|---:|---:|---:|---:|
| (10,3,3,1) | 3 | 10.736 | 1.855 | 2.953 | 1.897 |
| (10²⁰,7¹³,1,0) | 3 | 76.347 | 12.304 | 12.538 | 16.870 |
| (10²⁰,7¹³,10⁸+1,10⁸) | 2 | 117.256 | 17.187 | 18.161 | 22.210 |

routes.py used Python 3.12.3 on Linux with exact integer and Fraction arithmetic and SAMcalc Gaussian norms. Queries were progression indices 1 through 16 in order with step 6|M|(j,i). Setup begins at index zero. The timing workload therefore covers indices 1 through 16, whereas the prefix sum in TWO-100 covers 0 through 15. Direct uses TWO-75, both grids TWO-96, hybrid TWO-98, and three samples use TWO-94 with the quartic monomial removed before quadratic interpolation at 0,1,2. Thus the sample methods may reuse information from the early queries. Setup and result collection are timed with perf_counter_ns. Each of five repetitions starts with empty moment caches per method and retains cache entries within a batch. Method order rotates each repetition. All four lists of exact answers agreed in every repetition. routes.txt gives the medians for setup alone followed by each cumulative query count. The crossover is workload and implementation dependent. In particular, small differences between methods may move with repeat timing.

### TWO-100 | Sum an entire progression with five integers

For (a,b,j,i)=(10,3,3,1) the first sixteen scaled responses hR sum to **2,370,832**. The same calculation can cover 10^100 members. Only three integers are needed for this example, and five always suffice.

Let f(k)=hR at index k with the step of TWO-92. Put Dᵣ=Δʳ f(0). TWO-81 makes these integers. For m=|M| and starting N, TWO-94 gives the last two immediately by differencing the fourth power with stride 6md.

    D₃ = e(2592mN + 23328m²d),    D₄ = e·15552m²d.

The first three use f(0),f(1),f(2). Then for integers k,n≥0

    f(k) = Σ Dᵣ binom(k,r),    Σ_{k=0}^{n−1} f(k) = Σ Dᵣ binom(n,r+1),

where r runs from zero to four. The second formula follows by telescoping Pascal's identity. In the example D=(487,3564,3456,0,0). For (2,1,1,0) both higher differences are needed and the sum at sixteen is 128,677,496. The quantity being aggregated is h times the information ratio, so norms supply a known weight.

block_response.py builds the five integers using compact grids for four cases and compares every value at 0 through 15, the sixteen-term sum and the value at index 10^100 against TWO-75. block_response.txt gives inputs, differences and both prefix sums at lengths 16 and 10^100. The long prefix is obtained by the proved identity.

## When the first bias becomes visible

### TWO-101 | A linear-size solver for rounded bias

Return to the exceptional-law question in TWO-57. The dense stochastic rounding solve of TWO-59 can be replaced by a permutation on h−1 points. Define V(j)=E max(j−hZ,0) and μ=h E[J]/2. Then

    V(j)=0 for j≤0,    V(j)=j−μ for j≥h,
    3V(j)=Σ pᵢ V(3j−hi),
    Pr(R=j)=V(j+1)+V(j−1)−2V(j).

The recursion uses Z distributed as (J+Z′)/3 with an independent copy Z′. The second difference of the positive part is precisely the triangle of stochastic rounding. For 0<j<h only the branch i=floor(3j/h) remains interior. Its destination 3j modulo h permutes the interior because 3∤h. Each cycle gives an affine equation V(j)=A V(j)+B with A a product of factors pᵢ/3, hence A<1. Compose once around, solve by division by 1−A, then work backwards. This takes O(h) rational operations and storage. Bit lengths depend on the cycle products.

### TWO-102 | A prime test for exact first detection at every norm

Let the imaginary digit law have positive integer weights w₀,w₁,w₂ normalized by their sum S. Suppose a prime p other than three divides **exactly two** of the weights. With the independent uniform real stream of TWO-53, the first nonuniform output block has length **1+v₃(AB)** for every primitive rotation. For example the law (1,2,2)/5 works at every size. This extends beyond the finite norm range of TWO-67.

Use rational reduction modulo p, allowing denominators prime to p. Write r for the surviving digit. No interior cycle can use just that digit because iterating j↦3j−hr around a cycle forces j=hr/2. For r=0,2 this is a boundary and for r=1 it is not integral since h is odd. Hence every cycle product A of TWO-101 vanishes modulo p and 1−A is invertible.

For odd p the boundary values reduce to those for deterministic digit r. Thus by the cycle solution Q reduces to the rounding polynomial for the single point hr/2. This is a monomial or a monomial times (1+x)/2. For p=2 and r=1 use 2V, whose upper boundary reduces to 1 and whose lower boundary is zero. This agrees with twice the deterministic middle-digit solution, so 2Q reduces to x^((h−1)/2)(1+x).

For p=2 and r=0 the mean μ has odd denominator, but its residue need not be zero. The surviving equation V(j)≡V(3j) leads to V(j)≡j−μ for all j≥1, by following the orbit up to the upper boundary. Thus Q reduces to (1−μ)+μx, a monomial modulo two. Reflection gives the r=2 case.

In every case the indicated multiple of Q cannot vanish at all primitive roots of order 3^k for k≥1. Otherwise the monic cyclotomic polynomial 1+x^(3^(k−1))+x^(2·3^(k−1)) would divide it and still divide after reduction, impossible for a monomial times a polynomial of degree at most one since its constant coefficient is one. Rational nonuniform digit weights kill no digit frequency by TWO-54. Thus at the first open length the factorization of TWO-57 has a nonzero primitive coefficient. Earlier lengths are uniform by TWO-53.

### TWO-103 | Checking the surviving coefficients

hinges.py uses SAMcalc Gaussian norms and additional Python rational arithmetic for the permutation solve. In hinges.txt each line gives h, integer weights, prime, multiplier of Q, number of cycles, longest cycle and the nonzero reduced coefficients as (index,value). All 56 cases across eight norms up to 1513 reduce to one or two adjacent terms. The 35 cases through h=41 agree coefficient by coefficient with the independent dense rounding solve in rounded.py. At h=5 the surviving term for (1,2,2) modulo two is x, illustrating why the endpoint calculation must retain μ.

### TWO-104 | A denominator obstruction to missing a bias

For positive rational nonuniform imaginary probabilities with independent uniform real digits, let k=1+v₃(AB). Put μ=E R and define the loss

    L = min(0,v₃(μ)) − min_j v₃(Pr(R=j)),

with v₃(0)=∞. **If L<k then first detection is exact at k.** This measures the power of three needed to clear the coefficients beyond what is already needed for the total mass and mean.

Indeed silence at length k implies Q vanishes at every primitive root of order 3^k by TWO-54 and TWO-57. By the cube-root averaging identity of TWO-59 applied to Q and P, it then vanishes at every primitive root of order 3^(k−1), and so on down to order three. Thus Q is divisible by

    H(x)=1+x+…+x^(3^k−1).

Multiply Q by 3 raised to the negative minimum coefficient valuation. The resulting polynomial has coefficients with denominators prime to three. Its quotient by H has the same property by monic division. Since both H(1) and H′(1) are divisible by 3^k, the scaled mass and first moment must both have valuation at least k. This forces L≥k. Nonnegativity of L follows directly by summing the probabilities and their integer multiples.

### TWO-105 | Reversing the cycles proves an all-size theorem

**For every primitive rotation the first possible block detects every rational nonuniform law with at most one of its three positive integer weights divisible by three and none divisible by nine.** Normalize by the sum of the weights. This includes (1,4,1)/6, for which the exact delay was illustrated in TWO-54.

More generally let S be the weight sum, c=1+v₃(S), r=max v₃(wᵢ). Assume r≤c, and that each interior cycle in TWO-101 contains a branch i with v₃(wᵢ)<c. Then L≤r, so r<k suffices. When r<c the cycle condition is automatic. When only one weight reaches c the condition follows from impossibility of a constant-digit cycle, as in TWO-102. Finally k≥2 because 3 divides either ab or a²−b². These facts give the all-size statement.

**Proof.** On the branch i=floor(3j/h), y=3j−hi, solve backwards:

    V(y) = (3S/wᵢ) V(j) − Σ_{t<i} (wₜ/wᵢ)(3j−ht−μ).

Each multiplier has nonnegative valuation and each additive term has valuation at least min(0,v₃(μ))−r. Around a cycle the product has strictly positive valuation, so division by one minus that product loses no powers of three. The same bound now holds at every V and therefore at every second difference. This gives L≤r.

### TWO-106 | Why the cycle condition matters

An initial extension to all weights free of factors of nine overlooked cycles avoiding the unit digit. At h=13, j=1,3,9 has digits 0,0,2. With weights (3,1,3) the reverse multiplier is 7 at every step of this cycle and 1−7³ has valuation two. The actual loss is two, exceeding r=1. Thus the broader loss claim fails. This is a failure of the sufficient bound. TWO-67 still certifies exact detection for that example.

ternary_den.py computes exact losses for nine triples across nine parameter pairs. ternary_den.txt gives weights followed by (h,k,L). The first four laws meet TWO-105 throughout. At (1,9,17), c=4 and r=2, the loss is two throughout, which suffices at k=3 and 4. At (1,9,1) and h=85 it reaches seven. No native control_outcome was returned for this local diagnostic.

### TWO-107 | Keep the mean symbolic and the frequency zeros disappear

The rounding polynomial Q of TWO-57 has **no zero of power-of-three order** under the following condition. Represent the three probabilities by proportional positive real weights w₀,w₁,w₂. Assume the ring ℤ[w₀,w₁,w₂] admits a homomorphism to a field of characteristic three sending all three weights to nonzero elements. No condition on the image of their sum is needed. This includes integer weights all prime to three, and for example (1,t,t²) for any positive transcendental t, by evaluating t at one modulo three. The conclusion concerns Q itself, even for the uniform input.

In TWO-101 replace the upper boundary j−μ by jL−T with two formal parameters. Keep the lower boundary zero. Solve exactly the same linear equations and let the second-difference polynomial be LQ₀+TQ₁. Telescoping at x=1 gives

    Q₀(1)=1,   Q₁(1)=0,   Q₀′(1)=0,   Q₁′(1)=1.

Indeed the total is V(h+1)−V(h)=L and the first moment is hL−V(h)=T. The desired polynomial is Q₀+μQ₁. Solve in the reverse direction of TWO-105. Each coefficient uses only division by weights and by one minus cycle products. All those denominators have nonzero image because the reverse multipliers 3S/wᵢ reduce to zero. Thus Q₀ and Q₁ reduce even if μ cannot.

Suppose Q vanished at distinct roots x,y of power-of-three order. Use rows

    (Q₀(x), Q₁(x)),
    ((Q₀(y)−Q₀(x))/(y−x), (Q₁(y)−Q₁(x))/(y−x)).

The determinant must vanish since (1,μ) is a null vector. The second row is polynomial in x,y by the geometric sum identity. Under reduction both roots go to one since X^(3^k)−1=(X−1)^(3^k) in characteristic three. The matrix becomes the identity by the telescoping formulas. This is impossible. Every nontrivial such root comes with a distinct conjugate for real weights, and Q(1)=1.

For completeness the reduction extends to the roots. Localize the coefficient ring at the kernel of its map to the field, obtaining a local ring with maximal ideal m. Adjoining the roots gives a finite module B because their equations are monic. If mB=B, express each of a finite list of generators as a combination with coefficients in m. The determinant of identity minus that matrix annihilates all generators by the adjugate identity, yet is a unit since it is one modulo m. Thus mB is proper. Taking a maximal ideal above it gives the required field reduction. This argument only needs the kernel, so the final residue field may be larger.

### TWO-108 | Every digit-frequency cancellation is harmless to the first detection time

In the independent-stream setting of TWO-53, **all positive nonuniform digit laws whose P vanishes at any root of power-of-three order have exact first detection at k=1+v₃(AB), at every primitive rotation**. This includes the irrational exception studied at norm five in TWO-58.

If ζ is such a zero, dividing P(ζ) by ζ and taking imaginary parts forces the two side weights equal. The proportional weights are

    (1, −ζ−ζ⁻¹, 1).

The reduction in TWO-107 exists since the root can be adjoined to the integers and reduces to one. All weights then go to one. Thus Q has no such zero anywhere. By TWO-57 the digit factors together kill at most one third of the primitive frequencies at the first open length. At least one survives and the uniform factors are nonzero there, proving detection. The same logic gives detection for every positive nonuniform law satisfying TWO-107, whether or not any digit cancellation occurs.

**A sharper remaining question.** Any still possible exceptional law must have no digit cancellation, must fail the simultaneous reduction condition for every choice of proportional weights, and must make Q divisible by the full geometric sum of length 3^k by the descent in TWO-104. In particular h≥3^k−1 is necessary. This improves the degree-only bounds of TWO-57 for general positive nonuniform real laws.

### TWO-109 | Reduced basis check

formal_hinge.py computes both formal boundary columns directly in characteristic three for each nonzero weight triple in the three-element field. At each interior j the coefficient of V(j) in the reverse equation vanishes. The other side specifies V(3j mod h) immediately. formal_hinge.txt records h, number of triples and the first pair of (mass,first moment) columns. All 48 cases across six norms through 10009 give the identity.

### TWO-110 | The smallest machine that hides a bias for a prescribed length

To keep every joint block of ℓ digit pairs uniform for **every** full-support imaginary law with independent uniform real input, how much rotation memory is necessary? For ℓ≥1 put n=3^ℓ. Among primitive rotations the unique optimum for both norm and number of deterministic synchronous carry states is

    a=(n+1)/2,    b=(n−1)/2,
    h=(n²+1)/2,    states=2n(n+1)−3.

In particular hiding one, two or three pairs costs 21, 177 or 1509 states. Each individual output stream remains uniform indefinitely.

By TWO-53 and TWO-105 the universal condition is exactly n dividing AB. For necessity take (1,4,1)/6 as a witness if the condition fails. Of a,b,a+b,a−b only one is divisible by three by coprimality. Thus one must be at least n and in particular a+b≥n. Since a−b≥1, both 2h=(a+b)²+(a−b)² and the TWO-01 count 2(a+b)(a+b+a−b)−3 are minimized simultaneously at the stated pair. Its consecutive coordinates are primitive and A=n, so it attains the requirement. For any fixed law certified by TWO-102, TWO-105 for all norms or TWO-108 the same optimum holds.

### TWO-111 | The entire low-cost range

With h≤n², neither a nor b nor a−b can reach n, and a+b≤√2 n. Therefore a+b=n. Conversely every odd t in [1,n) prime to three gives an admissible pair with a−b=t, by coprimality with n. This gives exactly n/3 designs, all with v₃(AB)=ℓ. Their ordered cost list is

    h=(n²+t²)/2,    states=2n(n+t)−3.

delay_size.py uses SAMcalc Gaussian parameters to compare the entire enumerated list for n=3,9,27,81,243. delay_size.txt reports n,count,first and last triples (h,states,t). At n=243 there are 81 choices spanning 118581 to 235221 states.

### TWO-112 | Why the flat middle approach runs out of room

TWO-108 suggests looking for a flat interval in the rounded probabilities. If Q is uniform modulo M=3n and h<2M, the indices h−M<j<M each have only one possible representative, hence probability 1/M. However TWO-110 implies n²+1<12n, leaving only n=3,9. The short list in delay_size.txt is exhaustive since h<54 forces a≤7. The only norms are 5,13,17,41,53, all already covered by TWO-67. Thus this particular uniqueness-of-representative approach cannot extend the all-law range. No native control_outcome was returned for the local check.

## How delay lengths generate periodic responses

### TWO-113 | A fixed delay can conceal very different pairing responses

In the entire TWO-111 family put n=3^ℓ and a+b=n. At the smallest memory cost, a−b=1 and TWO-85 gives D_pair=(9h−5)/(2h³), asymptotic to 18/n⁴. At the largest cost b=1, TWO-74 gives D_pair asymptotic to 1/(2n²). The memory costs differ by a factor tending to two, while the ratio of pairing responses grows like n²/36.

family_peak.py scans every design through ℓ=8 by TWO-75. family_peak.txt gives ℓ,n,count, the six largest n²D_pair with their b values, the three smallest R with their a−b values, and the sum of n²D_pair, displaying fewer entries for short lists. The ordering uses exact fractions. At every tested length the smallest memory has the smallest R and the largest memory the largest D_pair. The sum at lengths five through eight alternates approximately 1.067, 0.946, 1.052, 0.967. The following result explains why variation survives at arbitrarily long delays.

### TWO-114 | A family of arithmetic clocks in the total information

Let S(ℓ) sum n²D_pair over the n/3 designs above. This is also n³/3 times their mean pairing response. **S(ℓ) approaches a uniformly almost periodic sequence and has no single limit.** Here almost periodic means a uniform limit of periodic sequences. The individual periods are supplied by the powers of three modulo ordinary integers.

For each positive coprime s,u with 3∤su, let i be the smaller of the nonnegative residues of ±u·3^(−ℓ) modulo s, put j=s−i and d=i²+j². For s=1 use i=0. Skip the term when 3 divides i−j. Then

    P(ℓ) = Σ s²/(2d²u²),       S(ℓ)=P(ℓ)+(2 log n)/(3n)+O(1/n).

**Reindexing the Fourier sum.** By TWO-76 group each primitive direction and its quarter turns into one term. Temporarily allow signed i,j and select the unique rotation with N=bi+aj>0 and −N<m≤N for m=ai−bj. Require 3∤mN. The contribution is n²/(2m²N²). With t=a−b and s=i+j we have

    m=n i−b s,     h s=t m+n N.

Thus s>0, 3∤s, N≥ns/4, and for fixed signed m and s there is at most one b since s is invertible modulo n. The condition 3∤N is exactly 3∤(i−j) because a≡−b modulo three. Also gcd(i,j)=gcd(m,s) since n is a unit modulo s. Hence every summand is bounded by 8/(m²s²). The total with |m|≥n/4 is O(1/n), and the proposed series has the same tail bound since d≥s²/2.

For 0<|m|<n/4, the constraints 0<b<n/2 force 0≤i≤s/2 by i=(bs+m)/n. The midpoint i=j is excluded. For s>1 coprimality forces i>0, and exactly one choice of sign of m with u=|m| gives the indicated smaller residue, except the excluded midpoint. For s=1 choose m negative. Conversely b=(ni−m)/s then lies strictly between zero and n/2, is prime to three, and gives a primitive pair. Indeed any common divisor of a,b divides n. We have

    N=(nd−m(j−i))/s.

In particular N>|m| since d/s≥1/2 and |m|<n/4. This proves the correspondence. Replacing N by nd/s changes each term by at most a constant times 1/(nus³), since |N−nd/s|≤u and N≥ns/4. The absolute sum of these estimates is O(log(n)/n). The following refinement isolates the logarithmic term.

**Cancellation in the first correction.** For fixed s>1 the signed coefficient of 1/(nu) in this expansion is periodic in u modulo 3s, with opposite signs at u and 3s−u. Indeed the smaller residue i and all exclusions stay fixed while the chosen sign reverses. Its magnitude is O(1/s³). The first period contributes O((1+log s)/s³) after summing with 1/u, and subsequent partial sums obey the same bound by summation by parts and period cancellation. Second-order errors are O(1/(n²s⁴)) per term by Taylor expansion on relative shifts of magnitude at most 1/2. For s=1, however, only the negative sign occurs. This produces a logarithmic contribution, computed next.

For s=1 the exact N=n−u, so the correction is 1/(nu)+O(1/n²). Summing over u<n/4 prime to three gives (2 log n)/(3n)+O(1/n), with natural logarithm. Thus ignoring the boundary direction would incorrectly predict an O(1/n) error without this term.

### TWO-115 | Certifying that the oscillation persists

Every finite truncation of P is periodic since it involves finitely many units modulo s. Keeping s,u≤B leaves at most 7/B error by the union bound and Σ 1/j²=π²/6, using 2/(s²u²) as majorant. Thus convergence is uniform. In comb_profile.py the terms are rounded down in units of 10^−14 with one unit added per term to the upper bound, then the tail allowance added. comb_profile.txt gives ℓ,number of terms and lower and upper integers at B=400. In particular

    P(1) > 1.036,       P(2) < 0.996.

Along ℓ=r+L! for r=1 or 2 and L increasing, each fixed modulus eventually sees the same residue as at r because its period divides L!. Uniform convergence gives P(ℓ)→P(r) and TWO-114 gives the same for S(ℓ). This proves the claimed nonconvergence. The finite examples do not require building any factorial-sized rotation. No assertion that parity alone controls the limit is needed.

### TWO-116 | The total response tells odd delays from even ones

For **every ℓ≥3**, the sum S(ℓ) of TWO-114 is above one if ℓ is odd and below one if ℓ is even. The only exception among positive lengths is ℓ=2. Moreover neither parity subsequence converges. Thus the comparison to one recovers the parity of the guaranteed delay after summing the responses of its entire low-cost family.

**First isolate the limiting sequence.** For B≥400 the tail of P beyond s,u≤B is at most 3/B. Here are details making this tighter than TWO-115. Write Z=Σ_{3∤u} u⁻²=4π²/27<1.463. For B a multiple of three the tail for one such variable is at most 2/(3B)+2/B² by grouping triples and integral comparison. For general integer B replace B by the preceding multiple of three in that bound. For B≥400 this gives at most 0.676/B. Hence s>B costs at most 2Z·0.676/B. For u>B, s=1 costs at most 1/(2B), s=2 is excluded by i=j, and the remaining s cost at most 2(Z−1−1/4)/B. The sum is below 3/B.

In parity.py, each fixed s has a short table of contributions indexed by ℓ, rounded down in units 10^−12, summed over u≤B. Stop the table when the inverse power of three returns to ±1 modulo s, since the smaller residue ignores sign. For a chosen period T and residue r, the possible entries of a table of length p have indices congruent to r modulo gcd(T,p). Add their minima and maxima separately over s. This allows independent choices for different s, so it gives rigorous enclosures even without constructing the enormous joint period. Group the resulting bounds by parity. Add B² rounding units and the tail allowance to the upper bounds.

The three runs parity.txt, parity720.txt and parity1200.txt retain the original conservative 7/B allowance. Rows give B,T, then even and odd intervals. Grouping only by parity gave overlapping enclosures (TWO-118, local diagnostic with no native control_outcome). At B=1200 and T=2520 the raw even upper bound is 1.002152488129, and the odd lower bound is 1.003970273450. Replacing 7/B with 3/B subtracts at least 4/B from that upper bound. Thus

    P(even) < 0.99882,       P(odd) > 1.00397.

Also applying 3/B to the B=400 results of TWO-115 gives P(1)<1.044 and P(5)>1.046, while P(2)>0.977 and P(6)<0.944. The factorial subsequences there preserve parity eventually, proving both nonconvergence statements.

### TWO-117 | Transferring the parity test to finite rotations

In the small-u correspondence of TWO-114 put r=m(j−i)/(nd). Then |r|≤2u/(ns)<1/2 and |(1−r)⁻²−1|≤6|r|. Thus the total small-u discrepancy is at most 30(1+log n)/n using Σ s⁻³<1.25. The tails u≥n/4 cost at most 110/(n−4) for S by the two signs and the bound 8/(u²s²), and 14/(n−4) for P by its one-sign bound. The combined error is below 0.00014 from n=3^14 onward and decreases thereafter.

For ℓ=9 through 13 early_parity.py sums the exact small-u terms at s,u≤600, rounding each down in units 10^−12. The output gives ℓ and lower and upper integers. For the omitted portion with u<n/4 and u>600, the bound 8/(s²u²) costs at most 8Z·0.676/600. For s>600, N≥ns/2−n/4 gives the sharper majorant 2.01/(s²u²), costing at most 2.01Z·0.676/600. Together these are less than 12/600. Add the 110/(n−4) large-u allowance and the rounding units. All five intervals in early_parity.txt lie strictly on the predicted sides. Through ℓ=8 the direct exact sums of TWO-113 are separated from one by more than 0.01 even after six-place rounding. This completes the proof.

Reproduce the larger clock tables with `python3 -c 'from parity import bound; bound(720)'` and the same command with 1200. The default `python3 parity.py` uses 240. Run `python3 early_parity.py` for the intermediate ranges.

### TWO-119 | One rotation reads the parity

The total in TWO-116 uses n/3 designs. For a single design use **b nearest to 2n/5**, a=n−b. At every ℓ≥3,

    n²D_pair > 1/20   exactly when ℓ is odd.

In fact m=2a−3b=2n−5b cycles through 1,−2,−1,2 starting at ℓ=1. Thus b is prime to three, and the (i,j)=(2,3) line of TWO-94 has N=3a+2b between 2n and 3n, also prime to three. At odd lengths the line alone contributes n²/(2N²)>1/18. At even lengths its contribution is at most 1/32.

To bound the rest at even lengths, the two classes m=−2,2 are represented by ℓ=2,4. Advancing by four lengths changes b by 32n, a multiple of 3|m|, and changes (a,b) along (3,2) by a multiple of 3|m| in parameter units (the parameter change is 16n). Thus TWO-94 gives the same C,w,z in each class. fifth.py gives C=8475/1352<7, |w|=17071/4394<4 and z<0. Subtracting the exact line contribution from hR leaves at most Ch+wN+z, since expanding the exact peak adds two positive terms beyond its quartic and quadratic terms. Hence the remaining contribution to n²D_pair is at most 4(7+4N/h)/n². For even ℓ≥4 we have n≥81, N/h≤6/n and the total is below 1/20.

fifth.txt records ℓ,n,a,b,m,N,C,w,z,hR and the scaled response at lengths 1 through 13. These are exact rational calculations with only the final column rounded. Length two again falls on the high side.

### TWO-120 | Choosing any period in advance

Parity comes from the residues of powers of three modulo five. More generally fix any integer r≥2 and set

    s=3^r+1,    d=(s−1)²+1.

For n=3^ℓ≥20s⁵ choose b nearest to n/s among integers prime to three, then a=n−b. Compute the single scaled response T=2d h D_pair. Its nearest value in the following list identifies t=ℓ mod r:

    t=0:  1
    1≤t<r:  1/(s−3^t)².

This is a construction of a periodic response in a family of rotations selected by a common rounding rule. The readout uses the rescaled limiting information coefficient. Estimating it from finite noisy observations is a separate statistical question.

**Arithmetic.** Since 3^r≡−1 modulo s, n is congruent to ±3^t. When t=0, the nearest integer to n/s is prime to three. For t>0 the nearest integer is divisible by three because both n and 3^t are. The next nearest integer is a unit modulo three. Thus with (i,j)=(1,s−1), we have |m|=|n−sb| equal to 1 or s−3^t respectively. Both m and N=(s−1)a+b are prime to three. Also 0<b<n/2, so the design is primitive. Its exact line contribution to T is

    d h/(m²N²)=1/m²+1/N².

**Error bound.** For either determinant D in TWO-94, dropping the restriction on the inverse-square sum gives G≤81D²/64. The finite formula of TWO-95 has 9D character pairs, absolute weights at most four, and a numerator product bounded by (3D)⁴. Thus |J|≤16D². Consequently C≤4s⁴, |w|≤128s³ and z≤0. We have N/h≤√(d/h)≤1 and h≥n²/2. As in TWO-119 the off-line contribution to T is at most

    (2d/h)(C+|w|N/h) ≤ 4s²(4s⁴+128s³)/n².

Since s≥10 and N≥n, the total deviation from 1/m² is positive and at most 69s⁶/n², less than 1/(2s³) under the indicated cutoff. Distinct reciprocal squares with positive integer denominators at most s differ by at least 2/s³ by the mean value theorem. This proves the readout with an explicit tolerance. An additional absolute error up to 1/(2s³) in T still permits unique nearest-value decoding.

period_read.py checks two consecutive periods starting at the first allowed length for r=2 through 10, comparing exact floor responses with the proposed readout. period_read.txt gives r,first length,number checked and largest deviation multiplied by s³ in floating display. The cutoff is sufficient. For example r=2 starts at 14 under this construction, while the different design of TWO-119 already works from length three.

### TWO-121 | Cancel the leading finite-block error

The single-period readout of TWO-120 used a limiting coefficient. A finite block gives a close estimate much sooner than a direct continuity estimate suggests. With k output pairs, M=3^k and the marginal and pairing information increments α_k,β_k of TWO-72, set

    E_k = β_k − 2α_k + 2/h².

For every k≥1 and primitive rotation,

    |E_k − D_pair| ≤ 900/M².

Moreover, for M>3(1+√2)h,

    β_k = D_pair − 9 E|S−S′|/(h²M) + C_k/M²,

where S is the sum of uniform integers of TWO-64 and C_k repeats whenever the powers of three agree modulo h **up to sign**. The leading coefficient is determined entirely by the marginal calculation. The remainder need not be constant.

**Proof.** Put ω=exp(2πi/3), W(x)=Σ w_j(x)ω^j with the triangular weights of TWO-72. Thus G(x,y)=Re W(x) conjugate(W(y)). The corrected expression uses

    F(x,y)=Re[(W(x)−1) conjugate(W(y)−1)].

Indeed the two subtractions average to 2α_k for the finite shifts and 2/h² on the limiting grid. The constant term cancels. Take the independent offsets v,v′ of TWO-72 and write z=v−v′. The finite shift coordinates are exactly the limiting grid point (x,y) plus (Re z,Im z)/M modulo one, using the grid permutation by −M⁻¹ modulo h. Each perturbation is at most δ=(1+√2)/M by the rotated-square support. Conditional on the grid point the perturbations have mean zero. To see this, the fractional classes of v and v′ are independent uniform. Given their difference, each class separately remains uniform and its conditional offset mean is unchanged by the other draw.

The product of the two changes of W contributes at most 27δ² because the piecewise linear slopes have magnitude 3√3. For a single change multiplied by the unchanged other factor, the term averages to zero whenever no knot is crossed, by conditional centering. At the grid origin both unchanged factors vanish. Each axis is a permutation of the h levels and a nonzero class within δ of a knot requires its triple to lie within 3δ of an integer. Multiplication by three permutes those levels. Thus at most a fraction 6δ of all classes can contribute per axis. On them bound a single change by 3√3 δ, the other factor by 2. Adding both axes gives at most (27+72√3)δ² < 900/M².

For δ<1/(3h), no nonzero grid point can cross a knot. Only the product of changes remains, exactly a product of slopes and displacements, with one-sided slopes at the origin. After multiplying by M² the displacement factors are independent of k and the grid assignment depends only on M modulo h. Negating the assigned points replaces each nonzero-point slope by its negative conjugate, preserving the real product. The origin is unchanged. Finally TWO-64 gives the displayed marginal term, since M>3(A+B−1) here.

### TWO-122 | Exact extrapolation with two finite lengths

If 3^e≡±1 modulo h and M exceeds the threshold in TWO-121, two measurements suffice:

    D_pair = (9^e E_{k+e} − E_k)/(9^e−1).

This is an identity for exact information increments. It follows by cancellation of C_k. In cusp.py, exact averaging over independent stationary offsets checks two full periods for each of four rotations. cusp.txt records a,b,h,order of three,starting k, M(α_k−1/h²) and the list of C_k for one period. At h=5 the list is constant 333/800. At h=13 it has three distinct entries, ruling out a universal constant correction. At h=17 and 29 the printed lists repeat after half the order. The script also checks the uniform bound at every earlier positive length.

### TWO-123 | A finite-block readout of any chosen period

Under TWO-120, replace T by 2d h E_k. The readout remains exact for

    3^k ≥ 60 √(d h s³).

Indeed the added error is at most 1800dh/9^k ≤ 1/(2s³), within the proved tolerance. Since h≤n², d≤s² and n=3^ℓ, taking k=ℓ+ceil(log₃(60s^(5/2))) suffices. For each fixed chosen period only a constant number of extra digit pairs beyond the guaranteed delay is needed. The increments can be obtained by subtracting exact Fisher information at lengths k and k−1 with unit input variance in each direction. This is a bound on block length for exact population statistics. It does not specify the number of independent blocks needed to estimate those statistics experimentally.

### TWO-124 | Estimate the correction from coincidences

Suppose an experiment supplies independent stationary trials with uniform iid input pairs. Keep the output word Y of k pairs and just the **last input pair** (x,y) of each trial. At the null the output by itself is uniform for every rotation. The paired records make the information response observable even when the initial carry is hidden.

Set M=3^k, c(t)=cos(2πt/3). For two independent trials let Δ denote their difference. Use the kernel

    K=M² 1{same Y} W,    W=c(Δ(x−y))−2c(Δx).

Then E K=β_k−2α_k=:D₀. Indeed given Y let λ,ν be the conditional means of exp(2πi(x−y)/3) and exp(2πix/3). The output-match probability is 1/M². Given a match the common Y is uniform and the input pairs are conditionally independent. Thus the two cosine means are averages of |λ|² and |ν|², exactly the level energies of TWO-72 (averaging the two real quadratures). No knowledge of the stationary carry probabilities is needed to compute K.

For B≥2 trials average K over every unordered pair to get D̂. An explicit bound is

    Var D̂ ≤ (8β_k+32α_k)/B + 5M²/[B(B−1)].

To verify this, c²=(1+c)/2 and the cosine product rule give E[W² | match]=5/2−3β_k/2. The cross terms use the other marginal and the other diagonal with energies α_k and β_k by quarter-turn symmetry. Thus E K²≤5M²/2. For pairs sharing one trial the covariance is the variance of the conditional expectation given that trial. Its second moment is bounded by E(|λ|+2|ν|)²≤2β_k+8α_k. Disjoint pairs are independent. Counting identical and overlapping pairs gives the bound. The overlap term matters because the number of independent observations is B.

There is no need to build a quadratic list of comparisons. For each output word keep its count N and the two three-bin histograms U,V of x−y and x modulo three. A new record contributes 3U[x−y]−6V[x]+N to twice the unscaled pair sum before updating. This uses seven counters per occupied output and one dictionary lookup per record.

### TWO-125 | A sufficient trial count for the finite response

For the design of TWO-120 assume h and the scale d are supplied for calibration. Choose M≥90√(dhs³). Use the estimator 2dh(D̂+2/h²) for the response, with nearest-level readout. It succeeds with probability at least 3/4 if

    B ≥ 25600 d²s⁶ h + 100 d s³ h M.

Indeed the limiting offset from the target is below 1/(2s³) by TWO-120. TWO-121 contributes at most 1800dh/M²≤1/(4s³). Also α_k≤1/h² by TWO-64 and β_k≤D_pair+900/M²≤1/h by TWO-120 and d≥82. The bound of TWO-124 is therefore at most 40/(hB)+10M²/B². Chebyshev's inequality gives probability at most 64d²s⁶h² times this variance for an additional scaled error above 1/(4s³). The displayed B makes that less than 1/4. For fixed r, choosing the smallest qualifying ternary power gives O(h^(3/2)) independent trials. This is a sufficient count. Optimality is open.

The statistical task here is measuring the response using paired records. Calibration can itself disclose design information: for these families n²/2<h<n² already determines the power n from h. A party seeking ℓ alone could use that fact. These trial counts address empirical verification of the predicted information levels.

### TWO-126 | Reproducible paired-record experiment

collisions.py enumerates each output conditional histogram with exact stationary weights, then simulates 100 independent batches of 5000 records per case using Python Random with seed 115 reset per case. SAMcalc constructs the output digit table. The simulation draws integer-weighted initial states and uniform input words independently per trial. It uses a dense output array for these small cases. collisions.txt gives a,b,k,B,batches,α_k,β_k,D₀,empirical mean,empirical mean square error and proved variance upper bound. For U345 at k=2 the target is 73/900, the empirical mean 0.08099987, and the mean square error about 0.00006235 against the bound 0.00023532. This tests the estimator on small machines. The large-period sample guarantee follows from the inequality above.

## What survives when the output names disappear

### TWO-127 | The price of hiding output names

Here is a statistical question with a genuine unknown even when the rotation is given. Did the logger preserve the association of each last input pair X with its output word Y, or did it supply independent records from the same two uniform marginals? More generally, preserve the association with probability τ in [0,1] independently per record and otherwise replace X by an independent uniform pair. Estimate τ² to fixed absolute accuracy 1/4 with success probability at least 3/4.

Use the period family of TWO-120, fixed r and M as in TWO-125, with B independent stationary trials. Suppose the ideal response law is supplied and computations are unrestricted.

* With calibrated Y names the necessary and sufficient sample order is **Θ(h)**.
* With a fixed unknown permutation of Y names and a guarantee for every such permutation, the order is **Θ(h M)**. Equality of output words suffices.

The same orders hold for distinguishing τ=1 from τ=0. In particular the loss factor is the square root of the number of output words. These are bounds for the matching experiment, distinct from estimating the period from a known norm.

**Energy.** Put K=M² and let f_y(x)=9 Pr(X=x | Y=y, fully matched)−1. Its row and column means are zero. With the inner product averaging over the nine input values, write

    V = (1/K) Σ_y ||f_y||² = 4(α_k+β_k).

Indeed for any centered input function the mean square of its conditional mean is the one-level quadratic form in TWO-72. Taking its trace gives four marginal and four interaction modes. Thus the covariance operator of the f_y has eigenvalues α_k and β_k each four times. Here V=Θ(1/h): the upper bound follows from TWO-125. The line contribution to D_pair is ≥1/(2dhs²) since |m|≤s. By TWO-121, β_k≥D_pair−900/M²−2/h², which is at least a positive constant depending on r times 1/h for sufficiently large h.

**Upper bounds.** In the calibrated case the record density relative to independence is 1+τ f_y(x). Thus the sample average of f_y(x) divided by V estimates τ with variance at most 9/(BV), since the density is at most nine. Clipping to [0,1] and squaring gives the required order by Chebyshev. In the permutation case use all pairs with kernel

    L=K 1{Y=Y′} (9·1{X=X′}−1).

Its expectation is τ²V. Its second moment is K(8+7τ²V) by squaring the two possible match values. Its conditional expectation given one trial is τ times the corresponding true f value, so the overlap covariance is at most 9V. As in TWO-124 the variance of its all-pair average is at most 36V/B+2K(8+7V)/(B(B−1)). Divide the average by V. Taking B a sufficiently large multiple of √K/V gives the desired accuracy. The kernel uses no names beyond equality.

### TWO-128 | Why the extra factor is unavoidable

For calibrated names the chi-square divergence of B fully matched records from independence is (1+V)^B−1, small when BV is small. For unknown names take a uniform random permutation once for the entire experiment. The mixture chi-square divergence plus one is

    E_π (1+Z_π)^B,    Z_π=(1/K) Σ_y ⟨f_y,f_{π(y)}⟩.

This follows by multiplying the likelihoods for two independent random permutations and passing to their relative permutation π. The overlap has mean zero. To control its tails we need a uniform row bound, since small average information alone could conceal a few large rows.

**Geometry of one row.** For every y, ||f_y||≤C/√h for an absolute constant when M≥√h. By TWO-72 the inverse input for that word is a fixed translation plus an offset v reduced modulo M. The posterior initial state law equals the prior since each fixed-state transformation permutes uniform words. Dividing by M puts these points within (1+√2)/(2M) per coordinate of a translate of the h-point grid, with each class carrying mass 1/h. The final input trits select one of nine equal square cells, up to a fixed translation for the balanced convention. Couple each grid point to a uniform sample in its centered fundamental square generated by (a,b)/h and (−b,a)/h. These squares tile the torus and have circumradius 1/√(2h). Thus the coupled uniform point and actual point differ by at most 2/√h per coordinate. They agree on the trit cell except within that distance of one of six boundary lines. The exceptional area is at most 24/√h, giving C=216.

**Permutation exposure.** Exchanging two images of π changes Z by at most 4C²/(hK). Reveal the images successively. Two possible next choices have completions coupled by just such a swap. Each conditional martingale increment therefore has range length at most this amount. The elementary bounded-variable exponential inequality (for a centered variable of range length L, the log moment generating function is at most t²L²/8 by integrating the tilted variance bound L²/4 twice) yields

    E exp(BZ) ≤ exp(2 C⁴ B²/(h² K)).

This bounds the mixture second moment since 1+Z≤exp Z. For B a sufficiently small multiple of h√K the divergence is too small for the requested test: total variation is at most half its square root by Cauchy–Schwarz, whereas error at most 1/4 on each hypothesis requires variation at least 1/2. A guarantee for every permutation includes the mixture. This proves the lower bound.

### TWO-129 | What exactly survives two records?

For B=2 the mixture divergence is exactly

    E Z² = 4(α_k²+β_k²)/(K−1).

For one row the random image has the empirical covariance operator of TWO-127. Two different rows have cross moment minus this operator divided by K−1 by sampling without replacement and zero mean. Expanding the square gives the trace of the squared covariance divided by K−1. The eigenvalues give the formula. This makes the first surviving signal quadratic in the level energies.

names.py enumerates all conditional histograms for four small cases and all 362880 relative permutations at U345, k=1. The latter give 18 distinct overlaps. names.txt gives a,b,k,V,max absolute f on table rows, then B, calibrated and mixture chi-square divergences for the permutation case. At B=2 these are 0.12890625 and 1/8192. At B=40 they are about 10.302 and 0.1023. The averages use exact rationals before display. A new independent relabeling every trial would erase all association, since each displayed label would then be independent uniform.

### TWO-130 | The exact transition when names are hidden

At the sample scale of TWO-127, **one weighted coincidence sum reaches the best possible limiting testing error**. Let K=M² and retain the calibrated ideal law but allow one arbitrary fixed permutation of the output words. Write α=α_k and β=β_k. For last input pairs x,x′ with coordinate differences u,v define c(t)=cos(2πt/3) and

    L(x,x′) = 2α[c(u)+c(v)] + 2β[c(u−v)+c(u+v)],
    W = 4(α²+β²),
    S = Σ_{i<j} 1{Y_i=Y_j} L(X_i,X_j),
    λ_B² = binom(B,2) W/K.

Use the growing families of TWO-127 with h→∞ and λ_B→λ strictly positive and finite. For every fixed matching fraction τ, S tends in law to a normal variable with mean τ²λ² and variance λ². Under independence the variance λ_B² is exact at every size, as is the mean τ²λ_B² under the alternative. For testing independence against a fixed τ>0, threshold S at τ²λ_B²/2. The limiting error on each side is Φ(−τ²λ/2), with Φ the standard normal distribution function. No test can improve that limiting worst-case error over permutations and hypotheses. Thus the weights for the two kinds of changes in TWO-72 enter the optimal statistical decision directly.

**Kernel.** With f_y as in TWO-127, L(x,x′) is the average of f_y(x)f_y(x′) over y. This follows by writing the covariance operator in its four orthogonal trit subspaces, each with projection kernel 2c of the corresponding difference. For independent uniform x,x′ the squared kernel averages to W. The kernel has zero row means. For a matched output label, the two conditional input densities are 1+τ f_y and averaging their product over y gives 1+τ² L. This proves the mean formula. At independence two different pairs have zero covariance even if they share a record, giving the variance formula.

**Normal limit by moments.** Here W is of order h^−2, |L|=O(1/h), and B is of order h√K. Expand a fixed moment into products of pair terms. Regard distinct trials as vertices and the selected pairs as edges with multiplicity. A connected component with v vertices and p edges requires a common output, of probability K^(1−v). There are O(B^v) choices of trials. Every degree-one vertex saves an additional factor O(h^−1/2) in the expectation: the uniform part cancels by the zero row means, and its other density term is uniformly that small by TWO-128. If both ends of a single edge are leaves both cancellations hold by expanding the product. With b leaves the total bound per component is therefore

    O(h^(v−p−b/2) K^(1−v/2)).

The exponent of h is nonpositive since a tree has at least two leaves. Thus all components of more than two vertices vanish as K grows, as do edges repeated more than twice. One edge gives the mean, and a doubled edge gives λ_B² times 1+o(1) because the row densities approach one uniformly. Different components use independent trials. For each partition of the moment positions into singletons and pairs, requiring distinct endpoints across components changes the number of assignments by a factor tending to one. The surviving sum is exactly the normal moment formula in the limit. Normal moments determine the distribution.

### TWO-131 | Why no further information improves the test

Let P₀ denote independence and R the likelihood ratio of the uniformly relabeled alternative at fixed τ. By the same calculation as TWO-128,

    E₀ R² = E_π (1+τ² Z_π)^B → exp(τ⁴ λ²).

Here are details of the limit. Set H_ij=⟨f_i,f_j⟩/√W. This K by K matrix has bounded entries by TWO-128, zero row and column sums, and mean square one. The permutation sum K^−1/2 Σ_i H_{i,π(i)} tends to a standard normal.

To verify the last statement, expand moment p by grouping positions with identical row indices into q blocks of multiplicities m₁,…,m_q. The sum over distinct row labels and distinct column labels of the product of H entries to these powers has factor K^−p/2 divided by the falling factorial (K)_q. Expand the two distinctness constraints separately by inclusion-exclusion over equalities. If b multiplicities are one, each of those b positions must have its row index identified with another block's row and likewise for columns, or summation gives zero. Thus at most q−ceil(b/2) row labels and as many column labels remain free. This gives O(K^(q−p/2−2ceil(b/2))), vanishing for b>0 since p≥2q−b. Without singletons only pairs can survive. For all pairs the unrestricted term gives one in the limit by the mean square normalization and every identification loses a power of K. Counting pair partitions gives the normal moments.

It follows that B Z_π tends to a centered normal of variance 2λ². The exponential bound of TWO-128 also holds for any fixed multiple of B, giving uniform integrability of the exponential. Since B Z_π² tends to zero in probability, the displayed second-moment limit follows.

Finally let g(s)=exp(τ²s−τ⁴λ²/2), the likelihood ratio for the two limiting normals of TWO-130. For a bounded continuous truncation g_T=min(g,T), expand E₀(R−g_T(S))². The three terms converge by the second-moment result and the two normal limits, using E₀[R g_T(S)]=E_alt g_T(S). The limiting square is exactly the squared distance between g and g_T under the null normal, which goes to zero as T grows. Consequently the mixture total variation tends to that of the normal experiment. Its equal-prior Bayes error is a lower bound on worst-case error for unknown names. The collision threshold attains it for every permutation by invariance. This proves optimality without assuming independence of overlapping collisions.

### TWO-132 | How close are small machines to the limit?

optimal.py forms the full conditional covariance from the SAMcalc output table and checks its four-mode formula entry by entry. It selects B giving λ_B near one and simulates 2000 independent batches per hypothesis for each of four examples using Python Random seed 115 reset per example. Since S depends only on equality of output labels the permutation can be fixed to identity. optimal.txt headers give a,b,k,α,β,B,λ_B and the normal reference error. Following rows give τ,batches,empirical mean and population standard deviation of S and fraction misclassified.

At U345 with k=1 and B=136, the two observed errors were 0.292 and 0.362 compared with a common normal reference of 0.309. At (3,2), k=2, B=1062 they were 0.3085 and 0.344. The finite distributions retain asymmetry. The limit statement concerns growing h and K.

### TWO-133 | What if only exact input matches count?

Under TWO-130, the simpler equality kernel 9·1{X=X′}−1 of TWO-127 uses weight one on all eight centered modes. Its correlation under independent uniform input pairs with the optimum kernel is

    (α+β)/√(2(α²+β²)) → 1/√2,

since α≤1/h² and β has order 1/h. Multiplying the equality kernel by 1/h gives the same size bound and zero row sums as in the moment proof. Its mean shift in standard deviation units is therefore τ²λ times the displayed limiting correlation: the matched output pair has density 1+τ²L, so the normalized mean involves precisely that inner product. Thus the threshold on unweighted input matches needs a factor √2 more trials for the same limiting error. Conversely the uncalibrated shape c(u−v)+c(u+v) has correlation tending to one. The weights may be omitted from this diagonal-only statistic when choosing a fixed null size by standardization. Its null variance follows directly from the uniform kernel. For the equal-error threshold one still needs the alternative shift.

## How normalization changes the accuracy of recovery

### TWO-134 | What the reported totals buy

Return to TWO-20. The answer depends on a seemingly minor choice in data collection. For three normalized views, the best uniform error factor for a probability-valued estimate is two. **When the reported totals are unrestricted the sharp uniform factor is 9/4.** The true state probabilities still sum to one. Even nonnegative observations can force this increase. As in TWO-21 the absolute bin error budget ε is known, the three views are x,y,x+y on the possible bins, and at least one joint law is compatible.

**Upper bound.** Use the same local extrema l_i,u_i of TWO-21 but take intervals

    [max(0,u_i−9ε/4), l_i+9ε/4].

They overlap coordinatewise since u_i−l_i≤4ε. We may assume ε>0. Repeat the two certificate programs of TWO-21 with the coefficient of the signed residual set to zero. This removes every use of the reported totals. The right program now bounds Σ d^i_i on each actual subset of size k. The left bounds Σ_{i∈I} d^i_i−Σ_{j outside I} t_j for k selected sites with u_i>9ε/4, padding to six cells. The stored excesses subtract 2k. For the rectangle and lower-left cross all maxima are zero. For the upper-left cross the right maxima are zero except at k=6 where the excess is one. The left maxima at k=2,3,4,5,6 are 0,0,1,1,1. Thus every excess is at most k/4. For a single selected site its increase is at most two plus the sum of the outside masses in ε units, by using just one bin through the site and nonnegativity of the feasible law. The empty selection costs nothing. These bounds give summed lower endpoints at most one and summed upper endpoints at least one. Fill the intervals to total one as before. raw_bounds.py and raw_bounds.txt retain the rational dual checks and summary in the format of TWO-21. Signed readings are allowed in this upper bound.

### TWO-135 | Four active states force the extra quarter

Use m different fractional groups each containing the cross with upper-left corner, with order west, south, center, north, east, corner. Put one ε of true mass on each of west, center, north and corner in every group. Reserve another ε on one site in each of four other fractional groups. Take ε=1/(4m+4). Report each occupied cross group's bin totals plus ε on every possible bin. In the reserve groups report zero. Other groups are zero. This is compatible with the specified baseline.

There are also compatible alternatives. Within **one** cross at a time, add two ε at any one of west, center or north and remove two reserve units. To favor the corner add the following vector in ε units and remove four reserve units:

    (−1,2,−1,−1,2,3).

No state goes negative and every bin change inside the cross lies in [0,2] in these units. Since bins separate groups, all alternatives are compatible with the same observations. The sum of the four individual maxima per cross is at least (4+9)ε. A probability estimate achieving error ≤cε on every compatible input must consequently have total at least m(13−4c)ε. Thus c≥(9m−4)/(4m). This tends to 9/4.

**Realizing the groups.** Take a=144k, b=60k+1 for positive integers k. They have opposite parity and are coprime since any common prime would divide 144 or k, while b is prime to both. The rotation coefficients u=A/h, v=B/h tend to 119/169 and 120/169. At these limits every site of the indicated cross translated by (4/25,−4/25) satisfies the strict octagon inequalities

    max(|x|,|y|,|ux−vy|,|vx+uy|) < (1+u+v)/2.

For instance the largest absolute rotated component at the corner is 239·21/(169·25), below 204/169. The axial maxima are 29/25 and direct substitution on the five remaining sites gives smaller rotated components. Hence a fixed open patch of centers works for all sufficiently large k. The carry lattice mesh 1/√h tends to zero, giving arbitrarily many centers in that patch. Choose it inside (0,1/4) × (−1/4,0), ensuring different fractional classes. Four additional classes may be taken near the origin outside this patch.

raw_witness.py checks the four changes on all bins and counts qualifying centers for k=1,2,5 using SAMcalc Gaussian integers. raw_witness.txt gives 181,719,4482 crosses. Its last column uses the slightly weaker lower bound 9m/(4m+4) obtained by summing an error allowance over the four reserve sites as well. At 4482 groups even that value exceeds 2.24949. The initial local control TWO-23 thus turns into a global obstruction when the reported totals are free.

### TWO-136 | One reported total suffices

The distinction between TWO-21 and TWO-134 admits a stronger practical rule. **If even one of the three histograms is nonnegative and sums to one, the sharp factor is two.** The other two views may have arbitrary totals and signed bin errors. More generally, let one nonnegative view have total at most one and some view have total at least one. Those two roles may be played by different views. Use the same known bin error ε and compatibility hypothesis as before.

Here is a stronger accounting inequality for the local intervals in TWO-21. For a chosen view F let C_F be one third of the sum of residuals r=(y−Ap)/ε in just that view in the current group. Then

    Σ_i max(0,u_i−2ε) ≤ Σ_i p_i + ε C_F        if view F is nonnegative,
    Σ_i p_i + ε C_F ≤ Σ_i(l_i+2ε)             for any view F.

Use the small-total view in the first inequality and the large-total view in the second. The summed correction in the first is nonpositive and in the second nonnegative, so the same filling algorithm applies. TWO-14 still witnesses sharpness.

**Proof.** With ε positive, the right side follows from the same rational programs as TWO-21 with coefficient 1/3 on just F and zero elsewhere. For the left side let I select the sites whose coordinate maxima exceed 2ε, padding as in TWO-21. For |I|≥4 the same replacement of the coefficients works directly. For two or three selected sites use a different bound: for any F bin disjoint from I, its residual is at least minus the sum of t_j=p_j/ε over sites of that bin by nonnegativity. Thus in the left maximization omit that bin's residual term and change the penalty on each of those t_j from −1 to −2/3. An upper bound for this relaxed objective suffices. The two calculations together have nonpositive excess in every required case. Empty I is immediate since C_F≥−Σp_i/(3ε). For singleton I, the change of its selected cell is at most 1+r_hit plus the outside t_j in its F bin. Subtract C_F and all outside t_j, using the same nonnegative-bin inequality on other F bins, to get at most 1+2/3.

**Checking the cases.** partial.py and hit.py both use exact dual verification from certificate.py. Each header gives six times the coefficients for x,y,x+y. The first two headers suffice, since exchanging x and y takes the templates to equivalent ones under axis exchange and simultaneous sign reversal. Each template in TWO-18 order has six rows giving size, maximum right excess and maximum left excess. Use partial.txt for all right rows and left sizes four through six, hit.txt for left sizes two and three. In both calculations the signed constants and maxima are evaluated on the same linear constraints as in TWO-21.

### TWO-137 | Why the two certificates are both useful

Without exploiting nonnegative unselected bins, the single-view calculation overestimates the left excess by up to 2/3 at size two on the sum view. Conversely using only the relaxed nonnegative bound loses the sharp result for the upper-left cross with x chosen at sizes four and five, where it gives excess 1/3. Both failures are local upper-bound diagnostics, with no native control_outcome returned. The final two header groups of partial.txt also test a coefficient split over x and y, which suffices for sizes at least two, and a split over x and x+y, whose relaxed-free computation has excess 1/6 at size two. TWO-136 removes the need for two normalized totals.

### TWO-138 | When all three reported totals are low

For a fixed primitive rotation write N for its state count and m for the number of full six-site upper-left crosses, including their simultaneous reversals (lower-right). Assume nonnegative readings with each reported total at most one and compatibility with a true probability law within known bin error ε. The best probability-valued recovery factor in maximum norm is at most

    2 + max(0,m−4)/N.

It equals this expression whenever m>0. Thus the sharp factor depends even on how many times the troublesome local shape occurs. The four-unit deduction comes from enforcing the **true** total mass.

**Upper bound.** The lower endpoints already sum to at most one by TWO-136. For the upper endpoints use the minima l_i over globally compatible probabilities, instead of the larger local feasible set of TWO-21. This can only narrow the intervals. Assume ε>0. In each fractional group choose nonnegative weights p maximizing local total within the bin constraints. Joining these separate maximizers gives mass 1+Tε with T≥0. For each site i let z^i be a globally feasible law attaining l_i. Within its group put d^i=(p−z^i)/ε. Then

    0≤Σ_j d^i_j≤T,     b−2≤A d^i≤b,      b=1+(Ap−y)/ε ∈ [0,2].

The first inequality holds because each group contributes a nonnegative deficit to the global sum T. As in TWO-134 the summed diagonal changes in a group of k sites are at most 2k except for the m full crosses. For one such cross the excess over 12 is at most min(1,T/4). Indeed deficit_dual.py adds a shared nonnegative variable T for the total bounds, then maximizes the excess minus a weight times T. The exact dual checks in deficit_dual.txt give upper bounds 0 at weight 1/4 and 1 at weight zero. The earlier fixed-T exploration deficit.py at half-unit steps is in deficit.txt. Its printed integer index is twice T.

Consequently 1−Σ l_i is at most ε times

    2N + m min(1,T/4) − T ≤ 2N + max(0,m−4).

The interval filling argument finishes the upper bound.

**Sharpness.** A full cross in TWO-135 order admits Δ=(1,−1,0,2,−1,−1), of zero total with each bin change of magnitude at most one. The ±ε construction of TWO-14 gives factor at least two. For m>4 take ε=1/(3N−4) and a reference mass of 3ε on every site, with total 1+4ε. Report each bin of the reference minus ε. These are nonnegative and each view contains at least four bins because the m crosses have disjoint bins.

To minimize the weight of any ordinary site, remove 2ε there and another 2ε at a site of a different group. To minimize the special corner in each full cross, subtract ε times the six-vector of TWO-135. That change alone removes 4ε and every bin decreases by between zero and 2ε. All resulting laws are compatible. Thus the sum of individual minima is at most 1+4ε−(2N+m)ε, forcing the stated factor. There is no assumption that the individual minima occur in a single law.

### TWO-139 | Counting the exceptional crosses by a triangle

Use u=A/h, v=B/h and d=(u+v−1)/2. A center (x,y) supports the cross with upper-left corner precisely when

    |x|,|y|<d,    ux−vy>d.

Necessity follows from the four axial extremes and the rotated support at the corner. Conversely these inequalities imply x>0 and y<0. Both rotated center coordinates have absolute value below (u+v)d=d+2d², with 2d²=(1−u)(1−v). Adding any axial step therefore stays inside the rotated bounds of radius 1+d. At the corner the first rotated coordinate subtracts u+v, giving strict inclusion by ux−vy>d. The other changes by u−v and obeys the same bound since |u−v|≤max(u,v). The ordinary axial bounds at the corner also hold.

Write the center as (J−ki)/(a+bi) for integer J,k, so x=(aJ−bk)/h, y=(−bJ−ak)/h and ux−vy=(aJ+bk)/h. Put D=b(a−b)=hd. The conditions reduce to

    k≥1,    D−bk<aJ<D+bk,    ak+bJ<D.

Indeed k>0 follows by subtraction and J>0 from the rotated coordinates or from J=ax−by. Conversely comparing the lower and upper bounds for J gives k<D/(a+b) and hence J>0, and then x>0 follows from aJ>D−bk and the original triangle bounds (if x≤0 then ux−vy≤vd). For the last implication one may first use −y<d and ux−vy>d. Thus count the integer J by floors and double for reversal. cross_count.py implements the count. It examines primitive pairs through a=200, with exploratory rankings in cross_count.txt. In particular (8,3) has two such crosses among 349 states and (27,10) has 14 among 3993. The latter has sharp low-total factor 2+10/3993.

The limiting fraction along b/a→t in (0,1) is

    m/N → t³(1−t)³/[2(1+t²)(1+t)²].

Indeed the triangle at (d,−d) has legs 2d²/u and 2d²/v. The center lattice has density h and cell diameter O(1/√h), so the two triangles contain 4h d⁴/(uv)+O(√h) points by the boundary strip estimate. Divide by 4a(a+b)−3 and simplify. The count program also ranks (m−j)/N for trial deductions j=0 through 8. TWO-138 explains the special role of j=4.

### TWO-140 | Exactly when two squares touch

In the primitive family the carry support contains a full 3 by 2 rectangle, possibly transposed, **if and only if b>1 and a−b>1**. This identifies exactly when the example of TWO-14 can occur.

A rectangle is two unit squares sharing a side. By quarter turns take their centers separated horizontally by one. By TWO-09 both centers must lie in US. Let their midpoint multiplied by 2q be X+iY. Since the midpoint is a carry lattice point shifted by i/2, X≡b and Y≡a modulo two. Conversely that parity gives precisely the required midpoint lattice. Multiplying the two center conditions by q sends US to pS and their separation to q. Projecting onto the p axes now gives

    |aX−bY| < h−A = 2b²,     |bX+aY| < h−B = (a−b)².

Write d=a−b. For d=1 the second form is odd and cannot fit. For b=1 the first form is even and must vanish, so Y=aX and X is odd. The second magnitude is then at least h>d². This corrects the earlier odd-parity step (TWO-165).

For b≥2 and d≥3 odd the following construction always works.

* If b≥d²−d, take X nearest a/d with parity b and Y=1−X. Then |a−dX|≤d. Also b≥6, d≤b/2, 1≤X≤b/3+2. Hence 0<(a+b)X−b≤(5b/2)(b/3+2)−b<2b².
* Otherwise a<d². For even b take (0,1), and for odd b with a<2b² take (1,0).
* In the remaining case b≥3 is odd and a≥2b². Take X=1 and Y nearest a/b among even integers. The first magnitude is at most b. The second is at most b+a²/b+a ≤ a²/3+7a/6 < (5a/6)² ≤ d² since a≥18.

adjacent.py verifies the integer witnesses for 50017 primitive cases through a=500 with b,d>1 and SAMcalc rotation parameters.

### TWO-141 | A fixed rotation has one of two linear error constants

For the three views of TWO-13 the sharp maximum bin error multiplier for unconstrained estimates is **3/2 when b=1 or a−b=1, and 2 otherwise**. The lower bounds apply even to nonlinear estimates with all three reported views normalized. Linear estimates attain the constants.

Indeed in the second case use TWO-140 and the signed change of TWO-14. In the first case full corner crosses are impossible by TWO-139 since b(a−b)<a, and quarter turns cover all corners. There are h−1 squares by TWO-09. They lie in different groups: two occupying a rectangle template would force the full rectangle, and the plain cross contains none. A group spanning two units on both axes contains the entire plain cross, since the center coordinates have magnitudes below d in the notation of TWO-139 and the rotated supports allow all four axial neighbors. Thus the origin cross accounts for the one group without a square. All other groups are squares or rectangles missing a corner. A missing interior edge site is impossible by convexity.

The first four rows of adjacent.txt give the sharp local linear bounds 3/2,3/2,3/2,1 on the square, the two orientations of a rectangle missing a corner and the plain cross. fixed_factor.py maximizes each coordinate of a signed change subject to all bin changes lying in [−1,1]. The exact dual vectors checked by certificate.lp supply linear estimators: positive and negative variable splitting forces the dual row combination to equal the desired coordinate functional, and its coefficient norm is bounded by the dual cost. Finally, on any square in order (0,0),(0,1),(1,0),(1,1), the change (−1,3,−1,−1)/2 has sum zero, bin errors at most one, and peak 3/2. This proves sharpness by the two-sided construction.

### TWO-142 | Local scan before the proof

fixed_factor.txt records local shape multiplicities through a=5, then the number of primitive rotations through a=40 for each observed maximum, followed by up to 50 examples per maximum. There are 58 at 3/2 and 273 at two. This concerns unconstrained point estimates. For the probability-valued result of TWO-138, the cases with m=0 and b,a−b>1 now have sharp factor two by the same rectangle lower bound.

### TWO-143 | Sharp probability recovery for every fixed rotation

For a fixed primitive rotation let N be the number of states, m the count of upper-left corner crosses including reversals as in TWO-139, and g=max(0,m−4). Use nonnegative observations on all possible bins of x,y,x+y, with known absolute error budget ε per bin relative to a common probability distribution. Require the answer itself to be a probability distribution. The table gives the **smallest possible uniform multiplier of ε** in maximum state error. Interpret g/(4m) as zero at m=0.

| Parameters | Each total one | Each total ≤1 | Each total ≥1 | Unrestricted totals |
|---|---:|---:|---:|---:|
| b=1 or a−b=1 | 3/2 | 2−2/N | 2−2/N | 2−2/N |
| Other primitive rotations | 2 | 2+g/N | 2+g/(4m) | 2+g/(4m) |

For example U345 gives 3/2 or 40/21. For (27,10), N=3993 and m=14, the three distinct factors are 2, 2+10/3993 and 2+10/56. The universal factor 9/4 in TWO-134 is a supremum over growing machines.

For each coordinate take its minimum l_i and maximum u_i over all globally compatible probabilities. For proposed factor c use intervals [max(0,u_i−cε),l_i+cε]. The local linear estimates of TWO-141 guarantee nonempty intervals for every displayed c by bounding the difference between any two compatible laws. It remains to bound the two endpoint sums as in TWO-21. Assume ε>0 throughout the proofs. Zero error is immediate by exact recovery.

**Normalized exceptional families.** The sum histogram alone may be used for the accounting term. Use the proof of TWO-136 with C_F now the entire residual sum on that view, without the divisor three. The four possible shapes in TWO-141 suffice. skinny.py checks the same upper and lower programs at target 3/2. Its coefficient triple (0,0,1) has no positive excess. In detail each row lists the shape size and successive maxima by number of selected sites, taking the better of the two valid bounds in TWO-136 for each subset. At full selection the programs coincide and also certify the upper endpoints by reversing residual signs. Empty selection uses nonnegativity of the sum view. The same proof also works using the average total of the two axis views, by the rows with weights (1/2,1/2,0). The square change in TWO-141 proves sharpness. For the remaining families the normalized answer follows from TWO-21 and TWO-140.

### TWO-144 | A shared budget for both endpoint sums

For the exceptional families first allow arbitrary totals. To bound the sum of upper endpoints take the groupwise maximum-mass reference of TWO-138, of mass 1+Tε. To bound the sum of lower endpoints take instead the groupwise **minimum**-mass reference p, of mass 1−Tε. In either calculation T≥0. For the latter select I={i:u_i>cε} within each group and set d^i=(z^i−p)/ε for a global maximizer of coordinate i. Then

    0≤Σ_j d^i_j≤T,    b−2≤Ad^i≤b,    b=1+(y−Ap)/ε.

For sites outside I let t_j=p_j/ε, so d^i_j≥−t_j. The local excess is

    E=Σ_{i∈I} d^i_i − Σ_{j outside I} t_j − 2|I|.

For the upper-endpoint proof take all sites, use the signs in TWO-138 and the identical definition of E. For either proof, if k is the total number selected over all groups, it suffices that

    Σ E − T ≤ (c−2)k.

This follows by substituting the reference masses in the endpoint sums. Empty groups of selected sites have nonpositive excess.

For every nonempty selection on the four exceptional-family shapes the two dual bounds in skinny_budget.py give E≤min(0,T−2). Thus when k>0 the total excess minus T is at most −2, sufficient for c=2−2/N since k≤N. The output skinny_budget.txt gives shape size, selected size, maximum E and maximum E−T+2. All maxima are zero.

**Sharp examples.** For high totals use ε=1/2 and report ε in every bin. Each view has at least two possible bins. All point masses are compatible and one state receives estimated mass at most 1/N, forcing the stated factor. For low totals put ε=1/(2N−2), set every reference mass to 2ε and subtract ε from every reference bin to form the readings. Each reported total is at most one. Any one state can be reduced to zero, removing the entire excess 2ε while respecting every bin. One state in any estimate has mass at least 1/N, again forcing the factor.

### TWO-145 | Why only four active cells per cross matter

For the other primitive rotations, TWO-138 and TWO-141 settle the low totals. With arbitrary totals, the same upper-endpoint bound works because its proof did not use the low-total condition. It suffices for the high-total factor as N≥6m. For the lower endpoints use the minimum-mass version of TWO-144. All groups except the m designated crosses satisfy E≤0 by the rectangle or lower-left template checks of TWO-134. For those checks any missing sites can be padded by zeros. The geometric argument in TWO-141 shows that a group with both spans two has a full cross, so no additional partial corner shape is needed.

On a designated cross the sharper dual checks in cross_budget.py give E≤0 for at most three selected sites and E≤min(1,T/4) otherwise. Let p be the number of designated groups with at least four selected sites. Then

    Σ E − T ≤ p min(1,T/4) − T ≤ max(0,p−4).

For p>0 this is at most k·g/(4m) since k≥4p and p≤m. For p=0 no excess remains. cross_budget.txt gives selected size and maxima of E, E−T/4, E−T/2 from the exact rational dual program. This completes the upper bound.

For m≤4 the normalized rectangle example suffices for sharpness. For m>4 take every designated cross in the construction of TWO-135. There are at least four spare groups because a quarter turn gives another m disjoint crosses of the other orientation. Each view has total 1+(3m−4)ε, so the witness satisfies the high-total condition. Its lower bound (9m−4)/(4m) equals 2+g/(4m), proving the last two columns of the table.

## Fitting inconsistent readings

### TWO-146 | Instance-optimal recovery using at most six cells at a time

TWO-143 gives worst cases over observations. For the actual observations one can return a best estimate and its **exact worst possible error**. Use the same three views and a known compatible error budget. The following works with signed readings too.

First optimize total mass separately in each fractional group under its bin constraints and nonnegativity. Let the ranges be [L_g,U_g], with sums L,U of their respective endpoints. Local infeasibility rejects the readings. Otherwise global feasibility is exactly L≤1≤U by convexity. In a second pass impose the two additional local bounds

    1−U+U_g ≤ mass of g ≤ 1−L+L_g.

This gives exactly the projection of the global feasible set onto the group. Every mass in these bounds and the original local range can be completed by interpolating in the other groups. Optimizing each coordinate here therefore gives its true global minimum l_i and maximum u_i. Both passes use at most six probability variables per optimization, independently of rotation size.

Sort the u_i in descending order, denoted u_(i). The best worst-case error over probability-valued estimates is the maximum of

    max_i (u_i−l_i)/2,
    (1−Σ l_i)/N,
    max_{1≤j≤N} (Σ_{i=1}^j u_(i)−1)/j.

Indeed for radius r the output coordinate intervals must be [max(0,u_i−r),l_i+r]. The first term makes each interval nonempty, the second ensures enough upper capacity, and the last ensures the lower endpoints sum to at most one. For the last equivalence maximize the excess over all subsets and take the largest entries first at each cardinality. Filling from the lower endpoints constructs a minimizer. As in TWO-21 the estimate must be a probability law and need not fit the reported bins. With a fixed number of constraints and variables per group, the work after state enumeration is O(N log N) rational operations including sorting. The explicit implementation uses the auxiliary rational optimizer of TWO-21.

### TWO-147 | Each of the three error terms is necessary

minimax.py exposes recover(states,views,e), returning radius, probability map and the three terms. With U345 uniform truth and exact data it returns zero. The low-total witness of TWO-144 gives terms (3/80,1/21,1/84), while the high-total witness gives (1/2,1/21,20/21). The same exact uniform observations with budget 1/100 give (3/200,1/84,1/84). Thus each term can strictly dominate both others. The two sharp rows check the ± perturbations of TWO-141 and TWO-14 against the same normalized readings and recover the factors 3/2 and 2.

### TWO-148 | Two global feasibility controls

In minimax.txt the last two controls supply exact bin readings of nonnegative measures of masses zero and two. Every group is feasible in isolation. With ε=0 neither mass can change, and the implementation returns `inconsistent global total` twice. No native control_outcome was returned for these local checks.

### TWO-149 | Find the smallest error budget automatically

When three reports disagree, how much error must be allowed before **any** probability law fits? The same fractional groups answer this exactly. The threshold is the best attainable fit to the reports. It is a lower bound on the error of the unknown true law.

fit.py treats a general nonnegative local vector x with constraints Ax≤b+t s, s≥0, t≥0 and total mass one across groups. For the budget problem use the two signed bin inequalities with slopes one. Start at t=0 and apply these cuts.

1. In each group minimize a common nonnegative violation by adding it to every right side. The program uses an upper bound H on the necessary violation and maximizes H minus the violation. If a positive violation v remains, the dual multipliers y on the original rows give the necessary inequality y·(b+t s)≥0, currently equal to −v. Indeed the upper cap multiplier on H minus violation is zero when violation is positive, and the original multipliers sum to one by the dual constraint and optimality (the final implementation takes H one larger than the violation at zero so the auxiliary variable is strictly positive). Move t forward by v/(y·s). Use the strongest local cut.
2. When all groups are feasible, compute both total extrema in each. A shortage of upper mass or excess of lower mass gives another necessary linear inequality in t. Sum the dual bounds for the violating end and divide the gap by the sum of their absolute slopes. For example the current maximum mass U has an affine upper bound U+(t′−t)Σ y_g·s_g. The implementation keeps nonnegativity constraints and splits displacements around a feasible point, so the same dual certificate applies to the new right sides with that base held fixed.
3. Once the extrema bracket one, interpolate using the same mixture fraction in every group. Return this law and t.

For these two applications a sufficiently large t is feasible, so any separating cut has positive correcting slope. The linear programs use a fixed constraint matrix for each local problem. Dual multipliers from simplex bases therefore take only finitely many values. Each step permanently satisfies a violated inequality, proving finite termination in rational arithmetic. fit.py retains the dual vectors in the local call by extending the auxiliary certificate.py solver.

### TWO-150 | The price of requiring a compatible estimate

A user may want the estimate itself to lie within the stated budget of every bin. Keep those bin constraints fixed, take the global extrema l_i,u_i of TWO-146, then add x_i≤l_i+t and −x_i≤−u_i+t. The smallest feasible t is exactly the minimax radius under this extra requirement, since each inequality controls the error against one endpoint. It lies between the unrestricted radius and twice that radius by choosing any compatible law and applying the triangle inequality.

In fit.txt the first three cases have U345 views of masses zero, one and two. Their best possible budgets are 1/10, zero and 1/10. Next come ten U345 examples starting with uniform truth and adding independent integer multiples of 1/100 from −4 to 4 to the reported bins, with Python Random seed 115 and budget 1/25. Each row gives case index, minimum budget, its cut trace, the two radii and the second cut trace. In case zero the radii are 431/8400 and 31/600. In case two they are 17/400 and 351/7700. These strict increases show that the two estimation requirements are genuinely different.

### TWO-151 | Empty reports reveal a packing law

For three all-zero views the minimum budget is exactly

    1/(2h+3m/2),

where m counts the designated crosses of TWO-139. This is also the smallest possible peak bin probability over all true laws. To see it, maximize mass with all bins bounded by one and then rescale. Groups add independently.

Every fractional group contains two sites sharing no bin. Choose its representative nearest the origin, with coordinate magnitudes X,Y≤1/2. It and its two nearest axial neighbors toward the opposite signs belong to the octagon: their absolute coordinates are bounded by 1 and 1/2 in some order, and each rotated coordinate is bounded by max(u+v/2,v+u/2)≤1+d in TWO-139 notation. If the remaining square corner belongs, choose its positive-slope diagonal, which has distinct sums. Otherwise some rotated coordinate at that corner has magnitude at least 1+d. Its two contributions must add, so U X+V Y≤d with (U,V) either (u,v) or (v,u). Consequently one of X,Y is at most d. In that coordinate the farther axial neighbor also belongs: the same rotated projection has magnitude at most its coefficient plus d, and the other projection has subtracting contributions bounded by max(u,v)(1+d). This supplies both signs of an axial step, one of which has a different sum from the perpendicular neighbor. Hence capacity is at least two.

Any group with at most two bins in one axis has capacity at most two. The plain cross has the same upper bound from its central row and column. On the upper-left full cross take south, east and corner to get three, the axis bound. On the lower-left full cross sum the five bin bounds X₋₁,Y₋₁,D₁,X₀,Y₀. Each site occurs twice, so capacity is at most 5/2, attained by half a unit at every site except the center. Reversal preserves capacity. Quarter turns exchange the two types of full crosses in equal numbers. This gives the formula. The maximum number of whole sites with all three readings distinct is instead 2h+m, by the same local bounds and integer rounding.

empty.py compares the formula with exact rational local packing over all 186 primitive pairs through a=30. It encounters 20 distinct translated site sets. Four direct minimum-budget solves in empty.txt give 1/10, 1/58, 1/149 and 1/197. The columns are a,b,m,capacity,budget and cut trace.
### TWO-152 | Strict slack in the feasibility program

The local setup control TWO-152 increased the phase-one shift H by one to ensure a strictly positive shifted variable. fit_revised.txt and empty_revised.txt match the initial outputs exactly. No native control_outcome was returned.

## Scheduling with exact integer quotas

### TWO-153 | Arbitrary integer quotas with no integer optimization

Imagine scheduling runs from known carry states. Each real reading, imaginary reading and sum reading has its own nonnegative integer capacity. A state may be used repeatedly. **Maximize fractional mass within each fractional group, round that optimum down, and sum. The answer is exactly the largest number of runs.** The optimal fractional solution can even be rounded coordinatewise up or down without activating an unused site.

For a common integer capacity b the answer simplifies to

    b(2h+m) + m floor(b/2).

Indeed TWO-151 supplies capacities two, three or 5/2 for the local shapes at unit scale. In a half-integral group, pair off capacity units, use the doubled optimum for each pair and an ordinary two-site packing for one odd unit. Rounding the aggregate first can fail. At (8,3) and b=1 the total relaxed mass is 149 but only 148 runs fit.

**General proof.** Use the three templates of TWO-18 and pad missing cells by zeros. Write A for a template's bin incidence matrix. At a vertex of the feasible polytope with integer quotas, the positive coordinates are determined by an invertible square submatrix of A on those columns and tight rows. Coordinatewise integer upper bounds may also be imposed by fixing any tight coordinates first. In minors.py exact inversion over every square minor of each of the three templates gives common inverse denominators only 1,2 or 3, as recorded by size in minors.txt. Thus every vertex has a single such denominator. Choose an optimal vertex x. Its floor leaves enough integer capacity for at least ceil(Af/d) in each bin, where x=floor(x)+f/d and d=2 or 3 in the nonintegral case.

For every one of the 3(2⁶+3⁶)=2379 possible template and residue combinations, rounding.py finds a binary vector z supported where f is positive with

    Az ≤ ceil(Af/d),    Σ z_i = floor(Σ f_i/d).

The test enumerates all 64 binary choices, and rounding.txt gives the complete counts. Adding z to the floor gives the required integer packing, including any individual integer upper limits. The missing cells remain zero. The reverse inequality follows by relaxing integrality locally. The disjointness of bins between groups is essential.

### TWO-154 | Thirds really occur

In the 3 by 2 template ordered as TWO-14, use quotas (1,1,1 | 1,2 | 0,1,1,1) in increasing bin order. The fractional optimum is 8/3, attained at (0,2,1,2,1,2)/3. Only two whole runs fit. Thus a half-integrality hypothesis fails. pack_values.py checks which residue vectors are themselves optimal for their minimal rounded-up quotas. pack_values.txt gives counts by fractional part and one example per part. Both the rectangle and upper-left cross allow fractional parts 1/3 and 2/3. The lower-left cross permits only 0 or 1/2. No native control_outcome was returned for this local diagnostic.

quota.py implements pack(st,cap), returning the fractional optimum and a maximizing integer vector. Its three final template pairs in quota.txt exercise the displayed quotas or their analogues and the same capacities scaled by 6·10³⁰+1. The number of local trials is independent of the quota magnitudes, with integer bit length affecting the cost.

### TWO-155 | The largest possible rounding loss for a given rotation

With arbitrary integer bin limits and no extra site limits, the maximum of fractional mass minus integer capacity is

    h/2 + (N−4h−C)/12,

where N is the state count and C is the number of groups spanning two units on both axes, including the plain crosses. For U345 the maximum loss is 5/2, while for (8,3) it is 241/6.

**Derivation.** The largest gap in one group is the largest possible fractional part of its relaxed optimum by TWO-153. To test a candidate vertex x with remainder f/d it suffices to check that f/d is optimal for ceil(Af/d). Otherwise a better residual solution added to floor(x) would improve the original optimum. Conversely if it is optimal these minimal quotas realize the gap. Thus quota.py checks all remainder vectors giving 2/3 first, then 1/2 if needed. All actual shapes achieve at least 1/2, so smaller candidates cannot change the result.

The complete list of shapes up to translation follows from TWO-18 and TWO-151. If a group does not contain a square, the failed-corner argument in TWO-151 gives a three-site row with one perpendicular neighbor at its middle, or a rotation thereof. If both spans are two the full cross is present. Thus the four-site possibilities are a square or a T. The five-site possibilities are a rectangle missing a corner or a plain cross. The six-site shapes are full rectangles or crosses with a corner. quota_shapes.txt lists all 20 oriented shapes and their individual maximum gaps. Every four-site group and plain cross has gap 1/2. Among five-site rectangles exactly half under quarter turns have gap 2/3, as do half of the corner crosses. Every full rectangle has gap 2/3. Each remaining shape has gap 1/2. Because rotations preserve the whole support, the number of groups with gap 2/3 is (N−4h−C)/2 by summing the site counts above four and subtracting one per cross. Independent quotas attain the separate maxima simultaneously. quota_shapes.py also checks the count identity on the 331 primitive pairs through a=40.

### TWO-156 | Minimum quotas and a sharp one-count tolerance

Suppose each real, imaginary and sum bin has a finite interval of allowed counts with integer endpoints. The individual sites can also have integer lower and upper limits, including exact counts. **If every bin interval has width at least one, each fractional group realizes every integer total in its continuous feasible range.** Moreover every nonempty local feasible range contains an integer. This is a local statement because totals shared between groups require a second step.

Write [L_g,U_g] for the continuous range of each group. A prescribed integer grand total is attainable precisely when all local problems are feasible and the total lies between

    Σ ceil(L_g)   and   Σ floor(U_g).

Allocate an integer in each interval greedily starting at its lower integer endpoint. The rounding proof below then supplies the individual counts. In particular, forcing the relaxed grand total to be an integer before checking local ranges is insufficient.

**Proof.** Add the chosen integer total as a row of ones. total_minors.py checks all square submatrices as in TWO-153 with this extra row. The only common inverse denominators are again 1,2,3, including for subtemplates. Lower inequalities reverse row signs and tight site constraints fix integer coordinates. Hence an optimal or feasible vertex has a common denominator d in that list. If d>1 write the fractional part as f/d and seek a binary correction supported on nonzero entries of f, preserving the sum of that fractional part.

For every bin whose fractional entries have a nonintegral sum, it suffices to stay between the floor and ceiling of that sum. For an integral sum we may move by one in at least one direction because of the assumed width. At zero sum we make no change. unitgap.py enumerates both possible directions independently on each positive integral bin, requiring signed changes in the chosen direction of magnitude at most one and enforcing the total. The resulting 263+1441, 182+955 and 251+1231 checks all pass in unitgap.txt. Thus rounding any chosen vertex gives the desired integer law.

Without prescribing a total, take a vertex of the original local polytope. If its total is already integral use the same proof. Otherwise flexible.py checks the remaining residue vectors with either adjacent integer total permitted. All 220+2316, 198+1954 and 257+2528 checks pass in flexible.txt. This proves existence of at least one feasible integer total. These checks require no assumption about the numerical size of the quotas.

### TWO-157 | One exact sum can force half counts

Fix a unit square with total two. Give both rows and both columns intervals [0,1]. Set the sum bin through the two off-diagonal sites to exactly one, with the other sum bins allowed [0,1]. All other sites may be fixed to zero. The row and column capacities must all saturate, so opposite entries agree. The exact sum then forces each entry to be 1/2. This feasible real solution has no integer counterpart. Such a square exists at every primitive rotation by TWO-09. Thus the width requirement in TWO-156 cannot generally be weakened even for a single bin. In equal_bins.py an orientation zero demands equality. equal_bins.txt records the failures by number of exact bins and one example per failure count. No native control_outcome was returned.

### TWO-158 | Why simply extending the upper-only proof failed

The first attempt kept the rounded-down total of TWO-153 while adding lower bounds on selected projections. lower.py records bit masks 1,2,4 for x,y,sum respectively. For each residue vector it checks whether a binary correction can retain all upper ceilings and the lower floors on the chosen views. Even a single selected projection may fail. On the rectangle with remainders (0,0,1,1,1,1)/2 the four active sites form a square. Requiring the sum floor as well as the sum ceiling reproduces TWO-157. This led to keeping both options at integral bins rather than demanding equality. No native control_outcome was returned.

## Rounding a population while preserving its averages

### TWO-159 | A sharp rounding law for three simultaneous views

A fractional schedule assigns a nonnegative real count to every carry state, with an integer grand total. Round each count to its floor or ceiling, preserving the total. How much must the real, imaginary and sum histograms change?

**The sharp worst-case error in any one bin, simultaneously over the three views, is**

    δ_h = 4/3 − 2/(3h).

This holds for each primitive rotation of norm h. The construction also rounds every fractional group's total to its floor or ceiling. For U345 the guarantee is 6/5 of a count. To see why one count can fail, choose a triangle of sites in each of its five groups so that each pair shares a different bin. Assign 2/5 to each of those fifteen sites and zero elsewhere. Six runs must be scheduled. Some triangle gets two or more runs. Their shared bin rises from 4/5 to at least two.

**General lower bound.** Every group has such a triangle. In a square use the lower-left site and its two axial neighbors. In a T or a cross take the center and two perpendicular neighbors with equal coordinate sums. These cover all shapes by TWO-155. Put (h+1)/(3h) on each chosen site. There are h+1 runs in total. Zero sites must stay zero. Some chosen pair then contributes two to a bin of original mass 2(h+1)/(3h). This forces δ_h, even without requiring local totals to be rounded.

**Upper bound.** Give each site its floor and ceiling as bounds. For each bin of original mass y impose integer endpoints ceil(y−δ_h), floor(y+δ_h). Negative lower bounds are harmless. Each interval has width at least one and the original vector lies strictly inside every bin interval. In fact each bin bound has slack strictly greater than

    η=δ_h−1=(h−2)/(3h).

Fix a group of original mass T with continuous mass range [L,U]. We show

    ceil(L) < T+1/h,       floor(U) > T−1/h.

Consider the maximum U. At an optimal vertex choose a basis of active constraints whose outward normals express the objective as a nonnegative combination. Such a basis exists by linear programming duality: eliminate dependent normals while preserving nonnegative coefficients, then complete to a basis with zero weights. Eliminate the site bounds in the basis first. On the remaining coordinates the selected bin rows form an invertible square matrix S, ignoring row signs. The signed bin multipliers are the entries of the row vector 1ᵀ S⁻¹. Let d be their common denominator in lowest terms. The residual site multipliers have denominators dividing d, so dU is integral. If all chosen rows are site bounds, U is integral.

The finite check TWO-160 shows d is 1,2 or 3. For nonintegral U the sum of absolute bin multipliers is at least 3/2 for d=2 and at least 7/3 for d=3. Evaluating the supporting linear combination at the original vector gives U−T strictly larger than η times that sum. Consequently

    T−floor(U) < 1/2 − (3/2)η = 1/h                for d=2,
    T−floor(U) < 2/3 − (7/3)η = (14−h)/(9h) ≤ 1/h  for d=3,

using h≥5. Integral U gives the desired strict inequality immediately. The minimum follows by negating the objective.

By TWO-156 each group admits all integer totals from ceil(L) to floor(U). Intersect this interval with [floor(T),ceil(T)]. The bounds just proved guarantee a nonempty intersection and remain true at its new endpoints. Summing over h groups puts the lower sum strictly below the target plus one, and the upper sum strictly above the target minus one. Integrality now gives feasibility at the exact grand total.

### TWO-160 | The multiplier check

dual_norm.py enumerates all nonsingular square submatrices on the three templates, including all choices of surviving columns. It forms the column sums of the exact rational inverse, takes their joint denominator d and minimizes the sum of absolute values separately for each d. dual_norm.txt records the minimum and a witness consisting of columns, bins and multipliers. All three templates give 1 at d=1 and 3/2 at d=2. The rectangle and upper-left cross additionally give 7/3 at d=3. This is a finite bound for arbitrary real target counts, because only the active row directions enter.

### TWO-161 | A scheduling algorithm using at most 64 choices per group

In apportion.py, assign(p) accepts a complete state-to-count map with exact rational entries and integral total. In each group it enumerates the allowed site roundings and retains the best maximum bin error for each of the at most two adjacent totals. Sort these options by cost and activate them one at a time. Once all groups have an option and the summed endpoint interval contains the target, fill the gap by taking available one-unit increases. This gives the smallest possible maximum error among schedules respecting both local and individual rounding. There are at most 64 trials per group and O(h log h) operations including sorting.

apportion.txt gives a,b,h,N,adversarial total,adversarial error,random-case error and its decimal display. The six triangle constructions all achieve equality, including 290/219 at (8,3). The additional counts use integer weights from 1 to 1000 with seed 115, rescaled to total N. All six of these examples fit below one count.

### TWO-162 | The price of keeping the averages right

Suppose the schedule will be used repeatedly. A reliably small error in each histogram can still systematically underrepresent some carries. Require each site's expected count to equal its real target, while every realization preserves the integer grand total and rounds each site and each fractional group total to an adjacent integer. For the same three views x, y and x+y as TWO-159, the sharp uniform bounds on absolute bin error in **every** realization are

* strictly below 4/3 for U345,
* strictly below 7/5 for every other primitive pair a>b>0 of opposite parity.

Both are suprema. Compare the deterministic 4/3−2/(3h) in TWO-159. The change comes from a rare event that unbiased sampling must allow.

**Lower bounds.** At U345 put (1+ε)/3 on each vertex of the triangle of TWO-159. Use one site of a different group to complete the grand total to an integer. Here and below take 0<ε<1/10. At least two triangle sites must round up together with positive probability, since their expected total exceeds one. They share a bin of error 4/3−2ε/3.

For every other pair there is room for this array, with the upper row at y=1 and x increasing from zero.

    1/5   1−ε   1/5
     ·    2/5   2/5

TWO-140 gives a full rectangle when b and a−b both exceed one. Otherwise TWO-141 gives a plain cross and h−1 squares with possible extra corners. The number of extra sites is N−4h−1=4b(a−b)−4>0. Quarter turns of a group are available in the support. Together with exchanging the coordinate names, which preserves the sum view, these allow any missing corner to be placed at bottom left. Set all unused targets to zero except for the same completion in another group. Distinct groups share no bin.

With probability ε the top middle site is absent. For error strictly below 7/5−ε the middle column, sum-two diagonal and top row must each be occupied since each has target 7/5−ε. Thus both bottom entries are one and some top entry is one. Either the sum-one diagonal or the right column then has two counts at target 3/5. This contradiction proves sharpness even if the group total rule is dropped.

**Upper bounds, reduction to finite arithmetic.** Remove integer parts. By TWO-18 pad each group to six sites with zero targets on one of the three templates in minors.py. At U345 a square and a plain cross both fit the cross with lower-left corner. In the unit six-cube cut at all multiples of 1/g for each site, each bin sum and the group total. Take g=5 with tolerance 7/5 generally, or g=3 with tolerance 4/3 at U345.

At a vertex six independent incidence rows are tight. Eliminate coordinate rows. The inverse denominators in total_minors.txt (TWO-156) show that g times the vertex has common denominator d in {1,2,3}. Complementing every site preserves all absolute discrepancies, so take total at most three. Translate coordinates equal to one down to zero, restoring them in every schedule afterwards. The same independent rows still have integral values after scaling by g. Thus it suffices to consider

    p_i = (d u_i + f_i)/(gd),   0 ≤ u_i < g,   0 ≤ f_i < d

with integer u,f and rank six among rows r satisfying r·f ≡ 0 mod d. round_vertices.py uses rational elimination and lists the 44 template and residue cases in round_vertices.txt, dropping duplicate zero masks.

For each candidate, split_five.py extends the numerator tuple by its nonsingleton bin sums and total. It searches for gd binary schedules whose extended vectors sum to that tuple. Keep only schedules with strict site and total errors below one and strict bin errors below 7/5. The recursion subtracts one valid vector, discarding residuals outside the coordinatewise minimum and maximum times the remaining number of vectors. With one vector left it requires exact membership. split_five.txt reports template last site, d, mask, count, failures and up to three examples. **All 439422 candidates pass.** For U345 the same check in split_round.py passes all 5063 candidates on the lower-left template at tolerance 4/3 (split_round.txt lines beginning with the pair (−1,−1)). Thus each vertex admits an exact uniform mixture.

Take any target in the relative interior of its smallest face of this subdivision. Use convex weights expressing it in the face vertices, and mix their schedule distributions accordingly. A schedule strict at one such vertex remains strict at the target. Indeed every equality threshold for its integer bin values, site values and total is a cutting hyperplane. It cannot cross the face interior or contain the face since strictness holds at that vertex. This proves the bound for arbitrary real counts.

**One common draw.** For each group put its weighted schedule intervals around a unit circle, larger totals first, starting at the sum of previous group targets modulo one. The length devoted to the larger total is the fractional part of the group total. These larger-total intervals concatenate, making an integer number of complete turns because the grand total is integral. One common uniform point therefore selects exactly the right number of increases, with every group retaining its own distribution. Use half-open intervals to settle ties.

### TWO-163 | Where the thirds trial broke

split_round.txt has 22 failures among 23214 candidates across all templates at tolerance 4/3. They occur on the rectangle and upper-left corner cross. This test alone concerns equal weights with gd draws. The five-site obstruction above rules out even arbitrary weights at 4/3 for the larger machines. The successful lower-left rows remain sufficient for U345.

### TWO-164 | Finding the best mixture for a given target

Run `python3 unbiased.py`. For rational counts, `mix(p)` returns the optimal worst bin error and a list of probability and schedule pairs. In each group enumerate up to 64 adjacent roundings respecting the total rule, then binary search the sorted errors. At a trial cost ask if the target belongs to the convex hull of the remaining choices. The exact Python linear program in certificate.py supplies this missing operation. In local_mix, paired inequalities impose all means and sum of weights one when the auxiliary variable reaches H. Projecting any joint distribution onto a group proves the separate optima are lower bounds. The common draw above attains their maximum. The code subdivides the circle at all endpoints and checks every resulting total and error and all expectations.

unbiased.txt records a,b,case,exact optimum,interval count and decimal optimum. At ε=1/1000 the limiting examples give 1999/1500 for U345 and 1399/1000 at both (3,2) and (5,2). The same file includes the TWO-159 triangle family and three seed-115 examples.

### TWO-165 | Parity correction to TWO-140

For b=1 opposite parity forces a even, X odd and Y even. The earlier magnitude-one argument for aX−Y used the wrong parity. Its only allowed value is zero. The corrected proof in TWO-140 retains the rectangle classification.

### TWO-166 | How many different schedules must be stored?

With N sites the sampler TWO-164 needs at most **N** joint schedules. This is sharp even if one allows arbitrary bin errors. In fact, write n for the size of one group. Positive-weight local choices from the simplex basis in certificate.py are affinely independent. Any dependence with coefficients summing to zero would give a dependence of their columns in the paired-inequality matrix, impossible for basic columns. Thus there are at most n+1 choices, at most n if the group total is integral since the choices then lie on one hyperplane.

Start with the cut at zero. An integral-total group adds at most n−1 cuts. A nonintegral group adds at most n cuts, one of which is its transition to smaller totals. That transition is the next group's starting cut. If there is any nonintegral group the last such transition returns to the existing cut at zero. This proves the N bound. If all totals are integral we get N−h+1. The three random rows of unbiased.txt have 21,57,137 intervals, respectively equal to N.

For sharpness, allow all targets in the open unit cube with fixed integer sum strictly between zero and N. Every set of fewer than N binary schedules spans an affine space of dimension at most N−2. Finitely many such spaces cannot cover this relatively open (N−1)-dimensional section, even on rational points by density and closedness. The same proof for fixed integral group sums strictly between zero and group size gives dimension N−h, hence sharpness there too.

### TWO-167 | One finite repeating cycle for any rational input

Let Q clear every target denominator. A cycle of **840Q** draws suffices for exactly the optimal error of TWO-164, with exact means over the cycle, independent of the number of carries. Here 840 is a sufficient multiplier. TWO-168 originally left the multiplier open. TWO-169 below reduces it to one.

To see this, subtract site floors, pad to six sites with zeros and append a seventh bit so every local choice has the same sum k (the ceiling of the local fractional sum). For k=0 the choice is unique. Otherwise 1≤k≤6. The possible seven-bit vectors of sum k affinely span the whole sum plane since swapping any two bits yields each coordinate difference. Complete the affinely independent local choices to seven such rows. No added row needs positive weight. The absolute determinant D of the matrix of rows with last column replaced by ones is an integer. The original seven-bit matrix has absolute determinant kD by column addition.

Its Gram matrix has trace 7k and largest eigenvalue at least k² by testing the unit vector proportional to all ones in the column space of coordinates (use the transpose times the matrix). For fixed largest eigenvalue t the product of all seven eigenvalues is at most t((7k−t)/6)^6 by arithmetic and geometric means. This decreases for t≥k. Consequently

    D ≤ (k(7−k)/6)^3 ≤ 8.

Cramer's rule puts all local probabilities on the 1/(DQ) grid. Since lcm(1,…,8)=840 and starting shifts are multiples of 1/Q, the common circle can be sampled on 840Q equally spaced points. No rounding of a probability is needed.

Even for a shorter batch of M equally spaced points the count of upward roundings of any one site differs from M times its probability by less than three. Its occupied arcs form at most three runs around a circle of at most seven local choices, each contributing error strictly below one. Constant bits have zero error. For each group total the corresponding bound is strictly below one by the single larger-total interval. A uniform random starting shift retains exact expectations for every M.

### TWO-169 | The shortest exact cycle costs nothing extra

Write Q for the least common denominator of all rational site targets. **Exactly Q equally weighted schedules suffice at the best possible unbiased error.** Any exact repeating schedule needs a multiple of Q draws by counting a site's occurrences. So neither exact totals nor optimal accuracy extends the shortest possible cycle. This resolves TWO-168 and sharpens TWO-167.

More generally prescribe any closed interval for each bin in the three views, allowing asymmetric or unequal tolerances. Retain the adjacent site and fractional-group rounding rules and an integral grand total. Whenever a distribution on permitted schedules realizes the target means, Q equally weighted draws suffice. At most N different schedules are needed, as in TWO-166.

**Reduction.** Subtract site floors and pad the group to a TWO-18 template of six sites. For now permit any binary vector with weight k or k+1 and restrict each bin by an integer interval (round endpoints inward). Singletons, padded zeros, fixed sites and a required single weight can be imposed last. They are faces, since a bit equal to zero or one and either extremal weight attain linear bounds. Complementing all bits interchanges k and 5−k and sends bin intervals to bin intervals. Thus k=0,1,2 suffice.

**Finite theorem.** The convex hull of each nonempty set so obtained has a triangulation into simplices of lattice index one in their own affine spans. The proof is by exhaustive integer arithmetic. Run in order

    python3 boxsets.py
    python3 placing.py
    python3 reorder.py

The retained outputs are boxsets.txt, placing.txt and reorder.txt. Each template's site order is fixed in minors.py and certificate.py. A schedule is a six-bit integer with the first site most significant. A set is a bit mask with that schedule number as bit position. For each k, boxsets.py starts with all schedules of the two allowed weights. For each nonsingleton bin it intersects every surviving set with every interval of possible bin sums and deduplicates. The output lists distinct nonempty sets pooled over k and their size frequencies.

| Template | Sets | Index-one simplices counted across sets | Coordinate order from low bit up |
|---|---:|---:|---|
| Rectangle | 12112 | 114893 | 012345 |
| Lower-left cross | 6998 | 79981 | 012345 |
| Upper-left cross | 12476 | 145815 | 012543 |

**How to verify the triangulations.** In placing.py, append a leading one at bit six to each vertex. The routine place inserts vertices in increasing numerical order, keeping a maximal independent set of coordinate columns C including the one column. For a dimension increase, some additional column gives a nonzero determinant on the first simplex plus the new vertex. Cone every simplex to that vertex. Otherwise projection to C is injective on the homogeneous span, so determinant signs there suffice. A new binary vertex is outside the previous hull, since no other binary points can average to it. Keep the existing triangulation and cone the visible boundary simplices to the new vertex. This covers the enlarged hull by following rays from the new vertex to their first contact with the old hull, with tangent directions included by closure. Interiors are disjoint by the same first-contact rule. Boundary simplices are precisely the ridges incident to only one maximal simplex, maintained by toggling. Visibility compares the signs obtained by appending the incident opposite vertex and the new point to the same ridge. The parity factor in orient moves the appended row back from sorted order. det uses integer cofactor expansion.

For each resulting simplex the function index takes the gcd of all maximal absolute minors containing the one column. A gcd of one suffices directly. Express the target with appended one in simplex barycentric coordinates. Multiplying by Q gives an integer vector. By Cramer's rule each nonzero minor times each scaled coefficient is integral. Bézout's identity therefore makes every scaled coefficient integral. Face constraints omitted earlier hold on every positive-weight vertex because their averages attain the required extrema. In particular the proof covers groups smaller than six and fixed integral group sums. Finally all local weights and starting shifts of TWO-162 are multiples of 1/Q. Sampling the common circle at j/Q for 0≤j<Q gives the promised cycle. Affine independence also gives TWO-166's support bound.

### TWO-170 | An ordering that almost worked

With unpermuted bits the upper-left cross gives 20 index-two simplices in 20 sets, involving four distinct simplices. This obstructs that triangulation certificate. reorder.py tries permutations in lexicographic order, mapping new bit i to old bit p[i]. The first five attempts give 20,20,26,26,20 index-two occurrences. Swapping positions three and five succeeds, as recorded in the final row of reorder.txt.

### TWO-171 | Generate a shortest cycle

Run `python3 cycle.py`. For a target map p, `cycle.mix(p)` computes the separate optimal tolerances by TWO-164 and places the permitted vertices, trying bit orders and complements until it finds a simplex whose weights are integral multiples of the reciprocal local denominator. This search terminates by TWO-169. Omitting fixed padded bits amounts to restricting the placing order to a face, since the only vertices that can cover a face lie on it. Equivalently, the placing construction restricted to a supporting face inserts its vertices in the induced order. In the cone step a new point outside the face adds no face points. A new point on the face extends its triangulation by the same visible-boundary rule within that face.

cycle.txt gives a,b,case,optimum,number of intervals,Q. All nine costs agree with unbiased.txt. At (3,2) the limiting example needs exactly 1000 draws and only five distinct schedule intervals. The random (5,2) case needs 75576 draws and uses 137 intervals. To replay, repeat each returned schedule Q times its weight, an integer. The implementation checks the means, totals, errors and grid membership without expanding the cycle.

## Ordering schedules for systematic sampling

### TWO-172 | A shortest cycle with at most two runs per site

Take the setting of TWO-169, including arbitrary feasible bin intervals. Arrange the Q draws on a circle. It is possible to put all upward roundings of each site into **at most two circular runs**, simultaneously across all sites. Each group's larger total takes just one arc. For any bin its integer count makes at most three units of upward movement over the entire circle. These bounds are independent of Q.

Consequently a smaller batch of M evenly spaced readings from the unit circle (with an arbitrary common starting phase) has cumulative absolute errors strictly below **two per site, three per bin and one per group** relative to M times the targets. Use the schedule at index floor(Q times phase) after reducing each phase modulo one. A uniform random starting phase preserves all means. This is a systematic sample, with no prefix requirement on the original ordering. For M dividing Q one can simply read every Q/M-th schedule.

**Proof.** Within a local simplex order the vertices cyclically with larger totals consecutive. For any integer column v define V as the sum of positive increments around the cycle. For a bit, V counts circular runs of ones unless constant. For a general column split it into indicators of being at least each successive integer level above its minimum. Their run counts add to V since each upward jump starts exactly as many level runs as its height. On any single half-open arc a grid of M points misses its expected count by strictly less than one, by rounding the endpoints with ceilings. Adding the errors gives the claim once V is bounded.

runs.py enumerates the distinct maximal simplices in the triangulations used in TWO-169. It undoes the upper-left bit swap before reading bin values. For each simplex the code orders vertices by total, then tries the permutations within the two blocks, dropping rotations or reversals where applicable. It minimizes first maximum site V and then maximum nonsingleton bin V, stopping early if both are at most one. The counts in runs.txt record the returned pairs and one mask per pair. The rectangle, lower-left and upper-left templates contribute 21548, 12618 and 16443 distinct simplices respectively. In every case a pair at most (2,3) componentwise is found.

Deleting zero-weight vertices can only decrease V by the triangle inequality for positive parts. Complementation preserves V because total rises equal total falls. Expanding each vertex to a constant interval of its required length preserves V too. Rotate each local ordering so the high block starts first, and couple the groups by TWO-162. Different groups have disjoint bins. Hence all the local bounds hold on the same global circle. To reproduce this construction use the specified template orders of TWO-169 and keep the successful permutation in runs.py. The simpler cycle.py accepts any successful simplex and ordering, so its output alone need not satisfy these extra run bounds.

### TWO-173 | Why a single arc is impossible

run_witness.py looks for allowed sets already forming a simplex and requiring two site runs when totals are grouped. run_witness.txt records examples for all three templates. The four-vertex example on the upper-left cross occurs at (8,3) centered at (13/73,−14/73). Label the west, south, center, north, east and northwest sites a,b,c,d,e,f respectively. Use binary counts, require total two or three and prescribe the following bin intervals.

    a+f = d+f = c+f = 1
    a+b ≤ 1,   d+e ≤ 1.

When f=0 we must have acd. When f=1 we obtain ef, bf or bef. Take the mean of these four choices with equal weights. These are the only possible frequencies, since a fixes the weight on acd and the means of b,e and normalization determine the rest. Complete the grand total to three by putting target 1/2 on one other group's site and zero elsewhere. That site must rise precisely on ef and bf.

In a shortest cycle each choice occurs once. For e to form a single run, bef must neighbor ef. For b it must neighbor bf. For the completion site to form a single run, its complement must also form one, so bef must neighbor acd. A point on a circle of four draws has only two neighbors. Thus two runs are sharp for the interval version. Moreover some half-frequency site then occupies opposite positions, so two evenly spaced draws can err by one. This rules out a strict one-count bound in that setting.

### TWO-174 | Computing a whole batch without replaying the draws

Run `python3 batch.py`. The function mix adds an ordering search to cycle.py, retaining only simplices admitting the variation bounds of TWO-172. The high block comes first. The routine batch(out,M,phase) returns the cumulative site counts of M systematic readings. For an interval [l,r) of the weighted list and initial phase s, there are exactly

    ceil(M(r−s)) − ceil(M(l−s))

readings inside, by counting integer translates of the grid on the line. Thus even for enormous M the program needs only two ceilings per interval plus the weighted additions. With the explicit joint schedule list this costs O(N²) arithmetic operations, with operand lengths depending on M and the input denominators.

batch.txt gives a,b,case,cost,intervals,Q, then maximum positive variations for sites, bins and groups, then respective largest absolute batch errors. Each case uses sizes 1,2,3,5,8,13,21,34,55,89 and 10^20+1 and starting phases 0,1/7,7/11. Across 297 batches all grand totals are exact and the three strict bounds hold. The first assembly (TWO-177) failed at import because a Fraction default preceded the import (batch_head). Moving that import ahead of the definition fixed it before testing.

### TWO-175 | Two runs are sharp even for the optimum common tolerance

Use the same (8,3) cross and site labels as TWO-173. Require local means equal to the average of

    cd,   bef,   ac,   acd.

Use one site elsewhere of target 1/2, completing the total to three. All other sites have zero targets. Each choice can be used once in four draws, with the completion site on for cd and ac. The optimal absolute bin error is **3/4**. Indeed the singleton b has mean 1/4 and must rise. The four displayed choices all meet this tolerance in every bin.

Conversely at this tolerance d+f and d+e are identically one, a+f, c+f and a+b are at most one, and b+c+d and a+c+e are between one and two. If d=0 then e=f=1, a=c=0 and b=1. If d=1 then e=f=0 and a+c≥1. Either a or c then forces b=0. This gives exactly the four choices. Their probabilities are fixed by the means of b,a,d and normalization. In a shortest cycle acd would need cd adjacent for d, ac adjacent for a, and bef adjacent for the complement of the completion bit. Thus two runs are necessary even for optimal unbiased scheduling with a common error objective. Two equally spaced readings can again err by one at a site.

forced.py searches template sets forming simplices that need two runs. It tests equal weights first, then up to fifty seed-115 integer weight vectors on each such simplex. It accepts when every other binary choice compatible with fixed bits and adjacent totals costs strictly more. forced.txt gives the first witnesses for the three templates in the order of minors.py, encoded as schedule numbers, weights, denominator and scaled largest included and smallest excluded errors. The last row is the example proved above.

### TWO-176 | Three units of bin movement can be necessary

For prescribed intervals as in TWO-169, use the rectangle in the order of certificate.py, labeling sites a through f. Require each of a+b, c+d, e+f, b+c and d+e to equal one. These consecutive pairs force alternating bits, hence ace or bdf. At equal weights the total is three and the row ace moves from zero to three. This proves sharpness of the bin variation bound under arbitrary intervals. More generally give ace probability 1/Q and bdf the rest, with Q≥2. A single draw of ace then incurs error 3−3/Q, proving the corresponding batch supremum of three. A full rectangle is available at (5,2) by TWO-140. This construction uses the same alternating constraints as a path of consecutive pairs. The two-vertex example in runs.txt with mask 2098176 instead omits a from ace and has varying totals.

### TWO-178 | A single arc is exactly what subunit error requires

This law applies to **any** binary circular record of length Q. A site stays strictly within one count of its expected total for every equally spaced batch size M and starting phase if and only if its occupied slots form a single circular interval, including empty and full. The converse to the elementary interval bound emerges by measuring the mean square over all grid sizes.

Let z_i be the bits, a their sum, D_i=z_i−z_{i−1} with indices modulo Q, and g=gcd(a,Q). Partition the unit circle into Q half-open slots. Read at s+j/M modulo one for 0≤j<M. Write E for their sum minus Ma/Q. Average over M uniformly from 1 through Q and s uniformly on the circle. For each divisor d of Q set

    R_d = Σ_{r mod d} (Σ_{i≡r mod d} D_i)²,
    J₂(d) = d² ∏_{p prime dividing d} (1−1/p²).

Then

    mean(E²) = Σ_{d|Q} J₂(d) R_d / (12 Q²)
             ≥ (1−g²/Q²)/6 + J₂(Q)(R_Q−2)/(12 Q²)

for a nonconstant record. Here R_Q is twice the number of occupied runs. The identity also holds for arbitrary real slot values with their corresponding jumps and sum. The inequality uses integral slots with 0<a<Q.

**Proof.** Use the interval count of TWO-174 and telescope at the jumps. Up to a common sign E is the sum of D_i times the centered periodic function h(t)=ceil(t)−t−1/2 at t=Mi/Q−Ms. Values at discontinuities have measure zero. The correlation integral of h(t)h(t+x) over a period is 1/12−x(1−x)/2 for 0≤x≤1, by integrating on the two intervals separated by 1−x. For indices i,j the shift M(i−j)/Q ranges uniformly over a grid of size L=Q/gcd(i−j,Q). Summing the quadratic over 0,1/L,…,(L−1)/L gives 1/(12L²). Consequently the coefficient of D_i D_j in the ordered double sum is gcd(i−j,Q)²/(12Q²).

Expanding n² as the sum of J₂(d) over divisors d of n gives the stated formula by grouping residues. This divisor identity follows by telescoping prime powers and multiplying. Each residue vector sums to zero and has first moment congruent to −a modulo d by shifting indices in Σ iD_i. Hence when d does not divide a it has at least one positive and one negative integer entry, giving R_d≥2. The sum of J₂ over these divisors is Q²−g². Keep the additional contribution at d=Q to obtain the inequality.

For a single occupied interval the two jumps cancel modulo every divisor of a and remain distinct otherwise. Thus its mean square equals (1−g²/Q²)/6. At each M the mean over phase is Ma/Q for the uncentered count. If the error is strictly below one everywhere, the only possible values are the adjacent integers, with probabilities fixed by this mean. Thus the mean square must coincide with the interval case. Since J₂(Q)>0, any second run rules this out. Conversely an interval works for every M and phase by the two-ceiling formula.

The proof also gives a quantitative penalty. Each extra run adds at least J₂(Q)/(6Q²) to the minimum mean square. At prime Q the only contributing divisor is Q, so the mean square is exactly the single-interval value times the number of runs. More generally if all proper-divisor residue vectors vanish, the first moment forces every proper divisor to divide a, and the same proportionality follows.

### TWO-179 | The finite search that suggested the converse

arc.py enumerates every subset of size 1 through floor(Q/2) for Q=2 through 17. arc.txt lists Q,a,gcd,number passing and first passing noninterval or a dash. Each row has exactly Q successes and no noninterval. For each M the program counts how many occupied indices i have Mi modulo Q inside each cyclic window of M residues. This equals a grid count as phase varies, since a sample belongs to slot i when its scaled phase lies in the half-open arc from Mi/Q to M(i+1)/Q modulo one. The windows can be taken with either endpoint convention by shifting the integer start. For Q−M the windows are complements up to reflection and translation, so testing through half the period suffices. The theorem above proves the observation for every Q.

### TWO-180 | One arrangement minimizes mean-square loss at every batch size

Return to the (8,3) cross of TWO-175. Write A,B,C,D for cd, bef, ac, acd with the same completion rule. Give these labels arbitrary positive integer multiplicities n_A,…,n_D summing to Q. For any fixed batch size M average the **sum of squared site errors** over a uniform initial phase. Set

    v_M(t) = {Mt/Q}(1−{Mt/Q})

using fractional parts. The minimum over circular arrangements is exactly

    Σ_i v_M(n_i) + v_M(n_A+n_D) + 3 v_M(n_B).

A single order attains this for **every** M. The simultaneous optimizers are precisely those putting each label in one contiguous block, with A and D neighboring. This is also the complete class minimizing the average over M=1 through Q. For this average replace v_M(t) by (1−gcd(t,Q)²/Q²)/6.

**Reason.** Write e_i for label count errors on one sample. Their sum vanishes. The three site readings a,d,completion are pair sums for the three different partitions into two pairs. Their squared errors add to

    (e_C+e_D)² + (e_A+e_D)² + (e_B+e_D)² = Σ_i e_i².

The remaining sites f and b,c,e add respectively the squared error for A+D and three copies of that for B, since complements preserve squared errors. Every count on the right is an integer with known expectation. Its minimum variance is v_M by rounding to neighboring integers (the product of the two integer deviations from floor and ceiling is nonnegative). Consecutive blocks with A next to D realize each bound. Conversely equality averaged over M forces every term to be individually optimal. TWO-178 forces each label and the union A+D to be single intervals. This proves necessity too.

The calculation (TWO-182) gives an ordering rule for another class of measurement problems. For any finite list of equally distant distinct measurement vectors in Euclidean space at common distance ρ, the squared norm of their linear combination with zero-sum coefficients e_i equals (ρ²/2)Σ e_i². Expand the double sum of e_i e_j times squared distances to see it. Thus contiguous label blocks simultaneously minimize total squared loss at every size for such measurements. Extra readings of unions can be included whenever those unions fit as circular intervals in some block order. This explains why the three pair readings can be optimized jointly even though they cannot all be individually optimal.

### TWO-181 | Two counts are sharp among mean-square optimal cycles

The ceiling of TWO-172 is sharp for the four-choice family when minimizing mean-square site loss as in TWO-180. It is possible to make **every** such optimal cycle incur a site error arbitrarily close to two for some grid and phase, even with the optimal common bin tolerance on individual draws.

Take an even integer L≥64 and Q=4L³. Add the following perturbations to four equal block lengths L³, in A,B,C,D order.

    1, L, L², −1−L−L²

The site b has multiplicity L³+L and the label A multiplicity L³+1. From the sites one recovers B from b, then D from a+d−(Q−B) in count units, then A from d−D. Thus Q is minimal since L³+1 is coprime to 4L³. Each displayed schedule of TWO-175 still fits strictly below one bin error. The perturbation changes the mean of each binary site or bin of range at most one on the four choices by at most (1+L+L²)/Q. All bin ranges on these choices are at most one. Any error strictly below one forces the same four choices by the integer bin intervals in TWO-175. Their multiplicities are uniquely determined, hence every feasible arrangement of these choices is optimal for the common one-draw tolerance.

In any simultaneous mean-square optimum A touches D. The block opposite A is B or C. In the first case site a alternates off and on over the four blocks, and in the second the completion site does so. For this alternating bit choose three digits u_A,u_B,u_C, each 8 for an occupied block and L−8 otherwise. Set

    M = 4(u_A L² + u_B L + u_C).

The fractional parts of M n_i/Q for the first three blocks are the successive base-L tails beginning with the corresponding digits. After subtracting a nearby integer, each length in grid units is therefore +8/L or −8/L according to occupation, plus a remainder in [0,1/L). For D take the negative sum of those signed residuals. Since two blocks are occupied, all four signed residuals are their prescribed ±8/L plus corrections summing to zero, with total positive correction less than 3/L.

Start the circle at the beginning of an occupied block. Modulo one grid unit, the two occupied starts have representatives within 3/L of zero and their ends within 3/L of 8/L. At offset 4/L in grid units both occupied blocks therefore receive one point more than their integer parts. Their residuals sum to less than 20/L, giving a site error greater than 2−20/L. No site exceeds the strict two-count bound because every site is a union of at most two blocks or a complement of one block.

batch_opt.py checks all four oriented optimal block orders starting at A for each of five even L. batch_opt.txt lists L,Q,minimum averaged loss, smallest across those four orders of the exhibited maximum phase error, and its decimal. At L=4096 the error reaches at least 1.995850086. The proof concerns the mean-square optimum. The best worst-case error allowing a larger mean square remains open (TWO-183).

## How close a batch error can come to two counts

### TWO-184 | Even splitting a block cannot improve the two-run ceiling

For the family in TWO-181 let L tend to infinity through even integers. Require only a shortest cycle attaining the optimal common bin tolerance, at most two circular runs of upward rounding per site and one per group as in TWO-172. **The least possible worst absolute site error over systematic batches tends to two.** No mean-square objective is needed here. By TWO-178 the group condition is equivalent to strict subunit systematic group errors. The site run restriction is separate.

**Transitions.** The high-total group choices B,D form one arc and the low choices A,C the other. There are two seams. Within either arc each change switches both bits a and d. At a seam exactly one of a,d changes. Each bit changes at most four times, hence there are at most three internal changes. There are at least two because all four labels occur. With two, there are four blocks and at least one of the three pair readings a,d,completion alternates. The digit construction of TWO-181 works for any such partition by assigning 8 to occupied labels and L−8 to the rest.

With three internal changes there are five blocks. Both a and d must switch four times, each at its own seam and all three internal points. In one arc two internal points enclose an entire label. The jumps of a,d there either agree at both points or disagree at both points. At the third internal point their relative sign is reversed, because changes A↔C switch the two bits oppositely and B↔D switch them together.

**Passing to limiting phases.** Suppose a fixed positive improvement below two occurs along an infinite subsequence. Keep one five-block pattern and let x be the vector of the five boundary positions, in turns, varying along the subsequence. Take a further diagonal subsequence on which, for every integer vector k, the condition k·x integral is eventually always true or eventually always false. Let Λ consist of the eventually true vectors and let V be their real orthogonal complement.

We need this elementary phase fact. Any open neighborhood modulo one of any y in V contains Mx modulo one for some 1≤M≤Q for every sufficiently late member of the subsequence. Indeed the average of exp(2πi k·Mx) over those M is the indicator of k·x integral by the finite geometric sum. For an explicit test take the product in five coordinates of

    ((1+cos(2π(t−y_j)))/2)^n.

Its Fourier coefficients before translation are nonnegative by expansion. For fixed n the eventual average on Mx includes exactly the frequencies in Λ, all with translation factor one. It is therefore at least the constant coefficient, at least (2n+1)^(−5) since the central binomial coefficient is largest in each normalized row. Outside any fixed neighborhood of y the product is at most c^n with c<1. Choosing n sufficiently large proves the fact.

The three vectors of coefficients expressing the lengths of A,B,C as differences of endpoints, adding pieces when split and ignoring integer turns, are linearly independent modulo the real span of Λ. Indeed any dependence would give a rational one by rational elimination, and clearing denominators would give a nonzero integer combination of those lengths eventually integral. Their formulas 1/4+(1,L,L²)/(4L³) preclude this by taking limits and then comparing polynomial coefficients. All three coefficient vectors have coordinate sum zero. Thus the intersection of span Λ with the four-dimensional zero-sum space has dimension at most one.

**Separation.** Regard each endpoint as the linear functional y↦y_j on V. For either bit, if the segment joining its two upward endpoints is disjoint from the segment joining its two downward endpoints, some y in V gives both starts strictly smaller values than both ends. This follows by projecting onto the difference of nearest points of two disjoint compact convex sets. Scale y as small as desired. By the phase fact the four scaled endpoint phases Mx can be lifted very close to zero with both starts below both ends. Choosing the grid offset between them in grid units gives one excess per occupied interval up to the arbitrarily small differences of endpoint phases, contradicting the assumed improvement. Thus for **each** bit the two segments meet.

An intersection gives a nonzero relation in span Λ with coefficients summing to zero, nonnegative on the starts, nonpositive on the ends, and zero off the four jumps. The two relations must be proportional by the dimension bound. Since the seams differ, both relations vanish at both seams. Proportionality can use only points with one fixed relative jump sign. A single point cannot support a zero-sum relation. Therefore the relation uses just the two internal points enclosing an entire label and makes their endpoint functionals equal. Their difference would put that label length in span Λ, impossible by independence (D is one minus the other three). This contradiction proves the limit. The proof gives no numerical rate for five blocks.

### TWO-185 | The group restriction can also be dropped

TWO-184 holds assuming only **at most two runs per site**, with no run constraint on the groups. In fact only the three sites a,d and completion need that condition for the lower bound. The upper construction is unchanged.

These three bits distinguish the four labels by the three partitions into pairs. Any two labels differ in exactly two bits. If there are t blocks on the circle each such bit switches either twice or four times, and altogether they switch 2t times. Thus 4≤t≤6. At t=4 use the digit construction. At t=5 one bit switches twice. Calling its two sides high and low, the other two bits have the same relative-sign and seam structure used in TWO-184. The proof there applies after relabeling, since any three label lengths are independent modulo eventual integral relations. In detail, within a side the two remaining bits change together, with their relative jump sign reversed on the other side. At a seam only one of the two changes.

Suppose t=6 along a subsequence improving the bound by a fixed amount. Apply the phase argument of TWO-184 in six coordinates, with exponent −6 instead of −5 in the constant coefficient bound. Write W for the intersection of span Λ with the zero-sum space. Then dim W≤2, since the three independent lengths survive in the five-dimensional zero-sum space. Each of the three bits has four jumps. It therefore gives a nonzero relation in W, supported on those jumps, with coefficient signs agreeing with the jumps wherever nonzero. This follows from intersection of the two endpoint segments as before. The three relations must be dependent.

Make a graph with the four labels as vertices and each transition as an edge, retaining repetitions. For each partition exactly two edges do not cross it, so each complementary pair of edge types, such as AB and CD, has total multiplicity two. The degrees are positive and even. Hence the graph is either a doubled star or a four-cycle with one diagonal doubled. Indeed the degrees are 6,2,2,2 or 4,4,2,2. In the second case the two degree-four vertices must share at least two edges, hence exactly two. The degree-two vertices cannot be joined to each other. The remaining four edges form a four-cycle, since double attachments would force complementary edge types both doubled.

If two relations are proportional, they use only edges changing both bits with one fixed relative sign. This specifies one unordered edge type. To have coefficient sum zero both copies of a doubled edge must occur in opposite directions, and the two endpoint functionals must be equal on V. In the star this would annihilate a leaf label length, impossible. For the diagonal, erase the two coincident opposite jumps in the projected endpoint calculation. This leaves four projected endpoints whose zero-sum differences span dimension at least three, since the three label lengths are unchanged as functionals. Indeed their coefficients at a transition are the outgoing and incoming label indicators with opposite signs. Thus the four remaining endpoints are affinely independent. The bit unchanged across the diagonal switches on all four remaining edges. Its required segment intersection contradicts affine independence.

Otherwise a dependence uses all three relations with nonzero multipliers. Flip the bit signs according to those multipliers so the dependence has positive coefficients. Each edge used must now have two opposite bit jumps, since only two bits change. This confines the used edges to a triangle. To see it, the four three-bit words have common parity and are distinct. After any flips they consist of one exceptional word of weight zero or three and three others of the same weight. Only transitions between equal weights change bits oppositely.

For each of the three triangle vertices, one bit separates it from the other two within the triangle. That bit's relation requires at least two incident edges within the triangle. In a doubled star any possible such triangle contains a leaf whose only edges are the two copies to the center. In the four-cycle with doubled diagonal a triangle meeting the requirement must contain both diagonal vertices and a degree-two vertex. In either case the degree-two vertex's separating bit has a relation supported on its only two transitions. Their functionals are therefore equal, annihilating the length of that label. This final contradiction proves the extension.

### TWO-186 | Unrestricted search reduces to a bounded number of blocks

A candidate for beating two by a fixed margin cannot keep adding runs as its period grows. Here is an explicit version using prime periods. Take primes Q tending to infinity, put L=floor((Q/4)^(1/3)), and use counts

    n_A=floor(Q/4)+1,    n_B=floor(Q/4)+L,    n_C=floor(Q/4)+L²,

with n_D the remainder. For sufficiently large Q, the one-draw optimum again forces precisely the four choices, by the same strict unit bounds as TWO-181. The period is minimal because Q is prime and b has nonintegral mean. The three fractions tend to 1/4 with no nonzero fixed integer combination eventually integral, even on a subsequence. Indeed pass to a fixed residue Q modulo four. After subtracting the limiting integer and multiplying by Q the coefficients of L² and L must vanish, then the remaining coefficient is multiplied by 1−(Q mod 4)/4, which is nonzero.

Suppose the worst absolute systematic site discrepancy is at most 2−δ for fixed 0<δ<1 along arbitrarily large such Q. Consider one of the three pair readings a,d,completion. At a given M let r be the fractional part of its expected count. Errors lie in [−1−r,2−r] since they differ from −r by integers. Their mean is zero. Hence their variance is at most (1+r)(2−r)=2+r(1−r) by the nonnegativity of the product of distances from the endpoints. For 0<r<δ the upper endpoint is forbidden, so the bound improves to (1+r)(1−r), saving at least one. The fractions r over M=1 through Q permute the Q-point grid. Averaging, the mean square is at most

    2 + (1−1/Q²)/6 − (ceil(δQ)−1)/Q.

By TWO-178 this is at least the number of runs times (1−1/Q²)/6, with equality in that latter comparison. Thus each of the three readings has at most twelve runs for sufficiently large Q. Each label transition changes two readings, so there are **at most 36 blocks**. A fixed improvement also requires at least six blocks, as follows.

For four blocks the phase fact of TWO-184 puts three independent endpoint differences at arbitrary nearby phases, so the alternating bit reaches errors approaching two. For five or six blocks the number of runs of a single pair reading is at most floor(t/2). If t=5 all have at most two and TWO-185 applies directly via the same phase argument. For t=6 one additional possibility is run counts 3,2,1 or 3,1,2 up to permutation. In that case one bit alternates at every transition. Each other bit changes only on its own disjoint subset of those transitions, since exactly two bits change each time.

In particular six blocks with two runs each are excluded by the six-coordinate argument of TWO-185. The residual range 6 through 36 is a necessary condition, with the six-block case restricted to the 3,2,1 pattern. The reduction concerns prime-period targets above. It does not assume that such a fixed improvement exists.

### TWO-187 | Two collinear triples rule out the sixth block

The necessary range in TWO-186 improves to **7 through 36**. The following obstruction also applies to any three-run bit whose six projected transition points span at least three affine dimensions along the prime-period subsequence.

Use the phase space V of TWO-184 with as many coordinates as there are blocks. Its endpoint functionals are all distinct. Indeed equality of two functionals puts the corresponding coordinate difference in span Λ. Some fixed nonzero integer multiple would lie in Λ by rational elimination. A sufficiently large prime Q cannot divide that multiplier and the two slots are different. In the six-block case the six points affinely span at least three dimensions because the three label lengths are independent modulo span Λ.

For any one bit call its upward endpoints positive and its downward endpoints negative. Every open affine half-space whose boundary avoids the points must have signed sum of magnitude at most one. Otherwise choose the defining linear functional as a phase direction, scale toward zero, and place the grid offset at the correspondingly scaled threshold. The jump formula in TWO-178 then tends in absolute value to that signed sum. The phase fact realizes arbitrarily close approximations along the subsequence, contradicting a fixed improvement. In particular **each segment joining two same-sign points must meet the convex hull of the opposite points**, by strict separation of disjoint compact convex sets.

For a three-run bit there are three points of each sign. At least one positive point lies in the negative convex hull. To see this, quotient by the affine span of the negatives, taking that span to zero. Some positive has nonzero image by dimension. Every two positive images have zero on their joining segment. Thus at most two are nonzero, since any two nonzero images must be opposite in direction. A positive with zero image joined to one with nonzero image can meet the negative convex hull only at the former endpoint. Reverse signs to obtain a nonextreme negative as well.

Consequently there are at most four extreme points and at least four by dimension. They form a tetrahedron, two of each sign. The edge joining the positive vertices must meet the negative hull, and as an exposed edge it must contain a negative point. Similarly the opposite edge contains a positive point. Thus the six endpoints lie on two opposite edges as triples with sign patterns +−+ and −+−.

This arrangement violates the full phase condition even though it passes the small-phase half-space test. Use V plus the constant direction, since a common translation of all phases is freely supplied by the grid offset. The affine relations among endpoints do not change in this enlarged space. The four extreme endpoint functionals there are linearly independent since they are affinely independent and take the common value one on the constant vector.

Assign both outer points of the +−+ triple phases just above integers. The middle is an affine combination with interior coefficient λ strictly between zero and one. By choosing the integer difference of the outer phases to be 1 or −1, its fractional part can approach max(λ,1−λ)≥1/2. In the centered sawtooth of TWO-178 this triple contributes arbitrarily close to at least one. For the −+− triple negate the construction with its own coefficient, so it too contributes at least one in the limit. The independent extreme values permit both prescriptions together. Keep the phases off all discontinuities and use TWO-184 to approximate them, with the common offset as above. The error can approach at least two. This rules out the alternating three-run bit of the last six-block case.

### TWO-188 | Seven blocks would require a special incidence

Under TWO-186, a seven-block fixed-improvement subsequence must have pair run counts 3,2,2 in some order. For the bit with three runs its six projected endpoints must lie on two distinct intersecting lines with three points each. The intersection must itself be one of those points.

To prove this, note that the other possible counts 3,3,1 give two sets of six endpoints with five in common. Each set lies in an affine plane by TWO-187. Together they span at least three dimensions. Thus the common five lie on a line and each of the two remaining points is off that line. For each bit with one off-line point and an odd number of points on a line, the line signs must alternate. Indeed any prefix or suffix can be selected by an open half-space while including or excluding the off-line point at will. Its signed sum must therefore be zero or the negative of the off-line sign. Hence on the five common points the two bits have fixed relative sign. All five transitions are between the same two labels. The last two edges cannot include both remaining labels in a connected even-degree graph. This excludes 3,3,1.

For 3,2,2 write X for the sole transition shared by the two smaller bits, and Y,Z for the triples each shares with the large bit. These sizes follow since every transition changes two bits. The six points Y,Z lie in a plane and X outside, by the total dimension bound. Each smaller bit has four affinely dependent points by the segment intersection argument. Consequently Y and Z each lie on a line. Those lines are distinct by the total dimension bound. The two smaller bits have alternating signs on their respective triples. If the large bit also alternates on both triples, each triple uses one unordered label pair. Together with X this would give a connected graph on four labels with only three distinct edges, each of odd multiplicity. A tree has a leaf, contradicting even degrees.

Choose a triple where the large bit fails to alternate. Its positive and negative points can be strictly separated on that line, including the case of just one sign. Prescribe an affine phase on that line taking small positive values on positive points and small negative values on negative points. The centered sawtooth sum for this triple approaches 3/2. The full affine prescription is valid because endpoint functionals are evaluated on V with the free offset as in TWO-187. For parallel lines the constant on the second line can be adjusted independently. The common slope tends to zero, so one can choose the sign of a dominant small constant there to obtain at least another 1/2 in the limit since three signs sum to an odd number.

For intersecting lines, if no second-triple point is at the intersection, retain the prescribed value at the intersection and choose the second slope tending to zero more slowly than the entire first prescription. The second triple then contributes an odd multiple of 1/2 in the limit, with sign reversible by reversing that slope. Again the two-count threshold is reached. Thus the second triple must include the intersection. In particular only one of the two triples can fail to alternate for the large bit. This is a necessary incidence, leaving the intersection case open.

### TWO-189 | The offset at the intersection closes the seven-block case

In TWO-188 let the alternating second triple have signs +−+, reversing the entire bit if needed. Prescribe the small separating phases on the first triple as before, choosing their value x at the intersection nonzero by a small translation preserving all strict signs. The second triple can always contribute another 1/2 in the limit.

* For x positive make its phases constant x.
* For x negative and the intersection at the middle point, choose a slope tending to zero more slowly than x so the outer points receive opposite signs. Their contributions cancel in the limit and the middle contributes 1/2.
* For x negative and the intersection at an outer point, choose the slope so the phase crosses zero strictly between the middle and the other outer point. The three phase signs starting from the intersection are −,−,+. Against +,−,+ this gives 1/2 in the limit.

All assigned phases extend to an affine functional on the two intersecting lines because the values agree at the intersection. This contradicts the fixed improvement. Thus the necessary block range is now **8 through 36**. The diagnostic phase_grid.py (TWO-190) scanned phases with denominator 60, first-triple coordinates −4≤p<q<r≤5 with p nonzero and q positive, signs −−+, and second-triple coordinates 0<s<t≤5 with the intersection at zero and signs +−+. phase_grid.txt is empty because no first triple gave a best-over-second-triples maximum below 1.9 on that grid. This prompted the exact offset check above.

## Exact solutions with a few rare choices

### TWO-191 | An exact minimax law without any run restrictions

The unrestricted universal lower bound in TWO-183 improves from one to **4/3**. In fact take the four labels of TWO-180 with multiplicities

    A=1, B=1, C=1, D=Q−3,    Q≥12.

Among shortest cycles attaining the optimal common single-draw tolerance, the minimum worst absolute site error over **all** systematic sizes and phases is exactly

    2 − 2(floor(Q/3)+1)/Q.

Every one-draw bin across the four choices has range at most one, so all four choices fit strictly below one for these positive weights. Conversely as in TWO-181 this forces precisely those choices. The singleton b fixes B and the other counts follow from a,d. In particular Q is the least denominator. Among the three pair readings, up to taking complements, are all three pairs of rare slots. The remaining readings are duplicates, complements, constant or singletons.

Place two rare slots at cyclic distance d, 1≤d≤Q/2. For 1≤M≤Q/2 some grid sees both if and only if

    min(Md mod Q, −Md mod Q) < M.

Indeed in scaled phase each slot is a half-open arc of length M/Q, and their origins differ by Md/Q modulo one. Seeing both gives error 2−2M/Q. All other outcomes have error at most one. It suffices to use these sizes, because adding Q contributes the exact whole cycle, and at Q−M the window counts of TWO-179 are complements of size-M counts after reflection of the residue window.

At least one pair is nonadjacent. For every 2≤d≤Q/2 some M≤K=floor(Q/3)+1 satisfies the display. This amounts to finding a fraction of denominator at most K strictly between (d−1)/Q and (d+1)/Q. If d/Q≤1/K use 1/K, since 1/K<3/Q. Otherwise bracket d/Q by consecutive reduced fractions of denominator at most K, using an exact hit immediately. Both denominators are at least two in this interior range. The gap is at most 1/(2(K−1))<2/Q, so a nearest endpoint works. For the gap bound, adjacent fractions have determinant one and denominator sum exceeding K. This follows by induction starting at 0/1 and 1/1, since between determinant-one neighbors every interior reduced vector is a positive integer combination of the two, and the first new denominator is their sum at the mediant. Thus the denominator product is at least 2(K−1).

Place the three rare slots consecutively. Two pairs are intervals, and the distance-two pair first admits a double hit at M=K since 2M≥M and Q−2M<M exactly for M>Q/3. This proves optimality. The bound tends to 4/3 as Q grows. sparse_arc.py checks Q=12 through 500 across all nonadjacent distances. sparse_arc.txt gives Q, the largest first double-hit size and the resulting error numerator over Q.

### TWO-192 | Unequal rare counts raise the unrestricted bound to 7/5

Take A,B,C,D with counts 1,2,1,Q−4 for **odd Q≥101 with K odd**. The optimum worst systematic site error among shortest cycles attaining the common one-draw optimum is

    T = 2 − 3K/Q,     K=floor(Q/5)+1.

Hence the universal lower bound is at least 7/5. The denominator Q is minimal since b has count two. As in TWO-191, all choices are forced by subunit tolerance and any order is admissible. Up to complements and duplicates, the four site sets to consider are B, AC, AB and BC. The first two have size two and partition four distinct rare slots. The last two have size three.

**Upper bound.** Place A,C at 0,2 and B at 3,4. B and BC are intervals. AC costs at most 4/3 by the distance-two calculation. For AB and M≤Q/2 write x=M/Q. In scaled phase its three arcs begin at 0,3x,4x modulo one and have length x. The latter two are adjacent, so at most two hits occur. A double hit requires x>1/5. For x≥2/5 the last two arcs together run from 3x−1 to 5x−1, starting at or before x and reaching one. Hence a miss of all three costs less than 6/5. Single hits cost at most one. The reduction of other M is as in TWO-191.

**Distance bound.** For k=4 or 5 and N=floor(Q/k)+1, every integer distance k−1≤d≤Q/2 has a double hit for some M≤N. Use the open interval ((d−1)/Q,(d+1)/Q) of TWO-191. Below or at 1/N use 1/N since 1/N<k/Q. In the interior bracket by the same consecutive fractions. If both denominators are at least three, the gap is at most 1/(3(N−2))<2/Q. If one endpoint is 1/2 then either that endpoint is in the open interval or, by oddness, the distance to 1/2 is at least 3/(2Q). The preceding fraction is 1/(2u) below 1/2 with u the largest odd integer ≤N. If u=N−1, the gap may slightly exceed 5/(2Q), so this last case needs care for k=5.

For k=5 the stated K odd hypothesis gives u=N>Q/5. For k=4 one always has u≥floor(Q/4)>Q/5. Thus in both cases the gap is strictly below 5/(2Q) and the preceding fraction lies inside the open interval whenever the bracket uses 1/2 as upper endpoint and 1/2 itself misses. This proves the distance bound. For general odd Q≥101 one may use the smallest odd integer strictly above Q/5 instead of K in the k=5 lower-bound argument, losing at most 3/Q. We retain the exact theorem on the indicated subsequence.

**Lower bound.** Suppose a cycle costs strictly below T. B and AC must each have slot distance at most two by k=4, since otherwise their error reaches at least 2−2(floor(Q/4)+1)/Q>T. Each cross pair between B and AC has distance at most three by k=5, since that pair lies in one of the triples and two hits already cost at least T at M≤K. Hence the four slots are consecutive. Indeed lifting around one of them puts them in [−3,3] with ordinary diameter at most three.

On four consecutive slots the two pairs are either adjacent pairs or interlaced, since neither spans three. In each case one triple is congruent by translation and reflection to {0,2,3}. At M=(Q−1)/2, write x=M/Q. Its phase arcs cover [0,x) and the projection of [2x,4x) modulo one. The gap from 4x−1 to 2x has positive length and lies beyond x. Missing all three costs 3x>T, a contradiction.

**Finite exploration (TWO-193).** sparse4.py fixes A at zero by rotation and uses reflection for C. It enumerates the two positions of B, pruning on the two pair costs, and computes maxima and minima of window occupancy by aligning each endpoint to an occupied residue. sparse4.txt lists Q, error numerator over Q, decimal, C and the two B positions for ten odd periods 13 through 127. It found the same construction in all ten examples. The initial extension of the exact proof to all odd Q overlooked the parity of the last denominator next to 1/2. The proof above records precisely where the correction enters.

### TWO-194 | The parity exception disappears for four slots

The exact formula of TWO-192 holds for **every odd Q≥101**. The k=4 proof is unchanged. For k=5 and K even, u=K−1≥Q/5−1, so the gap at 1/2 is smaller than 7/(2Q). Thus only d=(Q−3)/2 can escape the distance argument, since the next larger separation from 1/2 is 5/(2Q). If even one cross pair has this exceptional distance, all four cross pairs have distances at least d−4>3 by the two within-pair bounds. They must therefore all have distance d. But on an odd circle two distinct slots cannot have two common neighbors at the same fixed positive distance d<Q/2. Their neighbor sets would coincide, and summing the two neighbor positions modulo Q gives twice the center, determining the center uniquely. This rules out the exception and completes the unrestricted odd-period proof.

### TWO-195 | Complete four-slot minimax law

For the counts 1,2,1,Q−4 in TWO-192 the exact minimum worst site error among shortest common-tolerance optimal cycles, with no run constraints, is

    [2Q−3(floor(Q/5)+1)] / Q

for **every Q≥5**, except the following six periods. Their numerators over Q are

| Q | 5 | 8 | 10 | 11 | 14 | 20 |
|---|---:|---:|---:|---:|---:|---:|
| numerator | 6 | 9 | 12 | 14 | 18 | 26 |

This extends TWO-194 and includes even denominators. In every case A's multiplicity one can be recovered by integer combinations of the site counts as in TWO-181, so Q really is the shortest period, including when B's multiplicity shares a divisor with Q.

**Uniform proof for Q≥46.** The upper construction in TWO-192 still applies since T≥7/5−3/Q>4/3. For k=4 or 5 use the same Farey bracket with N=floor(Q/k)+1. Interior gaps with both denominators at least three are at most 1/(3(N−2))<2/Q. The last gap below 1/2 is at most 1/(2(N−1))<3/Q. Thus the only possible escape when d≥k−1 is

    d = Q/2−1 for even Q,    d = (Q−3)/2 for odd Q.

Indeed distance from 1/2 smaller than 1/Q gives a hit there, and distance at least 2/Q gives a hit at the other endpoint of this last bracket. For k=4 a hit forces at least 2−2N/Q>T. For k=5 it forces at least T in a triple. Thus a strictly better arrangement requires all distances at most three apart from the single possible exceptional value. Within each pair the ordinary bound is two.

Call two slots close when their distance is at most three. On these four slots closeness is transitive since the exceptional distance exceeds six. At most two classes are possible. Indeed all far neighbors of one slot lie at the two exceptional positions within distance three of each other. A singleton against three is impossible because there are only two such positions. A split into two pairs would require each of the two near centers in one pair to have identical sets of far neighbors. As in TWO-194 doubling their positions would give equal residues. Distinct centers with this property must be antipodal, contradicting closeness. Hence all slots are close. The consecutive-slot proof in TWO-192 now uses M=floor((Q−1)/2), giving the same missed triple and 3M/Q>T.

**Small periods.** periods4.py calls the exact sparse4.py search on every Q=5 through 45. The positions are unlabeled within B, and every circle is represented up to translation and reflection. The cost calculation uses both window extremes because each nonempty maximum can start at a residue and each minimum can start immediately after one. Only branches whose pair cost already matches or exceeds the incumbent are pruned. periods4.txt retains the full table and fourteen further even cases. The preliminary even-only selection in even4.txt also includes the four small periods 12,16,20,24 and the two periods 30,40.

### TWO-196 | Five rare slots give the same law

Change A,B,C,D counts to 1,2,2,Q−5 for Q≥101. Again the exact minimax is T=2−3(floor(Q/5)+1)/Q. The relevant site sets up to complements are B, AB, AC, BC. The same subunit argument and recovery of the singleton A give the shortest optimal cycle constraints. Put A at zero, B at 1,2 and C at 3,4. Only AC is not an interval, and this triple was bounded by T in TWO-192.

For the lower bound, any triple with cost strictly below T must consist of three consecutive slots. Indeed TWO-195 forces its three distances to be at most three except for possible exceptional pairs. If all are at most three, a nonconsecutive triple lifts to {0,2,3} up to translation and reversal, already excluded by a missed triple. Otherwise closeness again partitions the slots into two classes. The lone slot in one class has the two exceptional neighbors in the other. Put it at zero.

* At odd Q the neighbors are Q/2±3/2. Take an odd M nearest Q/3 and x=M/Q. The scaled arc starts of the neighbors are 1/2±3x/2 modulo one, both within 3/(2Q) of zero. Thus all three arcs overlap, giving error 3−3x>T.
* At even Q the neighbors are Q/2±1. Take the largest odd M strictly below Q/2. The other two starts are 1/2±x modulo one. The three arcs of length x now fit in an arc of length x+2(1/2−x)=1−x<1. A miss costs 3x>T.

So AB and AC must be consecutive triples meeting only in A. They must extend in opposite directions, leaving BC congruent to {0,1,3,4}. Take M the largest integer strictly below 2Q/5. The two occupied phase arcs are [0,2x) and [3x−1,5x−1), where x=M/Q. Both end strictly before one. A miss costs 4x>T. This proves the result. sparse5.py independently searches ten periods from 13 to 127 with A fixed at zero, pruning the ordered list of possible pairs B and C by their triple costs. sparse5.txt records Q, optimal numerator over Q, decimal and the two pairs. The results match sparse4.txt at all ten periods.

## Choosing between average and worst error

### TWO-198 | Searching for rare pairs on the six-site templates

rare_graph.py searches the sets of TWO-169 with five to seven affinely independent choices and range at most one in every bin. Pick one dominant choice and use all others once. Each site that changes on exactly two rare choices defines an edge between those choices. Include the group total as one more reading, since its complement can be realized by a site in another group. Minimize the longest edge length over linear orders of the rare choices. The largest such minimum was two, one and two on the rectangle and the two crosses respectively (205,140,307 eligible sets in rare_graph.txt). This route did not give a pair graph requiring length three. The rectangle example instead leads to an exact tradeoff.

### TWO-199 | Three optimal compromises between average and worst sampling error

Use the full 3 by 2 rectangle, available at (5,2). Label its sites a,b,c,d,e,f in column order from left to right, bottom then top. Let Q be prime and at least 47. Set target means from Q−5 repetitions of af and one each of the following five choices, in this cyclic label order.

    cf, be, ad, adf, acf

One site in a different group supplies the complement to total three on each draw. All remaining targets are zero. The arrangement problem is where to put the five rare choices in Q slots. Call an edge of the displayed cycle broken when its two slots are not adjacent around the Q-circle, including the edge from the last choice to the first. Let r count broken edges. Measure average loss by summing squared site errors over all sites and averaging over uniform phase and M=1 through Q as in TWO-178. Measure worst loss by the largest absolute site error over any phase and positive integer M.

The complete list of undominated pairs of costs is below. The last column gives the slot positions of the five choices in displayed order, with numbering from zero. Write v=(1−1/Q²)/6.

| r | Average loss | Worst loss | Slots |
|---|---|---|---|
| 1 | 8v | 2−2(floor(Q/5)+1)/Q | 0,1,2,3,4 |
| 2 | 9v | 2−2(floor(Q/4)+1)/Q | 0,1,2,4,3 |
| 3 | 10v | 2−2(floor(Q/3)+1)/Q | 0,1,3,4,2 |

Thus the best average arrangement tends to worst error 8/5. The best worst error tends to 4/3, at a minimum cost of 25 percent more mean-square loss.

**Why the schedule choices are forced.** On the six displayed choices including af, each bin has range at most one. The subunit tolerance they attain forces a+b,c+d,e+f,b+c,d+e at most one and a+c+e,b+d+f at least one. If b is present it excludes a,c so e is present and d,f absent. Otherwise if e is present, d,f are both absent and the second lower bound fails. With b=e=0 one needs at least one of a,c and one of d,f, with c,d incompatible. This gives precisely the other five choices. Relative to af, bits a,f,d,completion,c change on the five successive edges of the label cycle respectively. Bits b and e change only on be. The five sums of neighboring frequencies uniquely determine the five frequencies, since the difference between two solutions would alternate sign around an odd cycle. Thus the multiplicities are forced, and Q is minimal already by b. As in TWO-191 every ordering is optimal for the single-draw tolerance.

**Why only three compromises.** At prime Q each site contributes v per run by TWO-178. Every broken edge adds one run to the seven single-run baseline. At least one edge breaks since the Q-circle contains no proper cycle. For one break the remaining path uses five consecutive slots and its closing pair has distance four. For two breaks some pair has distance at least three. Otherwise lift the five edges of length at most two to the line, possible since Q>10. A closed walk of three unit steps and two double steps has odd total displacement, impossible. For any number of breaks some edge has distance at least two.

Apply the first double-hit result of TWO-191 at distance at least two, and TWO-192's k=4 bound for distance at least three (valid for odd Q≥47 since the last gap is below 5/(2Q)). For exact distance d=2,3,4 the first double hit is at floor(Q/(d+1))+1, since the first rational strictly inside ((d−1)/Q,(d+1)/Q) by denominator is then the reciprocal of that integer. Indeed its value exceeds (d−1)/Q for these Q and d. All other error alternatives up through half the period are at most one. This proves the table by inspection of the displayed orders. Later rows beyond r=3 would cost more in average loss without improving the third worst bound.

frontier.py enumerates all orders up to rotation and reversal for Q=17,23,31 as small controls. frontier.txt gives Q,r,minimum worst numerator and slots, including r=4,5. The first assembly (TWO-200) omitted first because an in-place stream edit supplied no input filename. It stopped with NameError before results. Reading the helper from sparse_arc.py into first_hit.inc and including it in frontier.py corrected the import-free demonstration.

### TWO-201 | A fourth optimal compromise appears at composite periods

Use the same target, same single-draw optimum and same two losses as TWO-199. For **every integer Q≥121**, list an arrangement by the sorted circular distances of its five label edges. Write E=floor(Q/2)−1. The following table gives the complete list of undominated cost pairs, represented by distance lists. Ties between arrangements with identical costs count once.

| Period | Distance lists in increasing average loss |
|---|---|
| Q≡5 mod 10 | 11114, 111EE, 11123, 11222 |
| Q≡4 or 6 mod 8 | 11114, 11123, 112EE, 11222 |
| all others | 11114, 11123, 11222 |

The slot orders in TWO-199 realize the three common rows. For 111EE start at zero and walk by +1,+1,+1,+E,+E. For 112EE use +1,−E,−E,−1,−2. Each walk returns to zero after five distinct slots. Composite periods can therefore create an extra choice by putting two pairs nearly half a circle apart.

**Scoring a list.** Write G(j)=gcd(Q,j)² and set

    U(d) = 2(Q²−1) + 2G(d) − G(d−1) − G(d+1).

The average loss equals [2(Q²−1)+Σ U(d)]/(6Q²), counting five distances with multiplicity. Indeed a pair at 0,d has jumps +1,−1,+1,−1 at 0,1,d,d+1, combining any coincident jumps. Use the double sum in TWO-178. The two singleton sites provide the first term. For the worst loss take 2−2m/Q, where m is the smallest first double-hit size among nonunit edges. For d=2,3,4 the first hit is floor(Q/(d+1))+1. For E take the first odd integer strictly larger than Q/5 for odd Q or Q/4 for even Q. In fact for odd m, mE is congruent to Q/2−cm with c=3/2 or 1 respectively. Its distance to zero first falls below m at the stated odd size. For even m the residue is −cm, which cannot give an earlier hit.

**Why only five distances matter.** First 11114 minimizes average loss. The proof that one break forces distance four still applies. Relative to five adjacent edges every break costs at least J₂(Q) in numerator units by TWO-178. We have J₂(Q)/Q²≥8/15 by bounding its prime product below by the product over all integers ≥2 except 4. The full product telescopes to 1/2. Two breaks thus cost at least 16Q²/15, more than U(4)−U(1)≤Q²+36. So any candidate improving the table must match or improve the worst error of 11114.

Now set N=floor(Q/5). Any double hit by M≤N violates that requirement. For d≥5 use the fraction argument of TWO-195. If d/Q≤1/N, then 1/N<6/Q gives a hit. Brackets with denominators at least three have gap ≤1/(3(N−2))<2/Q. The last gap before 1/2 is at most 1/(2(N−1))<3/Q. The only escape is E. Thus only 1,2,3,4,E remain.

**Finite proof of the table.** composite.py enumerates signed five-step walks on these distances up to reversal of all signs, rejecting nonclosure and repeated vertices. Codes 0 through 4 mean the five positive steps and −1 through −5 their negatives in order. composite.txt lists one witness per multiset, 28 for even and 30 for odd periods. This enumeration is valid throughout each parity because every partial displacement doubled has the form jQ+k with |k|≤40. Divisibility by 2Q is equivalent to k=0 and j even. It suffices to test Q=122 and 121.

The remaining comparison depends only on Q modulo 120. For ordinary distances all gcd terms except G(0) are periodic modulo 60. For odd Q, G(E),G(E−1),G(E+1) are the squares of gcds with 3,5,1 respectively. For even Q, G(E+1)=Q²/4 and gcds with E,E−1 are determined modulo eight since they divide 2 and 4 respectively. Hence every average numerator is an integer multiple of Q²/4 plus a remainder of absolute value below 500 by the displayed U formula. Different leading coefficients decide order throughout Q≥121. Equal leading coefficients use the periodic remainders. First-hit sizes are ordered by their slopes 1/3,1/4,1/5 when distinct since the rounding changes are at most two. Ties in slope are resolved by residues modulo 120, which also determine the next odd integer rule. Sorting numerator pairs lexicographically and retaining strict improvements of the second coordinate therefore suffices once per residue. The last 120 data rows of composite.txt give these lists. Of the 120 classes, 78 have three points, 12 acquire 111EE and 30 acquire 112EE.


## Questions to carry forward

The same finite set of carries gave three different jobs for the calculator. The digit trace remembers enough to continue a rotation. The three histograms recover populations after the individual pairings have gone missing. The scheduling calculation works in the opposite direction, producing whole populations with exact long-run averages.

Two problems have particularly concrete starting points.

* **Can a full-support axis bias escape its first possible detection length?** TWO-108 gives the remaining polynomial divisibility condition and excludes the digit-root mechanism. A useful test case must survive those exclusions. TWO-101 provides a small linear system for its rounded law.
* **Is there a constant below two such that every target admits a shortest optimal schedule keeping all systematic site errors below that constant?** TWO-195 forces at least 7/5. TWO-184–189 narrow the possible improvements in one family to arrangements with 8 through 36 blocks for large prime periods. That restriction concerns the designated family. For every target, TWO-172 gives an ordering with error strictly below two on every individual batch.

For a software extension, exposing the incoming pair, outgoing pair and exact residual at each step would make the first experiment directly inspectable. It would also supply the transition data needed for the later experiments. The rotation itself already provides all the arithmetic needed for the trace.

