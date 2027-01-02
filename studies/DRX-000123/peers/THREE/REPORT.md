# THREE · What a receiver loses, and what it costs to recover

At 1,024 sites a fixed set of SAM wheel-and-dial contacts needs **174 readings** to recover every history after two variance scans. Choosing the contacts after seeing those scans brings the exact worst-case cost down to **seven**. With the wheel alone the corresponding numbers are 341 and eight. The key is to read opposite directions together using the four-pair switch. THREE-037–039 give the preparation, SAMcalc evidence, lower bounds and constructions.

The scans retain the size of each Fourier mode and its reflection about an empty marker. The remaining choices are orientations. Rational arithmetic ties an entire order of frequencies to one sign, but the signs need not be independent. **Four signs with one balance equation leave exactly six histories** at length 324. A second marker splits them into two triples. THREE-021–024 give the short certificate, sharp three-eighths bound and the largest growth rates. The shortest six-way length remains between 216 and 324.

On a uniformly random ring almost always only reversal survives. THREE-032–036 give the sharp universal probability rate for additional ambiguity. The arithmetic feature controlling it is the least prime dividing q/gcd(q,2). When four divides q, the most economical hidden difference occupies opposite quarter-turn classes. This returns directly to the geometric sign in the core arithmetic paper. THREE-026–031 give exact counts, a prime-power asymptotic and certified finite bounds.

These are mathematical statements for the specified measurement protocol. The physical distinction to test is whether phase averaging and repeated preparation actually retain the same record. THREE-001 defines the measurement, and the physical source map follows THREE-010.

For implementation, THREE-049 recovers every candidate and finds a minimum plan from the scans alone at power-of-two lengths. THREE-050–055 explain when solving binary equations first gives a short list. THREE-046–048 price unreliable contacts. For example, allowing one wrong report changes the 1,024-site joint cost to 516 fixed, 21 chosen after scanning, or 15 with feedback during the reads.

An unmarked scan and a second scan with one known empty site filled can leave **eight distinct histories** at length 16. There are exactly two such eight-way readings. Each hides three independent choices of orientation at different scales. At any odd prime length only reversal survives. These counts concern the complete variance profiles, including the unmarked data.

## THREE-001 · Measurement and exact ambiguity

Let x be a binary ring of length q≥2. A nonempty set B of known empty sites includes 0 by choice of origin. Measure the unmarked ring and, separately for each b in B, the ring x+e_b. Each scan records the variance of the sum at indices floor((j+iq)/m), 0≤i<m, with j uniform on 0,…,q−1 and m=1,…,floor(q/2). The source repeats unchanged. This is a proposed receiver experiment. In a programmed ring one would record counts over every phase, fill one site temporarily and repeat. A site-resolved recording distinguishes histories that these variances merge.

Even the weight w is measured implicitly. The change at m=1 is (q−1−2w)/q². DRX-000122 ONE-004 (peers/ONE/REPORT.md, All-length inversion) gives equivalence of each profile to jump autocorrelation J. In brief the centered count is a sum of translated centered sawteeth weighted by adjacent differences. Squaring and integrating over starting phase gives 2π²V(m)=Σ_{n≥1} Jhat(nm)/n². Möbius inversion on dilations (absolutely convergent) recovers Jhat, using even periodic extension with V(0)=0. Thus cyclic C(d)=Σ x_i x_{i+d} follows from J(d)=2C(d)−C(d−1)−C(d+1) and C(0)=w, with marked weight w+1. Subtract C and the unit impulse autocorrelation from each marked C to get x_{b+d}+x_{b−d}.

Put g=gcd(q,{2b:b∈B}). Two histories agree precisely when their difference is odd about zero and g-periodic, and their unmarked autocorrelations coincide. Indeed reflections about b and 0 compose to translation by 2b, and conversely periodicity plus oddness gives every required reflection. At g≤2 this gives uniqueness.

## THREE-002 · One orientation per divisor

Write a=x−Rx where R reverses around 0. The even part x+Rx is fixed. Split a into rational Fourier components a_d of exact character order d dividing q. One explicit projection is Σ_{e|d} μ(d/e) P_e, where P_e averages within residue classes mod e. This follows by testing each character. For d>2 dividing g independently try a sign on a_d. Leave every other component unchanged. Recombine with x+Rx and divide by two, retaining precisely binary candidates zero on B. This enumerates the entire fiber.

Indeed unmarked autocorrelation fixes squared Fourier magnitudes. The even transform is real and the odd one purely imaginary, so only a sign remains at each frequency. For a primitive d-th root ζ the equality a'(ζ)=±a(ζ) propagates with the same sign to every primitive d-th root by irreducibility of the cyclotomic polynomial over the rationals. Periodicity of the difference permits changes only at d dividing g. Orders 1 and 2 have no odd part. Conversely every allowed flip keeps magnitudes and the reflection sums. Thus the upper bound is 2^k with k the number of divisors of g exceeding 2. A nonzero component contributes at most one bit even if many Fourier bins carry it.

## THREE-003 · Sharp prime powers and the two exceptional readings

For g=p^h odd prime power, at each j=1,…,h use the difference of indicators of ±p^(j−1) modulo p^j. For g=2^h use ±2^(j−2) modulo 2^j for j=2,…,h. Each difference has zero average modulo p^(j−1) and period p^j, hence pure order p^j. Supports are disjoint by valuation. Choose either positive or negative class to fill at every scale, repeating modulo g. Every marker is outside these supports since 2b=0 mod g. This attains 2^k.

For q=g=2^h, h≥2, B={0}, exactly two fibers reach the bound. To attain it every component is active and all flips legal. Each a_d is integer valued by subtracting two binary histories differing by its flip. Supports cannot overlap since independent signs could yield |a|≥2. Order 4 must occupy all odd sites by oddness and period four. Inductively lower orders have used every site except multiples of 2^(j−2). Among these only the pair ±2^(j−2) modulo 2^j can carry the next odd component. Thus every such pair is occupied with opposite bits, leaving only the midpoint free. Its two values give different weights.

## THREE-004 · Two distinct odd primes

For g=pr with distinct odd primes the maximum is four, despite three possible signs. On the p by r residue grid a pure p component is constant on rows and a pure r component constant on columns. If all signs worked their nonempty supports would intersect, impossible by the integer and disjointness argument above. In fact five or more binary candidates in the three-dimensional sign cube would include a pair along each axis (four parallel edges), making every component integral. 

If at least five candidates survive, all three components are integral by the edge argument. Then a_p=P_p a and a_r=P_r a are averages of entries in [−1,1]. Any nonzero row average is ±1, forcing the entire row to that sign. Oddness forces an opposite row. Hence no column average can be ±1, a contradiction. To attain four, fill one of rows ±1, then within row zero fill one of the two cells with column ±1, repeating modulo g. The row difference has order p, the within-row difference has orders r and pr. Their two independent reversals preserve magnitudes and all contrasts. All markers reduce to zero.

## THREE-005 · A decoder by integer tests

Given any one witness, try subsets S of orders d>2 dividing g. The candidate y=x−Σ_{d∈S} a_d is valid exactly when this sum is integral entrywise. Indeed the sum vanishes on B by oddness and periodicity. Its subtraction preserves weight and squared norm by the Fourier argument. For integer y the equality Σ y_i(y_i−1)=0 forces every entry to be binary. The scaled projectors q a_d therefore give an exact subset sum test modulo q. Ignore zero components to avoid duplicates.

## THREE-006 · Count an entire prime-power fiber without enumerating signs

For g=p^h build a tree of residue classes from modulus 1 through p^h. If q>g append the individual sites as one final depth. At each node take the mean of a=x−Rx on its sites. The root mean is zero. Each depth j through h has increments (child mean minus parent mean) exactly a_(p^j). The appended depth has increment a−P_g a and is frozen.

Give each depth with any nonzero increment a vertex. Carry down each branch the depth of the last nonzero increment. At a nonzero increment whose parent mean is nonzero, join this depth to that carried into it. A frozen vertex must keep its original sign. With c connected components free of the frozen vertex, the exact fiber size is **2^c**. To generate it, reverse any chosen components.

For necessity, split a into flipped and unchanged parts u,v. At every leaf a=u+v and the new odd record v−u have equal absolute value since the binary pair sum is fixed. Thus uv=0. At each depth only one part can change, so the other has constant mean across siblings. If that common mean is nonzero all sibling means of the changing part vanish. If zero its own parent mean vanishes. Induction gives disjoint means at every node. A nonzero parent mean therefore forces every nonzero increment from that node into its own part, including an increment that cancels the mean. This is precisely the graph rule. Conversely the links ensure each successive nonzero mean belongs to one part, with both parts zero whenever the mean vanishes. At leaves reversing u preserves absolute values, hence binary entries on recombination. Distinct choices give distinct records by orthogonality of active increments. The tree needs only sums and comparisons, with at most q nodes per level and no search over signs.

## THREE-007 · Independent choices beyond trees

Suppose every prime with p³ dividing q has p² not dividing g. This includes cube-free q and also arbitrary q with square-free g. Valid flip sets on active eligible orders are closed under intersection and symmetric difference. Consequently the fiber again has size a power of two.

Fix a prime p dividing q. Use rationals with denominator prime to p. For each t dividing the p-free part m of q, project to orders t,pt,…,p^v t where q=p^v m. This projection preserves these rationals because it equals Σ_{e|t} μ(t/e) P_(p^v e), and each averaging denominator m/e is prime to p. Apply it to two integral flip sums. In chains of length at most three, the total is p-integral by projection of a. The intersection of the chosen orders therefore has p-integral sum. Indeed of the four Venn regions at least one is empty, so the intersection is empty, one of the two sets, or their sum minus the total in indicator arithmetic. In longer chains at most two orders are eligible, so the sets are nested or disjoint. Sum over t and repeat for all primes dividing q. Projector denominators divide q, hence the intersection sum is integral. Symmetric difference follows by subtracting twice the intersection. THREE-005 now identifies the valid subsets with a vector space over two elements.

## THREE-008 · Exact scans and independent reconstruction

All local paths are relative to DRX-000123 peers/THREE. Run with PYTHONPATH=$PROJECT/samcalc41/SAMcalc and python3 -B. The 254-operation Duck menu is in menu.txt. SAMcalc 4.1.0 sampling_error supplies every profile and jump_correlations reads back the first largest example per geometry. There is no installed cyclotomic flip or residue-tree fiber enumerator. verify.py and tree.py independently check these claims with integer operations. No controller tasks or declared controls were submitted. scan.py → scan.log gives every histogram, a largest witness family and native returns. check.py → check.log adds equality of reconstructed sets for every group. treecheck.py → treecheck.log adds the tree count for every prime-power geometry. The scripts group by weight and profiles, equivalent to profiles alone by THREE-001.

For a single empty marker the first fourfold fiber occurs at q=8. Its histories include 00010011 and 00110001, which are neither equal nor reversals. At q=9 there is exactly one fourfold fiber. At q=15 the histogram (size: number) is 1:128, 2:7984, 4:72. At q=16 it is 1:256, 2:15048, 4:600, 8:2. For q=10 with markers 0,1 every one of 256 histories is unique. For q=15 with markers 0,5 there are 8024 singletons and 84 pairs. Full checks cover q=3 through 16 with one marker and (q,b)=(9,3),(12,3),(15,5),(12,2),(10,1) with markers 0,b.

## THREE-009 · Exactly one site per independent orientation

Under THREE-006 or THREE-007, given the complete noiseless profiles, a receiver can recover the whole history with exactly log₂(fiber size) additional single-site binary reads in the worst case for that profile. The receiver may choose sites adaptively and must succeed for every compatible history. Only extra reads are charged. One finite preprocessing route is to enumerate all records matching the profiles, obtain a witness, and partition the eligible active orders into minimal nonempty valid flip sets. This can be expensive and is excluded from the read count. For THREE-006 the graph gives these sets directly once a witness is known. For THREE-007, intersection and difference closure imply minimal sets are disjoint and every valid set is their union. Each minimal set changes a nonempty set of sites. Two such changes cannot share a site because either could be made alone and both together, impossible for two nonzero additive changes at a binary site. Read any single changed site per minimal set to identify all decisions in parallel. Conversely a binary decision tree of depth c has at most 2^c leaves. Thus even an adaptive strategy cannot lower worst-case cost. For the two largest q=16 fibers one may read sites 1,2,4.

DRX-000123 FOUR-001 (../FOUR/REPORT.md, Simultaneous references) packs centered reflection sums and unmarked C(d)−C(0) into a single marked scan. In each centered reflection the sign of any nonzero entry identifies the center bit, and all entries vanish only for a constant record. Thus the same fiber results apply to that scan on nonconstant binary words even when marker bits are initially unknown. The converse follows by expanding marked autocorrelation. The constants form a separate pair requiring one site. This removes the repeatability requirement across marker preparations in exchange for fractional offsets and exact resolution.

## THREE-010 · A 16-way receiver collision

At q=24, B={0}, the largest fiber has exactly 16 records. The length falls outside both sufficient hypotheses of THREE-006 and THREE-007. Enumerate the 3^11 possible odd records by assigning −1,0,1 at indices 1…11 and reflecting. Every assignment is attainable by choosing one or neither of each opposite pair, with zero at both fixed sites. Fiber size depends only on this record by THREE-005. For each, compute the six scaled projections by divisor subtraction and test every subset of the active ones for integrality. The check also tests every pair of valid subsets for valid intersection. The maximum is 16 and there is no intersection failure.

Build g++ -O3 cross.cpp -o cross and run ./cross 24 0 (cross.log). records.cpp adds record witnesses, with the same command replacing cross by records (records.log). The zero argument selects exhaustive enumeration. sample24.py reads the maximum witness and uses verify.py and SAMcalc 4.1.0 to check all sixteen against both exact profiles (sample24.log, lines 2–17 records and line 18 profiles). For example the first word is 010100110000011110011010. The intersection search at 24 thus extends the one-site-per-choice conclusion to this geometry. THREE-012 below resolves the general intersection question negatively.

## Physical meaning and source map

SAM_Beneath_the_Floor_Above_the_Ice_20261213_rev6.pdf p.1 asks what survives return to the same state. SAM_Volume_I_Second_Draft_Complete.pdf p.12, “A matched road that doesn’t give a matched echo,” distinguishes a full round trip from a subpath observation. Here even the complete pair of fluctuation profiles can hide several orientations, and local observations separate them. The exact object is a repeatable circular binary history with uniform phase averaging. A test could play back the sixteen listed histories, measure both count variances at each size, then read a site per choice and compare the recovered word to the programmed one. A phase-resolved m=1 trace would already distinguish all sixteen. Unequal weighting of phases or a change of history between scans would change the model. No physical measurements were taken.

In Run_123/prep/core, SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf p.2 compares opposite faces on a four-ring. The reflection differences used here compare indices i and −i. Fifteen.pdf p.1 asks what an interaction remembers, and Space_Accumulation_Dark_Energy_PDU_20261215_rev5.pdf p.1 treats finite receiving capacity in a fitted comparison. Those are conceptual points of contact. No cosmological inference or identification of a ring with a physical clock enters these results.

## THREE-011 → THREE-012 · Independent spectral blocks can fail while three site readings still suffice

The extension of THREE-007 to arbitrary lengths fails. In the four-region argument a longer chain can put one order in each region. The following example realizes that obstruction.

Take q=120, B={0} and use the length-24 ternary vector

    z = (−1,−1,1,1,0,−1,−1,0,1,−1,0,−1,1,0,−1,1,−1,−1,−1,−1,1,1,−1,1).

Set a_i=z_(i mod 24) for i=1 mod 5, −z_(−i mod 24) for i=−1 mod 5, zero otherwise. Then a is odd and x=[a>0] has x−Rx=a. Of the 8192 subsets of the thirteen active orders listed in lift.log line 2, exactly eight have integral sum in THREE-005. In particular {6,24,30,120} and {4,12,20,24,60,120} are valid but {24,120} is absent. Valid sets in this example remain closed under symmetric difference. The eight histories do admit three fixed site queries, at zero-based positions 4,11,19. Their eight triples are distinct, meeting the binary decision lower bound. Thus the short-chain condition matters for the spectral partition, even when the minimum-probe conclusion continues to hold.

The native menu lacks a mixed-integer search over spectral sign intersections. hunt.py 24 3 (hunt24.log) used SciPy 1.17.0 milp solely to propose z. Integer lifting and exhaustive projector checks in lift.py use NumPy 1.26.4. SAMcalc 4.1.0 sampling_error returned the identical pair of profiles for all eight (lift.log lines 3–10 and 11). Run these scripts using $PROJECT/ironclad/.venv/bin/python -B with the PYTHONPATH above. read120.py → read120.log verifies the two closure tests and fixed reads. The restricted odd search at length 24 and the auxiliary unrestricted z search ask different questions. The extra factor five embeds the latter into an odd record.

## Independent copies

**Exactly six** length-540 binary histories give the same complete pair of variance scans, even when the receiver adds a known reference. They fit in three binary answers. Put k independent copies on distinct scales of a single ring and the number of histories becomes **6^k**. Reading actual sites costs **exactly 3k** in the worst case even with adaptive choice, while unrestricted yes/no questions need only ⌈k log₂ 6⌉. At k=3 that is nine site reads versus eight unrestricted answers. What the receiver can ask matters as well as how many possibilities remain.

## THREE-013 · Six, with an exact reproducible certificate

Use the measurement of THREE-001 with B={0}. The following formula generates one witness. For an integer i let r,s,t be the low three ternary digits (least significant first), l=i mod 4, and h=(r+s−1) mod 3. Define z(i) by

- l=0 and r=s gives −[t>0]. For l=0 and r≠s use [t=2].
- l≠0 and r=s gives 2[l−1=h]−1. For l≠0 and r≠s use [l−1≠h].

Set a(i)=z(i) at i=1 mod 5, −z(−i) at i=−1 mod 5 and zero elsewhere. Take x=[a>0]. Then x−Rx=a. By THREE-002 and THREE-005 it suffices to test the 19 nonzero order projections for integral subset sums. certificate.py builds them directly from this formula. Rows at sites 4,6,9,3,1,20 successively reduce the 524288 masks to 8896,224,34,18,12,6. certificate.log lines 1–7 give the ordered divisors and every row scaled by 540. Test row dot mask ≡0 mod 540. The six survivors recombine to precisely the six words in six.log lines 2–7. six.py independently matches opposite residues of two half-lists across all sites, then checks autocorrelations and reflection sums. sixscan.py evaluates the actual unmarked and marked profiles using SAMcalc 4.1.0 sampling_error at all 270 sizes for all six. sixscan.log lines 1–10 give version, separating columns, the six checks and both complete profiles. Positions 486,379,501 separate the six. Since six is not a power of two, even symmetric-difference closure fails.

Discovery path: dp.py 3 4 3 (dp34.log) groups three sibling rows at a time by equal residuals for two proposed integral projections. Its final witness supplies six.py. The explicit formula and certificate above remove any dependence on the search. Use the virtual environment and PYTHONPATH in THREE-012 for NumPy scripts. The first certificate implementation sliced the wrong matrix axis and was killed while testing all sites at once. Limiting the initial candidate rows to 20, then using all rows on the small remainder, resolved the memory issue.

## THREE-014 · An unbounded gap between site reads and arbitrary questions

Take q=540·7^k for k≥1. In Chinese remainder coordinates i mod 540 and u mod 7^k define e_j(u) modulo 7^j as +1 on ±7^(j−1), −1 on ±2·7^(j−1), zero elsewhere, for j=1,…,k. These even waves have disjoint supports by valuation and pure order 7^j by zero mean on each parent residue. Use odd record A(i,u)=a(i)Σ_j e_j(u) and binary x=[A>0]. The origin is empty.

Each nonzero order component a_d e_j has exact order d·7^j by coprimality. No two pairs (d,j) have the same order. Thus signs are independently available for testing on each scale. By disjoint supports the integrality test of THREE-005 holds exactly when the chosen projection sum is integral on each copy, since e_j takes unit values on its support. This gives the product of k six-element sets, with no additional orientations.

Charge one per binary site read after free preprocessing of the two exact profiles and candidate lists. The receiver must determine the history with zero error. Use the three sites above on each slice u=7^(j−1) for the upper bound. Each site depends on at most one factor. An adversary retains the larger compatible half of the queried factor, leaving the others unchanged. Two queries to a factor leave at least two choices, so every factor needs at least three along that branch. For arbitrary binary subset queries the counting bound is attainable by asking the digits of a candidate index. The difference grows without bound. This is a mathematical receiver model. No timing or physical efficiency inference is needed.


## THREE-015 · Search diagnostics

The first 3-adic search used two columns. hunt3.py 54 2 stopped after cases 0–67 (hunt54.log, SciPy status 1 for limits and 2 for infeasibility). dp.py, dpswap.py and dpalt.py with arguments 3 2 3 found no candidate for their specific assignments (dp.log, dpswap.log, dpalt.log). No exclusion for all layouts follows. A four-level dyadic trial dp4.py 2 3 4 (dp4.log) flagged a candidate, but repeated the same label at root and another depth. A fractional root need not give a fractional sum over that whole label, so the flag was discarded. Increasing the column count to four with three ternary levels produced THREE-013, independently certified. The smallest ring admitting exactly six histories remains open here.

## THREE-016 · Fixed instruments versus movable instruments

Suppose the same known q,B must serve *all* histories. The receiver gets the full two or more profiles of THREE-001 plus one binary value per supplementary site, and must recover the entire record in the worst case. Preprocessing is free. The timing of site choice changes the exact answer.

If sites are installed before profiles are known, precisely floor((g−1)/2) are needed. For each non-self-opposite residue pair ±r mod g, the two indicators of the individual classes are rotations with equal autocorrelation. Their difference is odd and g-periodic. Both avoid B. They can only be distinguished by reading inside that pair. Conversely any two compatible histories differ by an odd g-periodic vector, so one representative per pair suffices.

If sites can move after the profiles are known, at most #{d|g:d>2} are needed in a single batch. Find one compatible witness and take its nonzero eligible order components as columns. They are linearly independent by orthogonality, so some square minor of full column rank exists. Read those row sites. Every compatible difference from the witness lies in the column span by THREE-002, and those rows determine it uniquely. This argument also works when intersections and symmetric differences fail.

For prime-power g this second count is sharp even allowing later sites to depend on earlier answers, by THREE-003 and the binary leaf bound. Thus for g=2^h, h≥1, the installation count 2^(h−1)−1 drops to h−1. At q=16 with B={0}, seven permanent sites versus three movable sites suffice and are necessary in their respective models. Moving a sensor or computing a witness could dominate actual elapsed time. These are read counts only.

## THREE-017 · Where a six-way fiber is impossible

If 64 does not divide q and no odd prime cube divides q, every fiber has power-of-two size. More generally count, for each prime p|q and p-free t|q, the levels d=t p^j dividing q with d>2. It suffices that this count be ≤3 for odd p and ≤6 for p=2. In particular **108 is a lower bound on the first possible non-power-of-two length**, while THREE-013 supplies 540 as an upper bound.

Take two valid subsets of active orders. On each p-chain the four Venn sums H (both), U and V (only one), N (neither, including ineligible orders) have H+U, H+V and total p-integral by THREE-007's projection. Modulo p-integral vectors their classes are H,−H,−H,H. If a region is empty H is p-integral. For p=2 with at most six levels and all regions populated, at least two regions are singleton levels. Their components have equal classes up to sign. Add or subtract them to obtain a 2-integral vector. Sum that vector and its translate by half the higher period t·2^j. The higher component cancels while the lower doubles. Hence 2H is 2-integral. Summing over chains, twice the intersection sum is integral at all primes. Subtract it from the two flip sums together. The resulting symmetric difference is valid by THREE-005. This gives a vector space of sign masks even when intersection closure fails, as at q=120.

Below 108 the only multiples of 64 or odd prime cubes to examine are 64,27,54,81. Prime powers have power-of-two counts by THREE-006 (g divides q, with g=1 trivial). At 54 the chains starting at 1 and 2 each lose their first, identically even order, leaving only three levels. This establishes the lower bound.

## THREE-018 · Sharpening the lower bound to 189

The only additional lengths below 189 left by THREE-017 after excluding prime powers are 108,135,162. At each, a failure of XOR closure would require a four-level 3-chain, with each level in a different Venn region, and a non-3-integral first component. The following finite integer checks exclude all three. They work even with extra markers because the mask test allows arbitrary subsets of orders.

For two valid projections u and v of the odd record a, every leaf (a,u,v) is zero or (e,be,ce) with e=±1 and b,c bits. This follows because changing x at a site with unequal opposite bits can only swap them. All three records are odd. Label every order by its membership bits in u,v. Complementing either set relative to all active orders replaces its projection by a minus that projection. Normalize the lowest level of the offending chain to label 11. Try all permutations of 00,01,10 on the other three levels.

Use rows modulo the power of three and columns modulo its coprime cofactor. Each subtree state is the vector of sums of (a,u,v) over rows in a residue class, retaining separate columns. A parent groups three equal-size children. For each column frequency type t with label (b,c) at that depth, the column projections of u−ba and v−ca must agree across all three children. Indeed subtracting the parent mean extracts exactly the increment of this depth. Equal sums instead of means suffice. The parent state is the sum. It is safe to keep only one realization of each state because all future tests use just those sums. An odd subtree at residue zero has one odd child and two children related by negating and reversing columns and row residues. Any unconstrained child can be mirrored. Other subtrees need no oddness internally.

At 108 and 135 the row count is 27. The only offending column orders are respectively 4 and 5. At 108 the column tests are sum, alternating sum and differences between opposite columns. At 135 they are sum and differences against column zero. The root is odd, so some opposite pair of columns has a difference in its a totals not divisible by 27. Choose columns 1 and −1 by multiplying indices by a unit, and choose sign freely. At 108 only that pair can contribute. The projected difference tree on these two columns has arbitrary leaves equal to sums of two allowed triples (negatives are allowed), odd leaves equal to doubled triples. At an odd parent the two mirrored children give the same difference. Enforcing the three prescribed labels and root 11 leaves only ±(18,18,18) with first entry not divisible by 27. Back-propagate the positive target to restrict the full tree. projected.py → projected.log implements this filter. audit.py → audit.log independently enumerates ordered child triples and checks all six filters. full108.py → full108.log and prime.py 5 → prime5.log apply the remaining column tests, trying every label on the other types. No target survives. Dropping the sum test on three selected columns permits a spurious candidate (restrict.py 3 → restrict.log), so the weaker filter alone gives no exclusion.

At 162 use 81 rows and two columns. Both possible chains omit level zero by oddness. Restrict to rows 1 mod 3, where the lowest nonzero level is their mean since the global column sums vanish. The other nonzero residue is its odd mirror. A nonintegral first component requires the sum or difference of these two column totals on the 27 rows to be nonzero modulo 27. test162.py → test162.log runs dp.py and dpswap.py with every ordering and either type as offending chain, using unconstrained subtrees and testing the root labels. None survives. All these searches use python3 -B and integer sums. Thus any non-power-of-two fiber needs length at least 189. The current upper example is 540.

## THREE-019 · Restoring the columns excludes 189

At length 27·7 only the order-7 chain can offend. As at 135 choose opposite columns ±1 with root difference 18. Tracking just these columns and the sum of the other five admits apparent solutions (aggregate.py 7, aggregate7.log). In this relaxation the remaining leaf total belongs to the fivefold sum of the allowed triples. Equality of the order-7 residual across siblings means the residual differences between each named column and the average of the five must agree across siblings. Keep the total test as well.

exactprime.py 7 → exact7.log retains all legal child decompositions in this relaxation, then expands each remaining aggregate leaf into every ordered five-column realization. At each parent it requires each separate residual relative to column 1 to agree across children, imposing oddness again on the central branch. Permuting the three children of an unrestricted node preserves parent sums and the equality tests, so only unordered aggregate triples are needed. Mirrored children are generated by reversed negation. All 24 surviving label assignments fail this expansion over the six normalized orderings. The exploratory agpaths.py → agpaths7.log only lists the first top choice per lower path. The complete count comes from exactprime.py. Combined with THREE-017/018 this raises the lower bound to **192**.

## THREE-020 · The dyadic exclusion at 192

Only the chain 3·2^j, j=0,…,6 can violate XOR. For four occupied regions with fewer than two singletons the sizes must be 1,2,2,2. Complement either projection over active orders to give the singleton label 11. Exchanging the two projections allows just 315 label words. The doubled singleton component must be non-2-integral. At a given row modulo 64 the order-3 column projection subtracts the mean of three columns. Its doubled values are 2-integral exactly when both doubled differences to column zero are, since 3 is odd.

all192.cpp uses the recursion in THREE-018 with two children, three columns and these two differences plus the total as column tests. Compile with g++ -O3 and run ./all192 < allpaths192 > all192.log 2> all192progress.log after python3 -B paths.py > allpaths192. The empty candidate log and terminal nodes 527964 record exhaustion. Each state stores nine sums and a flag. At the singleton label combining children of size 2^l, twice the projected increment on a column difference equals the child difference of those sums divided by 2^l. Flag any failed divisibility, retaining flags through joins. At the root use total size 64 if the singleton is the root. Column totals have zero increments at orders 1,2 by oddness.

For clarity, the two self-opposite residues at each even modulus are zero and half. The zero node combines the two self-opposite children, the half node combines any child and its reversed negative. Thus unrestricted nodes are required only up to size 16. No flagged root satisfies the labels. The earlier binary.py and dyadic.py relaxations ignore total constraints. odd192.py retains mirror constraints on differences, also insufficient. The preliminary d192.cpp test with paths192 checked the fixed-row condition on a narrower set of 144 paths (d192.log, d192progress.log). The all-path test supersedes it. Combined with THREE-017–019, **216** is now a lower bound.

## THREE-021 · Six choices from one balance equation

A shorter witness has q=324 and B={0}. Use z of THREE-013 and set a(1+3k)=z(k), a(−1−3k)=−z(k), a(3k)=0. As before x=[a>0]. The entire ambiguity is described by four bits

    X + Z = Y + W.

Flip the signs together in the four respective order groups X={3,4,6,12}, Y={18,36}, Z={27,81,162,324}, W={54,108}. There is one assignment with both sides zero, four with both sides one and one with both sides two.

Here is a short finite certificate. In increasing order of the twelve active divisors, dot the mask with each of these three rows and require zero modulo 36. These are 36 times the projections at sites 1,2,4.

    9 −4 −3 −2 −6 −24  6 −6  6   6  6 12
   −9  0 −3  0 −6  24 18 −6  3  18 −3  0
    9  0  3  0 −12 12  0  6 −3 −18  3  0

The 4096 masks reduce to 144,12,6. compact.py → compact.log independently generates these rows (there scaled by 324) and lists the survivors. small.py → small.log checks all positions by matching half-list residues, and checks each autocorrelation and reflection. smallscan.py → smallscan.log checks the actual SAMcalc profiles at all 162 sizes. Sites 313,314,290 distinguish all six with the minimum three reads. The same product construction in THREE-014 works with 324 in place of 540. The interval for the shortest non-power-of-two example is now **[216,324]**.

## THREE-022 · A sharp three-eighths law

The six-way example is extremal. Within one fiber use a witness and take the active eligible orders of THREE-005. Discard any orders never flipped. Group remaining orders if their flip bits agree in every surviving mask. Equivalently one can use any partition on which every valid mask is constant within each block. Let b be the block count. For a single-marker scan (or g=q) the following holds.

**If valid flips are not closed under symmetric difference, at most (3/8)·2^b masks survive. Equality holds precisely for one four-block balance equation and b−4 freely switchable blocks.** The length-324 fiber has four distinct block columns and six masks. In particular every fiber of non-power-of-two size with g=q obeys this bound.

Work in the additive group of rational site vectors modulo integer vectors. Give each block the residue of the sum of its order projections. A binary subset survives exactly when its residues sum to zero. All block residues together sum to zero since the whole odd record is integral. For two surviving subsets with invalid symmetric difference, let H be the intersection residue. The other three regions have residues −H,−H,H and 2H≠0. Thus each region contains at least one block whose residue is not killed by doubling.

Fix the choices of all but these four distinguished blocks. For two residues u,v of order greater than two, the four subset sums 0,u,v,u+v are distinct except possibly for a single coincidence when u=±v. Their multiplicity vector has squared norm at most 6. Pair the four blocks. The number of ways to hit any required sum is a dot product of one multiplicity vector and the reflected translate of the other, hence at most 6 by Cauchy–Schwarz. This gives 6/16.

For equality both multiplicity vectors must have pattern 1,2,1 and agree after reflected translation. The double points must coincide, and the two offsets from them are the same up to sign. Thus all four residues equal ±u for one u of order greater than two. There is a unique target sum attaining six since the double points determine the translation. Every assignment to the other blocks must give that target, so every other residue is zero. Complementing the negative bits converts the constraint to requiring that the four-bit weight equal the number of negative coefficients modulo the order of u. Only weight two can yield six solutions, including for orders 3 and 4. Thus exactly two coefficients are negative. Conversely the balance equation has six solutions and fails XOR closure. The minimum worst-case binary site cost at equality is b−1. The balance equation confines the affine span to dimension at most b−1, giving a full-rank row selection as in THREE-016, and ⌈log₂(6·2^(b−4))⌉=b−1.

The condition g=q ensures the total eligible residue vanishes. More generally the argument works whenever the total eligible residue vanishes. When some orders are inaccessible, one can instead append a formal final block carrying the missing residue and use the next argument.

## THREE-023 · An exact triple and the unrestricted three-eighths law

For arbitrary g retain only orders flipped by at least one candidate, grouped as above. If their total residue is nonzero, adjoin one formal block of opposite residue. The augmented zero-sum masks are the originals with a trailing zero and their complements with a trailing one. The density is unchanged. Failure of symmetric-difference closure persists, so THREE-022 applies to this augmented problem. At equality the formal block must be in the balance equation. Setting its bit to zero gives X=Y+W, with three choices, and b−3 free bits. The minimum worst-case site cost is again b−1 by the affine dimension and counting argument.

For the length-324 witness add a second marker at 54, an empty site for all six words. Now g=gcd(324,108)=108. Exactly one block, Z, contains orders not dividing g, so Z cannot flip. The surviving bits satisfy X=Y+W. The profiles divide into **two triples**, each separated by reading sites 5 and 8. triple.py → triple.log uses SAMcalc 4.1.0 on the added marker and lists the two groups (zero-based indices into small.log's six histories) and both returned profiles. This also shows why the three-eighths law applies to odd-sized fibers.

Use the 324-based product in THREE-014 with the extra marker at 54·7^k. This site is empty since the second coordinate is zero. The eligible divisor now is 108·7^k, cutting each independent copy to a triple. There are exactly 3^k histories, with site cost 2k versus ⌈k log₂ 3⌉ arbitrary binary questions. On each scale read 5 and 8 in the first coordinate at second coordinate 7^(j−1). The same largest-branch adversary works.

## THREE-024 · Sharp maximal growth of what a receiver must ask

Let M(Q) be the largest number of compatible histories in a single-marker fiber of length at most Q. Let R(Q) be the maximum over such fibers of the minimum worst-case additional site reads after the profiles arrive, and G(Q) the corresponding maximum excess over the binary counting bound for the same fiber. Preprocessing and unrestricted choice of adaptive sites are as in THREE-009. With natural logarithms, each of

    log log M(Q),   log R(Q),   log G(Q)

equals (log 2 + o(1))·log Q / log log Q as Q tends to infinity. In particular some records leave more compatible histories than any fixed power of the ring length, although the required number of movable sensors grows more slowly than any fixed positive power.

**Construction.** For r≥1 take r distinct small primes p_i≥5 and a different prime P>4K where K=2^r. Use the ring of length q=324 P ∏p_i. For each subset S of the r primes choose a distinct j in 1,…,K. On the P coordinate give it value +1 at ±(2j−1), −1 at ±2j, zero elsewhere. Multiply this by the even wave +1 at ±1, −1 at ±2, zero elsewhere on each p_i in S. Call the product e_S. It is even with pure order P∏_{i∈S}p_i since every used prime-coordinate wave has zero mean, and different S have disjoint support on P. Replace the scale waves in THREE-014 by these products and use the length-324 odd record. The same exact-order and disjoint-support argument gives **6^K** compatible histories, minimum site cost **3K**, and excess **3K−⌈K log₂ 6⌉**. For r=1, p₁=5 and P=11, packcheck.py → packcheck.log checks wave orders 11 and 55, both lists of twelve active product orders, and 36 distinct six-bit readings at sites 637,1286,2234,1609,6146,4826 on the 17820-ring.

**Length budget.** To make prime availability explicit, the central binomial coefficient is at least 4^n/(2n+1) by the binomial sum. Its valuation at any prime p is a sum of floor differences each zero or one over powers through 2n. Thus each prime contributes a factor at most 2n and π(2n)≥log(4^n/(2n+1))/log(2n). Hence r primes can be taken below C r log(r+2) and P between 4K and C K log(K+2) for a sufficiently large absolute C. So log q≤r log r+O(r log log(r+2)). For any fixed small ε>0 take r=floor((1−ε) log Q/log log Q). This gives q≤Q eventually and the lower bounds after letting ε decrease to zero.

**Matching upper bound.** By THREE-002 and THREE-016, log₂ fiber size and site cost are bounded by the divisor count τ(q). Put L=log Q. For primes ≤L/(log L)^3, each exponent is at most L/log 2, and counting even all integers up to that cutoff gives contribution o(L/log L) to log τ(q). For larger primes the sum of exponents is ≤L/(log L−3 log log L). Use log(e+1)≤e log 2 for exponent e. This yields the stated upper constants uniformly for q≤Q.

## THREE-025 · Shorter-length attempts

At q=216 with eight columns and 27 rows, odd216.cpp tests records supported on odd columns only. The four odd columns reflect by j↦3−j and have sum, alternating and opposite-difference channels. The last two are possible offending types 4 and 8. Compile g++ -O3 odd216.cpp -o odd216 and run ./odd216 8 (odd8.log, odd8progress.log). No candidate appeared. The type-4 branch and filtered.cpp variant exceeded allocation (odd4progress.log and filtered4progress.log). focus.cpp  compiled as focus with argument 4 restores the search using the necessary alternating-sum relation at the root before storing children, completing with no candidate (focus4.log and focus4progress.log). The analogous even-only case reduces to length 108. exactprime.py 8 (uniform8.log) explores a restricted label arrangement where all nonconstant column types have the same label at each level. These restrictions do not cover mixed layouts.

fold.py → fold.log and collapse.py → collapse.log attempt to put the nonzero z columns in mirrored pairs and subtract the reflected first column at the fixed site. Seven offsets avoid conflicting signs, but all fail at exact order 72. find216.cpp (g++ -O3 -lz3 with library last) uses Z3 4.8.12.0 as a candidate finder, absent from the native menu. Inputs 8 8 1, 8 4 1, 8 8 2 all returned unknown at the solver limit (find81.log, find41.log, find82.log). The general 216 case remains open.

## THREE-026 · Exactly how rare is ambiguity beyond reversal?

With q=p^h for a fixed prime p and h→∞, take x₀=0 and all other bits independent and fair. Measure as in THREE-001 with B={0}. Almost every history has exactly two candidates, itself and its reversal. **Conditional on more than two, almost every history has exactly four.** The mechanism is one exceptional pair of opposite residue classes, completely filled in one direction and empty in the other, together with matching sums elsewhere. The following asymptotic equivalent keeps the discrete scale dependence.

For each d=p^j with 2<d<q put n=q/d, f=2 for p=2 and 1 otherwise, L=1 for p=2 and (p−1)/2 otherwise, M=(d/p−f)/2. Define

    w_n(s)=4^(−n) binom(2n,n+s),       β_b(n)=Σ_s w_n(s)^b,
    H_d=2L·4^(−n) w_n(0)^(L−1) β_p(n)^M.

Then, writing F for the number of candidates,

    Pr(F>2) ∼ Σ_d H_d,
    −log Pr(F>2) ∼ min_d { n log 4 + (p−1)d/(4p) log n }.

In particular the negative logarithm has order √(q log q). The sum is an asymptotic formula, not a finite equality for Pr(F>2).

**Derivation.** The odd entries a_i=x_i−x_(−i), one per opposite pair, are independent with probabilities 1/4,1/2,1/4 on −1,0,1. At modulus d, sum a over each residue class. Opposite sums negate, self-opposite sums vanish, and one sum per remaining pair is independent with law w_n. Group the classes by their parent modulo d/p. There are M pairs of non-self-opposite parents. For one representative per pair its p child sums are independent. The self-opposite parents together contain L opposite child pairs outside fixed classes.

Define the event E_d that one of those L pairs has opposite sums ±n, the other L−1 pairs have zero sums, and within every ordinary parent all p child sums agree. This has probability H_d. The order-d projection P_d a−P_(d/p) a is then just the signed indicator difference of that pair and can flip alone. Unless a has period d this gives a second independent choice besides global reversal. The probability that a has any proper period dividing q is exponentially small in q. Indeed it then has period q/p, and on each ordinary opposite pair of classes modulo q/p, p independent entries must coincide. Their agreement probability is less than one. The singleton probability is exactly 2^(−floor((q−1)/2)).

**Why these events dominate.** If F>2, possibly after composing with full reversal, there is a nonempty flip avoiding order q. Let d be its highest active order and u its integral sum of projections. It is d-periodic and odd. Since u is the difference of two binary words with common opposite sums, wherever u is nonzero it equals a. Thus at least one pair of classes is saturated (sums ±n). Since the order-d projection of u equals that of a, within each parent the child sums of a are congruent modulo n. Write α(n) for the probability of this congruence on p independent child sums.

The bounds used below are elementary. For each fixed b≥2, β_b(n) is bounded above and below by positive constants times n^((1−b)/2). The central mass is of order 1/√n by the central binomial estimate, giving the upper bound. A fixed fraction of probability lies within O(√n) of zero by variance, giving the lower bound by convexity. Also 0<α(n)<1 for n≥2, and α(n)−β_p(n) is exponentially small in n. Unequal congruent sums require some |s|≥n/2. Exponential Markov applied to the 2n fair bits gives the bound (for instance use the centered generating function cosh(t/2)^(2n)≤exp(nt²/4)).

Set T=√(q log q). A power d within factor p of √(q/log q) gives H_d≥exp(−C_p T). It suffices to retain n between cT and CT for suitably small and large constants. For n>CT use the union bound 2d·4^(−n) for saturation. For n<cT use α(n)^M. Indeed −log α(n)≥c_p log n uniformly for n≥2, and q log(n)/n on [2,cT] has minimum at an endpoint, eventually cT. These estimates make the discarded sums negligible relative to ΣH_d. In the retained band d is of order T/log q and α(n)^M ∼ β_p(n)^M uniformly.

Two or more saturated pairs for a given d cost at most O(d² 4^(−2n) α(n)^(M−2)) by omitting the at most two affected ordinary parents. This is o(H_d) uniformly. With just one pair, u is its signed indicator difference. If the pair shares a parent, the projection identity forces E_d. Otherwise u has a nonzero order-d/p projection as well. Indeed its two nonzero parent means are opposite, and within a grandparent cannot be a common nonzero constant. Both highest orders must therefore be selected. Subtracting the grandparent mean, (P_d−P_(d/p²))a=(P_d−P_(d/p²))u. Outside the affected grandparents the p² child sums must all be equal. The probability is bounded by

    O(d 4^(−n) β_(p²)(n)^(d/(2p²)−O(1))).

This is o(H_d), since (p²−1)/(4p²)>(p−1)/(4p) in the coefficient of d log n. The retained scales eventually have at least two levels.

Finally two distinct E_d events require multiple saturated pairs at the finer modulus, since saturation repeats across all descendant classes. Such intersections are negligible even after summing over O(log q) scales by the exponential savings above. Off these errors there is exactly one nonzero flip avoiding order q, hence two choices there and their reversals. This gives both assertions. Taking logarithms of H_d in the retained band gives the displayed minimum to relative error o(1). The same scale cutoff applies to the minimum.

## THREE-027 · Independent finite counts

law.cpp (g++ -O3 law.cpp -o law, ./law > law.log) enumerates the ternary odd vectors with weight two per zero opposite pair and computes component counts via THREE-006. checklaw.py → checklaw.log compares the event sum to the exact binomial formula at q=8,9,16,25,27,32. All six event sums agree. For q even, the unused midpoint is fixed in these counts. The probabilities are unchanged if it is fair. At 32, of 1,073,741,824 preparations, 13,084,928 have F>2 and the sum of event counts is 4,424,128 (union 4,393,824). The asymptotic dominant mechanism still misses many short records. At q=16 doubling the histogram to restore the midpoint gives the SAMcalc histogram of THREE-008.

## THREE-028 · The rate oscillates with depth

Put α=(p−1)/(4p), A=√(2α log 4), T=√(q log q). For q=p^h the set of subsequential limits of −log Pr(F>2)/T is precisely

    [A, A(√p+1/√p)/2].

Indeed in the retained band of THREE-026 write n₀=T√(α/(2 log 4)). The leading cost divided by T is A cosh(log(n/n₀))+o(1), uniformly, since log n/log q tends to 1/2 there. Minimize by taking the nearest integer to log_p n₀. The fractional part of h/2 + (log_p h)/2 + constant approaches every phase along subsequences. Even restricting h to even integers, the increasing logarithmic part is unbounded with increments tending to zero. Thus the lattice of available observation scales leaves a measurable oscillation in the mathematical rate.

## THREE-029 · Finite dyadic bounds

For q=2^18=262144 the actual fair-record probability satisfies

    −1762.8923702203829055 ≤ log₂ Pr(F>2) ≤ −1762.8923702203829054.

These are finite combinatorial bounds, with SAMcalc 4.1.0 outward enclosures. finite.py → finite.log includes lengths 2^10 through 2^18 at even exponents and limiting constants for p=2,3,5,7,11. Run python3 -B with PYTHONPATH as in THREE-008. The menu has no saturation-event probability operation. Integer binomial and rational sums implement the formulas, then TernaryBall, native_log and sqrt at scale 225 enclose the readouts. Values are scaled by 2^q before taking the log, then q is subtracted in base two.

For each tested d with n≤4096 define w=w_n(0), β=w_(2n)(0), α=β+2w_(2n)(n)+2w_(2n)(2n). These are the exact equality and congruence probabilities of two sums, by taking their difference. Write m=d/4−1 and s=d·4^(−n). Bound the contribution above by the smallest of s, α^m and

    H_d + s² α^max(m−2,0) + [d≥8] s (β w²)^max(d/8−2,0).

The second term allows two saturated pairs and omits their parents. The last term allows one pair in distinct parents, omits its grandparent pair and uses β₄≤β w² on the remaining ordinary grandparents. This is the union argument of THREE-026 with dyadic counts. Use s alone for n>4096. Sum over d for the upper bound. The lower bound uses the largest evaluated H_d minus (3/8)^(q/4−1), the bound for periodicity at q/2. At 2^18 the best lower term uses d=512. At 2^10 the same method leaves a factor near 4.90 between upper and lower. finite.log prints log₂ upper first, then log₂ lower, then relative gap.

## THREE-030 · Counting the full distribution without enumerating records

For q=p^h, B={0}, let N_c count histories with 2^c candidates, fixing the unused midpoint to zero when q is even. The polynomial Σ N_c K^c can be computed with only one branching step per residue depth. This avoids listing the 4^floor((q−1)/2) histories.

Color the components of THREE-006 with K colors. A depth with nonzero increments must take one color everywhere, and linked depths must agree. To count inactive depths just once, also allow a forbidden label of weight 1−K, requiring all increments at that depth to vanish. An inactive depth then has total weight K+(1−K)=1. Enumerate patterns of ordinary colors by order of first use. A pattern using k distinct ordinary colors and f forbidden depths contributes a factor K(K−1)…(K−k+1)(1−K)^f. This counting argument works for all positive integer K, hence as a polynomial identity. In particular the number of patterns is the number of set partitions of the depths plus a sentinel for the forbidden class.

For a subtree of arbitrary leaves keep a scalar Z counting zero sums, and Laurent polynomials F and W_c with exponents equal to nonzero sums. F counts branches where the nonzero mean has no color requirement from below. W_c requires incoming color c. Initially Z=2, F=t+t^(−1), W_c=0, since opposite bits agree in two ways. Write D(P)=Σ_s ([t^s]P)^p t^(ps). For ordinary depth color c form

    R=(Z+F+W_c)^p.
    Z′=[t^0]R,   F′=D(F),   W′_c=R−Z′−D(F),   W′_b=D(W_b) for b≠c.

If any child mean differs from the parent, a nonzero parent must have color c. All nonzero child means must then be free or require c. The same child condition holds for zero parent with a changing child. If all means agree, the inherited requirement is unchanged, explaining D. A free subtree at nonzero sum has every leaf equal to that same nonzero value (induct on equal child means), so a sibling with that mean cannot carry a different requirement. This rules out missing mixed free/colored terms at equal sums. For forbidden depths take Z′=Z^p and apply D to every other polynomial.

At each depth there are L opposite child pairs of self-opposite parents as in THREE-026. Their free representatives are independent subtrees. Multiply by (Z+F(1)+W_c(1))^L before the update, or Z^L for a forbidden depth. The mirrored child is determined and fixed branches have zero sum. Iterate from j=h down through j=1 for odd p, stopping at j=2 for p=2. Summing over color patterns gives the claimed polynomial.

**Correction retained.** census_first.py omitted the subtraction of D(F), counting all-equal unconstrained children twice. The total-count assertion failed at h=3 (census_first.log). census.py restores that subtraction. primecensus.py uses the p-child form, with polynomial powers via integer digit packing wide enough for the sum of coefficients raised to p. These operations have no installed color-histogram route. python3 -B primecensus.py → primecensus.log matches the six independent enumeration histograms in law.log exactly, including every multiplicity. census.py 8 → census.log and census.py 11 → census11.log cover the binary runs. The second column in census logs is elapsed seconds, followed by N₀,N₁,… . In primecensus.log the first three fields are p,h,q.

## THREE-031 · How quickly the dominant mechanism emerges

ratios.py → ratios.log uses SAMcalc TernaryBall enclosures on the exact populations and the sum of THREE-026. The ratio ΣH_d/Pr(F>2) is about 0.338109 at 32, 0.876324 at 128, 0.998809 at 512 and 0.999998931 at 1024. At q=2187 it lies between 0.9999998937 and 0.9999998938. Convergence is not monotone. At q=25 the sum exceeds the true probability. The final pair of bounds on each line is the conditional fourfold share.

For THREE-024 the larger SAMcalc check also completed. packing.py → packing.log returns 36 distinct six-bit site strings and one common pair of partial profiles at m=1,…,5 for the 17820-ring. Equality at all other sizes follows from the order decomposition.

## THREE-032 · Sharp universal bound for rare ambiguity

With a single marker at zero and fair independent bits elsewhere, write F_q for the number of histories compatible with the complete two profiles at length q. Then

    liminf_{q→∞} −log Pr(F_q>2) / √(q log q) = √(log 4)/2.

Use +∞ when the probability is zero. Thus no sequence of composite lengths, however many divisors, has a smaller leading lower rate than the best dyadic subsequences. The rate constant is about 0.588705. The upper bound on ambiguity probability uses the same order decomposition as the receiver, combined with a concentration argument for exact linear equations. In particular one well-chosen marker plus the unmarked scan leaves just reversal with probability tending to one for **every** length sequence, since singleton probability is 2^(−floor((q−1)/2)).

### From a collision to a sparse signed record

Let a=x−Rx. If F_q>2, some nonempty set D of active order components can be flipped without flipping order q, by composing with global reversal as necessary. The resulting difference u=Σ_{d∈D} a_d is ternary and equals a wherever nonzero. Put v=a−u. The supports in sites are disjoint, and so are the Fourier supports. Let R=Σ_{d∈D} φ(d)/2, the real dimension of these odd components, and s the number of opposite site pairs where u is nonzero. Then

    4sR ≥ q.

Indeed the unnormalized Fourier transform has at most 2R entries in support, each bounded by √(2s)‖u‖₂ by Cauchy–Schwarz. Parseval gives q‖u‖₂². There are at most 2^τ(q) choices of D, with log count q^o(1) by the divisor estimate of THREE-024.

### Large dimensions are suppressed by a prime congruence

Suppose R>q^(3/5). Let d be the largest order in D and take any prime p dividing q/d. Then u vanishes at primitive pd-th roots, v at primitive d-th roots. For coefficient polynomials modulo p this forces Φ_d to divide both and hence a. Indeed Φ_pd reduces to Φ_d^p if p divides d and to Φ_d^(p−1) otherwise, from the cyclotomic product identity and Frobenius. Reduction of the integer multiples is legitimate because cyclotomic polynomials are monic. In the quotient by Φ_d the columns X^i−X^(−i) for 1≤i<φ(d)/2 are independent over the residue field. Multiply any relation by a suitable power of X to obtain a polynomial of degree less than φ(d) with disjoint highest terms. X is invertible and X^q=1 in that quotient. The corresponding opposite-site variables are independent and their largest atom modulo any p is at most 1/2. Conditioning on all remaining variables therefore costs probability at most 2^(1−φ(d)/2). Since 2R≤d τ(q) and φ(d)≥d/τ(d) by the elementary prime product, this is negligible even after summing over D.

### Small and intermediate dimensions pay two simultaneous costs

Fix D with R≤q^(3/5). There are at most 3^R possible u, because R linearly independent site rows determine a vector in its span. Fix u. Its s prescribed signs cost 4^(−s), and the remaining independent entries of v must have zero projection to the R modes. If s>q/(32 log q) the first cost alone suffices, even after counting u. Otherwise the following bound holds uniformly for the second probability:

    exp(−(1−o(1)) R/2 · log(q/R)).

Here are details of the concentration step. On the positive representatives of opposite pairs take rows (2/√q) sin(2πki/q), one frequency from each pair in the selected orders. These R rows are orthonormal. Each column has squared norm at most 4R/q. After deleting m columns the remaining rank is at least R−4Rm/q, since the remaining Gram matrix has eigenvalues at most one and trace at least this large. Delete the s prescribed sites. Greedily choose M=floor(q/(32R log q)) disjoint batches of r=ceil((1−1/log q)R) independent remaining columns each. Before each selection at most q/(16 log q) columns have been deleted, so the trace bound suffices.

The equation space has a rational basis by the divisor averaging projections in THREE-002. Change row basis, clear denominators and compress to r integer equations preserving independence on each chosen batch. Such a compression exists because the product of the batch determinants is a nonzero polynomial in the compression entries, hence nonzero somewhere on the integer grid. Condition on the other columns. The Fourier inversion integral on the r-torus for any required integer sum is bounded by the integral of the product over batches of

    ∏_{b in batch} cos²(π b·t),

where b denotes a compressed column. This is the absolute characteristic function of independent differences of fair bits. Apply Hölder with exponent M to each batch. Each nonsingular integer batch matrix preserves uniform torus measure under its transpose (integrate characters). Thus the bound is

    (∫₀¹ cos^(2M)(πt) dt)^r = (4^(−M) binom(2M,M))^r.

The central binomial estimate gives the asserted exponent uniformly because log M=log(q/R)−O(log log q).

### Matching the constant

Absorb the 3^R choices into the lower-order term. For each D the combined negative log cost is at least

    q log 4/(4R) + (1−o(1)) R log(q/R)/2.

For R>√q the second term alone dominates √(q log q) in the range under consideration. For R≤√q replace log(q/R) by (log q)/2 and use the arithmetic-geometric mean inequality. This gives (√(log 4)/2−o(1))√(q log q) uniformly, with the same leading constant after summing over D. THREE-028 for p=2 attains it along a subsequence.

## THREE-033 · Which arithmetic feature sets the sharp rate?

Let p be the least prime dividing q/gcd(q,2), for q>2. The universal lower rate in THREE-032 improves to

    −log Pr(F_q>2) ≥ (√((p−1) log 4/(2p)) − o(1)) √(q log q).

For fixed odd p this constant is sharp even on square-free odd lengths with least prime p and, separately, on doubles of those lengths. The role of p is geometric. Odd reflection leaves only the sine coordinates. Opposite positions attain maximal sine response at a quarter-turn when four divides the length, but shorter accessible angular spreads can reduce the integrated response across a full primitive order.

For the same u,D,s,R as THREE-032, each transform entry has modulus at most twice the absolute signed sum of s sines. By Cauchy its square is at most 4s times the sum of their squares. For a site i and frequencies of exact order d the average of sin²(2πki/d) over units k mod d is

    (1−μ(t)/φ(t))/2,    t=d/gcd(2i,d).

Indeed reduction of units onto the units modulo t is surjective with equal fibers by the Chinese remainder theorem. The sum of primitive t-th roots is μ(t) by ordinary divisor inversion. For t=1 the average is zero. Otherwise t divides q/gcd(q,2), so φ(t)≥p−1 and the average is at most p/(2(p−1)). Summing the squares over the 2R frequencies and using Parseval now gives

    s R ≥ q (p−1)/(2p).

Use this in place of q/4 in THREE-032. The changed coefficient is bounded uniformly, so the errors remain uniform. At p=2 the earlier constant is recovered.

## THREE-034 · Sharpness without repeated primes

For any divisor d of q divisible by odd p, consider projection P_d−P_(d/p). Take a signed indicator on the two child residues ±d/p mod d. As in THREE-026, saturate these two and require the other child sums of each parent to match (zero for the remaining children of self-opposite parents). Its exact probability is

    2·4^(−n) w_n(0)^(L−1) β_p(n)^M,
    n=q/d, f=gcd(2,d/p), L=(pf−gcd(2,d))/2, M=(d/p−f)/2.

Here one specified pair is used. The order set consists of the divisors of d not dividing d/p. The projection is the signed indicator difference, so its sign can flip. For n→∞ this gives more than two candidates except when a is d-periodic. The latter probability is exponentially small in q by agreement of all n independent entries within ordinary residue classes. Consequently it is enough to have n/(d log d)→(p−1)/(4p log 4), which balances the two leading terms n log 4 and (p−1)d log n/(4p). The same construction for p=2 uses 4|d and residues ±d/4.

In particular for odd p choose d=pℓ with ℓ an increasing prime larger than p. To get odd lengths choose n near the specified target and congruent to 1 modulo the product of primes through p. For even lengths choose n twice such an integer near half the target. In either case the chosen odd factor can be square-free and coprime to ℓ. Indeed in any fixed relative interval around a growing target X the progression has order X candidates. Exclude multiples of ℓ (proportion 1/ℓ+O(1/X)) and multiples of prime squares outside the progression modulus. The latter cost at most Σ_{j≥2}1/j²<1 in proportion, plus O(√X) candidates from rounding. Taking relative widths tending slowly to zero yields both requested sequences. This gives equality in the liminf of THREE-033. Likewise d=4ℓ with n odd square-free coprime to ℓ attains the dyadic constant among lengths with exactly two factors of two.

## THREE-035 · Equality and rigidity of the sine bound

For fixed p as in THREE-033, every nonzero odd ternary vector attaining sR=q(p−1)/(2p) is

    u(i) = [i≡r mod d] − [i≡−r mod d],

where d|q and 2r has additive order p modulo d. When q is even one may also multiply this expression by (−1)^i. For even d this only changes the overall sign. Conversely all these vectors attain equality. **There is a positive gap depending only on p** between equality and all other values of the ratio 2psR/(q(p−1)). The following argument gives existence of the gap.

Consider any sequence with ratio tending to one, including a repeated exact example. Let A be the positive sites, |A|=s, and K the full Fourier support, |K|=2R. Choose i uniformly in A and k uniformly in K. Near equality in the two inequalities of THREE-033 implies

1. The order of exp(4πiki/q) equals p with probability 1−o(1).
2. For independent i,j in A and common k, the two sines at i,j agree with probability 1−o(1).

For the first assertion equality in the primitive average requires t=p. Every other t gives a uniform loss for fixed p, since φ(t)≥p when t>1 has least prime ≥p and t≠p. For the second assertion the Cauchy deficit is the mean conditional variance of the sine, up to the common normalization. On the first event the sine takes values in a fixed finite set, so small mean square difference forces exact agreement except on a vanishing fraction.

For p=2 equality of these sines means equality of phases, as the possible phases are ±i in complex notation. Odd character orders also force equal phases, since the supplementary angle is unavailable. For q twice an odd number pass to a subsequence on which the frequency share of odd orders converges. If the share tends to zero, multiply u by (−1)^i. This shifts the spectrum by q/2, interchanges the two types, and preserves all hypotheses. We now have a positive limiting share of odd orders. For almost all pairs of sites some good odd order d₁ therefore gives i≡j mod d₁. A good even order d₂ cannot then give supplementary angles. In fact both orders have p-adic valuation 1+v_p(i) by the first assertion, while supplementary angles would imply p^(1+v_p(i)) divides i+j, contrary to i≡j modulo that power. Thus in all cases

    Pr_{i,j,k}(k(i−j)≡0 mod q) = 1−o(1).

Translation by i−j consequently changes u by squared norm o(s) on average by Parseval. Each Fourier coefficient has modulus at most 2s and |K|=O(q/s). Choose an anchor j and B⊆A with |B|=(1−o(1))s so that these squared norm differences are o(s) uniformly for i in B. Each shift in B−B then changes A in o(s) sites, by the triangle inequality and integrality. Two such shifts composed still leave almost all of B in B. Thus B−B is closed under addition and is a subgroup H. Moreover |H|=(1+o(1))s since Σ_h |A∩(A+h)|=s² and |H|≥|B|.

It follows that A differs in o(s) sites from a coset r+H. Its negative coset is disjoint since A and −A are. Subtract the difference of coset indicators from u. The residual has o(s) sites and at most 2R+q/|H|=O(q/s) frequencies. The elementary uncertainty bound in THREE-032 forces it to vanish identically for sufficiently large indices. For d=q/|H| the difference of cosets has d−gcd(2r,d) active frequencies. Its product ratio can tend to one only when the order of 2r is eventually p. This calculation also gives the converse. Any sequence of nonexamples with ratios tending to one would contradict the subsequence conclusion, establishing the gap.

Independent check: g++ -O3 extremal.cpp -o extremal and ./extremal > extremal.log. Every nonzero odd ternary vector at q=3,…,24 was checked by integer projections. The predicted and actual equality sets agree. Columns give q,p, vectors tested, predicted and actual counts, smallest larger ratio in decimal (1000 means none), and set equality. At q=15 the next ratio is 1.2.

## THREE-036 · A divisor test for the sharp rate and exact leading probability

Fix the effective prime p and let q tend to infinity. Write T=√(q log q), A=√((p−1) log 4/(2p)), and n₀=AT/(2 log 4). Then

    −log Pr(F_q>2)/T → A

if and only if q has divisors d with q/d ∼ n₀ and p|d (require 4|d for p=2). Along every such sequence **the conditional probability of exactly four candidates tends to one**. There is also a relative asymptotic formula. Sum over the indicated divisors with 0.9 n₀ ≤ n=q/d ≤ 1.1 n₀. Put f=gcd(2,d/p), L=(pf−gcd(2,d))/2 and M=(d/p−f)/2. Multiply the expression below by two when q is even and d odd, once otherwise.

    Pr(F_q>2) ∼ Σ_d 2L·4^(−n) w_n(0)^(L−1) β_p(n)^M.

The narrow band here selects a neighborhood of the optimizer in the derivation. It is not a measurement tolerance.

**Proof.** The simultaneous costs in THREE-032 and the strengthened uncertainty in THREE-033 imply that a contribution at rate A+o(1) must have sR∼q(p−1)/(2p) and s∼n₀, by equality in the two-term minimum. More explicitly on R≤√q the lower cost is (1−o(1))(s log 4+R log q/4), whose product constraint makes the two terms asymptotically equal at that rate. Larger R is negligible. The gap in THREE-035 therefore confines all but an exponentially smaller contribution to the indicated coset patterns with n in the band. The same reasoning on any subsequence separated from the optimizer establishes the necessary divisor condition. The converse follows from THREE-034.

For an ordinary pattern the active frequencies are exactly the d-periodic modes not periodic modulo d/p. The projection of a onto them must equal the proposed u. Thus both saturation and matching of the other child sums in THREE-034 are necessary and sufficient. There are L choices of the pair and two signs. Alternating modulation, when distinct, gives the same probability since it preserves the law of a and shifts whole character orders bijectively (all units mod even q are odd). Its periodicity divides 2d. In the band all these flips avoid order q. The probability that a itself has period dividing 2d (or d for the ordinary case) is exponentially small in q, by independent repetition. Thus, outside this error, any one event gives at least four candidates.

Distinct patterns at the same d either prescribe conflicting signs or have disjoint supports. In particular on odd d the alternating signs cannot agree with a constant sign on a whole class. For distinct d,e in the band, a single residue modulo e meets a given class modulo d in at most the fraction gcd(d,e)/d of that e-class. Since d/e lies between 9/11 and 11/9, distinct reduced numerator and denominator are each at least 5. Thus a second pattern prescribes at least 3/5 of its site pairs anew. Apply the concentration estimate of THREE-032 for the first frequency space after deleting *both* sets of prescribed sites. Their union is still O(T) sites, so the bound is unchanged to leading order, while the extra signs cost exp(−Ω(T)). Summing over the subexponentially many pairs is negligible. Consequently almost always on the rare event there is just one nonzero legal flip avoiding order q. With reversal this gives exactly four candidates and the displayed equivalent.

## THREE-037 · Reading the hidden orientation with the SAM switch

Use the actual four-pair switch of SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf p.2 and Fifteen.pdf p.1. The new preparation routes positions jt to the upper ring and −jt to the lower, j=0,…,3, encoding a bit x as sign 2x−1. Assume these indexed contacts can be made on the same history after the two profiles with B={0}. This is a proposed observation design. The measured switch outputs are the 54-wheel and work dial, distinct from the geometric quarter coordinate Q.

The switch trits are (0,a_t,a_(2t),a_(3t)), work −21a_t+9a_(2t)+27a_(3t). By THREE-001 the profiles already tell which trits vanish. Two possible words with that support differ by twice a vector of entries 0,±1. Equal wheels imply −7δ₁+3δ₂=0 modulo 9, so δ₁=0 by reduction modulo 3 and then δ₂=0. Conversely the third sign is invisible to the wheel. The work dial supplies that last sign once the first two are known. On the dyadic extremal indicator at stride t=d/4 the trits are (0,1,0,−1) versus (0,−1,0,1). The wheel reads 6 versus 48 while both work dials read zero. The upper geometric Q is −i versus +i, precisely the perpendicular sign lost from the dial. This makes the sine extremizer a directly readable instance of the core paper's quarter-turn geometry.

The work dial alone gives only parity of the number of flipped signs. On a dyadic ring even every centered stride together fails: take the indicator of odd sites in the first half and its reversal. An odd stride changes two nonzero trits, an even stride none. SAMcalc 4.1.0 face_scan via stride.py → stride.log checks all 27 trit triples, all 16 strides of this example at q=16 and the three extremal pairs at strides 1,2,4.

## THREE-038 · Minimum number of fixed switch contacts

For q=2^h≥4 let N=q/4. The same list of centered strides must work for every binary history. Both profiles are given. One contact returns the indicated switch output at one fixed stride. Charge contacts, allowing free processing. With both wheel and work dial the exact minimum is

    C(1)=1, C(2)=1, C(4)=3, C(8)=6,
    C(N)=N/2+1+C(N/4) for N≥16.

With the wheel alone the minimum is N+N/4+N/16+… through the last positive integer term. For q=1024 this gives **174 vs 341**. DRX-000123 ONE's stride.log also offers a different readout using work mod 11 with known support. The same three-site cover transfers whenever that readout distinguishes the three signs.

**Reduction.** Every opposite pair must be touched, because indicators of its two individual sites are indistinguishable otherwise. Conversely reading a_t gives both bits given their sum. The switch touches exactly the classes ±t, ±2t, ±3t with both outputs, and the first two with the wheel. Group nonfixed classes by additive order 2^(j+2), j=0,…,h−2. There are 2^j vertices in level j. Write the odd part of a representative as ±3^i modulo 2^(j+2). These powers run once through the classes modulo sign: the valuation of 3^(2^m)−1 is m+2 for m≥1 by successive squaring, and no power is −1 modulo 8. The first levels follow directly. Multiplication by 3 advances one place on the level cycle. Doubling projects i to its residue on the next smaller level. With wheels alone each contact thus covers at most one vertex of the alternating levels N,N/4,…, and starting a contact at every such vertex attains the lower bound.

**Joint upper bound.** For N≥8 select even indices in the first half, odd indices in the second, and index N/2. Their consecutive pairs cover the top cycle and their reductions hit every parent. Recurse two levels down. For N=4 take 0 and 2 at the top and 1 on the next level, which also hits the root. For N=1 or 2 one contact suffices.

**Joint lower bound.** Allow b incoming covered vertices on the top from larger levels, and put Φ(0)=0, Φ(b)=1+floor(b/2) for b>0. The remaining cost is ≥C(N)−Φ(b). For N≥16 write the top count as N/2+x and the next as y. Then x≥−floor(b/2). If b>0 this gives x+y≥1+Φ(y)−Φ(b) since y≥Φ(y). For b=0 this still holds if x≥1. At x=b=0 the only perfect adjacent pair cover alternates, so its reductions cover only half the parent cycle and y≥N/4≥4. This suffices as well. Apply induction with y incoming contacts two levels down (repetitions can only reduce coverage).

For N=8 the lower three levels below the top need at least one contact since the root is untouched. If b=0 and x=0 at least two parent contacts are necessary by alternation, giving six. Otherwise the one contact plus the top bound suffices. For N=4 either two alternating top contacts leave a parent or three are already used when b=0. For positive b the top bound suffices. N=1,2 are immediate.

stride.py constructs and checks both covers through q=8192. cover.py → cover.log uses SciPy milp in the project virtual environment as an independent finite set-cover check through 1024 (no native stride optimizer). The all-length dyadic result uses the argument above.

## THREE-039 · Once the profiles arrive, the exact optimum changes

Now let the receiver choose the centered strides after seeing the two profiles, including adaptive choice after each answer. One wheel report or one joint report still costs one contact. Preprocessing is free, and success must hold for every history. At q=2^h, h≥5, the sharp worst-case counts are

| Available readout | Fixed before profiles, q=1024 | Chosen after profiles, q=1024 | Chosen after profiles, general h≥5 |
|---|---:|---:|---:|
| Single bit | 511 | 9 | h−1 |
| Centered switch wheel | 341 | 8 | h−2 |
| Wheel and work dial | 174 | 7 | h−3 |

For both switch models at h=2,3,4 the profile-dependent counts are 1,1,2.

**Why this is a cover problem.** By THREE-006/009 each independent flip has a disjoint nonempty site support and a disjoint set of active depths. The wheel reads all choices met by t,2t and the joint output adds 3t. Every successful branch must meet every independent choice. A fixed cover of those supports after seeing the profiles also suffices, so adaptation to later answers adds no advantage.

**Reduction to short lengths.** Remove every component involving depth above b, paying at most h−b contacts by reading one changed site per component. The remaining component vectors are odd, ternary, mutually disjoint and periodic modulo 2^b with disjoint spectral orders. Any stride cover for their supports on this smaller ring works on the original. One can equally treat their sum as an odd record there. Extra splittings of its choices would only make the smaller problem harder. At b=3 there are at most two components. Two require the pure orders 4 and 8. The former occupies all odd sites and the latter must occupy 2 and 6. A single odd stride covers both. This gives the wheel upper bound. At h=4 the maximal fiber needs two contacts, since on that fiber t and 3t always have the same valuation and only two choices can be touched.

**Joint upper bound at b=5.** Four independent components must be the four valuation layers of THREE-003, covered by strides 1 and 4. For three components it suffices to find two touched together. Suppose none can be paired.

- If a component with period dividing 8 touches an odd class, then every odd stride sees it via t or 3t, because multiplying by three interchanges the two odd pairs modulo 8. Other components cannot touch odd sites or sites of valuation one. Of the two others at least one has period dividing 16, so it must occupy every site of valuation two. The last would be at valuation three, paired with it by doubling.
- Otherwise some component is pure order 8. Indeed among levels 2,3,4,5 either one is unused or two are merged. If level 2 is used it needs odd sites and must be merged with 4 or 5, leaving 3 alone. If unused, 3 is also alone. An odd nonzero pure order-8 component avoiding odd sites occupies all sites of valuation one. That excludes odd sites and valuation two for the other two components. Only a single opposite pair of valuation three remains.

Thus two joint contacts suffice at b=5. This also yields the upper bound for all larger lengths.

**Sharp examples.** An atom (j,r) has period 2^j, support ±r modulo 2^(j−1), value +1 at r, and is extended by oddness and negation under half-period translation. Hence it is pure order 2^j. Sum the stated atoms and use x=[sum>0]. Disjoint supports and disjoint orders make their signs freely selectable.

For the wheel take the order-{4,8} difference of indicators of ±1 modulo 8, then (4,4) and (j,2^(j−2)−5) for j=5,…,h. The later odd supports all reduce to ±3 mod 8. Each new pair at a finer level reduces to ±5 at every earlier modulus 2^(j−1) with j≥5, disjoint from the selected ±(2^(j−2)−5). The only even support has valuation two. A stride and its double thus touch at most one of these h−2 choices.

For the joint output take (4,4),(5,1),(6,7),(7,9), repeating the block with j increased by four and r multiplied by 16 each time. Truncate at h. Within one block, the even support has valuation two. The odd supports ±1 mod 16, ±7 mod 32 and ±9 mod 64 are disjoint and multiplication by 3 never moves from one to another, by reduction modulo the coarser modulus. Between blocks valuations are separated by at least two. Thus a contact touches at most one of the h−3 choices. These lower bounds hold even for adaptive plans.

independent.py → independent.log searched pure atom placements avoiding joint hits through h=10. The wheel construction improves that restricted route by merging two low orders. stridecheck.py → stridecheck.log evaluates all 16 joint-example histories and all 32 wheel-example histories at q=128 by SAMcalc sampling_error and face_scan. Each family gives one profile pair and at most two distinct outputs per stride.

## THREE-040 · Lean verification of the six records and triples

Lean 4.37.1, commit 6be762c4573d467cf3159beda61a8e74cc269a36. Execute $PROJECT/LeanMachine/LM11D/lean-check Six.lean (sixlean.log). In namespace DRX123.Three, spectrum builds the divisor projections from the formula for z. sixMasks checks that the 4096 legal-mask tests, the three rows and the balance equation select exactly the same six masks (integer masks 0,95,655,3440,4000,4095, least significant bit first). decoded checks binary entries, both empty markers and separating site reads. scans directly sums the variance numerators at every size 1 through 162 and every phase, verifying the six common unmarked and marker-zero profiles and the two distinct marker-54 triples. Each result uses native_decide with the per-theorem native axiom, propext, Classical.choice and Quot.sound listed by #print axioms. The all-length implication from equal profiles to the sign-mask search remains the mathematical derivation in THREE-001/002/005.

## THREE-041 · Lean verification of the general six-out-of-sixteen bound

Density.lean → density.log under the same checker establishes DRX123.Three.four_bound in an arbitrary additive commutative group with decidable equality. For any target and four residues whose doubles are nonzero, at most six of the sixteen subset sums hit it. pair_bound controls the unique possible extra multiplicity of two residues. Summing over the first two choices reduces the bonus count to another pair_bound. Both proofs report only propext, Classical.choice and Quot.sound. Density_first.lean and density_first.log preserve a failed simplification of a subtraction equality. The corrected source rewrites that equivalence explicitly. This verifies the central inequality of THREE-022, while the extraction of four residues and the equality classification are in the report.

## THREE-042 · The sparsest records that hide more than reversal

For a single empty marker at zero the minimum Hamming weight permitting more than two candidates is exactly as follows. At that first weight every exceptional reading has four candidates.

| Ring | Minimum weight | Number of exceptional records at that weight |
|---|---:|---:|
| Prime, 4 or 6 | none | 0 |
| Odd composite, least prime p | p+1 | (p−1)(q/p−1) |
| 4 divides q, q≥8 | 3 | q−4 |
| q=2m, m odd ≥5 | 4 | 4B(B−1)+[3 divides m]·4(q/3−2), B=(m−1)/2 |

**Odd case.** A nonzero rational relation on distinct q-th roots for odd q has at least p nonzero coefficients, and at least 2p if the coefficients sum to zero. To see both statements induct on the number of distinct primes. In a prime power the coefficients are constant in each sibling group by the cyclotomic polynomial. Otherwise write q=ℓ^k m with ℓ the largest prime and gcd(ℓ,m)=1. In product coordinates evaluate each m-slice at a primitive m-th root. In each sibling group of ℓ slices these evaluations must agree. Indeed the minimal polynomial for a primitive ℓ^k-th root over the m-th cyclotomic field has unchanged degree by φ(q)=φ(ℓ^k)φ(m). A nonzero common evaluation costs at least ℓ entries, and a nonempty zero slice at least p by induction. If the total support is below 2p, either only one nonempty zero slice occurs, reducing the claim to induction, or only one nonzero group occurs. In that group some slice is a singleton. A different coefficient vector in another slice requires at least p−1 entries by subtraction. The cost would be at least ℓ+p−2≥2p. Thus the singleton is repeated unchanged, with nonzero total.

In a fiber of size >2 split a=u+v as in THREE-032 with u nonzero avoiding order q and v nonzero. The odd u has zero coefficient sum, hence occupies ≥p opposite pairs, and v occupies at least one more. At equality v is a signed difference at ±r. Its Fourier zeros require u to have period dividing d=gcd(q,2r). Thus q/d=p and u occupies one opposite pair of classes modulo d. Conversely these two parts flip independently. There are (p−1)/2 choices of ±r and (d−1)/2 of the class pair. The weight-p cycle is the unique full coset in the word. With the signs, this gives the stated count. Any other split would again have to use that same cycle and singleton, so only four orientations occur.

**Even case.** Two singleton differences cannot be spectrally disjoint since both contain the primitive order. A singleton plus a second part of two pairs needs d=q/2 and r=q/4, yielding exactly (q/2−2)/2 class pairs and four orientations each, with one unique antipodal pair in the word. This requires 4|q. For q=2m with m odd, d is even and q/d is an odd divisor greater than one. At weight four the singleton construction therefore requires q/d=3. There are two singleton pairs (r=d/2,d modulo sign) and (d−2)/2 class pairs.

For the remaining two-plus-two split, one part misses the primitive frequency. Two signed sines cancel there only when their positive sites differ by m (the opposite-site option would contradict oddness). So this part is m-periodic. Fold the other part modulo m by adding antipodal entries. Its transform must vanish wherever the periodic part has nonzero transform. Hence the folded vector is odd with period dividing gcd(m,2r) for a nonfixed residue r. If nonzero it needs at least six sites, impossible with four entries. Thus the other part is antiperiodic. There are B choices for the periodic pair modulo sign and B−1 for the antiperiodic one. Their roles are forced by the unique antipodal pair in the word. A full three-cycle plus one site in the previous case contains no antipodal pair and its cycle is unique. This establishes the counts and fourfold fibers. The single-order cases use THREE-002. At q=6 the only possible simultaneous nonzero orders 3 and 6 would need disjoint nonzero periodic and antiperiodic odd vectors, both requiring the same four sites.

sparse.py → sparse.log uses SAMcalc sampling_error through length 13, then integer opposite radii and pair distances, equivalent by THREE-001. Checks include every length 4…28 and 30,33,42 through the threshold (through min(4,q−1) in the no-exception cases). At 30 there are 50 exceptional four-word groups. sparse_first.py → sparse_first.log retained the initial attempt to take a maximum over the empty weight-4 domain at q=4. The correction caps the test at q−1.

## THREE-043 · What a first moment resolves

For a signed difference on ±r modulo d with 0<r<d/2 and n=q/d, its ordinary first moment is n(2r−d)≠0. If d is odd and it is modulated by (−1)^i on an even ring, the moment is −(−1)^r q, by alternating the n successive blocks. Thus one first-moment reading distinguishes each isolated extremal flip. Simultaneous flips can cancel.

## THREE-044 · A cubic receiver for the largest dyadic fibers

For q=2^h and K=h−1, fix one of the two maximal fibers of THREE-003. Its K binary layer choices contribute identical first and second moment changes, so ordinary moments through degree two leave multiplicities binom(K,j), j=0,…,K. Yet a single centered cubic reading distinguishes the entire fiber. This also identifies which polynomial phase information would separate this particular preparation, connecting to the polynomial-drift question in DRX-000123 FOUR.

Indeed changing layer d=4·2^j, j=0,…,K−1, replaces the 3d/4 class with d/4. In each block write the centered positions as d(z±1/4), z=k+1/2−q/(2d). Summing powers gives changes

    ΔM₀=0,  ΔM₁=−q/2,  ΔM₂=−q²/2,
    ΔΣ(i−q/2)³ x_i = −q³/8 + 3qd²/32.

For different total numbers of flipped layers the common term cannot cancel: Σ_d 3qd²/32=q³/8−q/2. For equal totals the powers of four separate. Degree three is therefore minimal for a linear polynomial-weighted sum when K≥2, even if every lower moment was available.

## THREE-045 · Sharp modulus for the normalized cubic

Choose weight i(i−q/2)(i−q), subtract the known reading of the all-3d/4 baseline, and divide by 3q/2. The result is exactly Σ_j 4^j b_j for layer bits b_j. With one fixed residue of **this normalized value**, the minimum modulus is 2 for K=1, and for K≥2 is 2^K+1 for odd K or 2^K+2 for even K.

Counting excludes smaller than 2^K, and modulus 2^K loses the last weight. For even K, 4^(K/2)≡−1 modulo 2^K+1, causing a collision. For odd K at modulus 2^K+1 the exponents 2j reduce modulo K with a sign change upon crossing K, giving a signed permutation of ordinary binary weights. For even K at modulus 2^K+2, crossing K contributes a factor −2, converting the high half to the missing odd exponents. Complement the negatively weighted bits and subtract the known constant. All binary sums fit. This minimum concerns residue size after the specified normalization. It does not price the precision or construction of the accumulator.

cubic.py → cubic.log checks all layer formulas, distinct centered sums and the limiting moduli for K=1…11, and SAMcalc sampling_error on the maximal families through q=64. At q=1024 the minimum normalized modulus is 513.

## THREE-046 · Sharp fixed plans with substitutions and erasures

Assume exact profiles and a list of centered switch contacts chosen before seeing the profiles. Repetitions count separately. Up to e reports may be arbitrarily wrong and up to b more visibly missing. Put k=2e+b+1. The exact joint cost at q=2^h, N=q/4, is

    k D(N) + (k mod 2) max(0, floor((h−3)/2)),
    D(1)=D(2)=1, D(4)=3, D(N)=N/2+D(N/4) for N≥8.

The wheel-only cost is k times its THREE-038 cost. The minimum report distance for the worst pair of histories sharing profiles is exactly the minimum number of contacts covering any one opposite pair. A differing sign is detected whenever touched, and a singleton witness attains the minimum. Distance k suffices by erasing at most b differences and correcting e substitutions. If shorter, erase up to b differences and partition the rest between the two alternatives with ≤e disagreements to each.

For twofold joint coverage, on each top cycle use every stride once. This covers each vertex and each parent twice. Recurse two levels down. At N=4 use the four top and both middle strides. At N=2 use both top strides. At N=1 use two copies. Thus the twofold cost is 2D(N). Use floor(k/2) such plans plus the single plan when k is odd. For N>1 the twofold plan even avoids repeated strides. Without repeats no larger distance is possible for joint reads and not even two for wheel alone, counting strides modulo sign. Each top vertex has only two possible joint contacts.

For the lower bound repeat THREE-038 with top count kN/2+x. With incoming count a, x≥−floor(a/2). When a=x=0 and k odd, adjacent multiplicities sum to k everywhere. They alternate, hence at least half the parent sites get fewer than k hits. Covering their deficits takes y≥N/4 parent starts. For N≥16 this yields x+y≥(k mod 2)+Φ(y)−Φ(a) by the same potential argument. At N=8 the bottom two levels together require at least k starts, since only they touch the root. For odd k with a=x=0 at least two additional parent starts are required. At N=4 the middle and root likewise cost at least k. At N=2 use the top count bound. These give the formula. robust.py → robust.log checks the actual covering multiplicities through q=16384 and k=1,…,9.

## THREE-047 · Sharp adaptive protection

For h≥5 after seeing the profiles, write C=h−3 for joint output or C=h−2 for wheels. A fixed profile-dependent plan now costs kC. Full adaptation costs exactly

    C(e+1)+e+b.

Repeat each of the C clean contacts until some answer has occurred one more time than the remaining error budget. That answer is correct. Charge all disagreeing answers to the budget and ignore erasures. At most C(e+1) agreeing answers are needed, at most e disagreements and b erasures. In contrast the fixed plan uses k repetitions per contact. In the independent examples of THREE-039 each report distinguishes at most one free bit, so a fixed plan needs k contacts per bit. For the adaptive lower bound erase the first b contacts, then answer honestly until all but one bit have received e+1 votes. Every bit with at most e votes still admits the opposite truth. At the first instant only one such bit remains it has at most e votes. On its next e queries give the opposite answer. Neither bit value can then be excluded before e+1 honest votes have been given for it, regardless of queries to other bits. This forces the claimed total.

At length 1024 with one substitution and no erasures, the joint requirements are 516 preselected contacts, 21 fixed after the profiles, or 15 adaptive. These are different information models, all with exact profiles.

## THREE-048 · Lean check of the counting inequalities

Costs.lean → costs.log under the THREE-040 checker verifies wheel and joint for all bounded trit differences via integer congruences. fixed_lower proves the potential lower bound for all naturals in the inductive Counts relation. Its assumptions encode the two-level coverage inequalities and tight alternating case established above. repeat_bound verifies the charging inequality for all Repeats traces of completed contacts with decreasing substitution budgets. All four report propext, Classical.choice and Quot.sound only. Costs_first.lean → costs_first.log retains a failed normalization of multiplication by a successor in the charging inequality. An explicit type for the monotonicity step corrected it. The geometric reduction to Counts, construction, and adversary remain analytic.

## THREE-049 · A dyadic decoder starting only from the profiles

The read bounds above allowed free preprocessing. At dyadic lengths there is a polynomial-time way to find the first witness, all its alternatives and a minimum switch plan. No witness or hidden sign is supplied.

View sequences as polynomials modulo X^q−1. After THREE-001 supplies B=x+Rx and C=x·Rx, the odd record A=x−Rx satisfies

    A²=B²−4C.

For d=2m running over powers of two ≥4, reduce the right side modulo X^m+1. The reduced true A has integer coefficients. There are at most two roots, differing by sign, since X^m+1 is cyclotomic. To find one, write the square as E(T)+X O(T), T=X². A root U(T)+X V(T) satisfies

    E=U²+T V²,   O=2UV,   E²−T O²=(U²−T V²)².

Take a root of the last expression recursively in the half-size ring. Try both signs R of it, take roots of (E+R)/2 and (E−R)/(2T), and test the recombination with both relative signs. Reject nonintegral half sums. Division by T is a signed rotation. At dimension one test an integer square. A true integral root survives by induction. The opposite sign of either final root is automatic.

If the reduced root is f, repeat (f,−f) cyclically and multiply by m/q. This is the order-2m projection since each coefficient of f is the difference of the two residue sums modulo 2m. Enumerate signs on the nonzero projections and retain binary (B+A)/2. At most q/2 masks occur. For every site tabulate its bit differences from the first witness over the full list. Nonzero identical columns represent one independent component by THREE-006. Use a shortest cover dynamic program on the subsets of components touched by each stride. With c components there are 2^c≤q/2 states; each transition unions the selected stride's components. Scanning increasing integer masks gives a minimum plan because adding a new component strictly increases the mask.

The root tree has at most five half-size calls per node. Squaring at size m at most doubles coefficient bit length plus O(log m), so intermediate bit lengths remain polynomial in q. The profile matrix in THREE-001 has rational entries with common denominator 2q²; exact elimination by minors also has polynomial bit complexity. This is a feasible complexity bound. The minimum statement concerns additional contacts only.

decoder.py uses SAMcalc 4.1.0 jump_correlations, _integer_convolution, isqrt_floor, sampling_error and face_scan. No installed operation takes the sequence of negacyclic square roots. python3 -B decoder.py → decoder.log matches **all 15,906** groups at length 16 and all groups at 2,4,8. At 32,64,128 the log retains two exact profile pairs per length, native jump returns, candidates, both plans and actual report lists. biglift.py → biglift.log starts directly from (B,C) at lengths 256–2048. It obtains 1024 candidates for the maximal 2048 example and two for the seeded example. The recorded times cover the lift alone. The code assumes realizable exact inputs, q≥2, B={0} in marker-set notation.

## THREE-050 · Modulo eight reduces orientation to binary equations

There is a second profile-only method. Use the same polynomial identity. Let b_i be the known absolute value of A_i and take a signed base a₀ with those magnitudes positive on 0<i<q/2, negative at their opposites and zero at fixed points. Write A=a₀−2Y. The unknown Y flips chosen opposite pairs and is zero where b vanishes. Modulo two it is symmetric. In the cyclic polynomial ring over the two-element field,

    Y² + bY = (A²−a₀²)/4 mod 2.

The right side is known from B,C. Squaring doubles indices modulo q and is linear over this field. Solve the affine system, reconstruct the signed A for each solution, and recheck the exact integer square. Every true history is retained and the integer check discards any others.

parity.py → parity.log implements the missing binary affine solve with bit-packed columns and reuses decoder.py for native exact operations. The first attempt used the unsigned b as base while constraining Y to symmetric parity. That made the orientation lift inconsistent (parity_first.py, parity_first.log). The corrected odd base matches every binary profile group at q=3,…,13. At q=9 six groups have linear nullity two yet only two true candidates, while one gives four. Exact rechecking matters.

## THREE-051 · On odd rings the mean candidate list tends to two

Let q be odd, N=(q−1)/2 and nullity k in THREE-050. There is no search assumption on the source in the first statement. Under fair independent non-marker bits the remaining quantitative statements hold.

- k is bounded by the number of orbits of nonzero frequencies under multiplication by 2 and −1, which is O(q/log q). When these multipliers generate all units at each divisor d>1, the bound is τ(q)−1.
- Write L=2^k−1−[b≠0], the number of candidates beyond the unavoidable base count before the integer check. Then E L ≤ 2^{−(2/√3−o(1))√q}. The same upper bound holds for Pr(L>0). Both exponents are sharp along q=3n² for odd n→∞. In particular the expected total list length is 2−2^(−N)+E L.

**Spectral split.** Take a primitive q-th root ζ in an algebraic closure of the two-element field. The Fourier transform is invertible because q is odd. A homogeneous solution y satisfies y(y+b)=0 under convolution. Put v=b+y. The binary vectors y,v have disjoint site supports and disjoint spectra. At each frequency y takes either zero or the corresponding b value. The choice is common on a doubling orbit by Frobenius, and on opposite frequencies by symmetry. Coordinates of order d have orbit length at least log₂(d−1) since 2^j≡±1 mod d must occur. Orders d≤q^(1/3) account for O(q^(2/3)) frequencies by summing d. This gives the stated orbit count. L counts exactly the ordered splits with both parts nonzero.

**Uncertainty in characteristic two.** Write s for the number of opposite site pairs of y and r for the number of its active frequency pairs. Then sr≥q/3. Reduce to the smallest period m of y. It divides q, the frequency count is unchanged and s′=sm/q is the positive pair count there. The matrix of all cyclic translates has rank 2r by Fourier diagonalization. Its columns are distinct and nonzero by minimality of the period, and remain so on a basis of rows. At most 2r columns can have weight one. Counting ones gives 2r·2s′≥2m−2r, hence sr≥q s′/(2s′+1)≥q/3.

**Cost for fixed y.** The random b is uniform on N opposite-pair bits, so v=b+y is also uniform. It must vanish on s prescribed coordinates and on r prescribed Fourier pairs. The latter conditions have rank r. On positive representatives the matrix entries are ζ^(ki)+ζ^(−ki), and the first r columns on any r distinct rows form a nonsingular matrix. Indeed the entries for i≥1 are monic polynomials of degree i with zero constant in ζ^k+ζ^(−k), by the two-term power recurrence in characteristic two. These arguments are nonzero and distinct on opposite pairs, giving a Vandermonde determinant. The subspace is defined over the binary field because the selected spectral set is stable under squaring: the Fourier projector obtained by inverse transform of its indicator has binary entries.

The overlap of these two sets of constraints has dimension at most 4sr/q. Extend a combination of the Fourier rows supported on the s coordinates to the full ring by symmetry and zero at the origin. This is a function on 2r frequencies supported within 2s sites. Any 2r consecutive sites determine it by Vandermonde. Averaging the number of allowed sites in a translated such interval gives the dimension bound. Thus for this y the probability is at most 2^(−s−r+4sr/q).

**Summation.** Put δ=1/√(log q). When s,r≤δq, a sparse vector y is determined by a cyclic interval of 4r bits, since a difference of two candidates has at most 4r frequencies. Some such interval has ≤8rs/q ones by averaging. Including its starting site, the log₂ count is O(log q+(rs/q) log(q/s)) by the binomial bound. This is o(s+r) uniformly, using sr≥q/3. The arithmetic-geometric mean yields the claimed exponent even after summing over s,r.

For the remaining splits one may count twice those with r≤N/2 by exchanging parts (the small regime above is applied to the chosen ordering). If s>δq and r<δq/2, each spectral set allows at most 2^r vectors and the coordinate zeros alone cost 2^(−s). If r≥δq/2 fix that spectral set and project b onto it and its complement. The two projections are independent uniform vectors on their respective subspaces. For a given b they are the only possible split on that set. Their first r coordinates are independently uniform by the Vandermonde argument, so disjointness costs at most (3/4)^r. The number of spectral sets is 2^O(q/log q), negligible in either remaining case.

**Sharp sequence.** At q=3n² with odd n take y to be the indicator of residues ±n modulo 3n. It has s=n and r=n by the geometric sum on repeated classes. The v constraints have rank at most 2n, so a nonzero partner occurs with probability at least 2^(−2n)−2^(−N). This gives the matching rate. The binary filter and the actual profile ambiguity have different sharp rates: the latter also needs the exact integer equalities in THREE-032.

parity.log records exhaustive nullity histograms on binary opposite-pair supports at odd q through 39. These are support counts, separate from the earlier full-profile counts in the same file.

## THREE-052 · Exact list counts on dyadic rings

For q=2^h, h≥2, write N=q/2−1. As in THREE-051, b is uniform on N opposite pairs. The mean extra list length E L equals the number of ordered disjoint nonzero symmetric splits y,v with yv=0, divided by 2^N. All products here are binary cyclic convolutions. Both fixed sites of each vector vanish. Write ν for multiplicity at X=1, capped at q. Since X^q−1=(X+1)^q, the condition is ν(y)+ν(v)≥q. The basis X^i+X^(−i), i=1,…,N consists of monic degree i polynomials without constant term in T=X+X^(−1), by the two-term recurrence. T has valuation two. Hence valuations are even and ν≥D imposes D/2−1 independent constraints for even 2≤D≤q.

Let Z(q,a,b';A,B,C) count disjoint pairs including zeros with valuations at least a,b', weighted per opposite pair by A for empty, B for y, C for v. Thresholds are positive even and sum to q or q+2. Exchange sides and weights so a≤b'. At q=2 return one. Put r=q/2.

* If a=b'=r, both repeat their first halves since X^r+1=(X+1)^r. The shorter midpoint can be occupied, and each ordinary shorter pair lifts twice. Thus Z=(A+B+C)(A²+B²+C²)^(q/4−1).
* Otherwise b'>r. The shorter repeated v has valuation ≥b'−r≥2 so its midpoint vanishes by parity. Fold y by adding its halves modulo two. This preserves the lower threshold a≤r and both folded fixed sites vanish. At the shorter midpoint y has two choices before folding. An ordinary pair folding to empty allows neither child or both y children. A y pair allows either child and a v pair occupies both. Consequently

      Z=(A+B) Z(q/2,a,b'−r;A²+B²,2AB,C²).

With unit weights, separating on the smaller valuation gives

    2^N E L = Z(q,r,r) + 2 Σ_{even 2≤t<r} [Z(q,t,q−t)−Z(q,t+2,q−t)] − 2·2^N + 1.

The last terms remove splits with a zero side. This uses O(q log q) integer operations on O(q)-bit counts including repeated squaring. The native menu lacks weighted valuation counting. dyadcorrect.py and dyadcorrect.log compare this recursion with direct kernel histograms through q=32, giving numerators 74 and 14138 at 16 and 32. Exact counts continue through 16384, with SAMcalc 4.1.0 TernaryBall bounds on ratios.

## THREE-053 · A missed midpoint

The first comparison in dyadcost.py used the four classes ±d/8, ±3d/8 of a shorter period d=2^(1+⌊h/2⌋) and predicted 8·2^(−q/d−3d/8). The measured ratio in dyadcost.log exceeds 2147483650 at q=16384. The mistake was requiring both fixed sites of a shorter period to vanish. In a repeated word both fixed sites of the **whole** ring reduce to zero in the shorter ring. Its midpoint is free. The counts survived this correction unchanged.

## THREE-054 · One residue class controls the average

As h grows, let d₀=2^⌊h/2⌋ and H=(q/d₀+d₀)/2. Then

    E L ∼ 4(1+h mod 2)·2^(−H),     Pr(L>0) ∼ E L / 2.

Here the factor in parentheses is one for even h and two for odd h. H is √q or 3√(2q)/4 respectively. Conditional on extra candidates the nullity is two with probability tending to one. The corrected mean ratio at 16384 lies in [1.000000000931,1.000000000932] (dyadcorrect.log).

**Proof.** Orient a split with ν(y)≥q/2. Its least period d divides q/2. Indeed repeating a length d word multiplies it by (X+1)^(q−d), and divisibility by this polynomial is equivalent to period dividing d. Thus ν(y)=q−d+u with shorter valuation u<d/2 by minimality. Set n=q/d. With t ordinary pairs and midpoint bit ε in the shorter word, y occupies s=n(t+ε/2) pairs. For fixed y, v=b+y is uniform. It must vanish on these s pairs and have valuation at least D=d−u>d/2.

If t=0, ε=1, then u=0. Folding v modulo d must give zero. Each ordinary residue pair supplies one independent parity equation, unaffected by the midpoint deletion. Fixed residues cancel automatically. This costs exactly n/2+d/2−1 bits including the support zeros. Excluding v=0 subtracts 2^(−N) from the probability. The exponent is minimized at d₀ alone for even h and at d₀,2d₀ for odd h, with all other powers separated by Ω(√q). In the tie the support sets are disjoint. Folding at the larger period loses at most one ordinary equation from deleting the smaller midpoint class. The intersection therefore costs at least (q/d₀+q/(2d₀))/2+(2d₀)/2−2 bits. Having both sides repeat halves also has negligible probability for these fixed y since that costs at least q/4−1 bits on v.

For all other y, folding v modulo d/2 costs at least d/4−1−t/2 additional bits. Each ordinary parent parity can disappear only if both ordinary children are deleted. For d≥q^(2/3) summing over supports gives the upper bound

    2^(1−d/4) (1+2^(−n/2)) (1+2^(1/2−n))^(d/2−1).

This decays exponentially in d since n≥2. For smaller d, n>q^(1/3). At t≥2 the cost after counting supports is at least t(n−1/2−log₂ d)+d/4−O(1), hence at least (√2−o(1))√q by arithmetic-geometric means. At t=1, ε=1 the cost is at least 3n/2+d/4−O(log q)≥√(3q/2)−O(log q). At t=1, ε=0 the pair ±j gives u equal to the largest power of two dividing d−2j. This is at most d/4 since j=d/4 would halve the period. So D≥3d/4. Folding modulo d first, deletion removes only one ordinary variable and the rank bound of THREE-052 costs at least 3d/8−2 further bits. Total cost is at least n+3d/8−O(log q)≥√(3q/2)−O(log q).

Polynomially many such bounds still give o(2^(−H)). Thus almost every exceptional support has exactly one unordered split. Counting both orientations gives the mean, and L=2 implies nullity two. This estimates work before the exact square check, distinct from the probability of true ambiguity.

## THREE-055 · Maximum binary nullity

For q=2^h≥4, the largest nullity of THREE-050 is q/4. If ν(b)≥q/2 then a supported y solves y(b+y)=0 exactly when ν(y)≥q/2, since otherwise both factors have the same smaller valuation. The repeating halves have dimension q/4 and all are supported when b is one on every ordinary pair (then b repeats halves). If ν(b)<q/2, one factor has valuation ν(b) and the other has valuation ≥q−ν(b) for any solution. Thus all solutions lie in a subspace of dimension at most ν(b)/2 and its translate by b, by THREE-052. Adding one dimension still gives at most q/4. This exponential worst-case list makes THREE-049 preferable for guaranteed dyadic running time.

## THREE-056 · Divisor formula for the odd-length leading term

For odd q put F(q)=Σ_{3|d|q} 2^(1−q/d−d/3). The binary excess in THREE-051 satisfies

    Pr(L>0) = F(q) + O(2^(−(√(8/5)−o(1))√q)),
    E L = 2 F(q) + O(2^(−(√(8/5)−o(1))√q)).

These are additive estimates. When the sum is zero or very small they give upper bounds. Along q=3n² they give equivalents and conditional nullity two with probability tending to one.

**Gap to all other supports.** In THREE-051 if the least-period support has s′≥2, then sr≥2q/5. For s′=1 at ±j modulo d the number of frequency pairs is (d−gcd(d,j))/2 by evaluating the two terms in characteristic two. Unless j=±d/3 the gcd is at most d/5, again giving sr≥2q/5. The earlier summation, orienting by the smaller frequency count, gives the displayed error for these cases.

**One redundant equation.** For y supported at ±d/3 modulo d, vanishing of yv means the fold of v to d sites is invariant by translation by d/3. Indeed convolution adds the two translates by ±d/3. The folded vector is symmetric with zero origin. Invariance costs d/3 dimensions, from (d−1)/2 down to (d/3−1)/2. It already forces the folded pair at ±d/3 to vanish. Deleting all q/d ordinary pair variables there thus removes one independent spectral equation. The exact probability including v=0 is 2^(1−q/d−d/3). oddlead_first.py → oddlead_first.log rejected the initial full-rank assumption. oddlead.py → oddlead.log checks both ranks by direct binary convolution for all odd multiples of three below 1000. The printed costs there are q/d+d/3 before the one-bit saving.

**Multiplicity.** Discard terms with q/d+d/3>√(8q/5), absorbed in the error. Count both orientations of every split involving one of these classes. Double counting requires two such parts and has expected size O(q²·2^(−N)), since each pair fixes b. Removing v=0 is equally negligible. For probability, simultaneous events on distinct d,e force b to equal one on the union of their supports. Start with the smaller support, say d>e. The larger support contributes at least two thirds of its size afresh. Indeed if the 3-adic valuations differ the sets are disjoint. Otherwise in the e support the additional divisibility by d/gcd(d,e) holds on at most a fifth, since that quotient is odd, greater than one and coprime to three. Each size is >√q/3 by the retained cost bound. Adding the new constraints loses at most O(1) rank by the 4sr/q estimate of THREE-051 applied to the union and the first spectral set. The intersection exponent is therefore at least (2/√3+2/9)√q−O(1), larger than √(8q/5). Summing over pairs proves the first formula. The identity E L−2 Pr(L>0)≥4 Pr(k≥3) gives the conditional claim.

### Reproduction and handoff

The profile and list calculations in THREE-049–056 use the local SAMcalc 4.1.0 library with PYTHONPATH=$PROJECT/samcalc41/SAMcalc. Running python3 -B on decoder.py, parity.py, dyadcorrect.py and oddlead.py again reproduced each same-stem log byte for byte (cmp exit zero). No controller keys or declared control outcomes apply. The 16,384-site count uses weighted folding. The dyadic profile comparison reaches 16 sites. The larger lifts from already reconstructed correlations test a separate stage.

For a physical pilot, prepare the q=16 extremal pairs in stride.log. Record phase counts, hold the input fixed across marker insertion and removal, and test stride contacts against the predicted wheel and dial readings in THREE-037. Phase drift or disturbance on insertion can change the reconstructed autocorrelation. Recording the same unmarked scan again after removal checks that assumption at the level of measured variances. An independent site read can test the recovered sign. This pilot has not been performed.

### THREE-050 · Extended verification

extend.py continues the same comparison. At lengths 14, 15, 16, 17 and 18 it matched all 4088, 8184, 15906, 32896 and 64124 profile pairs respectively (extend.log). Among length-16 readings with nullity four, 16 have two actual histories, 52 have four and two have eight. In particular the length-16 profile decoder and binary decoder agree with one another through independent comparisons against the complete history lists.
