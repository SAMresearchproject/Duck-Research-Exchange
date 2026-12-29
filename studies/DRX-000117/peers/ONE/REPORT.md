# ONE · A shortcut that only helps when the reader can change its mind

Allowing one more pair of sites to be compared can save an arbitrarily large number of measurements, even with just three wrong answers allowed. **If every measurement must be chosen in advance, the same shortcut saves nothing.** The difference comes from what a reader can do after two long paths disagree.

**Keywords** — SAMcalc 3.3, common record, relative information, error correction, adaptive sensing, graph cuts, binary cycle basis, group actions, cube, D4, fault budgets.

Imagine switches at the corners of a triangle and another switch at a central hub. Each corner connects to the hub by a chain of s links, with another switch at every intermediate site. A measurement returns zero if two neighboring switches agree and one if they differ. The aim is to recover all settings relative to the hub, allowing an adversary to substitute up to three answers. Now allow the reader to compare the hub directly with one corner, as often as needed. Each reading costs one measurement. That gives a reference against which every chain can be checked independently.

| Links per chain | Fixed minimum either way | Adaptive lower bound before | Adaptive upper bound after | Guaranteed saving |
|---|---|---|---|---|
| 22 | 267 | 179 | 178 | ≥1 |
| 64 | 771 | 515 | 472 | ≥43 |
| 256 | 3,075 | 2,051 | 1,816 | ≥235 |

The bounds in ONE-37 and ONE-38 give a saving of at least s−21. They hold for any nontrivial finite group of settings, including transformations whose order matters. Try `python3 -B shortcut.py` beside the staged engine copy. The three-error rows in shortcut.txt show observed peaks separately from these mathematical bounds. The derivation is in shortcut.md.

## The three-error argument in full

For switches an edge reports the XOR of its two settings. For transformations it reports the relative change from one endpoint to the other, x_i⁻¹x_j. Multiplying these reports in path order cancels all intermediate settings. Two configurations are considered the same answer when they differ by a common left multiplication at every site. For binary switches that simply means turning every switch over. A substitution changes one reading. A fixed reader commits to every edge occurrence in advance. An adaptive reader can choose the next edge after seeing previous replies.

**Why a fixed reader gains nothing.** Each cut needs seven measured crossings. Otherwise flipping one side gives two configurations whose reports differ in at most six places. The differences can be split between two error budgets of three. Conversely any two genuinely different configurations have different reports across some cut. For transformations use a level set of the sitewise multipliers relating the two configurations.

On one path let p be the fewest copies of any edge. Two edges on that path enclose a segment, so each other edge needs at least max(p,7−p) copies. The suffix after a least-measured edge includes its corner. At least 7−p more readings must cross from that corner along rim edges or the shortcut. Count half of these toward this path because a rim reading serves two corners. The path's charge is at least

    p + (s−1) max(p,7−p) + max(0,7−p)/2 ≥ 4s+1.

The minimum occurs at p=3. Summing gives 12s+3. Attain this by reading one edge on each path three times and the others four times, then every rim edge twice. To check any cut consider the side away from the hub. Two crossings on one path already give seven. Otherwise each separated corner contributes at least three, and separating just one or two corners adds four rim readings. This works unchanged after adding the shortcut.

**Why the original adaptive reader needs at least 8s+3.** Take the loop made by two long paths and the edge between their corners. Pretend every reading on this loop is identity except one edge reporting a nonidentity value. The product fails to close. There are 2s+1 possible explanations obtained by correcting one loop position. Each is a valid source. Extend it onto the unused third path by copying one of the two paths site by site. Now every available question has an answer agreeing with all but at most one explanation.

Give each explanation four lives and spend one on each disagreement. The reader must reduce the field to one. Each answer can spend at most one life under the described adversarial replies. When only two explanations remain, alternate which one pays on separating questions so both survive until only one life each remains. The needed depth is at least 4(2s+1)−1.

**How the shortcut reader finishes within 7s+24.** Read two rim edges and the shortcut seven times each, taking the majority. This costs 21 and determines all three corner settings relative to the hub. Allow all three faults again for the rest of the upper bound. Collect one answer for each long-path edge. A path whose product misses its known endpoint relation contains at least one error. Remove that entire path's readings, debit one error and refill. A complete consistent set of 3s readings is a packet. If a packet is wrong it contains at least two errors, since changing just one factor changes a path product.

With at most one error remaining, a consistent packet finishes the job. Otherwise start filling another packet, retrying any edge that disagrees with the first. If two answers disagree with the prediction, remove those two replies and the first packet. This debits two errors whether the prediction is correct or wrong. The partially filled second packet keeps its matching readings. Refill it as before. Two matching packets suffice since four errors would be needed to make both wrong.

If a packet is discarded, at most one individual path can also be discarded. Pay at most 3s+3s+s for the discarded packet, final packet and discarded path. If no packet is discarded, either at most three paths are discarded before one final packet, or at most one path is discarded before two matching packets. Both fit the same 7s. There are at most three extra conflicting replies. With the initial 21, this gives 7s+24. Subtracting from 8s+3 explains the guaranteed saving s−21.

**How the question arose.** I started with a smaller puzzle. When two readers see different pairs, can they still agree on something? SAMcalc's common_record operation gave the whole shared partition. This led to a hidden bit in an eight-site cube, then to the cost of recovering it when readings can be wrong. An exact census of 995 allowed-pair graphs exposed three seven-site examples with an unusual cost of 19/4 per fault in the leading term. Those three graphs led to the shortcut family above.

Two wider results came out of the same work. On any connected graph, a fractional cut cover and a binary cycle calculation determine the leading adaptive cost at high fault budgets (ONE-28 through ONE-31). When every pair is available, we obtained exact depth at every size with one, two or three substitutions, and for broad ranges at every higher budget (ONE-19 and ONE-41 through ONE-49).

The three-error argument is also available separately as walkthrough.md. The arithmetic source is the byte-identical copy of `../../reading/03_samcalc_v3_3.py` imported as samcalc_v3_3.py, version 3.3.0. Both SHA-256 values are 04e11b66194fad8c76a4e7ab215ff21068b89a1510b55ee4311705a2d9acdcb0 (provenance.txt). Python scripts use the standard library. GUIDE.md and CAPABILITIES.md separate built-in calculations, new compositions, independent checks and the one live SLC calculation.

## ONE-02 · Square

Two readers can agree on whether four switches have an odd number on, even when they measure no pair in common. Put the switches in a square. One reader checks whether the ends of each row differ. The other checks columns. Each reader adds their two answers modulo two. **That single bit is the entire common record**, even allowing arbitrary decoding functions. With one substitution allowed per reader, measuring each pair twice loses the bit. Three copies restore it.

I started by asking what separate observers retain. The surprise was that the connections between their groups of sensors give an exact count. In demo.py the switch order is row-major. The 16 sources split 8 and 8 or merge into one class as above (demo.txt, rows indexed by repetition count and fault budget). SAMcalc 3.3.0 ObservationPlan.common_record supplies the classes and spanning forests. Run `python3 -B demo.py` offline with the unprefixed engine beside it. See provenance.txt for staged path, copy and SHA-256.

## ONE-01 · From local cuts to a shared cycle

Assume all binary assignments to n vertices are possible. Each observer reads endpoint XOR on an undirected multigraph, with one edge per occurrence, and tolerates b arbitrary substitutions. Within each graph group vertices together when no cut of size at most 2b separates them. Call these groups blocks, including singletons.

Flipping a set S changes precisely its boundary edges. Two words can yield a common received word exactly when at most 2b readings differ, by splitting the differences. Thus every common label is invariant under all small-cut flips in every graph. Conversely labels constant along these moves decode separately, since all sources consistent with any received word agree on the label.

In one graph the binary span of small-cut indicators contains every block indicator. Indeed for two small cuts A,B, the sum of boundary sizes of intersection and union is at most the original sum (check each edge), so one of intersection and union is small. The other is their known member XOR A XOR B. By bilinearity the span is closed under pointwise products, and it contains the constant one. Intersecting the small sides containing a vertex gives its block. Conversely every small cut is a union of blocks.

Stack the block indicators from all observers as rows of M. The attainable moves form its row space. Therefore a basis of ker M gives all independent shared parities by dotting against the source. Their values distinguish exactly the move cosets, giving 2^(n−rank M) classes. Every common function factors through these bits.

For two observers make a bipartite graph whose nodes are their blocks and whose edges are the original vertices joining their two memberships. M is its incidence matrix. Shared parities are even subgraphs, generated by cycles. With v nodes and c components there are n−v+c bits because a spanning forest gives independent columns (remove leaves), and each extra edge closes one cycle, including parallel pairs. The square has one cycle before the fault separates its blocks.

## ONE-03 · Information

Under uniform input each bit pattern has equal mass by equal coset size. For the square the live GEN5_ENTROPY return ONE_SHARED_BIT (bit.json, bit.submitted.json, bit.return.json) reports CERTIFIED_ENTROPY in nats with two terms −½ log(½), hence ln 2. The complete JSON receipt is bit.return.json (returned.result.output). The shortened human-readable view including the runner footer is bit.display.txt. No control was declared. This service measures information given the masses. The graph argument supplies completeness.

## ONE-04 · When the switches are transformations

Give every site a value in any finite group G, freely and independently selectable. Measure the relative transformation x_i⁻¹x_j on each oriented edge. Retain the same substitution model. Replacing x_i by h_i x_i leaves an edge unchanged exactly when h_i=h_j. If at most 2b edges differ, the boundary of each constant-h region is small. Conversely a uniform left multiplication on any small side costs at most 2b changes. The common classes are therefore orbits under the group of moves generated by these actions.

For each fixed multiplier g, small sides generate its action on every block. The intersection argument in ONE-01 now uses integer indicators 1_intersection = 1_A + 1_B − 1_union and inverses. The integer span is closed under products by bilinearity. Powers of one multiplier commute, so these integer combinations work even in a noncommutative group.

For two observers collapse parallel incidence edges into cells. Within each cell save the ratio of the first site to each other site. Every move preserves these, and only the representative remains to analyze. A commutator of left actions on two incident blocks acts only on their common cell, by ghg⁻¹h⁻¹. Hence all elements of the commutator subgroup G′ can act independently on cell representatives. What remains is the abelian quotient A=G/G′. Block moves add constants to incident cells. Negating the parameters on the second side makes these ordinary vertex differences. Set the representatives on a spanning forest to zero by solving outwards from each root. Remaining edges give independent alternating cycle sums, unchanged by any move. Two normalized configurations agreeing there differ only by available G′ actions.

With m distinct cells the exact class count is |G|^(n−m) |A|^(m−v+c). This counts all functions through their finest common partition. For the square, the only datum is a−b−c+d in A (sites in row order). The earlier parity result is its binary case.

## ONE-05 and ONE-06 · A third reader can erase the record

Add the two diagonals as a third matching. Their left actions change the square sum by 2u or −2u, for any u in A. Thus the exact remaining record is in A/2A. For a cyclic group of order three or the alternating group A4 this becomes trivial. For S3 and square symmetries D4 all the shared information survives. To see the quotients directly, S3 has commutator subgroup the three rotations (a reflection inverts a rotation), D4 the two even rotations by the same calculation. In A4 the identity and three double transpositions form a normal four-group with cyclic quotient of order three. Noncommutation gives a nonidentity commutator and conjugation cycles all three double transpositions.

Run `python3 -B groups.py` (groups.txt). Columns give group, size, observer count, copies, faults, classes and a histogram mapping class size to frequency. SAMcalc enumerates every assignment. With two then three readers it gives C3 (3,1), S3 (2,2), D4 (4,4), A4 (3,1). For two readers on S3 with one substitution per view, two copies give one class and three give two, as the cut rule predicts. These are run discoveries with no claim of historical priority.

## ONE-07 · A cube remembers more than its squares

On a cube of eight D4 switches let each of three readers measure relative transformations within both faces perpendicular to their own axis, using a spanning tree in each face. No faults here. If we reduce each switch first to its abelian quotient, the common record has 256 classes. The original readings have **512**. A single half-turn at the far corner is detectable in the shared record even though every individual switch has unchanged abelian image. Two half-turns anywhere disappear together.

Here is the general rule. On a d-dimensional Boolean cube (d≥1), index sites by subsets T of the axes. Allow all assignments of a finite group G. Each axis gives one view with exactly the two coordinate halves as its connected components. Define γ₁=G and γ_{j+1}=[γ_j,G], where brackets mean the subgroup generated by commutators. Put γ₀=G. The move group has order

    ∏_{j=0}^d |γ_j|^binom(d,j).

Divide |G|^(2^d) by this order for the common class count. The same formula holds under faults if the two halves are exactly the small-cut blocks for each axis.

To derive it, write F_S(g) for left multiplication by g on sites T containing S. We have F_empty and singleton actions from the halves. Their iterated commutators supply F_S(γ_|S|), since supports intersect and each bracket adds an axis. Conversely order subsets by increasing cardinality breaking ties arbitrarily. Each factor group normalizes the product of all later ones. Indeed the commutator with a later factor lives on the union. If the union equals the later support, use normality. Otherwise use [γ_i,γ_j] contained in γ_(i+j), hence in γ_|union|. For completeness, this familiar lower central inclusion follows by induction on j simultaneously for all i. For j=1 it is the definition. Modulo γ_(i+j), conjugating a bracket [b,c] with b in γ_(j−1), c in G by a in γ_i replaces b by u b and c by v c. Here u in γ_(i+j−1) is central and v in γ_(i+1) commutes with γ_(j−1) by induction. Thus [u b,v c]=[b,c]. This covers the generators. Descending through the ordered factors now gives a subgroup containing every original move (a zero half uses the whole cube and an inverse). The ordered product is unique because evaluating at S sees only its proper subsets and its own factor. This gives the count, since left actions on all assignments are free.

For D4, γ₂ consists of the identity and half-turn and γ₃ is trivial. Pin the origin and three unit sites to identity with global and single-axis actions. The remaining four sites have only the three pair actions left, each flipping a half-turn at one weight-two site and the far corner. These generate exactly the even half-turn patterns. In the pinned frame save four abelian images and, relative to fixed representatives, the parity of the four half-turn choices. This gives a decoder for the extra bit. Without pinning, changing a single site by a central half-turn commutes with every normalization, and any pair of sites is joined by a path of edges supporting pair flips (intersect two suitably chosen halves).

### ONE-08 · Independent orbit and compressed SAMcalc check

No installed arbitrary finite group cube orbit operation was listed. In cube.py a Python breadth-first check uses quarter-turn and reflection on each half, without the lower central formula. It finds 32,768 moves and eight fixing the pinned sites. For each nonidentity fixing move construct a column labeling cycles under repeated action on the 4,096 pinned assignments. Asking SAMcalc for the common record across these single-column views joins exactly the generated move orbits. This reduced table avoids storing 16,777,216 original rows. Run `python3 -B cube.py`. In cube.txt all 512 classes have size eight on the pinned slice. Label 0 survives two and four central flips, while one gives label 2. The quotient comparison uses ONE-07 for the abelian group of size four, giving 4^(8−4)=256.

### ONE-09 · Fourth dimension

An optional larger independent Python traversal `python3 -B dimension.py` uses the same generators on 16 sites. It reaches 2,097,152 moves, giving 134,217,728 shared classes (dimension.txt), as predicted by 8^5 · 2^6 moves. It stores the orbit in memory. The smaller cube suffices for the extra bit.

## ONE-10 · A general D4 detector

The cube suggested a design question. Can a smaller array keep the same kind of extra information once all sites have distinct block memberships? Let U be the binary span of all block indicators on n sites across any nonempty family of views. Let W be spanned by their pairwise pointwise products, including squares. Write r=dim U and s=dim W. The number of independent binary choices in the common record for free D4 switches is

    2(n−r) + (n−s).

The first term is available after passing to the abelian quotient. The second counts the extra choices above each quotient record.

Write a symmetry as rotation to power a+2z followed by reflection to power b, with three bits per site. Multiplying by a second triple (A,B,Z) on the right gives (a+A,b+B,z+Z+aA+bA) over binary vectors, using pointwise products. This follows from reversal of rotation by reflection and the carry at 1+1. Thus all moves lie in U × U × W. Projecting gives the whole U × U by independent rotations and reflections on blocks. A commutator of a rotation and a reflection gives the half-turn on the intersection, so all of W is independently available. Equalities follow, since every source orbit is free. A decoder can reduce the first two vectors modulo U by fixed linear elimination, apply those reductions as actual group moves, then reduce the resulting central vector modulo W. The correction to z matters.

### ONE-11 · Eight sites are necessary and rigid

Assume distinct sites have distinct tuples of block memberships. This excludes internal ratios of indistinguishable sites. An extra choice exists exactly when some nonempty subset S meets every pairwise intersection evenly, by taking a nonzero vector orthogonal to W. Restrict U to S and call the dimension k. The restriction is self-orthogonal, so 2k≤|S|. A basis starting with the constant one must distinguish |S| columns, so |S|≤2^(k−1). Together these force k≥4 and |S|≥8. At equality all eight three-bit columns occur once after the leading one. Thus U is exactly the affine functions on a relabeled cube, and W is the seven-dimensional space generated by monomials of degrees zero through two (independence by evaluating on subsets in increasing size). Each nontrivial view must split into two parallel planes, because each nonconstant affine function has weight four. Conversely any such family spanning all affine functions works. At least three informative views are needed.

### ONE-12 · Eight surviving partitions out of 4,140

Keep the original three axes and add one view. A single nonaffine block loses the extra bit. Indeed W already spans the even vectors, and the original U is its own orthogonal complement, so that block intersects an old affine support oddly. Exactly the one-block view and seven complementary plane pairs preserve the bit. In geometry.py the independent binary span calculation visits every partition once by inserting the last site into an existing or new block. In geometry.txt counts by (n−r,n−s) are (0,0) 757, (1,0) 1848, (2,0) 1302, (3,0) 225 and (4,1) 8. These counts use ONE-10, without generating D4 tables for all partitions.

### ONE-13 · Missing readings and the cost of the extra bit

Keep readings within their assigned faces. Any split of a four-site face introduces a proper nonempty subset of weight below four, losing the extra bit by ONE-12. In a simple graph each face therefore needs a connected graph for truthful readings, a complete graph for one substitution (every vertex needs degree at least three), and cannot survive two substitutions. SAMcalc checks all 64 labeled simple graphs per fault budget via binary relative readings in geometry.py. Eight binary classes on four sites mean exactly one block by ONE-01. The truthful counts for 3,4,5,6 edges are 16,15,6,1. For one substitution only the complete graph remains. Removing any single occurrence there loses the bit.

For b≥1 allow repeats. Each face needs at least 2(2b+1) occurrences by summing degree requirements. Take b copies of a four-cycle plus both diagonals once. Singleton cuts cost 2b+1, adjacent pairs 2b+2 and opposite pairs 4b. Thus six faces together need exactly 12(2b+1) occurrences, or 18 at b=0 using trees. This is a fixed plan with separate budgets per view. At b=1 it saves 18 readings compared with tripling each tree edge.

## ONE-14 · A working reader

Use `python3 -B decode.py`. Code a symmetry by its quarter-turn exponent plus four times a reflection flag. The table has 512 normalized face sources (fix the first site at identity) and all six ratios in lexicographic edge order. ObservationPlan.infer with one fault uniquely recovers each source on all 22,016 received words (512 times 1+6·7). Normalizing a face is an allowed half move, so each reader can combine the two recovered faces and pin as in ONE-07. This even works for one fault in each face. Each of three axis checks on all 262,144 normalized face pairs yields 512 labels of multiplicity 512. The printed example in decode.txt starts from (1,2,3,4,5,6,7,0). Each observer receives a wrong first answer and independently obtains (4,0,0,4,0). The first four entries encode rotation parity and reflection with bit weights 1 and 4. The last is the central bit.

## ONE-15 · Letting answers choose the next reading

With one substitution total per axis reader, **ten readings are necessary and sufficient** for the nine-bit record, down from twelve fixed. Read a four-cycle on each face. Consistency means the product around the loop is identity. A single changed factor cannot pass. On an inconsistent face read both diagonals. The six readings now correct one substitution by ONE-13. The unused face needs no extra readings. In adaptive.py a local decoder removes one candidate bad edge at a time and compares both diagonals. Running `python3 -B adaptive.py` gives 512 clean normalized cases costing four and 14,336 single-error cases costing six on the affected face (adaptive.txt). A fault on a diagonal would require a prior fault to reach that query.

For the lower bound, follow any deterministic policy on the all-identity input with truthful replies. Until every site has degree at least two among queries made, a single half-turn at a low-degree site could have given the same transcript using at most one fault. This changes the central bit. Thus reaching minimum degree two takes at least eight readings. If it first happens at nine or later, at query nine answer according to such an alternative from the first eight. Both sources still fit, requiring a tenth. Otherwise exactly eight edges give degree two everywhere. A disconnected two-regular four-site face consists of two doubled pairs. If such a face occurs, its two pairs can differ by a quarter-turn on one pair without changing its replies. This changes the quotient record, since a weight-two vector is not affine. Even a ninth answer can be masked by one substitution on the alternative, requiring ten.

In the remaining case both faces are cycles. At reading eight return a half-turn instead of identity. In its cycle there are four possible locations for the single fault, each realized by a central assignment. In cyclic order, numbering so the eighth query closes the cycle, these are 0222, 0022, 0002 and 0000 in decoder notation (other face all zeros). Their central bits alternate. Every edge query tests a singleton or two adjacent possibilities up to complement, never the two opposite possibilities needed to separate the bits. A query on the other face gives nothing. Thus nine cannot suffice. The last lines of adaptive.txt list this obstruction. Edge directions do not affect half-turns.

## ONE-16 · Where direct policy search ran out of room

For a lower-dimensional comparison I used free binary switches on one or two four-site faces, fixed the first site on each face at zero, and asked SAMcalc to identify all remaining switches from within-face parities. In binary.txt each line is sites per face, faces, budget b, minimax depth, search states and policy verification. Depths on one face were 3(b+1) through b=6. Two faces gave six and ten, then SearchLimit at b=2 with max_states=300000. The limit measures search work. It says nothing about recoverability.

### ONE-16a · Restoring symmetry

In symmetry.py the state of each face is its eight disagreement counts. Subtract the per-face minimum and debit that amount from the common remaining budget. Truncate above the budget, remove determined faces, and sort the others. Changing the binary reference assignment only flips fixed answer alphabets. Permuting the four sites only permutes sensors. Thus minimizing the state tuple over those actions preserves minimax depth. Each nonconstant question produces two possible normalized children. Take one plus the worse child and minimize. The cached search in symmetry.txt gives 3(b+1) for one face through b=9 and 5(b+1) for two through b=7 except b=0 which gives six. The last two columns count cumulative solve and canonicalization cache entries in this invocation. The reduction is a local independent check. Its alignment with the formula suggested a general argument.

### ONE-16b · An intermediate graph search

game.py searches an adaptive sufficient strategy on consistent multigraphs up to D=b+1=12. It tests all-consistent continuations plus conflicts. Equal repeated readings add an edge. A conflict with a parallel occurrence or a two-edge path discards the whole inconsistent circuit and debits one error. For a path of length three it uses an extra chord, only where either retained remainder is consistent by the multiplicities in paths(). Joining components never conflicts. A minimum cut of D finishes a face. Output game.txt records successful budgets 3D and cumulative cache size. bounded.py asks for 2D on a clean path and permits two extra readings at the first conflict and one per later conflict. bounded.txt gives successful searches D=2 through 20. These finite checks motivated a simpler construction independent of enumeration.

## ONE-17 · Why the first induction needed repair

The first approach (superseded.md) shrank a schedule after a contradiction and counted stored answers as savings. A later contradiction might occur before those answers were used. The argument therefore did not justify subtracting all of them. Also, simply adding copies of the same matching to K4 leaves the cut between its pairs stuck at four, insufficient at D=5. The replacement charges each complete block once and never requires later replay.

## ONE-18 · A sharp law for independent readers

For **any nontrivial finite group**, m disjoint four-site faces and b≥1 arbitrary substitutions across one reader's whole transcript, exactly (2m+1)(b+1) adaptive pair readings suffice and are necessary to recover all within-face ratios. At b=0 the cost is 3m. The same cost with m=2 applies even if we ask for just the common nine-bit D4 cube record. A single site changed by a quarter-turn and the two alternatives at opposite endpoints of a last query are already visible in that record.

The useful mechanism is to set aside complete consistent four-site graphs. Each starts with three units of cut protection. A conflicting answer can be charged to a path in such a graph while leaving one fewer unit of protection. No earlier measurement is counted twice. The full derivation, including terminal cases and the adversarial lower bound, is in theorem.md. The executable reader in reserve.py uses D4. A graph with K4 on both faces uses twelve readings for one fault. At large b, fixed cost 4(2b+1) per reader divided by adaptive cost 5(b+1) approaches 8/5.

## ONE-19 and ONE-20 · One wrong answer on a longer path

A second question was what happens beyond four sites. For one error, any nontrivial finite group and n≥1 free sites with all pair measurements available, the exact adaptive cost to recover all relative transformations is n−1+t where t is least with 2^t−t≥n. At n=5 a four-site cycle then a doubled connection costs seven in the worst case. Closing the whole path at once and bisecting its five possible failure locations would take eight. The right to make a second check disappears when the first check fails, but so does the need to protect the rest of the path. That exchange determines the best block lengths. See onefault.md for the bridge-count lower bound and construction and path.py, path.txt for a replay at n=2 through 69.

## ONE-21 · Repeated substitutions

Run `python3 -B reserve.py`. The local implementation uses SAMcalc's finite-table model of one alphabet per edge, with a new policy coded directly in Python. It uses decode.py for group arithmetic and the cube record. In reserve.txt the columns are budget, minimum and maximum actual readings, and proved worst-case bound. For each listed b there are 1,000 deterministic seeded trials, 13,000 total. Fault locations were sampled without replacement among all positions up to the worst-case depth. A location after actual stopping is unused. The last line counts branches, including 12,983 uses of the two-edge path for a missing reserve edge. All decoded faces and nine-bit records matched. Only the theorem establishes sharpness.

## ONE-22 and ONE-23 · Counting all ways the reader can stop

To check the harness as well as the algorithm I counted length-L padded transcripts with exactly t changed answers, L=3(b+1) for one face. A stopping prefix of length c containing w substitutions contributes binom(L−c,t−w)·7^(t−w) extensions for t≥w. Their sum must be binom(L,t)·7^t. The first enumeration in truncated_attempt.py broke out of an entire loop on encountering an unused final position. Earlier changed values can alter the stopping time. The count failed at b=3 (truncated_attempt.txt). Continuing to the next tuple fixes it. With `python3 -B exhaustive.py 0 1 2 3 4`, exhaustive.txt counts 1, 29, 1,366, 51,899 and 2,009,904 distinct transcripts at the identity face. Every source readout was correct and the extension counts matched for every t≤b. Keys are (actual substitutions, charged contradictions, readings). This is a single-face implementation check.

### ONE-23a · Five substitutions

A second enumeration visits prefixes directly. Given a fault pattern, replay to its stopping point c, then append each possible next changed value at each later position up to c. A future change can affect the run only if the reader reaches it. The first changed position lies in 1…12 because the clean face stops there. Run

```
python3 -B fullfive.py 5 0 1 4 5 8 9 12 > fiveA.txt
python3 -B fullfive.py 5 2 3 6 7 10 11 > fiveB.txt
python3 -B combinefive.py
```

The first shard includes the clean run. Both shards together give **81,962,728** distinct identity-face stopping transcripts. Every output was identity and each charge count was within the actual changes. The padded count at exactly five changes is 144,002,376 at length 18 (combined.txt). This optional exhaustive demonstration is much longer than the seeded reader.

## ONE-24 to ONE-27 · Which pairs are available?

The graph of allowed pairs alone determines the optimal depth for one error, regardless of the finite nontrivial group. On a consistent transcript only bridges matter. A failed closing edge leaves one jump to locate along a known path. Each feasible internal comparison now asks a binary interval question, even on a large alphabet. graph.md gives the full argument and the exact recurrence. In restricted.txt and six.txt all 142 connected simple graphs through six vertices agree with independently replayed binary SAMcalc optima.

A square needs seven readings but a triangle with a tail needs six. In ONE-26, for a cactus where no two cycles share an edge, list the cycle lengths minus one and a 1 per bridge, largest first. If these are p_i with one-based positions, overhead beyond a spanning tree is exactly max(i+p_i). See cactus.md. With b substitutions the leading coefficient is the larger of the longest block and one plus half the summed block lengths, treating each bridge as length two. cactus_budget.md gives a constructive reserve strategy and explicit additive bound.

### ONE-25a · Joining order

The symbolic recurrence on 853 more graphs in seven.txt finds 737, 84, 20 and 12 at depths 10, 11, 12 and 13. On all 995 connected representatives from two to seven sites, requiring a spanning tree before the first redundant probe never raised the one-error depth. Whether that holds on arbitrary graphs is open. The cactus formula matched the recurrence on all 102 cactus graphs in the same census (cactus.txt).

## ONE-28 through ONE-31 · The graph price at high fault budgets

Two different ways of misleading a reader determine the price. Truthful readings can conceal a regional change behind a lightly sampled cut. Alternatively, almost every answer can agree with an impossible circuit of readings, leaving the reader to find one exceptional edge. The larger cost determines the leading term on **every finite connected graph**.

Let T be the minimum total of nonnegative edge weights giving every proper nonempty cut weight at least one. Let β be the least length such that cycles no longer than β generate the full binary cycle space, or zero for trees. With n≥2 freely assigned sites, any nontrivial finite group, repeated unit-cost pair ratios on allowed edges and b substituted answers, full relative recovery has optimal adaptive price

    A(b) = max(1+T, β) (b+1) + O_graph(1).

An early weighted-source bound for consistency-forcing loop families is given in slope.md under ONE-28a. The group can be noncommutative. The leading cost is still computed with a cut program and binary elimination. On a square T=2 and β=4, giving slope four. Add one diagonal and T stays two while β falls to three, giving slope three. The diagonal matters by creating short loops, even though it buys nothing in the fractional cut calculation.

The critical step (ONE-29) is geometric. A shortest inconsistent loop longer than 1+n/2 admits a map of the entire graph back onto that loop, fixing its sites and moving at most one position along each edge. This lets the hard single-error-location family extend to the entire graph. For the upper bound the reader cancels inconsistent loops or pairs a packet of consistent answers against conflicting replies. For proofs and explicit constants see slope.md. The approach connects the full-identification dual discussed in the run with a packet inventory for relative measurements. The relevant notes from TWO and FOUR are retained in handoffs.jsonl.

### ONE-32 · Exact graph prices

In price.py a local integer simplex calculation finds the fractional cut cover. Each output line includes a packing of cuts of equal value. This certifies optimality by multiplying the cut constraints by the packing weights and summing. The script checks all constraints. No specialized cut-cover solver was listed in the supplied menus. The binary cycle basis is recovered from breadth-first trees, with justification in slope.md.

Run `python3 -B price.py 6 > prices.jsonl 2> prices.txt` and the same command with 7, prices7.jsonl and prices7.txt. The inputs are the existing graph depth files restricted.txt, six.txt and seven.txt. Each consecutive digit pair of edges gives one undirected edge. In cut the first integer is the common denominator, followed by edge numerators and a map from site masks to dual numerators. In basis each bit marks the corresponding edge in input order. A strict cycle case has an explicit retraction in site order. Among 995 graphs, 40 had β>1+T. Exactly three gave the first quarter-step value, 19/4. Their structure prompted the shortcut experiment.

### ONE-33 and ONE-33a · Streaming check

The first draft of packets.py had a missing bracket and stopped before evaluation (packet_fix.txt). The corrected reader applies ONE-30 to D4. It checks consistency with one rooted tree and, on failure, finds a shortest inconsistent fundamental cycle over all roots. Indeed an inconsistent k-cycle cannot have all its edges agree with potentials from a tree rooted on it, and the tree length bound in ONE-31 applies. Run `python3 -B packets.py prices.jsonl` and again with prices7.jsonl. For each graph and each b in 0,1,2,5,15,50 it checks clean, changed-prefix, random and rival-source answers, always within budget. All 23,880 trials returned the correct normalized assignment within the stated bound. See packets.txt and packets7.txt.

## ONE-34 · Four sites at every budget

For free relative recovery put D=b+1. An isolated diagonal can matter greatly, yet its companion can be dispensable. On four sites the six possible connected graph types have this complete catalog.

| Allowed graph | Exact adaptive price |
|---|---|
| Either tree or a square | 4D−1 |
| Triangle with tail | ceil(7D/2)−1 |
| Square with one or two diagonals | 3D |

The proof in diamond.md uses only perimeter readings for complete reserves and calls on a single diagonal when an unprotected loop fails. ONE-36a in alphabets.py checks all six graph types in SAMcalc using cyclic groups of orders 2 to 5 at b=2 and orders 2 to 3 at b=3. All 36 policies verified at the stated costs (alphabets.txt).

### ONE-35 and ONE-35a · Removing two readings can expose the parity of the error budget

In the cube reader, allowing just one diagonal on either face does not increase the optimal depth. Remove one diagonal on each face, and the extra price is exactly one when b is positive and even, zero otherwise. At b=2 the price moves from 15 to 16. A diamond with odd required clean degree cannot use a regular optimal schedule. See diamond.md for the m-face formula. Running `python3 -B diamond.py` tests 7,800 seeded cases, including the two-error change (diamond.txt). These trials give attained costs. The upper and lower arguments give the optima.

### ONE-36 through ONE-36c · Bridges as the last measurements

With r triangle blocks and a≥1 bridges on a cactus the exact adaptive depth is r ceil(3D/2)+aD+D−1. Complete the triangles first, since any fault detected there lowers the remaining cost on all bridges. See diamond.md. A separate binary five-site scan (ONE-36b) initially called a helper fixed at b=1 despite changing the printed budget (case_bug.py, case_bug.txt). cases.py passes b through. Of 48 calls in cases.txt, 45 verified and three exhausted 300,000 states. Square with tail and two triangles meeting at one vertex both cost 4D at D=2…6 in these checks. This range is finite.

## ONE-37 and ONE-39 · A pair that saves nothing in a fixed plan

Connect three corners as a triangle. From each corner run a separate path of s≥2 edges to a common hub. Now allow one additional reading between the hub and a corner. This is the pair that distinguished the three seven-site graphs priced at 19/4 from the version priced at five. The shortcut has zero weight in the displayed optimal fractional cover. Yet it shortens the loops needed to check consistency.

For b=0 a tree of 3s edges suffices in both graphs. For b≥1 the **same fixed minimum** applies with zero, one, two or three shortcut types. The formula is

    3[s(b+1)−1] + ceil(3(b+1)/2).

With one available shortcut the adaptive slope falls from 2s+1 to 3s/2+7/4. These are exact statements for every nontrivial finite group. See shortcut.md for the more general clique rim derivation.

In spokes.txt, SAMcalc fixed reproduced the seven-site formula on the original graph through b=5 and with one, two or three shortcuts through b=3,3,2 respectively. Each next call hit the 300,000-state cap. The numbering in spokes.py can differ by a rim permutation from prices7.jsonl.

### ONE-38 and ONE-40 · What a finite reader gains

Hold b fixed and increase s. Before the shortcut, the optimal adaptive depth is (2b+2)s+O(b+1) for b≥1. With one shortcut it is [3+3 floor(b/2)+(b mod 2)]s+O(b+1). The shortcut supplies an independent check on every long path after protecting the rim readings. Without it a contradiction can implicate two whole paths.

The earlier packet strategy (ONE-38a in shortcut.md) also gives a saving of at least ceil(s/2−7) at three errors. This bound is useful at shorter lengths. At three substitutions the fixed depth stays 12s+3 and the adaptive saving is at least s−21. For s=256 the old lower bound is 2,051 and the new upper bound is 1,816. Thus at least 235 questions are saved, without extrapolating from a timing benchmark. Run `python3 -B shortcut.py`. In shortcut.txt the columns give s, b, peak observed and analytic upper bound before, peak and upper bound after, lower bound before and guaranteed difference. A negative final entry means these bounds leave the comparison undecided. All 4,320 D4 cases recovered their input. The reader uses SAMcalc infer for the protected short edges and a local packet policy on the paths. See shortcut.md for both bounds and the error accounting.

## ONE-41 and ONE-42 · A change of regime after the first error

The number of sites can also grow while every pair stays available. Fix n≥2 free site values in any nontrivial finite group, measuring x_i⁻¹x_j at unit cost. Recover the whole arrangement relative to one site. With no substitutions, n−1 readings suffice and are necessary. With one substitution, ONE-19 finds a logarithmic overhead beyond n−1. For every fixed b≥2 and all sufficiently large n, the overhead above n(b+1)/2 becomes **at most b+1**.

Put D=b+1. The exact adaptive minimum in that range is

    ceil(nD/2) + D − (nD mod 2).

There is a reason parity appears. On the all-identity path each site must participate at least D times, or one changed site can be hidden. When nD is even and this floor is attained, the last reading joins two sites both one short of their required degree. A wrong answer can be explained by either endpoint changing or by a single error on the original source. This costs one more query than the usual last-switch bound.

The constructive solution is to arrange a graph in which every cut of size at most twice the error budget isolates one vertex or a neighboring pair. Two surviving arrangements must then agree almost everywhere after a common change of coordinates. An adaptive reader settles the few remaining differences. For odd nD the initial design deliberately leaves three sites one degree short. The analysis in odd.md shows how to finish that case, including a separate three-site rule when b=2.

### ONE-43, ONE-44 and ONE-48 · Exact small-budget laws

| Substitution budget | Sizes | Minimum worst-case comparisons |
|---|---|---|
| 0 | n≥2 | n−1 |
| 1 | n≥2 | n−1+least t with 2^t−t≥n |
| 2 | n≥4 | ceil(3n/2)+3−(n mod 2) |
| 3 | n≥4 | 2n+4 |

For n=2 or 3 use n(b+1)−1, as in ONE-27. At two errors, cubic.py and cubic.txt close the small cases by turning support recovery into binary comparisons even when the original inputs are transformations. The original labels 0 and 1 in cubic_attempt.py did not form the binary subgroup of D4. Using 0 and 2 corrected that test, but the ten-site circulant still had five disjoint error pairs leaving five possible supports, too many for a two-question repair. A Petersen graph resolves this specific obstruction (cubic_scan.txt versus cubic.txt). See two.md. At three errors, fourdegree.py and fourdegree.txt give a binary support search in at most three questions followed by one crossing ratio to find the group multiplier. See threefault.md.

### ONE-45 and ONE-46 · Asking SAMcalc only about the residual uncertainty

At 29 sites and eight possible values per site there are 8^28 arrangements up to common left multiplication. For b=2, a 42-edge initial graph plus four final questions is optimal. Instead of forming that entire source table, normalize the true assignment to identity and then normalize the received tree answers to identity. The 42,484 possible error patterns group into 33,307 distinct remaining tables with **at most 22 candidates**. Tables with the same partition questions and disagreement counts reuse one policy cost. This composition uses ObservationPlan.adaptive and verify. It encodes previously spent errors with expensive history-only columns that the verified policy never purchases.

See recovery.md for the maps in both directions. In gauges.txt the binary and D4 checks agree at 26 and 29 sites. Two further binary cases with b=3 give 80 and 82 readings at 38 and 39 sites. small.txt covers 23 additional sizes at b=2 for both alphabets. localcuts.txt shows where the 29-site rule needs its own handling of three-site cuts. These are checks of the decision depth, not timing estimates.

### ONE-47 and ONE-49 · How large is sufficiently large?

The simpler initial cut argument is in large.md. The sharper thresholds follow from linear.md and dense.md. With D≥4 the formula holds for even n≥2D, and for odd n with odd D at n≥3D. For even D≥6 and n of either parity it already holds for n≥D+1. ONE-48 handles D=4 for all n≥4. The 24 threshold networks in threshold.txt and 60 regular examples in dense.txt check the small-cut classifications by direct enumeration. In particular, at n=D+1 with even D≥6 one can read each pair exactly once and resolve all remaining uncertainty with D more questions.

## Where the next question starts

The single-fault calculation forgets the group, as does the high-budget slope. The exact complete-network laws agree across all nontrivial finite groups in the stated ranges. The corresponding finite-depth question on arbitrary restricted graphs with two or more errors is open here. One useful test would compare small noncommuting groups on networks where short contradictory cycles overlap. The clean graph and one-jump representation no longer describe all remaining possibilities. A second open question is whether the tree-first equality in the one-error census is universal.

All the results above concern freely variable site assignments unless a specific restricted table or pinned representation is stated. A substitution changes one answer, and a repeated measurement can return a different answer. The calculations concern this run's discoveries. No claim of historical priority is made.
