# Which gaps belong together?

Can two loops agree both on the waits between successive hits and on every delay between pairs of hits, yet have different grooves on paper? Take one tick as the unit, mark hits on a circular grid and ignore the starting tick and reversal. The second measurement counts every ordered pair, including a hit paired with itself at delay zero. It describes how often an echo would coincide with another hit. Neither measurement asks a listener for a perceptual judgment.

**Yes. Four taps always suffice if you keep track of which way time runs. Eight always suffice if each measurement can be flipped independently. Both numbers are sharp.** A tap is a hole in a stencil. Slide the stencil over a repeating strip of ticks and count how often every hole lands on a hit. You can change the spacing of the holes and repeat. The numbers four and eight limit the size of any one stencil. They do not limit the number of stencils. This lets us ask exactly how much order the recorder must retain to identify an arbitrary rhythm.

## First collision

Mark ticks {0,1,2,4,7,8} or {0,1,2,5,6,8} out of 12. A dot is a rest. Start at zero, then read the waits between hits including the wrap back home.

    tick   0 1 2 3 4 5 6 7 8 9 10 11
    A      x x x . x . . x x .  .  .
    B      x x x . . x x . x .  .  .

    A   1 1 2 3 1 4
    B   1 1 3 1 2 4

Only A puts 2 beside 3 in either order. This one yes/no question is minimal for the given pair since without it both inventories agree. At delay four, A has 0→4, 4→8, 8→0 and B has 1→5, 2→6, 8→0. At delays zero through eleven both read

    6 3 2 2 3 3 4 3 3 2 2 3

Try three equally spaced taps at **0,2,4**. Starting at tick zero gives three hits in A. There is no starting tick that works in B. This test is minimal in tap count since all pair counts agree. It also has the shortest possible span for a three-tap test here. Up to translation and reflection the only smaller triples are 0,1,2 and 0,1,3. The first occurs once in each, and the second occurs forward once in each with no reversed occurrence. Counting both orientations of 0,2,4 doubles its single placement in A.

Keywords: rhythm, inter-onset intervals, cyclic autocorrelation, homometric sets, gap order, reconstruction from substrings, triple correlation, k-deck reconstruction, cyclic groups, phase retrieval, repeated patterns

## Starting point

The opening question in ../../input/target.md is “What can mathematics discover about music, and what new mathematics can music lead us to?” The rhythm invitation leaves two natural meanings of gap inventory. I ask for both simultaneously.

The first pair needed only one adjacency bit. That led to two separate questions. How far across a loop must the recorder reach, and how many positions must it compare at once? The answers split. Three equally spaced taps can succeed where an entire shorter clip fails. Mixing several repeated passages can then require a fourth tap. Interleaving independent clocks led to the universal question and the eight-tap example.

## What does the recorder keep?

Each row gives the sharp worst-case number of simultaneous positions per measurement, with a known tick period and all offsets available. A directed recorder can keep one time arrow throughout. A direction-blind recorder adds a stencil’s count and its reverse. The target is recovery up to a starting tick and, when direction is lost, one global reversal.

| Reading at a position | Directed | Direction-blind |
|---|---:|---:|
| Hit or rest | 4 | 8 |
| Specified label from a finite alphabet of at least two symbols | 4 | 8 |
| Multiply marks 0,1,2 for rest, light and strong | 6 | 10 |
| Multiply arbitrary rational marks | 6 | 10 |
| Multiply unrestricted real marks, fixed period N≥3 | N | N |

The first four rows are uniform over periods. The product measurements allow a repeated position, so a strong hit may contribute a square. A coincidence test asking for an exact label and a test multiplying amplitudes collect different information. The difference already matters at three levels.

A separate question limits how much time the recorder sees. A **span** S runs from tick 0 to tick S inclusive and contains S+1 tick readings. A **gap clip** of length k records k successive waits between hits. A stencil may skip all the ticks between its holes. All these tests count every cyclic placement, preserving multiplicity.

## Reading routes

- For arbitrary loops, start with The sharp universal answer and From identifiability to an actual recorder. See An eight-tap example with a 30-tick test and its 15-tick refinement for the matching lower bound. For accent levels, see What changes when hits carry accents? and Why the kind of accent measurement matters.
- For arranging one repeated pattern, read How long can the order stay hidden?, Shortest possible reach and Removing the wide separation assumption. The shortest informative span for three disjoint copies with distinct start spacings is the sum of the two shortest spacings minus the cell width, for an asymmetric cell.
- For implementation see Runnable arrangement decoder. For planning a measurement see A simpler proof and a higher-order sampling law, General rank formula and How much should the waits vary? The linear formulas concern arbitrary count coordinates. Binary patterns impose extra structure.

## Methods

The project capabilities launcher could not locate capability_menu.py. The installed menu was available through the direct Python entry point. The runner supplies the full installed menu in ../../reading/00b_CAPABILITY_MENU.md. It lists no enumeration of binary necklaces by simultaneous adjacent and all-pair gap inventories. Use Python standard-library enumeration for this missing operation and SAMcalc circulant_matvec for cyclic products.

The supplied Fourier sampling draft 03_F-P2.md (lines 10–14 and 380–391) concerns linear conditioning and extra samples. The string draft 04_F-P3.md (§§1,3,9) distinguishes spectra from oriented measurements. The arithmetic foundations rev5 (page 4) separates equal remainders with a second phase reading. These are conceptual precedents. The rhythm constructions, counts, decoding and proofs below were developed in this investigation from finite sums and the stated algebraic ingredients. No external recordings or hearing assumptions enter. Historical priority has not been investigated.

## Finite search and evidence

Run python3 census.py for census.txt. Choosing every nonempty subset containing zero covers rotations. Keeping the lexicographically first gap list under all cyclic shifts and reversals takes exactly one per class because cumulative sums uniquely rebuild the anchored hits. The counts of distinct classes for periods 2 through 11 are 2,3,5,7,12,17,29,45,77,125 with no double inventory repeats. Period one is immediate. The search stops at the first repeat in period 12.

Run python3 evidence.py from here with Python 3.12 and the supplied reading tree. See sam.txt for both SAMcalc integer rows (scale zero). This also writes echo.json. The live Duck 2.3.5 / core 0.11.3 service accepted it via ./native submit echo.json. See echo.submitted.json and ./native show TWO_ECHO saved as echo.return. The product multiplies two indicator rows against columns of shifted indicators. Take the first twelve columns of row zero and last twelve of row one. No matching rhythmic operands appeared in the available returns before submission.

## The sharp universal answer

On **every** period, a binary rhythm is determined up to translation by all directed coincidence counts using at most **four taps**. If each probe independently forgets direction, **eight taps** determine it up to translation and reversal. Both worst-case numbers are attained even if one supplies the ordinary wait inventory. These are limits on the number of simultaneous positions per probe. The number of different probe settings can be large. The result is about exact counts.

The distinction is like keeping the arrows on every timing diagram versus letting each diagram be flipped separately. An example below needs eight taps even after the recorder has collected every shorter test, at every possible spacing. In the other direction the mechanism which takes four down to the level of one rhythm is that each tick has just two states. Reduction modulo two can recover an entire loop under that condition.

### Fourier observations

Identify the ticks with the cyclic group of order N. For a function f on it write

    C_f(t₁,…,tₖ₋₁) = Σ_x f(x) f(x+t₁) ⋯ f(x+tₖ₋₁).

For a binary loop this counts placements of k hits. One may equally encode rests. Inclusion-exclusion gives counts for any mixture of required presences and absences using the counts on subsets. A repeated offset adds no demand since a bit equals its square. Direction-blind data sum the values for t and −t, counting twice for a symmetric stencil.

Write F(k)=Σ_t f(t) exp(−2πikt/N). Taking the finite Fourier transform in each free offset of C gives ∏ F(k_i) for each list of k frequencies summing to zero because the shifted factors give their individual transforms, and the unshifted factor supplies the frequency completing the sum. In particular pairs give magnitudes. Compare two binary loops f,g with equal directed data through four. On their common Fourier support write γ=G/F. It has modulus one and γ(−x)=1/γ(x). For supported frequencies,

    x+y=u+v  implies  γ(x)γ(y)=γ(u)γ(v).

Allowing a minus sign rewrites this as the independence of γ(x)/γ(y) from the representation of x−y. We will use this four-factor rule.

A rational signal has Fourier support consisting of entire classes of frequencies of each occurring additive order. Indeed for a polynomial with rational coefficients, vanishing at one primitive root implies vanishing at all primitive roots of that order. An elementary justification is included under An upper bound for every loop. This also gives the automorphisms of a cyclotomic field sending its root to each coprime power.

### Step 1. Match the power-of-two coordinate

Use the Chinese remainder theorem to write time and frequency as a power-of-two coordinate and an odd coordinate. Write the group as Z/L × Z/M with L a power of two and M odd, using the usual product characters. If the first frequency coordinates generate a proper subgroup, both loops repeat along that coordinate by Fourier inversion. Factor out that repetition, dividing counts by the repeat multiplicity. Thus for L>1 some supported frequency has odd first coordinate. If L=1 skip this step.

There must be **one odd-coordinate frequency shared by the odd and even first-frequency slices**. To prove this, for any fixed time t in the first coordinate form the two integer words on the odd clock

    h(y)=f(t,y)+f(t+L/2,y),     u(y)=f(t,y)−f(t+L/2,y).

Only even first frequencies contribute to h and only odd ones to u. If their possible odd-clock supports were disjoint then their cyclic convolution would vanish, because the Fourier transform of a convolution is a product. But h and u coincide modulo two. Reducing the convolution modulo two therefore gives u convolved with itself. All off-diagonal terms cancel in pairs and squaring sends each remaining entry at y to 2y, a permutation on an odd clock. Thus u vanishes modulo two and hence identically since its entries are 0 or ±1. This contradicts the presence of an odd first frequency.

Choose the shared odd-clock frequency y and supported (a,y),(b,y) with a odd and b even. Every odd a' occurs with this same y by rational support and the Chinese remainder theorem. Hence every pure first-coordinate difference (t,0) is represented by two supported frequencies, using odd minus odd for even t and odd minus b for odd t. Let δ(t) be the corresponding ratio of phases. The four-factor rule makes it well-defined. For any even e and any t one can move the odd first member by e, so

    δ(t+e)=δ(t)δ(e).

Also δ(−t)=δ(t)⁻¹, hence δ(1)²=δ(2) using t=−1. It follows that δ is a character of Z/L. Translate g in this coordinate to remove it. Now γ(a,y) is independent of a wherever defined, for **every** y, by the same difference rule. Write the common value as β(y).

### Step 2. Why the phases are roots of unity

Assume the loop is nonempty. Take **every integer power** of the normalized phase ratio on the support and form spectra Fγ^j, setting missing entries to zero. Each has conjugate symmetry and hence gives a real signal u. All its zero-sum products through order four equal the original ones, since the corresponding products of γ equal one. Consequently even its moments at repeated offsets match the original bit moments. In particular

    Σ_t u(t)²(u(t)−1)² = Σ_t (u(t)⁴−2u(t)³+u(t)²) = 0.

Every term on the left is nonnegative. Every u is therefore binary. Since there are finitely many binary loops of the given length, two powers give the same signal. Each supported phase ratio must be a root of unity.

### Step 3. Read the bits

For each fixed first-coordinate time t let F_t(y),G_t(y) be the transforms only in the odd coordinate. By partial inversion G_t(y)=β(y)F_t(y) at every occurring y. At missing modes both vanish. If y has order d there is some t with F_t(y) nonzero, so β(y) belongs to the field generated by a primitive dth root ζ_d. Replacing y by any coprime multiple acts on β(y) by the corresponding field automorphism.

Since d is odd, every root of unity in this field has the form ±ζ_d^j. Indeed if a root of order l belongs to it, so does a primitive root of order lcm(l,d), by combining the two roots. The degree of the new field is the same, so the Euler totient of that multiple equals the totient of d. The prime-power formula permits only d or 2d. Thus on the generators of each occurring odd subgroup, β is a character times a single constant sign.

The characters agree on intersections. Each element of an odd cyclic group is a sum of two generators. To choose them, avoid zero and the desired residue when choosing the first summand modulo every prime divisor. In any supported odd-order class choose first frequency coordinates a and −a for the two summands, since all generators occur with either choice. Thus an intersection element has two representations with the same total frequency (0,t), and the four-factor rule gives equality of the pair products. The constant signs square away. The characters glue to one character on the odd clock because each specifies a translation residue modulo its subgroup size and they agree modulo pairwise greatest common divisors. Combine one residue for each maximal prime power. The trivial subgroup causes no restriction.

Translate g by the corresponding odd-clock shift. All remaining ratios are signs. For each time slice on the odd clock, the sum and difference of the two binary words now have disjoint Fourier support, since at each frequency their transforms agree or are negatives. Their cyclic convolution vanishes. As in Step 1, both words in this convolution reduce to the same word modulo two, and convolution squaring just permutes its bits. Thus the slice difference vanishes modulo two. Both entries are bits, so they agree exactly. The empty loop is unique by its single count. This proves directed recovery.

### Step 4. Put the arrows back

If only summed orientations are known, their transforms give twice the real part of each zero-sum product. The magnitudes are known from pairs. For any products P,Q through order four, concatenate the first list with the negative of the second. This takes at most eight positions and gives Re(P conjugate(Q)). Subtract Re(P)Re(Q) to obtain Im(P)Im(Q). All imaginary parts are thereby determined up to a common sign, by choosing any nonzero one as reference. If none is nonzero there is nothing to choose. This is exactly a single reflection. Directed recovery finishes the proof.

The odd-period construction later in this report supplies the matching lower bounds. The earlier six- and twelve-tap derivation is retained for comparison because it also treats rational weights with repeated-offset products. No historical priority claim is made.

## From identifiability to an actual recorder

A literal scan of every eight-tap setting up to translation takes order N⁷ settings. The following adaptive plan uses **O(N⁴)**. It works directly with binary counts.

For a stencil A put c(A)=C(A), s(A)=c(A)+c(−A) and d(A)=c(A)−c(−A). Translation of the stencil is irrelevant. For stencils A,B with at most four holes each,

    d(A)d(B) = 2 Σ_{t mod N} s(A ∪ (B+t)) − s(A)s(B).

To check it, count every ordered placement of the two stencils by the difference of their starts. Overlaps need just one hole because the readings are bits. Subtracting the cross terms gives the identity. Use B=A until a nonzero square appears, then fix that A as the reference. One product per subsequent stencil now suffices, with the sign of the reference arbitrary. If none appears every d is zero. In either case c=(s+d)/2 gives all directed readings up to one global sign choice. There are O(N³) stencils of size at most four modulo translation and at most N union readings per product. This counts settings, each of which averages or sums over a full loop.

### Solving for the rhythm

Use transforms of directed counts to get magnitudes and the products of four Fourier values at frequencies summing to zero. Ignore zero magnitudes and divide each product by its known magnitude. The unknown unit phases now satisfy monomial equations with integer exponents. A row lists how often each frequency occurs. Keep the zero-frequency phase fixed at one for any nonempty pattern. Including (k,−k,0,0) enforces conjugacy. Inserting zero frequencies supplies every lower order.

Reduce these rows by integer Euclidean row operations, applying the same multiplication, inversion and integer powers to the right-hand sides. Each new leading column can be reduced to its positive greatest common divisor by ordinary division with remainder. The result is triangular with a pivot for every variable. Indeed each solution gives a real signal with the measured moments and must be binary by Step 2. A free column would give infinitely many solutions by back substitution. With consistent data each pivot of size b supplies exactly b choices of root, and taking any one at each step suffices. The product of the positive pivots equals the number of distinct rotations, since every solution is a translate and all translates work. This also reads the minimal period from the observations.

### Try it

Run python3 -B recover.py with NumPy for recover.txt. The native menu has no operation for adaptive union measurements and unit phase equations of binary cyclic words. This independent implementation uses integer counts for orientation recovery. It uses floating Fourier arithmetic, a 10^−5 magnitude cutoff and rounded inverse transforms to propose a word. The cutoff is an implementation choice for these examples. Every proposal is checked by exact integer replay of all recovered directed counts and by comparison with the original orbit. For other inputs small nonzero coefficients or numerical phase errors may require increased precision. The mathematical proof assumes exact observations.

Each output gives period, first asymmetric reference or None, number of translated stencil classes through order four, number of distinct direction-blind settings queried, pivot product and reconstructed word. Seven examples pass, including a period-three pattern on twelve ticks and both triple-blind examples at 24 ticks. The latter use 3,137 direction-blind settings each and recover all 544 directed stencil classes. The original phase proof in phase_original.md gives a separate route through norm-one elements of the cube-root field. The shorter proof here uses binary moments and odd-clock convolution twice.

## When taps may be anywhere on the loop

The four-tap arrangement example later in this report imposes a reach limit. What if a recorder can scatter taps anywhere? A tap observes one bit, and a probe counts translations where all chosen bits are one. Lower-order probes give all other binary outcomes by inclusion-exclusion. A direction-blind probe sums the counts for offsets S and −S. Distinguish this from a recorder keeping direction across an entire experiment and allowing one global reversal at the end.

### Small periods

Run python3 -B half.py and python3 -B global4.py for half.txt and global4.txt. These independent Python searches supply binary dihedral enumeration and triple comparison absent from the installed menu. The first searches half-complement patterns, where shifting by half a loop interchanges hits and rests. In sign notation a simultaneous half-shift negates the signs so all odd sign correlations vanish. Expanding binary hits as (1+sign)/2 makes all triple counts functions of pair counts. At half-period 12 there are two colliding pairs with the same adjacent waits and echoes, the first in this subclass. The search fixes the last digit of the first half to zero because the least circular representative ends in one. Half-shift complements and reversal of the lag determine the remaining echoes from delays through floor(half-period/2).

The second search checks all nonempty patterns through period 24, modulo rotation and reflection. Its columns are period, class count, number of unordered pairs agreeing on waits and echoes, number also matching all unoriented triples, number matching triples with a single global orientation choice, then examples. It gives **18** as the first period with a collision for separately unoriented triples and **24** with one global orientation. There are 3 and 2 respective pairs at those first periods. For example (1 marks a hit)

    000010101111001011
    000010100110101111

agree on waits, echoes and individually unoriented triples. At offsets 0,1,2,5 the sums are 2 and 1. The two half-complement examples at 24 account for both global collisions, and that same fourth tap test distinguishes each pair (4 versus 3 and 1 versus 2 in half.txt).

**Enumeration detail.** The necklace generator keeps a prefix of repetitions of a block strictly smaller than each proper nonempty suffix. It either copies the next periodic digit or raises a zero to one and declares the whole new prefix the block. Lowering a digit would make the suffix starting one block later lexicographically smaller, ruling out a least rotation. Raising preserves the strict suffix property because before the new digit each suffix comparison either already favors the prefix by periodic minimality or is tied, in which case the raised final digit breaks the tie. At completion a whole number of blocks gives a least rotation. A partial last block would repeat the beginning as a proper suffix, impossible for a least rotation unless the corresponding suffix shift fixes the word. Indeed if a proper suffix equals the prefix, comparing the shift by that suffix start and the shift by its length gives opposite inequalities on the remaining parts, forcing equality. Here the partial block length would itself be a period shorter than the block, contradicting strict suffix minimality of the block. Finally filter reflections. For each sorted triple of positive circular gaps a≤b≤c with sum N, the two cyclic orientations are (a,b,c) and (b,a,c). Comparing their sums forgets each direction separately. Comparing the sorted pair of entire vectors keeps one global direction (sums plus the smaller vector suffice).

### Interleaved clocks

Here is a general way to make chirality hard to observe. Let U and V be sets of rest indices on coprime clocks of lengths p and q. On 2pq ticks put rests at 2i when i mod p belongs to U and at 2i+1 when i mod q belongs to V. Compare with the same pattern using −U in place of U. Let C_U(A) count translations placing a stencil A entirely on U and set Δ_U(A)=C_U(A)−C_U(−A), similarly for V.

Write the offsets as 2A and 2B+1, meaning the union of the two sets. For even translations the count factors as C_U(A)C_V(B) by the Chinese remainder theorem. Odd translations give C_V(A)C_U(B), since adding a constant to the offsets on one clock leaves its count unchanged. Subtracting the second pattern's summed orientation count from the first gives exactly

    Δ_U(A) Δ_V(B) + Δ_V(A) Δ_U(B).

If U has no directional difference below order j and V none below k, the first possible difference uses at least j+k taps. This is a multiplication of directional information by making two clock readings together.

**Seven taps.** Take p=12, U={0,1,3,4,5,8}, q=7, V={0,1,3}. U is half-complementary, hence has no triple chirality. Pairs on either clock are always direction-blind. Set A={0,1,3,5} and B={0,1,3}. Both indicated contrasts are one by counting and the swapped term vanishes. The two responses at 0,1,2,3,6,7,10 are 1 and 0. Every probe through six agrees. The ordinary adjacent hit waits also agree. Running python3 -B layers.py gives layers.txt with multiplicities 48,21,12,4,4,1 at lengths 1 through 6. The small search scanned half-widths 3 through 6 and stopped at the first four-point contrast. This version needs only 168 ticks.

**Eight taps.** Keep U and take q=5005=5·7·11·13. Define b on residues modulo 5 by b(1)=1,b(4)=−1 and b=0 otherwise. In V put exactly the ticks t satisfying

    if t≡0 modulo 13:      t≡b(t) modulo 7,
    otherwise:             t≡b(t−1) modulo 11.

To see that V has no directional difference through three taps, condition on the translating offset modulo 13. Negating that offset when reversing the probe preserves every branch choice. Within the first branch use inversion on the 5 and 7 coordinates, since b is odd. Within the second use reflection about 1 on the 5 coordinate and inversion on the 11 coordinate. When both branches occur at most one has two or more taps. Use its reflection rule on the common 5 coordinate. The singleton branch has exactly one choice for its private coordinate for each value of the common coordinate. This proves equality by independent residue counts.

With B={0,10,11,88} the contrast Δ_V(B)=1 while Δ_U(B)=0. Direct enumeration gives summed counts 2 and 1 at the eight offsets 0,1,2,6,10,21,23,177 on 120120 ticks. Thus **eight is the minimum number for this pair with arbitrary reach**. Run python3 -B eight.py for eight.txt. It searches triples of additional positions anchored at zero in V until the first contrast. Both complete loops have the same adjacent hit waits with multiplicities 54360,26739,1866,830,356,91,146,2 at lengths 1 through 8. The counts concern ideal grids. A long grid demonstrates a mathematical information limit without requiring anyone to perform the entire sequence.

### An eight-tap example with a 30-tick test

A shorter construction reduces the period from 120120 to 4320 and puts the decisive stencil within 30 ticks. In the interleaving formula take

    p=16, U={0,1,3,4,5,6,7,10}, q=135.
    If t is divisible by 3, mark t in V for t mod 27 in {0,3,24}.
    Otherwise mark t in V when t mod 5 equals b(t mod 9) mod 5,
    where b(1)=1, b(5)=−1 and other values are zero.

U is half-complementary. For V, fix the translating residue modulo three. If at least two taps use the first branch, negate the translating coordinate modulo 27 when reversing the offsets. That branch is invariant under negation and any single tap on the other branch still has exactly one choice modulo five. If at least two use the second branch, reflect the coordinate modulo nine by x↦6−x and negate the coordinate modulo five. The relation b(6−x)=−b(x) holds modulo nine in the argument. Any one remaining first-branch tap takes exactly one of the three lifts from modulo nine to modulo 27. When neither branch has two taps the singleton counts already suffice. This proves that neither private clock distinguishes direction below four taps.

Set A={0,1,3,7}, B={0,1,3,14}. Both own-clock contrasts are one and Δ_U(B)=0. The interleaved loops using U,V and −U,V therefore agree on every separately unoriented probe through seven. On the stencil

    0 1 2 3 6 7 14 29

they give summed rest counts **3 versus 2**. Their adjacent hit waits have the same multiplicities 1632,765,162,111,24,18 at lengths 1 through 6, exhausting the 2712 hits. Run python3 -B compact.py for compact.txt. The independent search finds a four-tap contrast on a half-complementary word at length 16 and on the displayed 135-clock, and checks the latter's triple contrasts. This is an explicit example, with no claim of smallest period.

### Fifteen ticks suffice, and a longer stencil wins under random placement

The 30-tick test led to a shorter one. For those same 4320-tick loops, **the minimum eight taps fit within the minimum span 14**, at

    0 1 2 3 5 6 9 14

with summed all-rest counts 2 versus 1. A 16-tick window allows a test that fires on only one loop, at 0,1,2,3,10,11,14,15 (0 versus 2).

Why can no shorter clip work? The 135-clock has the same directed word counts as its reversal through seven tick readings. Any full clip through span 13 takes at most seven readings from either private clock. The interleaved contrast formula therefore vanishes, including for every subprobe. The 16-clock alone is already asymmetric at span 4. Assuming both clocks were still symmetric at span 6 would give the wrong explanation. See privateclips.py and privateclips.txt for a complete check of private word reversals up to span 8. As an independent direct check, localwords.py and localwords.txt count all unoriented full words on the two 4320-tick loops. At spans 13 and 14 they have respectively 1632 and 1933 distinct reversal classes each. At 13 every multiplicity matches. At 14 the sum of positive multiplicity differences is 224, rising to 512 at 15.

Suppose now that we get one placement at a uniformly random tick and an independent fair direction. The observer does not learn those choices. Score an all-rest coincidence by one bit. What is the greatest difference in firing probability?

    maximum = 4/(2·4320) = 1/2160.

Indeed only four holes of each parity can contribute with eight taps. The largest absolute four-tap contrasts on the private clocks are 1 and 2 respectively, by scanning all triples of offsets anchored at zero. A repeated position reduces the order and cannot improve this. The two terms in the interleaving law give the upper bound 4. A stencil attaining it has positions

    0 1 2 3 14 15 42 43

and fires four times versus never in the 8640 placements. Each parity uses private offsets 0,1,7,21. On the 16-clock the directional counts are 1 and 0, and on the 135-clock they are 2 and 0.

**Tradeoff for at most eight all-rest taps.** The maximum absolute count difference is zero through span 13, one at 14, two at 15 through 41, three at 42, and four from 43 onward. The best difference with zero occurrences on one loop is zero through span 14, two at 15 through 42, and four thereafter. To reproduce these finite maxima run python3 -B shortscan.py. For each span s the even and odd subpatterns translate independently inside their private spans floor(s/2) and floor((s−1)/2). Keep one representative per tuple of four directed counts (forward and backward on each clock). Pair every pair of tuples using the interleaving sum and record each improvement. See shortscan.txt. A separate simultaneous-contrast search in reach.py and reach.txt locates the first joint maximum at private span 21. In randomprobe.py and randomprobe.txt an initial Chinese-remainder construction attained 4 versus 0 with the longer settings 0,1,2,3,1742,1743,2442,2443.

**Repeating the test.** For equal prior probabilities and T independent random placements with fresh hidden directions, the least possible probability of error using at most eight all-rest taps per trial, even adaptively, is exactly

    (1/2)(2159/2160)^T.

As long as two observation histories agree, the next chosen stencil is the same under either hypothesis. Couple their Bernoulli outcomes with a shared uniform variate. The agreement probability at each step is at least 2159/2160. Thus the two histories can be kept equal with probability at least the Tth power, forcing half that as the error floor under equal priors. Randomized designs share the same design randomness in the coupling. Repeating the exclusive maximizing stencil and declaring the first loop exactly when it fires achieves the bound. The mean number of trials to the first firing on that loop is 2160. The native GEN5_LOG_EXPRESSION return TWO_WAIT preserves the exact decay rate log(2160)−log(2159), status EXACT_LOG_EXPRESSION. Run python3 -B randomprobe.py to generate wait.json, then use the same live submission and retrieval procedure. See wait.submitted.json, TWO_WAIT.return and TWO_WAIT.json.

**Keeping all eight bits.** Every proper subset has identical distributions on the two loops. By inclusion-exclusion the difference for any prescribed bit pattern on the eight positions has the same magnitude as the all-rest difference, with sign alternating by the number of zeros when rests are ones. The optimal single-trial total variation distance is therefore 128/2160=8/135. Parity of the number of rests is an optimal decision statistic. With equal priors the minimum error becomes 127/270. These are consequences of the chosen sampling instrument, not assertions about listening accuracy.

## An upper bound for every loop

For a known period N, all direction-labelled hit coincidences through order six determine **any binary loop up to translation**. All direction-blind coincidences through order twelve determine it up to translation and reflection. These upper bounds need no adjacent-wait data or repeated-cell promise. The proof also applies to rational-valued signals if products with repeated offsets are measured. This uses elementary finite Fourier analysis. Historical priority for deck reconstruction results is left open.

Write F(k)=Σ_t f(t) exp(−2πikt/N). Fourier transformation in each free offset of the translated product sum gives ∏ F(k_i) for any zero-sum frequency list. Indeed in the sum over t each shifted coordinate supplies a factor exp(2πik_i t/N)F(k_i), and the unshifted coordinate supplies the remaining frequency. Repeated offsets pose no issue for binary data since powers do not change a bit. Second-order measurements give squared magnitudes.

**Support.** On a rational signal, a frequency of additive order m in the support brings every frequency of that order with it. Here is a short justification. Clear denominators in the signal polynomial. If it vanishes at one primitive mth root, the monic irreducible factor P for that root has integer coefficients by the primitive polynomial lemma. For a prime l not dividing m the lth power of the root must have the same factor. Otherwise its distinct monic factor Q would give P dividing Q(X^l), which modulo l forces a common factor of P and Q since Q(X^l) reduces to Q(X)^l. But PQ divides X^m−1, which has no repeated roots modulo l by its derivative. Iterating proves the assertion for all powers coprime to m.

**Directed data.** Compare signals with equal measurements. On the common support the ratio γ of Fourier coefficients has modulus one and γ(−x)=1/γ(x). Its product on every zero-sum list of length ≤6 is one. For each supported order m let H be the cyclic subgroup of size m and identify its generators with units modulo m. Sums of two generators fill 2H. For odd prime divisors choose a first summand avoiding zero and the desired residue, and modulo two take an odd summand when needed. Combine by the Chinese remainder theorem. Thus for t in 2H one can set

    χ(t) = γ(x)γ(y),   x+y=t,   x,y generators.

Four factors prove independence of the representation. Six prove χ(t+u)=χ(t)χ(u). Extend χ to H. For odd m nothing is needed. For even m assign to a generator a square root of the value on its double. Then γ on generators differs from this extension by one constant sign, because the quotient has product one on every pair of generators including repetitions. For even m absorb the sign by the parity character. For odd m the sign is positive by the relation x+x=2x between generators. Order one follows from the mean.

The resulting characters agree on intersections. Every element in either subgroup is a sum of at most three generators. Use two for 2H and otherwise subtract one generator first. Comparing two representations takes at most six factors. A character on the subgroup of order m specifies a translation residue modulo m. Intersection agreement says that these residues agree modulo every pairwise greatest common divisor. Choose the residue at each largest prime power and combine by the Chinese remainder theorem. Hence one translation accounts for the entire Fourier ratio. Inverting the finite transform proves the claim.

**Lost direction.** Reversing offsets conjugates each Fourier product. Thus the direction-blind data give its real part. Magnitudes are already known. For any two products P,Q of orders at most six, the concatenation of the first frequency list with the negated second gives Re(P conjugate(Q)) at order at most twelve. Subtract Re(P)Re(Q) to obtain Im(P)Im(Q). These products fix all imaginary parts up to one common sign. To recover them, choose any nonzero entry to set the sign and recover the others by division. If all are zero the products were known already. One global reversal now suffices to use the directed proof.

## Odd loops have exact universal thresholds

**For odd N, four taps with one consistent direction or eight with direction forgotten always suffice. Both numbers are necessary in the worst case, even given the adjacent waits.** Here the consistent-direction result also permits a single global reflection.

### Four suffice with direction

In the directed proof, each supported order m is odd, so generator pairs fill H. Four factors make χ well-defined. On a generator t, χ(t)=γ(t) by three factors. Fix a generator e. To show χ(t+e)=χ(t)χ(e), write t=x+y where x,y,x+e are all generators. It suffices to avoid residues 0,t,−e for x at every prime dividing m. This is possible except when 3 divides m and t≡e modulo 3 in generator coordinates. In that case t−e is zero modulo 3. The already justified addition works for t−e with either e or 2e. Since χ(2e)=χ(e)², comparison gives the missing identity. Iteration along e proves multiplicativity. Two representations on intersecting subgroups now cost two factors each. The global translation follows as before. Pairing products to recover a common sign doubles four to eight.

### Eight are sometimes required

Use the following two auxiliary clocks. The construction uses only modular readouts on small components, even though their common period is long. For distinct primes (z,x,y,g) define b(1)=1,b(−1)=−1 modulo the input period z and b=0 on the remaining residues. The output is an ordinary signed integer. Select t when

    t mod g = 0 : t≡b(t) modulo x
    otherwise   : t≡b(t−1) modulo y.

Use (5,7,11,13) for U of period p=5005, and (17,19,23,29) for V of period q=215441. Both are symmetric in every directed coincidence of at most three taps by the singleton-branch proof in the eight-tap example. Both have a four-tap asymmetry. In coordinates modulo (z,x,y,g) use the four rows

    0 0 0 0
    2 2 3 0
    1 0 0 1
    3 0 2 1

The first two rows must use the x branch, since their y difference 3 exceeds any b difference modulo y. This fixes the gate offset at zero. Their x difference 2 forces translated z to start at −1. The last two rows demand the same initial z since the branch uses b(t−1), giving one translation after the private coordinates are fixed. For negated rows the first pair forces initial z=1 and the second forces z=3, impossible. Thus both contrasts equal one. Call these local four-offset sets A and B.

On N=3pq=3234846615 ticks read U from t modulo p when t≡0 modulo 3, and V from t modulo q otherwise. These selected ticks are rests. Compare with the loop using −U and V. For each translation residue modulo three the remaining offsets on the two clocks are independent and uniform. Negating the gate offset on reversal preserves branch assignments. Therefore the direction-blind difference is the sum over the three gate offsets of the product of the two local contrasts on their assigned taps. Fewer than eight gives zero. At eight take four offsets with coordinates (0,A,0) and four with (1,0,B) modulo (3,p,q). The zero gate contributes one. One other gate uses V alone, and the last swaps the groups with all private coordinates constant, contributing zero. Thus the summed counts differ by one.

Both loops have the same ordinary hit waits. In any eight consecutive ticks at least five use V, of which at most one is exceptional modulo 29. The remaining four or more would have to lie in just three distinct residue classes modulo 23 for a full run of rests. This is impossible in eight ticks. Thus all runs of rests have length at most seven. Counts of all-rest windows through seven already agree. Their second differences give consecutive-hit gaps. With R_j counting all-rest windows of length j and R₀=N, the number of gaps of size j≥1 is R_(j−1)−2R_j+R_(j+1). This follows by excluding a rest on either flank.

For directed data ≤3 taps also fail up to global reversal on this pair since reversing U alone does not change those measurements and the eight-tap difference excludes a global reflection. Run python3 -B odd.py for odd.txt. It checks the two private counts (1 versus 0 each) and constructs the eight offsets by the Chinese remainder theorem without allocating the full period.
## What changes when hits carry accents?

A rest, a light hit and a strong hit can be encoded by 0,1,2. Count each placement with weight equal to the product of the tapped values. Allow repeated positions, since a second power of a loudness mark is now different from the mark itself. This is an abstract accent alphabet. No model of perceived loudness is needed.

**Exact thresholds.** For rational marks on an arbitrary cyclic grid, six directed taps or ten separately unoriented taps suffice. Three mark levels already require both numbers in the worst case, even when one global reversal is allowed. The earlier twelve-tap bound for rational signals can therefore be sharpened.

### Why ten suffice

We specify which directed products the six-tap argument actually needs. Factor repetitions out as in Step 1. For odd periods four directed or eight unoriented products already suffice. Otherwise use the first coordinate Z/L of largest power-of-two order. A supported generator class has subgroup of order 2^e d with d odd. Call it top if 2^e=L. We know all directed products through four for now.

Consider two signals agreeing on these products. On a class with e>0 write generators as (a,y) with a a generator of the power-of-two part and y one of the odd part (zero for d=1). The four-factor rule makes their phase ratio

    γ(a,y)=α(a) β(y)

where α is a character on the power-of-two subgroup. Indeed differences of its generators cover the even multiples, so taking ratios at fixed y gives a well-defined function of those differences independent of y. The even shifts preserve the generator set, so these ratios multiply under addition. Extend the resulting character to the whole power-of-two subgroup by choosing a square root at its generator. Dividing out leaves β(y), and β(−y)=1/β(y).

Fix one pure first-coordinate generator τ_e for each e. Consider all triples of generators of a given class summing to (τ_e,0). Any odd-part triple summing to zero can be used, since τ_e,τ_e,−τ_e work in the first coordinate. If the products of γ on these triples agree, then the product of β on any odd-part zero-sum triple is constant. Negation shows it is a sign. Absorb this sign into α by the parity character. The adjusted β has product one on every such triple. Together with the four-factor rule this is precisely the odd-subgroup argument under Four suffice with direction, so β extends to a character. For d=1 the adjusted constant is simply one.

Here are the extra directed comparisons that suffice.

1. At each lower e>0 compare every such triple with a pair of top generators summing to (τ_e,0). For any chosen top generator x the required partner is (τ_e,0)−x in the same class. This costs five factors, taking the pair with negative signs.
2. At top e compare every such triple against every other one, including across top classes. This costs six factors.

The resulting characters agree on odd intersections by two-generator representations. On the common power-of-two part they agree because the selected triples measure the character at τ_e, and the top pair measures its restriction there. For two top classes the second comparison does this directly. Thus all glue to one translation.

Now suppose only direction-blind products through ten are given. As before they determine the directed products through five up to one global conjugation. If any product through four is nonreal, pairing with that reference orients all six-factor comparisons. Otherwise all products through four are real.

If some lower comparison in item 1 is nonreal, it stays nonreal when its top pair is changed because the quotient between the pair products is a nonzero real number by the four-factor data. For each comparison in item 2 take x to be one factor in its first triple. Use x in the top pair of the nonreal lower comparison. Multiplying the five- and six-factor products now cancels frequencies −x,x at the price of the known nonzero squared magnitude. The real part of the resulting nine-factor product gives the missing imaginary part of the six-factor comparison, because the five-factor reference is nonreal and oriented.

Finally if all comparisons in item 1 are real as well, they impose no choice of orientation. The complex triple values at the top share one total frequency. All their pairwise real inner products are available at order six, so they are determined as vectors in the plane up to a common orthogonal transformation. This follows by mapping a spanning subset to vectors with the same Gram matrix. A rotation leaves the directed comparisons unchanged and a reflection conjugates them all. Choose that one global reflection freely. Every required product now agrees and the directed argument applies.

### A three-level lower bound

On a private clock of size 210 let

    A(x) = 1 at ±1, −1 at ±2, 0 at 0 modulo 5,
    B(y) = 1 at 1, −1 at −1, 0 otherwise modulo 7.
    U(t) = 1 + (−1)^t [ A(t) if 3 divides t, B(t) otherwise ].

Reversal negates just the B branch inside the brackets. Expand a product of taps over subsets using the constant 1. The parity average removes every odd subset. At fixed gate offset modulo three, a term sensitive to reversal must have odd numbers on both branches. Their private clock averages are independent, and a single factor has zero mean on either private clock. Thus at least three factors on each branch are needed. The six local offsets 0,0,126,70,70,100 give counts 748 and 752 in opposite directions. To check the difference directly, at the zero gate the private A offsets are 0,0,1 and the B offsets are 0,0,2. Their triple sums are −1 and 1. The two parity values double the product, which changes sign on reversal. At the gate swapping the branches the coincident private offsets have zero third moment, and the remaining gate uses B alone.

Use the odd private clock V of the earlier four-tap construction with primes (13,17,19,23), period 96577. Interleave on a third gate of size 11, using U at ticks divisible by 11 and V elsewhere, both read at the absolute tick modulo their periods. Compare with reversing U alone. The total period is 223092870. Any directed observation through five agrees. Under reversal of the gate offset the branch assignments persist, so the difference of unoriented counts is a sum of products of the two private contrasts. This vanishes through nine by the six- and four-factor requirements.

For ten taps assign the six U offsets to gate zero with unused V coordinates 0,…,5 and the four V offsets from the earlier table to gate one with unused U coordinates zero. All ten positions are distinct. At gate offset zero the product of differences is −4 times 1. At any other gate fewer than six use U. Thus the unoriented counts differ by −4. This excludes a global reflection as well as translation. Run python3 -B accents.py for accents.txt to reproduce the component counts and exact offset list. The construction requires no array of the full period.

## Why the kind of accent measurement matters

Changing a musical marking can change the information content without changing the tick grid. There are three different instruments here.

**Taps specifying categories.** A tap may ask for a particular symbol such as a rest, weak hit or strong hit. Count translations satisfying all specified labels jointly. Four directed or eight direction-blind taps still suffice for **any finite alphabet**, regardless of its size. Use a separate binary indicator for each category. At any frequency the mixed two-tap measurements give all products F_i conjugate(F_j) between indicator channels. These determine the vector up to one common phase. All higher products allow an independent channel on each factor, so the four-factor rule applies across the union of the supports. Step 1 uses any channel with an odd first frequency, which exists after factoring out common repetitions. Step 2 makes every channel binary for every phase power, forcing finite order as before. Step 3 uses any active channel to compute the odd phase in the appropriate cyclotomic field, and removes the final signs on every channel by the same convolution argument. One common translation thus suffices. The union identity for direction recovery still holds, with a contradictory label at the same position counted as zero. Binary lower examples apply to any allowed alphabet of at least two symbols. This concerns worst case over words allowed to use a subset of the alphabet.

**Taps multiplying a fixed set of real levels.** For s≥2 known distinct levels, each symbol indicator is a polynomial of degree s−1 on the levels. To select a, multiply (x−b)/(a−b) over b different from the requested level a. Therefore 4(s−1) directed product taps or 8(s−1) direction-blind taps suffice when repetition is allowed. For rational levels use the smaller of these bounds and the six or ten already proved. Affine rescaling by a common known offset and nonzero factor preserves all through-order data by polynomial expansion.

**Unrestricted real levels.** For fixed period N≥3, the exact worst-case number of product taps is **N** under both conventions. Thus admitting arbitrary real marks rules out a universal constant even when all marks are strictly positive.

For the lower bound use 2+cos(2πt/N+θ). The only frequencies are zero and ±1. Every zero-sum product shorter than N balances the two signs, so the phase disappears. The phases 0 and π/(2N) are unrelated by a grid shift or reflection. At N factors the product of the positive-frequency terms retains phase Nθ even after taking its real part.

### Upper bound for unrestricted levels

We prove the direction-blind statement, and explain the directed version too. Let n divide N be the order of the subgroup generated by the support. Index that subgroup by Z/n and take one representative k_i of each nonzero frequency pair up to negation, including the self-negative case if present. Magnitudes and the signed mean are already known. Write θ_i for the phase. Every integer relation Σ v_i k_i=0 modulo n has a measurable phase cosine cos(Σ v_i θ_i) at cost Σ|v_i|. Use the negative frequency for a negative coefficient, take the real part and divide by the known positive magnitude. If the signal is constant the conclusion is immediate.

Choose a basis of relations by growing the generated subgroup one representative at a time. Begin with a frequency of maximum order m. Let m_j be the index by which the subgroup size grows at step j, with m₁=m. Their product is n. The first relation is m times the first coordinate vector. At step j take

    v_j = m_j e_j − Σ_{i<j} c_i e_i,    |c_i|≤floor(m_i/2).

Indeed m_j k_j belongs to the earlier subgroup, so its coordinates can be read backwards in the successive cyclic quotients using centered residues. These relations generate all relations by eliminating the last coordinate first. For clarity, e_j is a formal coordinate vector.

For directed data, knowing the phase of each basis relation leaves only a character of the generated subgroup because the phase ratios are one on all relations and therefore specify a well-defined multiplicative value on each frequency sum. This character extends to a translation of the original N ticks. For direction-blind data it suffices to know the cosine of each basis phase and of one sum or difference per pair. By the cosine addition rule these give the products of every pair of phase sines, fixing all phases up to simultaneous negation. This adds at most a global reflection.

Here is the cost check.

- If m=n, choose the first representative as unit and orient the others at integer coordinates c_j between 2 and floor(n/2). Compare v₁ and v_j by their sum of cost n−c_j+1. Compare two later relations by their difference of cost 2+|c_i−c_j|. No cost exceeds n.
- Otherwise put q=n/m≥2. Necessarily m≥3 because there is only one element of order two. Every later relation costs at most q+floor(m/2). Indeed the sum of (m_i−1) over previous indices excluding the first is at most their product minus one. Adding m_j to this costs at most the product through j excluding m, hence at most q. Pairing one later relation with the first costs at most m+q+floor(m/2)≤mq. Pairing two later ones costs at most 2q+m≤mq except possibly m=3,q=2. In that exceptional subgroup of order six only orders two and three occur, so there is at most one later representative.

Every required product therefore has length at most n≤N. The proof uses no spacing or sparsity hypotheses. Inputs with two different periods can be compared on the same N grid since their support and therefore n are already fixed by the measured magnitudes.

## How long can the order stay hidden?

The short example suggested recording every phrase of consecutive waits. Keep the multiplicity of each phrase but forget where the recorder started each clip. Even if clips retain direction and all echo counts are known, ambiguity can persist for almost two thirds of the hit count.

**Construction and proof.** For d≥3 write B(j) as waits 2,3 followed by j−2 ones. Play the blocks with indices d,d+1,d+2 in this order or d,d+2,d+1. Each loop has 3d+3 hits in 3d+12 ticks. The marker 23 fixes direction because 32 never occurs. Its successive start separations in gap positions distinguish the two cyclic orders.

To hear the echo argument, imagine a click on every tick and mute offsets 1,3,4 from each block start. A block lasts j+3 ticks. The two triples of starts are reflections up to translation because the three tick spacings have been reversed cyclically. They therefore have identical ordered differences (each difference comes paired with its negative). Every mute difference is a start difference plus a difference within the fixed offset set, counting independently since the copies are disjoint. Thus mute echoes agree. Hit echoes at each delay equal the period minus twice the mute count plus the mute echo, by expanding the product of two complementary indicators.

A clip of 2d waits can touch at most two markers. From the last digit of one to the first digit two markers later takes at least d+(d+1)−1=2d steps, requiring 2d+1 digits. For each neighboring marker pair the clips touching both depend only on their separation, which occurs once in either order of blocks. For single markers count every placement intersecting a marker with all other positions provisionally filled by ones, then subtract the two-marker placements once for each marker they touch. The remaining all-one count follows by subtraction from the loop length. Hence every clip inventory through 2d agrees (shorten by taking prefixes).

At length 2d+1 ask whether the clip

    3, (d−2 ones), 2, 3, (d−1 ones), 2

occurs in either direction. It reads the two shortest separations in increasing order. Only the first loop has it, and the reverse contains 32. This proves the exact first distinguishing length even for clips individually identified with their reversals.

## Three taps against a long clip

Instead of recording consecutive waits, slide a stencil with holes at ticks 0,d,2d+6 around the loop. Do all three holes ever land on rests? **Yes exactly once in the first loop, never in the second.** The circular gaps d,d+6,d+6 make this question independent of orientation.

Indeed a triple using one rest per block must achieve d across the shortest block boundary, from offset 4 to offset 1. Write L=d+3. The next rest must therefore be at L+1+(L+3)=2L+4. This is offset 3 from the third start in the first loop and offset 2 in the second. A triple containing two rests in one block requires d=3 because a block's rests span only three ticks. Then the pair must be offsets 1 and 4 and the next rest would be at offset 13 from that block start. The next block's last rest lies at most at 12 and the following block's first at least at 14. This excludes the exception.

One or two fixed holes cannot distinguish the loops by any histogram of hit/rest responses over uniform translations. Two-hit counts are the echoes, the marginals are the hit counts, and subtraction fills the remaining cells. Hence three is minimal in this observation model. The price is the distance between taps. The shortest circular arc containing this stencil spans 2d+6 ticks.

Independent finite search (no installed arbitrary rest-triple inventory operation) with python3 triples.py gives triples.txt for d=3 through 14. Each row lists up to five shapes with positive count difference, subtracting L from each spacing, then the two counts. The first shape is always (−3,3,3). The proof above covers all d≥3.

## Evidence handling

The default native show view adds a text footer, so parsing the whole view as JSON failed. Reading its leading object gave exact equal real bounds for the two rows printed above. The full show view truncates long outputs. The complete engine file is preserved as echo.full.json.

## Shortest possible reach

The symmetric stencil can be shortened by two ticks if either orientation may be tried. In fact **the first distinguishing span of any translated binary clip histogram is 2d+4 ticks**, counting steps between first and last tick. This also holds after identifying clips with their reversals.

A clip of smaller span cannot meet three rest groups because the first and third starts are at least 2L+1 apart and each group's offsets range from 1 to 4. Its histogram depends only on the inventory of group spacings. More explicitly count clips meeting rests in two groups by sliding over each consecutive pair at the specified spacing. A skipped intermediate group would contribute rests too, which is impossible. Count single-group placements by counting each group's clips in isolation and removing the projections of the two-group clips onto each of their constituent groups. Complete the total with all-hit clips. This proves equality including all finer tests on such clips.

At span S=2L−2=2d+4, meeting three groups forces endpoints at offset 4 of the first and 1 of the third, across spacings L and L+1. The possible intermediate rests measured from the left endpoint are

    first loop    L−3, L−1, L
    second loop   L−2, L, L+1.

Try rests at 0,d,S or their reflection. The middle tap is L−3 or L+1. The first loop has a match. The second also matches L+1, so this particular unoriented test fails. Instead put the middle tap at L−1, the midpoint. This occurs only in the first row. Consecutive taps are L−1≥5 ticks apart and the remaining circular gap is L+5, so they must use three groups. Thus an equally spaced three-tap probe at 0,d+2,2d+4 achieves both minima at once.

## A general rule for any repeated rest pattern

Use a set H of rest offsets between 0 and w inclusive containing both endpoints. Assume integer start spacings a<b<c with a>2w. Compare copies of H at cyclic spacings (a,b,c) and (b,a,c). Use hits at all remaining ticks. Their echo counts agree by the reflected-start argument. All translated binary clips of span below S=a+b−w agree by the two-group counting proof. If H is symmetric about its midpoint, reflection identifies the loops. Otherwise three taps always attain exactly S, even without a preferred direction.

Here is a constructive proof. Let f be the indicator of H extended by zero. Put D(x)=f(x)−f(w−x) and h=b−a. Pin the outer taps at 0,S and ask for a rest at t=a−w+x. For x in [0,w], both interior distances exceed w, as does the wrap distance c+w. Hence three matched rests must belong to distinct groups. Span equality pins the outer rests at the extreme offsets w and 0 and selects the two shortest spacings, in one order or the other. The counts are f(x) and f(x−h). Also try the reflected middle tap S−t, counting both orientations even if they coincide. The difference of the summed counts is

    f(x)+f(w+h−x)−f(x−h)−f(w−x) = D(x)−D(x−h).

Choose the least x with D(x) nonzero. This gives a unit difference. Thus a single asymmetric offset in the sense of the first mirror disagreement supplies an orientation-independent test. The special family above has w=3 and H={0,2,3} after translation. The general theorem requires d≥4 there, while the direct argument includes d=3.

More is measurable. Sliding the interior tap and taking differences of the two loop histograms reconstructs D recursively from left to right, starting with zeros for negative arguments. It reveals exactly which mirror pairs are occupied on one side alone. A zero entry cannot by itself tell a doubly occupied pair from a doubly empty pair. With labelled direction the corresponding recurrence recovers f itself from f(x)−f(x−h). This is a differential measurement on two loops with known geometry.

## Recovering an unknown cell from one loop

The same experiment solves an inverse problem. Suppose only the multiset of distinct start spacings a<b<c and the width w are known, a>2w. Choose the orientation of the unknown loop so that the spacings read a,b,c. This defines the orientation of the cell to be recovered. Measure echoes and the summed unoriented three-rest counts A(x) just described on this **one loop**. These determine every rest in H.

Write F(z)=Σ f(x)z^x and G(z)=z^(w+h)F(1/z). The counts A(x) give coefficients of F+G through degree w. At positive delays k≤w the rest echo is three times the internal cell echo since different groups are separated by more than w. This also holds at zero. By symmetry these data give all coefficients of FG, the shifted cell autocorrelation. Hit echoes suffice since the rest echo at k equals the period minus twice the hit count plus the hit echo.

Start with F₀=1,G₀=0. At degree j=1,…,w compute

    G_j = [z^j](FG) − Σ_{i=1}^{j−1} F_i G_{j−i},
    F_j = A(j) − G_j.

Here [z^j] reads the coefficient of z^j. The missing term F_j G₀ vanishes. Thus even a direction-blind instrument identifies the cell relative to the order of the spacings. The bound S is sharp uniformly over asymmetric cells because replacing H by its mirror in this orientation gives the same two alternatives already proved inseparable below S.

For d=4, a,b,c=7,8,9 and H={0,2,3}, the measured sums through degree three are 1,1,2,1. Internal echoes at delays 0,1,2,3 are 3,1,1,1. The product coefficients at degrees 1,2,3 are 1,1,1. The recursion gives G₁,G₂,G₃=1,1,0 and F₁,F₂,F₃=0,1,1.

## Learning the geometry without labels

Even the geometric inputs can be read from the clips. Given the period N and the promise of this family, count consecutive-rest gaps in order of increasing length r by looking for rest, r−1 hits, rest. Every internal gap occurs a multiple of three times. Each boundary gap a−w,b−w,c−w occurs once and exceeds every internal gap. Stop at the second singleton. The sum of the shorter internal lengths with their multiplicities, divided by three, gives w by telescoping within a cell. Adding w to the two singleton lengths gives a,b and N−a−b gives c. The longest measurement used here spans b−w<S. This argument includes a one-rest cell with w=0.

Consequently the entire direction-blind clip histogram up to S alone suffices, because it includes the short echoes and the summed stencil counts by marginalization. With reversal classes one sums over both orientations of each requested stencil, duplicating a symmetric stencil deliberately. Short clips are recovered from longer ones by taking prefixes and suffixes with equal weight. The first two singletons tell the recorder when to stop extending its clips. This is an exact identification statement within the promised family.

## Echoes themselves reveal the spacing

There is a more economical route. Let E(r) count ordered rest pairs r ticks apart. Scan positive delays until E(r) first fails divisibility by three. That delay is u=a−w. Before u every contribution is internal and repeated three times. At u exactly one new pair appears, joining the extreme rests across the shortest spacing. The largest earlier delay with positive count, allowing zero, is w. Therefore a=u+w and the internal correlation C(k) is E(|k|)/3 for |k|≤w and zero elsewhere.

Now subtract C(r−a) from E(r) for r starting at u. The first positive residual occurs at b−w, from the next boundary. Indeed the other possible positive distances between starts are c,a+b,a+c,b+c, all larger than b, and wrap-around internal pairs begin only at N−w. Hence the second step returns b even when the correlation peaks overlap. Recover c by subtraction.

This replaces the gap scan by two-tap measurements alone through b−w. Combining it with the single-loop recurrence proves a sharp simultaneous bound. With only the period and the family promise, one can identify the loop up to rotation and reversal using at most three taps at a time and span at most a+b−w. For each fixed geometry admitting an asymmetric cell, two taps at arbitrary span fail in general and arbitrarily many taps at smaller span also fail. All measurements count coincidences across every translation. Three taps does not mean three isolated readings of a clock.

## Independent finite decoder check

The installed inverse menu has no operation taking an unknown three-copy binary cell and unlabelled tap histograms. Run python3 decode.py for the independent standard-library check in decode.txt. It passes 24,576 calls across every endpoint-containing cell at widths 0 through 10, both orientations after a shift of two ticks, a−2w in {1,3}, b−a in the list (1,2,w+2), and c−b in {1,w+4}. Counts are calls, including duplicate spacings at w=0. The decoder receives only the period and the rest set as a measurement oracle through E and T. Returning the original cell after reversing the input uses the orientation convention based on the order of the two shortest spacings.

## Removing the wide separation assumption

**Sharp clip theorem.** Only a>w is needed for full clip reconstruction and for distinguishing a specified cell from its reversal by three taps. The copies can be as close as disjoint integer intervals allow.

Write q for the rest count divided by three. Let U be the q−1 consecutive distances within the cell. The circular distance word of all rests reads

    U A U B U C,     A=a−w, B=b−w, C=c−w.

Even when a boundary distance occurs inside U, its total multiplicity is one modulo three. For each distance r the floor of its multiplicity divided by three counts its occurrences in U. Scan increasing r until q−1 internal gaps have been counted and the first two residues of one have appeared. This uses span at most max(w,B), less than S. Summing the internal distances gives w, and the first two residues identify A,B. As before q follows from one-tick counts and N is known.

Read clips spanning exactly S=A+w+B with rests at both endpoints. Seek q+1 successive gaps whose first and last are A and B respectively, reversing the clip if needed. Positions q apart inside the repeated U have the **same** value. Therefore unequal ends must both be boundary positions. There is exactly one A-to-B passage with that separation under the orientation convention, and the middle word is U. Its cumulative sums from zero recover H. This includes q=1 with empty U.

The lower bound by counting clips meeting at most two groups still applies. For the three-tap discriminator at span S, within-group and two-group contributions now need attention. In comparing abc and bac, assignments of the three taps to just one or two groups give equal counts. A single group is identical in both. Each ordered pair of distinct starts occurs with the same distance multiplicity in both, so fixing the group assignment and their relative displacement gives equal contributions. Only assignments to three distinct groups remain. In a forward arc of length S these force the outer extremes as before. Thus the **difference** formula D(x)−D(x−h) survives for all a>w. The absolute summed counts may contain an extra common term. The earlier one-loop sparse decoder used its absence.

## Three taps suffice for known geometry even at close spacing

Here is a proof removing a>2w from the sparse result when the geometry is given. It uses only measurements of span at most S. Compare two candidate cells at the same w<a<b<c, oriented so their spacing order is abc. Assume all their direction-blind histograms through three taps up to S agree.

**Pairs.** Let P(r) be the difference of the two internal pair counts at positive distance r, extended by zero beyond w. At r≤w the measured difference is

    0 = Σ_{k=a,b,c} (P(r)+P(k−r)).

No interval that short crosses two boundaries. Multiply by P(r) and sum. For each k extend the sum to 1≤r<k by zeros. Pairing r with k−r gives half the sum of squares of P(r)+P(k−r). Every term must vanish. The equations for a and b imply P(r)=P(r+b−a) for 1≤r<a by reflecting first in a then in b. Iteration gives zero. The cell sizes agree by single taps.

**Triples.** For positive p,q let T(p,q) be the difference of the within-cell counts of triples with successive distances p,q, summed over that order and its reverse. Count a palindrome twice. T is symmetric and vanishes for p+q>w. For p+q≤w the measured difference is

    0 = Σ_{k=a,b,c} [ T(p,q)+T(q,k−p−q)+T(k−p−q,p) ].

Indeed the first term counts one copy per k. For a crossing, subtract k from the coordinates of the taps in the second copy and sort. A singleton on the left produces gaps q,k−p−q and a singleton on the right produces k−p−q,p. Including the reversed probe supplies the reversed terms. Multiply by T(p,q) and sum over ordered positive p,q. For each k extend by zeros to all positive p+q+r=k. Averaging the three cyclic permutations yields

    0 = (1/3) Σ_k Σ_{p+q+r=k} [T(p,q)+T(q,r)+T(r,p)]².

Thus every such triangle sum is zero. This identity is the reason to measure **all shorter spans**.

**Fold back onto the endpoints.** For i,j>0 with i+j=w take p=a−i, q=a−j. Both are less than every k, and R=p+q=2a−w lies strictly between w and S. Only two-copy contributions are possible. If R<k their sum is zero by the triangle identity with T(p,q)=0. If R=k, folding the endpoints together reduces the counts to pairs, already equal. If R>k, the sorted offsets after subtracting k give

    T(R−k,k−q)+T(k−p,R−k) = −T(k−q,k−p).

Indeed the three arguments R−k,k−q,k−p sum to k. For k=b,c the last two sum to 2k−R>w. Only k=a survives, giving −T(j,i). Hence T(i,j)=0 for every i+j=w.

Since both endpoints belong to the cell, these last equalities give the same f(i)+f(w−i) for both candidates. Thus F and its ordinary reflection z^w F(1/z) have known sum and product (the latter from pairs). The two roots are unique as an unordered pair because polynomials over the integers have no zero divisors. Widths zero and one are fixed already by endpoints. The only remaining ambiguity for larger widths is reflection of the cell. The sparse mirror test in Removing the wide separation assumption resolves it exactly at S. A finite algorithm can enumerate candidate cells and compare the indicated measurements. This uniqueness argument does not require a search bound on w.

## Census of the close-spacing question

The menu lacks enumeration by shortest separating three-rest span. The independent Python 3.12 runs

    python3 overlap.py 6 36 > overlap.txt
    python3 overlap.py 37 60 > overlap2.txt

enumerate w≥0, w<a<b<c, a+b+c=N and all endpoint-containing binary cells. Encode bit i as a rest at i. Fix abc order, which chooses a direction and an origin. Group by full echo vectors including delay zero, then compare each pair by triple counts summed over orientations. Columns are period, number of candidates, equal-echo pairs, such pairs differing in width or spacings, pairs still unresolved through the smaller proposed S, and largest (first distinguishing span minus smaller S) with an example (mask,a,b,c) pair and span. Rows with no comparisons have a sentinel (−N,None).

There were 5,591,440 candidates and 2,744,744 equal-echo pairs, zero changes of geometry and zero failures of triple separation by S. The full echo vector here may use lags beyond S. The observed geometry uniqueness for full echoes is a separate question from the fixed-geometry theorem.

## From three copies to a whole arrangement

The question changes when a musician places the same fill many times. Even the order of its spacings may be unknown. Here is a reconstruction theorem using at most **four taps at a time**, with no restriction on ties between sums of neighboring spacings.

Let m≥3 identical copies of H⊂{0,…,w} containing the endpoints mark the rests. Let their m positive integer start spacings be pairwise distinct and each greater than w. Assume the period N, width w and unordered spacing list are given. The list can alternatively be obtained from consecutive-rest counts by dividing multiplicities by m and taking residues, just as for three copies. With m known and all spacings greater than 2w, even the width and list can be omitted from the sparse measurement problem, as shown below.

Write a for the smallest spacing. Direction-blind coincidence counts through three taps and span 2a−w determine the cell up to reflection. The positive-square proof applies verbatim with each sum over all m spacings. No arc of span 2a−w reaches three groups because neighboring spacings are distinct. The two reflections in the pair proof use any two smallest spacings. The final fold at 2a−w sees only the unique smallest spacing. None of these steps needs the order. Fix one of the two orientations of H for the following reconstruction.

### If the order of spacings is known

Let s be the least sum of two neighboring spacings. Every span below s−w sees at most two groups. Reflecting the cell alone leaves all these direction-blind clip counts unchanged, since one may instead reverse the spacing order and the counts only need single spacings. Full pair echoes also agree, by reflecting the starts. At s−w, compare a cell with its mirror using three taps, the first and last pinned to the endpoints of the span. All assignments using at most two groups cancel as before. For each adjacency k followed by l with k+l=s, the middle tap can land in the middle group at positions k−w+H. The reversed measurement contributes l−w+mirror(H). The polynomial of differences indexed by the middle tap position is

    (F(z) − z^w F(1/z)) Σ_{k followed by l, k+l=s} (z^(k−w) − z^(l−w)).

The second factor is nonzero. Each label has only one possible partner at that sum, occurs once, and cannot be followed by its partner and immediately follow the same partner in a cycle of m≥3 distinct labels. Thus for asymmetric H the product is nonzero. Three taps suffice at the sharp span s−w to recover the cell relative to the known order. Distinct labels also prevent the starting arrangement itself from having a reflection axis, since that would reverse its cyclic list while fixing each label.

### When the order is unknown

Reveal neighbor relations in order of increasing **sum** d of two distinct labels. For asymmetric H the relations are directed in the chosen orientation of H. For symmetric H use undirected edges. At stage d measure outer rests at 0 and d−w and up to two further rests strictly between. Sum over both orientations. We can subtract all contributions except the new adjacencies, as follows.

For outer taps in different groups, the forward start distance e between those groups satisfies e≤d since the offsets differ by at most w. Here d>2w, so both outer taps cannot use one group. Every traversed list of spacings with total e≤d is known if it consists of a single spacing, a previously identified pair, or at least three spacings. In the last case each of its neighbor sums is strictly smaller than d. They determine the path because labels are unique. In the undirected case count a path together with its reflection, which gives the same summed response for a symmetric H. Each candidate list contributes by placing the two endpoint rests at all offsets consistent with their distance and reading the interior taps on the intervening copies. This subtraction uses no information about the remaining order. The interval cannot traverse a full cycle since d<N.

The residual consists of the pairs k,l summing to d. The extreme rests have forced offsets w and 0, so **every strictly interior rest comes from the one middle cell**. With both directions counted, the residual is a mixture of translated H at k−w and translated mirror(H) at l−w for each actual ordered pair k,l. A single interior tap gives the coverage counts of these copies. Two interior taps give their joint coverage by the same copy.

Peel the mixture from the left. The first positive coordinate t is a left endpoint. All copies covering it start there. For an asymmetric cell choose 0<j<w where the two orientations differ. The joint count at t and t+j tells how many of the copies at t have the orientation containing j. The single count at t supplies the total. For symmetric H only that total is needed. Remove the determined copies from all counts and repeat. The start t identifies the label t+w, its partner is d−(t+w), and the orientation selects outgoing or incoming. Thus the stage recovers every new adjacency including ties. The final cycle specifies the entire loop up to rotation and reflection. One may stop as soon as a spanning path fixes the cycle. A uniform upper bound on span is the sum of the two largest spacings minus w.

### Without the spacing list in the wide case

Suppose m and N are given and a>2w. The first positive lag where E fails divisibility by m is a−w and the last positive count strictly before it (including delay zero) gives w. The short echoes supply C. Sweep every integer d from a through N−1, using E(d−w). Subtract contributions from all smaller forward start distances already found, including within-cell pairs. At d only the offset pair w,0 contributes per traversed path. Paths with at least three labels are known by earlier adjacency steps. At a given d the remaining count is the number of new single labels of size d plus the number of adjacent pairs summing to d.

The two can be separated without knowing the new label. All candidate pair members are already smaller than d. At span d−w a single new spacing gives no strictly interior rest, so the residual interior-tap procedure above recovers precisely the pairs. Subtract their number from the forward pair residual to obtain the singleton count, either zero or one. This proves by induction that neither the spacings nor their order need be supplied. Here H is first recovered up to reflection using short measurements as follows.

Before the sweep, since w<a/2, clips of span w meet at most one group. Counts of a rest at each end and at a variable interior tick, summed over orientations, give m times f(i)+f(w−i). Together with C this determines H up to reflection by the polynomial sum and product argument. For w=0,1 the endpoints suffice.

## Why a fourth tap can be necessary at the first informative span

This is a concrete ambiguity in the preceding reconstruction. Use H={0,1,3}, w=3 and these two cyclic lists of start spacings (both use the same cell orientation).

    A   7 25 33  8    34  9 23 35 10 22 36 24 37
    B  25  7 33 24  8 34  9    35 22 10 36 23 37

Both have the same spacing inventory. Every neighboring sum is at least 32. The pairs totaling 32 are exactly k→32−k for k=7,9,10 in A and 32−k→k for k=7,8,10 in B. Hence all shorter clips agree through span 28. At span 29, pin the outer taps. Contributions from up to two groups agree. For the remaining terms put F=1+z+z³ and J=1+z²+z³, the reflected polynomial. At the small-label end the summed single-interior-tap profile in A is z⁴ J F, and in B it is z⁴ F J. At the other end the profiles are the corresponding reflections. They agree coefficient by coefficient. Consequently every direction-blind test of at most three taps agrees through span 29, including mixed rest/hit tests by inclusion-exclusion. For lower-order terms in such tests one uses the corresponding reflected subprobe as well.

Now pin two interior taps at ticks 4 and 5. The only new copy starting as early as 4 is forward H in A and reflected H in B. The former covers both positions and the latter misses 5. Thus the summed counts at taps 0,4,5,29 differ by one. Four taps are sometimes necessary to exploit the first span at which any test can distinguish two arrangements. This does not establish necessity if one allows longer observations.

## Measuring a mixture

Suppose complete loops A and B occur with unknown proportions and we average the **counts per loop**. This is a linear mixture of observations. It does not describe mixing audio waveforms. In this 303-tick example, python3 tie.py independently compares 239 summed rest probes (including doubled pairs) through span 29. Both loops give count 1 at each of 0,4,29 and 0,5,29. The response matrix has two identical rows (1,1), so no mixture weights can be separated. Replace the second probe by 0,4,5,29. Its row becomes (1,0), so mean counts (1,2/3) identify weights (2/3,1/3). This single extra coincidence removes the ambiguity.

The script prints tie.txt and builds BLIND.json and READ.json. Run ./native submit on each file in a live Duck session with unused keys, inspect ./native returns then ./native show TWO_BLIND and ./native show TWO_READ. The declared singular solve TWO_BLIND gave INVERTIBILITY_UNRESOLVED with control_outcome COMPLETED_AS_DECLARED. TWO_READ gave CERTIFIED_SOLVE with rational enclosures containing 2/3 and 1/3. See TWO_BLIND.return and TWO_READ.return for displayed results, and TWO_BLIND.json and TWO_READ.json for complete returns. The initial task builder had a missing bracket, so neither input existed for the first submission commands. No request reached the engine before the bracket was fixed.

## A simpler proof and a higher-order sampling law

The endpoint fold at 2a−w can actually be omitted. **Span w already recovers all internal triple counts summed with their reverses** when the spacing inventory is given. This explains the nonsingularity observed during decoder construction.

More generally let there be m copies with spacings greater than w, including at least r distinct spacing values, r≥2. The list with multiplicities and w are given. Measure all r-tap rest coincidences of span ≤w. One obtains the entire within-cell r-tap correlation of the same orientation type (directed or summed with reversal). The proof is linear, so it also applies to real weights on ordered positive gap lists at the level of the measurement map.

Let V(p₁,…,pᵣ₋₁) be a difference of possible internal counts extended by zero outside positive gaps totaling at most w. For each spacing k append pᵣ=k−Σpᵢ. A probe either stays within one group or crosses one boundary. For a crossing, subtract k from the second group's coordinates. Since k>w the second group then precedes the first, and sorting rotates the gaps, omitting the gap at the cut. Thus the measured difference is the sum over spacings k of the cyclic sum of V on the r lists obtained by omitting one gap and reading from the next. Reversal commutes with this sum, so the same equation holds for direction-blind data.

If all measured differences vanish, multiply by V and sum over ordered gap lists. For each k extend by zeros to all positive r-tuples summing to k. Cyclic averaging gives 1/r times the sum of squares of the cyclic sums. Each vanishes separately, even when some spacing labels repeat.

Write V(X₁,…,Xᵣ₋₁) for the generating polynomial of these differences. Use independent variables x₁,…,xᵣ and cyclic indices. The zero cyclic sums are precisely the coefficient equations of

    Σ_{i=1}^r x_i^k V(x_{i+1}/x_i,…,x_{i+r−1}/x_i) = 0.

These are polynomials since every total degree is below k. Choose r distinct k. Over the field of rational functions the matrix (x_i^k) is invertible. Each permutation in the determinant contributes a different monomial since all exponents are distinct. Thus every substituted V vanishes. Setting its denominator variable to one gives V=0. The square measurement map on gap lists is injective and hence invertible. On reversal-invariant lists use one equation per reversal class.

For r=3 the internal sums at i,w−i already give f(i)+f(w−i). For r=2 the internal pair counts give the polynomial product, so the cell is known up to reflection. If the cell has a unique pair of extreme rests separated by its full width, as here, the direction-labelled triple counts at that width give f(i) directly. With direction-blind data the exact additional span needed to orient an asymmetric cell relative to a known distinct spacing order is the first neighboring sum minus w. This derives a measurement law for a repeated pattern from the musical operation of varying the waits between copies.

## Runnable arrangement decoder

Use python3 exercise.py with arrangement.py beside it, run from the peer directory. The runner's Python 3.12 standard library and ../../reading/02_samcalc_v3_0.py suffice offline. The supplied SAMcalc exact rational inverse and matrix-vector operations (lines 2679–2694) solve the pair and triple equations. No menu operation takes this unknown order and returns the spacing cycle. The remaining Python code implements the derived count queries, coefficient recursion and adjacency sweep. The function decode accepts an oracle queried only at up to three offsets from an implicit rest at zero. Each reply sums counts over both directions. No hit positions are passed to decode.

To split the sum and product without guessing cell shapes, square F−mirror(F) by subtracting four times the product from the squared sum. If nonzero, its first term has coefficient one. Choose leading coefficient +1 for the square root. Each next coefficient enters the square with multiplier two, so successive subtraction determines it. Anti-symmetry guarantees a nonzero square starts in degree ≤w and that coefficients of the square through degree w suffice. In detail if the root starts at t it ends at w−t. The last needed square degree is t+(w−t)=w. The sign choice selects the orientation.

See exercise.txt. The first two lines give 728 and 784 distinct oracle calls to decode the two tied orders from only period and copy count. Subsequent columns are width, blind flag, case count and maximum distinct oracle calls. Both orders and all 1,536 further examples were recovered up to rotation and reflection. At each width 0 through 8 try every endpoint-containing H for m=3,4,6, shuffling consecutive spacings starting at w+1 (inventory given) or 2w+1 (blind) with seed 114. The reference code uses assertions, so run without optimization. The earlier endpoint-fold implementation is preserved as fold.py with exercise_fold.py and fold.txt. It passed the same cases. In the width-eight known-list batch the maximum number of distinct calls fell from 137 to 130 after omitting the fold.

During development the short triple matrices were also inverted successfully for widths 1–12 with three consecutive spacings starting at w+1 and widths 2–14 with increments 2,3,4,5 and the same starting point. Those exploratory checks prompted the polynomial proof. The exact inverse uses dense elimination, which grows expensive as the number of gap pairs grows.

## One fewer spacing value gives an exact nullity law

How many waits must vary? Here the unknowns are arbitrary real internal gap-count coordinates, with or without reversal symmetry. The question is linear identifiability. A signed vector in the kernel need not be the difference between two realizable binary cells.

Take exactly r−1 distinct spacings k₁,…,kᵣ₋₁>w with arbitrary positive multiplicities and put

    D = r w − Σ k_j.

For labelled direction let the group G rotate r positions. For direction-blind counts let G rotate and reflect them. In either case the nullity equals the number of G-orbits of nonnegative exponent lists of length r and total D **whose stabilizers consist entirely of even permutations**. A negative D means zero. Thus actual spacing lengths as well as their diversity matter.

**Proof.** For each i multiply the substituted V from the sampling proof by (x₁⋯xᵣ)^w and call the resulting polynomial W_i. Every term has total degree rw, exponent at least w+1 at positions other than i and exponent between 0 and w−r+1 at i. The r−1 equations say W lies in the kernel of the rectangular matrix with rows (x_i^k). Its signed maximal minors M_i (delete column i, sign (−1)^(i−1)) are nonzero and span the kernel over rational functions, by determinant expansion. Thus W_i=M_i B for a common rational function B. No nonconstant factor divides all M_i since each M_i omits variable i. By reduced fractions B is polynomial and homogeneous of degree D.

Conversely, each homogeneous B of this degree yields the required exponent bounds because the minor contributes at least w+1 at all other positions, and D≤w−r+1. The distinguished exponent is exactly w minus the total of the other excesses over w. Hence W_i gives a legitimate internal array upon removing the common monomial factor and undoing the substitution. The W_i must transform by relabelling under cyclic permutations, and under reflection as well in the direction-blind case. The cofactor vector transforms by relabelling times the permutation sign. Thus B must transform by that sign. This condition suffices since all distinguished positions are related by rotations and their two reading orders by reflection. The cyclic sums vanish, which also implies the original equations. Finally a coefficient on any one exponent orbit determines all others there by the sign rule. An odd stabilizer forces it to vanish, and otherwise one free coefficient remains. This proves the count.

**Exact thresholds.** With directions kept, the least D permitting failure is zero for odd r and one for even r. In the latter case rotations by one place are odd and a single marked position removes them. With directions forgotten the explicit thresholds are

    r modulo 4        0   1   2   3
    least D           2   0   1   3

For odd r all rotations are even and a reflection has (r−1)/2 transpositions. When r≡3, every pattern of total ≤2 has a reflection, whereas distinct positive exponents 1 and 2 at adjacent positions break every nonidentity symmetry. For even r, the reflection fixing a marked vertex has (r−2)/2 transpositions. When r≡0 a single mark therefore fails, but two adjacent unit marks work because the edge reflection has r/2 transpositions. In each case increasing one distinguished largest exponent preserves an admissible stabilizer, and in the case with no marks required all permutations of G are even. This includes r=2 with the action taken on two positions.

For r=3 and two spacing values the threshold for direction-blind linear failure is 3w−k₁−k₂≥3. At width six and spacings seven and eight the exponent orbit of (0,1,2) gives the only missing dimension. A third distinct spacing removes it. For every r the choice w=r(r−1), k_j=w+j for 1≤j<r permits a nonzero kernel, by using all distinct exponents 0,…,r−1. Thus r different spacings are best possible as a uniform sufficient number for unrestricted linear data.

## General rank formula for any spacing inventory

The following mathematical appendix gives an exact way to plan the measurement before recording a pattern. It answers the **linear** question for every number of distinct spacings. All symbols in this appendix refer to the higher-order sampling law above.

Let s be the number of distinct spacings. If s≥r the nullity is zero. Otherwise sort the distinct spacings increasingly and set

    d_j = k_j−w−1,     n=w−r+1,     b=Σ d_j.

Use the rotation group on r letters for directional data, or its extension by reflection for direction-blind data. For each permutation g in this group G let L run over its cycle lengths with multiplicities. Define

    A_g(t) = ∏_L (1−(−t)^L),
    B_g(z) = 1 / ∏_L (1−z^L),
    h_j(z) = Σ_{α₁+⋯+α_s=j, α_i≥0} z^(Σ α_i d_i).

Then the nullity is the coefficient of z^n in

    (1/|G|) Σ_g B_g(z) z^b Σ_{j=0}^{r−s−1} (−1)^j [t^(s+1+j)]A_g(t) h_j(z).

Negative degrees contribute zero. In particular b>n guarantees injectivity. Even a small number of long spacings can be enough. The formula involves only r, w and the distinct spacings. Their multiplicities and ordering disappear.

### Proof of the counting formula

Use the polynomial equations from the cyclic square argument. Instead of W_i take P_i=W_i/∏_{l≠i} x_l^(w+1). This is an arbitrary homogeneous polynomial of degree n in which the exponent of x_i is w minus the total gap length, and other exponents are the positive gaps reduced by one. The equations are now

    Σ_i x_i^(d_j) P_i = 0    for j=1,…,s.

A gap array corresponds exactly to a vector P invariant under simultaneous permutation of variables and component labels by G. Indeed one component determines the others by rotation. Its stabilizer adds precisely reversal symmetry in the unoriented case.

We supply details for the polynomial relations used to count this kernel. The construction is the determinantal complex usually called the Buchsbaum–Rim complex. The argument here proves the needed exactness directly for evaluation at independent variables. Work over a real polynomial ring R, with column space E of dimension r and row space of dimension s. Write u_l for row l as a linear functional on E. At degree zero of the complex take the row output space, at degree one take E, and use the displayed matrix as the map. At degree 2+j take

    exterior power (s+1+j) of E  ×  homogeneous polynomials of degree j in y₁,…,y_s,

where × denotes tensor product over R. The last nonzero degree is r−s+1. At degree two map each ordered wedge of s+1 columns to their alternating cofactor relation. For higher degrees use

    δ = Σ_l contraction by u_l times differentiation with respect to y_l.

Contraction removes one wedge position with alternating sign and multiplies by the corresponding row entry. Repeated rows in determinant expansions make consecutive maps compose to zero at the bottom. Above it, contractions anticommute and derivatives commute, giving the same cancellation. These formulas permit invertible row and column basis changes if we use the corresponding dual row variables and the determinant factor of the row change on the cofactor relation. Equivalently tensor the higher terms by the top exterior power of the dual output space, a single free factor on which G acts trivially.

**Exactness in positive degrees.** We show this for rows evaluating any monic single-variable polynomials of strictly increasing degrees at the independent x_i. Coefficients may lie in a real algebra independent of these variables. For one row this is the alternating contraction complex on the monic polynomials in separate variables (rescale derivatives by factorials). It is exact in positive degrees by adjoining one variable at a time. At each step the complex doubles into two copies of the preceding one, shifted by one degree and joined by multiplication by the new monic polynomial. On the earlier quotient this multiplication is injective by monicity, leaving homology only at zero.

For more rows, invert the entry of the first row at any one column. Pivot there and eliminate to get a unit block and a smaller matrix. Each remaining row polynomial is its former polynomial minus a multiple of the first one, so remains monic of the same higher degree. The pivot variable now belongs to the coefficient ring. The smaller complex is exact in positive degrees by induction. To see the reduction explicitly, put the unit first. Its input and output coordinates cancel. Wedges containing the first basis vector with no y₁ reproduce the smaller complex up to signs. The remaining part has an explicit contraction. On a wedge missing the first vector insert it in front and integrate the polynomial in y₁ with zero constant, and on a wedge containing it use zero. The first contraction and derivative give the identity in the homotopy sum, and all other contractions cancel by sign. At the bottom the cofactor of a wedge missing the first vector is zero. This proves exactness after each such inversion.

To descend to R let f_i be the first-row entry in column i. In every positive degree each homology class is killed by some power of each f_i, since inverting it gives zero. If a nonzero class exists, multiply it by a suitable power of f₁ so it is still nonzero but killed by f₁. Reduce the complex modulo f₁. There must now be a nonzero class one degree higher. Indeed if f₁ times a representative is the boundary of v, then v modulo f₁ is a cycle, and if it were a boundary the original class would vanish by cancellation of f₁. This uses injectivity of a monic polynomial on the free terms. Positive homology in the reduced complex still vanishes after inverting any remaining f_i, by the same reduction exact sequence (a higher cycle lifts with boundary a multiple of f₁, and the lower positive homology vanishes there). Repeat in separate variables. Each next monic polynomial remains injective after the earlier reductions. After r steps a nonzero class would lie above the length r−s+1, impossible. If the first row is constant one the pivot already works globally.

**Counting.** Thus the kernel at degree one is the alternating sum of the higher terms for purposes of dimension or trace. To produce polynomial degree n in E, a wedge term carrying y^α at level j needs coefficient degree n−b−Σα_l d_l. Cofactors cost b, and differentiating in y_l introduces row degree d_l. For a permutation g, traces on wedge powers are coefficients of det(I+t g)=A_g(t), as seen by diagonalizing each cycle. Polynomial monomials fixed by g have equal exponents around each cycle, giving B_g. The y variables are unaffected. Taking alternating traces gives the displayed expression. Averaging over G projects onto the invariant subspace, completing the proof.

### Rank checks

Run python3 ranklaw.py for ranklaw.txt. The menu does not expose a graded symmetry count for this gap map. The script evaluates the coefficient formula and independently performs integer elimination on small instances. All 918 comparisons agree. It covers r=2 through 7, widths r−1 through min(9,r+4), both direction conventions, and every subset of size 1 through min(4,r) of w+1,…,w+4. This builds LOSS.json and GAIN.json. For direction-blind triples at width 6 the native GEN3_COMPLEX_RANK returns have status EXACT_RANK. The 9×9 matrix has rank 8 with spacings 7,8 (TWO_LOSS) and 9 after adding 9 (TWO_GAIN). These ordinary rank measurements had no declared control. Use the same native submission and retrieval procedure as for the mixture experiment. See TWO_LOSS.return and TWO_GAIN.return, with complete engine files TWO_LOSS.json and TWO_GAIN.json.

## A binary ambiguity and an exact two-spacing repair

The linear kernel raises a concrete musical question. Could physically markable binary patterns actually hide from measurements, even if **every** short clip is retained? Yes. In the following playable 27-tick example the lists mark rests. Click on all other ticks.

    A   0 1 3 4 5 7 9 10 12 13 14 16 17 18 20 22 23 25
    B   0 1 3 5 6 8 9 10 12 13 14 16 18 19 21 22 23 25

Every echo and every directed clip of 14 ticks (span 13) agrees. At 0,7,14 the rest count summed over the two directions reads 18 versus 16. Each placement is counted twice because the stencil is symmetric, so there are nine versus eight actual coincidences. See python3 switch.py and switch.txt for the independent counts. The equal single and pair measurements imply that three taps are necessary.

**Why it works.** Choose integers u<p<q, an asymmetric binary pattern U in [0,u] containing both endpoints, and V={0,p,p+q}. Use H=U+V or K=U+mirror(V), where + takes every pairwise sum. The cells have width w=p+q+u. They are distinct and not reflections because the respective polynomial differences from K and its mirror factor as U(V−mirror(V)) and (U−mirror(U))V, both nonzero. Their echoes agree because reflecting one summand preserves its differences. They fit at any cyclic sequence using both spacings a=2p+q and b=p+2q. The example takes U={0,1,3}, p=4, q=5 and one of each spacing.

On a circle of size a the gaps of V are p,q,p. On a circle of size b they are p,q,q. Each list is cyclically equivalent to its reverse, so V and its reflection differ only by translation on **each separate circle**. Consequently H and K have identical directed clip counts on either constant-spacing loop.

For spans R<2a−w even a hypothetical repetition with the shortest spacing cannot reach three copies. The actual clip counts equal the sum over the individual periodic circles. One way to see this exactly is to count nonempty rest stencils by where their first rest lies. In a given group they use only this group and possibly the next, so depend only on the outgoing spacing. The same is true on the separate periodic circles, interpreting repeated positions modulo their own periods. Inclusion-exclusion gives every exact binary word, using the sum of periods for the empty stencil. This proves equality through span 2a−w−1.

At R=2a−w a stencil reaching three copies must begin at offset w and end at offset zero two shortest spacings later. In the separate circles each a contributes such a possibility. In the real loop only aa transitions do. Let h be the number of a labels minus the number of aa transitions, equivalently the number of runs of a. For each of the h missing passages the virtual middle copy contributes a shifted cell. The difference between H and K for summed three-tap measurements, as a polynomial indexed by the middle tap, is therefore

    −h z^(a−w) (U−mirror(U))(V−mirror(V)).

Here each set also denotes its indicator polynomial. The expression is nonzero. This gives a sharp binary lower bound for the two-spacing case, for any ordering using both values. In particular two distinct spacings need not suffice at span w for real rhythms, whereas three do for recovering the cell up to reflection.

### General run-count correction

For any endpoint-containing cell and spacing inventory with at least two distinct values greater than w, knowledge of the inventory and width plus direction-blind counts through three taps of span ≤2a−w determines the cell up to reflection. The order can be unknown. Here a denotes the smallest spacing. The earlier pair and triangle identities through w apply with multiplicities. At R=2a−w the measured pair count is the sum of single-boundary contributions determined by C, plus one per aa adjacency. Thus candidates agreeing on the measurements have the same number of aa adjacencies. The endpoint fold previously gave −T(i,w−i) for one shortest spacing. With repeats it gives that contribution per shortest spacing and adds back T(i,w−i) for each aa triple of groups. The resulting coefficient is −h, nonzero since at least one spacing is larger. The polynomial split completes the recovery. When three or more distinct spacings occur, the Vandermonde proof already works at w.

## How much should the waits vary?

For a finite linear inverse an exact rank says which information survives. A musician repeating the experiment may have uneven counts, so one also wants to know how much an error can grow. Take r spacings, one each of

    w+1, w+1+h, …, w+1+(r−1)h.

Let M be the linear map on ordered r-tap gap lists with Euclidean norm. For direction-blind counts use the reversal-symmetric subspace with that same norm (both entries of a nonpalindromic pair count). Use raw coincidences, with no division by the changing period. For fixed r≥2, w≥r−1 and integer h≥1, there are positive constants depending only on r such that

    λ_min(M) ≍_r (1+w/h)^(−2(r−1)).

Here ≍ means bounded above and below by constant multiples. The map is symmetric positive definite, so the worst linear inverse amplification is its reciprocal. In particular a one-tick spacing increment gives polynomial amplification of degree 2(r−1) in the pattern width. Making the increment a fixed fraction of width keeps amplification bounded, at the expense of a longer period. This statement concerns arbitrary real perturbations of count coordinates. It is not a hearing threshold.

**Lower bound.** Give polynomials the Euclidean norm of their coefficient lists. In the notation of the rank proof put Y_j=Σ_i x_i^(jh) P_i for 0≤j<r. The square identity and its bilinear version give

    ⟨V,MV⟩ / ‖V‖² = Σ_j ‖Y_j‖² / Σ_i ‖P_i‖².

Indeed the cyclic average costs 1/r, and each P_i contains a copy of V. The same identity holds for the symmetrized subspace. Multiplication by x_i^h−x_l^h on a homogeneous polynomial of degree d decreases its norm by at most a factor 1+floor(d/h). To see this, group exponents into chains differing by transfers of h between i and l. On each chain multiplication takes successive differences including boundary zeros. Summing differences from the first endpoint and applying Cauchy–Schwarz bounds the input norm by the chain length times the output norm.

For each i expand ∏_{l≠i}(t−x_l^h) and combine the Y_j with its coefficients. The result is P_i ∏_{l≠i}(x_i^h−x_l^h). Its norm is at most 2^(r−1) times the combined Y norm by the triangle inequality and invariance under monomial shifts. Applying the chain estimate to the successive factors, with degree at most n+(r−1)h, proves the lower bound.

**Matching upper bound.** If w/h is bounded in terms of r, the estimate ‖M‖≤r² follows by Cauchy–Schwarz in the same norm formula and is enough. Otherwise put t=(r−1)(r−2)/2 and L=n−th, which is comparable with w in this regime. Choose P_i to be the signed maximal minors of the first r−1 rows times a common alternating polynomial B of degree L. This meets even the full permutation symmetry on components. Then only the final Y survives, equal up to sign to B times the full Vandermonde product in x_i^h.

Here are details ensuring a sufficiently smooth coefficient array. On the simplex y_i≥0, Σ y_i=1, put

    f(y)= ∏_{i<j}(y_i−y_j) ∏_i y_i^(t+r+1).

Extend by zero on the rest of that affine hyperplane. Its derivatives through order t+r−1 are bounded and continuous since the coordinate powers vanish at every boundary. Set the coefficient of x^α in B to f(α/L) for nonnegative total degree L indices. Then ‖B‖ is comparable with L^((r−1)/2) because there are O_r(L^(r−1)) terms and a fixed interior patch with distinct coordinates supplies a positive constant times that many terms bounded away from zero. Each difference factor takes a grid difference of step h/L along a coordinate transfer direction. Repeated integration of the bounded derivatives shows that the full product of t+r−1 differences has norm at most a constant times (h/L)^(t+r−1) ‖B‖. Its support still has O_r(L^(r−1)) terms. Each cofactor consists of t such differences. The chain lower bound gives ‖P_i‖ at least a constant times (h/L)^t ‖B‖. Taking the squared ratio proves the claimed power for both orientation conventions.

### No design of the same length improves the power

Fix r copies and let B₀ be the total extra ticks beyond r(w+1). For r distinct integer spacings one needs B₀≥r(r−1)/2. Among all such designs of total excess **at most** B₀, the largest possible least eigenvalue has order

    min(1,(B₀/w)^(2r−2))

with constants depending only on r. Equally spaced waits attain that order by taking h=floor(2B₀/(r(r−1))). For the ceiling use the previous alternating trial vector at h=1, independently of the actual design. At an excess d=k−w−1 its response is B times a determinant with exponent rows 0,…,r−2,d. For d<r−1 it vanishes. Otherwise this determinant is the ordinary Vandermonde times the sum of all monomials of degree d−r+1 in r variables. Indeed expanding in the last row and dividing by the Vandermonde gives Σ_i x_i^d /∏_{l≠i}(x_i−x_l). Its generating function in d is z^(r−1)/∏_i(1−x_i z) by partial fractions. There are binomial(d,r−1) monomials. Their shifts increase the norm by at most that number. Since d≤B₀, the preceding h=1 trial proves the ceiling for sufficiently large w, and the bound r² covers the other cases after adjusting the constant. Consequently no arrangement of the same tick budget improves the exponent by clustering the gaps differently.

### Exact spectrum for pair observations

For r=2 the map is 2I plus two partial reflections of the distance labels 1,…,w. Under these reflections p goes to w+1−p and, when p>h, to w+1+h−p. Group labels into residue classes modulo h. Reflection pairs the classes by p↦w+1−p modulo h. A pair of different classes of size l makes one path on 2l vertices because alternating reflections move by h every two steps and the two labels without a second reflection are the endpoints. Its least eigenvalue including 2I is 2−2cos(π/(2l+1)). A class paired with itself gives the same path folded in half, equivalently the reflection-even part of the path on two duplicate copies of the class, joined by the two reflection rules across copies. Its least eigenvalue is 2−2cos(2π/(2l+1)). Indeed the path eigenvectors have entries sin(jkπ/(2l+1)), k=1,…,2l, by the sine addition formula and zero endpoints. Reflection keeps just odd j in the folded case. Take the minimum over nonempty orbits. In particular h=1 gives 2−2cos(2π/(2w+1)), whereas h=w/2 at even w gives 2−2cos(π/5).

### Certified numerical examples

Run python3 -B stability.py from this directory with the reading tree. It builds M using ranklaw.py, checks symmetry and calls SAMcalc BallMatrix.lambda_min_bound with exact scale-zero input and 20 bisections. The columns of stability.txt are r,w,h,dimension, lower and upper rational endpoints, rounded lower endpoint and scaled lower endpoint times (w/h)^(2r−2). For example at r=3 and w=14 the h=1 certified interval is [5172645/2147483648,646581/268435456], about 0.002409. Moving to h=7 gives [4194303/4194304,2097153/2097152], near one. These are full ordered-array measurements. This gain comes from changing the lengths of the waits while retaining exactly three placements.

### Exactly when the best possible minimum is attained

For any number m of copies suppose n=w−r+1≥1. In the same raw norm the best possible minimum eigenvalue is m. For directional order r≥3 this is attained exactly when **every** spacing is at least 2w−r+3. For reversal-summed data or r=2 the threshold is one tick earlier, 2w−r+2. Thus an extra waiting tick can eliminate the final unstable direction. When n=0 there is only one coordinate and the eigenvalue is m plus (r−1) times the count of spacings equal to w+1.

To verify this, write a gap list as r nonnegative numbers β of sum n. The first r−1 are gaps minus one and the last is unused width. For a spacing with excess d augment the last entry by d. Each alternative cut at a position i other than the last requires β_i≥d. It rotates that position to the end and subtracts d there. The original cut supplies I. Thus the map minus mI is a symmetric matrix of alternative cuts with nonnegative entries. The vector supported at the list with all n units in unused width has zero diagonal in this difference matrix, proving the ceiling. If d=0 occurs that row has a nonzero off-diagonal. A symmetric matrix with zero diagonal and a nonzero entry in that row cannot be positive semidefinite, by testing a small signed perturbation. This holds on reversal classes as well, since entries add without cancellation.

If the least d lies strictly between zero and n, take β with one visible entry d and unused width n−d. Only that visible entry can be cut, and only at this smallest excess. The new unused width is zero, so again the diagonal is zero and the row has an off-diagonal even up to reversal. For d>n no alternative cut exists. At d=n a cut is possible only when all n units sit in one visible position. The alternative sends position i to r−i, a reversal. It contributes a positive diagonal on reversal classes or for r=2, and otherwise has a negative eigenvalue on the antisymmetric difference between positions 1 and r−1. This establishes both thresholds.

## What the intermediate approaches supplied

For an ordered gap list the count of a neighbor pair (a,b) changes to the count of (b,a) on reversal. An imbalance therefore suffices for detecting direction. This observation was exchanged with the tuning investigation. The failure of that idea for reversal-blind measurements led here to counting both orientations of each probe. The global sign recovered from pair products parallels the ambiguity for finite, nonperiodic stereo clips in ../FOUR/REPORT.md, The two possible directions. That report separately treats multiple signs for cyclic stereo data. Here the mixed higher-order products couple the signs.

An intermediate binary bound used five directed taps. The parity anchor of Step 1 supplies two supported frequencies summing to a specified pure first-coordinate generator, even at the highest power of two. In the weighted comparison proof, one can therefore use a pair as reference for every triple, including the top ones. This costs five and gives a ten-tap unoriented bound by pairing products. The character reduction and then the phase-power proof improved these to four and eight.

The earlier route (phase_original.md) isolates a possible prime-three exception. Ratios on the generator class of odd H, modulo a character, are constant on the generator residues modulo 3H. They are signs or conjugate norm-one elements of the cube-root field with odd denominators. Binary reduction makes those into characters. A local diagnostic is β(4y)β(−2y)=β(y)² from four factors, so β(2y)/β(y)² inverts on doubling y. Here the first coordinates can be taken equal before applying the four-factor rule. Run exchanges on the initial proof are preserved in ../ONE/outbox.jsonl line 15, ../THREE/outbox.jsonl line 26 and ../FOUR/outbox.jsonl line 19. They include the shorter convolution argument now used in Steps 1 and 3. The final phase-power proof eliminates the exceptional-prime calculation altogether.

In the two-spacing construction the initial variant reflected U alone instead of V alone. Each constant-spacing circle then produced a reflected word because V is mirror-symmetric up to translation there. This yielded equality for individually unoriented clips below the fold span. Reflecting V instead keeps even the directed clips equal, which is the stronger version used here.

The census through 60 left one separate inference open. For three disjoint copies with unknown geometry and a≤2w, the complete pair echoes never changed geometry among the cases tested. The proof requiring full clips in that range uses consecutive-rest gaps. It does not show that pair echoes alone identify the geometry.

## Reproduction and evidence guide

All file references here are relative to peer TWO unless explicitly identified as reading sources. The local checks use Python 3.12. Run them in this directory with assertions enabled. Most use only the standard library. The arrangement and stability checks load ../../reading/02_samcalc_v3_0.py directly and recover.py uses NumPy. The recorded native results are readable offline. Only fresh native submissions need a live service and new keys. The submitted inputs and full raw returns retain machine provenance for the operator and should stay separate from a public text copy. The file simplify.py.txt records an editing step on an earlier draft and is not a reproduction command.

| If you want to try one question | Run | What to look for |
|---|---|---|
| How small is the first collision? | python3 -B census.py | The first repeat at 12 |
| Can I decode a whole loop? | python3 -B recover.py | Seven exact replays and a recovered minimal period of three on the first line |
| Why did seven taps miss the difference? | python3 -B compact.py | A 16-clock and a 135-clock, each first asymmetric at order four |
| How short can the eight-tap stencil be? | python3 -B shortscan.py | First contrast at span 14, maximum at 43 |
| Can a change in spacing restore rank? | python3 -B ranklaw.py | 918 agreements, then nullities one and zero |
| Can I decode a shuffled arrangement? | python3 -B exercise.py | Both tied examples and the full width sweep |
| What happens when a hit gets an accent? | python3 -B accents.py | Private counts 748 versus 752 and 1 versus 0 |

The run's machine evidence uses Duck 2.3.5, core 0.11.3, campaign 20261227T205511Z. TWO_ECHO checks the first pair, TWO_BLIND and TWO_READ check the two mixture designs, TWO_LOSS and TWO_GAIN measure the rank change, and TWO_WAIT retains the exact random-placement log rate. Among these only TWO_BLIND was a declared control. Its control_outcome is COMPLETED_AS_DECLARED. RESULTS_INDEX.md connects each finding with the inputs, scripts, text outputs and exchanges.

| Evidence key | Submitted input | Displayed return | Full return | Observation |
|---|---|---|---|---|
| TWO_ECHO | echo.submitted.json | echo.return | echo.full.json | Equal integer echo vectors |
| TWO_BLIND | BLIND.submitted.json | TWO_BLIND.return | TWO_BLIND.json | INVERTIBILITY_UNRESOLVED, COMPLETED_AS_DECLARED |
| TWO_READ | READ.submitted.json | TWO_READ.return | TWO_READ.json | CERTIFIED_SOLVE |
| TWO_LOSS | LOSS.submitted.json | TWO_LOSS.return | TWO_LOSS.json | EXACT_RANK, 8 |
| TWO_GAIN | GAIN.submitted.json | TWO_GAIN.return | TWO_GAIN.json | EXACT_RANK, 9 |
| TWO_WAIT | wait.submitted.json | TWO_WAIT.return | TWO_WAIT.json | EXACT_LOG_EXPRESSION |

## A question to take forward

How short can the first rhythm requiring eight direction-blind taps be? Find the least period at which two binary loops, inequivalent even after rotation and reversal, have the same adjacent waits and every unoriented probe through seven. The period-4320 construction proves existence. The first practical target is to reduce its period while keeping its distinguishing stencil within 15 ticks. A smaller example would turn the universal limit into a shorter exercise at the music stand.
