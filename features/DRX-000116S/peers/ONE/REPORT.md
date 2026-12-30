# ONE · An exact probability determines a hidden integer direction

Take two surviving counts. Reduce them by their greatest common divisor. One way to read the pair is as a probability between one half and one. Another is to keep their ratio modulo 2, then 4, then 8, and so on, using whichever coordinate is odd as the denominator. Each finite pair carries both readings. What happens when long records converge to a real probability and the original integers disappear?

**The limiting real probability determines the entire limiting sequence of modular readings almost surely. Yet every subinterval of positive length in [1/2,1] still permits every finite modular reading.** Even if the observer keeps k real bits, more than a quarter of a bit per requested bit of modular precision remains uncertain asymptotically at matching precision. The joint law lies on a measurable graph of dimension greater than 1.08 in the product metric of 070. Its topological support fills the product.

The experiment is the Gaussian trit reader of DRX-000116/TWO-66–76,91–93. Commands and hidden trits are fresh and uniform, starting on a variable segment and conditioning on no reset. Gaussian here refers to arithmetic in two integer coordinates. The real reading is the normalized count coordinate Y=x/(x+y) of 116/TWO-68. The distinction between normalization and survival weight matters. In the variable register of 116/TWO-40 (REPORT.md lines 469–497, reviewed at 116R/R-ONE-044) the three weights at 0,−2,2 are x,y,y. Thus Y compares the central count to one of the tied outer counts. The central share of the entire register is x/(x+2y), and its total weight is L=x+2y. The fixed support labels in the parent use their own affine posterior coordinates. Here we specify the coordinate Y throughout the Gaussian comparison. For instance (2,1) gives Y=2/3 and direction (2,1) modulo four. Pairs (2N+1,N) with N a multiple of four approach the same real value, but their direction modulo four is (1,0) after normalizing by the odd first entry. These finite values are attainable by the rational register of 116/TWO-40. This example explains why a limiting direction needs a probabilistic argument. Section 073 passes from the stationary calculation to those actual finite pairs. The statements about limiting uncertainty take the surviving-length limit first.

#### What resolves the question

* **Two ways of measuring forgotten information agree.** In 116/TWO-92 one calculation bins the current real point and the other groups histories giving proportional matrices. The review checked the finite bounds and handled the endpoint exception. Sections 058–066 here show that the limiting incoming-letter entropies coincide, answering 116/TWO-93. Product information at finer scales would give a family of small displacements preserving the observed law, forcing more spatial entropy than the exact dimension allows.
* **The observer's cost is explicit.** With αk real bits rounded down, the least asymptotic extra rate to recover a depth-k direction at vanishing error is d₂ max(0,1−α v ln 2/χ) bits per requested bit. Here v is the mean gain in modular precision per letter, χ the mean real contraction in nats and d₂ the dimension of the direction law. The rate first vanishes between 2.19 and 2.29 real bits per requested bit. For an all-record guarantee every one of the 3·2^(k−1) labels is necessary at any finite real precision. See 067–072.
* **A second posterior makes the distinction visible.** The two opposite readings of DRX-000115R lead to an exact distribution of ambiguity odds. Sorting its two probabilities gives the same projective matrix pattern as the Gaussian experiment with one changed entry and a different weight. In one law rational points are thinnest, in the other they attain sharp concentration. Even their typical dimensions separate. The old numerical bounds overlapped. A new prediction certificate gives the strict gap below.

| Limiting probability law | Interval | Almost-everywhere local dimension |
|---|---|---|
| Sorted alternating first-digit ambiguity at increasing subtraction depth | [1/2,1] | 0.829227994016 to 0.829228030057 |
| Gaussian surviving count coordinate | [1/2,1] | above 0.82970057 and below 0.8387403254 |

Both laws charge every open subinterval. They are mutually singular by 056. For the first, the latest branch can be read off the point almost surely. For the second, the incoming letter still has positive conditional entropy despite complete recovery of the limiting direction.

#### Other consequences for designing a reader

At the first extra symbol in the alternating opposite-reading problem, changing signs can reverse the ranking of worst and typical ambiguity. For four digits with both bases two, ordinary signs give the larger worst lists from length 14 onward, while alternating signs lose strictly more information on average at every length from three onward. Mixing the signs in blocks of three improves the asymptotic worst-list rate over both. In a separate Gaussian side-code problem, one bit per step is the exact asymptotic rate even when the encoder never sees the sensor schedule.

| Where to read | Contents |
|---|---|
| Part I · 021–027, 007–009, 018–020, 032–033, 049–053 | From opposite readings to odds, entropy and dimension |
| Part II · 054–075 | The two posterior laws, entropy equality, direction recovery, precision and cost |
| Part III · 010–013, 028–031, 037–048 | Exact total layers, last exception at sixty, arbitrary sign schedules and optimal growth bounds |
| Part IV · 001–006, 014–017, 034–036, 076 | Gaussian side codes, finite certificates, switch budgets and peer improvements |
| Evidence · 077–078 | Native keys and independent replay checks |

Numbers such as 058 refer to S-ONE-058 in DRX-000116S. Parent abbreviations 115R, 116 and 116R stand for DRX-000115R, DRX-000116 and DRX-000116R. Use python3 ../../../prep/sources.py show followed by a run-qualified ID from this peer root. Review references identify what was checked or repaired. New arguments are in the numbered sections. Local paths resolve under peers/ONE unless prefixed by a parent or another peer. Terms like A,B are local to their experiments. Entropies use natural logarithms unless bits or base two are specified.

## Part I · Opposite readings and the law of ambiguity

**S-ONE-021–023.** Two readings inspect the same word from opposite ends. Change only the signs in the second reading. With four possible digits in base two, ordinary signs hide more histories in the largest list, yet alternating signs lose more information on average at **every length from three on**. The difference persists almost surely in the long run. A receiver designing for the largest list and one designing for typical uncertainty would choose opposite settings.

The threshold and forced collisions come from 115R/R-TWO-016,017,021,193. The distinction between a largest list and the uncertainty experienced by a random history is central in 116/TWO-3,4,6 and 116R/R-ONE-004,005,007. Here the two criteria can be ordered exactly for all bases in the opposite-reading problem. The structural derivations in 007–012 and 018–020 below also give exact worst lists. A separate synthesis in 001–006 compresses the Gaussian sensor histories of 116 even with the schedule hidden from the encoder.

For integers 2≤A≤B put D=AB. Sample independent uniform digits X_i in 0,…,D−1. Observe the two ordinary integers

    F=Σ X_i A^i,      G=Σ s^i X_i B^(m−1−i),      s=+1 or −1.

No total is supplied here. Let L_m be the number of words giving the observed pair. Use subscripts + and − for ordinary and alternating reverse signs. Put c=2(A−1)(B−1), p=c/D². For m≥3,

    E log₂ L_{m,+} ≤ (m−2)c/(D²+D−1) < (m−2)p
                   ≤ E log₂ L_{m,−} ≤ (m−2)c/(D²−A).

At A=B=2 the per-step limiting losses thus lie on opposite sides of the gap from 2/19 to 1/8 bit. The worst-list growth factors instead are the root r>1 of r³=r+1 for ordinary signs and √φ for alternating signs, with r>√φ. At B≥3 the alternating factor is √2>r. The typical ordering stays the same.

### S-ONE-021 · Exact probability that the first symbol is ambiguous

Use the isolated-unit difference description of 007 for alternating signs and the supported-unit description of 019 for ordinary signs. Given the readings there are at most two possible first digits, since any nonzero difference there is ±A. Ask whether an alternative starting with a different digit can close its quotient with two zeros by the end. It can then be extended unchanged forever. Thus the finite probabilities increase to the probability of eventual closure. Reflection x↦D−1−x treats negative and positive starts equally. For a given actual word they cannot both occur, since two alternatives would then differ by 2A.

**Alternating.** A positive first quotient q₁=1 costs X₀≤D−1−A and X₁=0, with q₂=0 forced. At the next buffer, X₂≥B permits immediate closure. If B−A≤X₂<B then q₃=1 is forced and another zero digit must follow, returning to the buffer situation. Smaller X₂ fails. Write T for buffer success and U for success when the zero digit is required. Thus DT=D−B+A U and DU=T. Including the starting probability gives 2(D−A)T/D²=c/(D²−A).

**Ordinary.** A positive start requires q₁=q₂=1. This costs D−A choices then A−1 choices. In a suffix track the last two quotient values. Denote states (1,1),(1,0),(0,−1) by h,z,w. Let I,J,L be the probabilities of eventual closure starting with possible state sets {h}, {h,z}, {h,w}, respectively. These are probabilities of a union, with no double counting.

- From h an input in the highest A+B−1 digits permits another 1, and the highest B−1 also permit 0. Thus D I=A I+(B−1)J.
- From z the lowest D−B digits allow immediate closure. At digit D−B, z can move to w and h can continue to h alone. Higher digits admit h and z, and sometimes w. That extra w adds no successful suffix since it needs a digit ≤A−2 on which z already closes. Thus D J=D−B+L+(B−1)J.
- From w the lowest A−1 digits give the reflected h. These are disjoint from the highest A+B−1 since (A−1)(B−2)≥0. Thus D L=D I+(A−1)I.

These alternatives follow by substituting the next quotient in {−1,0,1} into the difference equation and requiring the changed digit to remain in range. The equations also hold between consecutive horizons, with zero success at horizon zero in the listed states. Solving gives I=J/A, J=D²/(D²+D−1). Including both starts gives 2(D−A)(A−1)I/D²=c/(D²+D−1).

**Evidence.** At A=B=2 Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_SOLVE key ONE_HITTING_22, 192 bits, returned COMPLETED, CERTIFIED_SOLVE, control_outcome absent. hit.json, hit.submitted.json and hit.return.json retain the full system and return. hitting.py verifies enclosures of (I,J,L,T,U)=(8/19,16/19,10/19,4/7,1/7) with widths below 2^−188. It independently counts all subsets of surviving quotient states with terminal closure and checks the horizon recurrences for 2≤A≤11, A≤B≤16, lengths 2–30 (hitting.txt). The native menu lacks an opposite-reading quotient automaton. Earlier survive.py and survive.txt tested only survival through a prefix, which includes paths not yet closed. At (2,2) length ten ordinary survival 116308/4^10 already gives an upper bound below 1/8. The closure computation replaces that bound. typical.py and typical.txt record the exploratory full-list histograms.

### S-ONE-022 · From first ambiguity to entropy

Uniform word probabilities give H(X|F,G)=E log₂ L_m. Expand by the chain rule in forward order. Given the past digits, subtract their contributions and rescale to get precisely the two readings of the remaining independent suffix, up to a known sign. The last two suffix lengths are injective. Each earlier conditional entropy is at most the probability of first-digit ambiguity because the choice is binary. This gives both upper bounds in the display.

For the lower bound in the alternating experiment, pair suffixes differing by (A,D−1,−B) at the start and identical later. These disjoint pairs use a fraction 2(D−A)(D−B)/D³=p of suffixes. Give the observer the pair identity, or the individual suffix if unpaired. Conditional on a pair the first digit is a fair choice even with the readings. Removing this extra information cannot decrease entropy. This gives the claimed strict separation for every m≥3.

### S-ONE-023 · Typical histories and computable rate bounds

For either sign let h_k=E log₂ L_k. Concatenating compatible blocks gives superadditivity, so h_m/m tends to h=sup h_k/k. For a fixed partition let V be the list of block readings and W the whole pair. There are at most C^b possible V per W for b blocks, where

    C=ceil((D−1)/(A−1)) ceil((D−1)/(B−1)).

Recover each forward block in order modulo its radix power from the remaining whole forward reading. The possible range for a block of length k has width (D−1)(A^k−1)/(A−1). Work backwards analogously on the other reading, including its known signs. This is the wrap count of 115/ONE-76 applied at every cut. Conditional on W the probability of the actual V equals the product of block list sizes divided by L_m. Consequently

    h_k/k ≤ h ≤ (h_k+log₂ C)/k.

For the actual random word the excess log list over the block sum exceeds b log₂ C+u with probability at most 2^−u, by summing small conditional probabilities. Take fixed k large enough to make the per-digit bound small, and u a small positive multiple of m. The independent length-k block log lists are bounded, hence their sum has exponentially small linear deviations by Hoeffding's inequality. A final short block has bounded effect. This yields exponential concentration for every fixed positive tolerance and almost sure convergence of log₂ L_m/m to h. The preceding strict gap therefore describes typical paths as well as expectations.

### The first extra symbol

**S-ONE-007–009.** An extra symbol beyond the sharp recovery threshold in 115R/R-TWO-017 changes what the observer can see. For alternating reverse signs, roughly half the positions can store independent invisible bits. At the smallest bases they instead store a sequence constrained by rises and falls. The weak comparisons of 116/TWO-148, reviewed at 116R/R-ONE-103, occur here as an exact description of surviving choices.

This answers the finite-state side-rate question in 115R/TWO/CONNECTIONS.md §2 for the alternating reverse design. The arbitrary-sign result of 115R/R-TWO-021,022,193 gives exponential ambiguity by disjoint forced collisions. The new step is to describe every collision simultaneously and pack overlapping choices. See also the independent sensor problem in S-ONE-004 below.

#### S-ONE-007 · Every fiber is a set of binary choices with local restrictions

Take ordinary integer readings of a word of length m≥1 with digits from 0 through H=AB−1 inclusive, integers 2≤A≤B,

    F = Σ A^i x_i,     G = Σ (−1)^i B^(m−1−i) x_i.

These are the opposite-place readings of 115/ONE-73,76 (ONE/REPORT.md lines 873–879 and 902–921, traced via 115R/TWO/REVIEW.tsv rows 17 and 21). The earlier decoder handles height H−1. One local collision at H uses (A,H,−B).

In fact for two words in one fiber the difference polynomial vanishes at A and −1/B. By primitive polynomial divisibility over the integers it is (A+Hz−Bz²) times an integer polynomial. Write the quotient coefficients as q₁,…,q_{m−2}, zero elsewhere, so

    d_i = A q_{i+1} + H q_i − B q_{i−1},      |d_i| ≤ H.

For m≤2 all differences vanish. At the start of any nonzero run take q_i positive by changing signs. For B≥3, q_i≥2 forces q_{i+1} negative of magnitude at least H(q_i−1)/A≥q_i. If q_i=1 then q_{i+1}≤0. Any consecutive opposite nonzero terms force continued alternation forever, since the next magnitude is at least [B|q_i|+H(|q_{i+1}|−1)]/A≥|q_{i+1}|. Finite support excludes that. For A=B=2 the same reasoning excludes adjacent terms and any initial magnitude ≥2 directly, because H(q_i−1)/A is positive and the next integer is nonzero. Thus in all cases the nonzeros are isolated units.

Fix one word as reference and take quotients of all words against it. Subtracting two quotients gives the quotient of their difference. At each coordinate the range therefore consists of one integer or two consecutive integers. Two adjacent coordinates cannot both vary. Indeed a pair differing at the first must agree at the second, and a word changing the second would have to agree with both at the first. Subtract the coordinate minima, leaving bits at varying sites in 1,…,m−2. Their centers are at least two apart. Conversely every bit choice satisfying the digit bounds belongs to the fiber by the polynomial identity. At a varying center the two digits are 0 and H. At a shared buffer between centers two apart the variable part is A times the right bit minus B times the left bit. Only these buffers can couple choices.

#### S-ONE-008 · Exact list and exact total-conditioned list for B≥3

Put k=floor((m−1)/2). There are at most k varying sites. For B≥3 the width A+B of the shared buffer fits inside H. Use centers 1,3,…,2k−1 and superpose shifted copies of (A,H,−B) multiplied by freely chosen bits. Subtract the minimum at each position over all choices to keep the digits in range. This common translation preserves equality of the readings. Thus the largest list is exactly **2^k**. The sum of digits changes by A+H−B>0 per bit, so supplying it retains a single Hamming layer. The largest list with total is exactly **binomial(k,floor(k/2))**, by the same construction and monotonicity of central binomial coefficients. For a known design and unlimited enumeration the encoder can rank the true word within its fiber. These list sizes are exact minimum message alphabet sizes in the respective problems. Both have limiting side rate 1/2 bit per digit.

#### S-ONE-009 · The binary-base exception

For A=B=2 a shared buffer varies by 2(right−left). The two opposite differences cannot coexist in width three. Hence adjacent bits along a chain of centers spaced two apart obey a weak comparison in one direction. Either direction can be imposed independently by translating the buffer to allow differences 0,2 or −2,0. Isolated buffers admit the entire two-point range. Thus the comparison model is attainable.

For a chain of t bits the largest list is Fibonacci F_{t+2} with F₀=0,F₁=1. Counts ending in zero and one start at (1,1). Each step replaces one entry by their sum, leaving the other fixed. Keeping the larger entry gives sorted componentwise dominance by induction. Alternating directions realize it, the two-level case of 116/TWO-148 (TWO/REPORT.md lines 1873–1894, use D=5 and remove the scaling (2/5)^t).

A chain of length t occupies 2t+1 positions including its two end buffers. Different chains are disjoint and can abut. Write f(t)=F_{t+2}. For positive a,b with sum s, f(a)f(b)≤2F_{s+1}. Indeed the product equals F_{s+3}−F_{a+1}F_{b+1}, and F_{a+1}F_{b+1}≥F_s by addition (difference F_{a−1}F_{b−1}). Equality holds with a singleton. Three chains can therefore be replaced by one length a+b+c+1 with no loss. Apply the two-chain bound twice to get at most 4F_{a+b+c}, and F_{u+3}≥4F_u for u≥3. This keeps the same budget. With at most two chains left the answer follows.

- m=2k+1 gives **F_{k+2}**, since two chains total at most k−1 and 2F_k≤F_{k+2}.
- m=2k+2 for k≥1 gives **2F_{k+1}**, attained by lengths 1 and k−1 when k≥2, and one singleton for k=1. At m=2 the answer is one.

The rate is half the base-two logarithm of the golden ratio. Supplying the total leaves the rate unchanged since at most k+1 layers occur.

**Independent finite check.** The native menu lacks an opposite-signed positional fiber enumerator. The retained 115/ONE/signed.py decoder assumes the smaller height. Using its reading definitions, python3 -B opposite.py groups every word by exact readings and total, then combines total classes. opposite.txt verifies the list formulas for lengths from one through 10,7,6,6,5 at (2,2),(2,3),(3,3),(2,4),(3,4), respectively, including the B≥3 total formula. No native key, return or control_outcome applies.

### S-ONE-018 · Ordinary opposite readings have a third law

Keep the height H=AB−1 and the same forward reading. Now remove the alternating signs from G, as in 115R/R-TWO-016 (115/ONE-72, ONE/REPORT.md lines 867–872). For **all** 2≤A≤B the maximum list is P_t with t=max(0,m−2),

    P₀=1, P₁=1, P₂=2,     P_t=P_{t−2}+P_{t−3} for t≥3.

Thus the side rate is log₂ of the real root greater than one of r³=r+1, by comparison with multiples of r^t. This reverses the sign preference depending on what is measured. Alternating reverse signs allow a larger alphabet before the first collision when A≥3. At AB symbols with B≥3 they allow *more* ambiguity asymptotically than ordinary signs, since r<√2. At A=B=2 their √φ growth is smaller than r. Compare 007–009. Adding a digit total preserves each rate since only linearly many totals occur.

#### S-ONE-019 · Why a Boolean path appears

Now difference coefficients have the form

    d_i=A q_{i+1}−(AB+1)q_i+B q_{i−1}

by division by (z−A)(Bz−1). The quotient again occupies sites 1 through m−2. If M=max |q_i|>0, at its first occurrence the preceding magnitude is at most M−1. Thus H≥(A−1)(B−1)M+B. Since 2(A−1)(B−1)+B−H=(A−1)(B−2)+1>0, M=1. An isolated nonzero is impossible. Two opposite adjacent nonzeros are impossible by considering the second of them, where even the maximum compensating A leaves magnitude AB+1+B−A>H.

Subtract the coordinate minima across a fiber as in 007. Every varying site becomes a bit. Adjacent bits are comparable in the same direction throughout the fiber, since both 01 and 10 would give opposite adjacent differences. If a bit increases between two rows, one of its neighbors must also increase. Thus its value is an increasing function of its two neighbors on attained pairs. Extend to all pairs by assigning one on the upward closure of the pairs giving one. A nonconstant increasing Boolean function on two inputs is a projection, AND or OR. At an endpoint the bit copies its sole neighbor.

Fixed sites need no extra states in this upper bound. If some sites vary, replace each internal gap of fixed sites by repeated copies of the OR of the two flanking varying bits. Fill exterior fixed stretches with the nearest varying bit. This retains injection and comparability. Varying sites keep the support for every change since that support came from another varying site. At a filled site any change has support either in a copy or in an input of the OR. Now all sites vary and the local description applies. With no varying site the upper bound holds immediately.

#### S-ONE-020 · A two-vector induction and a simultaneous witness

Count prefixes by their last two bits (00,01,10,11). At most one middle type is possible. Complement labels for analysis when necessary and write the vector (a,b,0,d) as (a,b,d). Starting at length two with (1,0,1), impose the rule at the current right endpoint, append one bit and impose comparability on the new edge. The four vectors before the latter restriction for left projection, right projection, AND and OR are respectively

    (a,a,d,d), (a,0,0,b+d), (a,a,0,d), (a,0,d,b+d).

After deleting a middle type and normalizing orientation every vector is dominated by one of

    U=(a,a,d),     V=(b+d,d,a).

For the right projection with both middle entries zero choose the orientation of V. For AND choose U, and for OR choose V. For the left projection the other orientation (d,d,a) is covered by V. This componentwise comparison uses the same positive continuation principle as 116/TWO-3 and 116R/R-ONE-004, here with an analytic recurrence in place of the 46-row search.

At length three both choices give (1,1,1). If the two covering vectors are (X,Z,Y) and (Y,Y,Z) with X≥Y≥Z and Y+Z≥X, the next two are (Y+Z,Y,X) and (X,X,Y). Direct substitution gives the cover and preserves the inequalities. Final endpoint equality takes first plus last, maximized by the first vector. Its update is always V, with characteristic equation r³=r+1. The first totals at lengths 3,4,5 are 2,3,4, yielding 018. V is realized by OR followed by complementing the orientation, hence by alternating OR and AND in the original labels, with endpoints copying neighbors. This is a refinement of the weak comparison path in 010. Every internal peak must be exactly the maximum of its neighbors and each valley exactly the minimum.

To realize the count as one fiber, map these bit vectors through the displayed difference operator of 019 and subtract each coordinate minimum. For a difference of two rows a nonzero quotient entry has at least one matching neighbor and no opposite neighbor, so the output magnitude is at most H. At a zero entry the crude bound A+B suffices for B≥3. For A=B=2 a magnitude four would require both neighbors to change in the same direction while their middle bit stayed fixed, excluded by either AND or OR. Exterior coordinates have at most one contribution. Thus the translated words fit and share the same readings. For t=0,1 use one word.

Independent checks in ordinary.py and ordinary.txt group all words at (2,2),(2,3),(2,5),(3,3),(3,5) through lengths 10,7,6,6,5 and test the simultaneous witness through length 17 for each. oriented.py and oriented.txt enumerate the transfer cover through length 40. The initial monotone.py omitted adjacent comparability and admitted independently duplicated pairs, giving 2^floor(t/2). At t=4 its choices 1100 and 0011 have opposite adjacent differences and violate the digit bound. The corrected oriented transfer removes these crossings. The installed menu has no such opposite-reading fiber or Boolean path optimizer. No native key, return or control_outcome applies.

### S-ONE-024 · Every positive rational occurs, with its exact probability

For alternating signs let R be the ratio of the number of compatible suffixes changing the first digit to the number keeping the actual first digit. Use nested prefixes of an infinite uniform word and take the limiting ratio. Write α=A/D², p₋=c/(D²−A) as in 021. For positive coprime a,b let d(a,b) count single subtractions of the smaller from the larger until both equal one. Then

    Pr(R=0)=1−p₋,
    Pr(R=a/b)=p₋ (1−3α) b α^d(a,b).

The posterior on the actual digit is 1/(1+R). This gives both a rational support and the probability law under actual-word sampling. Compare the reachable rational posteriors of 116/TWO-40 and 116R/R-ONE-044. In that experiment the posterior comes from a Gaussian controller with its own two updates. Here the transformations arise from shared buffers of opposite-place histories.

#### Why it suffices to follow one parity

Take the actual word as reference in 007. Every nonzero quotient site must be centered on an extreme digit, with sign + at 0 and − at D−1. Potential flips that occur in any fiber member form a set with no adjacent sites by 007. Keeping only one parity of a valid quotient still gives a valid word: centers are separated from all opposite-parity flips, and every buffer takes contributions of only one parity. Conversely two separately valid choices on the two parities may be combined, because every chosen center belongs to that same nonadjacent set. Thus the two counts multiply for this fixed word. The factor from even sites cancels in first-digit odds. This is a counting factorization, not a statement of probabilistic independence between the two random counts.

A positive first flip needs X₀≤D−1−A and X₁=0, and the negative case is reflected. A failure to meet either starting condition forces R=0. Conditional on an eligible center of sign s, count the numbers of completions given toggle 0 or 1. For the next center of sign s′ the transfer matrix has row f, column g in {0,1} and entry

    [0 ≤ y − B s f + A s′ g < D],

where y is the shared buffer. A nonextreme next center keeps only column zero. By reflection set s=+. The only rank-two matrices are

    U = [[1,1],[0,1]],   V = [[1,0],[1,1]],   W = [[1,1],[1,0]].

For s′=+ the first two arise at B−A≤y<B and D−A≤y<D. For s′=− the third arises at B≤y<B+A. Each has probability α, including the chance of the prescribed center digit. All remaining matrices have rank one and set the ratio to zero or one, independent of further digits. Because the pairs of new digits are fresh and reflection preserves their law, the ratio settles after a finite number of steps almost surely, with tail (3α)^k after k tests. Right boundary truncation no longer matters once that happens.

Reading the matrices from right to left gives the updates r/(1+r), 1+r, 1/(1+r). Each takes positive r to a positive nonunit. An incoming zero gives zero or one. Thus conditional on positive odds the mass at one is 1−3α. Above one the only predecessor of a/b is (a−b)/b. Below one there are two predecessor contributions, a/(b−a) and (b−a)/a, including both when equal. Their denominator weights sum to b. Induction gives the stated formula. The positive probability itself is 021. The sum of b at depth j is 3^j, by adding the children (a+b,b),(a,a+b) and using symmetry. This checks normalization.

### S-ONE-025 · A rapidly convergent entropy calculation

Let F(a,b)=(a+b)ln(a+b)−a ln a−b ln b, with zero terms treated by continuity. Let S_j sum F over the positive pairs at subtractive depth j. The first-digit conditional entropy in bits has expectation E h₂(1/(1+R)) in the limit by bounded convergence. The whole per-digit loss is the same limit by the chain rule in 022 and Cesàro averaging. Symmetrizing the weights b and a gives

    h₋ ln 2 = p₋ (1−3α) Σ_{j≥0} α^j S_j / 2.

A direct cutoff wastes information. Apply the homogeneous concavity principle of 116/TWO-24 and 116R/R-ONE-026 to the new two-shear tree. Retain terms j<k and bound the remaining contribution in nats between

    p₋ α^k Σ_{j<k} S_j     and     p₋ α^k S_k/2.

Indeed a depth k+l pair is Mv for a length-k product M of U,V and a depth-l pair v. The sum of v over the latter level is 3^l(1,1). Hence the sum of F(Mv) lies between 3^l times the sum of F on the columns of M and 3^l F(M(1,1)), by concavity and homogeneity. Summing the column values over products gives twice Σ_{j<k} S_j: appending U and V on the right keeps the old columns once and adds the column sum twice. Summing the geometric tail yields the bounds.

**S-ONE-026.** At A=B=2 and k=14 this gives the outward interval in bits per digit

    0.138076655021238226 ≤ h₋ ≤ 0.138076655021241994.

farey.py builds rational log coefficients by integer addition on the tree and groups integer factors before evaluation. Duck 2.3.5 core 0.11.3 GEN5_LOG_EVALUATE at 192 bits used keys ONE_TREE_LOW, ONE_TREE_HIGH, ONE_LN_TWO with 135,209,1 terms, respectively. All COMPLETED with CERTIFIED_LOG_EVALUATION, control_outcome absent. For each key the .json, .submitted.json and .return.json files in this peer root preserve the task, bindings and full return. Run python3 -B read_native.py ONE_TREE_LOW ONE_TREE_HIGH ONE_LN_TWO to reproduce tree.txt by rational interval division. The finite log enclosures and the analytic tail estimate are separate steps.

**S-ONE-027.** Earlier independent check settle.py with settle.txt tracked first-digit alternatives against the last two quotient coordinates, merging reflected or proportional count arrays. Rank one makes the ratio independent of future continuations. With cap 10000 applied before expanding each layer, the unresolved prefix fractions at (2,2) were 177147/34359738368 for alternating length 25 and 97011/4194304 for ordinary length 16. These stops reflect the computation cap. The alternating reduction 024 replaces this enumeration. Sections 032–033 establish the ordinary support and separate its distribution from the alternating law.

### S-ONE-032 · Same rational support, different probability law

For ordinary signs, the posterior odds of 024 again settle almost surely and every positive rational occurs. The probability now depends on more than the denominator and subtraction depth.

Use 019. The last two quotient coordinates range over o=(0,0), p=(0,1), h=(1,1), z=(1,0), q=(0,−1), g=(−1,−1), w=(−1,0). A row of counts advances on actual digit x by sending (u,v) to (v,k) when

    0 ≤ x+B u−(D+1)v+A k < D,

with no opposite neighbors and no isolated nonzero v. Only terminal o is admitted. A block of four actual digits 0,D−1,0,D−1 forces its two middle quotient values to be zero. Indeed a positive center requires a positive actual digit and a negative center requires an actual digit below D−1. Nonzero interior values in that block would have no supporting neighbor. Counts factor at this forced pair. The probability of missing this block over l disjoint trials is (1−D^−4)^l, giving almost sure finite settling.

For a positive change, the first two eligible digits leave candidate and unchanged rows (h,o+q), where a symbol now denotes a unit row. This follows directly from 021 and X₁≥D−A+1. After the three digits

    D−B+1, D−A−B, D−A+1

the rows become (o+q,h+o+q), so the suffix odds r become 1/(1+r). To check: the first digit sends h to h+z and o+q to o+q with possibly p. The second sends the former to o+q, and the latter to o+p with possibly q and g. The last sends o to o+q, p to h, and q and g to zero.

Any suffix beginning with zero kills h, giving initial odds zero. A further three-digit prefix gives one. Reciprocation also preserves positive probability. In a finite fiber with two first-symbol classes, the class with alternate-to-actual ratio r has size 1/r times that of the reciprocal class for r≠1. Hence Pr(R=1/r)=r Pr(R=r). The identity passes to the limit by eventual equality. Positive and negative starts have reflected laws, and the positive-start eligibility event uses only the first two digits. Thus any positive ratio occurring can be used again as the suffix ratio from (h,o+q). For a/b<1 take predecessor (b−a)/a, of smaller numerator-plus-denominator sum, then use the three digits. For ratios above one reciprocate. This constructs the full support for every base pair.

**S-ONE-033 · Separating example.** At A=B=5 the odds 3 and 3/2 have equal subtraction depth two. The rule of 024 would force Pr(R=3)=Pr(R=3/2)/2. After 12 digits the settled counts for those two odds are 311109877760 and 8772230840320 out of 59604644775390625. Only 2111397833120 remain unsettled. Even giving the entire remainder to odds three leaves the left side strictly smaller. Thus no law proportional to the denominator at each depth works here.

The check uses ordinary_support.py and ordinary_support.txt via settle.py and language.py. The latter's exploratory word search distinguished an exact return to the same pair of rows from a change of carry labels. The three-digit formula was also checked on 2≤A≤15, A≤B≤23. In settle.py the tracked fraction is the actual-class posterior 1/(1+R), hence 1/4 and 2/5. Each matrix is indexed by the last two quotient values and the first change (−1,0,+1). A common factor and simultaneous sign reflection preserve the posterior. Equal proportional columns across terminal states settle it irrespective of the remaining suffix. No native quotient transfer operation, key or control_outcome applies.

### S-ONE-049 · Reversing the rationality signature

The posterior experiment in 116/TWO-68–76, reviewed at 116R/R-ONE-051–059, concentrates most sharply at rational interior points. A second limiting experiment now comes from the opposite readings of 115R/R-TWO-017 and the new law 024. Here rationals are the **thinnest** points, and the thickest points have eventually alternating paths. Both statements have exact tests. The conditioning is important. Run 116 conditions on nonreset steps of the Gaussian posterior. Here we condition a positive first-digit ambiguity on its subtractive Euclidean depth.

Put x=R/(1+R)=a/(a+b), the posterior probability of changing the actual first digit. At fixed depth j the probability of a/b is b/3^j by 024. This law is independent of both bases. Equivalently use a symmetric probability ν_j with weights (a+b)/(2·3^j) and tilt it by 2(1−x). Write ν and μ=2(1−x)ν for their limits. They also describe conditioning on depth at least j as j tends to infinity, by mixing later levels.

Start from endpoints 0/1 and 1/1. At each step divide an interval at the fraction whose numerator and denominator are the respective sums of those of its endpoints. For a depth-k interval [a/p,b/q] in this Stern–Brocot partition,

    ν([a/p,b/q])=(p+q)/(2·3^k),
    μ([a/p,b/q])=(p−a+q−b)/3^k.

Indeed the interval maps in x are x/(1+x) and 1/(2−x), induced by the two shears in 025. Composing on the right replaces one column by the sum. The mediants are exactly the fixed-depth fractions, and summing either column weight across a further level multiplies it by three. Neighbor determinant one gives length 1/(pq) and the maximum length is at most 1/(k+1). Masses are consistent and positive. Their maxima tend to zero since p+q≤F_{k+3}. This establishes weak convergence, no atoms and full support. Rational intervals have explicitly computable probabilities by finite subtraction. In the tilted law they are triadic rationals, compared with the quadratic values of 116/TWO-76.

#### S-ONE-050 · An exact denominator detector

For the radius-h neighborhood B_h(x) inside [0,1],

    lim_{h↓0} h ln μ(B_h(x)) = −ln(3)/q² at x=p/q in lowest terms,
                             = 0 at every irrational x.

The same formula holds for ν. Once a rational is an endpoint, following either available adjacent side for j more steps gives a neighbor of denominator b+jq, distance 1/[q(b+jq)] and mass between a positive constant times 3^−j and a constant times (1+j)3^−j by 049. Sandwiching by consecutive distances gives the formula, including at the endpoints. At an irrational choose the first nested interval of length ≤h, at depth k. Its mass is at least 3^−k/2. The parent denominators u,v both tend to infinity, since a bounded one would eventually persist and give a rational endpoint. Also u+v≥k+1. Thus hk≤k/(uv) tends to zero.

#### S-ONE-051 · Which points are thickest?

Put φ=(1+√5)/2 and

    α⋆=ln(3/φ)/(2 ln φ).

Uniformly in x, μ(B_h(x))=O(h^α⋆). It is Θ(h^α⋆) exactly when the two interval choices eventually alternate forever. It is little-o at every other point. Both claims hold also for ν.

The Euclidean operator norm of either shear is φ and that of either square is 1+√2<φ², by the two-by-two Gram matrices. Thus all depth-k intervals have denominators O(φ^k) and length at least c₀ φ^(−2k) for an absolute c₀>0. Choose k so this lower bound is comparable to and at least 2h. The ball meets at most two intervals up to endpoints, giving the bound by 049. Along any irrational path with infinitely many repetitions the norm divided by φ^k tends to zero by selecting disjoint equal pairs. To include neighboring intervals, first fix a prefix of length l on that path. For small h the whole ball is inside this prefix. Every deeper descendant has numerator and denominator bounds with the additional common factor ||M_l||/φ^l where M_l is the prefix product. Let l tend to infinity to obtain little-o. Rationals are covered by 050. On an eventually alternating path the alternating pair product has eigenvalues φ² and φ^−2 with positive leading vector. Both denominators grow comparably to φ^k. A contained interval at comparable length therefore gives the matching lower bound. The tilted density stays positive at the interior point. These paths are images of the two alternating fixed points under finite prefix maps.

This is an observer-dependent change in the rationality test. The 116/TWO-71,73,74 result uses overlapping maps and a different sampling law. Merely knowing that both finite posteriors attain rational values, as in 024 and 032, cannot determine which limiting rule applies.

#### S-ONE-052 · Exact local dimension from the entropy series

Write H(x)=−x ln x−(1−x)ln(1−x), H∞=∫H dν. Both limits in 049 are singular continuous and have common almost sure local dimension

    δ=3 ln(3)/(4 H∞)−1/2.

Here is a derivation including the passage from intervals to balls. Sample an infinite path under ν, and let X_k=p/(p+q) for its depth-k denominators. From 049 the next X is f₀(x)=x/(1+x) with probability (1+x)/3, or f₁(x)=1/(2−x) with probability (2−x)/3. The law starting at 1/2 is ν_k, since the probabilities telescope to denominator weights. Its Markov averaging operator P contracts Lipschitz seminorm by at most 2/3. In the derivative, the map terms cost at most [1/(1+x)+1/(2−x)]/3≤1/2 and the weight derivative costs at most |f₁−f₀|/3≤1/6. The same bound follows by approximation for Lipschitz functions. Thus ν is stationary by weak convergence and continuity.

The conditional expected increment of ln(p+q) is

    g(x)=[(1+x)ln(1+x)+(2−x)ln(2−x)]/3.

The increments are bounded. Their sums minus conditional means divided by k tend to zero almost surely by the bounded martingale inequality. Since g is Lipschitz, u=Σ_{j≥0} P^j(g−∫g dν) converges uniformly by contraction. Write g−∫g dν=u−Pu and telescope along the chain, again leaving bounded martingale differences. Consequently ln(p+q)/k→λ=∫g dν almost surely. Direct substitution gives PH=H/3+g, hence λ=2 H∞/3.

The ratio of the two denominators never exceeds k+1 in either direction, by the additive updates. The containing interval therefore has log length −2λk+o(k) and log mass −(ln 3−λ)k+o(k). For the inner distance to its nearest endpoint the same log length holds. The chance the next l choices are all identical is at most 2(2/3)^l conditionally, so almost surely a turn occurs within o(k) further steps by summability for l=ceil(εk). The resulting subinterval avoids both original endpoints. Their distances from it are bounded below by the reciprocal of products of denominators by integer cross multiplication, giving the required exponent. Sandwich balls by the nested intervals using these two distances, at depths (1±ε)|ln h|/(2λ) rounded to integers. Let ε decrease to zero. This gives δ=(ln 3−λ)/(2λ), and μ has the same dimension by its continuous positive interior density relative to ν.

For clarity, this local exponent gives the dimension of the measure, defined as the infimum over sets of full measure. Restrict to the sets where the radius bounds h^(δ+ε)≤ν(B_h)≤h^(δ−ε) hold below a fixed threshold. A maximal disjoint equal-radius packing gives the upper bound δ+ε by the lower mass estimate. The upper mass estimate forces dimension at least δ−ε on every positive-mass such restriction by summing over a cover centered there. Take the union over thresholds and then ε↓0. Since λ≥ln(3/2)>ln(3)/3 by convexity, δ<1 and the measures are singular.

#### S-ONE-053 · Numerical dimension and the limiting information

The column estimate of 025 applies to every later level separately. It gives

    Σ_{j<k} S_j / 3^k ≤ H∞ ≤ S_k / (2·3^k).

In particular the limit of the conditional ambiguity entropy in nats at high depth is precisely the quantity fixing the spatial dimension. At k=14 the certified outward bounds are

    0.619878002773 ≤ H∞ ≤ 0.619878019581,
    0.413252001848 ≤ λ ≤ 0.413252013054,
    0.829227994016 ≤ δ ≤ 0.829228030057.

Duck 2.3.5 core 0.11.3 GEN5_LOG_EVALUATE, 192 bits. ONE_DIM_LO, ONE_DIM_HI and ONE_LN_THREE returned COMPLETED, CERTIFIED_LOG_EVALUATION with absent control_outcome. dim.py uses farey.py to assemble the 134,206,1 terms respectively. Each key has .json, .submitted.json, .return.json. dimcheck.py and read_native.py use rational endpoints with outward division, recorded in dimcheck.txt. The arithmetic shares the tree in 025 and is separate from the Gaussian experiment.

## Part II · From two posteriors to an exact recovery theorem

### S-ONE-054 · One matrix entry changes the posterior experiment

Report the two first-digit probabilities in decreasing order. This removes the dependence on which of the two digits happened to be sampled. On the positive-odds event the observer can read the sorted pair and the depth from the fiber alone, since interchanging the two counts leaves subtractive depth invariant. Put y=max(x,1−x), r=y/(1−y). Both the symmetric and the tilted laws of 049 fold to the same law, since the two reflected tilt factors average to one. This is a law on the very same interval [1/2,1] as the surviving Gaussian experiment of 116/TWO-68. Write

    A_t = [[1,t],[1,0]],    B = [[1,1],[0,1]],    S(v)=v₁+v₂.

Here the letters are matrices, independent of the base notation in 007. Applied to a sorted pair v these send its ratio to 1+t/r and r+1. The two children in 024 add the counts, keeping either the larger or the smaller count in second position after sorting. These are A₁ and B. Starting at (1,1) the mass of a length-k chronological string with product W (latest letter on the left) is S(W(1,1)ᵀ)/(2·3^k). Indeed each step selects D with probability S(Dv)/(3S(v)), by the symmetric weights of 049. At the initial tie both choices give the same result and their probabilities add. The mean matrix A₁+B has right eigenvector u=(2,1)ᵀ at 3, left eigenvector S and other eigenvalue zero. Summing over one or more earlier letters thus gives the stationary block law in the first row below.

| experiment | stationary block probability | images in y |
|---|---|---|
| folded opposite readings | S(Wu)/(3^k S(u)) | A₁ gives [1/2,2/3], B gives [2/3,1] |
| Gaussian, stationary tilt of 116/TWO-91 | 2^a ℓWU/(λ^k ℓU) | A₂ gives [1/2,3/4], B gives [2/3,1] |

Here a counts occurrences of A₂, λ=2+√11, ℓ=(2,λ−3), and U=(λ−1,2)ᵀ/(λ+3). The second row changes both the matrix entry and the letter multiplicity. Its tilt is bounded above and away from zero. In the first row the latest letter is recoverable almost surely because the shared endpoint has zero mass. In the second row it has strictly positive remaining entropy by the nineteen-letter lower bound of 116/TWO-92.

There is also a direct survival interpretation for the first row. Condition on an eligible initial center in 024 and k successive rank-two transfers. They are then independent uniform choices of U,V,W in that section's notation. With terminal odds one the output law is exactly b/3^k at a/b by the same predecessor induction as in 024. An arbitrary terminal ratio gives the same limit. In x the maps are x/(1+x), 1/(2−x), and (1−x)/(2−x). The third is the first composed with input reflection. Reflection interchanges the other two maps by conjugation, so the image of the full terminal interval is always a depth-k interval of 049, diameter at most 1/(k+1). This coupling distinguishes survival conditioning from conditioning on a specific depth while identifying their common limit.

### S-ONE-055 · Resolving a dimension gap by predicting the incoming letter

Use the exact-dimensional identity d=(h−H)/χ of 116/TWO-91 and the retained certified endpoints of 116/TWO-92, reviewed in 116R/R-THREE-095 and R-THREE-112. Here h is forward letter entropy, H incoming letter entropy given the current point, and χ mean negative log absolute derivative. The old H upper endpoint 0.01123551828769 left the dimension of 053 inside the Gaussian bracket. We only need a good prediction rule on the overlap. Each exact point supplies at least the information in its bin. For joint bin masses a,b of the two incoming letters and any assigned probabilities t,1−t, the contribution of that bin to conditional entropy is bounded above by

    a ln(1/t)+b ln(1/(1−t)).

Minimizing in t gives the bin entropy. Thus even an imperfect predictor yields a rigorous one-sided bound using just upper mass endpoints and a small reused set of logs.

In r coordinates divide [2,3] into 16384 equal bins. Outside it the letter is determined. Use the vector distribution V(r) of 116/TWO-76 with total U. The two terms below are the two incoming cumulative vectors, to be multiplied on the left by ℓ/(ℓU) to obtain stationary probabilities.

    V(r) = (2/λ) A₂ [U−V(2/(r−1))] + (1/λ) B V(r−1),   r>1.

Use V=0 for r≤1 and the retained solution at r=2. For r>3 substitute U−V(r)=λ^(−n) B^n [U−V(r−n)] with n=ceil(r−3). For n≥50 each omitted coordinate lies between zero and (n+1)/5^n < 10^(−24). The recurrence uses rational arguments and caches reduced pairs. The installed menu lacks this projective distribution transfer. The independent interval implementation overlap.py imports the retained quadratic constants through pairbase.py and 116/TWO/{dimprobe,distribution}.py. SAMcalc 3.1.0 TernaryBall at 70 trits supplies their enclosures. Integer endpoint operations round outwards at scale 10^24. On differencing consecutive cumulative values the sum of both branch interval widths over all bins is 987001 scale units. For the smaller upper mass assign t=j²/8192, 1≤j≤64, choosing the nearest integer to the square root of 8192 times its share of the two upper masses and clipping at one. The other letter gets 1−t. Zero-total bins can be dropped.

The 69 grouped prime log terms from farey.py give

    H < 0.009897325003566 nats,
    d ≥ (0.55634044766590 − 0.009897325003566)/0.65860280479957 > 0.82970057.

Replay with python3 -B overlap.py 16384, then compare the worksheet with ONE_OVERLAP_16384.json. Duck 2.3.5 core 0.11.3 GEN5_LOG_EVALUATE at 192 bits returned COMPLETED, CERTIFIED_LOG_EVALUATION, control_outcome absent. See the matching .submitted.json and .return.json, overlap.txt, separate.py and separate.txt. The generic worksheet purpose inherited from farey.py mentions alternating readings. Its actual operands here are the Gaussian side of this comparison. **S-ONE-057.** The floating mesh survey overlap_probe.py and overlap_probe.txt guided resolution selection only.

### S-ONE-056 · Two full-support laws are mutually singular

The folded dimension stays at δ of 053. Away from the midpoint the folded symmetric measure is twice the original on the upper half, and there is no midpoint atom. Consequently

    δ ≤ 0.829228030057 < 0.82970057 < d.

Take a full folded-measure set of Hausdorff dimension at most 0.8293 using the packing argument in 052. Every positive Gaussian-measure set has dimension at least d by the mass bound in 116/TWO-91. Thus the first set has Gaussian measure zero, also after undoing the bounded Gaussian tilt. The same separation holds under any bi-Lipschitz change of the probability coordinate. This is a distinction at arbitrarily fine resolution. Every interval with nonempty interior still has positive probability under both laws. A rational-point comparison alone, as in 049–050, would concern a countable set null under both.

### S-ONE-058 · What the two entropy calculations leave between them

The last question of 116/TWO-93 (116/TWO/REPORT.md line 1273, review 116R/R-THREE-191,202) asks whether the lower and upper calculations of 116/TWO-92 converge together. Here is an exact description of the difference. One observer sees a real probability. The other also knows a direction modulo powers of two. In this experiment the real probability already supplies over 95.7% of the entropy of a growing integer lattice, even at a specified finite precision. The quantitative bound comes first in 060. The equality argument in 062–066 strengthens it to full asymptotic visibility and almost sure recovery of the limiting direction.

Use the stationary Gaussian experiment of 054 throughout. Number the letters from newest to oldest as D₁,D₂,… in {A₂,B}. Let Y be the current probability y, T_n the raw matrix D₁⋯D_n, W_n its primitive integral representative obtained by dividing by the positive gcd, and Λ_n=W_n ℤ². Use natural logarithms and write Ent for Shannon entropy, I for mutual information. Put

    H = Ent(D₁ | Y),    H_j = Ent(D₁ | W_j),    H⋆ = lim H_j.

The lower certificates of 116/TWO-92 use H_j. Given a word the entering-point distribution is reweighted from stationarity by a factor proportional to ℓT_n v/(ℓv), v=(y,1−y)ᵀ at that earlier time, by telescoping. Thus the conditional law of the entering point and of Y depends only on W_n. In particular the word and Y are conditionally independent given W_n. Extending a word by one older letter similarly has conditional probabilities depending only on W_n, by 054. So H_j is increasing by data processing and at most H.

Write Dⁿ for the n letters. Conditional on Y, older letters are read by reversing a stationary Markov process. Given a letter and its outgoing point one recovers the entering point by inversion. Consequently Ent(Dⁿ|Y)=nH. Given W_n and the first i letters one recovers the primitive remaining product by cancellation. Conversely those letters and that product recover W_n. The conditional distribution of a newer string given the entire older word depends only on the older primitive product, again by the block formula. Chain rule therefore gives Ent(Dⁿ|W_n)=Σ_{j=1}^n H_j. Subtraction yields the exact identity

    Ent(W_n | Y) = nH − Σ_{j=1}^n H_j.

#### Only logarithmically many extra nats for a basis

Write |det W_n|=2^e, 0≤e≤n, and M for its maximum column sum. Let I(W_n) be the image of [1/2,1]. The row S W_n=(c,d) has d/c≤n+2, by the updates in 116/TWO-70. Hence every point in the image comes from a normalized vector whose output sum is between M/(2(n+2)) and M. In particular

    2^e/(2 M²) ≤ |I(W_n)| ≤ 2(n+2)² 2^e/M².

For fixed Λ_n and dyadic class of M, any two candidates W,W′ have the same determinant magnitude and W⁻¹W′ is integral unimodular. Each normalized column of W differs in probability coordinate from Y by at most O((n+2)² 2^e/M²). Indeed both column sums are at least M/(n+2) by d/c≥min(1,2/(n+2)) after the updates, and their normalized separation is 2^e/(cd). The same holds for W′. Cramer's rule now bounds each entry of W⁻¹W′ by O((n+2)²), since each numerator is a product of two column sums times their normalized separation. There are only polynomially many such matrices. There are O(n) dyadic classes since M≤2^n. Therefore

    0 ≤ nH − Σ H_j − Ent(Λ_n | Y) = Ent(W_n | Λ_n,Y) = O(log(n+1)),
    γ := lim Ent(Λ_n | Y)/n = H − H⋆ ∈ [0,0.005952331421546).

This uses 055 and H₁₉≥0.00394499358202. For the alternating experiment of 054 the products are unimodular, the lattice is constant and the latest letter is already determined by the point.

### S-ONE-059 · A sharp list rate at any observation precision

Supply Q_n=floor(2^k Y) at k=floor(β n/ln 2) bits, β≥0 fixed. Under stationary sampling, the sharp exponential rate for listing the primitive product is

    R(β) = h − H⋆ − d min(β,χ).

A list of size exp(n(R+ε)) can succeed with probability tending to one. Lists of size at most exp(n(R−ε)) have success tending to zero. At β≥χ the same conclusions hold for Λ_n, with rate γ. Exact Y also gives rate γ for either target. These are limits in probability for typical observations and histories. Enumeration cost is separate. Given a finite bin one may enumerate all words and obtain the bin mass for each by pulling the bin back under its product and integrating its linear weight using 055.

Here are details of the information limits. For discrete X write J(X|Z)=−ln Pr(X|Z) evaluated at the sample, and omit Z for the marginal. We have

    J(Dⁿ)/n → h,    J(Dⁿ|Y)/n → H,    J(W_n)/n → h−H⋆.

For the first, the likelihood of a given block conditional on an entering point differs from its marginal by factors between C⁻¹/(n+2) and C by the row bound and positivity of ℓ,U. Apply the ergodic theorem to the forward log probabilities. For the second use the reverse probabilities as in 058. Ergodicity follows from 116/TWO-91, where a gap of length j inserts (2A₂+B)^j/λ^j tending to a rank-one matrix. The mean of the third expression converges by 058 and the first limit, whose variables are bounded by a constant because all forward probabilities are uniformly positive. For the upper limit split the word into blocks of fixed length b. Each specified primitive block has conditional probability at least its marginal divided by C(b+2) for any entering point. The full product is determined by those primitive blocks. Thus almost surely

    limsup J(W_n)/n ≤ [Ent(W_b)+ln(C(b+2))]/b

by the ergodic theorem on the b-step shift (mixing), with a bounded end cost for fixed b. Send b to infinity. The normalized variables are uniformly bounded and have the matching mean limit, so convergence holds in L¹. The other two limits also hold in L¹ by boundedness or stationary integrable averaging. Conditional independence in 058 gives J(W_n|Y)=J(W_n)+J(Dⁿ|Y)−J(Dⁿ).

For β≤χ, J(Q_n)/n→βd in probability and mean by exact dimension. Indeed a bin is contained in the ball of one bin width. The mass of that ball is at most the three neighboring masses including the bin, and the expected ratio of this sum to the occupied mass is at most three. Also J(Q_n|W_n)/n→0 because |I(W_n)|=exp(−χn+o(n)) almost surely by 116/TWO-91, so only exp(o(n)) bins can occur on typical products. The support count gives the entropy bound after averaging, using O(n) log count everywhere. For mean convergence of normalized information on any alphabet of size ≤exp(Cn), the probability of information exceeding Cn+t is ≤exp(−t), also conditionally. Now use J(W_n|Q_n)=J(W_n)−J(Q_n)+J(Q_n|W_n).

For β>χ, conditional entropy lies between the exact-Y and β=χ bounds, which already agree to o(n). To transfer convergence of information, for nested data Z finer than Z′ one has E exp(J(X|Z)−J(X|Z′))≤1 by summing conditional probabilities. The positive part of this difference has mean at most one. Thus a mean entropy difference o(n) gives an L¹ difference o(n) of the information values.

Finally at β=χ restrict to products with |I|≥exp(−n(χ+ε)). In the basis count of 058 a bin now replaces a point. The extra separation gives at most O((n+2)² exp(nε)) per matrix entry by the interval bound. The discarded mass tends to zero and costs at most n ln 2 in conditional entropy per discarded case, plus a binary flag. Let ε decrease to zero. This gives Ent(W_n|Λ_n,Q_n)=o(n), hence the same information limit for the lattice. Finer bins and exact Y inherit the estimate. To translate information convergence to lists, keep every candidate with probability at least exp(−n(R+ε)). Conversely candidates below exp(−n(R−ε/2)) in a list of the smaller size contribute at most exp(−nε/2), while all other candidates together have vanishing probability.

### S-ONE-060 · How much integer information is visible?

Before seeing Y the lattice has entropy at least 0.14n−O(1) nats. Thus at precision β≥χ, and for exact Y,

    liminf I(Λ_n;Q_n) / Ent(Λ_n) ≥ 1−0.005952331421546/0.14 > 0.957.

This is an intermediate bound for the stationary product with n known. By 062 the limiting fraction is one. To see why the denominator is large, choose any integral vector ξ with at least one odd entry. For an integral nonsingular matrix T put

    b(T,ξ) = v₂(det T) − 2 min_i v₂((adj T · ξ)_i),

where v₂ counts factors of two, with infinity at zero. Multiplying T by a scalar leaves b unchanged. To evaluate b(TT′,ξ), first take b(T,ξ), then add b(T′,ξ′) where ξ′ is adj T · ξ stripped of its common power of two. This follows from the product identity for adjugates. For primitive W, |det W|=2^e, one always has −e≤b≤e since W adj W · ξ has common valuation exactly e. For ξ belonging to Wℤ² one has b=−e.

We give two uniform exponential estimates. For each pair below and every fixed direction ξ,

    E[t^(−b(T_n,ξ))] ≤ C ρ^n,
    (t,ρ) = (101/100,0.99584) or (5/4,0.952).

For the first pair b≤e gives Pr(e≤0.416n)≤C(ρ t^0.416)^n with base strictly below one by ln(1+x)<x and ln(1−x)<−x. In particular e≥0.416n eventually almost surely and E e≥0.416n−O(1). For any fixed candidate lattice of index 2^e take ξ to be one of its vectors with an odd entry, which exists by primitivity. The second pair gives

    Pr(Λ_n equals this lattice) ≤ C (0.952)^n (5/4)^(−e).

Take negative log and average. Since −ln(0.952)>0.048 and ln(5/4)≥2/9 by integrating 1/x or convexity, the entropy lower bound follows.

#### Exact finite verification of the exponential estimates

The two coordinates of a positive function f on directions modulo m=4096 are indexed by the hidden matrix row. A direction has representative (1,i) for 0≤i<m or (2(i−m),1) for m≤i<3m/2. Normalize by an odd unit. For ξ=(a,c), B gives b=0 and next direction (a−c,c). For A₂ use (2c,a−c), up to overall sign. Unless both entries of ξ are odd, b=1 and this determines a single direction. When both are odd, b=−1 and the next direction is (c,(a−c)/2). The division leaves two possible residues for its normalized second entry differing by m/2.

Let f_A be the coordinatewise maximum of f over those one or two successors, f_B its value at the B successor, and h_A the indicated ±1. Test pointwise

    K_t f = 2 t^(−h_A) A₂ f_A + B f_B ≤ (53166/10000) ρ f.

Since 53166/10000<λ, this implies the exponential bounds. Indeed the sum of weighted matrix products acting on U, with scalar factors t^(−b), is bounded by iteration starting with U≤C f. The successor rule majorizes every exact lift by positivity. Multiply by ℓ/(λ^n ℓU) as in 054.

For reproducibility start f=(4300000000000,2000000000000) everywhere. Update 90 times by K_t, multiplying all coordinates by 10^13 divided by their global maximum and rounding each down. Only the positive final vector and the one-step inequality matter. Integer comparison gives maximum ratios (K_t f)_i/((53166/10000) f_i) bounded above respectively by 0.9958351 and 0.9518644. See cone_cert.py, cone_cert.txt, act and key in cone_probe.py. The installed menu has no such direction recursion. This is an independent finite integer certificate. No logarithm engine is needed for these elementary inequalities. **S-ONE-074.** The pilot lattice_probe.py used the retained push in 116/TWO/words.py and explicit product enumeration. Its floating bounds through 19 and cone_probe.txt motivated the shorter local test without entering the certificate.

### S-ONE-061 · The missing coordinate is a limiting direction

A primitive W of determinant magnitude 2^e generates a lattice specified by a single direction modulo 2^e. Indeed choose a column with an odd coordinate. Any vector with determinant against that column divisible by 2^e is its multiple modulo 2^e, by solving at the odd coordinate. This describes a subgroup of index 2^e containing both columns, hence exactly the lattice. At e=0 use the trivial direction.

As one older letter is appended, B preserves the lattice. For A₂ the raw sublattice has index two in the previous lattice. If the product stays primitive the exponent rises by one. Otherwise division by two makes it primitive and the new lattice contains the old one with index two. These are the only cases since A₂ has determinant −2. Therefore the direction either extends by one bit or is truncated by one bit. Since e_n→∞ by 060, each finite prefix stabilizes almost surely. Write Ξ for the compatible family of limiting directions modulo all powers of two.

For later use we need the fraction of the current direction liable to future erasure. It tends to zero in mean. Here is an elementary argument. The exponent e(T) is subadditive under multiplication since the primitive representatives can gain a common factor. Thus E e_n/n tends to its infimum v by splitting into fixed blocks. The ergodic theorem on those blocks gives limsup e_n/n≤v almost surely, hence convergence in L¹ by boundedness and convergence of means. In particular v≥0.416. On [n,4n] use a finite grid of step at most εn and |e_{j+1}−e_j|≤1 to get uniform convergence of (e_j−vj)/n to zero in probability as ε decreases. Beyond 4n the eventual bound of 060 exceeds n. Thus e_n−min_{j≥n} e_j=o(n) in mean. To specify Λ_n given Ξ transmit e_n, this deficit, and the erased suffix, which costs at most one extra bit beyond its length for the three initial directions. Consequently

    Ent(Λ_n | Ξ)=o(n),     Ent(W_n | Y,Ξ)=o(n)

by 058.

The direction updates invertibly under the incoming letter. For B this follows from its integral inverse. For A₂ and its adjugate, apply the matrix to a primitive direction, normalize by at most one factor of two, and read each k-bit output from k+1 input bits. The compositions multiply by a scalar and restore the direction. Equivariance follows by taking limits of columns of older products with an odd entry, normalizing after the new letter. These columns still specify the transformed direction to within at most one lost bit, by the determinant condition. Hence the pair (Y,Ξ) is a stationary Markov state with invertible letter updates, since future letters are sampled using Y alone.

Put H′=Ent(D₁|Y,Ξ). Reversal gives Ent(Dⁿ|Y,Ξ)=nH′. The earlier pair is reweighted by the same telescoping factor as in 058 and its image under the word depends only on W_n. Hence Ent(Dⁿ|W_n,Y,Ξ)=Σ H_j. Subtract, divide by n and use the preceding sublinear estimate to get

    H⋆ = Ent(D₁ | Y,Ξ),      γ = I(D₁;Ξ | Y).

In particular the two bounds of 116/TWO-92 converge together **if and only if Ξ is almost surely a measurable function of Y**. Indeed γ=0 implies conditional independence of every Dⁿ from Ξ given Y by the two reversal identities. Pass to the sigma field of all past letters, which contains Ξ. The conditional probability of each prefix event then equals its indicator. The converse follows immediately. This reduces the proposed equality to an exact recovery question. Sections 062–066 settle this question by establishing γ=0.

### S-ONE-062 · The two bounds converge to the same number

In fact the missing rate vanishes. For the stationary Gaussian experiment,

    H_j ↑ H,      γ=0,      d=(h−lim H_j)/χ.

This answers the convergence question of 116/TWO-93. Together with 061 it says that the limiting direction modulo all powers of two is almost surely determined by the real probability. Individual past letters still have positive uncertainty even given that probability. The result concerns the product after all exact proportionalities have been identified. **S-ONE-075.** The convergence speed for H_j and efficient decoding at critical precision remain open. The finite approximation of 072 addresses a different error.

Here is a self-contained entropy argument. A persistent surplus of distinct products would give many pairs of close maps with different displacements at fine scales. Their output distributions have already used up their information about the product at the scale of its image. So at finer scales such displacements have to act almost as symmetries. Repeating even a small displacement would force essentially full entropy across a long block of scales. The exact dimension below one rules this out once we have a lower bound at all other blocks.

#### Setup

Let m be the stationary law of Y on [1/2,1], atomless and exact-dimensional with 0<d<1 by 116/TWO-69,91–92. Let W=W_n, f_W its probability map and P_W the conditional law of Y given W. It is the image by f_W of m weighted at the entering probability x by

    g_W(x) = [ℓWv(x)/(ℓv(x))] · [ℓU/(ℓWU)],    v(x)=(x,1−x)ᵀ.

This follows from 054 by telescoping, also for each individual word. These weights are uniformly bounded above by positivity of U and ℓ. Write w_W for the length of the image and put b=χ/ln 2. Then −log₂ w_W=bn+o(n) almost surely. With t=2x−1,

    f_W(x) = a + (a′−a) r t/(1−t+r t),
    a=f_W(1/2),   a′=f_W(1),   r=2c/(c+d₀),   (c,d₀)=S W.

In particular 0<r≤2. The parameter r is bounded away from zero except on sets of arbitrarily small probability uniformly in n. Indeed d₀/c is at most two just after right multiplication by A₂ and increases by one at B. The probability that the oldest l letters are all B is O((l+1)λ^(−l)) by 054. This use of typical products will be separate from a uniform estimate valid even for small r.

For a fixed shift θ let Q_j(x)=floor(2^j(x+θ)). These partitions are nested. When averaging a shift choose it uniformly in [0,1), independently of all samples, and always compute entropies for the specified shift before averaging. The entropy estimates of 059 hold uniformly under shifts. In particular for any fixed ε>0, k₀=ceil((b+ε)n), and any fixed integer L,

    I(W;Y)−I(W;Q_{k₀−L}(Y))=o(n).

Indeed at floor(bn) the proof uses only the bin width, the three-neighbor bound and the image length. Finer bins inherit the estimate. Also Ent(Q_j(Y))=jd ln 2+o(j) uniformly, by that same neighbor estimate.

#### S-ONE-063 · A uniform lower bound for block entropies

For a law P let E_{k,l}(P) be its entropy at Q_k conditional on Q_{k−l}, divided by l ln 2. This is between zero and one. For every η>0 and all sufficiently large fixed l,

    E_{k,l}(P_W) ≥ d−η    whenever |f_W′(1/2)| > 2^(−k+l).

All derivative comparisons use absolute values, so they also apply to decreasing maps. To see this, extend the given word into the older past until the derivative at 1/2 first falls below or equals s=2^(−k+l). Such a time exists. All images shrink by 116/TWO-68, and |f′(1/2)|=2rw≤4w. The ratio of consecutive derivatives is bounded below by an absolute positive constant. Indeed the appended map evaluates the previous derivative at 3/4 or 2/3, and its own derivative at input 1/2 has magnitude 1/2 or 4/9. The displayed formula for f gives the required ratio. The stopped product V has derivative comparable to s on [1/2,1−δ] for each fixed δ>0, with constants depending only on δ. The stopped cylinders give a mixture of laws P_V with the same weight formula as above. The stopping rule depends only on those letters.

By exact dimension choose a set F inside [1/2,1−δ] of m-mass arbitrarily close to one on which m(B(x,h))≤h^(d−η/4) uniformly for small h, taking δ small and then the radius threshold small. Its weighted mass p under each g_V is at least 1−τ for arbitrarily small fixed τ by the uniform upper bound. The image of this restriction meets only O_δ(1) coarse bins. Each fine bin pulls back on F to a set of diameter O_δ(2^(−l)), so after conditioning on F it has mass at most C_δ 2^(−l(d−η/4))/p. The fine entropy is at least the negative log of that maximum, and the coarse entropy is bounded. By concavity of conditional entropy, first mixing the restricted and remaining pieces, then the stopped products, we get the claim by choosing τ small and l large.

Take k uniformly in [k₀,4n] among integers, independent of W. The displayed derivative condition holds with probability tending to one for any fixed l, by the width exponent and the row bound in 058. Furthermore

    E_{k,W,θ} E_{k,l}(P_W) → d.

To check this, the difference between the mean block entropy for m and for the conditional laws is the mean gain of information about W between the two grids, divided by l ln 2. Summing those gains costs at most l times the o(n) information remaining above k₀−l. For m the mean telescopes to the difference of the last and first l grid entropies divided by the number of k values and l ln 2. Exact dimension gives d. Take ε sufficiently small that k₀<4n.

#### S-ONE-064 · Many nearby pairs if γ were positive

Suppose γ>0. Use a second independent uniform shift vector in [0,1)³ and dyadic grids Z_k on the triple

    (f_W(1/2), f_W(3/4), f_W(1)).

Again entropies condition on the shift. Distinct primitive products give distinct triples since a homography is determined by three values. The denominators are at most 4·2^n by 058, so Z_{4n} distinguishes all products for large n. Given Y, each entry of the triple is within w_W of Y. Thus

    Ent(Z_{k₀} | Y) ≤ 3 εn ln 2 + o(n).

For example, also give the integer part of −log₂ w_W at logarithmic cost and count intersected bins. The exponent converges in mean by the determinant and column bounds. Therefore Ent(W|Z_{k₀})≥Ent(W|Y)−Ent(Z_{k₀}|Y) is linear in n for ε sufficiently small, by 058. Summing Ent(Z_{k+1}|Z_k) shows that its average over k is bounded below by a positive constant.

Given k and Z_k sample W′ independently from the same conditional distribution as W. With probability bounded below they occupy different children. Indeed for a distribution on eight symbols, entropy tends uniformly to zero as disagreement probability tends to zero, since disagreement is at least one minus the largest mass. The probability the first triple lies within σ·2^(−k) of any child boundary is at most 12σ by the independent shift. Consequently there are fixed σ,r₀,p>0 such that with probability at least p we have all the following, putting h₀=2^(−k).

* The largest triple-coordinate difference lies between σh₀ and h₀.
* Both r parameters are at least r₀.
* Both widths are at least 2^(−(b+ε/2)n).

This uses the identical marginal laws of the two products, choosing σ and then r₀ small. Call these the selected pairs. All constants here are independent of l in 063.

#### S-ONE-065 · The output laws of selected pairs are close at their displacement scale

On selected pairs h₀/w_W tends uniformly to zero. The parameter formula gives |r−r′|=O(h₀/w_W) using the middle value to recover r as (f_W(3/4)−a)/(a′−f_W(3/4)). The two maps and their first derivatives differ by O(h₀) uniformly. Also the two input weights differ uniformly by o(1). Indeed after normalizing S W v(1/2)=1 the sum S W v(x) is 1−t+rt, and the image coordinate and that sum recover Wv(x), including at the two endpoints determining W. The denominators of the normalized weights stay bounded away from zero.

For any fixed integer J≥0 the expected total variation between the two output distributions on Q_{k+J}, multiplied by the selected-pair indicator and averaged over shifts, tends to zero. To see this, first compare them on Q_{k−L} for fixed L>0. Couple their entering samples identically except on a set of probability o(1) using the input weights. The two outputs then differ by O(h₀), so the uniform scalar shift gives expected coarse disagreement O(2^(−L))+o(1).

Refining from Q_{k−L} to Q_{k+J} gains o(1) information on average about W by the same sum bound as in 063 with L+J steps. This remains true conditional on Z_k, a function of W for fixed grids, by the chain rule. Replace each fine distribution within each coarse bin by the common conditional distribution given that bin and Z_k, retaining each product's coarse masses. The expected total variation cost is o(1) by the entropy inequality TV²≤KL/2 and averaging. This inequality follows by grouping where the first probability exceeds the second and applying convexity to the binary divergence, whose second derivative in its first argument is at least four. Both marginals incur the same cost. The remaining distance is at most the coarse distance. Send first n and then L to infinity.

Equivalently on average over selected pairs one can couple the two output laws with expected cost min(1,|x−x′|/h₀) tending to zero. Indeed for each pair the infimum cost is at most the shifted grid TV plus 2^(−J), by matching within bins. Average and then send J to infinity. This conclusion no longer uses the scalar shift.

#### S-ONE-066 · Repeating a small displacement forces full entropy

For a selected pair define T=f_{W′}∘f_W⁻¹ on the image of W and extend it outside by constant displacement on each side. The displacement has magnitude at most C h₀ and Lipschitz constant O(h₀/w_W)=o(1), since |f_W′| is comparable to w_W. Moreover for every τ>0 there is c>0 such that

    P_W{|T(x)−x|≥c h₀} ≥ 1−τ

uniformly on selected pairs. After clearing the two bounded positive denominators the difference of the original maps divided by h₀ has numerator a quadratic polynomial with bounded coefficients, with at least one of the three tested values bounded away from zero. Compactness gives the claim. Otherwise take a convergent subsequence of polynomials and shrink the threshold to zero. The nonzero limit has at most two roots, null for the atomless input m, and all input densities are bounded.

The image of P_W by T differs from P_{W′} in TV by o(1) by the input weights. Thus 065 gives approximate invariance of P_W under T in the truncated coupling cost. For every fixed M the same holds for the average of its images by T^j, 0≤j<M. This follows by the triangle inequality and pushing couplings forward by T, of Lipschitz constant at most two eventually. Constants may depend on M, which is fixed before letting n grow. Returning to a fresh uniform scalar shift, expected TV at Q_k is bounded by that coupling cost, by the chance of crossing a grid boundary. Hence normalized block entropies at fixed l differ by o(1) in mean over selected pairs. For detail, if two fine distributions differ in TV by u, split off the common mass and condition on a binary flag. The conditional entropies differ by at most u l ln 2 plus the binary entropy of u, since each coarse bin has 2^l children.

Set M=2^l. For a starting point satisfying the displacement lower bound the M orbit points move in one direction with consecutive spacings between c h₀/2 and C h₀ for all large n. Indeed over M steps their total motion is at most MC h₀ and the Lipschitz constant of the displacement tends to zero. With uniform orbit index, each fine bin has probability at most (2+2/c)/M and at most 2+ceil(C) coarse bins occur. The normalized conditional entropy of this orbit is at least 1−O_c(1/l), uniformly in the shift. By concavity the averaged image law has normalized conditional entropy at least (1−τ)(1−O_c(1/l)).

Choose τ small and then l large so this last bound exceeds (1+d)/2. On selected pairs this is a lower bound in mean up to o(1) for the original conditional laws. On the remaining pairs 063 gives d−η except on a vanishing fraction. Choose η<p(1−d)/4 and l large enough for both requirements. The resulting mean is strictly above d in the limit, contradicting 063. Thus γ=0 as claimed.

The proof uses only the retained stationary and dimension statements, rational separation of the three image values, and the estimates given here. It needs no numerical extrapolation of the lower bound. In particular 060–061 give an arithmetic interpretation, while 062–066 establish equality independently of the finite cone calculation.

### S-ONE-067 · A determined coordinate with every possible finite reading

Use the direction Ξ of 061 and let C_k(ξ) mean agreement through modulus 2^k, with k=0 imposing no constraint. Define the distance between distinct directions to be 2^(−k) for their greatest agreement depth k. This is the ordinary projective 2-adic distance. Equivalently k is the valuation of the cross determinant of two primitive representatives. These descriptions agree by normalizing at an odd coordinate. Compatible residues define the 2-adic integers, and the direction space can be written as ratios in their fraction field together with infinity. All the arguments below can use finite residues at each tested depth.

The joint law of (Y,Ξ) is supported on a measurable graph by 061–066, yet its topological support is the **entire product**. Indeed in ratio coordinates B adds one and A₂ sends r to 1+2/r. A nonintegral 2-adic ratio, including infinity, moves into the integers by A₂. From any integer the nonnegative translates are dense among all 2-adic integers by reduction modulo 2^k. The image of those integers by A₂ includes all nonintegral ratios and infinity by the inverse formula. Thus every direction has dense forward orbit. Every letter has uniformly positive conditional probability, so the marginal direction law charges every open set. Finally any relatively open real interval with nonempty interior contains a full cylinder image by 116/TWO-68. Its word acts bijectively and continuously with continuous inverse on the directions. Choose any desired open set of terminal directions and start in its nonempty open preimage. The word has positive probability there. This establishes the joint support claim.

In particular no continuous version on a set of full real measure exists, even at one point of that set in its relative topology. Every real neighborhood still contains points in the set sent to each of the three different directions modulo two. The statement is stronger than failure of an exact rule at a prescribed finite precision.

### S-ONE-068 · The modular precision grows more slowly

For the primitive product exponent e_n of 061, almost surely

    e_n/n → v,     0.416 ≤ v ≤ 0.432.

For the upper bound repeat the integer test of 060 at m=4096, t=999/1000 and 100 iterations. The maximum ratio is at most 1.0004315 by cone_upper.py and cone_upper.txt. Thus the same moment bound holds with ρ=1.0004315. At least one of ξ=(1,0)ᵀ and (0,1)ᵀ has b(T_n,ξ)=e_n because the primitive adjugate has an odd entry. Therefore

    Pr(e_n≥0.432n) ≤ 2C(ρ t^0.432)^n

with base strictly below one by the elementary log inequalities in 060. This supplies the upper bound by summability.

For almost sure convergence define the directional change of precision s(D,ξ) on an entering primitive direction by

    s(D,ξ) = v₂(det D) − 2 min_i v₂((D ξ)_i).

It is 0 for B and ±1 for A₂. The cross determinant shows that a sufficiently small ball of depth k around ξ maps exactly onto the ball of depth k+s around Dξ. For k≥3 the normalization factor is constant throughout the input ball, and the inverse adjugate gives surjectivity by the same calculation. The changes add, and for a length-n product the sum S_n along the actual past equals −b(T_n,Ξ) with Ξ the terminal direction. This follows by applying the adjugate to the normalized output.

In fact 0≤e_n−S_n≤2(e_n−min_{j≥n}e_j). To verify this, let ξ be the primitive entering direction and δ the number of twos removed from W_n ξ. Then S_n=e_n−2δ. If δ=0 the terminal direction agrees with the lattice direction at depth e_n. If δ>0, take a column of W_n with an odd entry. The coefficient of the other column in the input must be odd, since otherwise W_n ξ would already be primitive. The determinant against the chosen column after normalization thus has valuation e_n−δ. The terminal agreement is at least min_{j≥n}e_j by 061. This gives the inequality. The mean deficit is o(n) by 061. The ergodic theorem for the bounded stationary changes gives S_n/n→v almost surely since the means converge to v. The block upper limit of 061 and e_n≥S_n now give the claimed almost sure convergence.

### S-ONE-069 · Exact dimension of the direction law

Let N denote the law of Ξ. With subscripts indicating time and D the letter from time −1 to 0, set

    h₂ = Ent(D | Ξ_{−1}) − Ent(D | Ξ₀).

No Markov assumption on the direction alone is needed. Then N is exact-dimensional, with

    d₂=h₂/(v ln 2),        0.14 ≤ h₂ ≤ v ln 2.

Here is a direct ball argument, including a moving observation time needed below. At a step carrying the old ball C_j to C_{j+s}, the ratio of the new marginal ball mass to the old one equals

    Pr(D | old ball) / Pr(D | new ball)

for the actual letter. Indeed the two joint events with that letter coincide, by invertibility. Both log probabilities at increasing depths converge almost surely to their point-conditioned versions by bounded martingale convergence for the prefix partitions. They have integrable maximal absolute values. For a given letter the event that it occurs and some prefix gives it conditional probability below u has probability at most u, by summing over the first such prefixes, which are disjoint. Sum over letters and put u=exp(−t).

For any fixed a>0 take final depth floor(an) at time 0 or time −n. Trace back floor((a−ε)n/v) steps for fixed 0<ε<a. Every intermediate depth exceeds εn/2 eventually, and the oldest depth is εn+o(n). This follows from the ergodic sums of s, whose errors are o(n) uniformly on any past window of length O(n) by taking differences of partial sums. All the ball identities therefore apply. Telescope the negative logs. Replacing the log probabilities by their point limits costs o(n) almost surely. Indeed for depths at least J the supremum of each replacement error tends to zero in mean as J increases by the integrable envelope. Its time average over these windows tends to its mean for each fixed J by taking differences of ergodic sums. The main sum divided by n tends to (a−ε)h₂/v.

At the oldest time the negative log mass is nonnegative and at most 2εn ln 2+o(n) eventually. Bound it by the negative log mass of the deeper deterministic depth ceil(2εn). There are only 3·2^(j−1) cells at depth j≥1, so the probability of exceeding j ln 2+2 ln n is summable by stationarity. Let ε decrease to zero through a countable sequence. This gives

    −ln N(C_{floor(an)}(Ξ_i))/n → a h₂/v    for i=0 and i=−n.

By monotonicity one may also take random depths an+o(n) for fixed a. Taking i=0 gives exact dimension. The convergence of normalized information is also in mean by the same cell-count tail. Write K_n for the direction prefix at floor(vn). Its entropy is nh₂+o(n). The lattice and K_n each specify the other at o(n) expected additional cost. Give e_n and min_{j≥n}e_j at logarithmic cost and supply the remaining suffix beyond the common depth, whose expected length is o(n) by 061 and e_n/n→v in mean. An extra bit handles an initial ternary choice. Thus Ent(Λ_n)/n→h₂. The bounds follow from 060 and the prefix count.

### S-ONE-070 · The graph has dimension greater than one

Equip the product with the maximum of the real distance and the direction distance. Its stationary graph law is exact-dimensional with dimension

    D_graph = d + (1−v ln 2/χ) d₂ > 1.08.

For equal precision k bits, the conditional entropy of the k-bit direction prefix given the k-bit real bin, divided by k ln 2, tends to (1−v ln 2/χ)d₂. In particular this is **above 0.25 bits per bit of precision**, although conditioning on the entire real value leaves zero. The numerical inequalities use d>0.82970057, χ≥0.65860185112524, v≤0.432, h₂≥0.14 and ln 2<0.694 (ONE_LN_TWO in 026). Indeed the extra term is at least 0.14(1/(0.432·0.694)−1/0.65860185112524)>0.254.

To verify, return to J of 059 and put k=floor(bn), b=χ/ln 2>v. Write Q for the real k-bit cell and K for the direction k-bit cell. Almost surely

    J(Q)/n→dχ,    J(Q|W_n)/n→0,    J(W_n|Q)/n→0.

For the first use exact dimension and the three-neighbor comparison of 059, now with summable probability that the mass ratio exceeds n². For the second, conditional on the product there are at most 2+2^k w_W cells up to integer rounding. Conditional information above the log count plus 2 ln n again has summable probability. For the third use the identity J(W_n|Q)=J(W_n)+J(Q|W_n)−J(Q), the almost sure upper limit in 059, and h−H⋆=dχ by 062. Nonnegativity supplies the matching lower limit.

The preimage of the direction ball through the actual letters has depth k−S_n=(b−v)n+o(n) at time −n. All intermediate depths tend to infinity by 068. Given W_n the entering pair has density g_W relative to its stationary law, uniformly bounded above and bounded below by a constant divided by n+2 by the row estimate of 058. Hence 069 at the moving observation time gives

    J(K|W_n)/n → (b−v)h₂/v.

The support estimate for Q still gives J(Q|W_n,K)=o(n) almost surely. Also J(W_n|Q,K)≤J(W_n|Q)+2 ln n eventually by the exponential likelihood inequality in 059 and summability. It follows by chain rule that

    J(Q,K) = J(W_n)+J(K|W_n)+o(n) = ndχ + n(b−v)h₂/v + o(n).

The joint cell lies inside the closed product ball of radius 2^(−k), which meets at most three real neighbors at the same direction prefix, up to null real endpoints. The same summable neighbor bound gives the ball exponent. Bounded gaps of the depths k extend it to all radii. Mean convergence follows from the exponential cell count, yielding the stated conditional entropy limit. The packing and mass argument of 052 applies to this compact metric product as well. Thus the dimension here is that of the probability measure on a graph, independently of how one defines the function on a null set.

### S-ONE-071 · The full precision tradeoff

Let an observer receive floor(αk) real bits, α≥0 fixed. A second device knows only the direction prefix of length k and must supply the rest. Here a k-bit direction means one of 3·2^(k−1) possible prefixes. The sharp asymptotic side rate, in bits per requested bit of precision, is

    R_dir(α) = d₂ max(0,1−α v ln 2/χ).

This statement allows vanishing error under stationary sampling. It differs from the all-history guarantee in 004. In particular the side rate first vanishes at χ/(v ln 2), strictly between 2.19 and 2.29 by 068 and the inherited χ bounds. Every finite pair of positive precisions still admits every prefix within every real bin that has positive interior in the support, by 067.

For α>0 take n=floor(αk/b) in 070. The real cell now differs by a bounded number of bits from floor(bn). The same support and neighbor estimates give J(W_n|Q)=o(n) almost surely. For k/n→a=b/α>v the inverse direction depth is (a−v)n+o(n) and the moving-time estimate of 069 applies. Hence J(K|Q)/(k ln 2)→d₂(1−v/a) almost surely, by the two chain rule estimates in 070. For a≤v refine the direction target instead to ceil((v+ε)n) bits. The information of the shorter target cannot exceed that of the longer target at the sampled point conditional on the same real bin. Send ε to zero. For α=0 use 069 directly, since the real law has no endpoint atoms. These limits also hold in mean by the cell counts.

At any larger rate a device with no knowledge of the real bin can achieve recovery with error tending to zero. Assign each direction prefix independently to a uniform message. In each real bin retain the prefixes whose conditional probability is at least 2^(−k(R_dir+ε)). Send the assigned message and decode if unique among the retained prefixes. The probability of being outside this list vanishes. With at least 2^(k(R_dir+2ε)) messages the mean probability of a competing match is at most 2^(−kε) by a union bound. Fix a table no worse than the mean. At any smaller rate even a device knowing the bin cannot succeed with probability bounded away from zero, by the counting converse of 059. This establishes the rate and permits sublinear bits where it vanishes, by a diagonal choice of ε. The argument gives no bound on table size beyond finite enumeration and does not assert zero-message success at the threshold.

Under an exact all-input guarantee on the joint support, even with the real bin available at the encoder, the message count is instead exactly 3·2^(k−1) by 067. This puts the distinction between guaranteed and typical recovery from 004 and 021 into a single stationary posterior.

### S-ONE-072 · Computing the joint law to a prescribed error

There is a finite algorithm behind the observation statement, even with no numerical value of h₂. For k≥1 approximate the direction prefix by the direction of Λ_n reduced modulo 2^k, assigning any fixed default when e_n<k. For **any** finite partition of Y by rational endpoints the resulting joint distribution has total variation error bounded by

    min(1, 6 (1.01)^k (0.99584)^n / (1−0.99584)).

Indeed if e_j≥k for every j≥n that prefix has stabilized by 061. The moment estimate of 060 bounds each bad probability by 6 (1.01)^k (0.99584)^j. The constant six suffices there since max f/min f≤10^13/4410378586922 for the first test and max U/min U=(λ−1)/2<2.16. Apply the union bound. The estimate controls the complete joint table without multiplying by the number of real bins.

For each raw word use T=T_n and its count a of A₂. In each bin J add the following joint mass to the designated prefix row,

    2^a ℓ T ∫_{f_T⁻¹ J} v(x) dν(x) / (λ^n ℓU),

where ν is the finite Gaussian measure in 116/TWO-69,76 and 055. This follows from g_W by cancelling the stationary tilt. The preimage has rational endpoints or is empty and the column integral is exactly the difference of the V values of 055. Thus all entries of the approximation belong to ℚ(√11). The direct algorithm uses at most 2^n word products and one interval calculation per word and bin, plus table storage. Grouping proportional products as in 116/TWO-92 saves repeated evaluations. The guarantee is a probability error bound, with no claim of practical size for large k.

For example one may minimize decoding error over all deterministic tables of a fixed size for this approximate law. For each encoder and bin, assign the most probable compatible prefix for each message. Comparing the best table on the approximation with the best on the true law costs at most twice the displayed error. This gives a finite, potentially expensive implementation of the coding limit in 071 without estimating conditional probabilities on null sets. The retained numerical certificates of 055 and 060 have separate roles. The approximation guarantee only needs the direction moment bound and the exact interval recurrence.

### S-ONE-073 · The direction comes from the actual count pair

For the survivor experiment of 116/TWO-68 reduce the final pair of counts by their gcd. Read both the ordinary probability from the two counts and their projective direction modulo powers of two. As the surviving length tends to infinity these joint readings converge weakly to the graph law above with the original real marginal μ in place of m. This identifies a direction from the recorded finite counts, even though the limiting matrix argument used a lattice.

Here is the cancellation estimate needed in passing from matrix to vector. In the stationary block distribution of 054 take any fixed primitive input z with at least one odd coordinate. Put

    s(T,z)=v₂(det T)−2 min_i v₂((Tz)_i).

Uniformly in z, for T=T_n,

    Pr(s(T,z)<k) ≤ 2 (1.01)^k (0.99584)^n.

Indeed with J the quarter-turn matrix, adj(Tᵀ)J=JT, so this is the test of 060 for b(Tᵀ,Jz). Reversing the order in the transposed block formula swaps the left and right boundary vectors, giving Uᵀ on the left and ℓᵀ on the right. The letters now act by A₂ᵀ and Bᵀ in the positive test. For ξ=(a,c), the Bᵀ successor is (a,c−a) and the A₂ᵀ successor is (c,2a−c) up to sign. If c is odd the latter has change +1. Otherwise the change is −1 and normalization gives (c/2,a−c/2), using both lifts c and c+4096. Run cone_forward.py, an independent integer test with the same rescaling as 060, initial vector (2·10^12,23·10^11) and 90 steps. At t=101/100 and modulus 4096 the ratio is at most 0.9958351 and min f≥8242936570726, max f=10^13 in cone_forward.txt. The prefactor two suffices since the ratio of the two ℓ entries is below 1.16 in either order. Apply the moment bound. Dividing a count pair by any odd factor preserves its direction. By the determinant argument of 068, s(T,z)≥k ensures that the output direction and the lattice agree to depth k.

For a suffix of length j after the iid restart, conditional on any earlier history ending with a pair z and on surviving the suffix, the word weights are

    2^a L(T_j z)/L((2A₂+B)^j z),     L=(1,2).

They are dominated by a fixed multiple of the stationary block probabilities uniformly in normalized nonnegative z. This follows by comparison with the positive vectors U and ℓ and the eigenvector identity for ℓ. Thus even with the earlier pair random, the last j letters give a lattice prefix with error tending to zero for every fixed depth. Real probabilities are uniformly approximated by choosing any point in the suffix image by 116/TWO-68. For fixed j the law of the last j letters tends, as the total length grows, to 2^a L(T_j U)/λ^j. The restart delay in the original experiment is tight by 116/TWO-68, so the same holds from each variable segment there.

These limiting suffix probabilities are precisely those obtained by multiplying the stationary joint law by

    L(v(Y)) (ℓU)/(ℓv(Y)).

Integrating this factor against the weighted entering law in 062 verifies the claim. It is bounded above and away from zero. Let j increase and use stabilization of the stationary lattice directions. Approximation of continuous functions by finite direction prefixes and uniformly small real intervals gives the asserted joint weak convergence. The limiting tilt preserves exact dimensions, full support, the almost sure recovery and all information rates in 070–071, since ratios of cell masses are bounded. For 072 use L in place of ℓ in the joint table and multiply the error bound by an upper bound on the tilt. The order of limits matters. The actual finite reduced ratio already specifies its count direction, and a weak limit for each fixed precision alone would not imply recoverability in the limiting experiment. That step uses 062–066.

## Part III · Total layers and sign design

#### S-ONE-010 · A stronger comparison law for every total

This refinement of 009 tracks the number of ones, which the total effectively measures. For a fixed length and prescribed final comparison, alternating weak binary comparisons maximize the number of words **at every weight simultaneously**. This is stronger than the unweighted two-level zigzag count. No assumption of independent adjacent comparisons is used.

Let (a,b) be polynomials counting words ending in 0,1 with variable x marking each one. Start at (1,x). A rise U and fall D act by

    U(a,b)=(a,x(a+b)),     D(a,b)=(a+b,xb).

In a nonalternating sequence take the first repeated direction, say UU. Flip all comparisons of the alternating prefix on j vertices ending just before the second U. The first U becomes D. Compare new minus old. Write P_l^U,P_l^D for total polynomials of alternating chains ending with those directions and P₀=1, P₁=1+x. At even length the two agree by reversal.

For even j the prefix total stays fixed. Its zero component increases by E_j=P_{j−1}^U−P_{j−2}. This is coefficientwise nonnegative. E₂=x, and for j≥4 the recurrences below give

    E_j=x P_{j−2}−x² P_{j−4}=x P_{j−4}+x² E_{j−2}.

The second U therefore leaves the nonnegative change (E_j,0). All remaining operations preserve it.

For odd j≥3 the change before the second U is (x²T,−xT), T=P_{j−3}. Indeed the old pair is (P_{j−2}^U,xP_{j−1}), the new (P_{j−1},x²P_{j−2}^U), and

    P_{j−1}=P_{j−2}^U+x²P_{j−3}=P_{j−3}+xP_{j−2}^U.

After the second U the change is x²T(1,x−1). Any further D multiplies this vector by x. A further U sends (1,x−1) to (1,x²), after which both components remain coefficientwise nonnegative. Stopping at any earlier point also gives a nonnegative total change. Complementing all bits reverses coefficients and handles DD. Each flip removes one repeat, leaving the last direction intact.

#### S-ONE-011 · Exact finite optimization when the total is supplied at base two

For all partitions into positive lengths t_i with Σ(2t_i+1)≤m, form products of P_{t_i}^{U or D}, choosing each final direction. The maximum coefficient among all these products, including the empty product, equals the maximum list after supplying the total. Upper bound follows from 007,009,010 by coefficientwise comparison. Conversely concatenate the independently translated chains of 009. The ordinary total selects a single coefficient since each bit contributes three. This reduces the search to lengths and direction counts. It still allows more than two chains. At m=9 three singletons give coefficient three whereas the length-four chain maximizing the unrestricted list gives two. Independent enumeration in layers.py and layers.txt compares all direction words through 14 sites. opposite.txt includes the m=9 total result.

#### S-ONE-012 · Eventually the same layouts maximize both lists

Let L_m be the unrestricted binary-base maximum in 009 and T_m the maximum with total. Then

    T_m ~ L_m · sqrt(√5/(π m)).

For all sufficiently large odd m a single alternating chain of length (m−1)/2 attains T_m. For sufficiently large even m a singleton and a chain of length (m−4)/2 attain it. This asymptotic calculation is independent of the sharp threshold in 028–031.

**Local estimate.** Normalize each alternating polynomial by its value at one. The two-step matrices UD and DU have trace 1+x+x² and determinant x². At x=1 their larger eigenvalue is φ² where φ=(1+√5)/2. For x=exp(s) near one its continuation is

    λ(s)=exp(s+acosh(1/2+cosh s)).

The logarithm has first derivative 1 and second derivative 2/√5 at zero. The two eigenvalues are distinct near zero, so each parity and orientation has a representation by their powers with analytic coefficients (apply the two spectral projections). The leading coefficient is positive at zero by the Fibonacci count. With θ real and small the normalized characteristic function of a t-chain is therefore

    (1+O(|θ|)+O(ρ^t)) exp(t(iθ/2−θ²/(2√5)+O(|θ|³)))

for some ρ<1. Away from zero in [−π,π], eigenvalues divided by x solve y+1/y=1+2cos θ and have modulus uniformly below φ². Even at coincident roots the power bound loses at most a linear factor by the divided difference of powers. Hence the normalized functions are bounded by C exp(−ctθ²) over the whole interval with fixed positive constants.

For a bounded number of chains with total length l→∞ their product, centered by l/2 and evaluated at θ=u/√l, converges to exp(−u²/(2√5)). This follows along any subsequence by separating bounded lengths from lengths tending to infinity. The product bound gives an integrable Gaussian after scaling. Fourier coefficient inversion, using absolute values for the upper bound and nearest integer to l/2 for the lower, gives maximum normalized coefficient asymptotic to sqrt(√5/(2π l)).

**Uniform optimization.** For r chains and unused length h=m−2l−r, total mass is bounded by

    φ^(m/2) φ^(−h/2) (2/φ^(3/2))^r.

Indeed F_{t+2}≤2φ^(t−1) by induction, and the parenthesis is below one. Conditioning on all chains except the longest bounds the normalized peak by C sqrt(r/l) for l>0 by the local estimate. Thus if l≥m/4, unbounded r or h tending to infinity gives negligible peak on the stated scale. For l<m/4 either r or h grows linearly and the mass bound alone suffices. Consequently maximizing sequences have bounded r,h, and their normalized peak has the same leading factor since l~m/2.

To see eventual layout optimality, any three chains including a longest one can be merged as in 009 with a factor at least 21/20 for large m, since F_{u+3}/(4F_u) tends to φ³/4>21/20. With at most two chains unused pairs of sites permit growth of a longest chain by a factor tending to φ. For odd m two chains lose a fixed factor since 2F_k/F_{k+2} tends to 2/φ². For even m a single chain loses a fixed factor since F_{k+2}/(2F_{k+1}) tends to φ/2. For two chains of lengths a,b≥2 with sum k, their mass is at most (5/φ³)^2 φ^k by the Fibonacci recurrence starting at t=2,3. Its ratio to 2F_{k+1} has limiting upper bound 25√5/(2φ^7)<1. These strict mass gaps persist after the common normalized peak factor. Opposite alternating orientations reverse the polynomial and leave its peak unchanged for a single chain or a chain times a singleton. This establishes the assertion.

**S-ONE-013 · A late return of separated choices.** Exact enumeration of the partition formula through m=82 gives an instructive finite reversal. At m=54 eighteen singleton chains give 48,620 against 45,642 for the eventual layout. The eventual layout attains the optimum at m=55 through 59. At 60 twenty singleton chains win again, 184,756 against 181,674. From 61 through 82 the eventual layout attains every optimum checked. The finite check alone left open whether exceptions return. Sections 028–031 establish that 60 is the last. Reproduce with python3 -B total82.py (total82.txt, lengths signed by final orientation, both orientations represented for odd nontrivial lengths). totalcheck.py and totalcheck.txt are the earlier through-55 pass. The native menu has no comparison-chain partition optimizer. These checks share the recurrence with layers.py.

### S-ONE-028 · The last exception is exactly 60

This closes the onset question of 013. For A=B=2 and alternating reverse signs with the total supplied, **every length m≥61** admits the maximizing layout of 012. At 60 the twenty singleton construction strictly beats it. The proof uses 010–011 to consider only alternating comparison chains. The finite certificate and uniform argument below are complementary.

#### Fourier form of the chain count

For length t let C_t(θ)=exp(−itθ/2)P_t(exp(iθ)), choosing an alternating orientation. Reversing the orientation conjugates C_t. Write z=1+2cos θ and U_{−1}=0,U₀=1,U_{j+1}=zU_j−U_{j−1}. The two-step recurrence of 012 and the initial polynomials give

    C_{2j}=U_j,
    C_{2j+1}=2cos(θ/2)U_j−exp(±iθ/2)U_{j−1},
    |C_{2j+1}|²=U_j U_{j+1}+1.

The last identity uses U_j²−z U_j U_{j−1}+U_{j−1}²=1. Write f(t)=C_t(0)=F_{t+2}.

#### S-ONE-029 · Lengths 61 through 640 by integer bounds

Every coefficient of a product is at most the average of its absolute values on the 128th roots of unity. Indeed the discrete inversion in that residue class sums nonnegative coefficients, so aliasing preserves the upper bound. For each root separately maximize the product of chain magnitudes over alternative layouts. Average those bounds before comparison to the exact peak of the proposed layout. This allows a different competitor at every root and is therefore conservative.

Run python3 -B peakcert.py and python3 -B peakcount.py. peakcert.txt records the ceiling of the upper ratio times a million. The first program uses exact lengths for two chains and for at least three chains. It keeps the largest product from every smaller cost to account for unused positions. At full cost it omits a single chain at odd m, and the singleton-plus-chain pair at even m. It succeeds from 171 through 640, but the envelope of different competitors at different roots leaves some earlier cases undecided. The second program takes the average separately for each number of chains, then maximizes. For r chains the recurrence appends one length t at cost 2t+1 to the best r−1 chain product at the remaining budget. The same exclusions apply to the final comparison only. peakcount.txt covers 61–170, with largest rounded upper ratio 983782/10^6 at m=64. The peak for the proposed layout is computed by integer addition via the two binary transfers of 010 and, when appropriate, multiplication by 1+x.

All magnitude arithmetic is outward. The scale is S=2^120. Reflection and repeated half-angle square roots bound 2cos θ at grid points. The grid routine bounds each square root separately by integer floor and ceiling and checks all scaled widths ≤11. Thus the lower approximation l to Sz has error at most 11 scaled units. The floor recurrence at l/S adds less than one unit of error per step. At either exact or rounded argument, |U_i|≤b_i=U_i(3). By the difference-of-recurrences formula, changing the argument by δ changes U_i by at most |δ| Σ_{j<i} b_j b_{i−1−j}. The floor recurrence alone contributes less than Σ_{j<i} b_j scaled units. Since b_j b_{i−1−j}≤b_{i−1} and b_i≥2b_{i−1}, these errors together are bounded by 16(i+1)b_i scaled units as used in the code. The product bound follows by expanding both operand errors, then rounding the square root up. The installed operations have no chain partition Fourier optimizer. This is an independent finite integer certificate, with no native return.

**S-ONE-031 · Grid correction.** The first version in old_grid/ assumed a two-unit half-angle error bound. The actual grid widths reach 11 units at j=31,33 because the square root approaches zero. The replacement uses the verified width and a 16-unit recurrence allowance. Both corrected output files match the original rounded ratios byte for byte. Use the corrected scripts.

#### S-ONE-030 · Uniform bounds for m≥640

Let v=2sin(θ/2), so z=3−v². For every t≥1 put e_t=max(t−1,t/2). We first show

    |C_t|/f(t) ≤ exp(−e_t min(v²,1)/(2√5)).

For 2≤z≤3, U_j has all roots 2cos(kπ/(j+1)), 1≤k≤j, by the sine recurrence. Its log derivative is decreasing and at three is at least (j+1)/√5−3/5, by differentiating the hyperbolic sine formula. This suffices for even lengths. For odd lengths the log derivative of the magnitude is half the sum of the two log derivatives times U_j U_{j+1}/(1+U_j U_{j+1}). The last factor is at least (j+1)(j+2)/(1+(j+1)(j+2)). For j≥3 the resulting lower bound is at least j/√5 since (3/2−3/√5)(j+1)(j+2)≥j. For j=1,2 use the exact derivatives at three, 1/3,6/8,25/21 for U₁,U₂,U₃, respectively. For t=1 the log derivative is at least 1/8. Integrate these bounds from z to three. On −1≤z≤2 use |U_j|≤j+1 by the sine recurrence and take the magnitude bound at two.

For a competitor with r chains, unused length h and mass M=∏f(t_i), set a=Σ e_{t_i}/(2√5), a₀=m/(4√5). If h≤m/2 then a≥m/(24√5), since Σt_i≥(m−h)/3. Fourier inversion bounds its peak by

    M / sqrt(4πa) · [1 + 1/(10a) + sqrt(4πa) exp(−a)].

Indeed on |v|≤1 the Jacobian is at most 1+v²/5. Integrate against the Gaussian on the whole real line and bound the rest by exp(−a). The bracket is below 1.01, and below 1.003 if r+h≤6.

The proposed layout has mass L_m and a central coefficient at least 0.99 L_m/sqrt(4πa₀). Here are details to make the constant reproducible. On |v|≤1/2 let λ=(z+√(z²−4))/2. Then

    U_j(z)/U_j(3) ≥ (λ/φ²)^j,
    log(λ/φ²) ≥ −v²/√5−0.21v⁴.

The first follows from the geometric sum in λ^−2. The second uses |(log λ)″|=z/(z²−4)^(3/2)<0.42 on [11/4,3]. The ratio R=U_{j−1}/U_j satisfies 0≤R≤1/λ<0.433 and |R′|≤1/4 by induction in R_j=1/(z−R_{j−1}). For odd chain length the real part of C_t is (2−R)cos(θ/2)U_j. Choose the nearer central coefficient that makes its half-step phase contribute a nonnegative imaginary cross term if a phase is needed. The optional singleton contributes a further cosine, but the total number of cosine factors including the centering phase is at most two. Thus the real integrand divided by mass is at least

    exp(−a₀v²) (1−v²/2−0.21 m v⁴/4).

Here the ratio (2−R)/(2−R(3)) loses at most v²/4, and cos²(θ/2)=1−v²/4. To integrate, use the positive part of this bound on the inner interval, where the actual real integrand is nonnegative and the Jacobian at least one. The polynomial is negative outside this interval. The Gaussian integral therefore loses at most 1/(4a₀)+0.21·3m/(16a₀²) relatively. On |v|>1/2 subtract at most sqrt(4πa₀) exp(−(m/2−3)/(8√5)) relatively by the magnitude bound. Together these losses are below 0.01 for m≥640.

For completeness, the comparisons closing the estimate are as follows.

- By the Fibonacci formula, M/L_m≤1.13 φ^(−h/2)(2/φ^(3/2))^r. For h>m/2 even M alone is below the proposed peak. Otherwise a₀/a≤6 and also a₀/a≤m/(m−h−3r) whenever the denominator is positive.
- For r+h≥40 the peak ratio is bounded by 1.13(2/φ^(3/2))^40 √6 ·1.01/0.99<1. For 6≤s=r+h≤39 it is at most 1.13(2/φ^(3/2))^s sqrt(640/(640−3s))·1.01/0.99, decreasing in s and below one at six.
- For r+h≤5 every alternative has M/L_m≤0.965. With at least three chains merge a triple containing the longest by 009. Their lengths sum to at least 63, so 4F_u/F_{u+3}<0.95 there by the Fibonacci formula. Unused pairs permit increasing the longest length with mass gain above 1.5. The one-site slack cases lose by the one- versus two-chain comparisons of 012. For two nonsingleton chains at full cost use the bound of 012, at most (25√5/(2φ^7))/(1−φ^(−2(k+1)))<0.965. Hence the peak ratio is below 0.965 sqrt(640/(640−15))·1.003/0.99<1.

The all-length conclusion uses the exact integer certificate and these analytic estimates. The finite counterexample at 60 makes the threshold sharp.

### S-ONE-037 · Exact maximum over arbitrary sign schedules

Now allow either fixed sign at every position of either reading. Relative signs alone matter. Replacing a digit by H minus itself absorbs a negative forward sign, up to known translations of the readings. Let M_m denote the largest list over all schedules and readings, with no supplied total, at the full alphabet D=AB.

- For B≥3, M_m=2^floor((m−1)/2) for every m≥1. Alternating reverse signs attain it.
- For A=B=2, alternating signs attain the maximum through m=13. Ordinary signs attain it for every m≥12. Thus 009 and 018 together give the exact answer. Neither sign mixing nor an exceptional boundary schedule raises it. At m=12,13 both constructions give 16,21. At m=14 ordinary gives 28 against 26.

This extends the arbitrary-sign collision statement 115R/R-TWO-018,021,193 to a sharp worst-design list bound. It concerns the largest ambiguity over designs. Choosing the *smallest* maximum list is another problem.

#### Two digits per split

Work within any common prefix, subtract it, rescale and normalize the first reverse sign to positive. Write differences d_i, and signs s_i for the reverse reading. The forward congruence fixes the first difference modulo A. The reverse tail bounds |d₀|<H/(B−1)≤A+1. A split therefore has two values at distance A. Orient d₀=A. The next difference satisfies

    d₁ ≡ −1 mod A,    |d₁ + s₁ AB| < H/(B−1).

Together with |d₁|≤H this forces d₁=H on a switch and d₁=−AB+A−1 on a repeat. These differences hold across every pair of words from the two children, so each child fixes the next digit too. Lengths one and two are injective (at two digits the reverse equation would need |d₁|=AB). Therefore M_m≤max(M_{m−1},2 M_{m−2}) for m≥3. This gives the claimed bound by induction and 008 gives equality for B≥3.

#### S-ONE-038 · A one-step delay in the binary case

At A=B=2, a switch has d₁=3 and a repeat d₁=−3. The third difference satisfies |s₂ d₂+2|<3 and |d₂|≤3. Its parity is fixed by the forward congruence modulo eight. Hence it ranges within either {−2,0} or {−3,−1} after multiplication by s₂. Both children cannot split at the third digit. That would give a cross-difference range of width at least four. For m≥4,

    M_m ≤ M_{m−2}+M_{m−3}.

Indeed if no first split occurs use M_{m−1}, which is bounded by the same sum by the preceding two-step estimate and monotonicity (pad by a known digit). For the split case one child has at most m−3 free digits remaining. The ordinary construction satisfies this recurrence with equality in its own counts. Therefore three consecutive matching lengths suffice.

**Finite bridge.** In maximum.cpp work with the digits x and y=x or 3−x, according to the relative sign. This translates the second reading by a known constant. For incoming forward carry f and incoming reverse carry g from the opposite end, write f+x=2f′+d and g+y=2g′+e. All carries lie in 0,1,2 by induction from zero. The hidden edge goes from (f,g′) to (f′,g), with label 4[negative]+2d+e. At the left f is zero and the other component is the measured terminal reverse carry, at the right g is zero and the other component is the measured terminal forward carry. Count histories by the product of the nine-state label matrices. At each half length keep componentwise maximal vectors only, since continuation entries are nonnegative as in 116/TWO-3 and 116R/R-ONE-004. The largest dot product of left and right vectors is exactly M_m. Every retained vector has a realizing half-word and either half can be combined with any other via that dot product.

Run g++ -O3 -std=c++17 maximum.cpp -o maximum then ./maximum > maximum.txt. Lengths 1–14 give

    1,1,2,2,3,4,5,6,8,10,13,16,21,28.

The last three yield 037 by induction. Ordinary lists strictly exceed alternating lists from 14 onward. At 14 and 15 the respective comparisons are 28>26 and 37>34. The alternating lengths of each parity satisfy L_m=L_{m−2}+L_{m−4} by 009, and the nondecreasing ordinary counts satisfy at least this inequality by 018. The check continued through 28, giving 1432. Integer arithmetic fits because even a full list below length 29 is bounded by 2^13, and partial counts are bounded by at most nine times the two-step bound for fixed endpoint carries (each fixes the two partial readings). The native menu lacks the signed two-ended list optimizer. These are independent finite checks. No native key, return or control_outcome applies.

Earlier checks schedules.py with cut.py (schedules.txt) use signed differences and successive relative-sign changes. reduced.py (reduced.txt) uses individual signs after translating digits, as above. union.py (union.txt) merges schedules. Their displayed maxima agree through ten. The two latter explorations were stopped for runtime after that layer. In schedules.txt the final transition sign is unused because the outgoing reverse difference is zero. freesign.py (freesign.txt) relaxed the forward congruence by independently choosing each reverse split, overestimating at length eight by seven versus six. This is why a finite exact bridge is useful.

### S-ONE-039 · At odd length the worst pattern is forced

For all 2≤A≤B, B≥3, at odd m=2k+1 attaining the largest list 2^k forces alternating relative signs up to complement. Every prefix at an even depth 2j<2k must split since otherwise 037 loses a factor of two. At length three the two possible first pairs from 037 have normalized forward carries u₂=(A+d₁)/A equal to B on a switch or 1−B on a repeat. The last difference is −u₂. The reverse equation gives s₂ d₂=−B on a switch or −(A−1)B on a repeat. Only a switch and s₂=+ work.

Now suppose m≥5. Both children leave an optimal odd suffix beginning at 2, so by induction it alternates. Compare the two children choosing the lower digit at index 2 in each, and call their difference e. Comparing all four choices there gives e−A,e,e+A. The reverse equation bounds each within strictly less than H/(B−1)≤A+1 of the same integer center, −s₂ B on a switch or −s₂(A−1)B on a repeat. Hence e equals the center. The reverse tail beginning at position 3 now vanishes. In both words choose the lower value at every even split. The following odd digit in the alternating suffix is then always zero, since the two values differ by H in the positive direction. Thus differences remaining in the tail occur only every second place. Since H<B², successive reduction modulo B² forces them all to vanish. The first triple therefore satisfies both exact length-three equations and must alternate. This closes the induction.

### S-ONE-040 · At even length exactly m patterns for equal bases

Let A=B≥3, even m≥2. Number the m−1 edges starting at zero. Normalize the first relative sign to +. The full bound occurs exactly with the following repeat sets.

- No repeats.
- Just one repeat, at an even edge.
- Three consecutive repeats beginning at an even edge.

These give m patterns. A single repeat splits two odd alternating chains which concatenate freely. For three repeats use the four-digit ordinary collision (B,−(B²−B+1),−(B²−B+1),B) on that constant segment. Pack alternating triples on either side sharing its end digits. Centers and endpoints have widths at most H because shared endpoints cost 2B≤H. Translate by coordinate minima as in 008. All generators are independent by their distinct first nonzero positions. This also constructs these patterns for A≤B, B≥3 using (A,A−AB−1,B−AB−1,B) and shared width A+B.

For necessity at equal bases, reversal and exchange of measurements preserve full size. Removing the first two positions leaves an optimal schedule: if the first digit splits use 037, and otherwise the remaining odd schedule alternates by 039. The same holds at the right. A repeat on edge zero forces every edge from index 3 onward to alternate. Indeed in a first split with a repeat, the third differences are congruent to B−1 mod B and lie strictly within B+1 of a multiple of B. They cannot contain three values separated by B. One child has fixed third digit, leaving a full odd suffix from position 3. If the first digit never splits, 039 already gives the assertion.

For the base case m=4, a fixed first digit leaves an alternating triple, so assume a split. Set u₃=(u₂+d₂)/B. The last digit difference −u₃ is divisible by B by the reverse equation and |u₃|≤B by the geometric bound. On a switch, d₂=Bu₃−B allows u₃=0,B. The latter gives |d₂|=(B−1)B, incompatible with s₂d₂=−B+s₃u₃/B. The former forces s₂=+. On a repeat, d₂=Bu₃+B−1 allows u₃=0,−B. Only −B satisfies s₂d₂=−(B−1)B+s₃u₃/B, and it forces s₂=s₃=+. Length two is immediate. For m≥6, if the first edge repeats, the optimal first m−2 signs and the alternating tail from position 3 give the stated list by induction. Reverse for a final repeat. If neither boundary repeats, the two optimal windows of m−2 signs cover all repeats and neither edge 1 nor edge m−3 can repeat, since each is odd and would need the adjacent boundary repeat. All repeats therefore fit in their intersection. This completes the classification.

The independent signed-transcript check optimal.py uses reduced.py. optimal33.txt and opt338.txt show the patterns through lengths six and eight at B=3. The proof for even lengths uses reversal at equal bases. Necessity at unequal bases is considered separately.
### S-ONE-041 · Unequal bases obey the same rigidity, with a fiber classification

The even conclusion of 040 holds for **all 2≤A≤B with B≥3**. Moreover, for each nonalternating maximizing pattern every largest fiber is a translate of the local product in 040. That statement specifies the whole list.

Here are the exact products, using normalized digits after absorbing forward signs. A triple on alternating signs contributes either zero or (A,H,−B), and a quadruple on constant signs either zero or (A,A−D−1,B−D−1,B). Touching generators share one endpoint. At a single repeat edge t take alternating triples on the two intervals [0,t] and [t+1,m−1]. A length-one interval adds no generator. At three consecutive repeats t,t+1,t+2 take the quadruple on [t,t+3] and alternating triples on [0,t] and [t+3,m−1]. For odd optimal length every largest fiber is also a translate of its full alternating triple product. This follows directly from 007–008: the maximum independent set of an odd path of centers is unique, and all bit choices must occur.

#### Two suffixes at a split

Proceed by induction on even length. The two-site case is immediate. With fixed first digit the remaining odd suffix must alternate by 039, giving the required product if the entire pattern is nonalternating. Otherwise split as in 037. Both children are full fibers on the same even suffix of length l=m−2. Normalize the reverse signs of the whole word and the suffix separately to start positive. In higher minus lower first-digit order the suffix readings differ by

    ΔF = b,    ΔG = c B^(l−1),

where (b,c)=(−B,−s₂ B) for a switch on the first edge and (B−1,−s₂(A−1)B) for a repeat. Thus |b−c|≤D, and for the repeat the bound is D−1. If the suffix is alternating, the polynomial for its difference after subtracting c at its first digit vanishes at −1/B. Evaluation at A then forces D+1 to divide b−c. Equality b=c requires a switch and s₂=+, making the entire pattern alternating.

For a nonalternating suffix use the induction hypothesis. Match the same generator choices in the two translated products, writing d for their coordinate difference, independent of choice. Subtract c at the first suffix digit, obtaining e. Its reverse reading vanishes and its forward reading is b−c. Each triple center has span H across the product and hence d=0 there. All other coordinates have |d|≤H, with sharper bounds H minus the span at each site.

#### The reverse equation reduces to two or four positions

Outside the distinguished interval [t,t+1] or [t,t+3] of the suffix, only every second coordinate of e can be nonzero because the triple centers agree. Eliminate these positions from the right by reduction modulo B²: each has |e_i|≤H<B² and its preceding center is zero. From the left, each leading position before the interval is followed by a zero center. In the reverse equation a nonzero integer there cannot be canceled by the tail, whose relative magnitude is strictly below H/(B(B−1)). For A=B this last crude bound can exceed one. The sharper span bound at the following endpoint is then essential: the coordinate two steps later belongs to a triple endpoint of span at least B, so the relative magnitude is strictly below

    (H−B + H/(B−1))/B² ≤ 1.

Thus the left elimination also works, including at the first digit where c was subtracted. Repeating leaves only the indicated interval.

On that constant-sign interval the local polynomial vanishes at 1/B. Therefore A^t(D−1) divides b−c. If t>0 this forces b=c. At t=0 a nonzero difference could only be D−1: the switch alternative has magnitude 2B which is not divisible by D−1 for A,B≥2,B≥3. Thus a nonzero difference requires an initial repeat and s₂=+.

On a two-site interval e=(u,−Bu), giving local forward difference (1−D)u. For zero difference e vanishes. Otherwise t=0,u=−1. Restoring c gives exactly (A,A−D−1,B−D−1,B) across the first four positions. The suffix's initial single repeat has become three, and the children combine into the quadruple product.

On a four-site interval write

    e=(u,v−Bu,w−Bv,−Bw).

The middle two spans of the quadruple imply |v−Bu|≤A−2 and |w−Bv|≤B−2. The last digit gives |w|≤A−1. Hence |v|≤1 and u=0. Now the local forward difference (1−D)(u+Av+A²w) is divisible by A(D−1), so must vanish. Since |v|≤1, also v=w=0.

In every zero-difference case the restored translation is just c at the start of the suffix. The two children therefore differ by one alternating triple at the beginning. This preserves the suffix product and shifts the repeat set by two places. This completes the induction for necessity and the translation statement. Counting the sets of 040 gives m relative patterns with initial + at even m and only one at odd m. Forward signs and the overall reverse sign are free. This removes the equal-base restriction in 040.

### S-ONE-042 · How often the maximum occurs

For B≥3 and k=floor((m−1)/2), count the distinct reading pairs with 2^k histories. Let

    C₀=D,    C_j=(D−A)(D−B)(D−A−B)^(j−1) for j≥1.

At odd m the alternating count is C_k. At even m≥4 the counts are

| Repeat set | Number of largest lists |
|---|---:|
| none | Σ_{j=0}^k C_j C_{k−j} |
| one edge 2j | C_j C_{k−j} |
| three edges starting at 2j | C_k(A−1)(B−1) |
| any other | 0 |

At m=2 both patterns give D², consistent with the first two lines at k=0. At odd length all other patterns give zero. Multiply counts by 2^k/D^m for probabilities under uniform inputs. Thus at even m≥4 the alternating schedule attains the maximum more frequently than each other design. Even an endpoint summand D C_k exceeds C_k(A−1)(B−1).

For a fixed product in 041, translating a coordinate with span s allows D−s possible offsets independently. The largest-list upper bound prevents any further word joining the product. Distinct translates cannot describe the same fiber as their coordinate minima identify them. A chain of j triples has j centers of span H, two ends of spans A,B and j−1 shared endpoints of span A+B, giving C_j. Replacing one triple in a k-generator chain by a quadruple changes just the central factor to (A−1)(B−1). The even alternating case has k+1 possible independent k-subsets of the 2k quotient sites. Indeed if i₁<…<i_k are the sites then i_j−2j is a nondecreasing list from {−1,0}. Hence there is one break and the product is two disjoint chains with j and k−j triples, possibly a singleton site in place of an empty chain. The varying quotient support is intrinsic to the fiber, so no two placements coincide. Independent full enumeration in multiplicities.py and multiplicities.txt checks every relative sign pattern through lengths 7,6,6,5 for (2,3),(3,3),(2,4),(3,4). No native operation covers this enumeration.

### S-ONE-043 · When does the total leave a largest list intact?

Allow independent forward and reverse sign choices as in 115R/R-TWO-021. At AB symbols with B≥3, m≥3, the full maximum 2^k can survive the digit total for some design **exactly when (A,B)=(2,3) or m=4**.

After absorbing forward signs ε_i the original total is a constant plus Σ ε_i x_i. It must kill every generator of a largest fiber. Each triple needs A ε_i+H ε_{i+1}−B ε_{i+2}=0. Since H≥A+B, equality requires (A−1)(B−1)=2, that is (2,3). There the signs (s,−s,−s) work on each triple, consistently at a shared endpoint by starting the next with −s. Take alternating relative signs. Every other base pair requires a largest fiber containing no triple. By 039–042 this is possible only at m=4 via a single quadruple. On it (+,+,−,−) gives zero for all bases. Lengths one and two are already injective. This result is for the largest fiber over designs. The total still permits exponential ambiguity in every sufficiently long design by 115R/R-TWO-021.

More generally if g generators have nonzero total weights, the largest total class within such a full fiber is bounded by 2^(k−g) binomial(g,floor(g/2)). Complement individual bits to make the g weights positive. A common sum is an antichain under inclusion, and a uniform random maximal chain contains any particular size-j set with probability 1/binomial(g,j), giving the bound. It is attained for equal nonzero magnitudes, in particular 008. No assumption about a typical list enters this bound.

### S-ONE-044 · Designing the signs to minimize the largest list

Here the scheduler chooses both sign words before the source is drawn. Let a_n be the *minimum* over these choices of the maximum fiber cardinality, at alphabet D=AB and without a total. This directly addresses the finite-state rate question from 115R/R-TWO-193. For every base pair the limit β=lim log₂(a_n)/n exists, with

    2^(βn)/C ≤ a_n ≤ 2^(βn),
    C=ceil((D−1)/(A−1))ceil((D−1)/(B−1)).

Indeed a_{m+n}≥a_m a_n because largest fibers of each restriction concatenate inside a common fiber. For the other direction take minimizing schedules separately. Given the whole readings the first forward block is known modulo A^m, and the last reverse block modulo B^n. At most C pairs of choices exist by the wrap bound in 023, and they determine both other partial readings. Thus a_{m+n}≤C a_m a_n. Apply superadditivity and iterate both bounds at multiples of n. The positive rate from 115R/R-TWO-021 and the worst-design formulas of 037 bracket this computable limit. Enumerating finite schedules to length n recovers it within (log₂ C)/n. Supplying the total preserves the exponent by a factor at most n(D−1)+1.

**S-ONE-045 · Mixing signs strictly improves on both regular designs.** At A=B=2,

    0.226 ≤ β < 0.249 bits per digit.

The ordinary and alternating designs have rates log₂ r and (log₂ φ)/2 respectively, both larger. The three-on, three-off schedule +++--- repeated meets the upper bound for every horizon. The actual optimum inside the bracket remains open. The upper and lower certificates below are separate finite arguments. They use the label matrices of 038, derived from the two integer readings, and the positive vector cover idea of 116/TWO-3 through 116R/R-ONE-004.

#### S-ONE-046 · A complete set of forced prefixes

For every infinite relative-sign word with initial +, one of its first 37 nonempty prefixes has an attainable list of at least 2^(0.226 times its length). The certificate w226.txt has 33,276 rows. Each row gives a label word and an integer count. Divide each symbol by four taking the floor to get the sign bit. Run python3 -B replayword.py 226. The verifier builds transitions directly from the known digits d,e, enumerating possible source digit x for each state. It checks the list across allowed initial and final carries and raises the count to the thousandth power for an integer comparison. It also checks that the sign words are distinct, prefix-free, all start with zero bit, and their Kraft sum is exactly 1/2 (replay226.txt reports mass 1 relative to that initial bit). This covers the full binary tree with that initial bit. Complement all signs as needed. Cut successively, concatenating the witnessed choices and losing at most 36 terminal digits. Taking the limit yields the lower bound.

The generation method is optional for verification. Compile witness.cpp with g++ -O3 -std=c++17 -o witness and pipe python3 -B low.py 226 1000 38 into ./witness, saving standard output to w226.log and standard error to w226.txt. It traverses sign prefixes and joins undominated vectors from each end. The sole dependency of the verification is the resulting witness file and the integer transition equations. This avoids trusting the search pruning.

#### S-ONE-047 · A six-phase integer upper certificate

For each phase of +++--- the file cp2.dat lists nonnegative nine-entry row vectors scaled by S=10^10. There are respectively 325,273,258,326,271,252 rows. All coordinates after division by S are at most one, and all unit vectors are present. For every row v in scaled integer form and each allowed digit-pair matrix G at that phase, a line of index and coefficient pairs (i,n_i) uses next-phase integer rows u_i. Form the coordinatewise positive part

    e = (S vG − Σ n_i u_i)_+.

Adding unit-vector corrections gives a dominating positive combination of normalized next-phase vectors for (v/S)G at total weight

    (S Σ n_i + Σ e_j) / S².

python3 -B checkcover.py cp2.dat checks every row, every allowed label, and the phase wrap by integer operations. cp2.txt gives maximum numerator 118800000090000000000 and denominator 100000000000000000000. Thus with γ=1.1880000009 every prefix of length n has list at most γ^n by induction on positive combinations, starting with the specified unit row and ending with a coordinate projection. The comparison γ^1000<2^249 is exact (even 1.188001 satisfies it).

The proposal used a numerical simplex search in envelope.cpp, trying domination by convex combinations at growth 1.188 and adding uncovered rows. Compile with g++ -O3 -std=c++17 envelope.cpp -o envelope and run ./envelope +++--- 1.188 cp2.dat. The numerical search is not part of the integer implication.

#### S-ONE-048 · Corrections and computational boundaries

The first cover.cpp proposal used rounded rows during the numerical basis search. cp1.log displayed 1.188, but exact checking of cp1.dat required a bound above 1.77 (cp1.txt). That proposal was discarded. Deferring rounding until export in envelope.cpp supplied cp2.dat. All coordinate deficits are explicitly included in 047. Other trial growth factors and periods in envelope_scan.sh, envelope_scan.txt and p1.186.log through p1.187.log reached search limits. This supplies no exclusion of a better design. period.cpp and period.txt show the preliminary finite row growth at six periods, including the distinction between the largest entry and largest row sum.

least.cpp and least.txt give exact finite minima through n=20 by the 038 method grouped by sign word. At 18 the unique normalized minimizer is +--++----++++--++- with maximum eleven, and at 20 the minimum is 17. Short prefix witnesses in barrier.cpp and lazy.cpp (low21.txt, low22.txt, low225.txt) preceded 046. The 0.225 witness in w225.txt also replays (replay225.txt, depth 34). The first 0.23 search to depth 32 was inconclusive (low23.txt). Prefix tests 0.227–0.230 still left an uncovered branch at depth 38 (w227.log, low228.txt, low229.txt, low230.txt). These are finite limits of the prefix argument. The native menu has no two-ended sign optimization or polytope-cover operation. The certificate verifiers are independent integer checks and have no native keys, returns or control_outcome.

## Part IV · One bit per step without knowing the sensor schedule

**S-ONE-004.** A recorder can compress a history before learning which half of each reading the observer kept. For the ternary Gaussian rotation in 116/TWO-3,11 and 116R/R-ONE-004,012,387, a single binary table handles every sensor schedule, including adaptive choices. For n≥1 let B(n) be the least number of side messages guaranteeing exact recovery of all input pairs. The encoder knows the input alone. The decoder knows the sensor choices and readings. With zero starting carry,

    2^(n+1)+(−1)^n ≤ B(n) ≤ 3·2^n, improved to 9·2^(n−2) for n≥3 in 005 and 33·2^(n−4) for n≥5 in 035.

Thus the exact asymptotic rate is one bit per step. The price of withholding the entire schedule from the encoder is at most one bit in total compared with the worst known schedule. The lower bound applies 115R/R-TWO-193's fiber counting to the alternating zero transcript of 116/TWO-11. The upper bound uses a new carry coloring. Even the receiver need only keep two prefixes after one reading of lookahead.

#### Reconstructing the encoder and certificate

Digits x,y,X,Y are balanced trits. With Gaussian carry c initially zero set z=c+(3−4i)(x+iy)/5, emit X+iY congruent to z modulo three and move to (z−X−iY)/3. Sensor 0 keeps (x,Y), sensor 1 keeps (y,X). Let C=(3−i)c, in integer real and imaginary coordinates. Call two carries neighbors when their C difference is ±2 or ±2i. The bit tag floor((Re C+Im C)/2) mod 2 separates neighbors.

For the first n−1 positions send a bit indexed by entering carry and input pair. The rows in blind.txt give carry index, C, tag and nine bits in lexicographic (x,y) order from (−1,−1) to (1,1). Finally send the tag of the carry entering the last position and x+y modulo three there. For n=1 omit the constant tag.

Here is the complete finite construction supporting the all-length induction. Build the 21 reachable states by the retained SAMcalc 3.1.0 carry_table in 116/TWO/samcalc_v3_1.py:4696 onward, using the edge labels of 116/TWO/scan.py:1–12. Take ordered pairs of distinct transitions starting at equal or neighboring carries. Require agreement under at least one sensor, and that their destinations admit some pair of transitions agreeing under at least one sensor on the next step. Of 1,260 ordered pairs, 540 have destinations that are not neighbors (including identical destinations). Join those transitions by edges in a graph on 189 vertices. Alternating bits along edges by breadth-first search succeeds. Of the 1,260 pairs, 348 share a bit, all with neighboring destinations. Run python3 -B blind.py from this peer folder to regenerate blind.txt. This independent exhaustive check uses exact retained transitions. The installed menu has no Gaussian schedule coloring operation. No native key, return or control_outcome applies.

Inductively any distinct compatible prefixes through step j<n with matching side bits and a common possible reading at j+1 end at neighboring carries. At the first difference the two edges start at the same carry. Thereafter they start at neighbors by the previous step, so remain distinct edges. The graph check applies in both cases. No three points are pairwise neighbors since tags differ on each such pair. The final tag therefore isolates one prefix and the final trit recovers its missing coordinate. For a streaming decoder extend the at most two retained prefixes, pruning those unable to produce the next reading. This takes constant work per position plus storage for the surviving histories. The check uses existence of some common next reading, so the encoder needs no lookahead. A deterministic adaptive schedule supplies the same comparisons along each transcript.

The finite optimum for general n remains open. The constructions below give sharp short cases and describe how much the encoder can save when the schedule family is small.


**S-ONE-001.** Five symbols suffice and are necessary for two consecutive input pairs when the decoder sees three consecutive readings and knows the starting carry. The encoder sees only the two input pairs. The same message works for every choice of the three sensors, including choices made in response to readings.

In 115R/R-TWO-021 and R-TWO-193 a single large fiber forces extra bits to distinguish histories. Apply that counting argument to the balanced Gaussian rotation of 116/TWO-14 (116R/R-ONE-015, R-ONE-387). Here we can go further and attain the bound without telling the encoder which fiber matters. These models share a counting argument, with different arithmetic and observers.

Write input digits as x+iy and output as X+iY, low first, with all coordinates in {−1,0,1}. Output is multiplication by (3−4i)/5 modulo powers of three with the known entering carry added. Sensor 0 reports (x,Y), sensor 1 reports (y,X). Send

    x₀+y₀−x₁+y₁ mod 5.

Compare two histories with equal readings. If their first inputs coincide, equal messages force equal second inputs since only one coordinate can differ there and its difference has magnitude at most two. Otherwise a repeat at the first boundary is impossible. The second reading by the same sensor would see the first hidden change multiplied by 1/5 modulo three, a unit. Normalize the first two input differences as ia,c for start 0, or a,−ic for start 1. The latter is the former rotated by −i. Equal messages give a=c because |a−c|≤4.

In normalized coordinates the output differences are b,id at the first two positions. Initially b≡−a mod 3, and equality follows because the next hidden output is imaginary and the next input real contributes zero real output modulo three. Thus b≡4a/5≡−a mod 9, with |b+a|≤4. If the third sensor switches back, the imaginary output difference through three places vanishes except for 3d, hence d≡(a−4c)/5 mod 9. With c=a this is −6a mod 9, outside [−2,2] for a=±1,±2. If it repeats, the real output through three places is b modulo 27, so (4a+9c)/5≡−a mod 27, forcing a+c≡0 mod 3. Again c=a is impossible. This establishes unique recovery by enumerating compatible inputs.

At zero carry, alternating 010 with zero readings leaves 15 full histories by 116/TWO-11, reviewed at 116R/R-ONE-012. Each prefix has three final completions, leaving five distinct prefixes. Independent finite check pair.py and pair.txt use the retained SAMcalc 3.1.0 transitions in 116/TWO/scan.py and samcalc_v3_1.py lines 4683 onward. All 21 carries and eight schedules passed. The histogram counts distinct prefixes per reading triple across carries. The installed Duck 2.3.5 core 0.11.3 menu has no Gaussian schedule coloring operation. No native key, return or control_outcome for this check.

**S-ONE-002.** Decode successive disjoint pairs with one reading of lookahead, updating carry exactly. Send x+y modulo three separately for each remaining position. For n≥1, q=floor((n−1)/2), the alphabet is 5^q 3^(n−2q), giving log₂(5)/2 bits per step asymptotically. Lower bound 2^(n+1)+(−1)^n messages follows from the alternating fiber. For n=3 the bounds coincide.

**S-ONE-003.** For any two possible fixed schedules and odd D in TWO-14, the exact blind alphabet for complete history recovery equals the larger maximum list. Make each input an edge between its two transcripts, preserving parallel edges. Pad the two vertex sets to equal size, pair missing degree slots until regular of degree Δ equal to the largest list. Every subset on the left has at least as many neighbors by counting incident edges. Hall's theorem supplies a perfect matching. Remove one matching at a time to color with Δ symbols. Each transcript sees distinct colors, and the largest fiber forces Δ. This construction may require enumerating D^(2n) inputs. It applies equally to two known deterministic adaptive policies using their actual transcript degrees.

### S-ONE-005 · A smaller opening alphabet

For n≥3 replace the first two binary symbols of 004 by one of three symbols. This gives **B(n) ≤ 9·2^(n−2)**. Enumerate the 81 two-step inputs from zero in lexicographic order, with x preceding y. For distinct paths agreeing under some choice of sensor at each step and admitting some common third reading, require unequal symbols if their final carries are not neighbors. The resulting graph has 288 directed constraints. Its three-coloring is the final line of launch.txt, reproduced and checked by python3 -B launch.py using block.py and blind.py. Two colors cannot suffice for this invariant since five prefixes fit the alternating zero record with lookahead and each color admits at most two by the neighbor tag. Now resume 004 at the third step. This saves a fixed factor 4/3. At n=3 use 001 for the still sharper answer 15.

### S-ONE-006 · How much information the side stream carries

Consider 004 without opening compression under independent uniform trit pairs. The 21 carry weights in blind.txt order are

    (20,3,8,3,8,8,3,8,3,12,12,12,1,1,12,1,1,1,1,1,1)/120.

These weights are stationary by direct multiplication (stationary.py via bias.py, stationary.txt). All states are reachable from zero and have positive stationary mass, hence communicate. The self-loop at zero gives convergence from zero. Each row has four or five ones. The stationary probability of a one is 13/27. Among binary tables satisfying the 540 constraints this is as far from 1/2 as possible. Each connected component can only flip its two labels. Exhaustion of 2^12 choices up to global complement on 13 components gives counts between 520 and 560 of 1080 equally weighted units.

Let h be binary entropy in nats. The entropy per bit in the stationary stream lies between h(4/9) and h(13/27), strictly below the latter. Conditioning additionally on the entering state gives the lower bound at each step. Consecutive bits have joint counts (2620,2420,2420,2260)/9720, so conditioning on the previous bit strictly improves the marginal upper bound. The same bounds hold for limiting inferior and superior from zero by convergence of the carry law. The endpoint tag and trit cost only bounded additional entropy.

The lower endpoint equals the entropy of the size label in 116/TWO-4, by equal probability vectors up to permutation. The random variables differ. Here the carry determines which bit value is more likely. The distinction parallels the marginal and joint accounting in 115R/R-ONE-191 C1. Its uniform fiber hypothesis does not hold for the side stream.

Duck 2.3.5 core 0.11.3 GEN5_ENTROPY, 128 bits, both COMPLETED with CERTIFIED_ENTROPY and absent control_outcome. For each line divide the displayed integer and that integer plus ten by 2^128 for the two endpoints in nats.

- ONE_GIVEN_CARRY (4/9,5/9) 233760911268276755602485609119863836823. See cond.json, cond.submitted.json, cond.return.json.
- ONE_BLIND_ENT (13/27,14/27) 235632320011351500769068293482836208055. See ent.json, ent.submitted.json, ent.return.json.

The full returns were copied from campaign 20261229T224543Z native_returns after the display cut at 12,000 characters.

### S-ONE-014 · Exact short codes and the first linear obstruction

In the ternary blind problem of 004 the list lower bound is tight through n=4. For n=1 use the sum trit. For n=2,3,4 send the final sum trit and a scalar on the preceding pairs modulo 3,5,11 respectively. Truncate the following at n−1 terms.

    (x₀+y₀) + (−x₁+y₁) − 3(x₂+y₂).

short.py and short.txt certify this for all 21 entering carries. Track both carries of a candidate collision, a flag for different prefixes and the accumulated residue difference. Keep a transition only if some sensor agrees now and some common reading is possible next. These choices are existential and can be made separately at each place because the next step itself checks for agreement. No differing flag with final zero residue survives. The n=3 instance is also derived in 001. Since the alternating list size exceeds 2^(n+1) for even n, 004 gives the exact minimum fixed binary length n+2 for every positive even n.

**S-ONE-015.** At n=5 the analogous design fails even from zero. There is no linear form modulo 21 on the first four input pairs which isolates the prefix with one reading of lookahead. This obstruction concerns that architecture. In particular the next candidate term 5(x₃−y₃) already fails in the all-carry test (short.txt). To verify the stronger zero-start exclusion run `python3 -B -c 'from exhaustive import *;calc(4,[0])'`. With the retained edges, auto.py and exhaustive.py generate the 800 nonzero ordered difference vectors compatible through one extra reading. Each forbids a zero dot product. Every signed coordinate unit vector occurs, so zero coefficients are excluded. Multiplication by a unit modulo 21 normalizes the first coefficient to 1, 3 or 7 by its gcd with 21. For each vector the last nonzero coordinate is ±1 or ±2, invertible modulo 21. Once earlier coefficients are assigned it forbids exactly one value there. Recursive enumeration removes only these forbidden values and finds no solution (exhaustive.txt). The first search linear4.txt fixed the first coefficient to one, superseded by the three gcd cases.

#### S-ONE-016 · Failed compression routes and what they test

The base-two positional hash with rotating signs already collides after two positions (auto.py, auto.txt). searchcode.py and merge.py sought rotating linear digit forms on inputs and outputs, tracking paired carries and residual hash. Neither displayed a successful table in the tested coefficient loops through seven (searchcode.txt, merge.txt). Their parity filter and stopping conditions are exploratory. The merge check can even mark a coinciding edge following a prior merger and was only a diagnostic. The direct carry graph in blind.py replaces this search. differences.py, xor.py and direct.py are the earlier graph experiments. direct.py removes the dependence on the experimentally pruned carry set by checking actual possible next readings.

The two-opening-trit search in special.py tried one color forcing identical prefixes plus two colors forcing neighbors. It found no such split (special.txt). relax.py tried allowing the latter two classes more differences, requiring opposite tags on compatible distinct prefixes and a feasible one-bit transition back to neighbors. Its specific search also failed (relax.txt, 955173 recursive calls). The simpler three neighbor classes in 005 work. Starting with two neighboring possible carries, the largest lists through one to five further positions were 6,12,24,48,96. At axial distance four the numbers were 6,9,18,33,66 (suffix.py, far.py, suffix.txt, far.txt). These aggregate all starting carry pairs of the given type. This explains why retaining two candidate states can cost a full additional bit. These are independent finite diagnostics on the same retained edges. No native key, return or control_outcome. The n=5 case is resolved in 034 and the n=6 case in S-THREE-033. See 076 for the seven-step bounds.

### S-ONE-034 · Sharp at five readings, by a nonlinear table

The obstruction of 015 is now separated from the original problem. **B(5)=63.** There is a 21-symbol prefix code despite the impossibility of a linear one modulo 21. Send the symbol in t4.txt indexed from zero by the first four input pairs as a base-nine word, earliest pair most significant, digit 3(x+1)+(y+1). Append the sum of the last pair modulo three. The lower bound is the alternating list in 116/TWO-11,116R/R-ONE-012.

For construction, join two distinct four-pair inputs when they give identical readings along some common four-sensor schedule and their carries admit a common fifth reading. Testing zero as the next input suffices: the visible output is an affine function modulo three of the visible input with a carry-dependent offset. There are 133392 undirected edges on 6561 vertices (blindgraph.py, graph4.txt, graph4.dat). A search using saturation ordering and tabu recoloring reached zero conflicts at step 338465. Reproduce with python3 -B blindgraph.py 4, g++ -O3 -std=c++17 tabu.cpp -o tabu and ./tabu 21 1 < graph4.dat > t4.txt 2>tabu4.log. Search paths can depend on the compiler. Independent verification without graph construction uses python3 -B verifylabels.py 4 and checks all 59,049 full histories for each of 32 schedules (verify4.txt). An adaptive record fixes its realized schedule. THREE also found a 21-color assignment (../THREE/blind/c21, peer note at 1932 s), an independent search sharing the arithmetic model.

#### S-ONE-035 · Only a small excess at every longer length

For n≥5, B(n)≤33·2^(n−4). The ratio to the largest list has limiting upper bound 33/32. Apply a relaxed graph for the first four pairs. Drop edges where the two ending carries are neighbors in 004. The remaining 64,836 undirected edges have an eleven-coloring nt4.txt with the same indexing convention. With a common fifth reading and common color, surviving prefixes end at pairwise neighboring carries. This needs at least eleven colors because the 21 prefixes of the alternating zero reading admit at most two per color. Resume 004 at the fifth pair, sending n−5 bits, a tag and a final trit. The sum trit itself need not encode the tag.

Run python3 -B neargraph.py 4, then ./tabu 11 1 < near4.dat > nt4.txt 2>nt4.log. The search reached zero at 17903 steps. Independent verification in launchverify.py and launchverify.txt checks every schedule and next reading, including 38,841 repeated label and record occurrences. All such repeats are neighbors with distinct tags.

#### S-ONE-036 · Search boundaries

These checks use retained SAMcalc 3.1.0 via pairbase.py. Duck's menu lacks a labeled Gaussian carry graph coloring operation. No native key or control_outcome applies. color.cpp with a local recoloring rule stopped with 148 conflicts on the full four-pair graph, best 112 (color4.log, empty c4.txt). The saturation and global search in 034 succeeded. An oriented input and carry linear search using carrylinear.py and orientedsearch.py returned no solution under its parametrization (orientedsearch.txt). mixed.cpp sought one rigid color plus ten relaxed colors on the same graph to improve 035. It ended with 73 conflicts (mixed4.log, empty mixed4.txt). A full five-pair prefix trial for six readings reached 24 conflicts and ended at 28 (blindgraph.py 5, graph5.txt, graph5.dat, tabu5.log, empty t5.txt). These searches alone give no impossibility conclusion.

For 036 the relaxed six-pair opening (transitions.py, next.dat, large.cpp invoked with 6 43 1, nt6.log) reached 467 conflicts at best and ended with 477 after five million steps. This is a search limitation. The certified four-pair opening 035 remains in effect.

### S-ONE-076 · Finite coding handoff

The same arithmetic and a different search now give **B(6)=129** in S-THREE-033, superseding the n=6 search limitation in 036. The 43-color table on five-pair prefixes together with a last sum trit reaches the alternating fiber lower bound. THREE also verifies B(5)=63 by a separate table. See ../THREE/REPORT.md S-THREE-033 and ../THREE/blind/{c21,s215,validate.py,c21check,s215.check}.

At seven readings S-THREE-046 gives **255≤B(7)≤259**, improving the earlier 261 of S-THREE-037. Assign three distinct message labels to each six-pair prefix, one per possible final sum trit. Prefixes compatible up to the last lookahead must receive disjoint sets. A spare label can then be shared among otherwise separate palettes. The receiver identifies the prefix first and interprets the final trit within it. See ../THREE/blind/{code259,cert.cpp,cert259.out}. This is a peer result, using the same underlying transitions. The finite optimum at seven remains distinct from the asymptotic one-bit law in 004.

### S-ONE-017 · Exact extremes with a prescribed number of switches

For 116/TWO-14 and 116R/R-ONE-015 let s be the number of switches, d=n−s, and write a_i for the number of switches in each alternating piece (possibly zero). For odd D=2h+1≥3 put W₀=1. Let W_a count a-letter walks on −h,…,h satisfying |u|+|v|≤h across each edge. The parent formula is D times the product of W_{a_i}. For positive a,b,

    W_{a+b} < W_a W_b ≤ D W_{a+b−1}.

Deleting the joining edge gives strictness on the left since both ends can independently take h. Identifying the two endpoints gives the right inequality. Indeed the counts of walks ending at u decrease with |u| by summing over the allowed neighbors. Therefore the sum of products of the two endpoint vectors is at least the product of their sums divided by D, by summing their pairwise difference products. It is strict if both lengths exceed one, since then each vector separates zero from h.

Thus for s>0 the smallest possible maximum list is D W_s, exactly one nonempty switch cluster. The largest is D^r W_{s−r+1}, r=min(s,d), exactly r positive clusters with at most one longer than one. To maximize, first split whenever a zero piece and a length at least two coexist. Then replace two lengths exceeding one by 1 and their sum minus one. Both changes strictly increase the product. At s=0 every list maximum is D. This sharpens the ternary isolated-switch statement in 116/TWO-12 (116R/R-ONE-013) to all switch budgets and odd widths. It also distinguishes the role of cuts from 009, where a separate chain consumes an extra physical position.

## S-ONE-077 · Evidence and replay record

All ten admitted calculations have complete returns. For each task the files stem.json, stem.submitted.json and stem.return.json retain respectively the operands, submitted binding and return. For the seven log tasks the stem equals the key. Engine Duck 2.3.5, core 0.11.3, campaign 20261229T224543Z.

| Result | Native key or keys | Operation and bits | Return | control_outcome |
|---|---|---|---|---|
| 006 | ONE_BLIND_ENT (stem ent), ONE_GIVEN_CARRY (stem cond) | GEN5_ENTROPY 128 | COMPLETED, CERTIFIED_ENTROPY | absent |
| 021 | ONE_HITTING_22 (stem hit) | GEN3_COMPLEX_SOLVE 192 | COMPLETED, CERTIFIED_SOLVE | absent |
| 026 | ONE_TREE_LOW, ONE_TREE_HIGH, ONE_LN_TWO | GEN5_LOG_EVALUATE 192 | COMPLETED, CERTIFIED_LOG_EVALUATION | absent |
| 053 | ONE_DIM_LO, ONE_DIM_HI, ONE_LN_THREE | GEN5_LOG_EVALUATE 192 | COMPLETED, CERTIFIED_LOG_EVALUATION | absent |
| 055 | ONE_OVERLAP_16384 | GEN5_LOG_EVALUATE 192 | COMPLETED, CERTIFIED_LOG_EVALUATION | absent |

Run python3 -B reconcile.py from peers/ONE. The closing replay compared all ten native copies byte for byte with the engine returns and compared the submitted payloads with the executed payloads. It matched 19 local check outputs and all seven regenerated logarithm worksheets. An additional pass with bash recheck/secondary.sh matches nine more saved outputs, including the horizon checks in 021 and the recompiled finite bridge in 038. See recheck/secondary.txt. See reconcile.txt for the individual comparisons and SHA-256 values. The recheck/ folder holds regenerated operands. These checks use retained returns without sending duplicate calculations.

As an additional check on 055, python3 -B verify_transfer.py compares 514 branch values at the 257 endpoints of a coarser ratio mesh with the exact quadratic recurrence of 116/TWO/distribution.py and dimprobe.py, evaluated with SAMcalc 3.1.0 at 120 trits. Every value lies within the fixed-point bounds. It also checks the direction transitions of 060,068,073 for all 6144 classes modulo 4096 for each matrix orientation. Direct lifting gives 4096 one-lift and 2048 two-lift cases in each. See verify_transfer.txt. The comparisons share the recurrence and constants. The entropy and dimension arguments are mathematical derivations, and the interval and integer checks establish the numerical bounds they use.

**S-ONE-078 · Parent calculation replay.** The h, χ and H₁₉ endpoints used here are those of 116/TWO-92. Run bash recheck/parents.sh to replay the inspected calculation on its retained SAMcalc 3.1.0 version in recheck/parent/. The dimension.txt output is byte-identical to both 116/TWO/dimension.txt and 116R/THREE/irr/dimension.txt, with SHA-256 9211339000a557c5a67796f1765be2e18d83450bab28f9a350d2a59d1ab05661. The original whole-module comparison stopped at the shorter review copy of collisionentropy.py. The four imported review helpers omit their standalone demonstration blocks under the main guard. Checking their imported definitions gives exact agreement. See recheck/whole_module.err, recheck/parents.sh and recheck/parents.txt. The three runs share the same calculation.

The files CONNECTIONS.md, RESULTS_INDEX.md and UPDATE_INDEX.md map the findings, dependencies and proposed tooling improvements. The main remaining questions here concern the exact minimum sign-design rate in 045, finite blind code sizes starting at seven in 076, and the effective convergence and decoding costs of 075.
