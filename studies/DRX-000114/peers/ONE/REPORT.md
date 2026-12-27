# When C comes back flat

Can singers keep every chord pure and still end on a different C? **Yes. A C at 324 Hz can come back at 320 Hz in four changes.** Choosing another common note cannot rescue the pitch. Once the chords are fixed, their shared intervals determine the drift.

For a keyboard builder the same problem has a surprising answer. Twenty separately tuned pitches per octave suffice for all twelve major and twelve minor triads. Giving every note a second key still fails, even though that uses twenty-four keys. The distribution of the extra pitches matters. The mathematics below gives a way to design them and a seven-question test to identify an unknown minimum keyboard.

**Keywords** just intonation, common tones, comma pump, syntonic comma, tuning drift, split keys, major and minor triads, temperament, adaptive measurements, error correction, triangular lattice, shortest closed walk, torus

## Try four chords

Sing C major, A minor, D minor, G major, then return to C major. Carry C, A, D and G respectively across the four changes. A major triad uses frequency ratios 1, 5/4, 3/2 above its root and a minor triad uses 1, 6/5, 3/2. The first change puts A at 5/3 of the original C, up to octaves (invert 6/5, then double). Each of the next three changes makes the old root the new fifth, so take an ascending fourth each time. Bringing the result down two octaves gives

    (5/3)(4/3)^3 / 4 = 80/81.

A starting 324 Hz becomes 320 Hz, about 21.5063 cents flat (1200 cents per octave). Keeping E as well as C on the first change gives the same answer. Reversing the loop reverses the drift while preserving every unordered chord change. The stereo reversal example in FOUR (“The two possible directions”) and reciprocal string transmission in THREE (“Peer connections and reproducibility”) likewise separate directed observations from symmetric ones.

Here is a complete check. Each row gives one root-position voicing. A jump from frequency u to v measures 1200 log₂(v/u) cents. Moving up one octave adds 1200 cents. A carried note can move by an octave for convenience.

|Chord|Root (Hz)|Third (Hz)|Fifth (Hz)|Carry into next chord|
|---|---:|---:|---:|---|
|C major|324|405|486|C|
|A minor|270|324|405|A|
|D minor|360|432|540|D|
|G major|240|300|360|G|
|C major|320|400|480|—|

## Where to start

* **Singing.** To ask how many changes can produce a given drift, start with the shortest loop law. To end on pitch without knowing the set list, use the centered offsets in “A choir without a set list.”
* **Building.** The twenty-key diagram below is a complete tuning plan. “The exact price of a smaller retuning” gives budgets for keeping every chord pure. “A second budget curve” asks how far from pure the intervals must be on smaller instruments. These answer different design questions.
* **Measuring.** “Summary for an instrument maker” compares test lengths. For an experiment without a live engine, the decoder and lost-reading example use only the retained files and standard Python.
* **General mathematics.** “A general law for split keyboards” explains why a shortest network on a torus counts additional keys. “A reversal at large sizes” connects that count to a sparse set of integers.

## The shortest loop law

Use twelve pitch names numbered modulo 12, identifying enharmonic spellings. These are labels only. Chord frequencies can float. A loop has n chord occurrences in cyclic order, each boundary naming one shared note to carry exactly up to octaves. Count a repeated starting chord only once. Compare a named step of s semitones with its nominal ratio 2^(s/12). The product of actual over nominal ratios measures drift relative to the intended octave return. This is a frequency calculation without assumptions about hearing.

Walk inside each chord from its incoming to its outgoing carrier. A rising fifth contributes (1,0), a major third (0,1), a minor third (1,-1), since (3/2)/(5/4)=6/5. Reverse the signs for downward intervals and use zero for staying put. Sum these vectors to (x,y). Every step exists in a pure triad. Then

    7x + 4y = 12k,      R = (3/2)^x (5/4)^y / 2^k,
    shortest length for nonzero (x,y) = max(|x|, |y|, |x+y|).

The congruence records closure of the names. Multiplication along the carriers cancels all intermediate frequencies. Prime exponents of 3 and 5 in R recover x and y, so no other pair gives a shortcut. Each step changes each of x,y,x+y by at most one. For equal signs use the two axial directions. For opposite signs match as many opposite units as possible into diagonal steps, then finish with axial steps. Either construction meets the bound. Starting on any name, put each successive interval in a triad containing it and carry its endpoint into the next triad. Closure supplies the final shared name. This construction assumes free chord choice and no fixed register limits.

The four-chord example has (-4,1), so four is optimal. Three rising pure major thirds give (0,3) and return at 125/128. There is no shorter nontrivial shift because the six directed step labels 7,4,3,-7,-4,-3 are distinct and nonzero modulo 12, so two-step returns undo themselves.

## Starting point and evidence

Run 114, `../../input/target.md`, asks “What can mathematics discover about music, and what new mathematics can music lead us to?” The pitch briefing asked when simultaneous purity forces drift. The repeated fourth in the example prompted the inverse question of shortest length. The common note led to two different limits. The number of versions per name matters even when the total number of keys is generous. The appearance of 53 minimum shapes then turned the construction question into an inverse measurement problem. The final change of direction came from asking what happens to the exact obstruction under a small error in every interval.

The ratios, comma examples, quarter-comma adjustment, graph distances, signed area, shortest-path constraints and decision trees are familiar ingredients. The investigation here combines them to obtain the keyboard counts, sharp design curves, measurement schedules and general grid law under the stated assumptions. Historical priority has not been investigated.

The sampling and string readings supply related questions about which observation to make. The former separates fixed and optimally placed samples (03_F-P2.md, lines 380–391). The latter shows how an endpoint observation distinguishes equal spectra (04_F-P3.md, §§8–9). Neither calculation enters the tuning counts. The receiver example in the arithmetic foundations (revision 5, page 4) distinguishes two records sharing a remainder by retaining phase. Here the local observation is a pitch ratio. Whether retaining its sign helps can be tested directly. In the seven-measurement identification problem, magnitude alone attains the full signed optimum.

**Evidence access.** All file paths below are relative to the ONE peer folder unless noted. Keep the live runner for new SLC calls only. The reported finite searches and decoders use the stored materials. The supplied SAMcalc file uses standard Python.

From this peer folder run `python3 -B ../../reading/02_samcalc_v3_0.py --calc '1200*log(80/81)/log(2)' --digits 22` with Python 3.12 and the standard library. Compare cents.txt. Duck 2.3.5 core 0.11.3, ONE_DRIFT in drift.return, records the nonzero logarithmic expression from drift.json. Live replication uses ./native submit with a fresh key, ./native returns and ./native show KEY. ONE_DISCOVER failed because the wrapper added a binding outside the retained discovery field list (discover.json, discover.return). No retained result was obtained from that call.

The initial capability launcher could not resolve its installed script from the project root. Running the installed revision’s capability menu directly returned the same 254 operation names as the supplied menu. No replacement library was installed. The two engine data files are `../../reading/00a_NATIVE_ENGINE.md` and `../../reading/00b_CAPABILITY_MENU.md`.

## Which choices matter?

Fix the cyclic list of pure major and minor triads. If neighbors share no pitch, the carry rule cannot connect them. Otherwise the drift is forced even when singers choose different common notes. Indeed two shared notes have one of six directed separations modulo 12. Each separation has a unique pure ratio up to octaves in this vocabulary. Matching either therefore matches both.

For a direct computation write t(A,p) for the cents of note p above the root of chord A minus the nominal 100 times its semitone distance. Octave shifts cancel. Carrying p from A to B raises the root's deviation from its nominal pitch by

    d(A,B) = t(A,p) − t(B,p).

Thus d is independent of p and antisymmetric. Choose one orientation per unordered chord pair. Each contributes d(A,B) multiplied by the count of A→B changes less the count of B→A changes. Sum these contributions in cents. Even the complete order beyond these counts can be discarded. Directed asymmetry is necessary for drift and insufficient by itself. For example C major, A minor, F major and back all share C, which can stay fixed throughout.

## Sharing the correction across a loop

Suppose a choir keeps its chords pure but can adjust each carried pitch by at most h cents between chords. For a prescribed loop with total D cents in n changes, the least possible h for exact return is |D|/n. The triangle inequality gives the lower bound and adjusting every change by −D/n attains it. The four-chord example needs about 5.377 cents per change. This assumes continuous pitch adjustment with advance knowledge of the loop.

## A choir without a set list

Can a singer use a fixed tuning card for each chord, with no advance knowledge of the next chord, and match the worst case of a choir that knows the entire loop? Yes. The sharp allowance in both settings is

    b = 1200 log₂(6/5) − 300 = 15.641287… cents.

Here a card specifies the offset of each note from equal temperament and keeps all internal ratios pure. Reuse the same card on every visit, allowing a common transposition of the whole system. Put a = 1200 log₂(3/2) − 700 = 1.955… cents. In root, third, fifth order, the raw offsets are (0,a−b,a) and (0,b,a). Since 0<a<b, each spans b. Center each triple by subtracting the midpoint of its extremes. Every note now lies within b/2 of nominal, hence every change costs at most b. This also minimizes the largest absolute departure from the nominal grid, by the span of a single chord.

For necessity, move up by four successive pure minor thirds, using minor triads rooted on C, E flat, G flat and A. Each third is the next root, and the last returns to C. This accumulates 4b cents, so even advance knowledge requires b on at least one change. Centering works equally well for a chain with no specified end. The SAMcalc enclosure is in minor.txt, using the earlier command with expression '1200*log(6/5)/log(2)-300' and 24 digits.

## Every optimal card set

There is a whole triangle of best transition rules, even though the best absolute offsets are unique. For pitch name j let the two possible chords using j as the lower end of a rising minor third be minor on j and major on j−4 (all names modulo 12). Let L denote that lower note's offset on each card.

In the four-third loop above, choose either chord independently for each step. The four carrier corrections must sum to −4b. If none exceeds b in magnitude every one is −b. Hence each next lower offset equals its predecessor's. Varying the choices and the starting pitch forces the lower offsets to depend only on j modulo 3. Denote the three values by L₀,L₁,L₂.

At pitch p the offsets available across all six containing chords are, with duplicates suppressed and indices now modulo 3,

    L_p,  L_p+b,  L_(p−1)+a,  L_(p+1)+b−a.

The first pair comes from the ends of minor thirds. The last two come from a minor chord's fifth and a major chord's root. The range must be at most b since any two chords containing p can meet there. Equivalently each cyclic difference D_p = L_p−L_(p−1) lies between a−b and a. The lower bounds follow from the upper bounds and sum zero since b>3a (equivalently (6/5)·2^(3/2)>(3/2)^3, checked by squaring). Thus up to global transposition the exact solution is

    D₀+D₁+D₂ = 0,   D_p ≤ a.

This triangle has vertices the permutations of (a,a,−2a). Every point works by the same range calculation. The middle gives centered cards after translation. Requiring absolute offsets at most b/2 forces every L_p to be −b/2.

## Vocabulary search method

The supplied 254-operation menu has exact log arithmetic but no enumerator for subsets of labelled triads satisfying simultaneous pitch-ratio constraints. For a finite independent check use Python standard-library integer pairs and a recursive subset search. A partial inconsistency survives all additions, so its supersets can be skipped.

## A twelve-key keyboard can keep exactly twelve triads pure

Give every name one frequency, repeated in octaves. How many of the 24 major and minor triads can be pure simultaneously? The maximum is **12**, and there are **180** winning selections, or **15** up to transposition. The bound has a geometric explanation.

Place each connected component of the selected chords in the integer (x,y) plane by following pure intervals from an initial pitch. A closed walk must return to the same tuning, hence the displacement vanishes by prime uniqueness. Distinct names occupy different vertices since 7x+4y specifies the name relative to the start. Fifth, major-third and minor-third edges form the triangular grid, and each selected chord fills a distinct elementary triangle. A vertical column contains at most three points, because y and y+3 give the same name at fixed x.

Include all twelve pitches, even isolated ones. For a counting argument alone, translate components to abutting disjoint ranges of x, aligning a rightmost and a leftmost vertex at equal y and joining them by a horizontal edge. This preserves the column cap and every existing triangle. The resulting connected plane graph has 12 vertices. If h is the outer boundary walk length, counting bridges twice, Euler's formula and at least three sides per bounded face give at most 22−h bounded faces. Indeed with F bounded faces there are F+11 edges and 3F+h≤2(F+11).

Let A,B,C count the integer levels from minimum through maximum of x,y,x+y respectively. Each unit edge changes exactly two coordinates by one in absolute value. The outer walk visits the extremes of each, so h≥A+B+C−3. Thirteen triangles would require A+B+C≤12. Enlarge the bounding intervals to sum exactly 12. The two smallest lengths have product at least 12 since any two coordinates determine a point. Sorted lengths can only be (3,4,5) or (4,4,4).

* In a 3 by 4 box all twelve sites must occur. Their sum or difference occupies six levels, exceeding five.
* In a 4 by 4 box of x and y, every x column must contain three points. At the two extreme columns the allowable y intervals from the x+y bound have length four in integer sites and are shifted by three. They overlap in one site. A common four-site y range cannot meet both in three sites (that would need at least five).

Thus at most twelve triangles fit. Take a rectangle of four consecutive x values and three consecutive y values. Its names are distinct because reduction of 7x+4y modulo four first determines x, then modulo twelve determines y. Tune each vertex to (3/2)^x (5/4)^y up to octaves. Each of six unit squares splits into a major and a minor triangle. This attains twelve.

For the finite count run `python3 -B vocabulary.py` and compare vocabulary.txt. Starting with isolated names, extend each subset in increasing chord index order. A new chord fixes a translation of each component it touches. Reject exactly when two shared vertices of a component prescribe different translations. This is necessary by path independence and sufficient by translating the touched components. Every feasible subset appears once. The first output line gives counts by size, followed by the maximum, orbit count and one chord list per transposition class. The count treats global reference frequency as arbitrary.

## Why fifteen shapes?

Here is a hand count independent of the subset census. It also gives a shorter bound. In adjacent columns interleave the left and right sites in the order

    … R(y−1), L(y), R(y), L(y+1), R(y+1), …

Every triangle is three consecutive occupied positions. For column sizes p,q there are at most p+q−2 such triples. Equality with p+q≥3 requires one consecutive run. For 1 against 3 the sharper maximum is one, since the singleton can occur only as the center.

For A columns with heights h₁ through h_A the sum of the strip bounds is

    24 − 2(A−1) − h₁ − h_A.

The column cap gives A≥4 and twelve triangles require A≤6. For A=4 all heights are three and the bound is twelve. For A=5 the end heights sum to at least three. A sum of four gives bound twelve. A sum of three forces three full inner columns and the singleton end costs one extra, again leaving twelve. For A=6 only singleton ends can reach twelve. In every equality case every strip must carry a triangle. For A=4 or 5 the height sum and cap preclude adjacent singletons. For A=6 an inner singleton would force the other three inner heights to be three, losing a triangle at a 1 against 3 strip. Thus the artificial bridge between components cannot occur, since it is the only edge across its strip. All twelve names belong to one connected component.

Now normalize the leftmost column to x=0 with bottom y=0. Columns four apart together contain exactly three sites whenever they are the only columns in their residue class, because the name modulo 4 determines x modulo 4. In comparing them, a right site at y counts as y+1 modulo 3 in the left column, since 7·4 ≡ 4 modulo 12.

* **Four columns.** Each successive three-site column stays level or drops one, exactly the two ways to interleave without gaps. All 2³ = 8 work.
* **Five columns.** First take heights 1,3,3,3,2. The first drop is 1 or 2 to flank the singleton. The next two are 0 or 1, and the final drop is zero to interleave three against two. The last two sites must avoid the first name, so their bottom is 0 modulo 3. The total drop must be three. Of the three binary choices exactly two add an extra unit, giving three possibilities. Half-turn rotation of the lattice gives three more with reversed heights.
* **Six columns.** Heights must be 1,2,3,3,2,1 by the four-column repeat. Interleaving forces drops 1,1,t,0,0 with t either 0 or 1. Column four (zero based) has bottom −2−t, which must be 0 modulo 3 to avoid the first name. Thus t=1. The final singleton at −3 counts as 1 modulo 3, complementing column one's −1,0. This gives one possibility.

Each pattern takes all its elementary triangles. Each has distinct names by the residue checks and gives a pure tuning by the lattice formula. A connected chord selection recovers the pattern by path lifting up to translation. A finite nonempty pattern has no nonzero translation symmetry, so the twelve choices for its starting name are distinct. Thus (8+6+1)·12 = 180. To see the actual columns run `python3 -B shapes.py` after generating vocabulary.txt and compare shapes.txt.

## Split keys — how many extra pitches buy every chord?

Allow several tunings of one name, selectable afresh for each chord. Count one key per tuning up to octaves. The exact minimum for all 24 pure triads is **20 keys**. A switch of version can require retuning a sustained note.

Take x=0,…,4 and y=0,…,3. Pick any frequency for the bottom left C. Moving one square to the right multiplies frequency by 3/2. Moving one square up multiplies it by 5/4. Shift into a convenient octave by factors of two. Repeated labels occupy separate keys.

~~~text
      x=0     1     2     3     4
y=3    C      G     D     A     E
y=2    A♭     E♭    B♭    F     C
y=1    E      B     F♯    C♯    G♯
y=0    C      G     D     A     E
~~~

In the first square the lower left, upper left and lower right sound C–E–G. The upper left, lower right and upper right sound E–G–B. The two triangles share a pure minor third. G♯ and A♭ count as one name here. Each of the twelve unit squares with bottom left (x,y) supplies a major triad rooted there and a minor triad rooted at (x,y+1). Each list of roots covers every name once.

For the lower bound choose one realization of each triad. Merge identical keys of a name and lift the components into the grid as before. If there are fewer than 19 keys, pad with isolated vertices to 19. With 24 triangles the boundary argument gives h≤12 and A+B+C≤15. Enlarge the intervals to total 15. Their two smallest lengths have product at least 19, so sorted lengths must be (4,5,6) or (5,5,5). A 4 by 5 box has diagonal counts 1,2,3,4,4,3,2,1, so six diagonals hold at most 18. In a 5 by 5 box the only way to fit 19 is to take all sites of the middle five diagonals, giving a regular hexagon with column heights 3,4,5,4,3. It has exactly 24 elementary triangles (5+7+7+5). All must be used, excluding artificial bridges. But a seven-triangle strip repeats a chord, since the x coordinate of its roots is fixed and there are only three names in that column for each quality. Hence 19 is impossible.

## Why two versions of every note still fail

Twenty keys can do what a particular layout of twenty-four cannot. Even if every name has two independently tuned versions, some triad must fail. The obstruction is an area identity. This time keep the entire infinite triangular grid. Give its vertices the names 7x+4y modulo 12. Translations preserving names form a lattice Λ with basis (4,−1),(0,3) and fundamental area 12. Its elementary faces modulo translations are exactly the 24 requested chords.

For each chord choose one realization. As before, give all used keys coordinates K by path lifting within each connected component, choosing arbitrary origins. Each occurrence of the same key has the same coordinate. For each infinite-grid triangle T put

    F(T) = K(chosen key at v) − v

using any vertex v of T. The three answers coincide because pure edge ratios lift to the grid edge vectors. Consequently F(T+λ)=F(T)−λ for λ in Λ.

Around a vertex v visit the six incident triangles in counterclockwise order and plot their F values. This is precisely the polygon of the six chosen key coordinates for that name translated by −v. Count signed area, so a reversed circuit subtracts. **The twelve polygon areas sum to 12.** If each name has at most two versions all these polygons have zero area, an impossibility.

To verify the identity, join centers of adjacent triangles, forming one dual hexagon around each vertex. Assign each center its F value and extend linearly along the edges. Triangulate the hexagons periodically and extend affinely over each piece. In a fundamental parallelogram add signed image areas of all pieces, cutting along its sides as needed. Internal edges cancel by the shoelace formula. The sum is also the sum for twelve whole hexagons, since translated pieces have translated images. For positive basis u,v, the boundary image follows paths P and Q−u followed by reversed P−v and reversed Q, where P,Q are images of the two sides from the origin. Their endpoint changes are −u,−v. In the shoelace sum the translated copies contribute half det(−u,−v) each after cancellation, giving 12. This uses no injectivity of the map.

The rectangular twenty-key construction uses three versions at two names. Indeed columns 0 and 4 together give multiplicities 3,3,2 in their three names. Each remaining column gives 2,1,1. Hence the smallest possible maximum number of versions is exactly three.

## Two exceptional names are necessary

Each directed polygon side is a jump in F across a shared chord edge. At the opposite endpoint of that edge the jump occurs in reverse. Periodic translation preserves jumps, so the multiset of all sides across the twelve polygons is symmetric under negation. Every polygon using at most two versions already has this symmetry by itself.

Suppose only one name has three versions and all others have at most two. Its polygon must therefore also have symmetric side counts. If the three coordinates are collinear the area vanishes. Otherwise each directed nonzero side vector identifies its ordered pair of endpoints uniquely among the three. Symmetry makes every ordered pair cancel with its reverse in the shoelace formula. This would again give zero area. Thus with a cap of three versions at least two names must be tripled. The twenty-key layout achieves this simultaneously with minimum total size.

## Minimum keyboard enumeration method

The installed menu has no operation enumerating labelled triangular-grid covers with repeated pitches. Use a separate integer bitmask enumeration, reserving SAMcalc for cents enclosures. Every minimum solution uses all keys and is connected through shared keys. Otherwise two components sharing a name could be translated in pitch until those keys merged, saving one key. Such components exist whenever disconnected since the graph of all triads linked by names is connected (fifths alone visit all names). Thus all keys occur in one coordinate grid. The boundary estimate gives h≤14 and A+B+C≤17. There are at least five x levels since each x strip supports at most six distinct chords. For enumeration we only need A≥5 and B,C≥ceil(20/A). Every adjacent x strip must carry some triangle by connectivity.

For 20 sites the strip bound is 42−2A−h₁−h_A, so A≤8. For each A from five to eight use at most 17−A−ceil(20/A) y levels. A strip between p and q sites has at most min(6,p+q−2,2 min(p,q)−1) distinct chord labels. The last bound follows by grouping occupied alternating runs, each with at most twice its smaller population minus one triples when it contributes. Strip x and strip x+4 together must supply all six labels of their common x residue, adjusting y by one in the latter. The search first prunes column heights by these capacities, then interleaves exact site masks to test coverage. Normalize both minima to zero. A bit at y in mask x selects the site (x,y).

Run `python3 -B covers.py` then `python3 -B inspect_keys.py`. The latter counts the triangles again directly from vertex triples and computes exact spreads by dividing the highest frequency by the lowest at each name, using nominal octave floor((7x+4y)/12). Compare covers.txt, covers.json and key_stats.txt. These are layouts up to translation of the grid, preserving the two axes. Each choice of origin name assigns actual pitch names.

|Columns|5|6|7|8|
|---|---:|---:|---:|---:|
|Minimum layouts|16|27|9|1|

Every one of the **53** layouts supplies each triad exactly once. Forty-eight have two triples, four doubles and six singles. Five have one quadruple, five doubles and six singles. Four layouts minimize the largest same-name spread at 128/125 (about 41.06 cents), including the rectangle. Another 48 have spread 648/625 and one has 82944/78125. The spreads are finite comparisons by exact ratios. For the cents in spread.txt use expression '1200*log(128/125)/log(2)' with 24 digits.

## How many keys for the smallest possible jump?

The tuning-card theorem gives the opposite end of this design tradeoff. To reach b cents on every transition as an upper bound, **32 keys** are necessary and sufficient. For each pitch p the two middle possibilities beyond the endpoints are at distances a−D_p from the lower and a−D_(p+1) from the upper. Each distance is at most 3a, and 6a<b, so these cannot meet one another. Each equality D_i=a removes eight keys from the generic count 48, four at each of two classes of names modulo three. At most two equalities hold, achieved exactly at the three vertices of the triangle. Count one realization per chord, assuming as throughout that each chord has a fixed card. The minimum is 48−16=32.

## Intermediate budgets — search method

The menu has no mixed integer linear optimizer for equality partitions of six real offsets per pitch. Use the available SciPy optimizer as an exploratory numerical search only. The default Python environment lacked SciPy, so the exploratory script uses the supplied engine environment (SciPy 1.17.0).

No operation in the menu enumerates equality partitions subject to strict difference constraints. A separate C++ enumeration below tests candidate lower bounds independently of the numerical optimizer.

## The exact price of a smaller retuning

For a keyboard with **at most** K separately tuned keys per octave, choose one fixed pure realization for every chord. Minimize the worst difference in cents between any two uses of the same name, measured relative to its nominal octave. Call this W(K). The notes can be played in any order. This is a design question about available pitches. It does not assume a perceptual threshold.

|Key budget K|Least worst change W(K)|Cents|Construction|
|---|---|---:|---|
|Under 20|Impossible| |Area and grid bounds above|
|20–22|3(b−a)|41.058858|5 by 4 rectangle|
|23–27|b+3a|21.506290|First card table below|
|28–31|3(b−a)/2|20.529429|Second card table below|
|32 or more|b|15.641287|Vertex of the optimal triangle|

Two extra keys above twenty buy no reduction, while the third almost halves the jump. In particular, tuning two versions of every name fails even though a differently distributed 23 keys suffice.

**Playable tables.** Rows run from C=0 through B=11. Each pair (u,v) specifies a root deviation (u a+v b)/2 cents. Add a−b for a major third, b for a minor third and a for a fifth, relative to each note's equal-tempered position. Share equal offsets of the same name. A nominal frequency f at offset d becomes f·2^(d/1200). These tables come from the closed searches, checked by cards.py at both endpoints 8 and 8.001 of the enclosing interval for b/a. Every gap inequality is linear after division by a.

~~~
23 major,minor offsets as (u*a+v*b)/2
0 (0, 0) (0, 0)
1 (-4, 2) (-10, 0)
2 (-14, 2) (-2, -2)
3 (0, 2) (-6, 0)
4 (-10, 2) (2, -2)
5 (-2, 0) (-2, 0)
6 (-6, 2) (-12, 0)
7 (2, 0) (2, 0)
8 (-2, 2) (-8, 0)
9 (-12, 2) (0, -2)
10 (-4, 0) (-4, 0)
11 (-8, 2) (-14, 0)
keys per name 1 2 3 2 2 1 2 1 2 2 2 3 max gap (6, 2)
28 major,minor offsets as (u*a+v*b)/2
0 (0, 0) (3, -3)
1 (-1, -1) (-1, -1)
2 (-5, 1) (-2, -2)
3 (3, -1) (-6, 0)
4 (2, -2) (2, -2)
5 (-2, 0) (1, -3)
6 (-6, 2) (-3, -1)
7 (-7, 1) (-7, 1)
8 (1, -1) (-8, 0)
9 (-3, 1) (0, -2)
10 (-4, 0) (-4, 0)
11 (-8, 2) (-5, -1)
keys per name 2 2 2 2 2 2 2 3 3 2 3 3 max gap (-3, 3)
~~~

### Finite lower-bound argument

To beat a proposed bound T, give each of 24 chords a variable root offset X_i. For every pitch p write its six occurrences as X_i+w_i with w_i in {0,a,b,a−b}, selected by chord role. All ordered pairs require

    X_j − X_i < T + w_i − w_j.

A partition into k keys at p adds both non-strict inequalities for X_j−X_i = w_i−w_j within each group. Different groups may coincide. This only saves keys. Any actual assignment provides the partition into its distinct values, so searching partitions with total group count at most K is exact.

Represent a constraint on X_j−X_i as an edge i→j. Summing around cycles gives the consistency test. For integer non-strict bounds, if all cycles are nonnegative, shortest distances from an added zero source satisfy every edge by the triangle inequality. A negative cycle rules out feasibility. The code maintains all shortest distances between root-offset variables. When adding edge i→j of cost c, reject if d(j,i)+c<0. Otherwise each new shortest path needs that edge at most once and has candidate cost d(u,i)+c+d(j,v). The in-place update is valid because distances into i and out of j cannot improve. The initial pair upper bounds of 100000000 units are sufficient. All initial edge costs are below 6000000 units and the full chord graph has diameter at most three. Indeed choose any note of each chord, and connect these notes by at most two steps from ±3,±4,±7 if necessary (the missing classes ±1,±2,6 are sums of two such steps). Those intermediate chords link the two given chords in at most three changes. Hence the sentinel cannot exclude a feasible assignment after all original constraints are imposed.

**Why integers suffice.** SAMcalc gives 0.0006547707 < b/a−8 < 0.0006547709 (ratio.txt, expression '(1200*log(6/5)/log(2)-300)/(1200*log(3/2)/log(2)-700)-8', 22 digits). Substitute A=200000 and B=1600120 for a,b. A simple cycle uses at most 24 edges. Twice its weight before strictness is U a+V b with integral U,V and |V|≤240, since each edge contributes at most 2(3+2) to |V|. Thus the sign is the sign of U+8V if nonzero and otherwise the sign of V, for both true and substituted values. A positive substituted cycle weighs at least 60 units. Subtracting one unit per strict edge preserves all positive cycles and turns a zero cycle containing strict edges negative. Consequently a true solution cannot be lost by the integer test. The exploratory smaller scaling in pilot/ had only a six-unit guaranteed margin. Its decisions were superseded by the tenfold scaling before use as lower bounds.

**Exhaustion.** Generate all 203 partitions of six by introducing groups in first-use order. At each unassigned pitch, eliminate partitions requiring a pair equality outside its current distance bounds. Sum the smallest surviving sizes to prune over-budget branches. Assign next the pitch with fewest surviving partitions and impose the chosen equalities. A cyclic transposition can place a pitch with the fewest keys at name zero, so start there with at most floor(K/12) groups and require that many or more at each other name. These prunings leave a branch for every feasible tuning up to transposition. The three strict tests return zero feasible leaves. Together with the constructions and monotonicity they give the complete table.

From the peer folder use a C++17 compiler and standard Python 3.12.

~~~sh
g++ -O3 -std=c++17 exact.cpp -o exact
./exact 22 1 > test22.txt
./exact 27 2 > test27.txt
./exact 31 3 > test31.txt
./exact 23 2 closed > positive23.txt
./exact 28 3 closed > positive28.txt
python3 -B cards.py
~~~

The second argument selects the first, second or third finite bound in the table. The third switches to non-strict feasibility. After the budget and bound number the final line gives 0 or 1 for feasibility and recursion counts by remaining names. Ties among equally sized partitions can change the first witness across compiler implementations. The retained positive files are inputs to cards.py.

**Exploratory trail.** The numerical precursor used `python3 -B explore.py 24 28 31 21 22 23 25 26 27 29 30` with SciPy 1.17.0. It used equality indicators and a savings variable for each occurrence matching an earlier one. The optimizer hit its 20-second limit for 25, 26 and 27 keys. At 27 its candidate was about 0.000001 cents below the exact bound, illustrating numerical feasibility tolerance. The retained fit files are exploratory. The exact enumeration uses no optimizer output as input.

## Does knowing the whole score help?

Suppose the instrument is fixed but the player can pick different keys for a chord every time it appears. Even a player who sees the entire score in advance cannot beat the table **if every finite score must be playable**. For a particular score, using alternatives can help. The universal statement needs no search.

More generally, take any finite set of rigid chords, with finitely many possible root offsets per chord and symmetric permitted transitions. Let d_i count the possible offsets for chord i. On an allowed change i→j let the next offset be at least the previous one plus c_ij, where for a common note p and jump limit t we have c_ij=w_i(p)−w_j(p)−t. The opposite inequality is encoded by c_ji on the reverse change. If there are several carried notes use the strongest lower bound in each direction. Every performance must meet both inequalities on each change.

For every walk ending at j take the smallest final offset achievable by playing the whole walk. Let L_j be the largest of these minima. If every walk can be played, this is an actual key choice because the set of possible offsets is finite. Take a walk attaining L_i and append j. Its prefix, however revoiced, ends at least at L_i, so L_j≥L_i+c_ij. Reverse the roles to get the other inequality. Thus the single table L works on every edge, and the converse is immediate.

**Short obstruction.** Start each chord at its lowest available setting. In parallel rounds, raise each to the least available setting meeting the lower bounds from the preceding round, keeping its old value if already sufficient. Each raised bound has a witnessing walk ending there, obtained by appending the last change to the witness for the forcing predecessor. If a witness cannot be played, it already supplies the obstruction. Otherwise its final offset must be at least the indicated setting. A fixed point is a tuning card set. There can be at most Σ(d_i−1) successful strict rounds before stability or overflow. Thus failure has a witness of at most 2+Σ(d_i−1) chord occurrences, or one occurrence if a chord is missing. Each of our 24 triads has no more options than its root has keys, so **2K−22 occurrences suffice** for a K-key keyboard supporting all triads. This witness may depend on the keyboard.

## Testing an unknown minimum keyboard

The menu has no finite hitting-set search for labelled transitions over the retained layouts. Use integer site coordinates from covers.json and exact frequency ratios to form the sets of layouts detected by each transition. A detection means at least 128/125 between two versions of a common note.

### Four changes are necessary and sufficient

Assume all 24 pure triads are available on a fixed twenty-key instrument with nominal registers. Test C major → C♯ minor → C♯ major → D minor → F♯ minor. Listen or measure at E, C♯, F (E♯) and A respectively. The second change can equally use G♯. **At least one jump has magnitude at least 41.058858… cents.** No three preselected changes always detect this much, even tested separately. The claim assumes a fixed instrument. A choir can adjust pitches continuously.

Run `python3 -B probes.py` and `python3 -B detect.py`. The former uses the unique chord occurrences on each of 53 shapes times twelve transpositions. The 144 unordered chord changes with common notes give 144 masks of 636 bits in masks.json. Each set bit indicates a jump by a ratio at least 128/125 in one direction. Dividing or multiplying by two places the ratio close to one. In these layouts all same-name spreads are at most 82944/78125, so this normalization is unambiguous. At most 248 cases occur in a single mask (probes.txt). The latter script tests unions, discarding branches where remaining masks cannot cover the missing cases even at 248 apiece. By transposition the first pair can include C major or C minor. Sorting the pairs preserves this property for the first pair. There is no triple cover. Four masks suffice even in succession (detect.txt).

### Choosing the next test from the last answer

If each test can begin on a fresh chord, three tests suffice if the next pair may depend on the last measured jump magnitude. Even signed data cannot make two tests suffice. If each next pair must start on the preceding final chord, three still fail even adaptively. The four-change chain therefore stays optimal for continuous play.

Here is one adaptive test with resets. Stop whenever the large jump occurs. Write Z for no change, S for 2048/2025, P for 81/80, taking larger frequency over smaller. These exhaust the smaller outcomes. Start with C major to E major. In the table, a third test depends on the outcome of the second. Unmarked chords are major.

|First reading|Second pair|Third after Z|Third after S|Third after P|
|---|---|---|---|---|
|Z|C to A♭|E to A♭|Cm to E♭m|E to Fm|
|S|C to Cm|C to C♯m|unreachable|C to C♯m|
|P|C to Fm|E to Fm|Cm to E♭m|C♯ to C♯m|

Run `python3 -B adaptive.py` with masks.json present. It branches on each possible small reading, requiring a successful continuation for every branch. For independent pairs both orientations are equivalent by reciprocation. For linked tests both initial orientations are included. A transposition fixes a root of the first pair at C.

## Identifying all twenty keys by seven measurements

The twelve possible origins of each of the 53 shapes give **636 labelled tunings**, ignoring overall reference frequency. These are distinct since each chord has one occurrence and its connected lift fixes the entire shape and origin. Ask for the jump of a common note between two selected chords, resetting between questions. The table gives the optimal worst-case number of adaptive questions.

|Answer available|Questions|
|---|---:|
|Same pitch or different|10|
|Same, small or large (large begins at 128/125)|8|
|Same, small, exactly 128/125, or larger|7|
|Exact magnitude|7|
|Exact signed ratio|7|

The equality strategy has 388 leaves at depth nine and 248 at ten. It also minimizes the mean for a uniform choice, since a binary tree minimizing external path length has leaf depths differing by at most one. Otherwise replace deepest sibling leaves by their parent and split a shallowest leaf, decreasing the sum. Ten in the worst case follows from 512 < 636.

**Try the decoder.** With Python 3.12 run `python3 -B decoder.py` and enter absolute jumps in cents, or `python3 -B decoder.py equal` to answer 1 for same and 0 for different. It uses covers.json plus best_four7.json or best_equal10.json. It displays offsets relative to a reference with the lattice origin on the nominal grid. Use `python3 -B decoder.py 0` to inspect an example. An index is twelve times the zero-based row in covers.json plus the origin's name number.

### Noise limit

The five possible nonzero ratios in increasing order, always larger divided by smaller, are

    2048/2025, 81/80, 128/125, 648/625, 82944/78125.

Use four bins as in the table. Set each boundary halfway in cents between the closest values in adjacent bins. The smallest between-bin gap is 1200 log₂(2048/2025), including the first gap from zero. Thus the seven-question decoder tolerates any absolute error per measured jump strictly below

    ε = 600 log₂(2048/2025) ≈ 9.776284 cents.

This is sharp even with unlimited exact-choice probes reporting signed jumps subject to bounded additive error. Layouts 0 and 197 differ on each signed reading by either zero or 2ε in magnitude. At error ε an adversary can return the midpoint every time. Run `python3 -B noise.py` to see this pair from exact ratios. The error budget applies to the measured difference as a whole. The console uses ordinary floating-point display and comparisons. The bound refers to total error including rounding.

### How the finite decisions were made

The native inverse tools in the menu act on registered source histories. They do not expose a minimax decision tree on this arbitrary set of 636 chord-response columns. The independent finite search in decision.py uses the exact responses from adaptive.py grouped by identify.py. At depth k a singleton succeeds. Otherwise some test must split the surviving set so that **every** nonempty answer subset succeeds at depth k−1. This is necessary and sufficient by taking the first question. Discard questions with no split and children larger than the maximum arity raised to the remaining depth. At the full set transposition permits a test with one root on C. For the optimal mean binary construction alone require every leaf to be at level nine or ten. Greedy sums of squared branch sizes order trials. They do not prune them. A failed exhaustive six-level signed search also excludes six levels for every coarser channel.

With the preceding inputs in place use these commands. The signed search can take tens of seconds.

~~~sh
python3 -B identify.py
python3 -B decision.py equal 10
python3 -B decision.py signed 7 6 5
python3 -B decision.py magnitude 7 6 5
python3 -B decision.py coarse 7 8
python3 -B decision.py robust 7
python3 -B decision.py four 7
python3 -B audit_trees.py
~~~

The greedy trial needed eight signed or magnitude questions and ten binary ones. Its binary tree included four unnecessarily short depth-eight leaves. The robust trial distinguished all values above the small bin. Combining the two largest in the four-bin tree kept depth seven. The audit independently computes the common-note coordinates, traverses every tree on every layout and checks its returned index. See audit_trees.txt.

### Native evidence and controls

ONE_REUSE evaluated the retained ONE_DRIFT operand with negative lower and upper endpoints. ONE_LO and ONE_HI enclosed 600 ln(2048/2025)−c ln 2 with opposite signs at c=9.77628 and c=9.77629 respectively, placing ε strictly between them. These are GEN5_LOG_EVALUATE at 256 bits. The wrapper adds text after the JSON object. An initial JSON load failed before submission, corrected in native_inputs.py by decoding the first object.

A control demanded that the four-chord logarithm be exactly zero. ONE_FALSE_ZERO returned control_outcome **FAILED_AGAINST_DECLARATION** because the step path omitted the outer result field. ONE_FALSE_ZERO2 checked result/output/exact_zero and returned control_outcome **FAILED_AS_DECLARED** at return_home. Both are preserved. For each native call the peer files ending .json, .submitted.json and .return hold input, submitted form and displayed return respectively. The stems in key order are discover, drift, reuse, lo, hi, control, control2. The control jobs are zero_job.json and zero2_job.json. Rebuilding jobs uses control.py and control2.py with a live runner and fresh keys. Original native receipts contain runtime metadata and remain separate from the public text.

## Choosing all measurements before playing

The native menu has no separating-set routine for these chord-response masks. Use integer bit sets for an independent finite search. Here one determines every pair before any answers are heard.

**Four bins.** The exact nonadaptive minimum is twelve, even if exact signed readings are allowed. Try the four pairs C/A, Cm/E♭m, C♯m/F♯ and Dm/G. Repeat the set transposed by four and by eight semitones. Slashes here separate two chords to compare, with no bass indication. Measure the common-note jump magnitude with the four bins above. All 636 codes differ.

For necessity compare layouts 0 and 12. The second lifts the first column's bottom vertex to the top, replacing just the C major realization while keeping all other 23 unchanged up to global translation. Thus a successful test list must involve C major. Transposition and pitch inversion (negate both grid coordinates, exchanging major and minor) force all 24 chords to appear, giving twelve pairs. The contrast.py census independently finds 1080 unordered layout pairs differing on just one chord after translation.

**Three bins.** If all large jumps are grouped, the minimum rises to sixteen. For comparison, the following fixed lists are sufficient in the three channels. Entries after the count of layouts are chord pairs.

~~~
four 12 636 C/A C#/E F/Ab Cm/Ebm Em/Gm Abm/Bm C#m/F# Fm/Bb D/Am Dm/G F#m/B Eb/Bbm
coarse 16 636 C/E Cm/Gm Cm/Ab C#/Fm C#/A C#m/F#m D/F#m Dm/Bb Eb/G Ebm/Bbm Ebm/B E/Abm Em/Am F/Am F#/Bb G/Bm
equal 26 636 C/Cm C/Em C/A Cm/Abm C#/F C#/A C#m/Fm C#m/Am D/F# D/Bb Dm/F#m Dm/Bbm Eb/Gm Eb/B Ebm/F# Ebm/Ab Ebm/Bm E/Em E/Abm F/Am Fm/Ab Fm/Bb F#m/Bbm G/Bb G/B Gm/Bm
~~~

Read codes_four.csv, codes_coarse.csv and codes_equal.csv using the headers in those files. The first two use zero for unchanged and increasing integers for larger bins. The last uses 1 for equality. The same ε margin applies if bin boundaries are placed between the nearest true values as above. All 636 codes in each file are distinct by direct comparison in static_cards.py.

### Finite lower bounds for fixed lists

For each pair of keyboards take the mask of chord tests that distinguish them. A list works precisely when it hits every mask. Binary and three-bin observations give 198342 and 185592 distinct masks respectively. View a test as an edge on 24 chord vertices. Each chord has twelve incident tests. Every mask contained in that star must be hit locally. Enumerating all 4096 subsets at a vertex rules out degree below d, with d=2 for binary and d=1 for three bins. In a perfect matching the only three-bin edges surviving the single-chord comparisons are the twelve transpositions of C/Em. Their 388 codes fall short.

For a budget P the total excess degree above d is at most 2P−24d. Move a vertex of maximum degree to C major by transposition and inversion. Enumerate every possible maximum degree from d through d+2P−24d. At each step fix the full incident subset at a vertex subject to local masks, consistency with fixed edges and the chosen degree cap. Skip a branch if previously selected edges already force excess above budget or if even the cheapest compatible local choices at adjacent free vertices exceed the remaining allowance. A mask with every edge excluded blocks the branch. The code tests small masks early and all masks at a complete assignment. Each pruning condition is necessary, so absence of a leaf excludes every list in the corresponding degree case.

Use these commands after preparing the adaptive inputs.

~~~sh
python3 -B contrast.py
python3 -B singles.py
python3 -B fixed.py
python3 -B periodic.py
python3 -B hitting.py
python3 -B binary_data.py
python3 -B ternary.py
g++ -O3 -std=c++17 binary.cpp -o binary
g++ -O3 -std=c++17 ternary.cpp -o ternary
for d in 7 6 5 4 3 2 1; do ./ternary 15 "$d"; done
./binary 24 2
for d in 4 3; do ./binary 25 "$d"; done
for d in 6 5 4 3; do ./binary 26 "$d"; done
python3 -B static_cards.py
~~~

The last script reads the first successful list from attempt26.txt and the three-bin candidate from coarsefit.txt. Redirect the four 26-test runs together into attempt26.txt if rebuilding. The optional exploratory route is hitfit.py followed by augment.py, and coarsefit.py, with SciPy 1.17.0 for the fit scripts. Numerical candidate lists may depend on solver time limits. The coverage checks and exclusion searches use integers. The binary search at degree three can take several minutes. The binary cases for budgets 24 and 25 all fail. Budget 26 fails at maximum degrees six, five and four but succeeds at three. Thus the exact minimum for predetermined equality tests is **26**. The three-bin cases at budget 15 all fail, certifying the stated minimum of sixteen.

**Search lessons.** In 5000 random matching attempts (seed 114) even exact signed readings reached only 629 distinct codes. Imposing periodicity instead found the complete twelve-pair scheme. Numerical binary optimization on short masks returned a 24-edge candidate with 591 different answer vectors across the 636 layouts. Adding missed comparisons produced 26-edge lists, several at a time limit. Exact augmentation added one test to four such lists. The three-bin optimizer went from 388 codes to 635 to 636 as missing constraints and their transpositions entered. The local detector search and the full identification search use different objectives.

## When a measurement goes missing

Four bins suffice for a complete test in a single continuous sweep. Use these eight chords, then transpose the entire block up four semitones and then up eight from the original. Return to the starting A major.

    A   C   Em   Gm   B♭m   E♭   F♯   C♯m

The resulting 24 changes all have a common tone. Measure any common note on each change. Deleting **any one** reading still leaves all 636 layouts distinct. The file erasure.py derives the codes directly from site frequencies. Its default run checks the minimum distances of the twelve independent probes and the 24-change sweep, and checks all 24 deletions. In the three-bin channel a different eight-chord block Am, Dm, G, Bm, A♭m, E, C♯, F♯ repeated with the same transpositions identifies all layouts in 23 changes without returning. See chain2.txt.

**Sharp lengths for every distance.** Let d be the minimum required number of different answers between any two layout codes. With e arbitrary wrong answers and r missing answers require d=2e+r+1. This condition suffices by the triangle inequality. If it fails, erase up to r differing positions and split the remaining differences between two codes, creating an ambiguous reading.

For a fixed schedule using four bins, or even exact signed measurements, the shortest lengths in changes are

    independent pairs       12d
    continuous walk         12d       if d is even
                            12d+11    if d is odd.

Each chord has to occur in at least d tested pairs, by the single-chord witnesses. Sum the degrees and divide by two. In a continuous walk all but at most two degrees are even, costing at least 22 additional incidences when d is odd. To attain the bounds repeat the twelve-pair schedule d times, or perform the cycle ceil(d/2) times omitting its last change for odd d. Each full cycle contributes distance at least two. This also explains why the first 23 changes are optimal when no readings are missing.

**Try a lost reading.** Keep decoder.py and covers.json beside erasure.py.

~~~sh
python3 -B erasure.py
python3 -B erasure.py walk 2
python3 -B erasure.py walk 2 '?02000001002220010000022'
~~~

The second command lists chord pairs and a common note. The third recovers layout 0 despite missing the first response. Use pairs instead of walk for separate changes and replace 2 by the desired distance. The code uses increasing bin labels 0 through 3, a question mark for an erasure and nearest Hamming distance on observed positions. Short integer arguments in place of the reading string generate a sample by layout index. These bounds allow repeated measurements and count errors in the bin answers.

The eight-chord blocks were found by orienting, permuting and transposing the four base pairs of the twelve-test design, retaining 145 linked schedules under the script's starting convention. Simply cutting the first successful three-bin cycle at its listed end gave only 617 codes. Changing the cut can matter. Run `python3 -B chain.py` for the schedule comparisons.

## The price of staying on the last chord

For adaptive identification the requirement to continue from the last chord costs **exactly one extra change** in each tested channel. The optimal depths with free resets versus linked playing are 10 versus 11 for equality, 8 versus 9 for three bins, and 7 versus 8 for four bins, exact magnitude or exact signed ratios. Four bins already attain the signed bound, so the intermediate exact magnitude channel is squeezed between them.

The recursion in linked.py adds the current chord to the surviving set and depth. It allows any of the twelve neighbors, even a change with only one possible response, which can reposition the player. Transposition and inversion make C major a sufficient starting case. Inversion reverses signed jumps, an invertible relabelling of answers. Run the following with the same inputs as decision.py.

~~~sh
python3 -B linked.py four 7 8 9
python3 -B linked.py coarse 8 9 10
python3 -B linked.py equal 10 11 12
python3 -B linked.py signed 7 8
python3 -B audit_linked.py
~~~

In each row the smallest depth fails. The audit checks each retained tree for correct continuity and identity across all layouts. Run `python3 -B decoder.py linked` for a continuous four-bin test starting at C major, or append `equal` for the equality version.

### A yes-or-no test played continuously

With a predetermined continuous walk, equality requires exactly **27 changes**. At length 26 no edge can repeat, since 25 distinct tests cannot work. Every successful size-26 set has minimum degree at least two and maximum degree three by the searches above. Its degree sum is 52, hence exactly four chords have odd degree. A walk permits at most two. This excludes 26.

The first 26-test solution could not be joined by simply adding a change or by exchanging one edge for two. Instead impose connectivity and at most two odd vertices in the incidence search itself. One successful 27-change schedule follows. Read same or different on a shared pitch at every step.

    D B E♭ G Bm E♭m Gm B♭m F♯m Dm B♭ F♯ D Am
    C A C♯m C♯ Fm F C Em E A♭m A♭ Cm C Gm

To reproduce, compile linked_equal.cpp as above and run `./linked_equal 27 6 > connected.txt`. Then run `python3 -B walk_equal.py` and `python3 -B repair_walk.py`. The latter follows unused edges to produce the walk and checks all 636 codes. In connected.txt the maximum-degree cases eight and seven fail and six, five and four succeed.

## Summary for an instrument maker

All numbers below count changes between two chords. Use a twenty-key instrument covering every pure major and minor triad and allow a reset between questions only in the first two columns. In an adaptive test the next chord may depend on the previous answers.

|Observation|Fixed separate|Adaptive separate|Fixed continuous|Adaptive continuous|
|---|---:|---:|---:|---:|
|Same or different|26|10|27|11|
|Three magnitude bins|16|8|23|9|
|Four magnitude bins|12|7|23|8|
|Exact signed jump|12|7|23|8|

These are all sharp. Exact magnitude shares the signed row. The decoder files concern the ideal fixed instrument. The jump limits for singers earlier in the report concern choices among available tunings.

## If the instrument has fewer than twenty keys

Now vary purity itself. Choose one realization of every chord with no constraint on changes, and minimize the largest absolute cents error in **any of its three pairwise intervals**. The supplied menu has no optimizer for these occurrence partitions with within-triad difference constraints. A separate C++ search tests feasibility using exact integer bounds.

### A second budget curve — errors inside the chord

Write a and b again for the fifth and minor-third offsets in cents. The maximum interval errors below count the third-to-fifth interval too. Each name can have multiple tunings, and key budgets are upper bounds.

|Keys|Smallest worst internal error|Cents|
|---|---|---:|
|12–14|b|15.641287|
|15|b−a|13.686286|
|16–17|(b+3a)/4|5.376572|
|18–19|b/3−a|3.258761|
|20 or more|0|0|

**How to tune them.** A level is a pitch offset relative to the nominal note. Number the root p modulo 12, C=0. Each list below gives the levels of the root, third and fifth. Identical levels at the same name share a key.

* Twelve keys use equal temperament.
* Fifteen keys use units of a. Choose t among −4,−3,−2,−1 congruent to −p modulo four. A major triad takes (t,t,t+1), a minor triad (t,t+1,t+1). Only the three names divisible by four need two levels, −4 and 0.
* Sixteen keys use indices 0 through 15, with index x meaning name 7x modulo 12 and offset −x(b−a)/4. Major uses (x,x+4,x+1) for x=0,…,11. Minor uses (x,x−3,x+1) for x=3,…,14. Every major third is pure. Both the minor third and fifth fall short by the same amount. This is the quarter-comma adjustment of the fifth.
* Eighteen keys use levels 0 through 8 in units b/3. At each level y give keys to both names congruent to y modulo six. Major takes (y,y−2,y+1), choosing the root level from 2,…,7. Minor takes (y,y+3,y+1) with the root level from 0,…,5. Every minor third is pure. The other two intervals exceed their pure sizes equally.

The short lower bounds for 12–15 follow from returns. With at most two extra keys one of the three disjoint four-minor-third cycles is unsplit and forces error b. With three extras one of the four disjoint three-major-third cycles is unsplit and forces error b−a.

**Exact finite lower bounds for the rest.** Use 72 occurrence variables, three per chord. A pure offset difference w_j−w_i with allowed error T gives the edge bound X_j−X_i≤w_j−w_i+T. Identical keys add equalities within a name. For K<20 there are at least 24−K names with only one used key. Enumerate the set of such names up to transposition and inversion. For each other name try partitions into at least two groups, pruning by possible pair equalities and total count as before. In a matrix of shortest bounds d, merging i,j is possible exactly when both directed bounds are nonnegative. A new path through the merged point adds the candidate min(d(u,i),d(u,j))+min(d(i,v),d(j,v)). This is valid in place because the two relevant minima cannot decrease. Zero edges may connect previously separate components.

To see why exact candidate thresholds suffice, collapse identical occurrences. Each simple cycle of n≤K vertices requires the sum of its interval errors to cancel its drift. Conversely if no cycle violates the edge inequalities, shortest distances give an assignment. Hence a nonzero optimum is the absolute drift of some closed n-step walk divided by n. Enumerating all displacements of length at most n includes it. For testing T=(x a+y b)/q, multiply by 100q after the integer substitution of the earlier sign argument. On contracted cycles both |y| and q are at most 19, so the absolute b coefficient before the factor 100 is at most 19·38=722. This preserves signs since 722·0.000655<1. The positive margin exceeds the strict decrements. Finite initial cross-component bounds of 10¹² are harmless since even 72 edges at 100·19 times twice 1600120 units sum to less. The strict tests at 17 and 19 keys fail at the stated thresholds. Independent level recipes attain them.

Run `g++ -O3 -std=c++17 tolerance.cpp -o tolerance` and `python3 -B sweep.py 12 13 14 15 16 17 18 19`. See sweep.txt and pure12.txt through pure19.txt for the strict and closed cases. Run `python3 -B tuning_levels.py` for direct verification of the recipes. Error pairs (u,v) in tuning_levels.txt mean (u a+v b)/12.

### A small relaxation eliminates eight keys

There is a precise bridge between the two curves. Allow absolute error δ in each of the three internal intervals, 0≤δ<b, and ask for the smallest possible worst jump. The sharp jump is b−δ. To attain it with one card per chord requires **32 keys for δ<a and 24 for a≤δ<b**.

Put s=b−δ. Every ascending minor third gains at least s relative to nominal. The four-minor-third circuit therefore forces at least s on one change. At equality every such third gains exactly s, and its top must fall exactly s to the lower end of the next. Choosing either containing triad independently gives the same three lower offsets L_i indexed modulo three as in the pure case. Each name p already needs L_p and L_p+s. The other two chord roles at p must fit between them.

Write e_i=a−(L_i−L_(i−1)), with sum 3a. A fifth in either type of chord must have offset increment in [a−δ,a]. Indeed subtracting the minor-third increment s leaves the other interval, which must be within δ of a−b. Thus at p the minor chord's fifth must be a distance in [e_p−δ,e_p] above the lower end and the major chord's root a distance in [e_(p+1)−δ,e_(p+1)] below the upper end. Intersect both distance ranges with [0,s]. Conversely any such choices work because each extra occurrence belongs to a separate chord with both other notes fixed.

If δ<a then e_i≥0 and s>b−a>3a. The two extras cannot meet, since their distances sum to at most 3a. Each e_i>δ costs eight extra keys across the twelve names. At least one such index exists by the sum. Taking the e triple (3a,0,0) realizes exactly one, as the corresponding cyclic differences sum to zero. If δ≥a take all L_i equal and both distances zero. This gives two keys per name and attains s. At δ=b equal temperament already has zero jump.

## Two versions per name — how close can a split keyboard come?

The signed area obstruction forbids exact purity when the instrument allows at most two versions of every pitch. The size of the unavoidable error is surprisingly small. Put f=9a−b=1.9537… cents. This is the discrepancy of eight pure fifths followed by a pure major third against five octaves.

|Budget with at most two versions per name|Least worst internal error|
|---|---|
|12–17|Same as the preceding internal-error table|
|18–20|b/3−a ≈ 3.2588 cents|
|21, 22 or 23|f/9 ≈ 0.2171 cents|
|24|f/10 ≈ 0.1954 cents|

Every recipe through eighteen keys above uses at most two versions per name. At budget twenty the new cap prevents the exact solution. The same occurrence search, restricting each nonsingleton group to two versions, now excludes strict improvement over the eighteen-key tuning. Build two_slots.cpp with the same compiler flags and run `python3 -B sweep_two.py 20`. It tests 204 singleton-set representatives at the threshold, of which 51 pass the singleton stage. For this search replace 19 by 20 in the earlier coefficient estimate, giving 800 instead of 722.

A simple construction comes within about a fifth of a cent. Number 21 keys from n=0 through 20. Key n plays name 7n modulo twelve at offset nb/9. Major triads use (n,n−8,n+1) for n=8,…,19. Minor triads use (n,n+9,n+1) for n=0,…,11. The minor third is exact. The other two intervals have error −f/9. A separately tuned 24-key table below gains another tenth of that error.

### A line coordinate survives small errors

Assume for now error at most f/9. In the graph on actual keys, follow the three interval step vectors as before. A simple cycle has at most 24 edges. Its displacement (x,y) obeys

    7x+4y ≡ 0 modulo 12,
    |(x−7y) a − (b−8a)y| ≤ 24f/9.

Since |y|≤24 and 0<b/a−8<0.001, the integer h=x−7y satisfies |h|≤2. Substituting in the congruence gives y≡h modulo 12. With |x|≤24 only y=h works. Hence every cycle displacement is a multiple of (8,1). The coordinate n=x−8y is therefore single valued on keys by path lifting. Set each component's origin so its names are 7n modulo twelve. Distinct keys may have the same n.

For each lifted triangle let F be the actual key's n minus the grid vertex's n. This is constant across its three vertices and changes under a period λ by −(1,−8)·λ. As in the jump matrix argument, J=F_left−F_right is a conserved scalar flow, now with

    Σ (J_e/12) e = (8,1).

Here J is divisible by twelve since names agree. On any nonzero edge the two incident triangles use different n values at **both** endpoints. The cap of two means the absolute jump is constant throughout a connected component of nonzero edges. Orient the edges toward positive J, meaning the larger n lies on the left. The oriented graph decomposes into directed simple cycles by conservation.

Following such a cycle, the higher key at each name links to the higher key at the next name along the left triangle, and the lower ones similarly along the right. Both are closed walks on actual keys. Hence cycle periods are multiples of (8,1). A nonzero one has length at least nine and at most twelve, so its period is ±(8,1). There can be only one component containing nonzero periods, since two disjoint components would need at least eighteen names. The displayed sum forces its absolute jump to be exactly twelve and guarantees a cycle with positive period. This already requires at least nine split names, so at least 21 keys.

### Why the last tenth can be saved only once

A positive simple cycle of length n supplies two walks with discrepancy f. For n≤10 at least f/10 per interval is necessary somewhere. If two successive steps sum to a single step, they turn through 120 degrees. On the inside of this turn the triangle between them supplies a direct edge between the same two keys. Replace those two steps by one on that side. Consecutive 120-degree turns to the same side would close a triangle in three steps, contradicting simplicity. Hence all such shortcuts on one side can be taken together.

The finite count in seam.py enumerates directed words starting at zero, ending at (8,1) with at most twelve steps, forbidding repeated names except closure. The recursion discards a prefix if even the grid distance to the target exceeds the remaining length. At lengths 9,10,11,12 the minimum counts of 120-degree turns, including the corner at the starting point, are respectively 0,0,1,3 (seam.txt). Thus at length 11 one side saves one step, and at length 12 one side saves at least two. This gives f/10 in all cases. A length-ten cycle with no sharp turn explains how the nine-step conjecture can fail.

### The remaining finite count

To exclude error strictly below f/9 on 23 keys, rotate each cyclic step word to its lexicographic minimum and transpose its start to zero. There are 44 words. Following a word determines every cycle vertex's lower n by cumulative steps 1,−8,9 for fifth, major third and minor third (negate on reversal). Its upper n is twelve higher. At most three names lie off the cycle.

For each triangle touching the cycle, try all root levels consistent with its incident cycle vertices. Require different levels for each shared endpoint on the two sides of every cycle edge. Compare the levels at that endpoint, since the roots on the two sides usually have different names.

**A shortcut using only the original musical question.** Run `python3 -B ring.py`. Of the 44 cyclic words, 27 fit within the eleven possible split names. There are 113 placements of the incident chords after the endpoint check. In 108 the assigned keys already contain a path of eight rising fifths followed by a rising major third back to the very same key. In each of the five remaining cases some name outside the cycle must use just one key because at most 23 keys are available. Try each such name as a singleton. All nine possibilities give the same type of return. The script needs only the edges of realized chords. From each possible start it follows eight fifths and tests adjacency back to the start (necessarily a major third). Unassigned endpoints can be left out since adding keys cannot destroy a witnessed path. Thus 23 keys force at least f/9.

**Separate difference-constraint check.** For the remaining names try all assignments of six occurrences to two keys with the first occurrence on key zero. A single version is included. Prune if more than the budget's number of split names is required. The difference-constraint check uses actual interval offsets a·Δn+f·Δy. A negative cycle on even a partial assignment excludes it. This relaxation need not enforce every geometrical relation off the cycle since every actual tuning gives a branch.

For thresholds f/D, D from 9 through 12, multiply bounds by D after substituting the same integers A,B as before and deduct one per strict edge. Coefficients of b on a simple cycle have magnitude at most 24(D+1), so the sign and strictness argument applies. Bellman–Ford starts all potentials at zero. An update on round 24 implies a negative cycle in this 24-slot graph. At D=9 strict and K=23, 27 of 44 words fit the cycle-length budget and 113 placements reach the assignment stage. None succeed. At D=10 strict and K=24 the search also excludes any improvement, agreeing with the shortcut argument. The original exploratory y-only cost projection omitted n on unassigned off-cycle keys and was replaced by the full expression before drawing conclusions. A preliminary filter on unequal root levels admitted extra cases compared with checking shared endpoints, giving 672 placements at 23 keys. The corrected comparison gives the 113 above and the same optimum. The earliest budget filter for the closed ten-step trial checked newly added splits only. The current version also checks the cycle length.

Run `python3 -B seam.py`, `python3 -B cap2.py 9 1 23`, `python3 -B cap2.py 10 1` and `python3 -B cap2.py 10 0 > cap10closed.txt`. A final argument is the optional key limit. The middle flag is one for strict and zero for closed.

### A table to try

Each pair (u,v) below is the offset (ua+vb)/10 cents. Number the names 0 through 11 from C. For each name, read its six bits in order of the chords containing it, sorted by root number with major before minor at a tie. Zero selects the first pair and one the second.

~~~
0 (12, -18) (6, -4) 001001
1 (7, -23) (1, -9) 101101
2 (5, -15) (-1, -1) 100001
3 (9, -21) (3, -7) 110100
4 (13, -27) (7, -13) 011011
5 (11, -19) (5, -5) 011010
6 (9, -11) (0, -10) 001100
7 (4, -16) (22, -18) 110000
8 (8, -22) (2, -8) 100110
9 (6, -14) (0, 0) 100100
10 (10, -20) (4, -6) 100110
11 (14, -26) (8, -12) 100111
~~~

Run `python3 -B fine.py`. In units of (ua+vb)/10 cents, the only error pairs are (−9,1),(0,0),(9,−1). Thus every error is zero or ±f/10. This is an interval calculation, with no inference about audibility.

## A general law for split keyboards

The twenty-key answer suggests a design rule for any number of names. The extra keys count a shortest network joining three copies of a pitch in the unrolled interval grid, plus one. This ties the cost of tuning a whole instrument to the original question about the shortest drifting walk.

## Model and theorem

Let Λ be a rank-two sublattice of the integer plane. Identify points differing by Λ, leaving N names. Require the three interval steps (1,0),(0,1),(1,−1) and their negatives to represent six distinct nonzero names. This ensures the elementary triangles form an ordinary triangulation on the quotient torus, with unambiguous edges. Require both elementary triangle shapes at every translate. Each key has one name and one frequency up to octaves. Different keys may have the same name. Edge steps are pure ratios 3/2, 5/4 and 6/5 respectively. No nonzero integer displacement gives an octave by prime uniqueness. The model concerns exact ratios assigned to named intervals. No assumption of proximity to an equal division is required.

Write D(x,y)=max(|x|,|y|,|x+y|), the grid distance already derived. Define

    L = min [ D(w) + D(w−u) + D(w−v) ]
        over w in the integer plane and independent u,v in Λ.

Then the minimum number of keys to realize all 2N chords is exactly

    K_min = N + L + 1.

The same argument works for any two generator ratios independent modulo octaves, using their quotient as the third step. The three terminals 0,u,v are different copies of one name. They must span two directions. The network can branch at a different name w.

## A crossing fact

A closed path on the quotient lifts to a path displaced by an element of Λ, its period. Two disjoint closed paths have dependent periods. To see this, use positively oriented basis coordinates of Λ and count signed transverse intersections after a small perturbation. Replacing a segment by the other two sides of a triangle leaves the count unchanged since entries and exits across the triangle cancel, counting translated copies if the triangle wraps. A polygonal path can therefore be replaced by a horizontal then vertical path with the same endpoints in the lift. For periods (r,s),(t,z) in basis coordinates, the signed count is rz−st, by counting crossings of horizontal and vertical traversals after shifting their base points. Disjoint paths start with count zero. All paths used below can be taken polygonal.

## Lower bound — where a keyboard must split

Choose one realization per triangle, assign coordinates to used keys by the path lift, and define F on lifted triangles as in the signed-area argument. That argument works unchanged with fundamental area N, since F(T+λ)=F(T)−λ. Thus all polygon areas sum to N.

Across each oriented grid edge e define J_e as F on the left triangle minus F on the right. This jump is independent of lift. Keep only edges with nonzero jump, forming a graph G. Its vertices are exactly the names with more than one used key, since the incident triangles are cyclically ordered. Let s be their number. At least two additional keys beyond N+s are needed. With none, every polygon has zero area. With just one, the only three-version polygon has symmetric side counts by cancellation with the others, hence also zero area as shown earlier. Therefore K≥N+s+2.

**Why G carries two independent periods.** Each coordinate of J is a conserved flow, since outgoing jumps around a vertex telescope. There is also an exact matrix identity, summing once per edge oriented in the three positive directions, with e a column vector.

    Σ J_e eᵀ = N [ 0   1 ]
                 [−1   0 ].

Indeed F(T) plus the centroid of T is periodic. Its contribution to the sum vanishes face by face because a triangle's oriented sides sum to zero. For the three directions in the order of the model, the left minus right centroid differences are (−1,2)/3, (−2,1)/3 and (1,1)/3. Negating their outer products with the respective directions and summing gives the displayed matrix per name. A conserved flow is a linear combination of cycles. For example, subtract the fundamental cycle flow on each edge outside a spanning forest until a conserved flow on a forest remains, necessarily zero by stripping leaves. Summing e around a cycle gives its period. The two independent matrix rows therefore require two independent cycle periods. The crossing fact puts them in one component.

Take a spanning tree of this component and add two edges whose fundamental periods are independent. The resulting graph has at most s+1 edges. Prune leaves. A connected two-cycle graph left this way is either two loops meeting at a point, two loops joined by a path or three paths between two branch points. This follows from Σ(degree−2)=2. Disjoint loops joined by a path are excluded by the crossing fact. In the meeting case use the two loops and a zero-length path. In the three-path case lift the paths from one branch point to three copies of the other. Their endpoint differences are independent periods because pairwise path differences generate the cycles. Translate one endpoint to zero. The sum of path lengths is at least L, so L≤s+1. Combining with the key count gives K≥N+L+1.

## Upper bound — cutting along the network

Take three shortest grid paths from a minimizing w to 0,u,v. Project their union to the named grid. The resulting connected graph carries both independent periods and has at most L edges. Keep a spanning tree and two independent cycle edges and prune leaves as above. Call its edge count E and its vertex count V. Then E=V+1 and E≤L.

Cut the surface along those edges. Concretely, at each vertex create one key per sector of incident triangles between consecutive cut edges. An untouched name keeps one key. Sectors around a vertex of degree d in the cut graph number d. Hence the total key count is

    N−V+Σd = N−V+2E = N+E+1 ≤ N+L+1.

To tune these keys, walk between triangle centers only across uncut edges. Any closed walk of this kind avoids the entire cut graph, so its period has zero determinant with two independent periods and vanishes. Thus each connected group of triangles can be lifted consistently into the plane by path following. Triangles in each sector agree on the lifted vertex through their successive shared edges. Assign the pure frequency product from each lifted coordinate. This realizes every chord. Together the two bounds give equality.

## Computing the network without a grid search

For a fixed triple 0,u,v take the medians X,Y,Z of x,y,x+y separately, with corresponding ranges R_x,R_y,R_z. The minimum over w equals

    (R_x+R_y+R_z+|X+Y−Z|)/2.

Indeed twice D is the sum of three absolute coordinate values. For three scalar observations the sum of distances to a point is at least the range plus distance to the median, with equality anywhere within the observed range. The three median discrepancies cost at least |X+Y−Z| by the triangle inequality. Take w=(X,Y). At least one observation has both x≥X and y≥Y because each property holds for two of the three observations. Similarly for ≤. Thus X+Y is within the observed range and equality holds. To make the remaining search finite, start with any basis cost. Each terminal difference has length no greater than the total network length, so only lattice points in that radius need inspection.

## A whole family with the rectangle answer

Suppose Λ has basis (m,t),(0,n), with positive integers m≥n and any integer t, subject to the six distinct step condition. Then N=mn and

    L=m+n,      K_min=(m+1)(n+1).

Three independent-position terminals with three different x values span at least 2m in x. Otherwise translate to put two on x=0, separated vertically by at least n. For a junction at horizontal coordinate r the sum of its distances to these two is at least |r|+n, by the absolute-coordinate identity. The third costs at least m−|r|. For equality take u=(0,n), v=(m,t′) with t′ congruent to t modulo n in [−m,0], and w=0. A rectangle with m+1 columns and n+1 rows supplies all chords directly, since the lower left corners of its mn squares represent all names once.

For the usual twelve names, Λ has basis (4,−1),(0,3). Thus the theorem independently yields 20. With a longer vertical period the branch point can improve on two separate loops. For example take Λ generated by (2,2),(−2,4). Its index is twelve. All nonzero periods have D≥4, since both coordinates are even and after halving the two coordinates agree modulo three, excluding the six unit steps. The three terminals 0,(2,2),(−2,4) are pairwise distance four and junction (0,2) costs six. No smaller cost is possible since twice the network length dominates the sum of pair distances. This grid needs 19 keys, whereas two separate loop lengths sum to at least eight. Here the twelve names form a different group from the chromatic keyboard.

## Comparing grids with the same number of names

For a junction with three arm vectors r,s,t and lengths a₁,a₂,a₃ in D, the determinant of two terminal differences is the sum of the three cyclic determinants of the arms. A pair of unit hexagon vectors has absolute determinant at most one by checking the vertices and using linearity. Thus

    N ≤ |det(s−r,t−r)| ≤ a₁a₂+a₂a₃+a₃a₁ ≤ L²/3.

Consequently at least N+1+ceil(√(3N)) keys are needed. This bound uses only the number of names and the two pure generators. It is attained at N=3k² by arms k(1,0), k(−1,1), k(0,−1) with k≥2. Their terminal differences generate a lattice with shortest length 2k, by scaling the twelve-name example. The installed menu has no search over triangular-grid period bases by index and network cost. For finite independent comparisons below use integer enumeration.

### An exact arithmetic test for the best possible size

Let H=ceil(√(3N))≥8. Allow the naming lattice to vary. The lower bound N+1+H is attained **if and only if** there are nonnegative integers a,b,c,p with

    a+b+c=H,     0≤p≤min(2,c),     N=ab+bc+ca−pa.

For a cyclic group of names add gcd(a,b,c,p)=1. Here a,b are lengths, unrelated to the earlier cents variables.

**Necessity.** Take a minimizing terminal triangle. Its absolute determinant is N because it is a positive multiple of N at most H²/3 and 2N exceeds this. Use the coordinate median junction. Either a terminal is the junction, giving determinant at most H²/4, or there is one terminal on each coordinate axis after translation. Since N>(H−1)²/3≥H²/4 for H≥8, the first case is impossible. The two axis arms cannot point both positive or both negative. For example, with terminals (a,0),(0,b),(−h,−k) and h,k nonnegative, the third length is h+k and the determinant ab+ak+bh is at most H²/4. Indeed if a≥b it is at most a(b+h+k), and symmetrically otherwise.

By interchanging coordinates and negating both as needed, take terminals (a,0),(0,−b),(−h,k), h,k≥0, with h≥k (swap and negate together if needed). Put c=h and p=h−k. Expansion gives the stated equation. For p≥3 and H≥8,

    N ≤ a(H−a)+(H−a)²/4−3a ≤ (H²−3H+9)/3 ≤ (H−1)²/3,

by maximizing the quadratic. Hence p≤2.

**Sufficiency.** The displayed terminals with h=c and k=c−p generate by differences a period lattice of index N and cost at most H. No nonzero period can have length at most two. Otherwise its determinant with some independent terminal difference is at least N and at most 2H, impossible because N>(H−1)²/3>2H for H≥8. Thus the steps are valid. For cyclicity the gcd of the four entries of the two basis columns must be one, by integer row and column reduction (the first Smith factor). These entries generate the same integer ideal as a,b,c,p.

**An infinite exact exception.** Take N=3k²−2 with k≥3. Here H=3k. For p≥1 the same quadratic estimate with 1 instead of 3 gives N≤3k²−k+1/3, too small. For p=0 write a=k+x, b=k+y, c=k−x−y. The loss x²+xy+y² would have to equal two. Modulo three it is (x−y)². Thus the bound fails. One more unit works with a=k+1,b=c=k,p=2. Its determinant is N, the gcd is one and N>2(3k+1). Even with cyclic names the exact minimum is N+2+H. The first case is 25 names requiring 36 keys.

### Finite comparison

The integer search grids.cpp tries terminal pairs u=(a,b), v=(c,d) with D(u),D(v),D(u−v)≤90, moving u into the nonnegative cone by grid symmetry. It uses the median formula, rejects periods of lengths one or two by explicit lattice membership and records the smallest cost per index, both freely and with cyclic names. It suffices to search bases. Indeed if two independent periods span a proper sublattice, a nonzero coset has a representative inside their half-open parallelogram. Reflect through its center if needed to put it in the closed triangle. This extra point is not a vertex. Replace a farthest vertex in its positive barycentric support by that point. Convexity of D gives no cost increase at the old junction, the triangle stays independent and the index strictly decreases. Translate a vertex back to zero and repeat.

Run `g++ -O3 -std=c++17 grids.cpp -o grids`, `./grids 90 > grids.csv`, `python3 -B grid_stats.py grids.csv` and `python3 -B criterion.py`. Zero cost in the file means no witness within the search cap. The cap is computational. It imposes no restriction on the grid theorem. Every index 7 through 2592 has a witness in both columns. For unrestricted groups the excess over H was zero, one or two at respectively 1923, 637 and 26 indices. The cyclic counts were 1736, 819 and 31. The first unrestricted miss was 25 and the first excess of two was 463. The first cyclic miss was 12. The independent threshold formula agreed for every N from 17 through 2700, including cases where cost above 90 could only be reported as a miss. For unrestricted names, p=0, then 1, then 2 supplied 1545, 425 and 15 first successes. The initial p≤1 attempt missed 15 cases beginning at 49. The two-unit correction resolves all of them.

### A reversal at large sizes

In the finite table the most frequent outcome is hitting the geometric bound exactly. In the limit the picture reverses. Let M(N) be the least network length over naming grids of index N, optionally restricted to cyclic groups. Then

    √(3N) ≤ M(N) ≤ √(3N)+O(N^(1/4)),

yet for every fixed integer g≥0, the fraction of N≤X with M(N)≤ceil(√(3N))+g tends to zero as X grows. The additional number of keys beyond the geometric minimum grows without bound in density while remaining small compared with the √N cost of splitting.

**Construction for every sufficiently large N.** Set k=floor(√(N/3)), h=ceil((N−3k²)/k), Δ=3k²+hk−N. Thus h is bounded and 0≤Δ<k. Choose the least positive z with 3z²−hz≥Δ. Then z=O(√k) and R=3z²−hz−Δ is nonnegative and O(√k) by the last increment. Put

    a=k+z,   b=a+1,   c=a+R,   p=6z+2+2R−h.

Since 3z≥h, p is positive, and eventually p≤c. Direct expansion gives ab+bc+ca−pa=3k²+hk−Δ=N. The axis construction above remains valid for this larger p because N>2(a+b+c) for large k. Consecutive a,b give a cyclic grid. Its cost is at most 3k+3z+1+R.

**Why no fixed allowance works for most N.** For a fixed g and large H, suppose L=M(N)≤H+g. Again the determinant must be N and N>L²/4. The median argument therefore yields N=ab+bc+ca−pa with a+b+c=L. The inequality N≤L²/4+aL/2 gives a bounded below by a positive constant times L. Since pa≤L²/3−N=O_g(H), only boundedly many p are possible. For each L,p,

    L²−Lp+p²−3N = Q(a−b+p,b−c),     Q(x,y)=x²+xy+y².

These nonnegative integers are O_g(H), and different N give different integers at fixed L,p. Values represented by Q have density zero, as shown next. Thus only o_g(H) indices in the shell (H−1)²<3N≤H² can work, since L,p have boundedly many choices. Summing shells gives the result.

**Elementary density argument.** For each prime q congruent to two modulo three, divisibility of Q(x,y) by q forces both coordinates divisible by q. Otherwise dividing by a nonzero coordinate gives a nontrivial cube root of unity modulo q, impossible since three does not divide q−1. Thus residues divisible by q but not q² are forbidden. For a finite set of such primes, the Chinese remainder theorem bounds upper density by the product of 1−1/q+1/q².

For completeness the reciprocal sum of these primes diverges. For real s>1 compare the absolutely convergent series Σ n^(−s) with Σ χ(n)n^(−s), where χ is zero on multiples of three, +1 on residue one and −1 on residue two. The second series, pairing consecutive nonzero terms, stays between 1−2^(−s) and 1. The first diverges as s decreases to one. Multiplying the geometric series prime by prime, their ratio equals (1−3^(−s))^(−1) times the product over q≡2 of (1+q^(−s))/(1−q^(−s)). Convergence of Σ 1/q would bound this product uniformly, a contradiction. Hence the density product can be made arbitrarily small.

## Exchange note and next question

A separate connection arose in the binary rhythm argument in TWO. In the parity step, disjoint Fourier supports imply the cyclic product of a half-period sum and difference vanishes. Reducing modulo two makes that product a square. Squaring permutes positions on an odd clock, so every difference bit vanishes. This is a short way to obtain the overlap needed there. See the Run 114 exchange note in outbox.jsonl, record 15, and Step 1 in `../TWO/universal.md`. The convolution argument uses only parity and cyclic order.

**For the next investigation**, what is the least possible worst common-note jump on a fixed twenty-key keyboard if each of the three intervals in every triad may be up to one cent from pure? The pure answer is about 41.06 cents. The two budget curves separately optimize purity and jump size. The mixed question asks how much of that jump a single cent can buy back.
