# ONE · Two forbidden words measure the work of a turn

Three equal spins cost zero turns. An isolated center costs two. A triple with unequal endpoints costs one. **A clock driven by the base-54 digits of successive least common multiples spends one turn at every step if and only if ordinary RH holds.** The arithmetic bound that would force this forever remains open (ONE-168, ONE-202).

Read 0011 cyclically. Its triples 001, 011, 110, 100 each cost one turn. On the native octahedron the successive pair states go around once. Inverting every other bit exchanges all zero and double costs, including on overlapping triples. In the measured 80-edge contour, forward motion cost 76 turns and reverse motion cost 84. Four turns saved correspond to one enclosed zero when the phase steps resolve the contour.

**Keywords** — Riemann hypothesis, octahedron, quarter turn, alternating inversion, forbidden triples, work, base 54, least common multiple, Hankel determinants, precision, primorial, positive mixtures.

## What changed the investigation

The initial question was how many edits it takes to shorten a run of arithmetic memory. Treating the hits as jobs with deadlines gave a way to count those edits. A different question then became useful. How much information about the zeros can survive if the sender keeps just one bit at each integer? Neighboring averaging depths turned that record into matrices. Their signs separate oscillations and their determinants measure amplitudes.

The link between the forbidden words of FOUR-119 and THREE-95 suggested reading the work of the transition itself. Their two arithmetic inputs have a common carrier after alternating inversion. Their phase records are linked by a logarithmic derivative, modulo a holomorphic term. A separate clock imposes both exclusions at once. The raw records of the two earlier observers need not agree term by term.

For the clock, start with b₀=0 and let b_j be the number of base-54 digits of lcm(1,…,j) minus one. Subtract twice the value at half the index rounded down, then sum twice from the start to obtain T_j. The phase for the unit-turn test is π(1/4+3T_j/j^(5/2)). Read the sign of its cosine after subtracting j quarter turns. The exact peak through 16384 is |T₂₆|/26^(5/2)≈.0649852. Gain three gives 16382 consecutive unit costs in this test. Gain four gives exceptions at centers 23 and 35. The all-time implication from RH uses an integrated explicit formula with a separate startup check. The converse uses the work series and its residues.

## Reading map

[Technical derivations](#one-appendix) · [Reproduction register](#one-reproduce) · [Open questions and corrections](#one-open)

| Question | Result and scope | Where to look |
|---|---|---|
| [What does the turn conserve?](#one-turn) | Paired work sums to two. Closed-loop savings give four times the degree. Unscaled work sees every nontrivial zero as a pole. | ONE-163–170, QUARTER.md |
| [What survives damage and sparse sampling?](#one-damage) | Exact edit threshold on RH. A record-only bit eventually saturates off RH and recovers critical multiplicities on RH. | ONE-171–179, EDIT54.md and DRIFT.md |
| [Can one retain multiplicities without RH?](#one-multiplicity) | Three adjacent determinant ratios recover the whole divisor in limits, even with upper substitution density below one half under the stated repetition scheme. | ONE-180–184, FACTOR_CLOCK.md |
| [What can be certified at a finite height?](#one-height) | 95 real moments at 32 certify all six upper zeros through height 40, without supplied zero coordinates. The general test detects displacement at least 2^(−T) through height T. | ONE-185–190, VERTICAL.md and RESOLUTION.md |
| [How does measurement location affect precision?](#one-precision) | In specified symmetric models the total precision ranges from linear to quadratic. The final permitted midpoint changes the order of cost. | ONE-191–201, RESOLUTION.md, ACCESS.md and CLEARANCE.md |
| [What can be read directly from integers?](#one-integer) | A prime product fits into N bits universally iff RH. The count of trailing zeros of the maximum drops infinitely often iff RH. | ONE-84–97,120–131,133–142 |
| [Why does an unsigned payment fall short?](#one-cover) | A positive price gap for binomial covers, followed by a signed factorial approximation whose rate measures the zero edge. | ONE-98–119,132,143–147 |
| [What can be learned from positive averaging?](#one-positive) | A degree staircase records multiplicities. A separate one-bit fit predicted four points checked by independent eta disks. | ONE-148–162 |
| [Where did the methods start?](#one-repair) | Legal repair, short binary records, moving contours, real moments, trit work and integer windows. | ONE-1–83, including the technical appendix |

These are results of this investigation with technical provenance in RESULTS_INDEX.md. The independent SAM route uses no earlier tensor inequality, Schanuel assumption or other unproved premise as the decisive estimate. Every RH-dependent direction is identified. None of the finite computations supplies the uniform no-trigger bound. The model precision theorems address a specified observation problem and leave the arithmetic of actual ζ separate.

<a id="one-turn"></a>

# A native quarter turn, a signed work record and a contour count

## ONE-163 · One triple is one native action

Represent a binary word by spins ±1. On a triple (a,b,c) let

    q=b(a+c)/2,       W=1−q.

The flat triples cost zero, the four with opposite endpoints cost one, and the two isolated centers cost two. This cost is exactly a SAMcalc 3.4 octahedral action. Encode the current pair (a,b) by an OctahedronTile with upper ring signs (a,−b,−a,b) and lower ring all −1. Then gaussian_scan is z=a+ib. A positive Z turn rotates the upper signs right, taking z to −iz. The unique command in 0,1,2,3 taking this tile to the one for (b,c) is W, since

    b+ic=(−i)^W(a+ib).

All intermediate upper rings have two ones, so the moving face differs from exactly two of the other three at every offset. The lower ring contributes nothing. Thus command_action_twice returns exactly 2W. The same phase identity holds in F₃[i] and retains all four states. This is an encoding into the native W8 receiver, not an identification with the particular historical tile 67.

For arbitrary overlapping triples, alternating inversion s_j↦(−1)^j s_j negates both adjacent products and changes W to 2−W. It conjugates the flat and isolated families, preserving total paired work two per step. Requiring both exclusions in the same stream forces W=1, the four-cycle on tiles 6,12,9,3 in that order. All eight triples can also be placed on the eight face normals by the bijection (a,b,c)↦(a,b,ac). Ordinary steps share one axial ring. In this folding complement is an axial half turn. It cannot simultaneously be the geometric antipode since antipodes exchange the two rings. The edge midpoint geometry in ../FOUR/outbox.jsonl records 112–113 retains antipodes.

This explains the overlapping-word observation. To connect the arithmetic sources, one also needs their phase clocks.

## ONE-164 · A common carrier and an exact discrete integral

Take any real phases φ_j and observe

    s_j=sign Re[ (−i)^j exp(iφ_j) ].

A tie can take either sign. Choose the nearest representative angle θ_j in jπ/2+πℤ with the observed sign and |θ_j−φ_j|≤π/2. On any run with |φ_{j+1}−φ_j|<π/2, consecutive θ change by an odd multiple of π/2 with absolute value strictly below 3π/2. Thus

    θ_{j+1}−θ_j=(π/2)e_j,     e_j=s_j s_{j+1},
    1−W_j=(e_{j−1}+e_j)/2=(θ_{j+1}−θ_{j−1})/π.

The cumulative native saving therefore measures the change of phase in quarter turns to within a bounded endpoint error. If all phase increments are strictly positive and below π/2, W=2 is impossible since θ_{j+1}−θ_{j−1}=−π would contradict endpoint errors. Similarly negative increments exclude W=0.

For FOUR-119 write b_i for the base-54 LCM digit index, d_i=b_i−2b_{⌊i/2⌋}, S_i=Σ_{l≤i}d_l, T_i=Σ_{l≤i}S_l, v_j=T_{j²}/j⁴. The original parity spin (−1)^floor(v_j+.7j) after alternating inversion is exactly this carrier with

    φ_j=π(v_j+.2j−.5),

taking the right limit at a tie in v. Indeed cos(π(v_j−.3j−.5))=sin(π(v_j−.3j)). The step bound 5/27 in FOUR, ../FOUR/BITS.md FOUR-116, places these residual increments strictly between 0 and π/2 on RH. Thus the original word excludes flats. THREE-95 in ../THREE/words.md uses this carrier with φ=ky+offset+arg η(x+iy) up to its controlled approximation. Its phase bound on RH excludes isolated symbols. The clocks differ. The carrier, work law and allowed orientation after alternation are identical.

## ONE-165 · A closed path counts saved actions

On a checkerboard of the type THREE-88 in ../THREE/spin.md, take any oriented even loop of length l starting at an even vertex. Read signs of the real coordinate on even vertices and imaginary coordinate on odd ones. Multiply successive signs by (−1)^floor(j/2), using the continued index when wrapping. This makes the carrier in ONE-164. At length 2 mod 4 the continued spins reverse, while their edge products are periodic. Then

    Σ_loop (1−W_j) = Σ_loop e_j = 4 times the discrete degree.

Here e_j is the directed black-to-white sign product and its negative on reversed edges. Interior contributions cancel in a union of squares. If a holomorphic function has no boundary zero and argument variation less than π/2 per boundary edge, the lifted θ above returns with exactly the full argument change. The positive orientation sum is therefore four times the number of interior zeros counting multiplicities by the argument principle. With bounded phase measurement error ε require edge change plus 2ε below π/2. This identifies the checkerboard degree as native action saved relative to one turn per step. The opposite orientation changes the sign of the saving.

## ONE-166 · The common arithmetic driving term

Let L=log 54, F(s)=1−2^(1−s), η(s)=F(s)ζ(s). For Re s>1, with Δ the first backward difference,

    D(s)=L Σ_{n≥1} Δd_n n^(−s)=F(s)(−ζ′/ζ(s)+E(s)),
    E(s)=s∫₁^∞ (L b_{⌊t⌋}−ψ(t)) t^(−s−1)dt.

The equality follows from prefix summation and dilation by two. The bracket is bounded by L, so E is holomorphic throughout Re s>0. In particular Fη′=(F′+FE−D)η by continuation. This is a source relation beyond the alternating inversion. The base-54 ledger supplies the logarithmic derivative of the eta phase modulo an explicit analytic term.

The same relation survives sampling at the squares used in FOUR-119, in the form

    2L s(s+1)(s+2) Σ_{k≥1} v_k k^(−2s−1) = D(s) + holomorphic error on Re s>0.

More precisely the identity begins in Re s>1 and the difference extends holomorphically as stated. Indeed Δ³T_n=Δd_n with zero prehistory. Summing by parts three times transfers the differences to n^(−s), giving leading term s(s+1)(s+2)n^(−s−3) and error O_s(n^(−Re s−4)). Since d_n=O(n), S_n=O(n²), T_n=O(n³), the summed error converges locally uniformly on Re s>0. For f_n=T_n n^(−s−3), second differences there are O_s(n^(−Re s−2)) by the same bounds. Replace the discrete sum on each [k²,(k+1)²] by its linear trapezoid. The error is at most a constant times the cube of the interval length times the maximum second difference (sum the difference of successive slopes twice). This is O_s(k^(−1−2 Re s)). The combined trapezoid weight at k² is 2k apart from an initial correction, giving the formula. An arbitrary bounded additive error in v preserves it.

## ONE-167 · One action stream encodes the whole nontrivial divisor

For 0≤τ<1, fixed nonzero real gain g and any fixed θ use all integer times, with

    u_j=T_j/j^(2+τ),      φ_j=π(θ+g u_j).

Take the spins and native work from ONE-164. Then on τ<Re s<1 the meromorphic function

    P_τ(s)= L s(s+1)(s+2) Σ_{j≥2}(1−W_j) j^(τ−s) / [2g (s−τ) F(s)]

differs from −η′/η by a holomorphic function. The series starts on Re s>1+τ and the assertion concerns its meromorphic continuation. In particular at τ=0 every nontrivial zero, with its exact multiplicity, is visible in this one native action history.

To see this, PNT gives d_j=o(j), S_j=o(j²), T_j=o(j³). Hence Δu_j=o(1) for every such τ, and the lifted identity eventually applies. Writing A_k=Σ_{2≤j≤k}(1−W_j) gives A_k=2g u_k+O(1), including all early phase errors. Partial summation gives

    Σ (1−W_j) j^(τ−s) = 2g(s−τ)Σ T_j j^(−s−3) + analytic error on Re s>τ.

The next Taylor term times A_j=O(j^(1−τ)) is O_s(j^(−1−Re s)). The bounded endpoint error is harmless on Re s>τ. By ONE-166 with the unsampled T_j, P_τ=−ζ′/ζ plus a holomorphic function on the open strip. F has no zero there. Thus −Res_ρ P_τ=m_ρ. Integrating the holomorphic difference on the simply connected strip shows that the action determines η up to multiplication by an analytic nowhere-vanishing factor. Equivalently exp(−∫P_τ) on the punctured strip is single valued up to a starting constant and extends through the zeros with the original orders.

## ONE-168 · Gain three gives an all-time arithmetic criterion

Set τ=1/2, θ=1/4 and g=3. Then ordinary RH is equivalent to W_j=1 for every j≥2, also equivalent to W_j=1 eventually. If RH holds the unique absolute maximum of T_j/j^(5/2) is 224/26^(5/2), at j=26.

For the reverse implication, eventual unit work makes the work series a finite sum. ONE-167 excludes all right zeros. For the forward estimate put J(x)=∫₀ˣ(x−t)ψ(t)dt. We give explicit bounds to avoid any startup extrapolation. The classical once-integrated explicit formula at x≥1 gives

    ∫₀ˣ ψ(t)dt = x²/2−Σ x^(ρ+1)/(ρ(ρ+1))−x log(2π)
                      + c − Σ_{r≥1} x^(1−2r)/[2r(2r−1)].

This follows by the contour shift of ONE-95 applied to x^(s+1)/(s(s+1)), with c the residue at −1. At x=1 the left side vanishes. On RH, Σ |ρ(ρ+1)|^(−1)≤.047, and the final absolute sum is ≤log 2. Subtracting the identity at 1 bounds the absolute deviation from x²/2 by .047x^(3/2)+2x+1 for x≥1 (also valid below 1). Integration gives |J(x)−x³/6|≤.019 x^(5/2)+x²+x. Thus with U(t)=ψ(t)−2ψ(t/2),

    |∫₀ˣ (x−t)U(t)dt|=|J(x)−8J(x/2)|≤.046x^(5/2)+3x²+5x.

For x=j+3/2 each unit cell with integer left endpoint i≤j has integrated weight j+1−i. The last half-cell contributes U(j+1)/8. Also |Ld_i−U(i)|≤2L. Consequently

    |T_j| ≤ j(j+1)+[.046x^(5/2)+3x²+5x+2(j+1)log(j+1)/8]/L.

Dividing by j^(5/2) gives <.064 for j≥2048 (all terms decrease and L>3.98). For 1≤j≤2047 the exact finite check ONE-169 finds the stated peak. Hence |3u_j|<1/4 and every residual angle stays strictly in the first quadrant, forcing the quarter cycle. Gain 4 already incurs actions 0 and 2 at centers 23 and 35 in the finite source. The independent open step is to establish perpetual native unit work for gain three without assuming RH.

## ONE-169 · Direct SAMcalc replay

Run python3 -B quarter.py and python3 -B phase54.py. The former reads quarter_input.json, prepared by python3 -B quarter.py --prepare from ../FOUR/bitsquare.bin with count in ../FOUR/bitsquare.json and ../THREE/spineta.log rows 2–22. It uses OctahedronTile, gaussian_scan, F3i and command_action_twice at all four offsets. quarter.txt includes all eight transitions and 2040 overlap words of lengths 3 through 10. The 2896 FOUR symbols give 1736 ordinary and 1158 double actions, exchanged with zero actions by alternating inversion. On THREE's measured 21 by 21 grid, the 80-edge outer loop uses 76 work units forward and 84 backward. Two interior flips create charges +1 and −1 without changing the boundary work. The constant grid uses 80 in both orientations. This is a discrete replay of the supplied signs.

phase54.py reconstructs the base-54 ledger by channel.py and performs exact integer phase comparisons, choosing the right limit at ties. phase54.txt records the squared maximum 1568/371293 through 16384, successful unit-work checks at gains 1 and 3 and the gain 4 exception above. With τ=0 and gain 1 the only recorded non-unit center through j=16383 is j=19 (phase54_events.json). With gain 3 and τ=0 there are five. No native control_outcome was returned.

## ONE-170 · Finite transfer between native paths

Let Γ be a positively oriented rectangle [a,b]×[c,d] in the open strip τ<Re s<1, with no zeta zero on its boundary. For the native work of ONE-167 and an alternating eta path from ONE-165 on its sufficiently finely divided boundary,

    Σ_boundary (1−W) = −4/(2πi) ∮_Γ P_τ(s)ds.

Here the boundary and the arithmetic time series have distinct indices. The equality follows by residue and degree, with ordinary multiplicity and no RH premise. A closed loop of 80 edges with one net charge has action 76. The arithmetic time series yields this same integer in the limit by a finite prescription below. It does not require an oracle for meromorphic continuation.

Denote the unnormalized work series by G(s)=Σ_{j≥2}(1−W_j)j^(τ−s). Use 0≤τ≤1/2. G continues meromorphically throughout Re s>τ with poles only at nontrivial zeros. Before division by F in ONE-167, F removes the ζ pole and the other factors are regular there. Use rational rectangle coordinates for direct computation.

At accuracy index n, take the Taylor polynomial of degree n at 2 of the sum through j=2^(12n). Take l=⌊√log n⌋, at least one. Construct each of l access paths by moving vertically from 2 to 2+i y for each of l equally spaced interior midpoints y of [c,d], then horizontally to b+i y, then along the boundary to the starting corner and once around it. Split each segment into equal steps of length at most 1/l, using the minimum required number. At each step translate the current polynomial to the new center, discarding all degrees above half its prior degree, rounded down. Save the constants at the boundary mesh points. Multiply there by the known prefactor in ONE-167, use a left-endpoint contour sum for −∮P_τ/(2πi), and round the median real part across paths to the nearest integer. Multiply by four for the predicted saving. Output choices on finite ties can be arbitrary.

**Convergence.** The rectangle and the full access region are compact in Re s>τ and contain finitely many poles. The line through 2 and the boundary have positive clearance. Rejecting small fixed neighborhoods of the imaginary coordinates of poles excludes fewer than a third of the horizontal paths for all large n. No rejection needs to be computed. On the other paths G is uniformly bounded by some M on disks of radius 8r around every point, for some fixed 0<r<1/64. The original series at 2 has tail O(2^(−4n)) on the radius 1/8 disk by the coefficients ≤1. Cauchy estimates and truncation give starting polynomial error ≤2^(−n) on radius r eventually.

Inductively suppose the current degree is p and error on radius r at most 2^(−p). For a step ≤r/8 the translated error coefficients through degree p are those of the polynomial difference from the true Taylor polynomial of degree p, plus the translated analytic tail. The polynomial difference has coefficient bounds 2^(−p)r^(−j) for j≤p. After translation and truncation its norm on radius r is ≤(p+1)2^(−p)(9/8)^p by the binomial theorem. The analytic tail of degrees above p gives at most Σ_{j>p} M(9/64)^j after translation and truncation. The new true Taylor tail after degree ⌊p/2⌋ gives at most Σ_{j>⌊p/2⌋} M 8^(−j). Together these are ≤2^(−⌊p/2⌋) for p large. There are O_Γ(l) steps, so the minimum degree tends to infinity. The contour sums consequently converge uniformly on the good paths. The prefactor has no pole on the boundary, and the true integral yields an integer. This gives eventual exactness by majority.

The finite polynomial operations may also be made rational. Approximate starting coefficients and each boundary prefactor to absolute error 2^(−n³), using elementary series with interval remainders, and perform translations over rational complex numbers. Coefficient 1-norm amplification under translation by a step h is at most (1+|h|)^n and truncation is contractive. The total path length is bounded independently of n, so this extra error vanishes. The construction is an asymptotic finite algorithm with no input clearance or claimed practical stopping bound. The earlier 80-edge calculation tests the boundary side only.

<a id="one-damage"></a>

# Which parts of the work record are protected?

## ONE-171 · The precise amplification of digit errors

Consider changes to the observed increments Δb_m of the base-54 digit ledger, by +1 or −1 at selected sites. Write E(n) for the number through n. Require limsup E(n)/√n≤c. This is a receiver perturbation, with the unmodified LCM still the reference. For the sharp lower examples even the set of jump locations can be kept unchanged. Then

    limsup |T̃_n−T_n|/n^(5/2) ≤ cJ,
    J = (8+12√3)/(35√7)+4/15−8/(15√2) = .2003876166...

and the bound is attainable with either sign along any prescribed unbounded sequence after extracting a subsequence.

Indeed a unit increment at m adds to T_n the integer

    K(n,m)=R(n−m)−2R(n−2m),   R(j)=(j+1)(j+2)/2 for j≥0, zero otherwise.

Uniformly K(n,m)/n²=k(m/n)+O(1/n), with k(u)=((1−u)²−2(1−2u)_+²)/2 for 0≤u≤1. Put e(t)=max_{u≥t}|k(u)| on [0,1]. The i-th selected index m_i satisfies m_i≥(i/(c+ε))² for i large. Hence its normalized absolute contribution is bounded by e((i/((c+ε)√n))²)+O(1/n) in units of n². Divide the sum by √n and pass to the Riemann integral. The answer after sending ε to zero is c∫₀¹ e(z²)dz. The envelope is −k on [0,1/7], constant 1/7 on [1/7,3/7], and k on [3/7,1]. Integration gives J as stated.

For sharpness first fix a target n and a finite equal partition of z∈[0,1]. Give each bin (a,b] mass c(b−a) in units √n, placing it at a maximizer of |k| on [b²,1]. Replace each point by a small interval to its right, omitting zero-value bins. Intervals ending at 1 need no mass since k(1)=0. Each selected site in this bin is ≥b²n. Using floors for bin counts gives the prefix bound c√m, even if several placements overlap, since the eligible bins at m all have b≤√(m/n). Every fixed interval of positive relative length contains ≫n/log n primes by PNT, so choose distinct primes above 54², with signs aligning K with the desired direction. Each such digit increment was at least two, so the jump set is unchanged. Take ever finer partitions and smaller neighborhoods along a sufficiently rapidly increasing subsequence of targets. Earlier counts are negligible at and after the first placement of each new stage, with relative prefix error tending to zero. This proves sharpness, and also permits prescribed bounded positive stage budgets tending to c.

## ONE-172 · Sharp threshold for eventual native unit action

Assume RH for the threshold calculation. Put M=limsup |T_n|/n^(5/2). Then for every allowed modification the gain-three clock of ONE-168 is eventually unit-work if and only if

    c < c*=(1/12−M)/J,             .4057 < c* ≤ .41587.

Here the universal quantifier is over the edit class at budget c. More precisely below c* all modifications succeed. At or above it there exists one with infinitely many exceptions.

To bound M, use the once-integrated formula in ONE-168 and integrate its zero terms once more. Their absolute sum converges uniformly after division by x^(5/2), so the unit-cell identity gives

    T_n/n^(5/2) = −Σ_ρ (1−2^(1−ρ)) exp(i Im ρ log n) / [Lρ(ρ+1)(ρ+2)] + o(1).

The digit-floor error, last half cell and non-wave terms are O(n²+n log n) before normalization. The change from n+3/2 to n uses uniform continuity of the absolutely convergent wave. Thus M≤(1+√2)·.047/(14L)<.002032. Under c<c* the adjusted residual angle stays strictly inside the first quadrant eventually.

For the endpoint attack choose a subsequence approaching M in absolute value, with one fixed sign. At stage j use budget c*+1/j, align the edit contribution and make the combined approximation error in normalized units less than J/(3j). This is possible by ONE-171, also making old stages negligible. The result exceeds 1/12 in absolute value by at least J/(2j), but tends to 1/12. On RH the normalized value changes by O(1/n) per tick. Subtract successive normalized terms using T_{n+1}−T_n=S_{n+1}=O(n^(3/2)), T_n=O(n^(5/2)) and the mean-value theorem on n^(−5/2). Explicitly S_n differs after multiplication by L from the first integral of U up to n+1 by O(n), and the quadratic main terms cancel. Edited d changes by O(√n), hence the same S bound. By taking n sufficiently large the next tick is still outside the first quadrant. One parity must then differ from the clean quarter cycle. In the long gap before each stage there are clean-cycle runs because past edits are fixed and their normalized effect decays. Two consecutive clean spins force the entire future if all subsequent actions are one, so infinitely many non-unit actions occur. The limsup prefix budget is still c*. This addresses the boundary under a limsup budget.

If RH fails, no finite c can restore eventual unit work. The first-order source change in b is O(√n), giving a holomorphic error in the Δd series on Re s>1/2 by partial summation. The lift in ONE-167 still applies and a right pole persists.

## ONE-173 · Finite optimal placement

Run python3 -B edit54.py with dense.npy from ONE-40. At fixed n and budget E(m)≤⌊C√m/100⌋ for all m, consider only primes p>54². Scan p in increasing order, insert |K(n,p)|, and if the heap exceeds that prefix's capacity remove its smallest weight. This maximizes the absolute perturbation with free choice of signs. For every threshold the heap retains as many entries at least that threshold as possible. The recursive count is the minimum of the new capacity and the previous count plus the arriving threshold indicator. This upper bound is attained since removal always drops the smallest entry. Integration over thresholds gives optimality. This is a different use of the online deletion idea of ONE-9.

edit54.txt gives n,C,count,T_n,positive change,change divided by (C/100)n^(5/2), and whether the endpoint passes outside the allowed angle. At n=4194304, C=45 the ratio is .2000768518. The 921 edits in edit54_plan.json force a zero action at j=3231619 through n+20. Only one non-unit action was seen over this interval. This is a deliberately modified ledger. No control_outcome returned.

# A third clock that reports only new records

## ONE-174 · A phase with only one permitted orientation

Take the native receiver of ONE-163 with phases

    φ_j=π(1/4+u_j),      u_j=√j+T_j/j².

As before use spins sign cos(φ_j−πj/2), resolving ties by a positive phase perturbation. Let E_n=Σ_{j=2}^n(1−W_j) and P_n=max(0,E₂,...,E_n). Each of the following conditions is equivalent to the others.

* Ordinary RH.
* W_j never equals 2. Equivalently the spin stream never has an isolated symbol. Alternating inversion gives the equivalent no-flat test.
* W_j avoids 2 eventually.
* P_n=O(√n).

The first two clocks of ONE-167 and ONE-168 used, respectively, full-amplitude motion and square-root normalization. Here the deterministic √j drift is added to the full-amplitude motion. This produces an oriented path whose individual events remain informative on RH.

Unconditionally Δu_j=o(1) by PNT, so E_n=2u_n+O(1) by ONE-164. On RH, the integrated estimate of ONE-168 gives

    L|S_m| ≤ .114(m+1)^(3/2)+6(m+1)+5+2Lm

by integration of U through m+1. Thus |S_m|≤.11 m^(3/2) for m≥2048. With |T_j|<.064 j^(5/2) there,

    |T_{j+1}/(j+1)²−T_j/j²| ≤ .238/√j.

The sum of the bounds .11 and .128 applies by subtracting the denominators explicitly. Hence 0<u_{j+1}−u_j<1/2 there. ONE-164 excludes double work at centers j≥2049. ONE-179 covers the initial centers and the T bound gives P_n=O(√n). The converse follows from both signed peaks in ONE-175. In particular when RH fails the cumulative savings become unbounded below, impossible after a last double action.

## ONE-175 · The clock self-adjusts to the zero edge

Unconditionally P_n=n^(Θ+o(1)). On failure both signs of E through n have peak magnitude n^(Θ+o(1)). Here is a direct lower argument, without a spacing hypothesis.

Write U₀(t)=T_{⌊t⌋}/⌊t⌋² for t≥1, zero below 1. Its Mellin transform on Re s>1 differs from

    −F(s)ζ′(s)/[L s(s+1)(s+2) ζ(s)]

by a holomorphic term extending throughout Re s>0. This follows from ONE-166 before square sampling because integrating each unit interval adds a summable error O_s(n^(−Re s−1)). Each nontrivial zero gives a simple pole with nonzero residue, and the pole at 1 is canceled. The integrated formula of ONE-168 gives U₀(t)=O(t^Θ) by absolute convergence (Σ|ρ|^(−2) finite by the zero count), without RH. For any 0<h<Θ choose δ>0 small enough that the maximum of β−δ log|1+ρ| exceeds h and is attained by just one conjugate pair. Such δ exist since the positive list is finite locally and distinct upper zeros give distinct affine lines.

Apply m=⌊δ log n⌋ positive continuous averages C to U₀ as in ONE-148. On n/e≤t≤n the contour of ONE-150, with the transform just given in place of K/ζ, yields the leading pair

    2 Re [c_ρ t^ρ/(1+ρ)^m] + o(n^(β−δ log|1+ρ|))

for c_ρ the nonzero residue. The right-line unsmoothed transform is bounded absolutely by the defining integral, which suffices for the tail when m grows. The rectangle need only reach a real part between zero and h, avoiding poles. Since the log interval has length one and |Im ρ|>14, the leading real sinusoid achieves both phases. Positive averaging cannot exceed the original signed maxima through n. Let h increase to Θ. If Θ>1/2 the added drift and lift errors are negligible at the peaks. For Θ=1/2 the positive drift dominates uniformly by ONE-168. This establishes the stated exponents.

## ONE-176 · Arrival times have an almost periodic envelope

Let t_l be the first n with E_n=l, l=1,2,... . All exist by ONE-175 and unit increments at most one. Then log t_l/log l→1/Θ. On RH define

    A(y)=−Σ_ρ F(ρ)exp(i Im ρ·y)/[Lρ(ρ+1)(ρ+2)],
    a(y)=1+A(y),         B(y)=a(y)/2+a′(y).

The functions are Bohr almost periodic with |A|<.002032 and |B−1/2|<.029. Indeed A and its derivative converge absolutely and the coefficient for B−1/2 has the factor ρ canceled. By ONE-172 and the once-integrated formula for S,

    u_j=√j (a(log j)+o(1)),       u_{j+1}−u_j=j^(−1/2)(B(log j)+o(1)).

For the second identity S_{j+1}/j^(3/2) has wave coefficients −F(ρ)/(Lρ(ρ+1)), and differentiating the denominator of T_j/j² subtracts twice A. These combine to the asserted B. All errors are uniform at late indices.

The map Y(y)=y/2+log(2a(y)) has derivative B(y)/a(y) bounded above and bounded away from zero. Therefore

    t_l/l²=f(log l)+o(1),       f(t)=1/[4a(Y^(−1)(t))²].

The function f is almost periodic. Every small uniform translation error of a by h gives a small uniform error of Y(y+h)−Y(y)−h/2, hence of Y^(−1)(t+h/2)−Y^(−1)(t)−h by the derivative bound. This transfers relative density of almost periods. The envelope is nonconstant since A has nonzero Fourier coefficients.

For late centers j, W_j=0 exactly when the rising phase crosses an axis of the parity prescribed by j between j−1 and j+1. This follows equivalently by checking the sign at those two same-parity samples. Each consecutive threshold separated by 1/2 in u is counted once, with a tie assigned consistently. Since the steps are eventually positive and o(1), the centers differ from the corresponding crossing times under linear interpolation by at most one. Summing the increment estimate, the gap is O(√j) and

    (t_{l+1}−t_l)/√t_l = 1/[2B(log t_l)]+o(1).

The estimate is uniform because B is uniformly continuous. Thus the normalized gaps too have a nonconstant almost periodic envelope. Without RH a uniform lower gap bound of positive order √t_l would contradict ONE-175.

## ONE-177 · One bit per geometric sample reads every critical multiplicity on RH

At k≥1 let r=⌊√k⌋ and put

    n_k=2^k 3^r,     d_k=(k−r²)/(2r+1),
    b*_k=1[200 P_{n_k} > √n_k (399+2d_k)].

All comparisons can be performed by integer squaring. If RH fails the bit is eventually one by ONE-175. On RH it has mean 1/2, and for each fixed real λ≠0,

    lim_{K→∞} K^(−1) Σ_{k≤K} b*_k exp(−iλ log n_k)
       = −200 m_ρ F(ρ)/[L ρ(ρ+1)(ρ+2)]  if ρ=1/2+iλ is a zero,
       = 0 otherwise.

Here m_ρ is the multiplicity. The stream is a single sequence independent of the frequency tested. In particular the same sampling distinguishes RH and, on RH, recovers all zero ordinates and multiplicities as limiting Fourier data. No algorithm for locating arbitrary frequencies from a specified finite prefix is asserted.

**Why there is no alias.** For any continuous test p on [0,1], the average of p(d_k) exp(iω log n_k) tends to zero for ω≠0 and to ∫₀¹p for ω=0. On each square block k=r²,...,r²+2r the d values form a uniform mesh. If exp(iω log 2)≠1, approximate p by finitely many step intervals and bound each geometric sum independently of r. Otherwise the remaining block phase is exp(iω r log 3). This rotates nontrivially for ω≠0 because log 2/log 3 is irrational. Partial summation with block lengths 2r+1 and Riemann approximation give the claim. Partial final blocks cost o(1). The proof is uniform under multiplying all n_k in a long sample by a fixed positive number, since that introduces only a phase per frequency.

On RH, P_n=2√n(a(log n)+o(1)) since W never exceeds 1. The bit thus thresholds d_k at 1/2+200 A(log n_k)+o(1), strictly inside [0,1] with a uniform margin. The preceding averaging identity extends by uniform approximation to continuous functions of d and A and a fixed exponential in log n. To see this, approximate A uniformly by a finite trigonometric sum and use polynomial approximation in the other variables. Replace the indicator by upper and lower continuous ramps of width ε. The limiting average difference is at most 2ε by integration in d, and the o(1) drift of the threshold is absorbed in another such margin. Since the exponential has unit modulus the same error controls complex averages. Sending ε to zero replaces the bit by 1/2+200A in every tested average. Absolute convergence now gives the formula. Any o(K) altered output bits through K preserve all these results.

## ONE-178 · Arbitrarily separated blocks

One can sample asymptotically even more sparsely. Let B(X) be any nondecreasing unbounded bit allowance through site X. At stage j choose an integer multiplier M_j so the sample sites M_j n_k, 1≤k≤j, lie after the preceding block and B(M_j)≥j(j+1)/2. Use the same thresholds with the multiplied sites, restarting d in each block. The preceding proof applies uniformly to each full block with the phase factor computed at the actual site. On RH the uniform approximation and ramp arguments persist. Off RH the readings eventually saturate. Partial final blocks have vanishing relative length. Thus any such allowance suffices for this infinite-time statement. The budget measures transmission alone. The sender still processes the arithmetic to the required site and there is no uniform resolution by a finite deadline.

## ONE-179 · Eight million source readings

Run python3 -B drift.py after acquisition.py, with NumPy, quarter.py and SAMcalc 3.4. The exact angle rule uses floor(4u_i)=floor((isqrt(16 i⁵)+4T_i)/i²). The action lookup uses all eight native tile transitions. For 8388608 input sites, drift.txt records 5789 record arrivals, the last at 8385898, and zero double actions. drift.json retains the timestamps and reverse list. Over the reported gap range starting at zero-based event index 4096, normalized gaps were between .9840 and 1.0217. The 16 available dither readings were fifteen zeros then one. They do not yet exhibit the limiting mean. Only the initial action test through center 2048 enters ONE-174. No native control_outcome returned.

<a id="one-multiplicity"></a>

# Reading the entire divisor from adjacent even determinants

## ONE-180 · An unconditional integer table

The record-only receiver of ONE-177 saturates off RH. Retaining signed action changes gives a different possibility. Two adjacent averaging depths and two adjacent binary scales suffice for each finite collection of visible zeros. The sender never needs a proposed height, complex logarithm or fit. Multiplicities are read from the size left over after the scale and depth changes are removed.

Use the τ=0 quarter clock of ONE-167 with θ=1/4 and integer g≥1. Define e(i)=Σ_{2≤j<i}(1−W_j), e(0)=0 and

    X₀(i)=e(i)−e(⌊i/2⌋),
    X_{r+1}(i)=round_S [ Σ_{l=0}^{i−1} ((l+1)^12−l^12) X_r(l) / i^12 ].

At i=0 all values are zero. Round to the nearest multiple of 1/S, ties upward, with any fixed positive integer S. Thus one can use S=1 and keep only integers. Differencing removes the constant from early winding errors at late times.

For each distinct nontrivial zero let

    z_ρ=12/(12+ρ),    a_ρ=−2g (1−2^(−ρ)) F(ρ) m_ρ / [Lρ(ρ+1)(ρ+2)].

Use F and L of ONE-166. For any integer M≥1 put Q=max_{1≤i≤M}|e(i)−2g T_i/i²|. This optional parallel audit quantity is bounded as M→∞ by ONE-164 and PNT. Uniformly at all integer sites i≤M and depths r,

    |X_r(i)−Σ_ρ a_ρ i^ρ z_ρ^r| ≤ 2Q+64g+r/(2S).

At zero use zero for every power. Here and below all sums over distinct zeros include conjugates, and m_ρ counts multiplicity.

**Explicit error argument.** The classical Hadamard identity Σ m_ρ Re(1/ρ)=(2+γ_E−log(4π))/2<.024 follows from the logarithmic derivative at one of the completed function using paired factors about 1/2. Pair β with 1−β at each height. Since |Im ρ|>14, the two squared moduli have ratio below 1.01. Hence Σ m_ρ/|ρ|²<.05. In particular Σ |a_ρ ρ|<.16g and Σ |a_ρ|<.012g. This uses only the classical low zero exclusion, as in ONE-149.

For J in ONE-168 the once-integrated explicit formula, evaluated also at one to eliminate its constant, gives for x≥1

    |∫₀ˣ ψ(t)dt−x²/2+Σ m_ρ x^(ρ+1)/(ρ(ρ+1))| ≤ 2x+3.

Below one the same inequality follows from ψ=0 and the absolute sum. Integrating again shows
|J(x)−x³/6+Σ m_ρ x^(ρ+2)/(ρ(ρ+1)(ρ+2))|≤4x² for x≥1, and for 0≤x<1 directly by the series. Therefore the corresponding remainder in J(i)−8J(i/2) is at most 12i². Replacing U(t)=ψ(t)−2ψ(t/2) by Ld_{⌊t⌋} inside its triangular integral costs ≤Li². The discrete triangular integral of d is T_i−3S_i/2+d_i/2. We have |d_i|≤2i by ψ(i)≤4i (induct using ψ(i)−ψ(⌈i/2⌉)≤log binom(i,⌊i/2⌋)≤i log 2). Hence the discrete correction is at most 4i². In total e(i) differs from

    −Σ 2g F(ρ) m_ρ i^ρ/[Lρ(ρ+1)(ρ+2)]

by at most Q+18g, since 2(12/L+1+4)<18. Subtract at ⌊i/2⌋. Moving that argument to i/2 costs <g by the derivative absolute sum for arguments ≥1 and directly below one. This gives a bound 2Q+37g for X₀.

Continuous averaging C₁₂ of ONE-152 multiplies each i^ρ by z_ρ, with |z_ρ|<.66. Replacing x^ρ by ⌊x⌋^ρ has error ≤|ρ| on [0,∞), by differentiation above one and directly below. Therefore the total quadrature error over all depths is bounded by .16g/(1−.66), since prior errors are averaged with nonnegative weights summing to one. Add the rounding errors to obtain the stated bound.

## ONE-181 · A finite lower certificate that becomes exact

Choose rational δ>0, h≥0 and integer k≥1. Set

    m=⌊δN+√N⌋,   q=2k,   H_q(N,m)=( X_{m+i+j}(2^N) )_{0≤i,j<q}.
    g_ρ=Re ρ+δ log₂ |z_ρ|.

Order the distinct upper zeros of score g_ρ>h by decreasing score, breaking ties by decreasing |z_ρ|. This is a finite list. Two different points cannot tie in both keys. Write R for its length.

Define strength to be zero for a singular matrix, otherwise 1/‖H_q^(−1)‖_F, the reciprocal Frobenius norm. With M=2^N a sufficient finite certificate for R≥k is strength strictly above

    q [ 2Q+64g+(m+2q)/(2S) + g 2^⌈Nh⌉ ].

Indeed the omitted terms in each entry are bounded by .012g·2^(Nh), since m≥δN for N≥1. The retained matrix has rank at most 2R. The operator norm of a q by q error matrix is bounded by q times its largest absolute entry. Thus if 2R<q the least singular value is at most the displayed threshold. Strength is at most this least singular value and at least that value divided by √q for a nonsingular matrix.

For a sender with only the work record use the simpler threshold N²·2^⌈Nh⌉. Both tests pass eventually exactly for k≤R. Only the former has the stated finite guarantee. The eventual assertion covers equality at h without a nonresonance hypothesis. The proof follows next.

## ONE-182 · Ratios recover the point and its multiplicity

Take k≤R. Write D_q=det H_q, with D₀=1. Use

    Y(N,m,k)=−D_{2k}(N,m)/D_{2k−2}(N,m).
    A=Y(N+1,m,k)/Y(N,m,k),     B=Y(N,m+1,k)/Y(N,m,k),
    C=Y(N,m,k)/(A^N B^m).

Hold the starting m fixed in the time comparison. For the k-th upper zero ρ=β+iγ and z=z_ρ the three observables have limits

    A→2^(2β),     B→|z|²,
    C→|a_ρ|² |z−conj z|² ∏_{ν earlier upper} |(z−z_ν)(z−conj z_ν)|⁴.

Thus β=log₂(lim A)/2, γ=√(144/lim B−(12+β)²). The last limit gives m_ρ by taking a positive square root and dividing by the known factors using the earlier recovered locations. All divisors are nonzero. Estimates of multiplicity by this continuous formula with nearest integer rounding eventually give the exact integers.

**Derivation and proof of the count.** For the first k pairs let V be the square Vandermonde matrix with columns (1,z,...,z^(q−1))ᵀ. Then

    H_q=V diag(a_ρ 2^(Nρ) z_ρ^m) Vᵀ + error.

Each diagonal magnitude has scale 2^(N g_ρ) |z_ρ|^√N up to fixed positive factors. Thus the smallest magnitude dominates every later visible pair by at least exp(c√N) for some c>0 when later pairs exist. The square-root shift resolves score ties. It also dominates N² 2^⌈Nh⌉ exponentially in N. The omitted terms, quadrature and rounding satisfy ONE-181. This applies to all three adjacent matrices with the same retained pairs, because a single extra scale or depth changes fixed amplitudes by bounded factors and omitted upper bounds by at most a factor two. V is fixed and invertible, so the least singular value of the retained part is bounded below by a positive constant times its weakest diagonal magnitude. The error is exponentially smaller in √N. This completes the proof of the eventual tests, including rejection for k>R by the finite rank bound and bounded Q.

After multiplication by the inverse of the retained part the error is O(exp(−c′√N)) in norm. Therefore the determinant has relative error of that order, with main term (det V)² times the product of the diagonal entries. Pair conjugate columns consecutively. The new within-pair squared difference is negative, and all cross differences between pairs multiply to a positive quantity. This yields

    Y(N,m,k)=C_k 2^(2Nβ) |z|^(2m) (1+O(exp(−c′√N)))

with C_k the displayed limit of C. The same bound holds for both shifted readings and hence for the relative errors of A and B. Even raising those two to powers O(N) leaves a vanishing relative error. This establishes the formulas. This approach reads multiplicity from amplitude because logarithmic differentiation made every pole simple. In ONE-157 by contrast the reciprocal zeta source retained pole order.

## ONE-183 · Unboundedly sparse transmission with errors

Ordinary RH is equivalent to eventual rejection of k=1 at h=1/2 for every δ=1/j, j a positive integer. Any right zero has score above 1/2 for all large j. Taking h=0 and all such δ recovers every nontrivial zero and multiplicity unconditionally. Neither adaptive choice of δ nor an assumption on the spacing or rational relations of heights is required.

Here is a single binary stream for the entire reconstruction. Enumerate the countable queries given by a tuple (j,h,k) with h=0 or 1/2, and a choice of one of the two query types below.

* the eventual test with threshold N²·2^⌈Nh⌉,
* comparison of A, B or C to a specified positive rational, using strict greater-than.

Use a fixed computable enumeration, for example lexicographic within increasing sum of the positive integer fields including codes for the query type and h, with reduced numerator and denominator for the optional threshold. Send zero for undefined expressions. Use only valid k after decoding the first query. The sender uses rational comparisons, squared norms, and integer square roots. For work-site allowance b(X) nondecreasing and tending to infinity, choose strictly increasing N at each emitted bit, using the first N after the previous one with b(2^(N+1)) at least the new cumulative bit count. The extra scale is included so this is causal. The allowance or schedule must be known to both sides. Taking N≥1 suffices.

At block r send query number 1+v₂(r), once at each of r! successive emission indices. Every fixed query recurs at block ends where all earlier blocks together are o(r!) in length. Under substitutions of upper asymptotic density strictly below 1/2 among emitted bits, take the majority in each completed block. Each valid comparison with unequal limiting arguments eventually has the right majority on its own blocks. Recover a real limit as the supremum of positive rationals whose majorities are eventually one, taking zero for the empty set. Ties cannot affect the answer. This is a description by infinite limits. No uniform deadline for a correct finite decision is known here. For a general binary choice with two possible source words a density allowance of 1/2 can erase the distinction by alternating which source is followed on successive differing positions.

The bit allowance measures transmitted information. All the smoothed columns can be maintained online with the recurrence of ONE-180, allocating depths for the requested evaluations. This construction permits extensive local work at the sender. It is distinct from a sparse sign series whose own Dirichlet transform is preserved.

## ONE-184 · Evaluation of raw action changes

Run python3 -B factor_clock.py after acquisition.py, then python3 -B factor_ratio.py. Inputs use g=1024, S=2^36, c=12, through 8388608 base-54 sites with depths 0 through 18. The gain increases the number of transitions at late times. factor_events.json records signed positions i at which e(i) changes, meaning the action at center i−1. There were 46169 events, with e ranging from −2326 to 2395 and ending at −1083. factor_clock.json contains the scaled columns at powers of two. factor_ratio.json gives exact rationals for squared strength and A,B,C at N=17,...,22, starting m=1,...,16 where the columns exist, k≤4. SAMcalc _inverse supplies rational inverses. Local elimination gives determinants. The floating interpretations in factor_ratio.txt are diagnostic.

For example at N=22 and m=10 the first point decodes as (.495934,14.142130) with multiplicity estimate 1.069660. This depth is selected from the sweep after inspection. At m=1 the estimate is (.098963,15.133584) with multiplicity estimate 582.392436. At m=11 the second point falls outside the strip. The depth-10 strength 7.266596 is below even the 64g term in the conservative finite certificate. These are finite observations without a certified location from this computation. ONE-162 supplies an independent first-zero enclosure. No control_outcome returned.

<a id="one-height"></a>

# From 95 real arithmetic moments to all zeros through height 40

## ONE-185 · A product tail from just one larger real argument

Use the completed function ξ of ONE-51 and a real anchor A≥32, q=A−1/2. Let

    P(z)=ξ(1/2+q√(1−z))/ξ(A),      x_ρ=q²/(q²−(ρ−1/2)²).

The functional equation removes the square-root branch. The genus-zero product about the center gives P=∏(1−x_ρ z) over upper zeros including repetitions. The moment ledger of ONE-51 therefore gives its coefficients by

    p₀=1,       j p_j=−Σ_{i=1}^j μ_{i−1} p_{j−i}.

This is Newton's recurrence applied to −P′/P. It reconstructs an entire function even though the logarithmic derivative has a finite Taylor radius.

For H>A let t=.999((H−1/2)²/q²−1). Then for 0≤r≤t,

    Σ |p_j| t^j ≤ ξ(H)/ξ(A),
    Σ_{j>d} |p_j| r^j ≤ (r/t)^(d+1) ξ(H)/ξ(A).

Indeed for ρ=β+iγ, the ratio |Im x_ρ|/Re x_ρ is at most |γ|/(q²−1/4+γ²)≤1/(2√(q²−1/4)). Consequently Re x_ρ≥.999|x_ρ|. Multiply the bounds 1+t|x_ρ|≤|1+t x_ρ/.999| over all factors and use absolute convergence. For even A,H the ratio on the right is bounded above by

    H(H−1)(H/2−1)! / [A(A−1)(A/2−1)! · 3.1415^((H−A)/2)],

since ζ decreases on the real ray above one. No zero height or simplicity assumption is needed.

## ONE-186 · A vertical inequality and an exact finite procedure

For real x and u=100y² define

    G(x,u)=(|P(x+iy)|²−P(x)²)/u

with its continuous value at zero. On RH the product of real factors makes G strictly positive for u>0, including when P(x)=0. Conversely a nonreal zero gives G≤0 at its location. Thus positivity for u>0 on the images of the ordinary critical strip is equivalent to RH. Including u=0 at real zeros requires simplicity there. This is related to the classical generalized Laguerre inequalities. The finite method below uses the combined expression on the whole required interval in u.

In the normalization w=10(z−x), let c_j=P^(j)(x)/(10^j j!). Write

    A₀=Σ_{l≥0} (−u)^l c_{2l+2},    V=Σ_{l≥0} (−u)^l c_{2l+1}.
    G=V²−2c₀ A₀+u A₀².

For the arithmetic moments of ONE-70 set A=32, H=132, d=95. Every image of a possible zero through height 40 lies inside

    127/128≤x≤335/128,       0≤u≤.17,

since x=1+(γ²−(β−1/2)²)/q² and |y|≤40/q². The following finite interval procedure establishes G>0 on this rectangle and counts the real zeros there.

1. Take the 95 outward moment intervals from transport.json, in units 3^(−480), and run Newton's recurrence with SAMcalc TernaryBall. For a cell I=[i/M,(i+1)/M] translate the resulting polynomial to its midpoint and the coordinate w by the binomial formula. Round coefficients outward to units 10^(−100). To enclose coefficient l about any x in the cell add symmetric error Σ_{j>l} binom(j,l) max|c_j^mid| (5/M)^(j−l), using polynomial coefficients here. This is just translation within the cell.
2. Use the tail bound of ONE-185 at r=(i+1)/M+1/10, denoting the result rounded up by E. By Cauchy's estimate on |w|=1 this bounds the error in **every** translated coefficient. Pad each by E. Fold the remaining terms beyond degree 95 into the final even and odd coefficients by one extra E each. Their total after factoring the last retained power of u is at most E·.17/(1−.17) in each parity.
3. Enclose A₀,V by interval Horner in u with directed integer rounding. Use the minimum square for each squared interval, zero when it contains zero, and an upper product bound for c₀ A₀. Subdivide u in units 1/10000 and halve the horizontal cell if needed. To count real zeros, exclude via c₀ or use c₁ of fixed strict sign and exact endpoint signs with the same tail rule. Refine each sign-changing interval by bisection while the signs remain separated.

The finite evidence in ONE-188 gives six simple upper zeros through height 40, all on the critical line. The vertical test excludes every nonreal z in this rectangle, including those not on any chosen mesh. A real z from a nontrivial zero of nonzero height forces β=1/2. There are no real nontrivial zeros by the alternating series for eta. Every counted crossing lies at x>1 and maps back to positive γ<40 by q√(x−1). The variable change there has nonzero derivative. There is no input list of known zeros. The classical facts used are the functional equation, Hadamard product, real Euler product and the Euler–Maclaurin and gamma expansions of ONE-70.

## ONE-187 · Preliminary bounds and a tail correction

Run python3 -B newton_probe.py with transport.json. The rational upper bounds tried even H=80,...,222, taking the least bound at each radius 1.0,...,3.2 in steps of .1. H=132 wins throughout. At r=2.6 the bound is about 2.34·10^(−22), at r=3 about 2.16·10^(−16) which exceeds the absolute polynomial value there. These values explain the limited height of this particular certificate.

The preliminary python3 -B vertical.py left 25 horizontal cells unresolved. python3 -B vertical_refine.py subdivided those to 121 cells. These preliminary evaluations padded the retained Taylor coefficients but omitted the infinite remainder after local translation. Their reported signs alone are superseded by ONE-188, which includes the extra allowance in step 2. See newton_probe.txt, vertical.txt, vertical.json, vertical_refine.txt, vertical_refine.json. No control_outcome returned.

## ONE-188 · Completed certificate and intervals

Run python3 -B vertical_full.py with vertical.py, newton_probe.py, samcalc_v3_4.py and transport.json alongside. No preliminary output is required. To regenerate the moments use python3 -B ledger.py and python3 -B transport.py as described in ONE-53 and ONE-70. The full replay uses only the standard library and the staged calculator. vertical_full.json gives the final cells and endpoints. vertical_full.txt records 304 horizontal cells, 2003 two-dimensional cells, finest horizontal width 1/1024, and minimum lower bound for G greater than 1.44·10^(−35). At denominator 128 the six crossing cells begin at numerators 153,185,208,247,267,310. Cell 184 is excluded by monotonicity. The six positive ordinates lie in the following intervals, each row giving lower and upper integers and their common decimal divisor.

    14134725141734693790457251983562470270784257 14134725141734693790457251983562470270784258 10^42
    210220396387715549926284795938969026 210220396387715549926284795938969029 10^34
    25010857580145688763213790992 25010857580145688763213790993 10^27
    304248761258595132102 304248761258595132104 10^19
    3293506158773918 3293506158773920 10^14
    375861781 375861783 10^7

The width increase comes from the one common expansion at 32. No control_outcome returned. This result concerns a finite height and the method of deriving the certificate.

# A finite arithmetic test at exponential horizontal resolution

## ONE-189 · A uniform test with no separation parameter

Let T≥16 be an integer, L=⌈log₂(T+2)⌉, n=TL, h=2^(−T). Set A=2T, q=A−1/2, d=32n. Obtain the first d completed moments of ONE-51, each with absolute error ≤2^(−96n), as rationals. Use Newton's recurrence of ONE-185 exactly with those rationals to degree d, obtaining P*. Trigger if there exists s=σ+it with

    1/2+h≤σ≤1,    0≤t≤T,    |P*(1−(s−1/2)²/q²)| ≤ 2^(−36n).

This is a finite test, for example by real quantifier elimination on the squared polynomial with rational coefficients. The two implications below give its resolution.

* Any ordinary zero with β≥1/2+h and 0≤γ≤T forces a trigger.
* A trigger forces an ordinary zero with β≥1/2+h/2 and 0≤γ≤T+1.

Thus ordinary RH is equivalent to no triggers, also to only finitely many triggers. Every fixed right zero would cause every sufficiently late test to trigger. There is no assumption on spacing, the size of any derivative at a zero, or simplicity. The test has an explicit overlap of two possible resolution ranges. ONE-188 used the more precise vertical sign method at finite height. The uniform constants here are for the general theorem.

**Approximation.** On |z|≤2 apply ONE-185 at H=6T. Its radius t there exceeds 7. The ratio ξ(H)/ξ(A)≤(6T)^(2T+2)≤2^(5n) by factorial comparison. The tail costs at most 2^(5n)(2/7)^(d+1). Through degree d, errors e_j in the power sums of order j multiply the true generating polynomial, modulo z^(d+1), by exp(−Σ_{j=1}^d e_j z^j/j). The norm Σ|p_j|2^j is submultiplicative under truncated products. The change is at most 2^(5n)(exp(2^(d+1−96n))−1). Adding the two gives error below 2^(−40n). The rectangle maps inside |z|≤2. This yields the first implication.

**Separation from the entire spectrum.** Suppose no zero lies in the enlarged region of the second implication. For s in the test rectangle put v=t−γ. For |v|<1, reflection in the real axis and this hypothesis give |s−ρ|≥h/2. For |v|≥1 use |s−ρ|≥|v|. In both cases

    |(s−ρ)/(2+it−ρ)| ≥ (h/5)^(5/(1+v²)).

In the first case use |2+it−ρ|≤√5. In the second the log loss is at most 2/v². Also 1/(1+v²)≤2 Re(1/(2+it−ρ)). The paired Hadamard factors give the modulus ratio of ξ by multiplying the first display, and the sum of the real parts on the right is Re ξ′/ξ(2+it), with multiplicities understood. The latter is ≤2L. Indeed the rational terms cost at most 3/2, |ζ′/ζ|≤Σ_{k≥2} (log k)/k²<2 by integral comparison, and

    Re ψ₀(1+iy)=−γ_E+Σ_{j≥1} y²/[j(j²+y²)] ≤ 1+log(1+|y|)

by the first term and an integral. Include the factor 1/2 and discard the negative log π term. Hence

    |ξ(s)/ξ(2+it)| ≥ (h/5)^(20L).

From the Euler product |ζ(2+it)|≥1/ζ(2)>1/2. The gamma identity |Γ(1+it/2)|²=(πt/2)/sinh(πt/2) gives |ξ(2+it)|≥exp(−πT/4)/(2π), including t=0 by continuity. Since ξ(A)≤(2T)^(T+2), the ratio |ξ(2+it)/ξ(A)|≥2^(−5n). Together these give |P(z)|≥2^(−32n) on the whole rectangle, which excludes a trigger. This completes both implications.

## ONE-190 · Arithmetic needed for these moments

The precision budget in ONE-189 counts delivered moments, without charging for producing them. Two arithmetic routes supply them. For both, expand

    −P′(z)/P(z) = q ξ′(s)/(2√(1−z) ξ(s)),   s=1/2+q√(1−z).

On |z|≤1/4, Re s≥T, |s|≤3T, |q/(2√(1−z))|≤2T. The completed expression separates into rational, log π, digamma and prime-power terms as in ONE-51. A uniform error ≤2^(−200n) there costs a factor ≤4^d in the delivered coefficients by Cauchy. Rational interval refinement of the finite formulas supplies remaining precision.

**Direct digit route.** Take the base-54 increment indicators of the LCM through N=2^(300L). An increment occurs only at a prime power. For p≥54 every p^a forces one. Supplement with the powers of the finitely many primes below 54. At a known prime power recover the prime by taking the largest exact integer root exponent using integer comparisons. Thus these data give all Λ(k) through N. In −ζ′/ζ the omitted sum has absolute value at most N^(2−T)/(T−2) by Λ(k)≤k. Including 2T this is below 2^(−200n). The large polynomial exponent trades arithmetic length for a direct positive-input expansion with simple tail. Only the presence of jumps is needed.

**Short integer route.** In the Euler–Maclaurin expansion of ONE-70 at complex s, use m=200n Bernoulli corrections and N=4m. The absolute error in the zeta approximation Z on this disk is at most

    4N ((3T+2m)/(6N))^(2m).

This follows from the periodic Bernoulli remainder by the bound on |s| and integration of x^(−Re s−2m). Since |1/ζ|≤ζ(T)<2, the analytic series for log(Z/ζ) is bounded in modulus by four times the displayed error. Differentiation in z to obtain the contribution to −P′/P costs at most d 4^d in the first d coefficients by Cauchy, still well within the required precision. For both routes, shift the digamma argument by N using its exact recurrence and use m Bernoulli terms there. The periodic Bernoulli remainder has modulus at most 4(2m−1)!/(6N)^(2m) by integrating (N+x)^(−2m−1), since Re(s/2)>0. Thus the same elementary operations as ONE-70 suffice with O(T log T) source integers. Finite power series division uses nonvanishing constant denominators. Dyadic rounding to absolute error ≤2^(−96n) can be done after enclosing more tightly. This is a size bound for the supplied integer range, not a running-time bound for elimination or high precision arithmetic.

The unproved independent step is that the finite arithmetic predicates never trigger, or cease triggering, for the actual source. The theorem supplies the resolution and the implications in both directions.

## ONE-191 · A finite indistinguishability mechanism

Here and in ONE-192 the spectra are models. At anchor q=2T−1/2 use nodes x, one for each upper point, with ρ=1/2+iq√(1/x−1) taking the root with positive real part. A real positive node below one lies on the critical line in these coordinates. Conjugate nodes give reflected upper points. Include their lower conjugates in the ordinary s-plane product.

For integer r≥2 use the two polynomials in u

    f(u)=∏_{j=1}^r (4u²−(2j−1)²),   f(u)−(1+1/(2r)) f(0).

Map their roots by x=7/8+u/(25r). After monic normalization only the constant coefficient changes. Therefore all power sums of orders 1,...,2r−1 agree exactly. The first model is real. The second has one imaginary pair and all remaining roots real. Indeed f(l)/f(0) at integers l=0,...,r alternates in sign and increases in absolute value, with successive absolute ratios (2r+2l+1)/(2r−2l−1) from l to l+1. At the first step this exceeds 1+1/(2r). Thus there is a crossing in every (l,l+1) for l=1,...,r−1 and its negative. On the imaginary axis f(iv)/f(0) increases from 1 to infinity for v≥0. Its crossing has v of order r^(−1/2) by the first factor and the upper bound exp(6v²). For r of order T log T the displaced pair stays in the strip and has horizontal displacement of order T/r^(3/2), much larger than 2^(−T). The transformed heights are below T for large T.

Run python3 -B resolution_model.py. The normalized rational power sums agree for 127 orders at r=64. The next absolute discrepancy is about 7.67431·10^(−233) in resolution_model.txt. This example explains why exact agreement on a fixed prefix cannot by itself exclude nonreal nodes in the model. No control_outcome returned.

## ONE-192 · A sharp adaptive precision budget for a symmetric model

Use T,L,n,h,q as in ONE-189. Set c_j=21/25+j/(16n), j=1,...,n. The two nodes in cluster j are

    c_j ± √u_j,       −h² ≤ u_j ≤ h²,

with real u_j of either sign. Convert to upper points as in ONE-191. These are models with even symmetry, conjugation and O(log T) points in each unit height interval. Indeed γ/T tends uniformly to 2√(1/c_j−1) up to o(1), strictly between zero and one. The derivative in c is bounded above and away from zero in absolute value on this compact range, and the perturbation of each height is O(Th). For u_j<0 the right displacement is comparable to T√|u_j| by Taylor's theorem, otherwise both points lie on the line. All are in the ordinary open strip for sufficiently large T.

An observer can request any positive integer power sum P_p of the 2n nodes with absolute error ≤2^(−b) at cost b, a positive integer. It may adapt p and b to previous answers. The required decision distinguishes

* every point on the line,
* at least one point with real part ≥1/2+h.

Answers in the intervening regime are unrestricted. Correctness is required for every allowed error. The optimal worst-case sum of requested precisions for a deterministic observer is Θ(n²). This is a statement about a measurement interface for these models. It gives a matching resource order for the kind of data used in ONE-189, without putting a lower bound on other ways of accessing ζ.

**Upper bound.** From the first 2n power sums reconstruct the monic polynomial P of all nodes using reversed Newton coefficients. At c_j its value is

    −u_j ∏_{l≠j} ((c_j−c_l)²−u_l).

All factors in the product are positive. Their product is ≥2^(−C n) with an absolute constant C, since each factor is ≥(j−l)²/(512n²) and (j−1)!(n−j)!≥(n−1)!/2^(n−1). In the second case some −u_j is at least a constant times h²/T². Thus one value is positive by ≥2^(−C′n), while in the first case all are nonpositive. With b a sufficiently large constant times n, coefficient one-norm error is at most 2^(2n)(exp(2n·2^(−b))−1) by the truncated exponential argument at radius one, using |node|<1. This suffices for a threshold halfway inside the gap.

**Adaptive lower bound.** Write ε=h². Simulate a run at the reference u_j=ε/4. For p≥n/4 and b≤p/20 reply zero, which is valid for every model for all large T since 2n(.92)^p≤2^(−p/20). Give exact reference answers otherwise. A total cost below n²/200 implies fewer than n distinct powers receiving exact answers because the small powers contribute at most n/4 and each other exact query costs more than n/80. All exact powers are at most n² for large T. Power one is constant. Enlarge the set of remaining powers to n−1 distinct integers from 2 through n². It suffices to hold their values fixed along a path through the cube to the second case. The same transcript will then be admissible there, including every adaptive choice.

For a row p, the derivative in u_j is

    p(p−1) ∫_{−1}^1 (c_j+t√u_j)^(p−2) dt/2,

by polynomial integration, valid for negative and zero u_j too. After positive row factors are stripped off, any maximal minor is the average of a generalized Vandermonde determinant with its selected arguments shifted independently by at most h in complex modulus. At the centers the determinant, with powers sorted increasingly, is positive. It factors as the usual Vandermonde times a Schur polynomial with nonnegative coefficients by the classical alternant formula and tableau expansion. The degree of the Schur factor is ≤n³. On the perturbed arguments every monomial changes by a relative amount at most (1+2h)^(n³)−1 in absolute value. Each linear Vandermonde factor changes relatively by at most 32nh. Thus even the whole product changes relatively by o(1), uniformly over every choice of powers, columns and u. This estimate persists after averaging. In particular no minor vanishes.

Choose the column k whose deletion gives the largest absolute maximal minor at the centers. The alternating signed maximal minors give a continuous kernel direction. Normalize it so the k-th component is −1. All components have absolute value ≤1+o(1) throughout the cube, by the uniform estimate. This is a smooth vector field since the original entries are polynomial in u and the normalizing minor never vanishes. Flow for time ε/2 from the reference. The solution stays in the cube by the speed bound, so ordinary differential equation continuation applies. All chosen power sums are exactly constant, yet u_k ends at −ε/4 giving displacement ≫Th>h. This contradicts a universally correct decision with the stated small budget. In particular adaptation cannot remove this quadratic cost. The proof concerns total requested precision, with no charge for the choice of exponents.

## ONE-193 · Tangent experiments

Run python3 -B split_model.py. For n=4,6,8 take consecutive rows 2 through n and separately p=2+j², j=0,...,n−2. SAMcalc _inverse gives the rational kernel vector a at zero, normalized to infinity norm one and positive last component. Evaluate the normalized direction again at u_j=2^(−64)(1/4−a_j/2). For n=8 the largest coordinate change in the irregular case is about 9.57·10^(−17). The rational kernel identity is checked there. This tests a tangent at a second point, not integration of the exact path. split_model.json retains numerator and denominator in hex. split_initial.py reached the final display but decimal serialization exceeded the Python integer string limit (split_initial.txt includes the recorded error). split_model.txt is the successful run. No control_outcome returned.

<a id="one-precision"></a>

# The cost of moving a real probe

## ONE-194 · A stability lemma for real probes

A family of nearly coincident measurements can be nearly singular and still have very stable ratios of minors. Here is a quantitative mechanism used below.

For real a>0 and positive lists X,Y of length r define

    D_a(X,Y)=det[(X_i+Y_j)^(−a)] / (Δ(X) Δ(Y)),

with increasing-power Vandermonde convention. Use continuous divided-difference limits at repetitions. Then D_a is strictly positive, homogeneous of degree −r(a+r−1), and completely monotone jointly in its 2r variables. In particular, for X_i≥1 and arbitrary complex |e_i|≤ε<1,

    |D_a(X+e,Y)/D_a(X,Y)−1| ≤ (1−ε)^(−r(a+r−1))−1.

**Proof.** Choose B,C strictly above all respective arguments. Expand in b_i=B−X_i and c_j=C−Y_j. The scalar kernel has double power coefficients

    M_pq=∫₀^∞ v^(a+p+q−1) exp(−(B+C)v) dv / [Γ(a) p! q!].

Every increasing square minor of this coefficient matrix is positive. By expanding the determinant under the integral and symmetrizing, the minor equals the integral over ordered positive v of the two corresponding generalized Vandermonde determinants times the positive product weight and factorial factors. Both determinants are positive by the Schur factorization. Double Cauchy–Binet applied to the two monomial arrays now expresses D_a as a sum of products of Schur polynomials in b,c with positive minor coefficients. The sign of reversing differences occurs twice. For strictly positive b,c with max b+max c<B+C, finite truncations converge at distinct arguments by ordinary power series convergence. On any smaller closed polydisk, domination by slightly larger distinct positive arguments gives absolute convergence of the divided series by nonnegative Schur coefficients. This also handles coincident coordinates and termwise derivatives. The constant term is positive. Let B,C vary to cover the orthant. This gives complete monotonicity.

For the error bound use the same series. The change is at most D_a(X−ε,Y)−D_a(X,Y) by nonnegative coefficients, where ε is subtracted in every first coordinate. Monotonicity bounds the first term by D_a((1−ε)X,(1−ε)Y). Homogeneity gives the formula. This argument imposes no spacing condition on Y.

## ONE-195 · A quadratic cost even with free real placement

Extend the model of ONE-192 to nodes x=c_j+b_j±√u_j, with real |b_j|≤h/T². At cost b≥1 a deterministic adaptive observer receives any one of the following real quantities to adversarial absolute error at most 2^(−b), at an arbitrary real t≤1 chosen without charge. The permitted readings are

    log |P(t)|,          P(t)=∏_x(1−tx),
    F_p(t)=Σ_x (x/(1−tx))^p,    1≤p≤K.

Here K≥2 is any fixed integer. The test is still all points on the line versus at least one right displacement ≥h. The optimal worst-case total precision remains Θ_K(n²). In this model t≤1 corresponds to real s in the completed-function coordinate. Restricting to one such s would hide the question of whether moving the anchor helps.

**Upper bound.** Recover the first 2n power sums to error 2^(−C n) for any desired fixed C. Interpolate F₁(r v) in v at j/m, 0≤j≤m, with r=1/256 and m a sufficiently large constant times n. Its Taylor coefficients are r^i times the power sums of order i+1. The tail after degree m on [0,1] is ≤4n r^(m+1). The sum over the Lagrange basis of coefficient one-norms is ≤4^m m^m/m!≤(4e)^m by the product formula. Input errors ≤2^(−8m) and the tail thus give the desired precision after dividing the first 2n coefficients by the corresponding powers of r.

For D(z)=∏(z−c_j), Q(z)=∏_x(z−x) we have

    Q(c_j)/D′(c_j)² = (b_j²−u_j)(1+o(1))

uniformly by multiplying the other paired factors, each normalized factor differing from one by O(nh). As in ONE-192 all denominators are ≥2^(−O(n)). Thus O(n) bits per recovered power sum suffice to compare each normalized value with h²/T³ up to error one quarter that threshold. In the all-real case the values are ≤(1+o(1))h²/T⁴. In the displaced case some −u_j is at least a constant times h²/T², so some value exceeds twice the threshold eventually.

**Lower bound.** Restrict to b_j=0 and use the reference of ONE-192. First match all power sums up to m=⌊n/4⌋. This makes every allowed reading agree up to error exp(−c n) for some fixed c>0. In detail, as functions of a single node x the summands are analytic on |x−.875|≤.08, while all the nodes lie inside the disk of radius .04 for large T. For t≤1 the denominators are bounded below uniformly there. For the log summand subtract its value at the center, then use the uniform bound on its derivative −t/(1−tx) and the analytic branch real at the center. Cauchy and a geometric tail give O_K(n 2^(−m)) on summing, including conjugate nodes for the real log modulus. Thus replies at b≤n/8 may be identical reference answers for all models matching these moments.

At larger b answer exactly at the reference. Under a sufficiently small constant times n² total cost, there are fewer than n/(4(K+1)) such probes. For each distinct nonzero high-precision t impose equality of log P and all its derivatives through K there. This gives all F_p by differentiation. At zero these requirements already follow from the matched power sums. The functions used in the flow are real, since P is positive for real t≤1.

For the Jacobian in the u_j variables the log row, apart from the scalar −t²/2, has entries

    ∫_{−1}^1 (1−t(c_j+v√u_j))^(−2) dv/2.

This is the second derivative averaging identity of ONE-192, which holds by Taylor expansion. Derivatives in t up to K give the corresponding confluent rows after invertible triangular changes at nonzero t. The rows for powers 2 through m give the first m−1 Taylor rows of this normalized kernel at zero. Pad with further Taylor rows there until the total is n−1.

For any maximal minor, integrate columnwise. At point arguments x_j=c_j+v_j√u_j transform by

    α=21/20,    X_j=x_j/(1−α x_j),   Y=1/(α−t).
    (1−t x_j)^(−2)=(1+α X_j)² Y² (X_j+Y)^(−2).

At the reference centers X_j>1, with gaps at least 1/(16n). Each perturbation of X_j is O(h), uniformly. By ONE-194 the normalized determinant changes relatively by o(1). So do the column factors and Δ(X), since O(n²) factors each have relative changes O(nh) at most. The remaining row factors and Δ(Y) do not vary with x. Repeated rows here mean derivatives of consecutive orders at an identical t. Divide first by the within-group Vandermondes in t and pass to the limit. The Y transform has strictly positive derivative at every finite t, so the remaining row scalar is nonzero and cancels in the ratio. The same relative bound holds after integration. Thus all maximal minors are nonzero and stable uniformly, even if probe locations depend on earlier outputs and are arbitrarily close.

Apply exactly the normalized cofactor flow of ONE-192 from u_j=h²/4 to one u_k=−h²/4. The chosen high-precision answers are unchanged and all low-precision answers remain admissible. This yields the lower bound. The argument uses no statistical distribution on readings or locations.

## ONE-196 · Crossing the measurement boundary

Allow now arbitrary real t in the very same model, reporting POLE at any exact denominator zero. The optimal worst-case total precision falls to Θ_K(n). This is about the information of the readings, with no assertion that analytic continuation into that region is free in arithmetic applications.

For the upper bound read F₂(1/c_j) at each cluster with b=1. On all-real data the result is either a pole or nonnegative before error. If a cluster has a displaced point as in the second hypothesis, its imaginary part in node coordinates is d≥c h/T for an absolute c>0, whereas its center shift has size ≤h/T². Since x/(1−x/c_j)=−c_j−c_j²/(x−c_j), the two squared contributions sum to −(2+o(1))c_j⁴/d². Other clusters together contribute O(n²) by the center gaps. Thus a reading below −1 occurs, distinguishing the cases.

For a lower bound even with exact answers, simulate the all-real polynomial Q₀=D² with double centers. If fewer than a sufficiently small constant times n queries are made, choose a nonzero real polynomial S of degree ≤n−K−1 vanishing to order K+2 at the reciprocal of every distinct nonzero query. Normalize

    max_j |S(c_j)/D′(c_j)|=1,    Q₁=D²+(h²/4)S².

This is possible by counting degrees and the n distinct centers. At ordinary queried points, the values and required derivatives agree because P(t)=t^(2n)Q(1/t). At zero the degree bound suffices. Poles stay poles. This includes adaptive queries with no charge for location.

Write v_j=S(c_j)/D′(c_j). The exact partial fractions S/D=Σ v_j/(z−c_j) control the two factors D±ihS/2. In |w|=|z−c_j|≤h, the sum without j is O(n log n) by the gaps. Divide each factor by D(z)/w. Its equation is

    w ± ih(v_j+w Σ_{l≠j} v_l/(z−c_l))/2=0.

Rouché on |w|=h gives one root per factor. The roots are conjugate, at w=∓ihv_j/2+O(h² n log n), so real center errors are within h/T² and the squared splits lie in the allowed range. At the maximizing j there is a right displacement comparable to Th, exceeding h for large T. The two models are therefore indistinguishable for this transcript. This establishes the linear lower bound.

## ONE-197 · Measurements at almost coincident locations

Run python3 -B resolvent_model.py with split_model.py, factor_ratio.py and the staged engine. For six centers take t=−2³⁰,−1,1/4,1/4+2^(−b),1 with b=4,20,60,120. The normalized averaged kernels of exponents two and three have exact entries 1/d and (1−tc_j)/d² respectively, d=(1−tc_j)²−t²u_j. Use SAMcalc _inverse at zero and after the same direction step as ONE-193. At exponent three the selected minor shrinks from about 4.41·10^(−35) to 3.31·10^(−70) as the two locations approach, yet its relative change under the split stays below 6.2·10^(−17) in these tests. See resolvent_model.txt and resolvent_model.json.

Run python3 -B hide.py. The finite model takes n=12 and h=2^(−32) independently of the asymptotic choice of n. S has zeros of orders 2,2,3 at 1,−1/2,c₅. The two polynomials have identical readings for t=0,1,−2,1/c₅ through p=2, including the pole at the last site. At the largest normalized residue, index 8 counting from zero, F₂ at the reciprocal center is approximately −9.12976·10^19 on the altered model. hide.txt and hide.json give exact polynomial data and the local observations. No control_outcome returned for either local experiment.

# An exact transition at half the spacing

## ONE-198 · The placement law

Use the model and deterministic adversarial observation costs of ONE-195. Let Δ=1/(16n) be the distance between neighboring cluster centers, τ=(h/T)², and choose 0≤d≤1. Permit only real t such that

    |1/t−c_j| ≥ d for every j,

with zero always allowed. Thus the forbidden open intervals in reciprocal location have radius d. The optimal worst-case sum of requested precisions is, uniformly as T increases,

    Θ_K(n [1+log₂⁺(d^(K+2)/τ)])     for 0≤d≤Δ/2,
    Θ_K(n²)                         for Δ/2<d≤1.

Here log₂⁺ is max(0,log₂), set to zero at zero. In particular when d equals half the spacing the cost is Θ_K(nT). Any strictly larger radius closes all gaps, raising the order by a factor comparable to log T. Placement is real and uncharged. These conclusions concern the specified family of finite symmetric products. They do not assume a sampling oracle for ζ in the critical strip.

**Close probes, upper bound.** First let d≤n^(−2), and take r=max(d,τ^(1/(K+2))). For large T this is ≤n^(−2) and h/r tends to zero exponentially. At each y=c_i±r, use t=1/y and F₁,...,F_K to read

    R_K(y)=Σ_x (y−x)^(−K)

with absolute error O_K(2^(−b)) at precision b per probe, by expanding 1/(y−x)=1/y+[x/(1−tx)]/y². Subtract the known double-center response and multiply by (±r)^K/2 with the sign of y−c_i. Use the 2n unknowns B_j=b_j/r, U_j=(b_j²+u_j)/r². For p_j=r/(y−c_j), the two equations per center have terms

    (±1)^K Σ_j [K p_j^(K+1) B_j + binom(K+1,2) p_j^(K+2) U_j]

and errors O_K((h/r)³+2^(−b) r^K). This follows from Taylor expansion for the two points in each cluster. The cubic error sums because Σ|p_j|^(K+3) is bounded. The diagonal block rows are (±K,binom(K+1,2)). Each block is invertible, and off-block absolute row sums are O_K((nr)^(K+1)) by the uniform spacing. The full inverse is bounded in maximum row-sum norm by the geometric series for a small perturbation of the block diagonal inverse.

Multiplying the recovered U by r² thus gives b_j²+u_j to error O_K(h³/r+2^(−b)r^(K+2)). The first term is o(τ). In the all-real case every target is nonnegative. In the displaced case one is ≤−cτ for a fixed c>0, since b_j²≤τ/T² and the real displacement is at most a constant times T√|u_j|. Choosing b a sufficiently large fixed constant plus ⌈log₂⁺(r^(K+2)/τ)⌉ separates them.

**Close probes, lower bound.** The exact transcript construction of ONE-196 always gives Ω_K(n). Use its variant Q₁=D²+τS². The largest imaginary split is (1+o(1))h/T, with center error O(τ n log n). Its displacement exceeds h because q/(2c_j²√(1/c_j−1)) exceeds 2T uniformly for large T. For d≥τ^(1/(K+2)) and d≤n^(−2), at every permitted t,

    Σ_j |t/(1−tc_j)| = O(1/d+n log n) = O(1/d).

The same bound holds on a complex disk of radius c d around t for a small absolute c. Indeed the distance to each pole 1/c_j is bounded below by a constant times d for bounded t away from zero, and the other cases follow directly. The sorted reciprocal center gaps are comparable to Δ. Thus log(P₁/P₀)=log(1+τ[S(1/t)/D(1/t)]²), interpreted by continuity at t=0, has modulus O(τ/d²) on these disks using the branch near zero of log(1+w). Cauchy's estimate bounds changes of every allowed response by C_K τ/d^(K+2), since F_p=−(log P)^(p)/(p−1)!.

Simulate exactly at the double centers. Queries with 2^(−b)≥C_K τ/d^(K+2) are automatically compatible with the perturbation. If the number of remaining queries is smaller than a constant times n, impose the zeros of S only for those, as in ONE-196. All replies would be compatible, impossible. Combining with the exact-query bound gives the first order formula for d≤n^(−2). For n^(−2)≤d≤Δ/2, monotonicity already gives Ω_K(nT).

## ONE-199 · Interlaced probes at the last available sites

For every d≤Δ/2, take y_i=c_i+Δ/2, including the final point just past the block. The value log|P(1/y_i)| and F₁(1/y_i) recover Q(y_i),Q′(y_i) using

    Q(y_i)=y_i^(2n) exp(log|P(1/y_i)|),
    Q′(y_i)/Q(y_i)=2n/y_i+F₁(1/y_i)/y_i².

Each pair factor is positive there. Uniformly Q(y_i)/D(y_i)²=1+o(1) by the small shifts and spacing, and the logarithmic derivative is O(n log n). Therefore errors ≤2^(−b) change values and derivatives by at most a polynomial in n times D(y_i)² 2^(−b).

For H=Q−D² of degree at most 2n−1 let E(z)=∏(z−y_i) and l_i(z)=E(z)/((z−y_i)E′(y_i)). Hermite interpolation gives the exact identity

    H(z)=Σ l_i(z)² [ H(y_i)+(z−y_i)(H′(y_i)−2l_i′(y_i) H(y_i)) ].

At z=c_j divide by D′(c_j)². The errors are amplified only polynomially because |l_i′(y_i)|=O(n log n), |c_j−y_i|≥Δ/2, and

    |l_i(c_j) D(y_i)/D′(c_j)|
      = |E(c_j)/D′(c_j)| · |D(y_i)/E′(y_i)| / |c_j−y_i|.

Each of the first two ratios is at most (Δ/2) times a product of factors 1+1/(2l), each l=1,...,n occurring at most twice. This is polynomial by summing logarithms. Since H(c_j)=Q(c_j), use the normalized sign threshold of ONE-195 with b=O(T+log n). This completes the O(nT) bound even when only exact midpoints remain between clusters.

## ONE-200 · After closure

For d>Δ/2 every finite reciprocal location lies outside the entire block of centers. Freeze the outer quarters at double centers and vary only the central half as in the lower bound of ONE-195, with b_j=0. Choose a fixed interval [a,b] containing the central half strictly in its interior and lying strictly inside the full block for all large n. The central nodes stay a fixed distance from both ends. The low-precision estimate still follows by matching a sufficiently small fixed fraction of n power sums. In detail, use a complex disk centered at the midpoint of the central half with radius strictly between the half-length of that subblock and its distance from the nearest allowed reciprocal location. The two radii have ratio bounded away from one uniformly. On the disk the variable summands of F_p are bounded uniformly in t and the log summands have bounded derivative. For sign changes of 1−tx use the real part of a local logarithm and subtract its center value. Frozen summands cancel in the comparison.

For the same Jacobian argument use

    X=(x−a)/(b−x),    Y=(1−ta)/(1−tb),
    1−tx=(1−tb)(Y+X)/(1+X).

Y is positive and its derivative (b−a)/(1−tb)² is positive, since no reciprocal location lies in [a,b]. X at the centers is bounded above and away from zero, so a fixed common rescaling of X and Y brings ONE-194 into force. The column and derivative estimates of ONE-195 now apply with a constant fraction of n variables. This gives Ω_K(n²). The O(n²) upper bound uses the same near-zero interpolation sites as ONE-195, valid even at d=1. This completes ONE-198.

## ONE-201 · Two exact reconstructions with rounded readings

Run python3 -B clearance.py and python3 -B midpoint.py alongside split_model.py and samcalc_v3_4.py. The illustrative cluster counts are independent of T=64. In clearance.py use K=2 and six clusters with alternating b_j=±h/T² and u_j/τ=(1,−1,2,3,0,−2). With r=2^(−k), round F₁,F₂ to 10+max(0,140−4k) binary places. SAMcalc _inverse solves the coupled rational system. For k=10,16,24,32,35 the largest normalized error in (b_j²+u_j)/τ stays below .000217. Dropping 16 bits at k=24 and 32 gives errors above 12 and 10 respectively. See clearance.txt and clearance.json.

midpoint.py uses twelve clusters with alternating shifts and u_j/τ cycling through −2,...,2. SAMcalc native_log and native_exp at 620 trits supply midpoints for the finite rounded experiment. Rational Hermite evaluation of −Q(c_j)/D′(c_j)² in units τ targets (u_j−b_j²)/τ up to the small product factor of ONE-195. At 160,140,120 binary places the largest errors from that target are about 2.23·10^(−11), .0000284 and 39.53. See midpoint.txt and midpoint.json. These observations use the actual midpoint choices in the scripts. The displayed errors concern those rational calculations. No control_outcome returned.

<a id="one-integer"></a>

# ONE · Watching the trailing zeros of a maximum

For a positive integer N, choose a positive integer n. For each j from n+1 to 2n, multiply together the primes p for which pj≤N. Multiply all these products. Keep the largest result as n varies.

**Ordinary RH is equivalent to the number of trailing binary zeros in that maximum dropping infinitely often.** At N=135166 the count dropped from 43 to 25. A drop can be read from the maximizing index itself, with no need to construct the product. The finite scan covers all N through 262144. Establishing infinite drops directly from the arithmetic remains open.

Keywords — Riemann hypothesis, primorial, hyperbola, trailing zeros, optimization, generating function, SAM arithmetic, entropy, signed measures, inverse observations.

The first theorem below gives a second test using the very same products. For the drop theorem see ONE-120–131. The SAM digit version below has a cubic budget and only one output bit per tick. Its density is irrational exactly on RH (ONE-133–142). For the cost of paying for these products by binomial coefficients see ONE-98–119 and ONE-132.

# ONE · Can these primes fit in N bits?

For each integer from n+1 to 2n, keep every prime whose product with that integer is at most N. Multiply the kept primes, including repeats. **The answer is yes for every pair of positive integers N,n exactly when ordinary RH holds.** For N=16,n=4 the result is 48. A direct binomial divisibility approach exceeds the log budget asymptotically by at least .00058246 N under the hypotheses of ONE-100 and ONE-108. Allowing signed floors gives an exact minimum cost whose growth exponent equals the supremum of zero real parts (ONE-101–103). The independent upper bound remains open.

Keywords — Riemann hypothesis, SAM arithmetic, primorial, hyperbola, bit length, binomial divisibility, entropy gap, spectral recovery.

# A rectangle under a hyperbola

## ONE-94 · Integer theorem

Write R(m) for the product of primes ≤m, with R(0)=R(1)=1. For positive integers N,n let

    H(N,n) = ∏_{j=n+1}^{2n} R(⌊N/j⌋) = ∏_{p prime} p^{max(0,min(n,⌊N/p⌋−n))}.

Each lattice cell (p,j) with p prime, n<j≤2n and pj≤N contributes p. In particular H divides N! by Legendre's formula. For example H(16,4)=6·2·2·2=48.

**The following are equivalent.**

* Ordinary RH.
* H(N,n)<2^N for every N,n≥1.
* H(n²,n)<2^(n²) for all sufficiently large integers n.
* For every real x>0, T(x)=∫₁² θ(x/u)du ≤ x log 2, where θ(t)=log R(⌊t⌋).

The forward inequality is strict even in the last statement. The universal integer test also works replacing R(m) by lcm(1,...,m)/lcm(1,...,⌊√m⌋), i.e. keeping the odd powers. A direct uniform arithmetic bound for the cell product remains open. Earlier primorial growth comparisons in reading 12, §9 integrate over a linear interval. Here the reciprocal coordinate fixes the benchmark at an exact binary power and allows two independent integer arguments.

## ONE-95 · The uniform upper estimate on RH

Let ψ(t)=Σ_{p^a≤t}log p. Put A(x)=∫₁² ψ(x/u)du and

    K(s)=∫₁² u^(−s)du/s=(2^(1−s)−1)/(s(1−s)),     K(1)=log 2.

For x≥2, inverse Mellin integration of (−ζ′/ζ)(s)K(s)x^s on Re s=2 gives

    A(x)=x log 2−Σ_ρ K(ρ)x^ρ − log(2π)
          +Σ_{j≥1} (2^(2j+1)−1)x^(−2j)/(2j(2j+1)).

Indeed K is the transform of max(0,min(1,t−1)), the length of [1,2] below t. Vertical quadratic decay justifies inversion termwise. Shift to Re s=−R, R odd tending to infinity. The standard log derivative bounds O(log² |t|) on a sequence of horizontal contours in each fixed strip and O(log(2+R+|t|)) on the left edge (from the functional equation) leave O((2/x)^R log R/R). The residue at zero uses ζ′(0)/ζ(0)=log(2π). Zeros count with multiplicity. On RH, Σ|ρ|^−2=2+γ_E−log(4π)<.047 by the completed zeta product (reading 11 Theorem 6). Thus the absolute zero sum is bounded by (1+√2)·.047√x<.114√x. The last sum is at most 2Σ_{j≥1}1/(2j(2j+1))=2(1−log 2). Hence

    A(x) < x log 2+.114√x−1.

For x≥8 the even powers alone contribute at least ψ(√(x/2)). For real t≥2 let d=⌊t/2⌋. Each prime-power term in the factorial valuation of binom(2d,d) contributes zero or one, so it divides lcm(1,...,2d). It is at least 2^d from the product ∏(1+d/j), 1≤j≤d. Thus ψ(t)≥d log 2≥t log 2/4. Consequently even powers contribute at least √x log 2/(4√2)>.122√x. For 2≤x<8 the constant −1 already suffices. Below 2 the integral vanishes. This yields the strict upper estimate for primes and for odd powers. Since u↦θ(x/u) decreases weakly,

    nT(x)−θ(x) ≤ log H(N,n) ≤ nT(x),    x=N/n,

by the two Riemann sums. This gives the integer assertion without any finite startup.

## ONE-96 · Converse

Assume only the square diagonal bound eventually. The Riemann comparison gives T(n)≤n log 2+θ(n)/n≤n log 2+log n. Monotonicity between integers gives T(x)≤x log 2+O(log(2x)) for x≥1. Omitted prime powers contribute O(√x log²(2x)) by counting bases and exponents. The integral assertion alone gives the same estimate for A. Thus for some constant C the function

    x log 2+C√x log²(2x)−A(x)

is nonnegative for x≥1. Its Mellin transform against x^(−s−1) initially on Re s>1 is regular at every real s>1/2 by cancellation at 1, the absence of real zeros there and the transform K(s)(−ζ′/ζ)(s) for A. Landau's theorem on Laplace integrals of nonnegative functions after x=exp y forces convergence throughout Re s>1/2. Every right zero would give a pole there, since the numerator of K can vanish only on Re s=1. The functional equation finishes the argument. This applies equally to the odd powers by domination of H.

## ONE-97 · Exact demonstration

Run python3 -B hyper.py with the staged standalone engine. The SAMcalc operations sieve_primes and balanced_product supply the two product representations. Python organizes the cell counts, checks divisibility and compares bit lengths. hyper.txt gives N, first maximizing n over 1≤n≤N and maximum (bit length once N>20) for selected N≤256. All 32896 pairs agree, divide N! and fit N bits. For instance the maximum at N=256 occurs first at n=7 with 187 bits. The square rows list n, product for n≤6 or bit length thereafter, and remaining bits through n=64. No native control_outcome was returned.
# The maximizing index and the generating function

## ONE-120 · A dichotomy for a finite maximum

For positive integer N define

    Z_N=max_{n≥1} H(N,n),     j_N=least maximizing n,
    H(N,n)=∏_{n<j≤2n} R(⌊N/j⌋).

Only 1≤n≤N need be inspected. For N=256 the exact check in ONE-97 gives j_N=7. Let F(x)=T(x)/x for x>0, in the notation of ONE-94. Then

    lim (log Z_N)/N = sup_{x>0} F(x) ≥ log 2.

Indeed all the products are bounded above by the corresponding integral and for each fixed x, n≈N/x attains the limit F(x) by the Riemann bound and continuity. PNT gives F(∞)=log 2. On RH the supremum is approached only at infinity and j_N/N→0 by strictness in ONE-95. Off RH the supremum is strictly larger by ONE-96 and is attained on a compact interval.

## ONE-121 · One prime governs the entire late record if RH fails

In that case there is a unique prime p for which F(2p)=sup F. In fact

    F(x)=∫_{x/2}^x θ(t)dt/t²,      F′(x)=(θ(x)−2θ(x/2))/x²

off its knots. The numerator never vanishes for x≥2 by squarefreeness of the primorial. Derivative jumps upward at primes, downward at twice primes. A maximum can only occur at 2p. At two different such arguments the coefficients of log 2 in the rational linear combinations F(2p) are 1/(2p), distinct. Unique factorization excludes ties. The convergence in ONE-120 forces N/j_N→2p, and this holds for every maximizing choice.

Put W=2θ(p−1)−θ(2p)+log p. For every n with N/n sufficiently close to 2p the exact value is

    log H(N,n)= n W + Σ_{p<q<2p} ⌊N/q⌋ log q
                 + min(n,⌊N/p⌋−n) log p,

where q ranges over primes. Indeed q<p contributes n copies, p<q<2p contributes ⌊N/q⌋−n, and larger primes contribute zero. Here |W|<log p by the strict one-sided derivative signs at the maximum. Also W≠0 by unique factorization (the coefficient of log 2 is nonzero for p>2, and for p=2 use log 3). Thus the maximizer is eventually unique. With m=⌊N/p⌋ it is precisely

    j_N=⌊m/2⌋ if W<0,       j_N=⌈m/2⌉ if W>0.

The local formula attains that unique peak, and these candidates themselves lie in the neighborhood for all large N. For P a common multiple of 2p and all primes q<2p,

    Z_{N+P} = Z_N exp(P F(2p))

eventually, with the factor an integer by the cell formula. Hence the ordinary generating function Σ Z_N z^N is rational if RH fails.

## ONE-122 · Under RH the loss has order N^(2/3)

Let x=N/n. Exactly,

    N log 2−log H(N,n)=n[x log 2−T(x)] + L(N,x),
    L(N,x)=Σ_{x/2<p≤x} {N/p}log p.

Here the flat part of r gives exactly n, and the sloping part loses one fractional part per prime. On RH, as x→∞,

    x log 2−T(x)=√x [A(log x)+o(1)],
    A(y)=2(√2−1)+Σ_ρ K(ρ)exp(i Im ρ·y).

This follows from ONE-95 and ψ(t)−θ(t)=ψ(√t)+O(t^(1/3)log²(2t)) by removing even powers, with PNT on the square contribution. The zero sum is absolutely and uniformly convergent, bounded by .114. Thus the bracket is bounded above and bounded away from zero. In particular n near N^(1/3) gives loss O(N^(2/3)) since L≤θ(x). At a maximizing n, x→∞ by ONE-120. The first term then forces n=O(N^(1/3)).

For n≤N^(1/3), i.e. n≤√x, the rounding loss is ≫x uniformly. Indeed {N/p}<δ with 0<δ<1 restricts p to one of at most n+1 intervals of length ≤δx/n. By the elementary sieve of ONE-100 the number is O(δ x/log x) for any fixed δ and sufficiently large x, with absolute implied constant since log(δ x/n)≥(log x)/3 eventually. Choose δ small. PNT leaves a positive proportion of the log mass in (x/2,x] outside these intervals. This gives L≫x and hence n≫N^(1/3) at the maximum. We obtain

    j_N ≍ N^(1/3),     N log 2−log Z_N ≍ N^(2/3).

## ONE-123 · A rationality reversal

Ordinary RH is equivalent to *nonrationality* of the ordinary generating function of Z_N. On RH its radius is exactly 1/2 by ONE-120, yet every derivative series converges absolutely on the closed disk by ONE-122. A rational function with this finite radius has a pole on that circle, impossible even by boundedness. The off-RH case is ONE-121. Also, j_N has growth exponent exactly 1/3 or 1 and these cases separately identify RH and its failure.

## ONE-124 · The exact rounding constant

Unconditionally, as x→∞, N/x between two fixed positive multiples of √x,

    L(N,x)=x/4+o(x).

By PNT and the Weyl criterion applied to weighted points, it suffices to show Σ_{x/2<m≤x}Λ(m)e(hN/m)=o(x) for fixed nonzero integer h, with e(t)=exp(2πit). Prime powers beyond the first contribute o(x), and the fractional part has only a measure-zero discontinuity on the circle. Here are details using only the classical van der Corput second derivative estimate for exponential sums and a convolution identity.

Write U=x^(1/5), subscripts ≤ and > for restriction at U, * for Dirichlet convolution and 1 for the constant sequence. Then

    Λ=Λ_≤ + μ_≤ * log − μ_≤ * 1 * Λ_≤ + μ_> * 1 * Λ_>.

Expand using log=1*Λ and μ*1 equal to the convolution identity. The first term vanishes on our interval. For the two middle sums the short factor d≤U² has coefficient bounded by 1+log x (use Σ_{m|d}Λ(m)=log d). The other variable l has length scale Y=x/d≥x^(3/5). Write R=|h|N/x≍√x. On any subinterval the phase as a function of l has second derivative of magnitude ≍R/Y² with fixed sign. Thus its unweighted sum is O(√R+Y/√R), with at most another log x for a log weight by partial summation. Summing over d gives o(x).

In the last convolution group μ_>*1 opposite Λ_>, so each variable is >U and each coefficient O_ε(x^ε) by the standard divisor bound. On a dyadic box of lengths comparable to Y,J with Y≥J and YJ≍x, use Cauchy in the longer variable and expand the shorter square. Diagonal contribution to the squared modulus is O_ε(x^(2+4ε)/J). At shorter-variable separation r≥1 the phase difference on the longer interval has second derivative of size ≍Rr/(JY²), and the product constraints cut out one interval. The second derivative estimate gives O(√(Rr/J)+Y/√(Rr/J)). Summing over separations and starting positions, the squared modulus divided by x² is

    O_ε(x^(4ε)[1/J+√R/Y+1/√R]).

Since J≫x^(1/5) and Y≫√x this saves a power for small ε even after summing the boxes. All constants are uniform in the stated range.

## ONE-125 · A nonconstant almost periodic leading term on RH

Define

    G(y)=min_{v>0} [√v A(y−log v)+1/(4v)].

Under RH,

    (N log 2−log Z_N)/N^(2/3)=G((2/3)log N)+o(1).

Indeed ONE-122 confines the discrete optimizers v=n/N^(1/3) to a compact positive interval. The same applies to all continuous minimizers by the positive uniform bounds on A. ONE-124 now gives uniform approximation there. Taking the mesh to zero is valid by uniform continuity of A. The mapping A↦G commutes with translation and is Lipschitz in the uniform norm on this bounded positive range, by compactness of the minimizing interval. Hence G is Bohr almost periodic.

This minimization retains variation. A is nonconstant by averaging against any one zero frequency (absolute convergence and K(ρ)≠0). Put a=inf A>0. Then inf G=min_{v>0}(a√v+1/(4v)) by translation. If G were constant every minimizing v would have to be the same unique optimizer (2a)^(−2/3) of the last expression and A would equal a everywhere. Thus G is nonconstant. By recurrence and the vanishing mesh of (2/3)log N, the limit set of the normalized losses is the whole nondegenerate closed interval [inf G,sup G]. This uses no independence assumption on zero ordinates.

## ONE-126 · Further equivalent observations

On RH the generating series is transcendental over the rational functions in z. A convergent algebraic germ has a convergent Puiseux expansion at a finite singularity (classical Newton–Puiseux theorem). Bounded derivatives of all orders on approach from the disk exclude both negative powers and a first nonintegral power. Thus every point on the circle would be regular, contrary to the radius. Off RH the rational expression from ONE-121 even has rational coefficients.

There is also an elementary prime-support test. On RH the largest prime dividing Z_N grows as N^(2/3+o(1)), since x=N/j_N≍N^(2/3) and all primes up to x/2 occur. Off RH the primes are eventually from a fixed finite set. Even the assertion that infinitely many distinct primes ever divide any of the maxima is equivalent to RH.

## ONE-127 · Trailing binary zeros give the index

For all N≥4 the maximizer is unique and j_N=v₂(Z_N). Indeed write m=⌊N/2⌋. A positive exponent of two is min(n,m−n). For m/2<n<m, reflection to m−n preserves this exponent, weakly increases all others and strictly increases the exponent of 3, since m−n<⌊N/3⌋<m. The inequality follows at once for N≥12 and by direct substitution below 12 where such n exist. Products for n≥m are one. Hence all maximizers are in n≤m/2, where the exact power of two distinguishes the products. This gives an unconditional way to recover the optimizer by reading the maximum alone.

## ONE-128 · A drop characterizes RH

The equivalent conditions below use only the maximizing product and its index.

1. Ordinary RH.
2. The trailing zero count of Z_N decreases infinitely often.
3. For some constants λ>1, 0<δ<1 and all sufficiently large X, there is an integer N∈[X,λX] with j_N≤(1−δ)j_{N−1}.

Off RH, ONE-121 makes j_N eventually nondecreasing. Here is why RH forces even the stronger drops. Write L=log 2 and

    f(u)=Σ_ρ cos(γu)/|ρ|²,      γ=Im ρ.
    A(u)=2(√2−1)+√2 f(u−L)−f(u).

On RH,

    2A(L)−A(L+h)−A(L−h)
      ≥2(√2−1) Σ_ρ (1−cos(γh))/|ρ|² ≫ h log(1/h)

as h↓0, by the classical Riemann–von Mangoldt count for 1/h≤γ≤2/h. Let y=(2/3)log N, v=n/N^(1/3), z=y−log v=log(N/n). At an optimizer v is confined to a fixed positive compact interval. Its normalized loss is √v A(z)+1/(4v)+o(1), uniformly there and on a slightly larger compact interval. For z=L one of z±h decreases A by arbitrarily many multiples of h for a suitable sufficiently small fixed h. Replacing v by v exp(∓h) changes the prefactors by only O(h), uniformly. Choose h so the improvement is strictly positive uniformly in v, with a fixed margin. By uniform continuity, the same improvement with half the margin holds in a fixed neighborhood of L and for all sufficiently close uniform almost periods added to that neighborhood. Rounding the alternative v to the available mesh changes its objective by o(1). Consequently the maximizing log(N/j_N) avoids intervals [a−b,a+b] of one fixed positive radius b whose centers are relatively dense in the real line.

Finally |log(N/j_N)−(2/3)log N|≤D for a constant D. Starting at any sufficiently large integer M, choose a forbidden interval with left endpoint above (2/3)log M+D and within a bounded distance of it, possible by relative density. By a bounded multiple of M the sequence has passed its right endpoint. At the first crossing, log(N/j_N) has increased by at least 2b in one step, so j_N/j_{N−1}≤e^(−2b) N/(N−1)≤e^(−b) eventually. This is the required proportional decrease. No independence of the zero phases is used.

## ONE-129 · Computing a maximum without a product

For n≥2 let l_n=log H(N,n). Then

    l₁=θ(N/2),     l_n−l_{n−1}=θ(N/(2n−1))+θ(N/(2n))−θ(N/n).

This telescopes the two moving boundaries. Up to N/4, the first two θ terms count at least 2 as an underlying prime, so the slope cannot vanish by unique factorization (the coefficient of log 2 is 1). Group runs where all three floor quotients remain constant. Each quotient has O(√N) distinct values, by splitting at √N. Thus only O(√N) endpoints need evaluation after building θ. maxima.py uses SAMcalc sieve_primes and native_log at 48 trits, binary search and interval addition. It checks every computed slope interval excludes zero and the best endpoint lower bound exceeds all competing endpoint upper bounds. Where either fails more precision would be needed.

Run python3 -B maxima.py. maxima.txt checks agreement with exact products at all 253 integers N=4,...,256 and reports powers of two from 4 through 8388608. Columns are N, j_N, run count, two bounds on N log 2−log Z_N, and floating normalized index and loss. At the last site 6391 runs give j_N=129 and loss between 47241.36992297 and 47241.36992298. No native control_outcome was returned.

## ONE-130–131 · An exact rolling maximum

From N−1 to N, every p dividing N adds log p simultaneously to the scores for

    ⌈q/2⌉≤n≤q−1,    q=N/p.

This is exactly the condition n<q≤2n. A heap merges the prime multiples from 2p onward. A local segment tree adds the lower log endpoint to the interval and maintains the best two scores at distinct indices under lazy addition. At N every n has at most N prime cells since there are n columns and each has ≤N/n entries. Thus if the gap exceeds N times the maximum interval width then even the largest possible correction of any runner-up cannot change the maximizing index. SAMcalc supplies prime enumeration and outward logs. The event count through X is O(X log log X) by the reciprocal prime bound and each update uses O(log X) operations. The fixed precision test may need refinement beyond the demonstrated range.

Run python3 -B maxima.py then python3 -B jumps.py 262144. jumps.txt reports 697332 nonempty updates and minimum certified margin 28608284850379791472 in units 3^(−48). All powers of two in range agree with ONE-129. indices.bin is the array j_N in little-endian unsigned 32-bit form, including sentinel 0 then j₁=j₂=j₃=1. For octave (R/2,R] the columns are R, j_R, number of strict drops, most severe proportional drop location and old/new values, then largest absolute rise location and old/new values. In the last octave 355 drops occurred, including 43 to 25 at 135166. **ONE-131.** The initial code jumps_initial.py used floor(q/2)+1 for the lower endpoint and missed N=4, failing the margin assertion (jumps_initial.txt). The corrected formula includes equality at 2n. No native control_outcome was returned.

# A cubic budget from ordinary SAM digits

## ONE-133 · Base 54, all scales

Let b_m be the number of digits in base 54 of lcm(1,...,m), minus one, with b₀=0. Then ordinary RH is equivalent to

    Σ_{j=n+2}^{54n} b_{⌊n³/j⌋} < n³     for every positive integer n.

Requiring it only eventually suffices. No prime or real-valued input is required. For n=4 the sum is 7 against 64. The open step is an independent argument keeping every sum below its cubic budget.

For fixed B≥2 set A_B(x)=∫₁ᴮ ψ(x/u)du and K_B(s)=(B^(1−s)−1)/(s(1−s)). Exactly as in ONE-95, for x≥B,

    A_B(x)=x log B−Σ_ρ K_B(ρ)x^ρ−log(2π)
             + Σ_{j≥1}(B^(2j+1)−1)x^(−2j)/(2j(2j+1)).

The last sum is ≤B(B/x)²/[6(1−(B/x)²)] when x>B. On RH the absolute zero sum is ≤.047(1+√B)√x. For B=54 and x=n² with n≥20 this gives A_B(x)<x log B+.393n. Right Riemann summation starting at j=n+1 costs at most n A_B(x). Omitting that first cell saves ψ(t) in the logarithmic sum, t=n³/(n+1). For d=⌊t/2⌋,

    ψ(t)≥log binom(2d,d)≥2d log 2−log(2d+1)>.393 n².

Indeed 2d≥20n²/21−2 and log(n²+1)/n² decreases for n≥20. Rounding down to b_m can only lower the sum. This gives the comparison for every n≥20 on RH, and ONE-136 covers smaller n.

For the converse the total cost of the two endpoint operations (right summation and omitting a cell) is ≤2ψ(n²)=O(n²) by Chebyshev's bound. Replacing logs by b_m log B costs O_B(n). Hence an eventual bound implies A_B(n²)≤n²log B+O_B(n). Monotonicity fills adjacent squares with O_B(√x) cost, giving A_B(x)≤x log B+O_B(√x). Landau's argument from ONE-96 applies with K_B, whose numerator has no zeros in 1/2<Re s<1. This gives the converse independently of the constants of the forward estimate.

## ONE-134 · Even the full row eventually works

For all sufficiently large n the analogous test starting at j=n+1 is also equivalent to RH, for B=54 and indeed any fixed integer B≥2 satisfying

    .047(1+√B)<(1−1/B)/2,

using the corresponding base digits. In fact for N=n³ and x=n² the Riemann loss for ψ is

    Σ_{x/B<m≤x} Λ(m){N/m} = x(1−1/B)/2+o_B(x)

by ONE-124 (the argument works on any fixed positive interval of m/x by the same dyadic subdivision or derivative bounds). This pays for the full zero sum on RH. The converse is unchanged. Finite comparisons of the full row impose no extra hypothesis.

## ONE-135 · Binary variant with raw lengths

Write l_m for the binary length of lcm(1,...,m), including its leading bit. Then

    Σ_{j=n+1}^{2n−1} l_{⌊n³/j⌋} < n³

for every n≥1 iff RH. Equivalently one can require that the product of those LCMs be less than 2^(n³). On RH for n≥2 the logarithmic sum including the last column at j=2n is below n³ log 2+.114 n²−n by ONE-95. Removing that column saves ψ(n²/2)≥⌊n²/4⌋ log 2. Rounding up to lengths adds at most (n−1)log 2. The resulting bound is strictly below n³ log 2 since .114<log 2/4. At n=1 the sum is empty. The product test follows by domination and either eventual inequality gives the converse just as in ONE-133.

## ONE-136 · Integer replay

Run python3 -B cube.py with channel.py, hankel.py and samcalc_v3_4.py. The present built-in base54_differences samples even squares only. The dense digit extension uses sieve_primes and exact threshold crossings. All 90 sampled differences through this range agree with the built-in. cube.txt lists n and the remaining cubic budget in ONE-135, the full base-54 row and ONE-133 respectively for every n from 1 through 256. All are positive. The last row is 68017, 21500, 37853. Only the reduced base-54 row for 1≤n≤19 is needed for the all-scale argument. No native control_outcome returned.

# An arithmetic queue with an irrational or periodic output

## ONE-137 · A binary reading from the base-54 digits

Use only the SAM source b of CUBE.md. Start a₀=M₀=Q₀=0. Form

    a_m=max(a_{m−1}, b_m−b_{⌊√m⌋}−1),
    M_N=max_{1≤n≤N} Σ_{n<j≤2n} a_{⌊N/j⌋},
    Q_N=min(M_N,Q_{N−1}+1),          bit_N=Q_N−Q_{N−1}.

Thus M is a nondecreasing arrival count. Each tick serves one pending unit if possible. These are integer operations. The following conditions separately characterize ordinary RH.

* M_N/N sets infinitely many strict records.
* The output is not eventually periodic.
* Its limiting density is irrational.
* Q_{2N}−2Q_N tends to positive infinity.

The mechanism is a transition in the location of the maximizing row. In the failure case its scale N/n stays bounded and the entire asymptotic optimization uses finitely many input levels. On RH the optimizer continually moves into new input.

## ONE-138 · Integral slope and finite attainment

Let L=log 54 and ψ_o(m)=ψ(m)−ψ(√m), counting the odd powers. Then

    ψ_o(m)−2L ≤ L a_m ≤ ψ_o(m).

Indeed each unmaximized term already satisfies these bounds, and the upper bound is nondecreasing. Define P(x)=∫₁² a_{⌊x/u⌋}du/x. As in ONE-120, M_N/N→λ=sup P(x) and λ≥α=log 2/L by PNT. On RH, P(x)<α for every x by ONE-95, so all finite scores are below their limiting slope. This forces infinitely many records. Moreover α is irrational since no positive powers of 54 and 2 agree.

If λ=α, the displayed approximation gives ∫₁² ψ_o(x/u)du≤x log 2+4L. Restoring even powers adds O(√x), so Landau's argument ONE-96 gives RH. Thus on failure λ>α. The continuous P is piecewise affine in 1/x between positive integer knots, by writing a as its nonnegative jumps and using r(x/d)/x for a jump at d. The maximum is attained at a positive integer x₀ and is rational. Choose N divisible by all integers through x₀ and n=N/x₀. The exponent counts for every jump d≤x₀ now have N/d integral, so M_N=Nλ exactly. Further strict records are impossible.

## ONE-139 · Eventual periodicity on failure

On failure all maximizing x=N/n stay bounded by the strict excess over the limiting slope of P at infinity. Choose a fixed integer R beyond that bound and beyond x₀. Truncate the input a at R, retaining its level thereafter. This cannot increase any score and preserves all maxima eventually. The problem now has only finitely many jumps Δa_d, giving

    M_N=max_n Σ_{d≤R} Δa_d max(0,min(n,⌊N/d⌋−n)).

For real n between 1 and N the expression inside is piecewise linear with knots at ⌊N/d⌋ and half those values. It suffices to inspect the endpoints and the adjacent integers on both sides of each knot. On any fixed residue class modulo 2R! these finitely many candidates are affine in N, and so are their scores eventually by comparing affine branches. The maximum is then affine with slope λ since the limit holds. Thus M_N=λN+periodic eventually.

The identity Q_N=min_{0≤j≤N}(M_j+N−j) now gives eventual periodicity of the bits. If λ<1 only bounded backward lags compete. If λ≥1 the running minimum of M_j−j stabilizes (integer sequence bounded below). Thus Q_N has rational slope min(λ,1) and a bounded eventually periodic correction. In particular Q_{2N}−2Q_N is bounded.

## ONE-140 · The output has a quantitative second term on RH

On RH both M_N and Q_N equal

    αN−N^(2/3) G((2/3)log N)/L+o(N^(2/3)),

with the very same nonconstant G from ONE-125. To check this for M_N first compare to the maximizing primorial row, whose loss is O(N^(2/3)). Its cost changes by at most O(n(1+x^(1/3)log²(2x))) in log units by ONE-138 and the odd powers ≥3, hence o(N^(2/3)) there. At an optimizer for M_N we again have x→∞ by strictness. The continuous odd-power integral has exactly the same leading loss √x A(log x)+o(√x) as in ONE-122. Right rounding on the odd powers loses at least the prime rounding amount, since every jump is nonnegative. Thus ONE-122 again confines n to order N^(1/3), where the comparison works both ways.

For Q_N the minimizing index j in ONE-139 satisfies N−j=O(N^(2/3)) since α<1 and M_j=αj+O(j^(2/3)). Uniform continuity of G makes the subleading term at j equal to that at N up to o(N^(2/3)). The linear lag penalty (1−α)(N−j) is nonnegative, and j=N is available. Thus the output density is α, excluding eventual periodicity.

For an explicit doubling margin, .714<A<.943 by ONE-122. The minimum of a√v+1/(4v) is 3(a/4)^(2/3). Consequently .951<G<1.145, and

    liminf (Q_{2N}−2Q_N)/N^(2/3) ≥ (2·.951−2^(2/3)·1.145)/L > .021.

The quantity is also bounded above, which gives the last characterization in ONE-137.

## ONE-141 · Reading through errors

Any o(N) substitutions through position N preserve the rational versus irrational density test. If at most N^(2/3)/200 substitutions occur through every sufficiently large N, compare the count in the second half of a 2N prefix minus that in the first half to N^(2/3)/100. On RH it eventually exceeds this threshold, and on failure it eventually falls below it. Indeed each edit changes this difference by one at most, and 2^(2/3)/200<.008. Cubing makes the comparison integral.

## ONE-142 · Replay

Run python3 -B queue54.py with channel.py, hankel.py and samcalc_v3_4.py. A jump at d adds its height at time N=kd on the same interval ⌈k/2⌉≤n<k as in ONE-130. The queue uses an exact integer segment tree. queue54.txt gives the jump list below 100, exhaustive agreement through 512, first 160 bits and power-of-two checkpoints (N,M_N,Q_N,last record location,number of records including N=1,record fraction). At 131072 the served count is 22084 and 498 records have occurred. queue54.bin contains one byte, 0 or 1, per tick. No control_outcome returned.

<a id="one-cover"></a>

# Why a direct binomial cover loses a fixed amount

## ONE-98 · A truncated Mellin inequality

The hyperbola test suggests paying for each prime cell by divisibility into binomial coefficients, whose combined entropy budget would be N log 2. We can locate a quantitative obstruction, even allowing arbitrary asymmetric splits and fractional weights.

For real λ>0 and 0<a≤1/2 put

    b(t)=⌊t/λ⌋−⌊at/λ⌋−⌊(1−a)t/λ⌋.

These are 0 or 1. At t=x/p^j, λ=x/m, a=l/m they are exactly the contributions to the prime valuation of binom(m,l). Write dμ=dt/t². Then ∫b dμ=H(a)/λ, with H(a)=−a log a−(1−a)log(1−a). For every critical-line zero ρ, unconditionally,

    |∫₀ᴿ b(t)t^(1−ρ)dμ| ≤ 12√R ∫_R^∞ b dμ     (R>0).

Indeed the full Mellin integral at s is λ^(−s)ζ(s)(1−a^s−(1−a)^s)/s, initially on Re s>1 by summing floors and then on Re s>0 by boundedness. This gives the entropy value and zero. Let T=5λ/(4a). For any h>0 the integral of {t/h}−1/2 over any interval has absolute value ≤h/8 by its periodic primitive. Integrating by parts with t^(−2) gives

    ∫_R^∞ b dμ ≥ 1/(2R)−λ(1+1/a+1/(1−a))/(8R²) ≥ 1/(4R) for R≥T.

Here a+1+a/(1−a)≤5/2. For R≥T use the full zero and bound the omitted tail by 2/√R. For R<T the tail mass is at least 1/(4T)=a/(5λ). When b=1 and j=⌊t/λ⌋, necessarily j≥1 and (1−a)t/λ<j. Integrating t^(−3/2) over [λj,λj/(1−a)] for j≤R/λ gives at most

    4(1−√(1−a))√R/λ ≤ (12/5)a√R/λ.

This establishes the estimate even for arbitrarily small splits.

## ONE-99 · Positive dual and a uniform gap

Put r(t)=max(0,min(1,t−1)). Its Mellin value at ρ is K=K(ρ) from HYPER.md, which is nonzero. Choose R=(28/|K|)²>2 and define

    D(t)=1+Re[(conj K/|K|)t^(1−ρ)]/(12√R) for 0<t≤R, and 0 otherwise.

Then 0≤D≤13/12, ∫Db dμ≤∫b dμ for every split by ONE-98, but

    ∫Dr dμ ≥ log 2 − 1/R + (|K|−2/√R)/(12√R)
             = log 2 + |K|²/672.

Here ∫r dμ=log 2. Existence of a critical-line zero is classical (Hardy), independent of RH. Taking the known first zero below 15 gives |K|≥(√2−1)/(225+1/4), hence gap >5·10^(−9). Thus every nonnegative mixture g of these split profiles majorizing r has entropy cost at least log 2+|K|²/672 by integration. If the integrated shortfall ∫(r−g)_+ dμ is ε the cost drops by at most 13ε/12 from this lower bound. Binary trees of splits include multinomial profiles by telescoping. No scale or number of summands restriction is needed for the continuous inequality. The witness uses a zero on the line to rule out a method, independently of whether zeros also exist off the line.

## ONE-100 · Transfer to actual prime divisibility

Let x=N/n tend to infinity with n→∞. Fix C>0. Consider any products of binom(m,l) with m≤Cx and min(l,m−l)≥L(x)→∞. If H(N,n) divides the product, its natural logarithm divided by N has liminf at least log 2+|K|²/672. The result holds with nonnegative real coefficients if divisibility is replaced by domination of valuations.

First, assigning D(x/p) log p to each prime occurrence in H gives total divided by N tending to ∫Dr dμ. Indeed the exponent divided by n is within 1/n of r(x/p), and the prime number theorem applies to bounded piecewise continuous weights on the fixed interval p/x∈[1/R,1]. Changing variable t=x/p gives dμ. We need only the same prices on binomials. Assume l≤m/2 by symmetry. For large x the priced primes have p²>m. When m<x/R none contribute. Otherwise m≥x/R, and for every fixed lower bound a=l/m≥δ>0, priced sum divided by x is

    ∫D(t)b(t)dμ + o(1) ≤ mH(a)/x + o(1).

The prime number theorem is uniform here because the three floors have boundedly many changes on [1/R,C] in p/x, and D is fixed and piecewise smooth there after substitution. Approximate by step functions and use uniform convergence of θ(xu)/x to u on that compact interval. Stirling gives log binom(m,l)=mH(a)+O(log x), of order x in this case.

For a→0, l=o(x), a priced prime must satisfy m−l<jp≤m for some integer 1≤j≤CR. These finitely many intervals each contain O_C,R(l/log l) primes, by the elementary bound below. Hence the priced sum is O_C,R(l log x/log l), which is o(log binom(m,l)) since log binom(m,l)≥l log(m/l) and both log l and log(m/l) tend to infinity with sum log m=log x+O(1). The two cases give a uniform upper ratio 1+o(1) by subsequences. Summation and divisibility yield the claim.

**Short interval bound.** In any interval of length y→∞ put z=⌊y^(1/8)⌋. Let G=Σ_{d≤z} μ_M(d)²/φ(d) with μ_M the Möbius function. This is ≫log z since at least a constant fraction of integers up to each large cutoff are squarefree by the union bound Σ_{j≥2}1/j²<1, followed by partial summation. Define u_r=μ_M(r)/(φ(r)G), and λ_d=d Σ_{k≤z/d} μ_M(k)u_{dk}. Finite inversion gives Σ_{r|d,d≤z}λ_d/d=u_r and λ₁=1. Every prime >z has (Σ_{d|p,d≤z}λ_d)²=1. Summing the nonnegative square over integers in the interval gives

    y Σ_{d,e≤z}λ_d λ_e/lcm(d,e)+O((Σ|λ_d|)²)
      = y Σ_{r≤z}φ(r)u_r²+O(z⁴)= y/G+O(z⁴).

Here gcd(d,e)=Σ_{r|d,r|e}φ(r), and |λ_d|≤z trivially. Adding ≤z small primes gives O(y/log y), as used above.

The restriction on the shorter side matters because with l=1 one can pay for each p by binom(p,1)=p, merely reproducing the original problem. The obstruction concerns the stated method. Signed quotients, other witnesses and unbounded top scales need separate analysis.

# How much signed arithmetic is needed?

## ONE-101 · An exact minimum with a unique optimizer

The binomial obstruction invites a change in what is paid for. Allow cancellation between individual floors. Measure the total mass of positive and negative coefficients before cancellation. This is a natural cost for a signed SAM account.

For T≥2 let ν be a finite signed real measure on [1,∞) with ∫dν(u)/u=0. This condition cancels the linear growth of the floor sum

    f(t)=∫⌊t/u⌋ dν(u)=−∫{t/u}dν(u).

Thus |f|≤‖ν‖, the total variation norm. Require f(t)=r(t)=max(0,min(1,t−1)) on 1≤t<T. Then the minimum possible cost is exactly

    C(T)=V(T)+|c(T)|,    V(T)=∫₁ᵀ|v(u)|du,    c(T)=T∫₁ᵀ v(u)du/u,
    v(u)=Σ_{u/2<d≤u} μ(d)/d.

The unique minimizing account is v(u)du below T, with a single atom −c(T) at T. For T=2 this costs 1+2 log 2.

Indeed if F(t)=ν([1,t]), then f(t)=Σ_{m≤t} F(t/m). Finite Möbius inversion forces F(t)=Σ_{d≤t}μ(d)r(t/d) for t<T. The right side is continuous and piecewise linear with density v, and using it gives the required f. For the remaining balance the most effective location per unit mass is T, strictly so, yielding the stated unique optimizer including when the balance is zero. Finally |c(T)|≤1+V(T) since the value at T before the atom is r(T)=1 by continuity of the truncated integral, and floor differs from its argument by less than one.

## ONE-102 · Every zero imposes cost at every length

Let Θ=sup Re ρ over nontrivial zeros. Unconditionally

    lim log C(T)/log T = lim log V(T)/log T = Θ.

Consequently RH is equivalent to V(T)=O_ε(T^(1/2+ε)) for every ε>0. The total absolute value of the explicit dyadic Möbius averages, with no balancing logs, suffices.

For any balanced account the Mellin transform ∫₁^∞ f(t)t^(−s−1)dt equals ζ(s)∫u^(−s)dν(u)/s on Re s>1 by integration of floors. It continues by boundedness to Re s>0, the pole at 1 being removable. Thus it vanishes at every nontrivial zero. For ρ with β=Re ρ this forces

    0<|K(ρ)|≤(1+C(T)) T^(−β)/β

by subtracting the optimizer from r and bounding the tail. Here K is the kernel of ONE-95. This applies separately to every zero, with no assumption of a rightmost zero. For the upper bound use the classical Littlewood estimate for the summatory Möbius function M(y)=O_ε(y^(Θ+ε)), a standard zero-free half-plane consequence (trivial at Θ=1). Partial summation on (u/2,u] gives v(u)=O_ε(u^(Θ−1+ε)), and integration suffices. The prime number theorem M(y)=o(y) also gives C(T)=o(T) regardless of Θ. These classical estimates enter only on the upper side. The missing independent bound is the square-root exponent for this absolute sum.

## ONE-103 · Exact exponent of the surplus for global majorants

Minimize δ=∫₁^∞(f−r)dt/t² over balanced signed accounts with ‖ν‖≤H and f≥r everywhere. Call the infimum Δ(H). Then

    lim_{H→∞} log Δ(H)/log H = −(1−Θ)/Θ.

In particular this surplus tends to zero even at Θ=1. For every zero, splitting the same Mellin integral at T gives

    |K(ρ)| ≤ T^(1−β)δ + (1+H)T^(−β)/β.

Taking T=(2(1+H)/(β|K(ρ)|))^(1/β) gives the lower exponent −(1−β)/β. For the upper side take the optimizer of ONE-101 and add 4(1+C(T)) times the average of

    ⌊st/T⌋−2⌊st/(2T)⌋,    1≤s≤5,

uniformly in s, with T≥5. These are balanced accounts on [1,∞) of norm at most 3. For t≥T the averaging interval in st/T has length at least 4, hence the fraction with odd floor is at least 1/4 by periodicity. Below T the correction is nonnegative, and below T/5 it vanishes. The resulting f dominates r, has norm at most 13C(T)+12 and surplus O((1+C(T))/T). Thus Δ tends to zero by PNT. For Θ<1 take T=H^(1/(Θ+ε)) with ε small, using ONE-102 with a smaller epsilon to meet the budget. Let ε decrease to zero. For Θ=1 monotonicity supplies upper exponent zero. This identifies the cost of going beyond positive binomial covers in ONE-99.

## ONE-104 · Rational finite certificates

For integer T≥2 divide every [j,j+1) below T into Q equal cells. Place each signed mass v(j)/Q at its left endpoint if positive and at its right endpoint if negative. Restore balance by an atom at T. On [1,T) this majorizes r by monotonicity of each floor in u. The norm is at most C(T)+T/Q, using |v(j)|≤1 by the half-interval harmonic sum and the telescoping differences of 1/u across cells. The integrated excess on [1,T) is at most (1+log T)/Q because moving a floor from u to u+h shifts its m-th jump, at cost ≤(1/u−1/(u+h))/m. Sum for m≤T, then telescope within each unit interval. There is no global majorization claim for this finite rule. With rational thresholds an integer common period exists and the balanced sum is zero at its multiples.

For Q=T² the norm of any such finite majorant with that integrated excess has log exponent at least Θ in the liminf, since the ONE-103 split uses only the shortfall or excess up to T and the absolute bound beyond. The constructed sequence attains Θ. The continuous correction in ONE-103 serves a genuinely different purpose.

## ONE-105 · Replay

Run python3 -B budget.py. SAMcalc 3.4 sieve_mobius_omega supplies μ. TernaryBall and native_log at scale 100 give outward enclosures in budget.txt. At T=16384 the V and C values lie respectively in (78.73480,78.73481) and (79.76916,79.76917). The signed c switches from negative at 8192 to positive at 16384. The grid rows use T=3,4,6,8,12 and Q=T². Exact rational checks at each jump interval test dominance up to the next left limit, and the final two intervals are norm and integrated excess. At 12 the 1584 dictionary locations give 1585 cuts and excess between .00608029 and .00608030. No control_outcome returned.

# A negative balance at denominators 33 to 39

## ONE-106 · A unique signed binary representation

Put m(u)=Σ_{d≤u}μ(d)/d (zero below 1). The central split b_y(t)=⌊t/y⌋−2⌊t/(2y)⌋ gives

    r(t)=∫₁^∞ b_y(t) m(y)dy.

Indeed the effective floor density is m(u)−m(u/2)=v(u) from ONE-101, and the integral is local. Among locally finite signed mixing measures supported on y≥1 the representation is unique. The difference of any two would induce zero floor measure by finite Möbius inversion. Thus the difference equals twice its pushforward under doubling, which iterated forces zero on every compact interval. The unsigned mass through T has log exponent Θ by ONE-102 (V(T)≤3∫₁ᵀ|m|) and partial summation using the classical bound there and Σ μ(d)/d=0 when Θ<1. For Θ=1 use |m|≤1. The integrated absolute entropy is finite because the classical zero-free region estimate M(u)≪u exp(−c√log u) for the summatory Möbius function implies ∫₁^∞|m(u)|du/u<∞ by partial summation. Thus Fubini gives signed entropy log 2 from the exact representation and ONE-98. This is an explicit route past positive covers, with cancellation as a measured cost.

## ONE-107 · A local test valid for every asymmetric split

Use dμ₀(t)=dt/t². For a floor measure ν define J(y)=∫_{u≤y}dν(u)/u. In a single split at λ the positive mass 1/λ is redistributed to λ/a and λ/(1−a), at larger denominators, so J(y)≥0. For r the inverse from ONE-101 gives J(y)=∫₁ʸ v(u)du/u, negative throughout [33,39].

For 1<A<B write L=log(B/A), Φ(u)=∫_A^B 1_{u≤y}dy/y. The cut integral ∫_A^B J(y)dy/y equals ∫Φ(u)dν(u)/u. Integration by parts and the inversion F(u)=Σ_d μ(d)f(u/d) show it equals

    ∫ h(t) f(t) dμ₀(t),
    h(t)=∫_A^B m(y/t)dy/y + Σ_{A<dt≤B} μ(d)/d.

For a single split or r the support starts at a positive threshold, so these rearrangements use finitely many d. Since |m(x)|≤1 and the last sum has absolute value at most 1+L, h is bounded. For the first bound use xm(x)=1+Σ_{d≤x}μ(d){x/d} for x≥1. At x≥2 the negative term d=2 removes one potential positive unit, and the lower bound is immediate. For B/A<3/2 the last sum is at most 1 in absolute value. Indeed if the first index is 1 it is alone, otherwise the harmonic sum is at most 1/2+L. Therefore

    D(t)=1−h(t)/(1+L)

is nonnegative and bounded, equals 1 above B, and satisfies ∫Db dμ₀≤∫b dμ₀ for every split of ONE-98.

## ONE-108 · Explicit stronger gap

For A=33,B=39 the integrated J is between −.00067976269593 and −.00067976269592. Hence ∫Dr dμ₀ exceeds log 2 by more than .00058246032027. This replaces the critical-zero gap in ONE-99 with an elementary one. In particular any signed split representation of r of finite absolute entropy must spend at least this much on negative coefficients, by applying the bound to its positive part. For ONE-100 the same improved constant applies since D differs from 1 only at t≤39, so price the full binomial by log binom(m,l), then the extra signed adjustment on primes p≥x/39. The adjustment is nonpositive to leading order by the uniform PNT argument there for macroscopic sides, and o(log binom(m,l)) for small growing sides by the same interval bound. For H the unadjusted log divided by N tends to log 2 by PNT and ONE-95 Riemann comparison, and the adjustment converges by compact support in p/x∈[1/39,1]. This proof needs no information about the location of any zeta zero.

## ONE-109 · How to verify the cut

Run python3 -B cut.py with budget.py and samcalc_v3_4.py. For integer j, J(j+1)=J(j)+v(j)ℓ with ℓ=log((j+1)/j). The cut increment is ℓJ(j)+v(j)ℓ²/2. cut.txt retains every endpoint enclosure, the cut integral, its negative divided by 1+L and the negative central entropy through B. The second interval [22,26] gives gap >.00028633085498. Central negative entropy through 39 already exceeds .01875782. SAMcalc supplies the Möbius sieve and outward logs. No native control_outcome returned.

## ONE-110 · Native endpoint certificates

cut_native.py builds an independent arrangement J(n)=Σ_{d<n} (μ(d)/d) log min(n/d,2). Tasks ONE_CUT33 and ONE_CUT39 used GEN5_LOG_EVALUATE at 192 bits. Both returned COMPLETED, CERTIFIED_LOG_EVALUATION with strictly negative upper endpoints and no control_outcome. See cut33.json, cut39.json, cut33.return, cut39.return. A shell redirection collided with the launcher's automatically written copy of the first submission (cut33.redirect.txt). The native payload survives in cut33.full.json and matches the recovered task cut33.recovered.json exactly in that field. The second submission is cut39.submitted.json. This affected only local logging.

# ONE · Can a prime product fit into a square number of bits?

Keep some primes near k² with one integer counter. For k=4 the product is 3553, which fits into 16 bits. **Fitting into k² bits for every k is equivalent to ordinary RH.** The equivalence is unconditional. The remaining step is to establish that uniform bound from arithmetic. This simplifies the earlier two-sided calculation below.

Keywords — squarefree integer, Riemann hypothesis, prime powers, carry, Mellin transform, SAM arithmetic.

# A squarefree integer smaller than a power of two

## ONE-90 · A prime-only receiver

For a positive integer k let n=k². Start a counter at zero. Visit primes p in [n/2,2n] from largest to smallest. Add

    floor(2n · min(2p−n, 2n−p)/p).

Whenever the counter reaches or exceeds 2n, subtract 2n once and keep p. Let V(k) be the product of the kept primes, with empty product 1. The first five products are 1, 3, 11, 3553, 290377.

**Theorem.** Ordinary RH is equivalent to V(k)<2^(k²) for every positive integer k. Requiring the inequality only eventually also suffices.

Combine ONE-84 with the even-power subtraction in ../TWO/TRIANGLE.md. A single window suffices and carries can be directed to protect a strict inequality. In particular each prime appears at most once. No input concerning zeros enters the algorithm.

### Directed rounding

Write r_x(m)=max(0,min(2−x/m,2x/m−1)), so 0≤r≤1. Write S(x)=Σ_p r_x(p) log p. After any prefix of primes the exact mass less the number kept is in [0,2), since each floor loses less than 1/(2n), at most 2n terms occur, and the remaining fraction in the counter is less than one. Partial summation with decreasing weights yields

    0 ≤ S(n)−log V(k) ≤ 2 log(2n).

### ONE-91 · Why the omitted powers give enough room

Put L=log 2, U(t)=(1−cos(Lt)/cosh(L/2))/(t²+1/4), with inverse g from INTEGER.md ONE-62. Direct substitution gives r_x(m)=3√(x/m)g(log(x/m)). At a square m=d² this becomes 6k/d times the inverse of

    D(t)=(1−cos(Lt/2)/cosh(L/2))/(t²+1)

at log(k/d). Put A(n)=Σ_m Λ(m)r_n(m) and E(n)=Σ_d Λ(d)r_n(d²). For n≥2 the contour calculation of ONE-62, with quadratic instead of quartic decay, gives, writing t_ρ=(ρ−1/2)/i and a_j=2j+1/2,

    A(n)=nL−3k[Σ_ρ U(t_ρ)n^(ρ−1/2)+Σ_{j≥1}U(i a_j)n^(−a_j)]
    E(n)=6k[D(0)−Σ_ρ D((ρ−1)/i)k^(ρ−1)−Σ_{j≥1}D(i(2j+1))k^(−2j−1)].

Here 1/d shifts the second Mellin center to 1. Indeed integrate −ζ′/ζ(s) D((s−1)/i) k^(s−1) along Re s=2. In both calculations the far left vertical integral is O(log R/R) on Re s=−R for odd R→∞ since k≥√2. Horizontal contours as in ONE-62 suffice. Also U(i/2)=L/3 and D(0)=1−2√2/3.

On RH the nontrivial U sum has modulus ≤2·.047. The trivial terms are positive. In the D sum the numerator modulus is at most 2 by cosh(L/4)≤cosh(L/2), and |1−(ρ−1)²|=|ρ(2−ρ)|≥|ρ|². Thus its nontrivial sum has modulus ≤.094/√k. The trivial terms D(i(2j+1)) are at most 2^j since cosh((2j+1)L/2)/cosh(L/2)≤2^j. Their weighted sum is at most 2/[k(k²−2)]. Consequently, as E counts all even powers with exactly their Λ weights,

    S(n) ≤ A(n)−E(n)
         ≤ nL−k[6−4√2−.282−.564/√k−12/(k(k²−2))] < nL

for k≥100. Directed rounding yields the desired comparison. The smaller k are covered by ONE-93.

### ONE-92 · Converse without zero sampling

If the comparison holds eventually then S(k²)≤k²L+O(log k). Each r_x(p) has slopes bounded by 2/p, and on the interval k²≤x≤(k+1)² only p∈[k²/2,2(k+1)²] matter. Counting integers gives S(x)≤xL+O(√x log(2x)). The sum over omitted prime powers is O(√x log²(2x)) by summing their counts up to 2x over exponents 2 through log₂(2x). Hence A(x)≤xL+O(√x log²(2x)) for all x≥1.

For Re s>1 the Mellin integral of A(x) against x^(−s−1) on [1,∞) is exactly

    3 U((s−1/2)/i) (−ζ′/ζ)(s).

Indeed the support starts at p/2≥1 and each summand integrates by substitution. Since U(i/2)=L/3, subtracting xL removes the pole at one. A suitable nonnegative majorant difference xL+C√x log²(2x)−A(x) therefore has a Mellin transform regular on the entire real ray s>1/2, using the absence of real zeros there. Landau's theorem gives convergence in that half-plane, so there can be no right zero since U is zero-free in the open strip |Im t|<1/2. Reflection completes the equivalence.

### ONE-93 · Finite checks

Run python3 -B subset.py. SAMcalc 3.4 sieve_primes and balanced_product supply endpoints of a Python integer counter. subset.txt lists base B, k, then count, exact upper comparison and product (bit length for k>5), first at zero initial carry then at half carry. All 1000 pairs B=2,...,6 and 1≤k≤200 passed both. Only the first comparison for B=2 and k<100 enters ONE-90. For general B the rule there uses r=max(0,min(B−x/p,Bx/p−1)/(B−1)), modulus Bn and cutoff [n/B,Bn]. No native control_outcome was returned.

# ONE · A square in base two

Count the binary digits in a product built from primes. At k=2 the product is 6. At k=3 it is 546. **The product fits in at most k²+k bits at every integer k≥2 if and only if ordinary RH holds.** The same calculation works in any integer base B from 2 through k. Even using k itself as the base at every step retains the equivalence. The open step is to derive one side of the comparison uniformly from the prime arithmetic.

Keywords — Riemann hypothesis, prime powers, integer comparison, prefix carry, explicit formula, moving base, signed work, spectral resolution.



## ONE-84 · Rational rule

Take integers B≥2 and k≥1. Put n=k², G=16B²n. In order j=−2,...,2 set

    c=(B³, −B(B+1)(B²+1), (B+1)(B³+1)+2B², −(B+1)(B²+1), B)
    v(y)=min(1,y) [3−min(y,1/y)]
    r(m)=Σ c_j v(B^j n/m) / [3(B−1)³(B+1)].

Visit primes p through B²n in increasing order with initial carry G/2. For each p add floor(G r(m)) for every m=p^h, h≥1 in [n/B²,B²n]. Emit the quotient e_p upon division by G and keep the remainder as carry. Write W(B,k)=∏ p^e_p. For example W(2,2)=6 and W(2,3)=546.

To see positivity, take INTEGER.md ONE-62 with L=log B. Name the resulting transform H_B and its inverse g_B. Put M=2(B³+1)/(B−1)³. Then H_B(i/2)=L/M by the removable limit. In that expansion with J unchanged and A=sech(L/2), D=sech(3L/2),

    w₀=1+AD/2, w_{±1}=−(A+D)/2, w_{±2}=AD/4.

Since A=2√B/(B+1), D=2B^(3/2)/(B³+1), we get M w_j B^(−j/2)/6=c_j/[3(B−1)³(B+1)]. Thus r(m)=M√(n/m) g_B(log(n/m))≥0. The carry discrepancy argument there gives

    |log W − Σ Λ(m) r(m)| ≤ (9/8) log(B²n).

## ONE-85 · Universal comparison

For each fixed integer B≥2, RH is equivalent to either inequality separately for all integers k≥B, or even for all sufficiently large k, in the pair of bounds

    B^(k²−k) < W(B,k) < B^(k²+k).

On RH both hold simultaneously for all B,k in that triangle. Indeed for k≥B the same contour shift as ONE-62 (replace 16 by B²) gives

    (nL−Σ Λ(m) r(m))/(Mk) = F_B(2 log k)+T_B(k)
    F_B(u)=Σ_ρ H_B((ρ−1/2)/i) exp((ρ−1/2)u)
    T_B(k)=Σ_{j≥1} H_B(i(2j+1/2)) k^(−4j−1),

counting multiplicity. Under RH, |F_B|≤4·.047/196 using the reciprocal sum and first height in INTEGER.md, as |H_B(t)|≤4/[(t²+1/4)(t²+9/4)] on the real axis. At the j-th trivial term the two cosh ratios are (B^(2j+1)+B^(−2j))/(B+1) and (B^(2j+2)+B^(1−2j))/(B³+1), at most B^(2j), B^(2j−1) respectively and greater than one. Hence

    0<T_B(k)≤ B^(−2) Σ_{d≥1} 1/[d(d+1)(d+2)(d+3)] = 1/(18 B²),

using d=2j−1 and telescoping. Consequently

    |log_B W−n|/k ≤ (M/L)(4·.047/196+1/(18B²)) + (9/4)(1+log_B k)/k.

M/L≤18/log 2<26. For k≥20 the final term is maximal at B=2,k=20 by differentiation, and log₂20<4.33. The whole bound is then <.987. For 2≤B≤k≤19 direct integer comparison covers 171 pairs (ONE-87).

Conversely a one-sided eventual inequality bounds one sign of F_B(2 log k) above by a constant. Since F_B′(u)=O_B(exp(u/2)) for u≥0 by absolute convergence, the bound extends to all real u≥0 with a larger constant. For z=ρ−1/2 the Laplace transform is Σ H_B(z/i)/(s−z), normally convergent away from its poles, initially by integration for Re s>1/2. Every right zero gives a pole since H_B is zero-free inside |Im t|<1/2. No positive real pole exists. Subtract the bounded-above sign from its constant majorant. Landau's theorem for nonnegative Laplace inputs forces convergence throughout Re s>0 (a positive abscissa would be a real singularity). This excludes every right zero. Reflection gives RH.

## ONE-86 · A single moving base

Either strict inequality with B=k for every k≥2, even just eventually, is equivalent to RH. Only the converse needs work. Write y=log k, z=ρ−1/2 and

    J*(z)=1/[(1/4−z²)(9/4−z²)],    Q(u)=Σ_ρ J*(z) exp(zu).

As y→∞ the expansion of ONE-84 gives

    F_{exp y}(2y)=Q(2y)−exp(−y/2)Q(3y)+O(1).

Indeed |Q(u)|+|Q′(u)|≪exp(u/2) for u≥0. The coefficient errors at shifts 0,1 are O(exp(−2y)), O(exp(−3y/2)) respectively. At −1 the coefficient is O(exp(−y/2)), and at ±2 it is O(exp(−2y)). The inequality thus bounds one sign of the displayed difference by O(1+y) at y=log k, by ONE-85 and M≥2. Its derivative is O(exp y), so this extends between samples. As before its transform can have no pole in Re s>0 by subtracting that sign from a linear majorant. Yet its meromorphic continuation is

    Σ_ρ J*(z)[1/(s−2z) − 1/(s−3z+1/2)].

If RH fails choose a right zero of least positive ordinate. Its first pole 2z can only cancel against a right zero of ordinate two thirds as large, impossible. This argument also covers sup Re ρ=1.

## ONE-87–89 · Exact checks and a correction

wheel.py uses SAMcalc sieve_primes and balanced_product with a Python rational weight and carry extension. wheel.txt lists B,k, lower and upper violation indicators, emitted support size and product bit length. Both indicators vanish in all 171 rows. **ONE-88.** wheel_fast.py clears denominators with the extra factor B⁴nm². On each interval between cuts nB^j the numerator becomes a cubic in m by the two branches of v, so just five coefficient lists suffice. Every emitted (prime, exponent) agrees on those rows. wheel_fast.txt gives B,k, product for k<5 or bit length otherwise, support size, floating comparison then both exact comparisons. All 54 cases B=54, 1≤k≤54 pass, including 53 outside the triangle. B54.json retains the k=54 list with 1282 entries and a 16775-bit product. Thus this fixed base also admits all k≥1 on RH. **ONE-89.** The earlier wheel_initial.py and wheel_initial.txt retain the erroneous shift coefficients and overcounts (50 bits for B=k=2). The M w_j identity above corrects them. No native control_outcome was returned for these local checks.

# ONE · Six bits per step and a single trit

An earlier, higher resolution result asks how many bits a prime product can occupy. The center is 27648 k² bits. **A margin of six times k works exactly if ordinary RH holds. Five cannot work even on RH.** One side of the comparison, the upper bound, suffices by itself for every positive integer k. The missing step is to establish that bound directly from the arithmetic.

Keywords — Riemann hypothesis, prime powers, bit length, SAM trit work, Chebyshev moments, eigenvalues, negative energy, zero resolution, binary channel, harmonic analysis, Hardy space.

At k=8 the product of 153 prime powers occupies 1769445 bits. It lies 27 below center within the sharpened radius 48. The exact product, a certified native logarithm comparison and the startup interval tests are independent views of this example (ONE-64–65,75). The test uses no zero locations.

## The product recipe

Set n=k², M=66560, G=256n. For each prime power m between n/16 and 16n use the rational weight

    r_m = Σ_{j=−2}² (w_j/6) min(2^(−j), 2^j n/m)
                         [3−min(m/(4^j n),4^j n/m)],
    325(w_{−2},...,w₂)=(16,−170,357,−170,16).

Visit primes in increasing order, starting carry at G/2. For each prime add floor(MG r_m) over its powers in the shell, take the quotient by G as that prime's exponent, and retain the remainder. Multiply to form P_k. The steps are exact integer arithmetic. [INTEGER.md](INTEGER.md) gives the full derivation.

* ONE-62–66. A compact dyadic Fourier window produces these rational weights. The first bound with margin 65k gives way to the sharper result below. Off RH both signed bit displacements have maximum N^{2Θ+o(1)} over the final range N/√(2 log N) through N, where Θ is the supremum of the real parts of ordinary nontrivial zeros.
* ONE-74–75. On RH the limiting maximum normalized deficit is **5.44367034077939232976590459639…**, obtained with primes no larger than 16, Euler's constant and logarithms. Real spectral weights are positive and recur simultaneously to any fixed precision. Off RH that limiting upper value is infinite. The upper inequality bit_length(P_k)≤27648 k²+6k for every k≥1 and the lower inequality with −6k for every k≥8 are each equivalent to RH. Startup lower exceptions are exactly 1 through 7 on RH.

## What led to the window

The underlying problem was to measure negative energy in arithmetic without feeding zero ordinates into the receiver. At a center A>1 put q=A−1/2, s=1/2+q√(1−z) and use the Taylor coefficients of q² ξ′(s)/((2s−1)ξ(s)). They come from a pole, a gamma term and a signed prime-power sum. A matrix of neighboring coefficients measures a polynomial's quadratic energy Q_q. The infinite negative index counts distinct upper zeros to the right of the critical line (ONE-51). Both gamma and prime components separately have infinitely many directions of each sign (ONE-52). Their cancellation is essential.

* [POSITIVITY.md](POSITIVITY.md) and [INJECTION.md](INJECTION.md), ONE-51–53,70–73. The actual arithmetic matrix is certified positive definite through dimension 48. An added reflected pair at height 50 displaced by 10^−12 first turns a pivot negative at 48. Even displacement 1/4 at height 80 escapes that finite test. The 31 common moments of the prime and Euler–Maclaurin calculations agree by interval intersection.
* [ARCSINE.md](ARCSINE.md), ONE-54–57. To detect displacement at least δ with log(1/δ)=o(T) through height T, every fixed degree ratio above π/2 times the number of upper zeros through T suffices eventually. A mixture of arcsine measures flattens the potential on the entire high tail. The matching lower bound is for the specified continuum filter design.
* [MOVING_LEDGER.md](MOVING_LEDGER.md), ONE-58–61,67–69. For d/q=f→∞ and q→∞, the log of one plus the magnitude of the most negative eigenvalue of the scaled matrix, divided by f, tends to 4(Θ−1/2). Each successive signed eigenvalue has its own ordered growth law. A second center gives finite signed counts and multiplicity recovery at varying damping.
* [WORK.md](WORK.md), ONE-76–80. The normalized work of a trit word is the value of its lag polynomial at x=2/3. The scan (1,1,−1,0) gives −53 after scaling. The energy of one initial trit followed by zeros at varying lags suffices. At any fixed center, nonnegativity at every lag is equivalent to RH. Moving centers recover the entire edge exponent using either sign separately. The limiting polynomial filter motivated the compact window of ONE-62.
* [CAYLEY.md](CAYLEY.md), ONE-81–83. The graph criterion of THREE admits an exact excess formula. Distinct right zeros and multiplicity-weighted poles of the returned phase have equal counts. At vanishing gain the cost jump measures off-line positions while the right derivative measures critical multiplicity. The same critical mass appears in the tail of the imaginary logarithmic derivative under a Poisson clock.

## One bit per integer carries the zero spectrum

A sender can reduce each base-54 arithmetic reading to a single plus or minus sign. The receiver multiplies that sign by its position, takes repeated averages and reads several neighboring depths at one endpoint. The resulting matrix separates growing oscillations, including ones hidden beneath stronger signals. As the endpoint increases, the method recovers each nontrivial zeta zero and its multiplicity by choosing a sufficiently small fixed averaging rate. It also gives an RH criterion unchanged by order √n arbitrary bit flips (ONE-16–23). The arithmetic estimate deciding that criterion remains open.

Keywords — Riemann hypothesis, zeta zeros, multiplicities, binary channel, Cesàro averages, Hankel inertia, Prony method, base 54, legal persistence, scheduling.

For example d₁=d₂=d₃=0 gives signs +,−,+ and carries −1,1,−2. The sender chooses the sign of the preceding carry plus the new reading, taking + at zero, and subtracts the signed index. The carry always lies between minus and plus the index. The first decoded average therefore differs by at most one before flooring.

## The spectral result

For b(i) the base-54 digit count of lcm(1,...,i) minus one, b(0)=0, send d_i=b(i)−2b(floor(i/2)) by that rule. At depth floor(δ log n) put successive floored averages of the decoded input into consecutive anti-diagonals. Use q=bit_length(bit_length(n)) rows and columns. With at most O(n^γ) damaged signs, 0≤γ<1, eventually each of the two counts outside ±ceil(n^γ) bit_length(n)^3 equals the number of distinct upper zeros satisfying

    Re ρ − δ log |1+ρ| > γ.

ONE-16–18 derive the transfer first for square samples, then give the matrix count and individual inversion. ONE-22–23 give the dense channel above. The full derivation and experiments are in [SPECTRUM.md](SPECTRUM.md). Setting γ=1/2 gives eventual zero counts at every fixed δ=1/k iff RH. **ONE-28.** The open direction is to bound those arithmetic matrices independently. All nontrivial zeros are accessible with γ=0 by varying k. No simultaneous finite cutoff for the entire spectrum is asserted.

The decisive change from tracking the strongest oscillation to measuring all growing modes came from arranging adjacent depths in a symmetric matrix. Conjugate pairs contribute opposite signs of inertia, independently of phase. A 3.4 interval matrix test and native exact rank four demonstrate the two-pair model (ONE-19–21). The actual 8192-site check verifies the source mapping (ONE-24). A noisy recurrence test and failed binary64 inversion led to a 200-trit SAMcalc composition that returned both stipulated multiplicities at all six synthetic scales (ONE-25–27). These examples concern algorithm behavior. The following experiments use longer arithmetic input.

## One universal record for all fixed windows

ONE-35–38 in [CONTOUR.md](CONTOUR.md) give a common record for contour queries. One sequence of short records can answer every fixed circular zero-count query inside the open strip. Take K tending to infinity arbitrarily slowly with K=o(log n), m=ceil(4 log n/log K). Save only the 2K successive depths starting at m. Write H and H′ for consecutive K by K Hankel matrices of these samples, b for their first K entries. At z=1/(1+s) compute

    D=zH−H′,   R=bᵀ(I+D*D)^−1 D*b.

Here * means conjugate transpose. The bounded least-squares fit approximates the rational pole sum to absolute error n^o(1) on compact sets away from its nodes and zero. A single interpolation polynomial controls both the fit and its error, even when two poles elsewhere are arbitrarily close. Put c(s)=−(1−2^(1−s))/(s log54). Integrating R z′(s)/(c(s)n^s z^m) around the query and dividing by 2πi gives a number whose nearest integer eventually equals the enclosed multiplicity. The estimate is uniform on each fixed zero-free boundary. Only the comparison sum needs the residue theorem. On circles ceil(log² n) samples suffice.

For example the same ten synthetic samples read multiplicities 3,0,2 in three neighboring circles at each of three scales (ONE-39). These are stipulated modes. The theorem treats actual arithmetic asymptotically. The missing independent RH step is to force empty counts in the right half of the strip.

## Actual arithmetic through 8,388,608 sites

One megabyte of second-order signs gave 29 frequency candidates between 5 and 100, with median absolute ζ residual .000738 and maximum .005858 (ONE-40–45, [FINITE.md](FINITE.md)). The first was 14.134624. The finite scan uses simple critical-line templates, with ζ evaluated only after fitting and no supplied ordinates. It is a separate experiment from the contour theorem. Paired integer remainders change the first-order encoding error to a second difference plus a bounded first-difference term. This moved the raw peak count from 42 to 28. Phase-sensitive subtraction split the merged pair. Third-order feedback and shorter windows overcounted. Complex refinement released the real coordinate after initialization. The free-coordinate comparison on sign2.bin is recorded in ../FOUR/outbox.jsonl records 29–31.

## Protecting the readout

ONE-29–34 in [PACKETS.md](PACKETS.md) give online stack activation and a separate causal transport for every sufficiently late prefix under a fixed fraction below 1/4 of arbitrary flips. It sends one bit per time step by repeating coded summaries with latency. Nine flips in a 45-bit example defeat unweighted voting three to two. The distance-weighted vote wins eight to six. A saved SAMcalc strategy on the related repeated-sensor game recovers a target coefficient with one lie at cost five. A constant-column alphabet mismatch in the first test and its correction are retained.

<a id="one-repair"></a>

## What does it cost to shorten arithmetic memory?

The initial investigation used the lowbit persistence receiver. The repair problem led to a second result. A scheduler that sees only costs and deadlines preserves the arithmetic forcing rules automatically for every nondecreasing concave budget starting at zero (ONE-9–10). Even clipped endpoints admit exact online repair counts in O(log² n) counters (ONE-11).

A seven-site history of seven hits records 28 all-hit intervals. To bring its longest run below three while keeping the rules of the arithmetic receiver, exactly three edits suffice. The unique nearest record is 1010101. Among the 16 eligible records the native engine also found that this choice keeps the most intervals, four (ONE-2).

Keywords — base 54, persistence, dyadic trees, Hamming projection, running credit, Riemann hypothesis.

## ONE-1 · Projection by height

Use the signed receiver of ../../reading/11_paper.tex L249 and Theorem 3. A site of lowbit h (largest dividing power of two) that hits forces every site at distance less than h to hit by the unit step estimate and divisibility argument at L407–410. At n=2^k−1 these intervals are precisely subtrees in the inorder perfect binary tree. Call a word legal when every hit forces its descendants. Conversely take the maximum of zero and the tents h−|j−i| centered at hits i. This unit-step nonnegative height starts at zero, attains each required threshold, and is zero at every omitted site. This converse concerns abstract walks.

At dyadic H the exact distance to legal words with longest run below 2H−1 equals the number of hits at multiples of H. Each such hit forces too long a run. Removing them all preserves legality and leaves zeros every H sites. If H>n the result is immediate. The projection is unique and contains every other feasible subset. For threshold comparisons see ../TWO/outbox.jsonl records 1 and 12–14 and ../FOUR/outbox.jsonl records 1–2. Earlier robust readings appear in ../../reading/24_MANUSCRIPT_INDEX.md near L4445.

## ONE-2 · Evidence

Local extension tree.py uses SAMcalc PersistenceBlock.read to enumerate legal candidates and check the nearest distance for every word at depths 1 through 4 (2,5,26,677 words) and every internal threshold including leaves. Native GEN3_COMMON_MINIMA ONE_PRUNE7 independently compares supplied cost arrays generated by native_tree.py for the seven-site example. It returned COMPLETED, minima 3 and 24 lost intervals, joint excess 0, common state 1010101 (prune.return). No control_outcome returned.

## ONE-3 · Energy weights

On a complete tree each all-one interval has a unique site of maximum lowbit. The interval is filled exactly when that site hits, since the interval lies in its subtree. Consequently total persistence is the sum of h² over hits (h choices on each side including center). With fixed cap c count only intervals of length at most c. The coefficient becomes F(2h−1)−2F(h−1), where F(t)=sum_{j=1}^t min(c,j), by removing intervals internal to the two children. For the general interval identity see ../THREE/outbox.jsonl, records 1–2. tree.py checks every cap 1 through n on the same trees. Illegal 010 gives predicted uncapped 4 versus actual 1 (ONE-4). Both actual base-54 orientations through 127 sites yield all zeros with differences ranging from −95 to 78 (ONE-5). These data test the interface, with nonzero examples supplied by the abstract trees.

## Reproduction

Run python3 -B tree.py for tree.txt. The staged ../../reading/03_samcalc_v3_4.py was copied byte-identically to samcalc_v3_4.py, imported as samcalc_v3_4, version 3.4.0, SHA-256 e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52. The supplied 00b menu has no dyadic legal-word projection operation. Python supplies enumeration and comparisons. The live native task used python3 -B native_tree.py > prune.json then ./native submit prune.json and ./native show ONE_PRUNE7. Use a fresh key on replay.

## ONE-6 · The repair exponent of a running ledger

Let I=2Θ−1 for the ordinary zeta zero edge Θ. Take either actual orientation. Fix c>0 and 0≤a<1. Charge one for changing a bit. Require the repaired record to satisfy W_j≤c j^(1+a) at every prefix through n. Let D_n be the minimum cost. The following uses the unconditional moment and maximum laws of ../../reading/11_paper.tex Theorem 4 L295–318, namely S₂=n^(1+I+o(1)) and L=n^(I+o(1)). No tensor estimate enters the transfer.

* If a<I then D_n=n^(1−a+o(1)).
* If a>I then D_n is eventually constant. For the terminal test alone it is eventually zero.
* At equality the upper bound O(n^(1−a)) remains. For a=I=0 and c=1/128 Theorem 3 gives zero everywhere.

These conclusions hold for either legal or unrestricted replacements and for terminal or running tests with the indicated distinction. For the upper bound delete hits at i whose lowbit exceeds c i^a / 2. To ensure legality when a descendant earlier in the word has a smaller local cutoff, observe that for a descendant j of i with threshold d<h, j≥i−h+d≥id/h. Hence d/j^a≤h/i^a. Every trailing run at j avoids multiples of the smallest dyadic power strictly above c j^a / 2, so its length is at most c j^a. Sum over prefixes. In each block [M,2M) deletions number O_c(1+M^(1−a)) by divisibility, giving the upper bound. If a>I the original word already passes beyond a fixed index by W≤nL. Clear the initial segment and all hits forcing its sites if necessary. Only finitely many hits can force a given site since h≤L_i=i^(I+o(1)) at a hit and I<a<1. The remaining word is legal. Running distances are nondecreasing by restriction, so bounded implies eventually constant.

For the lower bound choose a<b<I. Runs shorter than n^b contribute at most n^(1+b) to S₂. The rest cover n^(1−o(1)) sites since each length is at most L. Partition those runs into disjoint pieces of length floor(n^b)/2 rounded down, losing at most half their length. There are n^(1−b+o(1)) pieces. Each untouched piece costs at least a constant times n^(2b) in disjoint internal substrings, so only O_c(n^(1+a−2b)) can remain intact. Thus at least n^(1−b+o(1)) edits are needed. Let b decrease to a. This also handles arbitrary output words.

In particular at c=1/128 and a=0 the running distance is either identically zero on RH or n^(1+o(1)) off RH. An independent O(n^(1−δ)) repair construction for any δ>0 on an unbounded sequence would suffice. That construction is open. The exponent one permits a vanishing fraction of edits.

## ONE-7 · Exact repair under arbitrary prefix budgets

Given any binary input and nonnegative budgets B_j, find a legal output minimizing Hamming changes, breaking ties by smallest final persistence. At a zero boundary t (including virtual 0) either append zero, or choose dyadic h with 2h dividing t and t+h≤n. Append 2h−1 ones followed by zero, clipping at n. These tiles are exactly sufficient. A maximal run has center of maximum lowbit h and fills its forced subtree. It cannot extend beyond since the adjacent outside sites have larger lowbit. Conversely a tile is descendant closed, as are unions.

Retain for each boundary and edit count only the least accumulated persistence w. For a tile with m ones and length l, admit it iff w≤min over 1≤j≤l of B_(t+j)−T(min(j,m)), T(r)=r(r+1)/2. Add T(m) and the tile mismatch count. Future increments start from a zero and are independent of past runs, so discarding larger w is exact. There are O(n) tile edges by summing n/(2h)+1 over dyadic h, hence O(n²) arithmetic work with predecessor pointers. The short demonstration stores entire paths for clarity, adding copying overhead.

Run python3 -B repair.py. Against exhaustive SAMcalc evaluation for all binary inputs at lengths 1–8 and three schedules (half-linear, quadratic quarter, and a final tightening), all 1530 comparisons agree (repair.txt). For fifteen ones and B_j=j, six changes suffice with final total 12. This finite treatment handles clipped prefixes and illegal inputs.

## ONE-9 · Exact running repair by scheduling

**A job scheduler can repair arithmetic memory without being told which bits force which others.** The speedup over ONE-7 comes from using right endpoints as deadlines. Consider any legal input in which each hit i of lowbit h has i+h−1≤n. This includes every prefix of length 2^k−1 of the actual receiver. Require W_j≤cj for all j with 0≤c≤3/2. Create one job per hit with cost h² and deadline t=i+h−1. Process by increasing deadline, ties smaller cost first. Insert each job and, if total cost exceeds ct, discard one largest cost. The surviving hits form a legal repair with fewest possible changes and least final persistence among such repairs. Sorting and a binary heap take O(n log n) time and O(n) space in the arithmetic model.

First, intersection of legal words is legal, and removing ones cannot increase W_j. An optimal repair therefore only deletes hits. For any legal subset, the sum of costs due by j is at most W_j because it counts only intervals already completed (ONE-3). At the end of every run the sum equals W_j. Between these endpoints W_j is constant on gaps and convex on filled runs, so checking deadlines suffices for every prefix by linear interpolation from the preceding zero and the run end.

Next relax legality. The following proof of the scheduling rule also supplies a certificate for all smaller cardinalities. After each step the heap is feasible, has maximum size, and its r smallest jobs have minimum total among feasible r-subsets for every r through its size. Induct from the empty heap. Before any discard, the cheapest r entries after insertion cost the lesser of the old cheapest r and the old cheapest r−1 plus the new cost (unavailable options infinite). Every feasible competitor pays at least this by separating cases on inclusion of the new job. If overloaded, the full enlarged size is therefore impossible, and dropping a largest item restores feasibility because it costs at least the inserted item. The smaller optimum sums are unchanged. Earlier deadline constraints hold by deletion. This establishes the induction.

Finally suppose a descendant of lowbit d is discarded before an ancestor of lowbit h is processed. At that discard time t all remaining jobs cost at most d² and their sum exceeds ct−d². From then on the subtotal of jobs costing at most d² stays strictly above ct−d². Indeed it can decrease only at another discard of cost at most d², when all jobs then left have that size bound and their sum exceeds the current budget minus d². At the ancestor deadline T we have T−t≤2(h−d) by nesting. Thus c(T−t)≤3(h−d)≤h²−d². Keeping that ancestor would exceed cT. If the descendant is discarded after ancestor insertion, the larger ancestor must already have been discarded. Hence every survivor retains all descendants. The relaxed schedule solves the legal problem exactly.

The experiment heap_repair.py compared 4260 cases (all legal words through depth four, slopes 1/128, 1/3, 1/2, 2/3, 1, 3/2) against ONE-7, checking legality, every prefix and both optima. For all ones at lengths 255, 1023, 16383 the 1/128 rule retained respectively 1, 7, 127 hits with those same totals (heap.txt). These are abstract inputs. No control_outcome returned.

**Arithmetic consequence.** For either actual orientation process the infinite jobs by deadline, with c=1/128. At each complete horizon no later insertion has been used. Cumulative discards through 2^k−1 equal ONE-6 running distance. Thus RH gives no discards, while off RH they number 2^(k+o(k)). The missing arithmetic bound in ONE-8 can now be stated entirely in terms of discard events. The scheduling theorem uses no zero estimates. Its RH application uses the historical Th3–4 inputs.

## ONE-10 · Removing the slope restriction

The same theorem holds for every nonnegative nondecreasing concave budget B with B(0)=0. In particular no linear slope restriction is needed. The run endpoint argument uses convexity of W−B on a run. For the legality argument, immediately before removing a job d² at deadline t every job in the heap costs at most d², so

    B(t) < load ≤ Σ_{u dyadic ≤ d} u² floor((t+1)/(2u))
                 ≤ (t+1)(d−1/2) ≤ td.

The last inequality uses t≥2d−1. Concavity gives B(T)−B(t)≤d(T−t)≤2d(h−d)≤h²−d² for the later ancestor. The small-job subtotal proof now applies verbatim with B. The finite high-slope search that motivated the extension tested slopes 1.6 through 10 in tenths on depths 1–4 for legality and found no violation (interactive diagnostic, no control_outcome returned). The theorem follows from the inequalities independently.

## ONE-11 · Exact online distance, including clipped runs

Stream any legal word, maintaining counts by dyadic cost instead of identities. A completed job of size h² arrives at n iff 2h divides n+1 and the input trailing run is at least 2h−1. This follows directly by inspecting the center n−h+1. Enumerate in ascending size. The schedule through t−1 contains only whole subtrees supported before t, and this eligible input is itself descendant closed. Store a copy of that schedule just before boundary t for each h with 2h dividing t, replacing the preceding copy at that level. Initially all are empty.

At n consider output ending zero (schedule through n−1) or ending with m>0 ones after zero t=n−m, allowing t=0. The only possibilities have m=n mod 2h with h≤m<2h and m no larger than the input tail. This is precisely the clipped forced subtree rule. For each candidate the independent prefix is the schedule through t−1. Reserve m(m+1)/2 from B(n), skipping negative remainders. Remove largest jobs until prefix cost fits what remains. Removing largest first preserves closure, and the smallest-r optimum property of ONE-9 guarantees maximum cardinality and minimum cost at that cardinality. The boundary zero and final filled run satisfy every intermediate budget by monotonicity and concavity. Select the candidate retaining most hits, breaking ties by lowest cost. Subtract retained hits from input hits. This computes exact Hamming distance, optimal W and one optimal suffix length, without storing the input. It does not emit the entire repaired word.

There are O(log n) snapshots of O(log n) counters and O(log² n) operations per site with O(log n)-bit integer counters, for linear fixed rational slope. The theorem permits general concave budgets with corresponding evaluation costs. stream.py implements the linear case. Run python3 -B stream.py. Initial seven slopes gave 13279 agreements. The extended eleven slopes, including 2, 5/2, 3 and 6, gave 20867 agreements with ONE-7 over every legal prefix through length 15 (stream.txt). At slope 1/128 on all ones the first retained hit arrives at 129, since site 128 itself would force a long left subtree. Thus a streaming receiver can quantify the minimum repair at every site including the boundary delay.

## ONE-12 · A recursion for the arithmetic obstruction

In the complete setting of ONE-10 let A_h(t) count hits with lowbit h and deadline ≤t. Define D_h(t) as the cumulative number of h jobs discarded through time t, and R_{<h}(t) as the sum over dyadic d<h of d²(A_d(t)−D_d(t)). Then

    D_h(t) = max_{0≤s≤t} [ A_h(s) − floor((B(s)−R_{<h}(s))/h²) ].

The zero time contributes zero. Smaller jobs evolve autonomously. Inserting a larger one never removes a smaller one. Inserting a smaller one while a larger one is present cannot overload the smaller subsystem because the new cost fits the space occupied by that larger job. Thus the heap restricted to sizes ≤h is the heap run on that subsystem. Feasibility forces the displayed lower bound. Whenever a size h job is discarded the bound is tight at that insertion because the load was too high and now fits by one such deletion. Grouping all insertions at the same deadline keeps equality at the last discard there (later insertions at the same deadline have size at least h, with no further smaller insertions). This gives a recursion purely in the arithmetic hit counts. Sum D_h to obtain the distance.

## ONE-13 · Dual formula with logarithmic error

For complete legal input and ONE-10 budgets let F be the minimum fractional number of discarded jobs, with retained fractions x_i in [0,1], subject to deadline constraints only. Write w_i=h_i², t_i=i+h_i−1. Then

    F = max_p { Σ_hits min(1,w_i p_{t_i}) − Σ_{t=1}^n (B(t)−B(t−1))p_t },
    F ≤ D ≤ F + number of distinct job sizes,

where D is exact legal edit distance, and p is nonincreasing, taking values in {0} ∪ {1/w_i}. Indeed introduce a nonnegative multiplier per cumulative constraint. Their suffix sums p_t are exactly nonnegative nonincreasing prices. Minimizing 1−x_i+w_i p_{t_i} x_i over each interval gives the first summand. Finite linear programming strong duality applies since zero retention is feasible and the feasible set compact. Clip prices above the largest breakpoint, then round every price between consecutive breakpoints using a common uniform quantile, preserving order and each expectation. All summands are affine between adjacent breakpoints, so some rounded schedule attains the maximum. With no jobs use zero. For the error bound move each cost class's retained mass as late as possible among its deadlines. Every cumulative load only decreases and at most one partial job remains per class. Drop these partials. The integer optimum on the relaxed job problem equals the legal optimum by ONE-10.

This converts the RH question into a family of weighted arithmetic inequalities. At n=2^k−1, B(t)=t/128, the optimal advantage F is zero on RH and 2^(k+o(k)) off RH by ONE-6 and the additive error. Thus a power saving on this maximum at unbounded k suffices. Whether the arithmetic supplies it is ONE-8. Prices are a mathematical dual variable, with no dependence on zero coordinates.

## ONE-14 · Logarithmic separation is necessary

Place k complete filled subtrees with h=2,4,...,2^k in that order, otherwise zeros. Write b_h=128 Σ_{2≤u≤h, dyadic}(3u²/2−u). End the h block at t_h, the least integer ≥b_h congruent to −1 mod 2h. These subtrees are aligned and disjoint since the spacings exceed their lengths. Stop at n=t_{2^k}, of order 4^k. At budget t/128 discard half the root of each block fractionally. The full descendants before that root cost h²−h. The budget even at the start of the block covers them plus all earlier retained loads since h²/2 exceeds 2h/128. The root fits at its deadline. Thus F≤k/2. Dropping the whole root in each block gives D≤k.

Conversely the load that must be removed by t_h is at least Σ_{2≤u≤h}u²/2−2h/128 (dyadic sums). Even removing every earlier block saves only Σ_{2≤u<h}(2u²−u). Subtracting the latter from the former gives h−2h/128>0. Hence at least one deletion is required inside each block, D=k and D−F≥k/2. This construction concerns legal abstract walks.

## ONE-15 · Dual experiments

Run python3 -B dual.py. It compares the integer recursion with the deadline heap, and a fractional largest-cost removal implementation with the exact price dynamic program (rational arithmetic). In the latter scan deadlines using descending price states and prefix maxima. Same-deadline price drops within the group can only reduce reward, so the first price may be held throughout. All 3550 cases through depth four at five slopes agreed and respected the error estimate. On the seven-block example n=4161791, D=7, F=57185/16384. See dual.txt. These checks use a local optimization instrument because SAMcalc 3.4 and the staged native menu lack this cumulative job-price optimizer.

## How far can the readout reach?

[Moving windows](MOVING.md) gives the growing census, ONE-46–50. The unmodulated stack first gives uniformly accurate rectangles at heights (log n)^a under the stated margin and clearance bounds. Multiplying the signed input by a rotating phase before averaging shifts the accessible frequency band. For any a,b>0 with a+b<1 and any fixed γ<1/2, the same n transmitted signs with n^{γ+o(1)} flips permit reconstruction with multiplicity up to a selected height between exp((log n)^a) and two more than that. Each occurrence can be matched within 15 exp(−(log n)^b) eventually. Repeated passes over the signs and many local grids are allowed. Majority voting selects safe cuts and reconciles local lists without a zero-spacing assumption. This analytic result uses the classical zero counting bound, functional equation and classical zero-free region near one. It is not a measured runtime claim. A different centered source gives count brackets with fixed boundary margin at a small positive power of n.
# From integer divisibility to a continuous covering problem

## ONE-111 · Definition and exact duality

Fix C≥1. At prime coordinate y>0, let w(y)=r(1/y) with r as in HYPER.md. A permitted split has top 0<s≤C and ratio 0<a≤1/2, profile and price

    b_{s,a}(y)=⌊s/y⌋−⌊as/y⌋−⌊(1−a)s/y⌋,     q(s,a)=sH(a),

where H is binary entropy with natural logarithms. By ONE-98 its integral in dy equals q. Let P_C be the least total price of a positive mixture dominating w almost everywhere. Equivalently buy probability densities b/q with a nonnegative finite measure on split parameters, minimizing the mass spent. Then

    P_C = sup ∫₀ᶜ D(y)w(y)dy,

over nonnegative continuous D supported away from 0 with ∫Db_{s,a}≤q(s,a) for all splits. The minimum is attained. In particular

    log 2+.00058246032027 < P_C ≤ log 2 ∫₁^∞ max(m(u),0) du/u,

where m is the signed density in ONE-106. The lower bound applies the explicit bounded dual ONE-108 after change of coordinate, directly to the primal. The upper retains just the positive central mass. Even without the PNT remainder one can cover (0,1] by central splits s=2^(−j), j≥0 at cost 2 log 2.

**Proof of duality.** Regard b/q as a probability measure on [0,C]. Its weak limit as s→0 or a→0 is the point mass at 0. For small s this follows from support. For a→0 and y≥η>0, as/y<1 and the nonzero intervals lie in ((1−a)s/j,s/j] for 1≤j≤C/η. Their total length divided by q tends uniformly to zero since a/H(a)→0. Elsewhere continuity follows from dominated convergence, ignoring the finitely or countably many jumps. Thus after adding these boundary values the parameter rectangle is compact and the measure-valued map continuous. Mixtures of price ≤p are a compact convex set of finite measures in the weak topology by compactness of bounded positive measures on a compact space. Domination of w dy is closed. Boundary mass at 0 never helps and may be removed, giving attainment.

For p<P_C this compact convex set and w dy plus the closed positive cone are strictly separable by a continuous function D (Hahn–Banach separation). It must be nonnegative, and ∫Dw exceeds p times the maximum of its integrals against the profile probabilities including the added boundary. That maximum is positive since central dyadic splits cover the interval up to 1, where ∫Dw receives its mass. Normalize it to one, then cut D off continuously near zero. Constraints are preserved and the objective can approach its original value. Weak duality gives equality.

## ONE-112 · No relaxation loss in the scaling limit

For positive integers N,n with x=N/n→∞ and n→∞, take a minimum side length L=L(x) tending to infinity with L log(2L)=o(x). Let B be the minimum log of a product of actual binomial coefficients divisible by H(N,n), with integer tops m≤Cx and both lower parts ≥L. Repetitions are allowed. Then

    B/N → P_C.

There is no relative growth restriction between n and x. In particular this gives the asymptotic price for the diagonal test. The limit requires no RH premise. Strict variation in C is left open.

**Lower bound.** Every compactly supported dual in ONE-111 prices actual prime occurrences by D(p/x)log p. Total price on H divided by N tends to ∫Dw, by the prime number theorem and the exponent approximation within 1/n from ONE-100. Every binomial costs at least its priced sum divided by 1+o(1) uniformly because the macroscopic argument in ONE-100 applies to continuous D by uniform approximation, and the small-side bound applies since D vanishes near zero. Taking the supremum yields liminf ≥P_C.

**An auxiliary exact cover.** All primes ≤M, for 4⌈L⌉≤M≤Cx, can be covered once at log cost O(M+L log(2L)) with tops ≤M. Take binom(m,⌊m/2⌋) starting at m=⌊M⌋ and reducing m to ⌈m/2⌉ until m<2⌈L⌉. Each step covers the primes in (⌈m/2⌉,m] and the sum of tops is O(M). Put h=⌈L⌉. For the remaining primes p≤2h choose k uniformly among h,...,2h. The coefficient binom(2k,k) contains p if k mod p≥p/2. For p≤h there are at least h/(2p) complete cycles, each with at least p/3 hits. For h<p≤2h, every k from h through p−1 hits, giving a fixed fraction when p≥5h/4. If h<p<5h/4, the range from ⌈3p/2⌉ to 2h gives at least h/8 hits for large h. Hence O(log(2h)) independent choices suffice by the union bound. This existence argument buys a product of ordinary integer coefficients, with no fractional shares.

**Upper bound.** Fix 0<η<1 and 0<ε<1/4. Use a minimizing mixture. Dilate each top s by u uniformly distributed on [1−ε,1]. The averaged coverage at y∈[η,1] is at least the average of w(y/u), hence ≥w(y)−O(ε) by the global Lipschitz bound 4 for w. This step passes from almost everywhere to every y because u has a density. The cost cannot increase.

The mixture can now be restricted to s,a≥δ for sufficiently small fixed δ at loss ≤ε uniformly on [η,1]. To see this, write g for the original omitted nonnegative coverage on (0,C], extended by zero. Its integral equals the omitted price, tending to zero by finiteness. The average of g(y/u) is at most ‖g‖₁/(ηε) by substitution. On the restricted compact rectangle use the finite measure of coefficients (price measure divided by q). The smoothed profile is jointly continuous in y,s,a on this region by dominated convergence in u, whose exceptional values are finitely many jumps. Approximate the coefficient measure by finitely many weighted points with uniform loss ≤ε and cost increase ≤ε, using uniform continuity.

For each of these finitely many points with weight c>0 take ⌈nc⌉ equally spaced midpoint dilations u in the same interval and use the actual binomial with top ⌊xus⌋ and lower part ⌊xusa⌋. Both sides exceed L for large x and the top bound holds. On [η,1] each profile has uniformly boundedly many jumps in u. Rounding each of the three integer parts affects its floor at y only within O(1/x) of one of these jump locations (count also endpoints and jumps just outside the interval), uniformly since s,a are bounded below. The equally spaced averages thus differ from their integrals by O(1/x+1/⌈nc⌉), with fixed-parameter constants. At y=p/x the floors give exactly the first prime-power valuation, with higher contributions nonnegative. Stirling and rounding give total log cost/N ≤P_C+ε+o(1).

The remaining demand for primes with y≥η is at most O(ε)n+o(n)+1 per prime since w is the limiting demand. Buy that many copies rounded up of the auxiliary cover at M=x. Below η use n copies at M=ηx. The extra normalized cost is O(ε+η)+o(1), with absolute constants in the leading terms. Let η and ε tend to zero after taking limsup. This establishes the limit.

## ONE-113 · Why the size assumption matters

When sides as small as 1 are allowed, binom(p,1)=p gives price exactly log H(N,n) and no better product is possible by divisibility. Its normalized limit is log 2. Thus removing a class of elementary payments changes the optimal leading constant. The limit for bounded side cutoffs greater than one is a separate question. The method above uses the interval sieve for the lower direction and a small-prime cover for the upper direction.

## ONE-114 · Fixed minimum sides have an exact price cap

The separate question in ONE-113 has a solution. For each fixed positive integer d, impose minimum side d and the same top bound Cx. As n,x→∞, the normalized optimum converges to P_{C,d} given by either prescription below.

* In the primal of ONE-111 one may additionally pay d times the integral of any nonnegative residual density.
* In the dual of ONE-111 require also D≤d.

For the separation argument add arbitrary positive measures at d per unit mass. These consume a compact price budget on [0,C], and singular payments can be removed from any dominating solution by taking the absolutely continuous part. This gives the cap by separation. The upper proof of ONE-112 works unchanged on the split part. Smooth the residual density z by the same dilation, obtaining z_ε(y)=average of z(y/u), continuous on [η,1] by substitution and of integral no larger than the original. Cover ⌈n z_ε(p/x)⌉ copies of each prime ηx≤p≤x by binom(p,d) per copy. Each contains p, meets the size restrictions eventually and costs ≤d log p. The prime number theorem and rounding give normalized extra cost at most d∫z+o(1). The previous auxiliary covers at M=x and ηx remain available with a growing threshold above d.

For the lower bound take any capped continuous dual supported on [η,C]. Fix a large integer J. In pricing the demand omit primes p≥ηx that occur together with a different such prime q in an interval of J consecutive positive integers ≤Cx, in the sense that some multiples ip,jq lie in the interval. Necessarily 1≤i,j≤C/η and 0<|ip−jq|≤J for large x. The number of omitted primes is o(x/log x). Indeed for fixed i,j and nonzero difference h, take any finite set of odd primes ℓ not dividing ijh. A prime p with ip−jq=h must avoid the nonzero residue h/i modulo each ℓ since q is large. By the prime number theorem in fixed arithmetic progressions and CRT the limsup relative proportion is bounded by ∏(1−1/(ℓ−1)). This can be made arbitrarily small by divergence of reciprocal primes. Take the finite union for fixed J. Thus the omission changes normalized demand by o(1).

If the smaller side l of a binomial is between d and J, at most one non-omitted priced prime occurs in the numerator interval, once, and none in the denominator. If it occurs then m≥ηx. Its charge ≤d log(Cx) is at most (1+o(1)) log binom(m,l), uniformly for fixed J. For l>J, the upper ratio is ≤1+o_J(1) in the iterated limsup as x→∞ then J→∞. Otherwise a subsequence with l→∞ contradicts the uniform argument of ONE-112 even before omitting primes. Summing, taking limits in that order and using duality gives the result.

## ONE-115 · Removing just the singleton changes the leading order

For every C≥1,

    P_{C,1}=log 2,      P_{C,d}≥log 2+.00058246032027 for all d≥2,
    P_{C,d} ↑ P_C as d→∞.

The first equality is ONE-113. In the second use the explicit dual of ONE-108 directly on the primal. Its value is at most 2 because |h|≤1+L for B/A<3/2. Thus even residual purchases obey its pricing inequality. Finally each continuous dual of ONE-111 has a finite maximum, giving the limit. Exact equality between different caps ≥2 is left open. This settles the bounded-side question raised in ONE-113.
# A finite price system for all real splits

## ONE-116 · Pullback to a superadditive sequence

Take C=1. For any Q≥2 choose real numbers X₀=X₁=0,...,X_Q with X_{i+j}≥X_i+X_j whenever i+j≤Q. Let x_j=X_j−X_{j−1}. Set

    D_k = 1 − Σ_{d=1}^Q μ(d) x_{⌊(k−1)/d⌋+1}/d,    1≤k≤Q.

Demand 0≤D_k≤c with c≥2 or with the upper constraint absent. Use price D_k on ((k−1)/Q,k/Q]. Then

    Σ D_k ∫_{(k−1)/Q}^{k/Q} w(y)dy

is a lower bound on P_{1,c} (P_1 if uncapped). These certificates constrain every real split including irrational ones. They require rational feasibility arithmetic for rational X and only elementary logarithms for the objective. Each grid defines a finite linear program. For finite cap the feasible polytope is compact by triangular inversion.

To see this, set E=D−1 and φ(s)=∫₀¹ E(y)⌊s/y⌋dy for s∈[0,1]. This integral is finite since E=0 on the first cell. It equals Σ_{j≤Q}F(s/j) for F(s)=∫₀ˢ E(y)dy. Conversely F(s)=Σ_{d≤Q}μ(d)φ(s/d) whenever φ vanishes on the first cell. Linear interpolation of φ(j/Q)=−X_j/Q gives exactly the displayed prices by differentiating F off grid boundaries. The subadditivity inequality φ(u+v)≤φ(u)+φ(v) holds on the entire triangle u,v≥0, u+v≤1, since both sides are affine on triangles cut out by grid lines in u,v,u+v and the vertices satisfy the inequality. This gives ∫Eb≤0 for every split. Conversely every feasible step price with D₁=1 induces such a grid sequence by the same formula. Piecewise constant feasible prices apply directly to the primal even though ONE-111 used continuous functions for separation.

## ONE-117 · No loss in the hierarchy

The supremum over all Q equals the continuum optimum. Along divisibility chains containing every denominator eventually, e.g. Q=j!, the optima increase to it.

Start with a continuous dual D from ONE-111 or ONE-114 vanishing below η>0. For 0<ε<1 replace it by (1−ε)D, gaining slack εq per split. We may set it to 1 below a sufficiently small rational δ>0, simultaneously for all splits. Here are details. For s≤η the new price is at most one on the support of the profile. For s≥η write t=as≤s/2 and M=max(1,‖D‖∞). When t<η the positive excess on y≥η is at most Mt Σ_{j≤1/η}1/j, by the intervals ((s−t)/j,s/j]. On δ≤y≤η the price is zero. For integers

    1/η < j ≤ η/(2 max(t,δ)),

each interval ((s−t)/j,s/j] lies in [max(t,δ),η], has length t/j and has b=1 almost everywhere. The intervals are disjoint there, since a length t in the numerator spans less than one multiple for y>t. Thus for t,δ≤τ with τ small enough the negative contribution dominates by harmonic divergence. For t≥τ the original slack is at least ετ log 2 because q≥t log 2. Changing the first δ of the domain costs at most δ. This justifies the replacement. It retains at least the scaled objective.

For the resulting price φ is subadditive and piecewise continuously differentiable. Its derivative is Σ E(s/j)/j, with possible jumps only at multiples of δ. On meshes divisible by the denominator of δ its linear interpolants are subadditive by the triangle argument. Their derivatives converge uniformly away from grid points in the sense of essential supremum, by uniform continuity on the finitely many one-sided closed pieces. Inverting to E uses finitely many terms d≤1/δ and thus also converges in essential supremum. Mix the interpolated prices with price 1 in a proportion tending to zero to restore both pointwise bounds (the upper cap, if present, is ≥2). Taking ε to zero and using duality gives the assertion. Feasibility persists on refinements. No monotonicity between unrelated meshes follows.

## ONE-118 · Certified prices from a numerical search

The installed menu and SAMcalc lack a general LP solver. split_lp.py proposes increments using a local NumPy tableau with slack variables and a pivot limit. It rounds cumulative sums on a 10^8 grid and enforces superadditivity recursively by taking the maximum with all earlier splits. It then divides every increment by one common factor large enough to enforce both price bounds. The exported fractions are read back. certify checks all grid inequalities and prices exactly, and uses SAMcalc sieve_mobius_omega, TernaryBall and native_log for 100-trit interval pricing. This last stage is independent of pivot correctness. The numbers are feasible gains over log 2, without a claim of finite optimality.

Run OPENBLAS_NUM_THREADS=1 python3 -B split_lp.py 24,2 48,2 64,2 96,2 for split_lp.txt and repeat with 128,2 144,2 192,2 for split_big.txt. Each output stores the increments in order. The middle number of the filename gives the grid size Q, as in price_192_2.json. Q=24,48 yielded the zero gain, Q=64 gave >.00077322729 and Q=96 gave >.00172978901. Q=128 gave >.00216387423 while Q=144 gave >.00147175097. No native control_outcome was returned. A finer unrelated grid need not improve this proposed certificate.

## ONE-119 · A failed tableau and a recovered price

The Q=192 tableau hit 30000 iterations with feasibility error over 10^8. The exported repair was feasible but its gain was negative (−.00515445), inferior to the trivial constant price. split_newton.py instead proposes cumulative values X directly inside the constraints. Its log-barrier Hessian uses the three indices i,j,i+j per inequality. A separate decimal grid of denominator 10^12 feeds the same rational superadditivity closure and exact verification. Run OPENBLAS_NUM_THREADS=1 python3 -B split_newton.py 96,2 192,2 256,2 for split_newton.txt. The Newton proposal gives >.00269819228 at 192 and >.00272007942 at 256. No native control_outcome was returned. The failed tableau is retained.


## ONE-132 · Larger finite certificates

Run OPENBLAS_NUM_THREADS=1 python3 -B split_newton.py 384,2 512,2 768,2 1024,2. newton_large.txt records verified gains >.00306358, .00328886, .00330272 and .00340199571211 respectively. In particular every fixed minimum side d≥2 and also the growing-side limit in ONE-112 at C=1 costs at least log 2+.00340199571211 per cell of the N budget. This uses the exact rational certificate at 1024, independently of numerical optimality. No native control_outcome was returned.
# Integral factorial ratios as signed encoders

## ONE-143 · A finite integer problem

An ordinary binomial cover has the positive excess in ONE-108. A quotient of products of factorials can evade that obstruction and still be integral at every scale. Here is a polynomial-size construction and a sharp cost law.

For positive integers P,D and signed integers c₁,...,c_P with Σ j c_j=0, write

    R_m=∏_{j=1}^P ((jm)!)^{c_j},      f(t)=D^(−1) Σ c_j ⌊jt/P⌋,
    h=Σ|c_j|/D,                       r(t)=max(0,min(1,t−1)).

Require R_m integral for every positive integer m. Equivalently, f≥0 everywhere. Indeed the valuation at p is DΣ_{a≥1} f(Pm/p^a). Conversely any negative value persists on a right interval within one period P. For arbitrarily large primes p choose an integer m with Pm/p there. All higher arguments are below 1, where f vanishes, contradicting integrality. This is the Landau factorial criterion in the required normalization. A finite test suffices since f is periodic with jumps only at multiples of P/j.

For integer T≥2 fix R=2T, P=R², D=R⁵, and require also

    f≥r on [1,T),     ∫₁ᵀ(f−r)dt/t² ≤ H_T/T,     H_T=Σ_{j≤T}1/j.

Let h_T be the minimum cost. Then h_T exists and

    lim log h_T / log T = Θ = sup Re ρ.

In particular RH is equivalent to h_T≤T^(1/2+ε) eventually for each ε>0. This minimum has only integer variables. Every interval test reduces to comparing rational numbers, except that the excess uses ∫₁ᵀr dt/t²=log 2−1/T, an irrational constant admitting elementary convergent bounds.

## ONE-144 · Construction and proof

Use v and C from ONE-101 at length R. For each u∈[1,R) put its signed mass v(u)du at frequency j/P with j=ceil(P/u) on positive pieces and floor(P/u) on negative pieces. Thus R≤j≤P and the new unbalanced profile dominates the original on every t. Aggregate at each frequency and round each coefficient upward to a multiple of 1/Q where Q=P². Balance by a single signed adjustment at j=R (frequency 1/R). The adjustment is a multiple of 1/(RQ)=1/D and is invisible for t<R. Denote this account by g, and the sum of absolute coefficients by H. All cells have rational endpoints since v is constant between consecutive integers. The displacement of the first frequency moment from its unrounded value is ≤V(R)/P+P/Q. Hence

    H ≤ C(R)+P/Q+R(V(R)/P+P/Q) = O(1+C(R)).

On [1,T) the excess in dt/t² is ≤H_T(V(R)/P+P/Q). Indeed moving a frequency by δ shifts the k-th jump at integrated cost ≤δ/k. At most T jumps matter per unit mass. Rounding adds at most H_T per added unit. Since |v|≤1 and (R+1)/R²≤1/T, the required bound follows.

To keep nonnegativity for the rest of the period, set

    b(t)=(1/R)Σ_{j=1}^R [⌊2jt/P⌋−2⌊jt/P⌋],
    f=g+8(1+ceil H)b.

This stays on the grid since 2R≤P. Each bracket is balanced, nonnegative, and vanishes for t<T. For R≤t<P put z=t/P. If 1/R≤z≤1/2, among j=1,...,R each of the ⌊Rz⌋ complete cycles of jz contains at least ⌊1/(2z)⌋ hits in its upper half. Thus there are ≥(Rz/2)/(4z)=R/8 hits. For z>1/2 use y=1−z, counting the fractional parts of jy in (0,1/2] instead. The same estimate works if Ry≥1. Otherwise at least ⌊R/2⌋ hits occur. Consequently b≥1/8 on [R,P). Balance gives |g|≤H. On [1,R) the account g already dominates r, so f is nonnegative everywhere by periodicity and costs O(1+C(R)). It also satisfies

    ∫₁^∞ |f−r|dt/t² ≤ (H_T+1+h)/T.

The admissible set is nonempty and the objective has discrete values, yielding a minimum. By ONE-102 the upper growth exponent is ≤Θ. For the lower side the Mellin transform of any balanced f vanishes at every nontrivial zero. Thus at ρ with β=Re ρ,

    |K(ρ)| ≤ T^(1−β)H_T/T + (1+h) T^(−β)/β.

Since K(ρ)≠0 the lower exponent is ≥β for each ρ. This gives the stated equality.

## ONE-145 · Direct arithmetic distance via a gcd

There is an intrinsic version with no cutoff in the target profile. For two positive integers U,V set

    d(U,V)=log(lcm(U,V)/gcd(U,V)).

For each integral factorial ratio as in ONE-143, with P,D arbitrary, put x=Pm. Then

    lim_{m→∞} d(R_m^x, H(x²,x)^D)/(Dx²) = ∫₁^∞ |f(t)−r(t)|dt/t².

The H on the left is the primorial product of ONE-94. Indeed d is the sum of absolute valuation differences times log p. After division by Dx the first valuation is Σ_{a≥1} f(x/p^a), the second is r(x/p)+O(1/x) for p≤x. Higher powers have total log-weighted cost O_h(√x log² x). Rounding contributes O(1) by Chebyshev. Divide by x and apply PNT on p/x∈[η,1], where the two profiles have only finitely many discontinuities. The omitted primes contribute O((1+h)η), so send η down to zero. This argument takes the limit separately for each fixed ratio.

## ONE-146 · Optimal arithmetic distance

Take the infimum E(H₀) of the last limiting distance over all integral balanced ratios with cost h≤H₀. Then unconditionally

    E(H₀)→0,    lim log E(H₀)/log H₀=−(1−Θ)/Θ.

For the lower bound, splitting the Mellin difference at T gives |K(ρ)|≤T^(1−β)E(H₀)+(1+H₀)T^(−β)/β. Use T=(2(1+H₀)/(β|K(ρ)|))^(1/β). For the upper bound ONE-144 supplies cost O(1+C(2T)) and distance O((log T+1+C(2T))/T). This tends to zero by PNT. For Θ<1 use T=⌊H₀^(1/(Θ+ε))⌋ and ONE-102 with a smaller epsilon, then let ε decrease. For Θ=1 convergence to zero supplies the needed upper exponent zero. Thus inverse-linear decay up to subpowers is equivalent to RH. The ordered limits and infimum are part of the statement. An independent arithmetic construction achieving that rate remains open.

## ONE-147 · Exact examples and failed completion

Run python3 -B factorial.py with budget.py and SAMcalc 3.4. The Möbius sieve generates v. The separate rational extension enumerates every jump across a period and checks the uncompleted and completed profiles. factorial.txt gives T,D,P,number of checked locations, lowest uncompleted numerator, a location of that minimum when negative, short excess interval, and price interval Σ j c_j log j/(PD) computed with 100-trit SAMcalc logarithms. This price equals ∫f dt/t² by taking s→1 in ζ(s)Σ c_j(j/P)^s/(Ds). At T=2 the uncompleted balance yields numerator −107 at t=4. At T=3,4,6,8,10,12 its minimum is zero. The completed version passes all seven tests. At T=12 the check used 100896 locations, with short excess below .00706047. factorial6.json retains both coefficient lists for T=6, P=144, D=248832. No native control_outcome was returned.
<a id="one-positive"></a>

# How many positive choices are needed to suppress arithmetic growth?

## ONE-148 · The inverse source and its balanced cost

Write r(t)=max(0,min(1,t−1)) and let C be continuous averaging (Cf)(t)=∫₀¹ f(tu)du. Take a convex mixture of nondecreasing functions, all between zero and one,

    r_P=Σ_{j=0}^q p_j C^(m+2j)r,    P(z)=Σ p_j z^j,   p_j≥0,   P(1)=1.

We ask for the cheapest balanced signed floor account matching r_P on [1,T), as in ONE-101. Here the choice of p itself is part of the question. A cost bound is a constraint on an entire simplex of possible strategies.

Define F(t)=Σ_{d≤t} μ(d)r(t/d), zero for t<1. Its derivative is the v of ONE-101 almost everywhere and |v|≤1 since the corresponding harmonic sum over (u/2,u] is ≤1. The forced cumulative account is

    U(t)=Σ_{j=0}^q p_j C^(m+2j)F(t),

since averaging commutes with dilation. Exactly as in ONE-101 the minimum balanced cost is

    B(P,T)=∫₁ᵀ |U′(t)|dt + |T∫₁ᵀ U′(t)dt/t|.

The unique optimizer uses the forced density then a balancing atom at T. The first term sees oscillation, the second pays for cancellation of linear growth. Another possible test is the simpler peak S(P,T)=sup_{1≤t≤T}|U(t)|. Both lead to the same visible polynomial.

## ONE-149 · Positive coefficients recover the divisor, including multiplicities

Fix δ>0 and h>0. Put m=⌊δ log T⌋. For nontrivial zeros ρ of ζ define

    g_ρ=Re ρ−δ log|1+ρ|,      z_ρ=(1+ρ)^(−2).
    D=Σ_{g_ρ>h} m_ρ,          A(z)=∏_{g_ρ>h} (z−z_ρ)^{m_ρ}.

Here distinct zeros are indexed and m_ρ is multiplicity. The list is finite. Assume no g_ρ=h when testing a hard bound T^h. With the bound T^{h+o(1)} equality at h is allowed. The same conclusions hold for B and S.

* For fixed P the upper exponent is at most h exactly when A divides P.
* The least q for which a probability mixture can meet the bound at all large T is D, even if the mixture may vary with T. For q<D there are no such points at any sufficiently large T.
* For q=D the fixed choice A(z)/A(1) works and is the unique limiting mixture. Every coefficient is strictly positive.

The two-step spacing is decisive. Nodes z_ρ are nonreal with negative real parts since |Im ρ|>14>1+Re ρ. Conjugate quadratic factors have strictly positive coefficients including their middle terms. Also s↦(1+s)^(−2) is injective with nonzero derivative on the right half-plane. Thus a real polynomial can cancel exactly the required poles with positive coefficients, and their positions are recovered by ρ=z_ρ^(−1/2)−1 with positive real part of the square root. Taking h=1/2 and positive δ decreasing to zero recovers all right zeros. Taking also h down to zero recovers all nontrivial zeros. Ordinary RH is equivalent to degree zero sufficing for h=1/2 at every δ>0 (use upper exponents).

## ONE-150 · Proof by a finite contour

Write L=log T. On Re s>1 the Mellin transform of U against t^(−s−1)dt is

    W(s)=K(s) P((1+s)^(−2))/[ζ(s)(1+s)^m],

where K(s)=(2^(1−s)−1)/(s(1−s)). This follows from integration of r, the absolutely convergent Möbius series, and averaging. Invert on Re s=2 for U(t) and tU′(t), multiplying the latter integrand by s. The balancing term without absolute value has inversion at t=T with multiplier s/(s−1) (integration from zero, U vanishes below 1). For m large all these integrals are absolutely convergent. At s=1 the zero of 1/ζ removes the multiplier pole.

For fixed h choose a vertical line Re s=b with 0<b<min(h,1/2) avoiding zeros. Choose a fixed height R so large all zeros of score ≥h lie inside and 2−δ log R<0, with horizontal cuts missing zeros. The original vertical tails are O(T² R^(−m)) uniformly for 1≤t≤T by absolute convergence and the s^(−2) kernel bound, including the derivative multiplier. The horizontal segments have the same bound with fixed constants by compactness. The new vertical segment gives O(T^b), since |1+s|≥1 there. This avoids any uniform estimate of 1/ζ near high zeros. Only finitely many residues remain. Terms of score <h contribute O(T^(h−ε)) uniformly for some fixed ε>0, even after factors polynomial in L. Indeed t^β≤T^β and each pole has fixed order. All bounds are uniform for probability coefficients at fixed q. A score exactly h contributes at most T^h times a fixed polynomial in L.

For the hard bound suppose no score equals h. At ρ in A, let Z_ρ(s)=ζ(s)/(s−ρ)^{m_ρ} and let u_{ρ,k} be the Taylor coefficients at ρ of

    K(s) P((1+s)^(−2)) T^s (1+s)^(−m)/Z_ρ(s).

For 0≤w≤L the retained part of U(T exp(−w)) is exactly

    V_a(w)=Σ_{ρ} Σ_{j=0}^{m_ρ−1} a_{ρ,j} w^j exp(−ρ w),
    a_{ρ,j}=(−1)^j u_{ρ,m_ρ−1−j}/j!.

Coordinates at conjugate poles are conjugate. These exponential polynomials are independent on any open interval (apply the other factors of the constant-coefficient differential operator). In particular peak on [0,1] controls every coefficient. The derivative is also injective since no ρ=0. The cost dominates the peak by U(1)=0. Thus any passing mixture has all a=O(T^h). Inverting the triangular Taylor multiplications shows that every jet of P((1+s)^(−2)) of order below m_ρ at ρ is

    O((1+L)^D T^(h−g_ρ)).

Indeed the constant multiplier has size comparable to T^g_ρ, and each normalized higher Taylor coefficient grows at most polynomially of its own degree in L. The same argument with T^{h+o(1)} accommodates equality terms outside A. Therefore every limiting P is divisible by A. Compactness of the coefficient simplex excludes any sequence of passing T→∞ when q<D. Conversely divisibility leaves only the smaller terms and gives the desired bounds, as integrating the derivative error over log length L costs just a factor L. This establishes ONE-149.

## ONE-151 · Exact size of the admissible simplex region

Continue with q=D, no score equal to h. Use coordinates p₁,...,p_D with p₀ fixed by the sum. Use real and imaginary parts of a_{ρ,j} at upper zeros only as D real coordinates. Let J be the real Jacobian of the map from these p to the first m_ρ Taylor coefficients of P((1+s)^(−2)) at each upper zero. It is constant and nonsingular because a null difference polynomial is divisible by A and zero at 1. For D=0 take the ordinary empty-product and zero-dimensional volume conventions.

For B define the real norm

    N(a)=∫₀^∞ |V_a′(w)|dw + |∫_{−∞}^0 exp(w) V_a′(w)dw|.

For S use N(a)=sup_{w≥0}|V_a(w)|. Each is finite and nondegenerate since 0<Re ρ<1. The second integral in the B expression is exactly the retained residue for the balance. On exp(−sw) it multiplies by s/(s−1), and differentiating in s supplies the powers of w. Both norms restricted to w≤L in the positive half approximate the full norms with error o(1) times the coefficient norm by exponential decay. Thus in coordinates a/T^h the passing region is squeezed between balls of N radii 1±o(1). Indeed passing implies bounded transformed coordinates by ONE-150. Conversely every bounded set of transformed coordinates has preimages converging uniformly to the strictly interior normalized A by the triangular inverse estimates. No boundary truncation is necessary.

Let V_N be volume of the real unit ball of N. The ordinary D-dimensional volume of passing p is asymptotic to

    (V_N / |det J|) ∏_{Im ρ>0, g_ρ>h}
         [ (∏_{j=0}^{m_ρ−1} j!)²
           · ( T^(h−Re ρ) |1+ρ|^m |Z_ρ(ρ)/K(ρ)| )^(2m_ρ) ].

This follows by taking the real determinant of the affine jet transformation. Taylor multiplication is triangular, contributing only its constant term per coordinate. The reversal and factorials in a contribute exactly the displayed factorials in the inverse determinant. In particular no polynomial losses in log T from individual high-order poles survive in the volume. The negative log-volume divided by log T tends to Σ m_ρ(g_ρ−h) over all retained zeros. The finite cost of suppressing growth thus measures not just the count but how far the scores exceed the level.

## ONE-152 · A one-bit implementation and a second source

The peak and volume statements extend to the unit step target 1_{t≥1} in place of r, with normalized averaging C_c f(t)=∫₀¹ c u^(c−1) f(tu)du, c=12. Now the forced primitive is M(t)=Σ_{j≤t}μ(j), K(s)=1/s, the node is (c/(c+ρ))², and g_ρ=Re ρ−δ log|1+ρ/c|. The same contour works with R increased, and every node still has negative real part since 12+Re ρ<14. Invert nodes by ρ=c(1/√z−1). The proof of ONE-151 for the peak is unchanged with these substitutions, including the factor |1+ρ/c|^m in the volume. Adding the same fixed offset to every averaged reading changes peaks by O(1), negligible at h>0. In this version the pole at s=0 of 1/(sζ(s)) has residue −2. Adding 2 removes that constant when interpreting late finite data.

A causal one-bit sender uses the following finite-state recursion. Start d=a=0. For input x=μ(i), send +2 if 2(d+x)+a≥0 and −2 otherwise. For that output q put d←d+x−q, then a←a+d. Exhaustive closure of the three transitions from the origin gives 36 states with |d|≤3 and |a|≤4 (mix_stream.txt). Consequently prefix sums of q differ from M by at most 3, and even the partial sums of those errors are bounded by 4. This also works for arbitrary trit inputs. For the clamp primitive F a simpler sender may track the real values with steps ±1 since |F′|≤1. Starting at zero, move toward F(i), breaking ties upward, which keeps error ≤1.

For a fully integer receiver put A₀(i) equal to the cumulative signed output at i, including zero at i=0. At the next depth take

    A_j(i)=round_S[ i^(−c) Σ_{l=0}^{i−1} ((l+1)^c−l^c) A_{j−1}(l) ],

with zero at i=0. Rounding is to the nearest multiple of 1/S, ties upward, S=2^32 in the demonstration. One running sum per depth suffices. Its difference from the continuous C_c^j M(i) is O(1+j) uniformly in i because the first input is a step function with bounded error and all later continuous averages have derivative bounded by 2c using |M(t)|≤t and (C_c f)′=c(f−C_c f)/t. Averaging the previous error contracts the supremum norm. This applies to F with c=1 as well. Therefore for m≈δ log T, fixed q and h>0, the entire peak test on integer sites including interpolation error has the same asymptotic degree, limiting recipe and volume law. The peak may even be sampled at any fixed integer stride, with bounded extra error. A common additive offset such as +2 is allowed in the peak test. No exact discrete variation claim is needed.

## ONE-153 · Source acquisition and uncentered control

Run python3 -B mix_stream.py. SAMcalc sieve_mobius_omega supplies the ordinary Möbius source to the sender. All 2^21 ticks meet the bounds above. mu.signs packs the plus outputs as bits in increasing order from the least significant bit in each byte. mix_samples.json stores every 512th sample through 2097152 (4096 rows), with i, M(i), and S times A₀ through A₂₀. mix_stream.txt records the complete closure and last row.

Run python3 -B mix_fit.py with NumPy. For each indicated depth m and q the proposed mixture minimizes the Euclidean norm on zero-based rows [1024,3072) using nonnegative weights of sum one. The script enumerates nonempty supports and solves least squares in their affine hull. It reports ratios on [3072,4096) to the starting column and to the smallest single column norm. The uncentered output in mix_fit.txt loses accuracy at greater depths. For m=12,q=4 its ratio to the best column exceeds 1.21, and the decoded pair near real part −3.15 is outside the strip. This motivates the offset correction. No control_outcome was returned.

## ONE-154 · Centering changes the useful depths

Run python3 -B mix_center.py for the same experiment adding 2 after decoding. For m=12,q=4 the test norm is .00028062 times the best single one (mix_center.txt), and the first estimated point is about .499930+14.134755i. The second is .654124+20.91652i. Run OPENBLAS_NUM_THREADS=1 python3 -B mix_wide.py for larger supports trained on [128,3072). At m=8,q=6 all seven weights are positive. An extra candidate at m=2,q=9 decodes a fourth point with negative real part, a useful finite warning (mix_wide.txt). These fitted locations are observations from the model. The asymptotic result for a level-set peak is distinct from this finite least-squares experiment. No control_outcome was returned.

## ONE-155 · Exact replay and held-segment ratio

Run python3 -B mix_exact.py. mix_exact.json contains the exact seven probabilities and squared ratio for m=8,q=6. The training Gram matrix G uses centered integer columns at depths 8,10,...,20 on rows [128,3072). SAMcalc _inverse gives p=G^(−1)1/(1ᵀG^(−1)1), all positive. Since G is a nonsingular Gram matrix, this minimizes the training square under the simplex constraint. For the separate evaluation Gram matrix E on [3072,4096),

    pᵀEp / min E_jj = 2.138529801396545... ·10^(−10) < 2.2·10^(−10).

The script checks the rational inequality and reproduces all 4096 seven-column rows using the packed signs alone as source, comparing with the retained table. The held segment measures this recipe after exploratory comparisons among several fits. It was not a blind selection experiment.

## ONE-156 · Three exact enclosures for the fitted polynomial

Define Q(w)=Σ_{j=0}^6 p_j 12^(2j) (12+w)^(12−2j). Each disk of radius 10^(−6) with a center listed below contains exactly one root of Q.

    .5000286 + 14.1349895 i
    .5342444 + 21.0189640 i
    .2411735 + 25.5996307 i

mix_exact.py expands Q about each rational center. It bounds the linear term below by the larger absolute coordinate times radius and all other terms above by sums of absolute coordinates times the corresponding powers of the radius. Strict dominance gives the root count by Rouché. mix_exact.txt records the checks. These disks enclose roots of the learned polynomial only. They are not error bounds on true zeta locations. No native control_outcome was returned.

# A staircase of optimal positive mixtures

## ONE-157 · Every step, including repeated zeros

Use either continuous setup of MIXTURE.md (c=1 for the clamp and c=12 for the step), and the score g=β−δ log|1+ρ/c|. For every distinct upper zero of positive score and multiplicity r put r pairs on a list,

    (g,r−1), (g,r−3), …, (g,1−r).

Sort all pairs in decreasing lexicographic order. Fix any q≥0 and minimize the peak S over probability polynomials of degree ≤q. If pair k=⌊q/2⌋+1 exists and is (g_k,b_k), then as T→∞ the minimum is

    ≍ T^{g_k} (log T)^{b_k}.

If no such pair exists the minimum is O_ε(T^ε) for every ε>0. The same statement holds for the continuous signed balance cost B and for root-mean-square on integer sites in [aT,bT], 0<a<b≤1, with a fixed integer stride. The latter and the peak also hold for the one-bit approximations of ONE-152, even with the constant offset. Thus one extra depth in isolation does not reduce the order. Two extra depths pay for one conjugate pair. At a repeated zero the successive prices differ by two powers of log T.

**Local matrix.** Write L=log T, m=⌊δL⌋. Choose a nonresonant positive h smaller than g_k and use the finite expansion of ONE-150. The errors in these norms are O(T^h) times the coefficient norm, plus O(1+L) for the discrete implementation on bounded coefficients. The retained function is uniformly norm-equivalent to its real coefficient vector. For the RMS this follows from convergence of the fixed finite Gram matrix by Riemann summation, with positive definiteness by independence of the exponential polynomials on any interval. For B and S use ONE-151. In the step case take m sufficiently large for differentiability, as its limit guarantees.

At an upper zero ρ of order r let p_j be the Taylor coefficients of P((c/(c+s))²) at ρ, 0≤j<r, only in this paragraph. After removing the nonzero scalar of magnitude comparable to T^g and the row factorials and signs, the map to the local exponential coefficients has matrix

    M_{ij}=[u^{r−1−i−j}] H(u) exp(Lu) (1+u/(c+ρ))^(−m),   0≤i,j<r,

where H is analytic near zero with H(0)=1 and negative indices give zero. This has the factorization M=L^{r−1} D B_L D, D=diag(L^(−i)), where

    (B_L)_{ij} → a^(r−1−i−j)/(r−1−i−j)!,      a=1−δ/(c+ρ)≠0,

with negative indices again read as zero. The limit follows from Taylor expansion after u↦u/L. To see that every leading minor is nonzero, remove the powers of a and multiply row i by (r−1−i)!. The resulting entries are falling factorials of r−1−i of degree j, so the determinant is Vandermonde. Hence B_L has unit triangular LDU factors converging with diagonal bounded away from zero. Moving the D matrices through those factors conjugates the lower factor by D and the upper by D^(−1). Both tend to identity. It follows that the output norm is comparable to the maximum of

    T^g L^(r−1−2i) |p_i + Σ_{j>i} O(L^(i−j))p_j|.

The corrected measurements inside the absolute values are actual linear functionals, one per row. The expression records their sizes. Complex conjugation gives the same measurements at the lower zeros.

**Simultaneous optimization.** For the upper bound take the strongest k−1 complex measurements in list order and set the corrected functionals exactly to zero, with P(1)=1 and real degree ≤2(k−1). In each block this selects an initial jet segment. The limiting equations have an invertible real coefficient matrix, since their homogeneous versions including P(1)=0 impose too many roots with multiplicity. Their unique normalized solution is the corresponding product of positive conjugate quadratics. Hence the corrected solution exists and has strictly positive coefficients through degree 2(k−1) for all large T. Its remaining cost is at most a constant times the k-th weight. For the lower bound, a sequence of probability polynomials costing little-oh of that weight has a convergent subsequence. The top k corrected measurements must all tend to zero. Their limits require degree ≥2k, impossible. Ties across blocks cause no difficulty because the ordering within each block is strict. If the list ends, cancel every positive-score pole as in ONE-149.

## ONE-158 · Exact arithmetic estimator at a separated step

Suppose q=2k and the k-th pair is strictly above the next pair (or the final positive one). Then the unrestricted real least-squares solution under P(1)=1 on the sampled interval is eventually unique, strictly positive in every coordinate, and converges to the normalized degree 2k product for the first k pairs. This justifies the type of fit used in ONE-155, with asymptotic scaling of m.

Indeed on the sum-zero difference subspace the top k corrected measurements have a uniformly bounded inverse by the limiting jet argument, so the RMS norm there is bounded below by a positive constant times the k-th weight times the coefficient norm. The same holds on the full space after adding the sum as a coordinate to the measurement map. In the latter statement one may scale that coordinate by the k-th weight. The errors from discretization and the omitted contour are negligible compared with that weight. The corrected polynomial eliminating the first k measurements has cost little-oh of that weight by separation. The unrestricted minimizer therefore differs from it by o(1) in coefficients. The limit has strictly positive entries. This argument does not require assuming invertibility of the whole unaugmented Gram matrix. The constrained normal equations suffice, with rational data for the discrete receiver.

## ONE-159 · Two real exponents determine ordinate and multiplicity

For fixed k the leading exponent is the limit of log(1+optimal RMS)/log T at q=2k−2. If positive, subtract that exponent times log T from the numerator and divide by log log T to obtain b_k. At generic δ the only coincident positive scores are from the same upper zero. Indeed two distinct affine score lines intersect at most once because equal real part and equal |1+ρ/c| determine the upper point. Locally near any δ>0 only finitely many lines can have positive score. Therefore each positive branch away from crossings gives its multiplicity by repetition, and the log correction distinguishes positions within the repeated block. From a branch g(δ) one recovers

    β=g−δg′,     γ=√(c² exp(−2g′)−(c+β)²).

Taking δ down to zero exhausts the nontrivial divisor. For a fixed level h>0 only the branches above it are needed. This is a mathematical reconstruction from exact limiting prices. A certified finite algorithm for choosing T at an arbitrary required gap is open.

## ONE-160 · An exact triple-pole model

staircase.py tests the local coefficient matrix without zeta input. Take a formal upper pole ρ=1/2+2i with order three, c=1, H=1, m=L integer, and strip off the common T^ρ/(1+ρ)^m. For each j=0,...,q the normalized column is

    z^(−2j) ( L²/2 − Lt/z + t(t+1)/(2z²), −L+t/z, 1/2 ),
    z=1+ρ,    t=L+2j.

Use squared Euclidean norm in six real coordinates and minimize over the simplex. GaussianRational supplies exact columns and _inverse solves the augmented optimality equations on candidate supports. The successful point satisfies (Gp)_i≥pᵀGp everywhere, equality on its support, sufficient by convexity. staircase.txt gives L,q,positive count, minimum square and square scaled by L^(4⌊q/2⌋−4) for all q=0,...,6 and L=4,16,64,256,1024,4096. At 4096 the scaled values for q=0,2,4 are approximately .11559,.001244,.000003344. Only q=6 gives exact zero, with coefficients printed as fractions. Replacing the imaginary part by 1/2 makes the transformed node have positive real part. The degree-six triple conjugate factor then has a negative coefficient after normalization, and the minimum at L=64 is positive (about .00056746). No control_outcome returned. The first script staircase_initial.py failed on Fraction minus GaussianRational (staircase_error.txt). Reordering as addition of a negative multiple avoids the unsupported reverse subtraction.

# A second one-bit observation and four local zero certificates

## ONE-161 · Eight delayed taps and finite Hankel experiments

For input μ(n), choose delays d=1,12,48,108,192,300,432,588 and h_d=∏_{e≠d}e/(e−d). With initially zero residual, let w_n be the input plus Σ h_d u_{n−d} rounded in the latter term to a multiple of 2^(−128). Emit q_n=2 if w_n≥0 and −2 otherwise, and put u_n=w_n−q_n. Since Σ|h_d|<1.4, induction gives |u_n|≤2. The transfer polynomial 1−Σ h_d z^d is divisible by (1−z)^8 by interpolation of polynomials of degree below eight at zero. See ../THREE/outbox.jsonl records 98–100 for related delayed rounding. Thus the residual contribution to any zero-extended finite weight sum is bounded by twice the 1-norm of the corresponding eight-fold differences convolved with the fixed quotient polynomial, plus 2^(−129) times the weight 1-norm for the internal rounding. This is a finite estimate. Constant internal precision is not invoked for asymptotic analytic continuation.

Run python3 -B jets.py. SAMcalc sieve_mobius_omega generates μ and isqrt_floor forms floor(2^512√n). jets.bits packs the 2^20 transmitted signs least-significant bit first. jets.json stores power sums at 4096,16384,65536,262144,1048576 for exponents j/2 through j=176. Even j uses n^(j/2) exactly. Odd j uses n^((j−1)/2) times the stored integer square-root approximation, with the implicit factor 2^(−512). jets.txt records the delays and tap integers. The first attempt jets_initial.py with gap 10 violated the chosen 1.4 bound and stopped before encoding (jets_initial.txt). No native control_outcome returned.

For the finite fit take W(u)=u^(a/2)(1−√u)^b on [0,1], zero beyond. Form the moments from derivatives (2X d/dX)^k of Σ_{n≤X} q_n W(n/X) at X=2^20. In the power basis this just multiplies the j-th term of the binomial expansion by (−a−j)^k. jet_roots.py clears a common scale and uses the integer approximation above. This is exact for the resulting integer moment table. The Mellin transform of W is 2 b!/∏_{j=0}^b(2s+a+j) by the beta integral, explaining the spectral smoothing. A pole at ρ in a Mellin inversion would give a derivative mode (2ρ)^k for a simple pole. This motivates a fit without assuming the data consist of a finite number of modes.

Run python3 -B jet_roots.py. Fraction-free elimination and rational verification produce an annihilating polynomial for the first 2d moments at d=4,8,12,16. Its argument is rescaled by 2. NumPy proposes roots (imaginary part printed first, then real part) for five windows in jet_roots.txt. The sweep includes spurious out-of-strip points such as imaginary part 2.52155, real part −5.82910 at (a,b,d)=(16,112,16). The choice (32,144,16) was selected after comparison. Its four low frequency estimates admit the following independent tests.

## ONE-162 · From estimates to actual zeros, by separate enclosures

Run python3 -B jet_proof.py. The inputs to the root proposals are the rounded table and the fit parameters only. The validation stage explicitly brings in eta. jet_certificates.json stores rational centers for two sorts of disks, generated by Newton refinement and then verified separately. In order of increasing height the bounds on the distance from the learned polynomial root to an actual ordinary zeta zero are

    near 14.134725       < 1.91·10^(−14)
    near 21.022040       < 7.75·10^(−10)
    near 25.010858       < 3.07·10^(−7)
    near 30.424877       < 5.24·10^(−4).

No claim of completeness in height is used. In each case the polynomial disk has radius 10^(−34). The Taylor coefficients are evaluated by 200-trit SAMcalc intervals, with the linear term dominating all others in modulus on its boundary. The eta disk has radius 10^(−32). At a proposed center z with .4<Re z<.6 and 2<Im z<40, the Euler series truncated to n=320 terms is

    Σ_{j=1}^n (−1)^(j+1) j^(−z) 2^(−n) Σ_{k=j}^n binom(n,k).

This follows by summing the Euler differences and the negative-binomial tail identity. On |s−z|≤1/8 the omitted modulus is ≤e=10^30·2^(−320). By the Mellin integral of each j^(−s), the k-th difference is bounded by Γ(σ)/|Γ(s)| for σ=Re s, since |1−exp(−u)|^k≤1. By the Euler product for gamma this ratio is ∏_{j≥0}(1+t²/(σ+j)²)^(1/2), t=Im s, at most (1+|t|/σ)exp(π|t|/2) by the integral comparison for the log after j=0. With σ≥.275 and |t|≤40.125 this is below 10^30. Cauchy bounds the derivative error by 8e. Abel summation gives |η(s)|≤|s|/σ<400 on this same disk. At radius r=10^(−32) the sum of the terms of order ≥2 is bounded by 400(8r)²/(1−8r). The verified lower derivative times r exceeds the upper value at the center plus this tail. Rouché gives one simple eta zero per disk. None can be a zero of 1−2^(1−s) in this region. Distances in jet_proof.txt use the sum of absolute coordinate differences plus the radii. No native control_outcome returned.

This separates the finite one-bit prediction, the exact polynomial fit to rounded data and the conventional analytic certification of four nearby zeros. The last stage uses the eta function directly.

<a id="one-appendix"></a>

# Technical appendix · Binary records, signed moments and prime windows

The following sections supply the derivations behind ONE-16–83, including both arithmetic constructions of the real moments used for the finite height certificate. Each heading gives the result numbers used above. The original prime and height controls are retained.

# Counting and reading all growing modes at one terminal site

## ONE-16 · Arithmetic transfer

Start with the actual integer SAM source t_i=floor(1/2+D_{2i}/(128i)), D_{2i}=b(8i²)−2b(4i²), b(k)=floor(ψ(k)/log54), ψ the summatory von Mangoldt function. Store v_0=t and v_{m+1}(i)=floor((Σ_{j≤i} v_m(j))/i). At terminal n choose a fixed δ>0, m=floor(δ log n), q=bit_length(bit_length(n)). Put y_j=v_{m+j}(n), 0≤j≤2q. The finite acquisition needs only m+2q running sums, each O(log n) bits since ψ(x)=O(x). For asymptotics m≥1. Natural logs throughout.

For each distinct nontrivial zero ρ of ordinary ζ with multiplicity M_ρ set

    z_ρ=2ρ−1, λ_ρ=1/(2ρ),
    c_ρ=−(8^ρ−2·4^ρ)/(128ρ log54),
    g_ρ=Re z_ρ−δ log|2ρ|,  S={ρ:g_ρ>0}.

Then S is finite, consists of conjugate pairs strictly right of 1/2, and

    y_j=Σ_{ρ∈S} a_ρ λ_ρ^j + O_δ(log n),
    a_ρ=M_ρ c_ρ n^{z_ρ} λ_ρ^m,    |a_ρ| ≍_ρ n^{g_ρ}.

The error is simultaneous over that whole window. This includes all positively growing terms regardless of relative size or ties. No assumption on attainment, simplicity or conjectural spacing enters.

**Derivation.** Use the established Chebyshev bound, von Mangoldt explicit formula in its symmetric height convention, zero counting O(T log T), and the established lower bound |2ρ|>6 (also used in ../../reading/20_REPORT.md T70a). To make integration precise use the classical once-integrated explicit formula for X≥2,

    ∫_1^X ψ(u) du = X²/2 − Σ_ρ M_ρ X^{ρ+1}/(ρ(ρ+1)) + O(X).

Here the remainder consists of the linear constant term, integration constant and bounded integrated trivial-zero terms. The sum is absolutely convergent. This standard explicit formula is the analytic input, with the same ψ convention as ../../reading/11_paper.tex L235–249. The arithmetic transfer below is independent of any tensor bounds.

Let f(x)=[ψ(8x²)−2ψ(4x²)]/(128x log54) for x>0 and C f(x)=x^(-1)∫_0^x f(v)dv. For either A=4,8 the substitution u=Av² gives half the integral of ψ(u)/u to Ax². Partial integration of the displayed primitive, with endpoint term P(X)/X and integral P(u)/u², gives X−Σ M_ρ X^ρ/ρ²+O(log(2X)) for X≥2. Absolute convergence justifies integration on compact ranges and the lower-limit constants converge. The linear main terms cancel. Therefore Cf(x)=Σ M_ρ c_ρ λ_ρ x^{z_ρ}+O(log(2x)/x) for x≥1.

Separate just the terms Re ρ>1/2. The remaining sum is bounded for x≥1 by absolute convergence. The positive-power sum is bounded also on (0,1). Since Cf is bounded there, this gives a uniformly bounded remainder on (0,∞). C preserves bounded errors and sends x^z to x^z/(1+z). Iterating gives the full right-side sum at depth k≥1 with λ^k, with uniform O(1) remainder. For k=m+j the omitted terms with g≤0 have bounded total. To check the bound, factor n^{Re z}|2ρ|^{−(m−1)}. At all sufficiently large |2ρ|, (δ/2) log|2ρ|>1 and m−1≥(δ/2)log n, so the factor is ≤1. The remaining finite set with g≤0 pays at most |2ρ|² each. The majorant Σ M|c λ| converges. All c are nonzero in the strip.

On (i−1,i] the replacement of f by t_i costs O(log(2i)) uniformly, since moving endpoints by O(i) crosses O(i) integers of weight O(log(2i)), denominator variation costs O(1) by Chebyshev for i≥2, and the first cell is bounded. The first discrete average thus has O(log n) uniform error through n. Further quadratures cost O(1) per stage because |f(x)|≤Kx on (0,∞), hence |C^k f(x)|≤Kx and for k≥1 the derivative is bounded a.e. by 2K via the average formula. Prefix averaging contracts the sup norm and flooring costs less than one. Total error O(log n+m+2q) gives the assertion.

## ONE-17 · A blind count by inertia

Form the real symmetric matrix H=(y_{i+j}) for 0≤i,j<q. Set T=bit_length(n)^3. Count eigenvalues above T and below −T separately. Eventually both counts equal |S|/2. More generally the nonzero polynomial growth exponents of singular values in descending order are the sorted g_ρ, with repetitions for conjugates and ties.

Indeed, with r=|S|, define V_{iρ}=λ_ρ^i. The noiseless matrix is V diag(a) V^T. For q≥r the columns have bounded norms and the first r rows have fixed invertible Vandermonde determinant. The singular values at ranks ≤r are thus comparable to the ordered |a| by the product bound, applied in reverse using the bounded left inverse as well. Over the reals each conjugate pair contributes through its real and imaginary columns the block

    2 [[Re a, −Im a], [−Im a, −Re a]].

Each block has one positive and one negative eigenvalue and the columns are independent. Sylvester inertia and the symmetric perturbation bound finish the count since the error norm is O(q log n)=o(T) and T is smaller than each growing amplitude eventually. For r=0 the error bound alone suffices. In fact any additive data error o(T/q) is harmless for this count.

The count needs no eigenvalue approximation. Compute the characteristic polynomial of ±H−TI over integers and count sign changes ignoring zero coefficients. All roots are real, so Descartes' bound is exact. After removing zero roots, variations for P(x) and P(−x) sum to at most the degree by considering each gap in powers, and real positive and negative roots together exhaust that degree. Alternatively for detecting the first pair, test positive definiteness of TI±H.

As δ ranges over positive reciprocals of integers, these counts exhaust every off-line right zero. For each fixed δ the limit is eventual, with no asserted common stabilization index. RH is equivalent to eventual zero counts for every such δ. A single horizon is a finite statistic. This count distinguishes poles below the leading envelope even when their individual growth lines never win. Historical context includes ../../reading/20_REPORT.md T64a and T70a on depth envelopes and ../../reading/21_REPORT.md L2381 on Hankel reconstruction. See ../FOUR/outbox.jsonl records 9–11 on rounded prefix averaging.

## ONE-18 · Recovering nonleading poles and integer multiplicities

At n use the sum of both counts for r, returning an empty set if zero. For r>0 fit a monic degree-r polynomial Q by solving

    Σ_{j=0}^r Q_j y_{i+j}=0,   0≤i<r,    Q_r=1.

Take its roots μ, put ρ̂=1/(2μ), and solve Σ â_μ μ^i=y_i for 0≤i<r. Return ρ̂ with nearest integer to the real part of

    â_μ / ( c(ρ̂) n^{2ρ̂−1} μ^m ),

where c is the analytic expression in ONE-16 without multiplicity. Exceptional singular or invalid finite fits may return unresolved. Eventually there is a matching with S such that

    |μ−λ_ρ|=O_δ(log n / |a_ρ|),   |â_μ−a_ρ|=O_δ(log n),

and all returned multiplicities are exact. This is an asymptotic identification theorem. It requires no input r, pole separation bound or equal-amplitude assumption.

To see why weak modes survive, write P=∏(x−λ_ρ). The leading square Hankel matrix has inverse norm O(1/min |a|) by ONE-17 applied to its first r rows and columns. Substituting P in the equations leaves residual O(log n) since the true modes cancel. Thus Q tends coefficientwise to P, so it stays bounded and has one root near each simple node. Now substitute Q into the measured recurrence and transfer the bounded-coefficient error to obtain

    V_r diag(a) (Q(λ_ρ))_ρ = O(log n).

The fixed inverse of V_r gives the individual estimate |Q(λ_ρ)|=O(log n/|a_ρ|). All other root distances are bounded below eventually, yielding the claimed root bound. Replacing each λ by μ in the amplitude fit with the original a therefore costs only O(log n) in each row. The perturbed Vandermonde inverse is uniformly bounded, giving the absolute amplitude bound. The denominator's relative error is O((log n)^2/|a_ρ|) by local analyticity, m=O(log n) and nonvanishing at each node. This tends to zero even for the weakest positive exponent. The limiting ratio is exactly the original multiplicity. Algebraic roots and transcendental evaluations here describe the mathematical decoder. Numerical evaluation must control precision independently.

## ONE-19–21 · Reproducible finite examples

Use python3 -B hankel.py with the 3.4 source beside it (hankel.txt). The staged calculator's BallMatrix.ldlt_certify stops at a nonpositive or unresolved pivot. The script checks whether the upper endpoint is strictly negative and separately implements full inertia via integer Newton traces, absent as a one-call operation in the supplied menus.

* ONE-19. At 127 sites all twelve integer depths are zero. Both shifted matrices for q=6,T=100 certify positive definite. This uses illustrative parameters.
* ONE-20. A rational test sequence uses two conjugate pairs (1±3i)/8 and (2±i)/8 with respective real amplitudes 2^48 and 2^35 per node. Native GEN3_COMPLEX_RANK on the unrounded matrix returned EXACT_RANK 4 (ONE_HANKEL, rank.json, rank.submitted.json, rank.return). Flooring yields two eigenvalues above 100 and two below −100. Both shifted LDL tests encounter strictly negative pivots. The synthetic amplitudes here make the first eleven moments integral, so this case exercises dynamic range but supplies no rounding stress.
* ONE-21. The reverse-identity control (single pulse at index 5) has raw inertia 3+3 and threshold count zero. Exact nonzero rank alone misreads bounded noise. No control_outcome returned in these examples.

## ONE-22 · One sign per integer reads the entire nontrivial spectrum

The dense base-54 readings of ../../reading/11_paper.tex Theorem 1 admit a particularly short encoder. With the same b define

    d_i=b(i)−2b(floor(i/2)),  r_0=0,
    ε_i=+1 if r_{i−1}+d_i≥0, else −1,
    r_i=r_{i−1}+d_i−i ε_i.

Transmit ε_i only. The decoder enters i ε_i into the floored prefix-mean stack of ONE-16. This time define

    λ_ρ=1/(1+ρ),  z_ρ=ρ,
    c_ρ=−(1−2^(1−ρ))/(ρ log54),
    g_ρ=β−δ log|1+ρ|.

For every fixed δ>0 the two inertia counts eventually equal the number of distinct upper zeros with g_ρ>0, now including those on and left of the line. ONE-18 recovers the zeros and multiplicities in that set with log² n in place of log n in the error bounds. Every nontrivial zero belongs to such sets for all sufficiently small fixed δ. This is an unconditional recovery theorem for the actual arithmetic. It does not require a gap between the real parts of different zeros. The acquisition cost after encoding is one bit per integer and O(log² n) bits of stack memory through a prescribed terminal n at fixed δ. Exact source generation and final inversion have separate costs.

**Encoder.** Let L_i=lcm(1,...,i). For i≥2 put u=ceil(i/2). Then L_i divides L_u times binomial(i,u). Each prime power between u and i contributes a unit to the prime valuation of the binomial by the floor formula, and all lower powers are covered by L_u. Thus log₂ L_i≤i+log₂ L_u≤3i by induction (check i=2 separately). Consequently 0≤b(i)≤i, |d_i|≤i and |r_i|≤i by induction. The very first prefix mean differs from the unencoded one before flooring by at most one at every site, by telescoping. No rational state is needed.

**Transfer.** Put f(x)=(ψ(x)−2ψ(x/2))/log54. On (i−1,i] the replacement by d_i costs O(log(2i)) by the endpoint and floor bounds. The same integrated explicit formula as ONE-16, now directly divided by x, gives

    Cf(x)=Σ M_ρ c_ρ λ_ρ x^ρ + O(1).

The x term cancels. Summability follows from Σ M_ρ/|ρ|²<∞. For small x both sides are bounded. Iteration, tail cutoff, and the integer quadrature estimate of ONE-16 apply with 0<β<1 and |1+ρ|>1. Hence even O(log n) error suffices. The stated log² tolerance allows additional quantization. Inertia and individual root arguments apply unchanged. In particular weak signals need not be dominant at any single smoothing rate.

**Direct RH consequence.** Replace T by ceil(√n) times bit_length(n)^3. For each fixed δ the counts now select exactly g_ρ>1/2 eventually, since all other contributions have matrix norm O_δ(q√n). RH holds iff for each positive reciprocal integer δ the count eventually vanishes. The converse uses a fixed right zero and a sufficiently small δ, with no interchange of limits. Independently bounding those counts is open.

## ONE-23 · Surviving damaged channels

Suppose among the first n transmitted signs at most C n^γ are flipped, C fixed, 0≤γ<1, possibly chosen adversarially anew at each horizon. Their effects on the first average at any i≤n total at most 2C n^γ, since each affected index j≤i costs 2j/i. Subsequent floors add at most one per stage. With threshold ceil(n^γ) bit_length(n)^3 the eventual selected set is exactly g_ρ>γ. In the Prony fit absorb every omitted mode into an error O_δ(n^γ+log n), so the same multiplicity conclusion holds on this smaller set. In particular even O(√n) flips preserve the direct RH criterion above. This is a statement about an asymptotic family of received words, with no promise that the first finite classification is correct.

## ONE-24–27 · Finite binary and spectral tests

**ONE-24.** Run python3 -B channel.py. The 3.4 engine samples only square-grid differences directly, so the extension uses its sieve_primes and the same exact LCM prime-power event rule with every integer endpoint. The 32 complete square pairs through 8192 agreed with base54_differences. Dense d ranged from −20 to 22, final carry −5515. At this finite site the first 16 floored depths were zero for d, while the decoded stream gave 1,0 and fourteen copies of −1. Reversing the last 16 transmitted signs left that depth vector unchanged. All three threshold counts were zero (channel.txt, illustrative matrix width six and threshold 14³). This exhibits both information loss and the distinction between finite depth equality and asymptotic recovery.

**ONE-25.** The same script uses the engine's internal exact rational _inverse on the four-node recurrence. On exact data the coefficients in ascending order are 25/2048, −25/256, 23/64, −3/4, 1. Multiplying the two-pair model from ONE-20 by (5/7)2^s then flooring and adding (−1)^j keeps both inertia counts at two for s=0,10,20,30. Maximum coefficient errors are approximately 2.57e−7, 2.41e−10, 2.22e−13 and 2.39e−16.

**ONE-26.** The first inversion experiment (python3 -B decode.py, NumPy 1.26.4) used binary64 generation of the dense transfer formula with invented conjugate pairs 0.7±2i and 0.5±3i of multiplicities 2 and 3. At n=2^b, b=60,90,...,210, δ=1/16, 16 samples, q=8 and illustrative T=100, it miscounted modes starting at b=120. At b=210 the inertia was 4+4 instead of 2+2. See decode.txt. Binary64 relative precision permits absolute input errors far above the fixed threshold at these amplitudes. Floating inversion also loses the weaker amplitude through cancellation. This fault concerns generation and decoding of the model.

**ONE-27.** The corrected experiment (python3 -B precise.py, precise.txt) uses 200-trit SAMcalc TernaryBall arithmetic, native_log, native_exp and native_sin_cos. Every model floor is checked for matching enclosure endpoints. It uses mathematical floor plus alternating unit errors. The earlier script used truncation toward zero plus those errors. This changes each ideal negative noninteger sample by one. The 16 samples are generated from the model directly, without simulating 2^b source sites. NumPy supplies approximate roots only. Three Newton steps recenter at ball midpoints and synthetic division computes the amplitude from Q(x)/(x−μ) applied to the measured moments and divided by Q′(μ). This is the Lagrange polynomial extracting one node. All six scales gave counts 2+2 and both nearest integer multiplicities correctly. At b=120 the weaker multiplicity estimate was 3.0000000016−4.8e−9 i. The recentered root estimates are numerical, without certified root boxes. No actual off-line zero is supplied or inferred.

No control_outcome returned for local cases. The native rank example used ./native submit rank.json then ./native show ONE_HANKEL. A fresh key is needed for live repetition. No native operation in the staged menu accepts this specific binary stack, signed inertia and multiplicity decoder as one procedure.

# A causal binary channel for terminal arithmetic

## ONE-29 · No horizon is needed

Use the ONE-22 sign stream. At site i update depths through 2 bit_length(i), initializing new sums at zero. An uninitialized depth has value zero. At n=2^k report the first floor(k/4) depths. These O(k²) bits have the ONE-22 transfer for every fixed δ<1/(4 log 2) at the requested window as k tends to infinity. This includes all sufficiently small reciprocal integers.

Indeed compare with a full stack run from the beginning through depth K=floor(k/4). Each individual entry at site i has absolute value at most i, also for the truncated stack. Missing outputs occur only for i≤n^(1/8). If C is discrete prefix averaging, the error at depth j is bounded by C of the preceding absolute error plus one (flooring) plus i·1_{i≤n^(1/8)}. The latter is at most n^(3/16)i^(−1/2), and C applied to i^(−1/2) is at most twice itself by integration. At n the resulting error through K is bounded by

    K + n^(3/16−1/2) 2^K ≤ K+n^(−1/16).

Thus online activation has only logarithmic cost in accuracy. Stack space is O(log² n) bits, apart from the arithmetic source generator.

## ONE-30 · Protecting all rates at once

Replace the transmitted stream by a causal encoding of the stack reports. Internal signs still drive the receiver above. Send one bit per time step. For every fixed α<1/4 and all sufficiently large N, any word with ≤αN flips in its first N symbols yields an exact older report at M=N^{1−o(1)}. Damage may be chosen anew at each horizon. Thus every fixed growing mode of ONE-22 at sufficiently small δ, including multiplicity, remains accessible. The stronger tolerance uses latency and a change of encoder.

Here is a construction for arbitrary report contents of the stated lengths. At epoch k (times 2^k+1 through 2^(k+1)) include every report through 2^k in a fixed width binary message of length L=O(k³), padding to at least k. Values in [−2^j,2^j] need only j+2 bits. Choose a prime p between kL and 2kL for k≥2 by Bertrand's theorem. Send this message as coefficients of a polynomial of degree <L over F_p, one bit per coefficient. At every field element evaluate it, then send all nonzero binary linear masks of the r=ceil(log₂ p) bit representation of the result, in known order. Repeat this packet throughout the epoch, ignoring final partial packets. Early unused places may send zeros. The length and distance lower bound are

    l=p(2^r−1),      d=(p−L+1)2^(r−1).

Distinct polynomials agree at at most L−1 arguments. Every unequal pair of outputs disagrees at exactly half of all masks including zero. Hence d/l≥(1−1/k)/2. All lengths are polynomial in k. This is a Reed–Solomon evaluation with binary simplex inner code.

At horizon N take K=floor(log₂(N−1)), J=K−floor(log₂ K). Use all completed packets from epochs J through K so far. They share the report from M=2^J. At most O(N/K)+poly(K) bits are unused, so their summed distances are at least (1/2−o(1))N. In a packet find any message at distance r' strictly below d/2 from the received word and vote its extracted report with weight d−2r'. Abstain if absent. Exhaustive decoding suffices for the definition.

If a packet has e errors, its weight for the true report minus its total weight for wrong reports is ≥d−2e. For a wrong message this follows from r'+e≥d, for a correct underlying message it is equality, and for abstention e≥d/2. A different message with the same report also respects the inequality. Summation ensures strictly positive margin for the true report. No damage level need be supplied to the decoder. Here M is between constant multiples of N/log N. Replacing floor(log₂ K) by any diverging o(K) gives other delays. No prior assumption on the arithmetic generating the packets is needed.

## ONE-31 · Efficient decoding and the quarter boundary

The packet search can run in polynomial time in k. Let D=2^(r−1). At each evaluation index find its nearest inner word by testing p possibilities, and write a for that inner distance. Give the associated field symbol confidence c=max(0,1−2a/D). For a proposed true polynomial, a correct nearest symbol incurs penalty 1−c, a wrong one 1+c. In either case penalty is at most twice actual inner errors divided by D (triangle inequality for the wrong case). If total packet errors are <d/2 the summed penalty is <p−L+1. Erase symbols with confidence below a common uniform threshold in [0,1]. The expected number erased plus twice errors kept equals that penalty sum. Some threshold therefore permits unique polynomial decoding. Enumerate threshold intervals. With z erasures try each error budget e satisfying 2e+z<p−L+1. Solve Q(x_i)=y_i E(x_i) on retained positions with E monic degree e and deg Q<L+e. The actual errors admit an error locator at their exact count, and then Q−PE vanishes on at least p−z−e≥L+e points, hence is zero. Divide, check message format and verify packet distance directly. This supplies a bounded-distance decoder. The large-epoch algorithm is mathematical. The small demonstration uses exhaustive lookup.

For a general transport required to distinguish arbitrarily many possible report histories persistently, a fixed tolerance α>1/4 is impossible. Take m histories already pairwise distinct in the common report bundle the receiver must recover. The total pair distances of their length-N encodings are at most Nm²/4 by counting unequal pairs per column. Some pair is at distance at most Nm/(2(m−1)), below 2αN for large fixed m. Their Hamming balls overlap for large N. The same argument applies to the individual older report if the m histories have distinct reports at every sufficiently late epoch. This upper bound concerns universal communication and says nothing about restricting to one predetermined arithmetic sequence. No endpoint claim at α=1/4 is needed.

## ONE-32–34 · A small portable example

**ONE-33.** Run python3 -B packet.py. Here p=3 and L=2 with both coefficients allowed to range over F₃. The receiver wants the constant coefficient. Nine masks per packet give distance four. ObservationPlan.infer succeeds on all 90 row and zero-or-one-flip combinations. One midpoint under two flips has targets 0 and 1. Across 9·512 combinations of row and received string, the signed margin bound always holds. Three packets with three flips each vote for 1 by weight two each. Two clean packets vote for 0 by four each. At nine errors in 45 bits the weighted rule returns 0 while simple majority fails. This demonstrates aggregation separately from the asymptotic code construction.

**ONE-32.** The first trial packet_initial.py used only binary coefficients. Some masks were constant and SAMcalc rejected a flipped value outside the column alphabet (packet_initial.txt). This is a sensor-model mismatch. Expanding the trial to every field coefficient makes each column genuinely binary. The transport theorem itself allows arbitrary bit flips including constant coordinates.

**ONE-34.** A separate adaptive experiment on the expanded table uses repeatable column queries and one lie. The stored packet.policy has cost five. packet.py builds it, reloads and verifies it and follows every permitted branch, 39 terminal visits. This strategy has a different observation cost model from passive packet reception. See packet.txt. No control_outcome returned for these local checks.

# One short stack counts all zeros in fixed windows

The arithmetic source of ONE-22 can answer a new question without rerunning it for different slopes. Given a fixed contour inside 0<Re s<1 avoiding zeros on its boundary, how many zeros, counted with multiplicity, lie inside? A single stack per horizon suffices for every such fixed question eventually. No spacing input, ordinate list, pole count or critical-line assumption enters the decoder.

## ONE-35 · Universal terminal data

Take K=K(n)→∞ with K=o(log n), e.g. K=bit_length(bit_length(n)), and m=ceil(4 log n/log K) once K≥2. Use ONE-22 dense signs and stack. The needed data are only

    y_j=v_{m+j}(n),   0≤j<2K.

One can take n=2^k and use ONE-29 activation, since m+2K=o(log n). Set λ_ρ=1/(1+ρ), c(s)=−(1−2^(1−s))/(s log54), a_ρ=M_ρ c(ρ)n^ρ λ_ρ^m. Then for the finite set S of distinct zeros with |Im ρ|≤√K,

    y_j= Σ_{ρ∈S} a_ρ λ_ρ^j + O(log n).

The implied constant is uniform over j. Indeed the full smoothed expansion in SPECTRUM.md ONE-16,22 has uniform O(log n) error through these depths. For omitted terms n^{Re ρ}|λ|^{m−1}≤n K^{−(m−1)/2}≤√K/n, and Σ M|cλ| converges. The number r of retained nodes is O(√K log K)=o(K) by the classical zero counting bound, and Σ|a|=O(n). See ../FOUR/outbox.jsonl records 23–24 for the general K and √K choice. An initial version used K≈√log n. The cutoff is only a proof device.

Allow arbitrary additional sample errors bounded by n^{γ+o(1)} for fixed 0≤γ<1. By ONE-23 this includes O(n^γ) sign flips. In what follows constants may depend on a fixed contour. All exponential statements hold as n→∞. In particular the variable K never needs to be chosen from spectral data.

## ONE-36 · A resolvent estimate in absolute error

Form two K by K Hankel matrices H_{ij}=y_{i+j}, H'_{ij}=y_{i+j+1} for i,j starting at zero. Put b=(y_0,...,y_{K−1})^T. For z complex set

    D(z)=zH−H',    u(z)=(τ²I+D(z)*D(z))^−1 D(z)* b,
    R_n(z)=b^T u(z).

Here τ=n^γ (one for the undamaged channel) and * denotes conjugate transpose. The positive definite system always exists. This is a regularized fit, so R_n need not be holomorphic. For every compact set E disjoint from zero and all λ_ρ,

    sup_{z∈E} |R_n(z)−Σ_{ρ∈S} a_ρ/(z−λ_ρ)| ≤ n^{γ+o(1)}.

**Proof.** Write a subscript 0 for noiseless truncated data. Let A(x)=∏_{ρ∈S}(x−λ_ρ). For any such z the polynomial

    L_z(x)=(1−A(x)/A(z))/(z−x)

has degree <K eventually and L_z(λ)=1/(z−λ) at every retained node. For r=0 take it zero. Its padded coefficient vector l has norm at most exp(O_E(r+1))=n^{o(1)}, uniformly. Indeed |A(z)|≥dist(E,{0,λ_ρ})^r, and the divided difference of a product is a sum of r products of r−1 factors, each with bounded coefficient norm or bounded evaluation. This bound uses only distance to the contour. It is independent of spacings within the zero set.

By the moment formulas D₀l=b₀ and b₀^T l=Σ a/(z−λ). Each data perturbation in vector or operator norm is at most n^{γ+o(1)} by the entry bound and K=o(log n). Equivalently divide D and b by τ before a unit fit and retain the original b in R_n. The objective ||Du−b||²+τ²||u||² at l is at most n^{2γ+o(1)}. Thus ||u||≤n^{o(1)} and ||D₀u−b₀||≤n^{γ+o(1)}. Since D₀ is complex symmetric under ordinary transpose,

    b^T u−b₀^T l = (b−b₀)^T u + l^T (D₀u−b₀).

Both terms satisfy the uniform bound. This use of the same interpolating vector on both sides avoids relative-error loss from large amplitudes. No null-space identification or rank decision is required. ∎

## ONE-37 · Arithmetic contour counting

Let Γ be a fixed positively oriented piecewise smooth simple closed contour, with its closure and interior contained in γ<Re s<1 and no zeta zero on Γ. Write z(s)=1/(1+s), b_Γ=min_{Γ} Re s. For any h holomorphic on a neighborhood of the closed interior, compute

    C_n(h) = (1/(2πi)) ∮_Γ h(s) R_n(z(s)) z'(s)
                             / [c(s)n^s z(s)^m] ds.

Then

    C_n(h)=Σ_{ρ inside Γ} M_ρ h(ρ) + O(n^{γ−b_Γ+o(1)}).

In particular rounding the real part for h=1 eventually gives the exact integer count. Taking h(s)=s^j gives each fixed power sum and determines the multiset of zeros in the window by Newton identities. No filter coefficient depends on an unknown zero.

Indeed z(Γ) meets the compact-set hypotheses above. The denominator is nonzero there, since c has no zero in the open strip. Its reciprocal is at most n^{−b_Γ+o(1)} because m=o(log n). Integrate the error directly along the curve. Only the rational comparison sum, after multiplication by the analytic weights, needs the residue theorem. The simple poles in the s-plane have residues M_ρ h(ρ) by cancellation of z'(ρ), the source factor, and both powers. Eventually all enclosed zeros belong to S. This establishes the formula, including conjugate, repeated and nonleading modes.

This is a limit with a finite measurement at each n. In particular one can evaluate the contour without an exact integral oracle. For polygonal or circular Γ use a composite rule with sufficiently small step, or the faster circular rule below. There is no claim that R_n itself is meromorphic.

## ONE-38 · Finite circular readout

For a fixed circle s=s₀+R exp(iθ) as in ONE-37 take equally spaced angles 2πj/L with L=ceil(log² n). Average the ONE-37 integrand without 1/(2πi), multiplying by R exp(iθ). The same error estimate holds. Indeed the uniform perturbation error stays bounded by its maximum under this averaging. For the comparison sum choose a narrow fixed strip |Im θ|≤a mapping into an annulus still inside the specified domain and avoiding zeros. Discreteness gives such an a. In this strip the periodic integrand is analytic of magnitude at most n^{1+o(1)} using Σ|a_ρ|=O(n). Its Fourier coefficients of order l are bounded by that magnitude times exp(−a|l|) by vertical translation. The discrete mean differs from the continuous one only by nonzero multiples of L, a superpolynomially small sum. The finite rule requires no knowledge of a. This justifies sampling a nonholomorphic fitted R_n without assuming anything about its derivative. Evaluating each weighted summand to absolute error n^(−2) suffices mathematically.

A single acquired window therefore answers every fixed circular query eventually. The convergence time may depend on the query. An independent RH route would show zero limiting count on every closed rational disk lying strictly to the right of 1/2 and inside the open strip with zero-free boundary. An off-line zero to the right would admit such a containing disk by isolation. Reflection covers the other side. The required arithmetic upper bound remains open.

## ONE-39 · Demonstration and limits

Run python3 -B contour.py (NumPy 1.26.4 through precise.py). Use the dense transfer formula to synthesize two conjugate pairs 1/2±2i of multiplicity three and 1/2±3i of multiplicity two. At n=2^80,2^120,2^160 generate ten floors at depths 4 through 13 using 200-trit SAMcalc arithmetic and add alternating unit errors. All sample floors agree at both enclosure endpoints. This finite model uses m=4, K=5 and 64 angular points to illustrate the decoder separately from the asymptotic schedule. No pole count enters the decoder.

Use τ=1. Each sampled complex z has binary64-rounded coordinates. The solve uses their exact rational values, realifies the normal equations and applies SAMcalc's internal _inverse. The remaining complex quadrature is numerical. Circles of radius 0.12 about 1/2+it, t=2,2.5,3, yield nearest counts 3,0,2 at every scale (contour.txt). At 2^80 the three real estimates are approximately 2.9999891, −7.6e−10, 2.0001455. At 2^160 residuals of order 1e−9 in this implementation show why the analytic error law does not specify floating precision. No control_outcome returned. The zero-free middle circle is a local negative comparison.

# Reading oscillations from a one-megabyte sign file

## ONE-40 · Producing the exact dense record

The dense base-54 arithmetic of ONE-22 was run through N=2^23=8388608. Each of three encoders writes one bit per integer, packed most-significant bit first, 0 for negative and 1 for positive. Use Python 3 and NumPy 1.26.4. Run python3 -B acquisition.py for dense.npy, sign1.bin, sign2.bin (acquisition.txt) then python3 -B order3.py for sign3.bin (order3.txt). Those records give SHA-256 values for every sign file.

The 3.4 built-in square-grid function does not return every digit endpoint. The extension uses sieve_primes to list each LCM event p^j with multiplier p. Keep the exact invariant

    lo / 2^128 ≤ LCM(1,...,i) / 54^b ≤ hi / 2^128.

Start with lo=hi=2^128. Multiply both endpoints by each multiplier, divide outward by 54 whenever the lower endpoint reaches 54 in these units, incrementing b. Assert after every event that the upper endpoint is below 54 and the lower bound is at least one by construction. The fixed-width choice is a working precision parameter. An unresolved endpoint would require more precision. All comparisons resolved, final width 324110 units, b(N)=2102887. Fill between events by monotone prefix maxima. The first 8192 b values agreed with the full-integer method. For d_i=b(i)−2b(floor(i/2)), min −817, max 906, final −125. Thus int16 storage is exact on this sample.

## ONE-41 · Changing the error shape

The first channel is ONE-22. For the second set e_i=0 for i≤0 and q_i=floor(e_i/3). At each site form

    v_i=d_i+e_{i−1}+q_{i−1}−q_{i−4},
    ε_i=sign_+(v_i),    e_i=v_i−2i ε_i,

where zero gives +. For lag L the reconstruction error satisfies

    d_i−2i ε_i = (1−L)^2 (1+2L/3+L²/3)e_i − (L−L^4)(q_i−e_i/3).

It is a second difference of a growing state plus a first difference of a bounded remainder. The second-order feedback in ../TWO/outbox.jsonl record 17 motivates the use here of exact integer states and growing output steps. For the bound, b(i)≤(3 log 2/log54)i by ONE-22 and |d_i|≤0.522i. If |e_j|≤2j for earlier positive sites, then for i≥5,

    |v_i|≤0.522i+(8/3)(i−1)+(2/3)(i−4)+1 < 4i.

The two floor remainders differ by less than one. At i<5 omit the delayed term and the same conclusion holds. Subtracting the signed step gives |e_i|≤2i. The prefix sum of the error is e_i−q_{i−1}−q_{i−2}−q_{i−3}, hence O(i). The first average differs by O(1) and the spectral theorems apply.

## ONE-42 · Third-order variant

Use step 3i, delays 1,9,25 and round each scaled state to nearest with ties up. Write R_c(e)=floor((ce+64)/128). Define

    v_i=d_i+e_{i−1}+R_25(e_{i−1})−R_25(e_{i−9})
                        −R_3(e_{i−1})+R_3(e_{i−25}),
    e_i=v_i−3i sign_+(v_i).

The unrounded feedback coefficients (150,−25,3)/128 have sum one and first and second delay moments zero. Thus subtracting feedback from the identity gives a third difference times a fixed polynomial. Paired rounding errors each enter as first differences. Their combined absolute size is ≤2. Assuming previous |e_j|≤3j gives |v_i|≤.522i+3(i−1)178/128+2<6i, so induction gives |e_i|≤3i. Again cumulative error O(i) suffices for the stack theorem. Higher order alone does not guarantee a better finite spectrum.

## ONE-43 · Simple peak counts

The following diagnostics are finite measurements, separate from the contour theorem. Read the reconstructed values X_i=d_i or h i ε_i for channel h. At x_i=log(i/N) in [−w,0] take the discrete transform

    Σ X_i i^(−3/2) [1−cos(2π x_i/w)] exp(−it x_i) / w.

Divide by c(1/2+it) exp(it log N) with c from CONTOUR.md. This is the expected unit response of a simple critical-line term in the continuous log-time approximation. The implementation uses four-point cubic interpolation onto spacing 2^−10 and a real FFT of length 2^18. With w=10, count local maxima of modulus >0.45 on 5<t<100. Raw readings give 29, first-order signs 42, second-order 28, third-order 28. In particular the second-order file merges a pair near 95. Run python3 -B fourier.py (fourier.txt) and python3 -B third_peaks.py (order3_peaks.txt). The existing menu lacks this log-grid spectral scan.

## ONE-44 · Phase-sensitive subtraction

Use OPENBLAS_NUM_THREADS=1 python3 -B tones.py (tones.txt). At the same w, work on 5<t<105 and report centers in (5,100). The analytic Hann response at separation d is

    W(d)=sinc(u)+[sinc(u+1)+sinc(u−1)]/2,  u=dw/(2π),

where sinc(u)=sin(πu)/(πu). Put C(t)=c(1/2+it)exp(it(log N−w/2)). A simple critical-line mode at s contributes the template C(s)W(t−s)/C(t). These assumptions specify the finite fit. Initialize at maximum residual modulus, correct frequency by its phase divided by log N−w/2, then use six local least-squares steps with finite differences on radius 1.4, step bounded by 0.1. Remove the mode, update neighbors within four, and stop below 0.5 or after 60 additions. Three final coordinate passes refine all components. No zero ordinate or prescribed number of modes enters. The comparison uses the local Euler–Maclaurin ζ evaluator at cutoff 512 with six corrections after fitting. No ζ evaluation is fed back into the fit.

| Data | Candidates | Median absolute ζ | Maximum absolute ζ |
|---|---:|---:|---:|
| dense |29|0.000637|0.002828|
| second-order signs |29|0.000738|0.005858|
| third-order signs |37|0.001241|2.740521|

The first estimate from sign2.bin is 14.134624. The close pair yielded 94.652941 and 95.870207. The retained reference in ../../reading/21_REPORT.md T88–89 reports 29 through height 100 with first ordinate in (14.1347251417,14.1347251418). The new experiment uses a different one-bit input. Its candidate counts and residuals are numerical diagnostics. It does not certify individual root disks or completeness. The third-order overcount includes repeated fits near the upper edge. No control_outcome returned.

## ONE-45 · Releasing the real part and changing the window

Use OPENBLAS_NUM_THREADS=1 python3 -B complex_fit.py. Start from the previous critical-line seeds and allow complex frequency t (real part of the inferred zero is 1/2−Im t). Over 7 to 99.5 at every fifth grid point perform five joint complex least-squares updates, magnitude capped at .03 each. At w=10 the second-order 29 estimates have maximum displacement .0056531 and maximum absolute ζ .025814. These estimates retain initialization and simple-amplitude assumptions. The 8- and 9-unit windows produced 49 and 33 candidates for each of the three records with large spurious residuals (complex_fit.txt). The line-restricted 10-unit fit is the cleaner finite readout on this dataset. This comparison identifies sensitivity to overlap, finite noise and window length. It supplies no asymptotic frequency guarantee.

# A moving frequency receiver and a growing census

## ONE-46 · One unmodulated stack reaches growing windows

Use L=log n and l=log L, T=L/l^4, K=ceil(L/l²), m=ceil(L/log T), for sufficiently large n. Take the dense signed stack of ONE-22 at depths m through m+2K−1. Fix 0<a<1, γ≥0, a+γ<σ<1. For rectangles in σ≤Re s≤1−1/L, |Im s|≤L^a whose boundary stays at distance ≥exp(−L/l²) from every zero, the integer count of ONE-37 is eventually exact **uniformly** even with up to n^{γ+o(1)} sign flips. The wider rectangles have perimeter polynomial in L. The regularization parameter is τ=n^γ. One stack serves all these rectangles.

Indeed the omitted terms at |Im ρ|>T contribute O(nT^{1−m})=O(T). The retained count with multiplicities is O(T log T)=O(L/l³)<K eventually. For boundary s and retained ρ,

    |z(s)−λ_ρ|=|s−ρ| / (|1+s| |1+ρ|).

The denominator contributes O(l) per node to the log inverse product. For all but O(l) nodes the numerator is at least one by the classical local zeta counting bound N(u+1)−N(u−1)=O(log(2+|u|)), using reflection for negative ordinates. Thus the total positive log inverse distance is O(L/l²+L/l)=o(L). The divided-difference bound in ONE-36 is uniform. The reciprocal c(s) costs at most polynomial in L since |1−2^(1−s)|≥2^(1/L)−1, and |z(s)|^{−m}≤n^{a+o(1)}. Therefore the integrated error is ≤n^{γ+a−σ+o(1)}. This uses the dense transfer and the zero counting estimate, with no hypothesis on the real parts inside the strip.

## ONE-47 · Modulate before averaging

Choose 0<a,b with a+b<1. Let Y=exp(L^a), d=exp(−L^b), T=L^u for any fixed 0<u<1−a−b, K=ceil(L^{a+u+v}) with 0<v<1−a−b−u, and m=ceil(L/log T). Allow 0≤γ<σ<1 and n^{γ+o(1)} flips. For any real |ω|≤Y+5 multiply the signed inputs i ε_i by exp(−iω log i), where the i before ω denotes the imaginary unit and the site index elsewhere is a positive integer. Round complex coordinates with error at most one each. Take componentwise floored averages for m through m+2K−1. Here and below one can use a fresh pass over the stored bits per shift.

Uniformly in these shifts the resulting samples are

    y_j = Σ_{|Im ρ−ω|≤T} M_ρ c(ρ) n^{ρ−iω} λ_ρ^{m+j} + n^{γ+o(1)} O(1),
    λ_ρ=1/(1+ρ−iω).

Proof. The unmodulated primitive F(x)=∫_0^x f(t)dt from ONE-22 is Σ M_ρ c(ρ)x^{1+ρ}/(1+ρ)+O(x), also for x<1 by absolute convergence. Partial integration against t^{−iω} gives the modulated primitive with denominator 1+ρ−iω and powers x^{1+ρ−iω}, plus O((1+|ω|)x). The lower endpoint vanishes. The series interchange is justified by Σ M|c|/|1+ρ|<∞. Also |1+ρ|/|1+ρ−iω|≤1+|ω|. Each further continuous average multiplies the terms by λ_ρ. Truncation beyond T therefore costs O((1+|ω|) n T^{1−m})=n^{o(1)}. The same derivative estimate as ONE-16 applies to averages after the first. In the first quadrature phase variation on each cell costs O(1+|ω|) after multiplying by the O(i) bound on the input. Summation by parts applied to the signed reconstruction error with partial sums O(i) costs O(1+|ω|) in the first average. Each flip costs at most two. This yields the stated bound. The argument applies also to the step-scaled signs of ONE-41 and ONE-42 with the corresponding constant per flip.

## ONE-48 · Uniform noisy local counts

For every axis-aligned rectangle inside

    σ≤Re s≤1−1/L,    |Im s−ω|≤3

at boundary distance ≥d/L^6 from the zeros, the following rule eventually gives the exact count, uniformly over the rectangles and shifts. Use ONE-36 with τ=n^γ and complex data. Replace z(s) by 1/(1+s−iω) and n^s by n^{s−iω} in the ONE-37 integral.

Indeed the local counting bound gives O((1+T)log(Y+T+10))=O(L^{a+u})<K retained nodes. Each has log inverse boundary distance in the z-plane at most L^b+O(log L). The total is O(L^{a+u+b})=o(L). Thus the interpolation bound is n^{o(1)}, also for the complex data because the proof uses ordinary transpose only for symmetry of D₀. The reciprocal of c costs O((1+Y)L)=n^{o(1)}, and |1+s−iω|^m=n^{o(1)}. The uniform error in the count is n^{γ−σ+o(1)}. The domain condition γ<σ is essential to this estimate.

For either moving-window theorem one can use a finite quadrature on each side. Partition edges into panels of length at most one eighth the smaller of the specified zero clearance and 1/L. On a disk twice the length of each panel around its midpoint the holomorphic comparison integrand is n^{O(1)} by the same bounds, with 1/L replaced by 1/(2L) in the right-edge margin. For ONE-46 its clearance is exp(−L/l²). For ONE-48 it is d/L^6. Truncate the Taylor series at degree ceil(L²). The geometric tail is negligible. Gauss–Legendre quadrature of order ceil(L²) integrates this polynomial exactly and the positive weights sum to panel length. Thus actual uniform node errors propagate only by total perimeter. This argument requires no derivatives of the fitted resolvent. The formulas concern exact arithmetic or evaluations accurate enough that total added error is o(1).

## ONE-49 · No supplied good contours are needed

Fix γ<1/2 and a,b as above. From the possibly damaged sign record one can reconstruct, with multiplicity, all upper zeros through a data-selected height H in [Y,Y+2], to bottleneck error O(d), eventually. Bottleneck error means there is a bijection matching every occurrence to an estimated point at that distance. It includes multiple and extremely close zeros. This uses the functional equation symmetry about 1/2 and the classical zero-free region Re ρ≤1−c/log(2+|Im ρ|) for an absolute c>0, so the line 1−1/L lies to the right of all zeros here by more than d. No numerical c is needed for the eventual result. Take σ strictly between γ and 1/2.

**Separate the bands.** Start at zero ordinate, which is clear since nontrivial zeros are nonreal with a fixed initial gap. For j=1 through ceil(Y), seek a horizontal cut h in [j,j+1/2]. Try ceil(L²) equally spaced candidates. To test each h use ceil(L²) thin rectangles, right edge 1−1/L, left edges equally spaced from σ to (σ+1/2)/2 and vertical extents h±r with r equally spaced from 2d to 4d. Use ω=j. Each nearby zero spoils at most a bounded number of trials by proximity within d/L^6 to one of the varying sides, since spacing is much larger. There are O(L^a) such zeros. A strict majority of trials is therefore valid. Accept a candidate if a strict majority return zero. If an upper zero is within d vertically of h, it or its reflection has real part ≥1/2, so all valid trials count at least one and the cut is rejected. At least one candidate is farther than 4d from every local zero since O(L^a)≪L² and the candidates are separated by more than 8d. That candidate passes. Use the first passing cut. The last supplies H.

**Recover a whole band.** Between successive cuts use ω equal to the lower integer band index. Make ceil(L²) grids as follows. At the center use a strip [1/2−r,1/2+r], r between d and 2d. To its right use consecutive cells of width d ending at 1−1/L, shortening the last as needed. Use horizontal subdivisions with first internal line at offset r above the lower cut, then spacing d until the upper cut. In each trial use one of the equally spaced r values, avoiding duplicate endpoints by using the half-open interval [d,2d). Count each cell by ONE-48, place that many points at its center, and include reflected copies of right cells only. Ignore empty cells. A good grid avoids all boundary collisions within d/L^6. For each zero, among the shifts modulo d, only O(1) make a vertical or horizontal boundary that close. The cuts are already safe. Thus all but O(L^a) grids are good in that band. Every good output has bottleneck error ≤5d. Bad grids need not return meaningful counts. Discard outputs with negative counts or more than L² points and treat them as failed votes.

Choose any output with more than half of all trials within bottleneck distance 10d, regarding unequal sizes as infinitely far apart. All good outputs qualify, and a chosen output is within 10d of at least one good output, hence within 15d of the actual multiset. This is a finite algorithm using bipartite matching. The estimates are uniform across all bands. Combining disjoint bands completes the argument. This is a mathematical construction. Enumerating these grids and computing all shifts has not been benchmarked.

In particular for every a<1 with a>0, resolution exp(−(log n)^b) is available whenever 0<b<1−a, even with n^{γ+o(1)} sign damage for any fixed γ<1/2. This concerns a growing census of actual arithmetic zeros. It does not require or establish that their real parts equal 1/2.

## ONE-50 · Polynomial heights with a fixed margin

A related channel reads zero counts at polynomial heights, allowing a fixed margin around the query. Choose any fixed γ<1/2 and any fixed width η in (0,1/100). There exists a>0 such that the following works uniformly in frequency |ω|≤n^a. Given a rectangle Q in 1/2≤Re s≤1 and |Im s−ω|≤1, the returned integer is between the true multiplicities in the rectangle shrunk and enlarged by η on each side. A shrink that empties the rectangle counts as zero. In particular one gets an exact count whenever no zero occupies the η boundary band. No unknown contour or zero location is needed. The channel permits n^{γ+o(1)} sign flips. The positive exponent a in this existence theorem can be small.

For this theorem change the source to the centered integer

    d_i^*=b(i)−floor(i/log54).

This retains |d_i^*|≤i, and uses the same ONE-22 sign rule. The choice removes the numerator zeros of c at the right edge of the strip. The primitive of (ψ(x)−x)/log54 has the ONE-47 expansion with c(s)=−1/(s log54) and no main term. Floor and unit-cell errors have the same bounds. This is a mathematical variant of the dense channel. The supplied sign files use the original shell source.

Set ε=(1/2−γ)/20. Take m=ceil(ε log n), T=exp(2/ε) fixed, K=ceil(log n). The local expansion about ω through 2K moments has error at most n^{γ+ε} for sufficiently large n provided a<ε/2. Indeed the discretization cost is O((1+|ω|)log n), including Abel transfer of the signed errors (add O(number of flips)), and the tail is O((1+|ω|) n T^{1−m}). The number r of retained nodes is ≤C_T(1+a log n) by local zero counting. Reduce a as needed so r<K eventually.

To avoid a fixed η crossing the detection margin when γ is near 1/2, in the construction use h=min(η,ε). Translate the rectangle by common horizontal and vertical increment t∈[−h/2,h/2]. The translated rectangles stay inside Re s≥1/2−ε and |Im s−ω|≤2. Consider the sum over retained nodes of log⁺(1/dist(ρ,boundary)). The average over translations is O_h(r) since for each of four lines and each node it suffices to integrate log⁺(1/|x−t|), uniformly bounded after division by h. The same conclusion holds for a finite grid of ceil(L³) equally spaced translations with the logarithm truncated at 10 log L. Indeed summing outward from the nearest grid point bounds the grid mean by the corresponding integral bound plus O(log L/L³). At most O(r) translations place any coordinate within L^(−10) of a side. Discard these in the argument, without asking the decoder to recognize them. Markov's inequality gives more than half of all translations with untruncated sum O_h(r), uniformly. On each such rectangle the divided difference estimate gives

    ||l|| ≤ exp(C_{T,h}(1+a log n)) ≤ n^ε

for sufficiently small a. This includes the uniformly bounded denominators converting s distances to z distances with |Im ρ−ω|≤T. The constants depend on γ and η, not the queried rectangle or n.

Use τ=n^{γ+2ε} in ONE-36. Perturbation norms are ≤τ eventually. The witness bound gives ||u||=O(n^ε), ||D₀u−b₀||=O(τ n^ε), so resolvent error is O(n^{γ+4ε}). The normalization costs at most O(n^{a+ε log 4−1/2+ε}), since |1+s−iω|≤4. The exponent of the product is strictly negative. Integrate as in ONE-48 with panels of length ≤L^(−10)/8. For a strict majority of translates the resulting rounded counts are exact. Every such count lies within the desired bracket, hence their median does too. Degenerate query rectangles can be handled by first expanding by η/4 and using the theorem with margin η/2.

This margin statement does not require the classical zero-free region used in ONE-49. It trades fine resolution for polynomial reach. It is a theorem about counts with boundary tolerance, not a claim of point localization at all polynomial heights.

# Signed arithmetic moments and spectral resolution

## ONE-51 · A quadratic test from positive integer data

Let A>1, q=A−1/2, s=1/2+q√(1−z), with the branch at z=0. Put

    F(z)=q² ξ′(s)/[(2s−1) ξ(s)] = Σ_{k≥0} μ_k z^k,
    ξ(s)=s(s−1)π^(−s/2) Γ(s/2) ζ(s)/2.

All derivatives in ξ′ are in s. Define the d by d matrix H_d=(μ_{i+j})_{0≤i,j<d}. Expansion at A gives the input formula

    F(z) = q²/[s(s−1)]
           + q [ψ₀(s/2)−log π]/[4√(1−z)]
           − q Σ_{n≥2} Λ(n)n^(−s)/[2√(1−z)].

Here ψ₀ is digamma. The last term uses the same prime-power events as SAMcalc's base-54 source before rounding. Its sign is subtraction. The three unsigned-by-convention arrays in ledger.py are called pole, arch and prime respectively.

For every real polynomial P of degree <d the corresponding quadratic form equals

    Q(P)=Σ_{Im ρ>0} M_ρ x_ρ P(x_ρ)^2,
    x_ρ=q²/[q²−(ρ−1/2)²].

Indeed the completed function is entire of order one and even about 1/2 by the classical functional equation. Its entire function of (s−1/2)² has order 1/2, hence genus-zero product with one factor per upper zero counted with multiplicity (Hadamard factorization). Logarithmic differentiation gives the formula. The sum converges absolutely by classical zero counting. The conjugate of each nonreal x occurs with the same multiplicity by reflection. On RH all x are positive and infinitely many are distinct, giving positive definiteness at every d.

More generally the limiting negative inertia is exactly the number of distinct upper zeros with real part greater than 1/2, possibly infinite. Each nonreal pair contributes one negative square over the reals, with multiplicity entering only as a positive weight. This bounds the inertia from above. For the reverse, fix finitely many nonreal pairs. Prescribe value i on one chosen node in each and −i on its conjugate, independently for each basis vector with the other values zero. These values can be approximated with arbitrarily small tail contributions. To see this, include every node of modulus ≥half the smallest selected modulus in a finite interpolation set. Multiply each cardinal polynomial at a selected x by (w/x)^k and add conjugate terms to produce real coefficients. On the remaining nodes the power decays uniformly like 2^(−k), and Σ M|x| is finite. The limiting form on these basis vectors is strictly negative since Re x>0. Restriction and continuity finish the argument. Thus all-order positivity is equivalent to ordinary RH. The independent all-order bound is open.

## ONE-52 · Why positivity of separate ledgers fails

Both the arch and prime forms have infinitely many positive and negative directions, unconditionally. For arch, set x(t)=q²/(q²+t²). Its form is the signed measure

    ∫_0^∞ x(t) P(x(t))² [Re ψ₀(1/4+it/2)−log π] dt/(2π).

For real z near zero this follows by the right-half-plane Poisson integral for ψ₀(1/4+w/2)−log π at w=q√(1−z), followed by expansion. Logarithmic growth justifies the Poisson integral (or the Cauchy kernel difference on a large semicircle). The measure is finite, negative near t=0 by the digamma series, positive for large t by Stirling. Approximating disjoint continuous bumps by real polynomials gives arbitrary positive and negative dimensions.

For prime use pole+arch−Q. The pole is a single positive atom at x₀=q²/[A(A−1)]>1. The Q nodes off the real line can be annihilated wherever needed. Here are details to justify simultaneous approximation. The compact set consisting of [0,x₀] and the nonreal nodes has connected complement (a slit plane minus isolated points accumulating only at the slit) and empty interior. Mergelyan polynomial approximation, symmetrized with conjugates, applies to continuous conjugation-compatible functions. Take arbitrarily many disjoint small t intervals strictly inside the arch positive region and avoiding real Q atoms, and do the same in the negative region. Such intervals exist since the ordinates form a discrete set. Use continuous bumps in those intervals, zero elsewhere including on every nonreal node. They are continuous on that compact set, since all off-real accumulation is at zero and each bump is supported away from zero in x. The pole and Q terms vanish in the limit and the arch signs persist. Both forms therefore have each sign infinitely often. Positivity at the completed level must use cancellation.

## ONE-53 · Certified finite test

Run python3 -B ledger.py. Outputs ledger.json (each pair of integers divided by 3^220 encloses a moment) and ledger.txt. This is an additional analytic instrument using SAMcalc's sieve_primes, native_log, native_pi, TernaryBall and BallMatrix.ldlt_certify. Neither the staged menu nor the calculator has a completed log-derivative moment operation. The computation uses A=32, N=1024 and 31 moments for dimension 16. The table records interval elimination without permutation.

| Form | Diagonal signs | Negative directions |
|---|---|---:|
| completed | ++++++++++++++++ | 0 |
| arch | ++-+++++++-+++++ | 2 |
| prime | +-+-+-+-+-+-+-++ | 7 |

The pole-only diagnostic stops at the second pivot enclosing zero. Its analytic rank is one. The independent built-in interval LDL call on the completed matrix returns True with no failed index. This establishes positive definiteness through dimension 16. It has not supplied a uniform argument.

**Enclosure details.** J=(1−z)^(−1/2) has coefficients binomial(2j,j)/4^j. W=1−√(1−z) has W′=J/2. Thus prime powers use n^(−A) exp(q log(n) W), generated by differentiation. On |z|=1/2, Re s≥1/2+q/√2>22. Since Λ(n)≤log n≤n, the normalized omitted term is bounded by 32 N^(−20) on the circle by integral comparison. Cauchy's estimate gives the padding 32·2^j N^(−20).

For ψ₀(16−v), v=qW/2, expand ψ₀(256−v) then subtract Σ_{i=16}^{255}1/(i−v). The large argument expansion is log x−1/(2x)−Σ_{k=1}^{32} B_{2k}/(2k x^{2k}), x=256−v. For each coefficient j the error is bounded by the absolute value of its last included Bernoulli term. Indeed Euler–Maclaurin for the Hurwitz zeta tail at order j+1 (finite part at one for j=0) has remainder bounded using |B_{64}({t})|≤|B_{64}| in the periodic integral. Integration of (256+t)^{−j−65} yields precisely |B_{64}| binomial(63+j,j)/(64·256^{64+j}). This also follows at j=0 by subtracting the pole before taking the limit. All power series substitutions have zero constant inner term, so truncating to the requested coefficients is exact before interval rounding. No control_outcome returned.

# Concentrating a negative direction by a mixture of intervals

## ONE-54 · Arcsine root design

Fix q>1/2 as in ONE-51. Scale the upper nodes to
w_ρ=T² x_ρ/q²=T²/(q²−(ρ−1/2)²), with x_ρ the moment coordinate and N=N(T) the number of upper zeros through height T with multiplicities. For fixed c>1 construct a real monic polynomial D with every node through cT as a root, including repetitions. The normalized counting measure of these roots (divide by N) converges to the image of du on (0,c] under w=u^(−2), by Riemann–von Mangoldt. There is no loss of mass at infinity since N(εT)/N→ε. Add real roots in [0,c^(−2)] by equal-mass quantiles of the image of

    φ(u) du,   φ(u)=1−√(1−c²/u²),  u>c,

using the integer part of N times its mass. Write μ for the combined limit, using φ=1 on (0,c]. Thus deg D/N→πc/2. Indeed u=r/cos θ with 0<r<c and 0<θ<π/2 transforms dr dθ into φ(u)du after integrating θ. At fixed r the image w=cos²θ/r² is the arcsine law on [0,r^(−2)] with mass π/2.

The logarithmic potential U(w)=∫log|w−v| dμ(v) is constant U₀=−(π/2)∫₀ᶜ log(4r²)dr on [0,c^(−2)]. For real w≥1,

    U(w)−U₀=π∫_{1/√w}^c acosh(r√w) dr ≥ π(c acosh c−√(c²−1))>0.

These formulas follow from the interval arcsine potential by averaging log|z−cos θ| on a circle, or factoring the corresponding quadratic on the unit circle. All endpoint logarithms are integrable.

## ONE-55 · Uniform gap despite clustering

Assume a right zero with 0<γ≤T and β−1/2≥δ, where 0<δ≤1/2 and log(1/δ)=o(T). At its node w take a circle of radius between δ/T⁵ and 2δ/T⁵. Since |Im w| is at least a constant times δ/T by the explicit formula for w and the classical lower bound on γ, this circle and its conjugate are disjoint and stay away from the real axis. Choose the radius avoiding every root by distance at least δ/[10T⁵(deg D+1)], by deleting intervals of forbidden radii. The same choice works on the conjugate circle. Then

    inf_circles log|D|/N ≥ U(1)−o(1),
    sup_{γ'>cT} log|D(w_{ρ′})|/N ≤ U₀+o(1).

Here are details for uniformity. For the upper bound the moving argument is within o(1) of [0,c^(−2)]. Large root logarithms are uniformly integrable asymptotically. In fact ordinates ≤εT contribute at most O(ε log(2/ε))+o(1) to the positive part after division by N, by the local bound O(log(t+2)) per unit interval and |w_ρ|≤C_q T²/γ². Truncate the logarithm from below, use weak convergence on compact sets along any converging argument subsequence, and remove the truncation. This gives the claimed limsup.

For the lower bound, any forced node within distance b≤1 of a circle point has ordinate within O_q,c(Tb+1) of the chosen ordinate. In fact for z=ρ−1/2 and z′=ρ′−1/2,

    |w−w′|=T² |z+z′| |z−z′| / |(q²−z²)(q²−z′²)| ≥ C_q,c |γ−γ′|/T

since the denominator is O_q((γ+γ′)^4) and |z+z′|≥γ+γ′. The added real roots stay separated for large T since the target either escapes to infinity or has subsequential limit in [1,∞). Thus the count within b for small b is O((Tb+1)log T). Integrate this bound against db/b down to the excluded radius. The normalized loss in cutting the logarithm off below log ε is O(ε)+O((log T+log(1/δ))/T). This tends to zero as T increases then ε decreases. For a bounded subsequence of target nodes, truncate the positive part too and use weak convergence. For escaping targets the truncated positive contribution can be made arbitrarily large on any fixed compact set of positive limiting mass. This gives the liminf, also uniformly in the choice of right zero.

## ONE-56 · The polynomial witness

For every fixed C>π/2 choose c>1 with πc/2<C. Let Γ be the two positively oriented circles, and f be i on one and −i on the other. Form the real polynomial

    B(v)=(1/(2πi)) ∮_Γ f(z) (D(z)−D(v))/((z−v)D(z)) dz.

Reality follows by conjugation and reversal of orientation. It has degree less than deg D. At forced roots inside either circle its value is the indicated constant, and at all other forced roots it vanishes by Cauchy's formula. At high nodes the integral of f(z)/(z−v) vanishes, and the remaining term is exponentially small in N by ONE-55 and fixed separation from the circles. For the ONE-51 quadratic form use the test polynomial B(T²x/q²). Forced roots give a negative sum of real parts of x_ρ, of magnitude at least a constant times T^(−2). The high terms are exponentially small by Σ|x_ρ|<∞. Hence a negative direction exists in dimension ⌈C N(T)⌉ for all sufficiently large T whenever such a zero exists. No lower bound on distances between different zeros was used. This is a moment-dimension bound with no finite roundoff guarantee.

## ONE-57 · Continuum strategy lower bound

For ideal real roots (T/γ)² through cT, with one target omitted, require |B(1)|>max_{[0,c^(−2)]}|B|. The Green function of the complement of this interval with pole at infinity at w=1 is 2 acosh c. The maximum principle, subtracting the Green contributions of the forced roots, gives

    log(|B(1)|/‖B‖) ≤ 2 deg B acosh c − Σ_{γ<cT} G(1,(T/γ)²)

with the omitted target removed. This follows by subtracting deg B times the infinity Green function and adding the forced finite-pole Green functions to log|B|. The resulting subharmonic function has removable upper singularities and boundary values ≤log‖B‖. A forced root at 1 makes the separation impossible.

The normalized sum has liminf at least ∫₀ᶜ G(1,u^(−2))du by bounded truncation from above and the ordinate law. To evaluate, write a=acosh c, b=acosh(c/u). The exterior disk map sends the two points to exp(2a), exp(2b). Thus G=log|sinh(a+b)/sinh(a−b)|. Integrate with u=c sech b, using integration by parts on both sides of a. The logarithmic boundary terms at the cut cancel in the limit. The result is

    c sinh(2a) PV∫₀^∞ sech b db/(sinh²a−sinh²b)
       = c sinh(2a) PV∫₀^∞ dt/[(1+t²)(sinh²a−t²)]
       = π√(c²−1),

using t=sinh b and partial fractions, since PV∫₀^∞dt/(sinh²a−t²)=0. Hence the degree ratio has liminf at least π√(c²−1)/(2 acosh c)≥π/2. This lower bound is for the real continuum suppression strategy with forced roots. It does not restrict every possible arithmetic observer.

# Measuring the zero boundary by negative arithmetic energy

## ONE-58 · Conditioning at a fixed center

Use Q_q, H_d, x_q=x_ρ of POSITIVITY.md, with fixed q>1/2. On RH the smallest eigenvalue satisfies

    log λ_min(H_d) = −4d log d + O_q(d log log d).

For the upper bound use a monic polynomial vanishing at the first d−1 points ordered by height with repetition. Beyond these nodes each difference has magnitude at most the earlier node. Since the jth ordinate is ≫j/log(2j), the squared product is ≤exp(−4d log d+O(d log log d)). The coefficient norm is at least one and total mass finite. For the lower bound the interval [D d,2D d] contains ≥d ordinates separated by one for sufficiently large fixed D and all large d. Indeed it contains ≫D d log d occurrences, and each greedy choice removes only O(log d) occurrences by the local count. On RH their x values are ≍d^(−2), with gap ≥c_q d^(−3) per consecutive index by differentiation. In cardinal interpolation the jth denominator has modulus ≥(c_q/d³)^(d−1) (j−1)!(d−j)!, whereas the numerator coefficient one-norm is bounded by (1+O(d^−2))^d. Thus unit Euclidean coefficient norm forces a sampled value of magnitude ≥exp(−2d log d−O(d)). Its mass gives the lower bound.

This explains the precision cost of a direct test. For q=d/f, f→∞ with q→∞ the same lower argument gives exp(−4d log f−O(d)) since the selected x values scale as f^(−2) and the consecutive gap as 1/(d f²). The next basis changes the question to an ordinary eigenvalue with a macroscopic signal on failure of RH.

## ONE-59 · A polynomial for changing scale

Let q→∞, fix q₀=1 and put x=x_q, R=x_1. Write C_j(x)=T_j(2x−1) for the shifted Chebyshev polynomial. Then

    a=1−1/q²,   R(x)=x/[q²(1−ax)],
    U(x)=R(x) [1−C_m(x)/C_m(1/a)],    m=ceil(q).

U is a polynomial of degree m, since the bracket vanishes at the denominator root. It is determined by the two scales only. For 0≤x≤1 one has 0≤U≤2R≤2. At an actual zero put t=Im ρ−i(Re ρ−1/2), so x=q²/(q²+t²). The elementary Cayley identity

    C_j(x) = (v^j+v^(−j))/2,     v=(q+it)/(q−it)

gives |C_j(x)|≤exp(2j atanh(|Re ρ−1/2|/q)). The denominator is cosh(2m atanh(1/q)), hence

    |1−U(x)/R(x)| ≤ 2 exp(−2m[atanh(1/q)−atanh(1/(2q))]).

More generally any degree m works, giving arbitrarily accurate relative transport as m/q→∞. For m=ceil q the bound is ≤2/e<1, sufficient to keep U away from zero at every fixed node. Uniformly |U|≤2|R|. This scale change holds whether or not RH holds.

For use as a separating coordinate choose a second polynomial V defined by the same rule with m replaced by m'=ceil(Bq) for a fixed B≥1. The constant B can be chosen after fixing any finite list of distinct nodes so their V values are separated, and nonreal targets stay off the real axis, uniformly for all sufficiently large q. This follows directly from the relative estimate and the distinctness of R on upper zeros. The V used to construct a witness need not be known to the measurement.

## ONE-60 · Exact spectral growth law

Define a d by d real symmetric matrix directly from the arithmetic moments by

    G_{ij}=Q_q(U C_i,U C_j)/d,     0≤i,j<d,

where Q_q(P,S) is the bilinear form obtained by replacing P² by PS. No zeros enter its coefficients or its input. Let D=max(0,−λ_min(G)). For every sequence with q→∞ and f=d/q→∞, however slowly,

    lim log(1+D)/f = 4(Θ−1/2).

On RH every G is positive semidefinite for q>1. In particular eventual positivity along any unbounded such sequence would imply ordinary RH. The proof of the growth law uses the unconditional product formula, the zero-free boundaries of the strip, and no tensor estimates.

**Upper bound.** Write Δ=Θ−1/2. Since Σ M|R|²<∞, summing rank-one operator norms and using ONE-59 bounds the full operator norm by

    4 Σ M|R|² exp(4d atanh(Δ/q)).

The dimension cancels. This yields the claimed upper exponent and settles Δ=0.

**Lower bound.** Fix an upper target with h=Re ρ_*−1/2>0. Choose 0<ε<1/4 and k=floor(ε f), eventually positive. The following construction uses a fixed integer B for separation and a power of U for suppressing distant nodes. The distinction avoids any dependence of the suppression degree on the separation constant.

There is a constant c_*∈(0,1) independent of ε such that |U_*|/2≥c_* by ONE-59. Choose a fixed height H above the target so that for every higher node |U|/2≤|R|≤r_H, with 2ε log r_H+4Δ<4(1−ε)h+2ε log c_*−1. This is possible since R tends uniformly to zero. For the finitely many nodes through H choose B as in ONE-59. Let P be the real polynomial in V that vanishes at all these distinct node values except the target and its conjugate, using a monic linear factor for each unwanted node. Its coefficients may depend on q. They are bounded, its degree fixed, and its target value is bounded away from zero. Its supremum on every V value and on [0,2] is bounded uniformly since V values stay bounded.

Construct the real polynomial

    S(x)=(U(x)/2)^k P(V(x)) (b₀+b₁ V(x)) C_j(x),

where j=d−1−km−(deg P+1)m′, so j/d→1−ε and deg S≤d−1. At the target, choose real b₀,b₁ so b₀+b₁V_* has modulus one and rotates x_*[U_* S(x_*)]² to the negative real axis. These coefficients are bounded uniformly since |Im V_*| is bounded away from zero. The magnitude of C_j at the target is exp((2h(1−ε)+o(1))f) since log |v_*|=2h/q+O_*(q^−3) and the larger exponential dominates its reciprocal. Therefore the conjugate pair contributes a negative value to Q_q(US) with magnitude at least

    exp([4h(1−ε)+2ε log c_*+o(1)] f).

Other low nodes vanish. The total absolute high tail is O_{H,B}(r_H^{2k} exp(4d atanh(Δ/q))) using Σ M|R|²<∞. It is exponentially smaller. This comparison works even for a spectral supremum not attained by any zero.

Finally expand S=Σ b'_i C_i. Chebyshev orthogonality and k≥1 give

    Σ |b'_i|² ≤ C_{H,B} ∫₀^π R(cos²(θ/2))² dθ = O_{H,B}(1/q).

Indeed R=1/(1+q² tan²(θ/2)) there and the remaining factors of S are bounded. Thus the Rayleigh quotient of G incurs a denominator d Σ|b'_i|²=O(f). Since log f=o(f), the lower exponent is at least 4h(1−ε)+2ε log c_*. First let ε decrease to zero for the fixed target, then take the supremum over targets. This gives the exact limit.

## ONE-61 · Finite arithmetic replacement

For definiteness choose q an integer ≥4, f=d/q≥2 and N=ceil(exp(100f)). Truncate only the prime-power term of ONE-51 through N, leaving arch and pole unchanged. The resulting matrix yields the same limit in ONE-60.

On |z|=1/2, Re s≥1/2+q/√2. For q≥8 the discarded raw generating function is O(q N^(−q/2)) using log t≤t and integral comparison. Each discarded moment of order j is therefore O(q 2^j N^(−q/2)). To bound the coefficients, ||C_j||₁≤7^j by the Chebyshev recurrence and ||2x−1||₁=3. Expanding 1/(1−ax) geometrically through degree m gives ||U||₁≤2(m+1)7^m. Consequently errors in G have operator norm bounded by

    O(q (m+1)² 14^{2(d+m)} N^(−q/2)),

exponentially small in d as q,d→∞ under these hypotheses. This is an existence bound, with deliberately loose constants. It supplies a finite prime workload depending on f alone. A bounded negative part in this computation along an unbounded sequence would suffice for RH. No independent bound of that strength is yet derived.

## ONE-67 · The entire ordered sequence of negative rates

List the displacements h=β−1/2 of distinct right-of-line upper zeros using order statistics h_j=sup of the smallest displacement in a j-element set, with empty supremum zero. This definition includes an unattained upper edge. Let D_j be the jth largest magnitude among negative eigenvalues, padded by zeros. For each fixed j the limit in ONE-60 becomes 4h_j for D_j. The analogous positive eigenvalue statement with log(1+value) also holds.

Indeed above h_j+η there are at most j−1 such pairs. Their sum contributes at most j−1 negative and at most j−1 positive directions. On the complement use the operator bound from ONE-60 with h_j+η and the min-max principle. For the lower bound choose j targets with positive displacements arbitrarily close to or exceeding h_j−η when h_j>0. Use the same high cutoff, B and small ε for all, annihilating each other's values exactly through their separate P polynomials. All non-tail forms on the span are diagonal with chosen signs. The high tail is uniformly negligible for the sum by Cauchy–Schwarz with j fixed. The coefficient norm bound for arbitrary linear combinations gains at most a factor j. Thus the whole j-dimensional subspace has quotient of the chosen sign at the promised exponential scale. Let ε and η tend to zero. Repeated equal positive rates do not require any phase hypothesis.

## ONE-68 · A scale weight that resolves hidden pairs

A different exact construction uses the two arithmetic centers q and 1 together. Write w=t², t=Im ρ−i(Re ρ−1/2), x=q²/(q²+w), R=1/(1+w). Take integers f→∞, q=f², d=f³, fixed α>0, k=1+floor(α f). Define the real symmetric d by d matrix

    S_{ij}=(1/d) Σ_upper M_ρ x R^{2k} C_i(x) C_j(x),  0≤i,j<d.

**How to compute without zeros.** The rational function x R^{2k} C_i(x) C_j(x) vanishes at infinity and has poles only at −1 and −q². Its unique partial fractions are a finite linear combination of R^l (l=1,...,2k) and x^l (l=1,...,i+j+1). The sums of these powers are exactly the moments of ONE-51 at the two centers, coefficients at index l−1. Thus the definition above is an identity for a matrix defined by arithmetic at 3/2 and 1/2+f², both to the right of absolute convergence. It need not be evaluated by finite differences between nearly equal nodes.

Give each distinct right-hand upper zero z=ρ−1/2=h+i t₀ the score

    g=4h+2α log |1/(1−z²)|.

Only finitely many are positive since h<1/2 and |R| decays quadratically. Eventually the number of eigenvalues below −1 equals the number of positive scores, with one per distinct right-hand upper zero. The number above +1 is the same. The logarithms of their magnitudes divided by f tend to the sorted positive scores on either side. This includes every growing pair even if another pair dominates at every slope. At any fixed f, without an asymptotic limit, RH implies S is positive semidefinite.

**Proof.** The term for z pairs with the upper zero of displacement −h. The latter node is its conjugate in w. Use the representative z and its conjugate in exponent coordinates, taking advantage of evenness. The column C_i(x)=(v^i+v^(−i))/2 has v=(q+z)/(q−z). Put

    B_{iz}=C_i(x) v^(−d)/√q.

For a fixed finite set of positive h and their conjugate exponents the Hermitian Gram matrix B* B tends to

    J_{uv}=1/[8(conj(u)+v)].

Indeed the forward geometric sum gives 1/[4q(conj(v_u) v_v−1)] times a factor tending to one. Terms containing reversed powers vanish after normalization since f→∞. This Cauchy matrix is strictly positive definite by the integral Gram representation of distinct decaying exponentials. Thus the real and imaginary column pairs are uniformly independent. The corresponding part of S is B diag(a_z) B^T with

    a_z=M_ρ x R^{2k} v^{2d}/f.

For each fixed z, log v=2z/q+O_z(q^(−3)), hence |a_z|=(1+o(1)) M_ρ |R|^{2k} exp(4hf)/f. The singular values of the sum over the positive-score set compare uniformly to these amplitudes by the left inverse argument of ONE-17. To see the signed ordering, at any exponent threshold separating groups, truncate to the larger scores. Its real inertia is balanced by the conjugate blocks. Its least nonzero singular value dominates the omitted operator norm. This counts signs at every such threshold.

For completeness, finitely many fixed off-line pairs with nonpositive scores contribute o(1), including ties at zero by the factor 1/f. All critical terms have norm bounded by Σ M|R|^{2k}, tending to zero since the first ordinate exceeds 14. The high tail has norm bounded by exp((2+o(1)) f) Σ_high M |R|^{2k} by ONE-59. For fixed α it tends to zero exponentially by taking the cutoff large enough and factoring out the summable |R|². This establishes both unit thresholds.

## ONE-69 · Multiplicities from paired eigenvalue products

Reading the score functions as α varies recovers h from the intercept, and the ordinate from the slope. In detail |1−z²|²=(1−h²+t₀²)²+4h²t₀² is strictly increasing in positive t₀. Distinct affine functions therefore cannot coincide identically. On any compact positive α-range only finitely many can be positive. Each pair appears in an open segment of strict score ordering somewhere (choose small positive α). The slopes and intercepts are thus determined by limits at rational parameters.

Take any strict top r positive scores, and include their conjugates for 2r columns. Write Π_r for the product of the 2r largest absolute eigenvalues. Then

    Π_r / [det J_r · ∏_{top r} ( |R|^{2k} exp(4hf)/f )² ] → ∏_{top r} M_ρ².

For the truncated matrix the product of nonzero singular values is exactly det(B*B) times the product of absolute amplitudes, by thin QR on B and transpose on the right. The discarded norm is exponentially smaller than the smallest retained singular value, so all relative changes tend to zero. Use ONE-68 for the limits. Ratios of successive limits recover every integer multiplicity. The theorem uses sequentially determined limiting coordinates in the normalizer. Replacing them by finite approximations requires errors o(1/f) there. This complementary two-center route only reads off-line pairs. It does not assume any such pair exists.

# Actual moment ledger and displacement controls

## ONE-70 · An independent interval computation

Run python3 -B ledger.py then python3 -B transport.py with samcalc_v3_4.py. The new calculation uses 480-trit intervals, q=63/2 and 95 consecutive completed moments (transport.json, transport.txt). Their largest interval width is below 1.48·10^−110. All 31 common moments intersect the direct prime-power enclosures of ONE-53. This second method computes the log derivative from ordinary integers using Euler–Maclaurin summation. It requires no zero coordinates.

Keep the arch and pole terms of POSITIVITY.md with 128 Bernoulli corrections at the same digamma endpoint 256. Write y=32−s. For Z(y)=ζ(32−y), use the first 511 powers and the tail at N=512 given by

    N^(−s) [N/(s−1)+1/2+Σ_{k=1}^{128} B_{2k}(s)_{2k−1}/((2k)! N^{2k−1})].

Here (s)_j is rising. On |y|=8, Re s≥24, |s|≤40. The periodic Bernoulli remainder satisfies

    |error| ≤ 4 N [400/(6N)]^256.

Indeed |(s)_256|≤400^256, sup|B_256({t})|/256!≤4/(2π)^256 and the remaining integral of t^(−Re s−256) from N is ≤N^(1−256). Cauchy's estimate divides the bound by 8^j for coefficient j. Expand powers with SAMcalc native_log. Compute Z′(y)/Z(y) by formal division using a reciprocal with nonzero constant. This equals −ζ′(s)/ζ(s). Substitute y=q(1−√(1−z)) and combine with the other terms as in ONE-51. Coefficients to degree 95 before differentiation suffice for 95 output entries. The interval enclosure uses the standard Bernoulli remainder and outward elementary operations throughout.

**Implementation history.** transport_initial.py sent rational coefficients directly to convolve after computing the moments. The 3.4 interface expects TernaryBall arrays and raised ValueError (transport_initial.txt, ONE-71). transport.py converts both vectors to balls, preserving all rounding bounds. At d=16 the resulting G of ONE-60 has G₀₀ in [0.000001779252402569976876,0.000001779252402569976877] and certifies positive definite. The final pivot is about 4.45418·10^−15. This small ratio d/q tests the finite formula separately from the growth regime.

## ONE-72 · Actual and modified ledgers

Run python3 -B injection.py. BallMatrix.ldlt_certify certifies the actual H_d positive definite at d=16,24,32,40,48 and hence every leading size through 48. This is an arithmetic interval computation at center 32. For controls add 2 Re(x^{j+1}) to each moment μ_j, with x=q²/[q²−(h+it)²], via GaussianRational. This inserts two upper nodes reflected about the critical line (a double hit for h=0). It is a synthetic change to the actual moment ledger, not a recalculation of any true zero.

| height | h=1/4 | h=1/100 | h=10^−4 | h=10^−8 | h=10^−12 |
|---:|---:|---:|---:|---:|---:|
|2|10|12|15|20|24|
|10|10|13|16|20|24|
|14|8|16|19|23|27|
|15|13|15|18|23|27|
|16|12|15|18|23|27|
|20|14|17|20|25|29|
|30|16|22|25|30|34|
|50|27|34|38|43|48|
|80|>48|>48|>48|>48|>48|
|100|>48|>48|>48|>48|>48|

Entries are first certified negative pivot dimensions. An entry >48 means the modified matrix remained positive definite through dimension 48. All h=0 controls also remained positive. The program distinguishes an interval crossing zero from a strictly negative upper endpoint. No unresolved signs occurred (injection.txt). No control_outcome returned.

## ONE-73 · Exact sensitivity at a fixed location

Assume the unmodified background satisfies RH. Fix q>1/2 and t>0. For an added pair at t let h_d be the infimum over h in (0,1/2) giving a negative direction in the d-dimensional test. Then for all sufficiently large d this set is nonempty and

    log h_d = −2d log d + O_{q,t}(d log log d).

No simplicity or gap bound on the zeros is used. This is a conditional statement about synthetic perturbations of a positive background, independent of how the particular examples in the table were chosen.

For the lower bound the perturbation at h=0 is positive semidefinite. Every entry varies by O_{q,t}(h²) uniformly in d for h small. Indeed |x| is bounded strictly below one in a fixed complex neighborhood of h=0 for t>0. Use the second derivative bound and the even real part for real h. The perturbation norm is O(dh²). Apply the lower estimate in ONE-58.

For the opposite direction list distinct actual nodes in decreasing order and choose the first d−2 excluding x₀=q²/(q²+t²) if present. Use

    P(w)=(w−x₀) ∏_{selected u}(w−u).

At unselected nodes other than x₀, all factors in the product have absolute value ≤u for the corresponding selected u. Total background energy is at most exp(−4d log d+O(d log log d)) by the upper argument of ONE-58, since passing from occurrences to distinct nodes only decreases the jth size. At the added pair the quantity 2 Re[x(h)P(x(h))²] is negative of magnitude at least h² exp(−O_{q,t}(d)) for h=o(1/d). Indeed x′(0) is nonzero purely imaginary, the remaining factors are real at x₀ with distances uniformly bounded below by discreteness, and their relative product change is O(dh). Choose h=exp(−2d log d+C d log log d) with C sufficiently large. Then the negative term dominates. This also handles insertion at an existing ordinate.

# A single trit as a spectral probe

## ONE-76 · Lifting the work register

Set C_k(x)=T_k(2x−1), where T_k(cos θ)=cos(kθ), and lift a trit word m of length n to

    P_m(x)=Σ_{j=0}^{n−1} m_j C_{n−1−j}(x).

At x=2/3 the value 3^(n−1)P_m(x) is exactly SAMcalc WorkRegister.work_integer(m). Indeed 3^k C_k(2/3) starts 1,1 and obeys c_{k+2}=2c_{k+1}−9c_k as in ../../reading/13_SAM_Native_Arithmetic_Foundations_20261226_rev5.tex, From orientation to switch work. This retains the entire lag dependence before setting the physical cosine. For (1,1,−1,0) the polynomial is 1+8x−40x²+32x³, giving −53. Evaluation at any one coordinate discards polynomial data unless the alphabet and code are specified. The arithmetic extension here asks for the moment of the square, Q_q(P_m). This additional operation uses the completed moments of ONE-51. It is not an interpretation of a measured switch cost away from x=2/3.

## ONE-77 · One pulse at a fixed center

The word (1,0,...,0) with j zeros gives C_j. Write E_j=Q_q(C_j). For any fixed q>1/2 ordinary RH is equivalent to each separate condition below.

1. E_j≥0 for every j≥0.
2. E_j≤μ₀ for every j≥0.

On RH the positive measure is supported on [0,1], giving both bounds. Off RH, for each right upper exponent z=h+it with h>0 put v=(q+z)/(q−z). Then |v|>1, and |v|→1 at high ordinate. By the Cayley identity a reflected pair contributes

    2 Re [ x (2+v^{2j}+v^{−2j})/4 ]

times multiplicity. Critical nodes have bounded contribution. A nonempty finite group attains the maximum R of |v|² with a strict gap to all other moduli. Divide by R^j. The leading part is a nonzero real trigonometric sum in j and the rest tends to zero by summability. No frequency is constant since v is not real. Coincident frequencies cannot cancel because their coefficients, including conjugates, have positive real parts. The sum has mean zero and positive mean square by finite geometric summation. Consequently positive and negative values bounded away from zero each occur with positive lower density (boundedness and the two means imply this). This gives unbounded excursions of both signs. This implication uses only the diagonal pulse tests, despite their much lower sensitivity at some finite dimensions.

## ONE-78 · Contiguous pulses suffice at slowly moving scales

Use f=d/q→∞ with q→∞, the polynomial U from ONE-59, and consider the maximum absolute value of Q_q(U P_m) over length d trit words with one contiguous run of +1 and zeros elsewhere, divided by d². Its log after adding one, divided by f, tends to 4Δ with Δ=Θ−1/2. The same law holds over all length d trit words.

The upper estimate follows immediately from ONE-60 and the coefficient norm ≤√d. For the lower use its witness S=Σ b'_j C_j. The bound |S|≤C R on [0,1] gives

    ∫₀^π |(1−e^{iθ}) S(cos²(θ/2))|² dθ = O(q^−3)

by scaling θ by q and using R=1/(1+q² tan²(θ/2)). Fourier orthogonality bounds the squared first differences of the even exponential coefficient sequence by O(q^−3). The exceptional factor of two in converting the constant term back to the cosine basis costs O(1/q) in variation by integrating |S|. Hence b' has total variation O(√f/q), including its jump to zero at the end. Express S as a linear combination of prefixes Σ_{i=0}^j C_i with that coefficient one-norm. The bilinear form between any two such prefixes is half the sum of their squared forms minus the squared form of their difference. All three words are contiguous pulses. Thus the maximum before division by d² dominates |Q_q(US)| times a constant times q²/f. The additional loss after normalization is only O(f³) as a factor. ONE-60 now gives the lower exponent.

## ONE-79 · Even one pulse suffices at every late scale

For any fixed 0<θ<1 consider indices θd≤j<d. Use E'_j=Q_q(U C_j) with the same q,d limits. For either sign, independently,

    log(1+max_j (±E'_j)_+)/f → 4Δ.

The same statement holds for the raw E_j if log d=o(f), e.g. q=√d. This improvement removes both the word search and a matrix diagonalization.

**Upper estimate.** For U use Σ M|x U²|=O(1). For the raw case Σ M|x|=O(q log(2q)) by splitting the ordinary zero counting estimate into dyadic intervals at q. The Cayley bound gives the upper exponent in either case. If Δ=0 this already suffices.

**Lower estimate.** Fix one right upper target z_*=h_*+it_* with h_*>0. Write the signed sequence as bounded terms plus growing conjugate waves using ONE-77, with coefficient x U² or x. Their absolute coefficient sums are exp(o(f)) under the respective assumptions. At the fixed target the coefficient magnitude stays bounded away from zero. As a function of backward lag l from d−1, each growing wave is multiplied by w^l with w=v^−2, |w|≤1. Positive averages of lags cannot exceed the maximum on their support.

Let M=ceil q and P(w)=(1+w+...+w^{M−1})/M. At the target P tends to (1−exp(−4z_*))/(4z_*)≠0. For t≤Cq, t>0,

    |P(w)|≤2/(M|1−w|)≤C₁(C)/t,

using 1−w=4qz/(q+z)². For t>Cq use log |v|≤2qh/[(q−h)²+t²], so the full growth exponent there is at most 4Δ/C². Choose C sufficiently large for this to be <h_*. For 0<ε<1−θ sufficiently small raise P to the k=floor(εf) power. This uses ≤(ε+o(1))d lags and reduces the target exponent only by O_*(ε). Take a fixed H sufficiently large, depending on ε,C and the target, so that 4Δ+ε log(C₁/H)<h_*. All modes H<t≤Cq are then negligible at the target scale.

**Positive annihilation of the remaining rivals.** For each unwanted right upper node z with t≤H choose a real b>0 such that cos(4bt)<0 and exp(−4bz_*) differs from exp(−4bz) and its conjugate. The open intervals for b lose at most discrete sets. Put p=floor(bq). Apply the lag polynomial

    (X^p−w^p)(X^p−conj(w)^p) / |1−w^p|².

Its coefficients are nonnegative for large q since Re(w^p)→exp(−4bh) cos(4bt)<0. They sum to one. It kills this rival pair exactly and its target factor tends to a nonzero constant. The fixed finite product costs O(q)=o(d) lags. Critical and reversed waves remain bounded by their absolute coefficient sums. A related positive annihilation appears in ../FOUR/outbox.jsonl records 15 and 23–25. Here the nodes depend on q.

Lastly shift the entire lag distribution by a nonnegative integer O_*(q) to set either wanted sign of the target pair with cosine magnitude ≥1/2. The argument increment is −4t_*/q+O_*(q^−3), and the magnitude cost is bounded below by a positive constant over one rotation. The support still fits in the late interval. Therefore its signed average has lower exponent at least 4h_*−O_*(ε). Let ε decrease and take the supremum. The argument isolates a fixed zero at a time without assuming existence of a rightmost one.

## ONE-80 · Finite pulse comparison

Run python3 -B work.py after transport.py. It checks all 3279 nonempty trit words through length seven against WorkRegister.work_integer and uses 3.4 hankel_matvec with the 95 enclosed moments for j=0 through 47. The actual ledger gives 0<E_j<μ₀ for every j=1,...,47. With the synthetic pair at height 2 and displacement 1/4 from ONE-72, all those same strict inequalities still hold, even though the full matrix sees a negative pivot at dimension ten. With exaggerated displacement 3/2 (outside the zeta strip, a sensitivity control), indices 32 through 43 are negative and fourteen indices exceed the zeroth moment. See work.txt. No control_outcome returned.

# What the returned phase counts

This route connects the completed arithmetic moments with the graph measurement in ../THREE/pulse.md. Put w=s−1/2, F(w)=ξ′(1/2+w)/ξ(1/2+w). Let z=(w−b)/(w+b) with b>1/2 real. We use the classical functional equation and order-one product as in ONE-51. Write λ=ρ−1/2, including both signs of the ordinate. Multiplicities M_λ are positive integers. Throughout, poles that cancel are removed before counting.

## ONE-81 · Equality of three counts

Fix any t>0. Let G=(1−tF)/(1+tF). The following three quantities agree, allowing infinity.

1. The number of distinct λ in Re w>0.
2. The number of poles of G there, counted with multiplicity, equivalently zeros of ξ+tξ′ there after cancelling common zeros with ξ.
3. The maximum negative inertia of finite evaluations of (F(w)+conj F(v))/(w+conj v) in the right half-plane.

First expand the kernel. With the product grouped in ±λ pairs it is

    Σ_λ M_λ / [(w−λ)(conj v+λ)].

Grouping is unnecessary after the kernel subtraction because of absolute convergence. On the Hilbert space indexed by distinct λ this is the Gram form of the vectors (√M_λ/(w−λ))_λ with reflection J interchanging λ and −conj λ. They span densely even if a discrete set of w is excluded because a vector orthogonal to all would give an identically zero meromorphic function by continuation, with every component zero by residues. Convergence on compacta off poles follows by Cauchy–Schwarz and Σ M/(1+|λ|²)<∞. Each reflection pair contributes one negative dimension and each critical node a positive one. Approximation of any finite negative subspace gives the equality of 1 and 3.

**Factorization needed for the second equality.** In the disk let B₀ be the Blaschke product of simple zeros corresponding to all distinct right λ. It exists since 1−|z(λ)|²=4b Re λ/|λ+b|². The functions

    D_± = B₀ (1±tF)/(1+w)

belong to H^p for 1/2<p<1. To see this, expand F/(1+w) using

    1/[(w−λ)(1+w)] = [1/(w−λ)−1/(w+1)]/(1+λ).

Pair the last terms for ±λ. Their coefficients sum absolutely after pairing. For the first terms use 1/(w−λ)=(1−z)/[(b+λ)(z−z(λ))]. Right poles are cancelled by the matching Blaschke factors, turning the Cauchy denominators into 1−conj(z(λ))z up to a unit factor. For all other poles the same uniform H^p bound holds after factoring out z(λ). It follows by integrating |1−r exp(iθ)|^(−p) uniformly for r≤1. The weighted coefficient p-powers are summable, since M^p≤M and 2p>1. This gives H^p by subadditivity.

Use standard Hardy inner–outer factorization. The only possible singular inner support is z=1. Away from there the zero product extends across the circle (its only accumulation is at 1) and D_± extend meromorphically with at most isolated poles and zeros. Such points cannot carry singular inner mass because a point mass enforces exponential radial vanishing while the H^p outer factor has at most polynomial growth. At z=1, on the positive real w-axis,

    −log|B₀| = O(Σ_λ w/(w²+|Im λ|²))=O(log(2+w))

for large w by the zero counting estimate. Also F(w)∼(log w)/2 by Stirling and absolute convergence on the right. Neither D_± can therefore vanish exponentially there. Both have the same boundary modulus since F is purely imaginary on the critical axis. The outer factors cancel up to a unit constant. Thus G=I/B with coprime Blaschke factors (unit constants allowed), and the zeros of B count the poles in 2. At a pole of F both D_± are regular and nonzero.

The kernel (1−G(w)conj G(v))/(w+conj v) is congruent to the kernel in 3 by multiplication by √(2t)/(1+tF(w)). After clearing B it becomes K_I−K_B with K_J=(1−J(w)conj J(v))/(w+conj v). Each is positive semidefinite by the Hardy reproducing kernel for an inner function. A finite B gives rank at most its degree by the one-factor decomposition. For the reverse bound evaluate the cleared kernel at any finite collection of zeros of B, taking derivatives through one less than each multiplicity. Only −I(w)conj I(v)/(w+conj v) remains. It is strictly negative there because I is nonzero at those points and the usual Hardy evaluation and derivative functionals are independent by rational interpolation. These derivative matrices are limits of congruences of ordinary evaluation matrices by finite differences. This proves the lower bound even for infinitely many poles, and hence the count equality.

## ONE-82 · Exact graph cost and loss at zero gain

In disk coordinates take the minimum squared Hardy norm ||Q||²+||P||² with Q(0)=1 and P=tFQ. The finite variant uses coefficient equality through order d and counts only those coefficients. Its limit as d→∞ is

    E(t)=(1+tF(b))² / |B(0)|².

Indeed Q−P=G(Q+P), so Q+P is divisible in H² by B. Conversely any Q+P=BH gives Q−P=IH and analytic Q,P. The two squared norms sum to ||H||². The prescribed value at zero requires H(0)=(1+tF(b))/B(0). A constant is optimal. Here F(b)>0 by the paired expansion and b>1/2. Finite minima are increasing, bounded by the infinite minimum, and bounded minimizing pairs extended by zeros have a weakly converging subsequence satisfying every coefficient equation. Thus the limit is exact.

Jensen factorization applied to D_+ also yields

    log E(t)=−2 log|B₀(0)| + ∫ log(1+t² Y(u)²) dν_b(u),
    Y(u)=Im F(iu),     dν_b(u)=b du/[π(b²+u²)].

The factor 1/(1+w) is outer and cancels. In particular E(t)→|B₀(0)|^(−2) as t decreases to zero by dominated convergence (integrability at t=1 follows from H^p factorization). Setting t=0 before taking the infinite-depth limit instead gives one. The logarithmic jump is the total Green weight of distinct right zeros. The minimum equals (1+tF(b))² at any single fixed positive t iff RH, by ONE-81. This connects with THREE's graph and one-bit criterion.

## ONE-83 · Tail mass measures precisely the critical part

Under the probability ν_b the unconditional limit is

    lim_{R→∞} (π/2) R Pr(|Y|>R)
        = C_b = Σ_{Re λ=0} M_λ b/(b²+|Im λ|²).

For finitely many ± ordinate pairs, a pole on the axis contributes local singularity −M/(u−Im λ). Its two-sided tail measure is asymptotic to twice the local density times M/R. Off-axis terms are bounded there. To justify passage to the infinite series, reflect every right pole of the discarded tail to the left, retaining multiplicities and conjugates. The new tail function A has positive real part for Re w>0 and the same imaginary boundary values since the imaginary part of 1/(iu−h−it) is independent of the sign of h. Pairing conjugates gives convergence and A(b) real positive tending to zero as more ordinates are retained. The analytic function A/(R+A) is bounded by one. On the event |Im A|>R its real part is at least 1/2, by direct multiplication. Poisson averaging therefore bounds that event by 2A(b)/R. Comparing the original and truncated tails at thresholds (1±ε)R and then letting the cutoff and 1/ε increase proves the formula.

The defect F(b)−C_b is exactly the sum over off-axis nodes of M_λ(b−Re λ)/|b−λ|², strictly positive if any exist. Thus saturation of this tail constant alone is equivalent to ordinary RH. On RH the whole law is centered Cauchy of scale F(b), since exp(−aF) is bounded analytic for a>0 and its boundary average gives the characteristic function exp(−aF(b)). Use symmetry for negative a. The remaining step is an independent argument that the boundary tail reaches C_b=F(b).

A consequence of the tail law by layer integration is

    log E(t)=−2 log |B₀(0)| + 2t C_b + o(t),    t↓0.

Indeed integrate 2v/(1+v²) times Pr(|Y|>v/t), using the uniform 1/R tail bound above. The jump counts distinct off-axis positions, while the right derivative counts multiplicity on the line.

# A prime product between two powers of two

## ONE-62 · From the moving scale to a compact window

The limiting shape of ONE-59 at a fixed t and m/q→1 is (1−cos(2t)/cosh 2)/(1+t²), by the Cayley identity. Its Fourier transform is compactly supported. Replacing the repeated denominator by two different ones avoids factors of logarithmic distance in the prime weights. Choosing a dyadic support makes the remaining weights rational at integer locations.

Write L=log 4, a=1/2, b=3/2,

    U_c(t)=[1−cos(Lt)/cosh(Lc)]/(t²+c²),    H(t)=U_a(t)U_b(t).

These are entire after removing the singularities at ±ic. In the convention U(t)=∫g(u)e^(itu)du the inverse for U_c is

    g_c(u)=sinh(c(L−|u|))/(2c cosh(cL))   for |u|≤L, otherwise zero.

This follows by translating exp(−c|u|)/(2c) by 0,±L. Thus g=g_a*g_b is nonnegative and supported in [−2L,2L]. Expanding the cosine product and taking partial fractions gives

    g(u)=Σ_{j=−2}^2 w_j J(u+jL),
    325(w_{−2},...,w₂)=(16,−170,357,−170,16),
    J(u)=exp(−|u|/2)/2−exp(−3|u|/2)/6.

A preliminary equal-factor calculation U_1² instead gives the unshifted term (1+|u|)exp(−|u|)/4, leaving logarithms when sampled. The split above removes them. In both variants the pole terms at ±ic are removable. The present H has no zeros for |Im t|<1/2 since the cosine equation requires |Im t|=c.

For x≥16 define

    B(x)=(27/65) x log 2 − Σ_m Λ(m) √(x/m) g(log(x/m)).

Only x/16≤m≤16x enters. Then

    B(x)/√x = Σ_ρ M_ρ H((ρ−1/2)/i) x^(ρ−1/2)
               + Σ_{j≥1} H(i(2j+1/2)) x^(−2j−1/2).

Here the first sum is over distinct nontrivial zeros on both sides of the real axis, with multiplicity. To derive it, integrate −ζ′(s)/ζ(s) H((s−1/2)/i) x^(s−1/2) on Re s=2 with measure ds/(2πi). Absolute convergence and Fourier inversion give the prime sum divided by √x. Move left, taking residues at 1, the nontrivial zeros, and the negative even integers. The residue at 1 uses H(i/2)=(6 log 2/5)(9/26)=27 log 2/65. Standard log-derivative bounds on horizontal lines avoiding zeros (O(log² |t|) in any fixed strip along a sequence of heights) and fourth-power decay close each finite strip. On vertical lines Re s=−(2j+1), the functional equation gives O(log(2+j+|Im s|)) for the log derivative. Growth of H is at most a constant times 16^(1/2−Re s)/(1+|s|)^4 there for j large. Thus the far integral vanishes even at x=16. This is the classical explicit formula applied with a compact kernel. Both series converge absolutely in the indicated range.

## ONE-63 · Integer procedure and equivalence

For each integer k≥8 set n=k², M=66560, G=256n. For a prime power m=p^h in [n/16,16n], compute

    r_m = Σ_{j=−2}^2 (w_j/6) min(2^(−j), 2^j n/m)
                         · [3−min(m/(4^j n),4^j n/m)].

This equals √(n/m) g(log(n/m)) and is nonnegative. Visit primes p≤16n in increasing order. Start carry G/2. Add Σ_{h} floor(MG r_{p^h}) to the carry, using only the specified shell. The quotient on division by G is e_p and the remainder becomes the next carry. Define

    P_k=∏ p^{e_p},      C_k=27648 k²,     W_k=65k.

Each assertion below is individually equivalent to ordinary RH.

1. P_k < 2^(C_k+W_k) for every integer k≥8.
2. P_k > 2^(C_k−W_k) for every integer k≥8.
3. Both inequalities for all sufficiently large k.

The computation uses only rational operations, floor, prime powers and integer comparison. In particular no transcendental constants are inputs to P_k.

**Conversion cost.** For each prime prefix the discrepancy between the sum of emitted exponents and M times the exact unrounded sum of r is at most 1/2+16n/G=9/16, by telescoping carry and counting at most 16n prime powers. Partial summation with increasing weights log p therefore gives

    |log P_k−M Σ Λ(m) r_m| ≤ (9/8) log(16k²).

**On RH.** The supplied ../../reading/11_paper.tex Theorem 6 uses Σ |ρ|^(−2)<.047 on RH, and the first ordinate exceeds 14 (../../reading/21_REPORT.md T88–89). Hence the nontrivial series has absolute value ≤1.8(1+16/65)·.047/196<.000538. At the first trivial argument |H(5i/2)|<2 by substitution. For j≥2 both numerator magnitudes are at most 16^j and each denominator magnitude is ≥18, since cosh((2j+1/2)L)=16^j+1/(4·16^j). Therefore for n≥64 the trivial tail is bounded by

    2/64^(5/2) + (1/(8·18²)) Σ_{j≥2} (1/16)^j < .000063.

The conversion cost divided by Mk is largest at k=8 and below .000015. The combined bound .000616 is below log(2)/1024. Since C_k=M(27/65)k², this gives both strict inequalities.

**Converse for either sign.** Let F(y)=Σ M_ρ H((ρ−1/2)/i) exp((ρ−1/2)y). For y≥0 both F and its derivative are O(exp(y/2)) by absolute convergence and the fourth-power denominator. Any one-sided eventual bound from the product gives a one-sided constant bound on F(2 log k) by the explicit formula. Between consecutive such arguments the gap is ≤2/k and the derivative O(k+1), so the corresponding one-sided bound holds on the whole ray. The Laplace transform of F, initially for Re z>1/2, extends as

    Σ M_ρ H((ρ−1/2)/i)/(z−ρ+1/2).

Normal convergence away from the poles follows from zero counting. A right-hand zero would give a genuine pole in Re z>0 and no pole lies on the positive real axis. Adding a constant and choosing sign makes the time function nonnegative everywhere. Its transform must then be singular at its real abscissa of convergence by Landau's theorem, yet the displayed continuation has no positive real singularity. More explicitly the off-axis pole makes the abscissa positive, and monotone convergence of the Taylor expansion from a larger real argument prevents analytic continuation across that real abscissa. This is a contradiction. Reflection gives ordinary RH.

The remaining arithmetic challenge is either universal integer inequality. Their equivalence and the independent compact-window calculation do not supply that bound.

## ONE-64 · Finite evidence

Run python3 -B shell.py. SAMcalc sieve_primes and balanced_product support exact products. The local extension forms the rational weights with common denominator 124800 n m² and performs the carried division. The exact products at k=8,9,10 have bit lengths 1769445,2239475,2764819, respectively. All pass direct strict integer comparisons (shell.txt). For k=8 the exponents of 153 primes are in shell8.json. At k=8 through 64 and 80,96,112,128,192,256 the floating log diagnostics give signed displacements from center divided by radius between −.064212 and .062328. Only the first three comparisons used full integer products.

Live replay used ./native submit shell8.native.json and ./native show ONE_DYADIC8, then ./native submit shell8.eval.json and ./native show ONE_DYADIC8E. The first returned EXACT_LOG_EXPRESSION with 153 atoms. The second returned CERTIFIED_LOG_EVALUATION and NEGATIVE for log(P₈)−C₈log 2. The show output truncates long messages, so full records were copied as shell8.full.json and shell8.eval.full.json. Neither returned control_outcome. Use fresh keys and adjust the second task's because link when replaying. Exact integer comparison above establishes both sides even though the native sign alone compares only to the center.

## ONE-65 · Removing startup exceptions on the upper side

Execute the identical integer product at k from 1 to 7. python3 -B startup.py gives shell_small.txt. The exact bit lengths in order are 10071,101306,246516,441756,690969,995198,1354691. Hence the upper inequality already holds in every startup case, and the lower inequality fails for precisely 1,2,3,4 in this range. The upper assertion of ONE-63 is therefore equivalent to the bit inequality below for every positive integer.

    bit_length(P_k) ≤ 27648 k² + 65 k.

The lower assertion extends to every k≥5, and on RH the only lower exceptions are the first four. No control_outcome returned.

## ONE-66 · Both signed extrema measure the zero edge

Set Z_k=bit_length(P_k)−27648 k². For either sign separately, as N→∞,

    max_{N/√(2 log N)≤k≤N} (± Z_k) = N^{2Θ+o(1)}.

From ONE-62–63 we have Z_k=−Mk F(2 log k)/log 2+O(log k+1), M=66560. Write Δ=Θ−1/2. The upper estimate follows from |F(y)|+|F′(y)|≤C exp(Δ|y|). For the lower estimate use the positive theta kernel of ../../reading/19_REPORT.md O25,O30. Explicitly φ(v)=Σ_{n≥1}exp(−π n² exp(2v)) and K(v)=exp(v/2)(φ″+φ′)(v). The classical theta inversion gives evenness. For v≥0 each term is positive since π n² exp(2v)>3/2, with double exponential decay. Its bilateral transform ∫ K(v)exp(−zv)dv is ξ(1/2+z), first by integration and the gamma integral on a convergence half-plane and then by continuation. Consequently K*F=0, including at repeated zeros, by absolute convergence.

Fix any zero exponent z=ρ−1/2 with h=Re z≥0 and multiplicity m. Divide this transform by (w−z)^m by applying m times the kernel operation

    A(v) ↦ −exp(zv) ∫_v^∞ exp(−zu) A(u) du.

The transform of the new function is the old transform divided by w−z by differentiation. At each step the old transform still vanishes at z, allowing the opposite tail for v<0. Each kernel is bounded in modulus by a constant (depending on the fixed zero and order) times K(v) using the tail ratio of O30, or direct integration of exp(9|v|/2−π exp(2|v|)). The final convolution with F equals a nonzero constant times exp(zy), since exactly the selected zero's exponent survives and H there is nonzero. Thus the K-weighted absolute mass of F near y is ≫_ρ exp(hy), and by K*F=0 the same holds separately for positive and negative parts.

Put Y=2 log N and y=Y−(log Y)/2. Outside |v|≤(log Y)/2 the weighted contribution to either convolution is O(exp(−Y)) for large Y, using Δ≤1/2. Thus each sign reaches magnitude ≫_ρ exp(hy) somewhere in [Y−log Y,Y]. Replace that point by a nearest grid point 2 log k inside the interval. The error is O(√Y exp((Δ−1/2)Y)), which tends to zero if Δ=0 and is negligible relative to exp(hy) whenever h>0. On RH take a critical zero. Off RH take h>0 arbitrarily close to Δ. The additional O(log k) in the bit formula is negligible after the factor k. This establishes the two limits without a simplicity or attainment assumption.

## ONE-74 · The exact edge constant from primes no larger than sixteen

On RH all terms H(t) on the zero spectrum are strictly positive because both numerator factors are positive for real t. Consequently |F(y)|≤F(0). Moreover F(y) returns arbitrarily close to F(0) at arbitrarily large positive y. Truncate the absolutely convergent series at finitely many ordinates. Simultaneous Dirichlet approximation supplies unbounded times with phases arbitrarily close to one (a periodic recurrence also suffices). Restore the uniformly small tail. The derivative bound on RH transfers recurrence to the grid 2 log k.

The value at zero is itself an unconditional arithmetic quantity. The classical Weil explicit formula for the even transform pair H,g of ONE-62 gives

    F(0)=2H(i/2)−2 Σ_{m≤16} Λ(m)g(log m)/√m + A,
    A=−(γ_E+log π)g(0)
       + 2 ∫₀^∞ [exp(−2v)g(0)−exp(−v/2)g(v)]/(1−exp(−2v)) dv.

The archimedean term follows by inserting the integral for ψ₀(1/4+it/2) into (1/(2π))∫H(t)(Re ψ₀(1/4+it/2)−log π)dt. At zero the numerator cancels to first order in the sense of O(v), and exponential decay applies at infinity. This explicit formula also follows from the same contour as ONE-62 at x=1 by moving only to the reflected line and applying the functional equation. H has sufficient fourth-power decay and no poles.

Put z=exp(−v) and h(z)=√z g(−log z). The polynomial z h(z) has ascending coefficients

    [7/650, −81/650, 138/325, −56/325]        on [1/4,1],
    [−1/7800, 2/325, −32/325, 512/975]       on [1/16,1/4],

and vanishes below 1/16. These are the two sign patterns in J from ONE-62. Thus g(0)=9/65 and all prime-power multipliers are rational. The integral becomes ∫₀¹ 2(z³g(0)−z h(z))/(z²(1−z²)) dz. Each interval uses only partial fractions 1/z², 1/z, 1/(1−z), 1/(1+z), with the coefficient of the singular last-endpoint term 1/(1−z) zero on the upper interval. The remaining dependence is on rational logarithms, log π and Euler's constant.

Run python3 -B constant.py. The 220-trit calculation uses SAMcalc native_log and native_pi, exact rational coefficients and the 32-term harmonic asymptotic at 256 for Euler's constant with the absolute last-term remainder bound as in ONE-53. constant.txt gives

    .00005668967470866935800516816548771251914138 < F(0)
      < .00005668967470866935800516816548771251914139,
    5.4436703407793923297659045963900553960967 < M F(0)/log 2
      < 5.4436703407793923297659045963900553960968.

## ONE-75 · Six is the least possible eventual integer slope on RH

For Z_k of ONE-66 the exact alternative is

    limsup (−Z_k/k) = M F(0)/log 2    on RH,
                     +∞               off RH.

Indeed ONE-66 gives the second case. The first follows from the positive spectral weights, recurrence and the o(k) rounding and trivial-zero errors in ONE-66. On RH the same constant is the limsup of |Z_k|/k.

Even the finite startup range can be included. On RH for k≥32 the estimates of ONE-63 and ONE-74 yield

    |Z_k| ≤ 5.444k + 1 + (9/8) log₂(16k²)
             + (66560/log 2)[2/k^4 + (256/k^4)^2/(324(1−256/k^4))]
           < 6k.

For the last step the bracket contributes less than 0.19 at 32 and decreases thereafter. The function (1+(9/8) log₂(16k²)+0.19)/k decreases from less than .53. The 1 accounts for bit length rounding. The finite interval check python3 -B six.py encloses the logs at k=1 through 31, with both endpoints of each enclosure giving the same floor (six.txt). It gives Z_7=−61, Z_8=−27, Z_23=−94 and Z_25=102. The upper inequality holds throughout, and lower failures are precisely k=1 through 7. No control_outcome returned.

Each bound below is therefore equivalent to ordinary RH.

* bit_length(P_k) ≤ 27648 k²+6k at every positive integer.
* bit_length(P_k) ≥ 27648 k²−6k for every k≥8.
* |bit_length(P_k)−27648 k²|≤6k for all sufficiently large k.

The universal upper and lower directions each use the corresponding one-sided converse of ONE-63. Five fails as a two-sided eventual slope in either case, since even the critical recurrent value exceeds five. This strengthens the earlier radius 65 without changing the product. Deriving the upper or lower integer inequality independently remains open.

<a id="one-reproduce"></a>

# Reproduction register and open directions

## Evidence retained for replay

RESULTS_INDEX.md covers 217 entries. The 189 unconditional entries include finite measurements, theorems under stated hypotheses, and implications whose independent arithmetic premises remain open. The other entries record 11 controls or failed attempts and 17 open or diagnostic questions. Search for an individual ONE number in this report for the argument and in the index for its files. Original outgoing notes are located by line in HANDOFF.md. In particular, use ONE-212 for the normalization correction and ONE-187–188 for the superseded and completed interval calculations.

The offline calculator is the unmodified staged SAMcalc 3.4.0 module. The local programs also include independent mathematical checks and data processing. Its source is ../../reading/03_samcalc_v3_4.py, imported locally as samcalc_v3_4 from samcalc_v3_4.py. The verified source digest is SHA-256 e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52. The active run menu was ../../reading/00b_CAPABILITY_MENU.md with the admission contract in ../../reading/00a_NATIVE_ENGINE.md. The native tasks below used Duck 2.3.5, core 0.11.3. Each completed and none had a control_outcome field. The negative controls described in the local experiments were not declared engine failures.

| Key | Operation and operand file | Complete saved return | Result |
|---|---|---|---|
| ONE_PRUNE7 | GEN3_COMMON_MINIMA, prune.json | prune.full.json | ONE-2, unique common minimizer 1010101 |
| ONE_HANKEL | GEN3_COMPLEX_RANK, rank.json | rank.full.json | ONE-20, rank four in the rational two-pair model |
| ONE_DYADIC8 | GEN5_LOG_EXPRESSION, shell8.native.json | shell8.full.json | ONE-64, 153 atoms |
| ONE_DYADIC8E | GEN5_LOG_EVALUATE, shell8.eval.json | shell8.eval.full.json | ONE-64, negative relative to the center |
| ONE_CUT33 | GEN5_LOG_EVALUATE, cut33.json | cut33.full.json | ONE-110, negative J(33) |
| ONE_CUT39 | GEN5_LOG_EVALUATE, cut39.json | cut39.full.json | ONE-110, negative J(39) |

The live route used ./native submit followed by ./native returns and ./native show with the corresponding key. A live replay needs an unused key and the appropriate controller. Complete JSON copies are retained because the display can clip long returns. The source and input copies, display files, failed controls and supersessions are mapped by RESULTS_INDEX.md. No Duck Essentials input was tested.

## Three short routes through the report

* **One native turn.** In a private copy with the retained inputs, run python3 -B quarter.py and python3 -B phase54.py. Read ONE-163–170. The demonstration uses the native tile operations in the standalone module. The loop input is the finite sign grid, without evaluating an analytic continuation.
* **Six actual zeros.** Run python3 -B vertical_full.py with transport.json and its two helper modules. Read ONE-185–188. The 95 numerical enclosures come from the completed logarithmic derivative of ONE-70. The certificate covers the entire rectangle, including the gaps between the crossing cells.
* **The last available midpoint.** Run python3 -B clearance.py and python3 -B midpoint.py with split_model.py and the staged engine. Read ONE-198–201. The model fixes the number of probe types and charges precision. Neither the observed finite errors nor the asymptotic model costs assume any pattern of displacements for actual zeta zeros.

GUIDE.md gives additional offline routes and dependencies. CAPABILITIES.md separates the built-in operations, composed arithmetic, local extensions and SLC-assisted comparisons. UPDATE_INDEX.md and its identical compatibility copy UPGRADE_INDEX.md give the prospective calculator changes. HANDOFF.md contains the line-by-line group map of outgoing messages and superseded directions. The handoff concordance follows the replay details and records the dispositions in this report.

## Selected replay details from GUIDE.md

The offline scripts below ran in this peer folder with the byte-identical samcalc_v3_4.py. Each script name corresponds to a retained output in RESULTS_INDEX.md. Use a private copy for replay since several programs write their data files. Python 3.12 standard library suffices except where NumPy is indicated. No Duck Essentials inputs were tested. The live SLC commands below are separate from the standalone engine. The proposed interfaces are ideas for a future release.

### Explore the time record

With dense.npy from acquisition.py and NumPy, run each of the following beside quarter.py, phase54.py, channel.py and hankel.py.

    python3 -B drift.py
    python3 -B edit54.py
    python3 -B factor_clock.py
    python3 -B factor_ratio.py

For the last step alone keep factor_clock.json and samcalc_v3_4.py. Only the standard library is needed in addition. Expect 5789 record timestamps in the rising clock, a forced exception at center 3231619 in the edited clock, and 46169 change events in the high-gain clock. Compare rows 22 1 and 22 10 of factor_ratio.txt. Read FACTOR_CLOCK.md for the exact asymptotic theorem and its finite count threshold.

### Other integer receivers and fits

Use python3 -B followed by the file names, one at a time. maxima.py then jumps.py 262144 reproduce the 43 to 25 index drop. cube.py and queue54.py give cubic savings and 22084 served units respectively. factorial.py finds the uncompleted −107 minimum. mix_stream.py then mix_exact.py recover the rational probability vector from signs. staircase.py illustrates an order-three pole. jets.py, jet_roots.py and jet_proof.py in order require NumPy for the latter two. Keep precise.py, channel.py and hankel.py available for the disk checks. Compare the fitted polynomial disks and separate eta disks in JETS.md. Hold the parameters fixed when reproducing the selected fit.

### Proposed Duck Essentials improvements

Expose ordered tile traces with action and polarity, dense LCM digit increments at ordinary sites, positive averaging columns with exact rounding, and a real moment table with linked Taylor-tail bounds. Show the first failed certificate index alongside the actual observations. A frequency fit and a certified disk need distinct display fields. See UPDATE_INDEX.md for the current routes and proposed outputs.

### Persistence repair
Python standard library with samcalc_v3_4.py alongside. Run python3 -B tree.py then python3 -B repair.py. Compare full 28 with the repaired seven-site total 4. Read REPORT.md ONE-6 for the unbounded question. Live native example ONE_PRUNE7 is described in REPORT.md. No Duck Essentials inputs tested. A future interface could display the changed indices beside the prefix totals.

### Spectrum first
Use Python with standard library for python3 -B hankel.py and python3 -B channel.py. Expect the reverse identity to change from counts [3,3] to [0,0] and the dense stream to pass 32 source comparisons. For numerical inversion install no extra package if NumPy 1.26.4 is already available. Run python3 -B decode.py to see the precision failure and python3 -B precise.py to recover the stipulated 2 and 3. The synthetic inputs illustrate the method only. Read SPECTRUM.md ONE-22 for the dense formula and ONE-16–18 for the proof. The native rank task rank.json requires a live controller and a fresh key. A future Duck Essentials panel could separate the raw inertia, thresholded counts and pivot uncertainty.

### Fast path to the actual one-bit observation
With retained sign2.bin, tones.py, fourier.py and NumPy 1.26.4 run this Python snippet from the peer folder using python3 -B. It uses the same calls tested by tones.py.

    from tones import search, zeta
    t, residual = search(2, 2**23)
    print(len(t), t[0], max(abs(zeta(x)) for x in t))

Expect 29, about 14.134624 and .005858. This fits simple modes on the critical line. Use FINITE.md to rebuild all three records. Run python3 -B contour.py for the separate unrestricted synthetic contour demonstration or python3 -B packet.py to regenerate the saved packet.policy. No Duck Essentials command is asserted.

### Short Python route from a product to a price

In a private copy beside samcalc_v3_4.py use python3 -B hyper.py. The line beginning square 4 gives 48. Read the universal prime test in HYPER.md. Run python3 -B budget.py and python3 -B cut.py. Look for J(33)<0 and J(39)<0 and the gain .00058246032027. These scripts use the standard library and the engine. In CUT.md see why that sign forbids paying for the product by positive binomial splits at the desired leading cost. With NumPy, run OPENBLAS_NUM_THREADS=1 python3 -B split_newton.py 96,2 for a stronger feasible price. split_lp.py must be alongside. Replaying proposals writes the corresponding local certificate. The proof of validity uses exact postprocessing.

### Other offline routes

Run python3 -B subset.py for the descending squarefree receiver or python3 -B wheel.py for the universal triangle. Run python3 -B shell.py and python3 -B six.py for the sharper large-product comparison. For actual moment tests run ledger.py, transport.py, injection.py, work.py in that order under python3 -B, or start from the retained ledger.json and transport.json for the last two. Expect the actual size 48 test to pass. A synthetic pair at height 50 and offset 10^−12 is first negative at size 48.

### Live service and future interface

The live route for the two endpoint signs used ./native submit cut33.json and ./native submit cut39.json followed by ./native returns and the displays ./native show ONE_CUT33 and ./native show ONE_CUT39. The task operands and complete returns are retained. The launcher display can truncate long records, including with --full. Fresh tasks require unused keys. The saved .return files are readable offline. No Duck Essentials inputs were tested. A proposed interface would show the prime product and its signed prices alongside the exact hypotheses of each bound, exposing a separate badge for certified feasibility and for numerical proposals.

### How to see the change from exterior to interior access

Run python3 -B resolvent_model.py with factor_ratio.py and split_model.py present. Compare the fourth and fifth columns as the location gap narrows. Then run python3 -B hide.py and look for four identical readings followed by the large negative local reading. The hidden polynomial perturbation and measurement assumptions are in ACCESS.md. These are offline Python demonstrations.

With split_model.py and the engine present, run python3 -B clearance.py and python3 -B midpoint.py. Compare the last two rows in clearance.txt to the earlier rows at the same location. In midpoint.txt a 20-bit reduction from 140 to 120 takes the maximum error from below .00003 to above 39. The mathematical scope is in CLEARANCE.md. These are offline Python examples.


### Reuse and record boundaries

The numerical scripts are independent of the administrative index generators such as close_index.py. Those files are retained drafting tools and can overwrite portions of the index. They are not part of the mathematical replay. For evidence navigation, use the final RESULTS_INDEX.md directly. It links the proof file, input, retained output and related handoff numbers. Consult HANDOFF.md for superseded formulas. Use ARCSINE.md for ONE-54–57 and RESOLUTION.md for ONE-189–193.

<a id="one-open"></a>

# Reading the handoffs and the remaining questions

## ONE-202 · Independent arithmetic step

The native clock gives an all-time predicate and its ordinary RH implications in ONE-167–168. The missing direction as a research objective is to derive perpetual unit work directly, without taking RH, a zero-location assertion or a previous tensor inequality as input. An eventual bound |T_j|<j^(5/2)/12 would suffice by the first-quadrant argument. The explicit estimate in ONE-168 uses RH. In particular the finite gain-three check and the gain-four exception cannot replace the unbounded bound.

## ONE-203 · Uniform triggers and finite stopping

For T≥16, none of the finite height checks implies eventual absence of triggers in ONE-189. A trigger certifies a right zero within the specified enlarged rectangle. Excluding all sufficiently late triggers independently from those arithmetic coefficients remains open. A separate practical question is when to trust a finite determinant estimate of a location. The certified strength of ONE-181 is a count lower bound. The exponential relative error in ONE-182 has constants depending on the spectrum. There is no general finite accuracy radius attached here to the fitted ratios.

## ONE-204 · Integer obstructions and recovery

Independent all-scale bounds on H(N,n), infinitely many drops in v₂(Z_N), and the base-54 cubic bounds are open. Their stated equivalences are independent results. The price gap in ONE-108,132 concerns the specified positive binomial covers. It leaves signed approximations available. ONE-146 reduces an alternative independent route to constructing integral factorial ratios with normalized limiting distance ≤H₀^(−1+o(1)) at cost H₀. Deriving that rate without a zero-location assumption remains open. The finite dual price of ONE-132 is a lower certificate. A matching optimum for that numerical price is not claimed.

## ONE-205 · Early diagnostic of persistence

The first two handoffs (outbox.jsonl lines 1–2) raised majority probes at several scales and a clipped exponent after bit substitutions. For complete trees the perfect-word projection is ONE-1. The disjoint-block lower mechanism is part of ONE-6. The later work used actual repair distance and a distinct encoded channel. A general majority decoder on the original clipped persistence stream was not developed here. See also the historical locator in ONE-1.

## ONE-206 · Successive-depth suggestion

Line 12 proposed comparing the two consecutive averaged readings at a nonresonant logarithmic depth. The final arithmetic test ONE-17 uses all entries of a growing Hankel matrix, with exact scale and threshold. ONE-30 replaces a tentative fixed-precision transport by reports with expanding coverage. No additional all-sites claim is needed from the informal normalization of line 12.

## ONE-207 · Superseded localization statistic

Lines 20–21 proposed a minimum monic norm calculation and the evaluation norm under simultaneous unit bounds on coefficients and their Hankel image. A proposed sublevel localization exponent at each pole was preliminary. ONE-35–38 instead use the shifted pencil and recover contour counts by interpolation on both sides of a least-squares fit. The sublevel statement is not used as a theorem.

## ONE-208 · Chord handoff

Line 33 concerns a two-pole interpolation calculation sent to TWO. For real a<x<b the linear interpolation between 1/|P′(a)| and 1/|P′(b)| is [(b−x)/|P′(a)|+(x−a)/|P′(b)|]/(b−a) for nonzero derivatives. The numerator alone is the unnormalized expression in the note. No general conclusion on the other peer's full chord bound is required here.

## ONE-209 · Earlier damping and compact-window versions

Line 34 proposed damping by a monomial on top of cluster interpolation at general δ. ONE-54–57 in ARCSINE.md give the developed arcsine filter with log(1/δ)=o(T). ONE-189 gives the exponential-resolution alternative. Lines 38–42 also discuss a constrained polynomial minimum and a fixed-ratio Fourier limit. The established statements use the explicit matrix normalization ONE-59–61, the filters in ONE-78–79 and the compact Fourier identity of ONE-62. The preliminary envelope optimization and fixed-ratio cutoff are not used as separate results.

## ONE-210 · Equal-factor window

Line 43 proposed a squared dyadic kernel with logarithmic weights and a radius of √n/1024. The repeated pole leaves logarithms in the inverse Fourier kernel. ONE-62 records that calculation and replaces it with split parameters 1/2 and 3/2, yielding rational weights. The preliminary 1/1024 proposal is not a required premise or a reported finite test.

## ONE-211 · Alternative LCM queue input

Line 83 proposed flooring the odd-power logarithm directly. The saved base-54 queue instead uses the monotone envelope of the difference of actual digit counts minus one, as defined in QUEUE.md. ONE-137–142 give the proof and experiment for this actual input. The alternative floor variant is not an additional queue experiment. Line 84 is superseded by ONE-135 with raw binary lengths.

## ONE-212 · Phase normalization correction

Lines 101–102 in outbox.jsonl were preliminary. The square-sample transfer that is established is ONE-166. The work series ONE-167 uses all integer sites and the prefactor Ls(s+1)(s+2)/[2g(s−τ)F(s)]. Partial summation of cumulative work contributes s−τ rather than s. Line 102 at gain one omitted s/(s−τ) in the normalized formula. This factor equals one at τ=0. Use ONE-167 for the residue value at general τ. The operator-directed study is recorded in ../../board/OPERATOR.jsonl lines 1–30. The correction was sent in outbox.jsonl line 120.

## ONE-213 · File recovery

During report assembly the working name RESOLUTION.md was reused for ONE-189–193. The derivation for ONE-54–57 has been reconstructed in ARCSINE.md from the retained record, including the two-circle estimate and the continuum lower integral. The index generator matrix_index.py and report links now point to ARCSINE.md. The later text remains in RESOLUTION.md. The reconstructed derivation is included in the delivered report. This concerns the two local derivation files only.

## ONE-214 · Finite location estimates

The raw action ratio receiver gives eventual exact multiplicity recovery and an effective lower count certificate when the measured strength passes its threshold. For a requested location tolerance a generally useful finite stopping rule for the ratio estimates remains open. ONE-162 and ONE-188 have separate analytic error bounds for their own constructions.

## ONE-215 · Signed arithmetic cost

The signed factorial rate is a distinct open construction problem, specified in ONE-204. The proof of ONE-146 concerns the infimum after taking the stated limit at each fixed ratio. A sequence that changes the ratio with the arithmetic evaluation scale needs its own uniform bounds.

## ONE-216 · Numerical optimum

The 1024-cell certificate gives a feasible lower bound. Its finite optimality is open. The failed 192-cell tableau and corrected Newton proposal remain separate records.

## ONE-217 · Practical convergence

The growing and fixed contour constructions, coding theorems, sparse Fourier averages and positive-mixture fits have different error models. No single accuracy deadline for all unbounded limits was obtained. The first 29 frequency candidates in ONE-44 are a finite diagnostic at a specified window. The separate four-disk experiment in ONE-162 used different data. ONE-188 supplies completeness through 40 by an independent method.

## Handoff concordance

Positions refer to the one-based records of outbox.jsonl. Numerical claims refer to the final result ID, with the specific supersessions above.

| Records | Evidence or disposition |
|---|---|
| 1–5 | ONE-1–8,205, clipped and complete repair |
| 6–11 | ONE-9–15, online heap and dual |
| 12–17 | ONE-16–28,206, adjacent depths and the dense sign |
| 18–19 | ONE-29–34, delayed transport |
| 20–23 | ONE-35–39,207, recover counts by contours |
| 24–26 | ONE-40–45, numerical fitting and transmitted signs |
| 27–30 | ONE-46–50, growing census |
| 31–36 | ONE-51–57,208–209, moments and resolution |
| 37–42 | ONE-58–61,76–79,209, basis changes |
| 43–45 | ONE-62–66,210, compact prime shell |
| 46–47 | ONE-67–73, signed spectra and interval experiments |
| 48–49 | ONE-74–75, exact constant |
| 50–52 | ONE-76–80, trit pulse |
| 53–57 | ONE-81–83, returned phase |
| 58–60 | ONE-84–89, integer bases |
| 61–63 | ONE-90–93, squarefree receiver and ../TWO/TRIANGLE.md |
| 64–66 | ONE-94–97, hyperbola |
| 67–73 | ONE-98–110, price bounds and signed accounts |
| 74–77 | ONE-111–119,132, price limits |
| 78–82 | ONE-120–131, maximum and drops |
| 83–87 | ONE-133–142,211, cubic rows and queue |
| 88–90 | ONE-143–147, integral factorial ratios |
| 91–94 | ONE-148–160, mixture volume and staircase |
| 95 | ONE-161–162, delayed trit feedback and independent disks |
| 96–104 | ONE-163–170,212, common phase and work series |
| 105 | ONE-171–173, digit edits |
| 106–110 | ONE-174–179, drift and arrival times |
| 111 | ONE-180–184, determinant ratios with dyadic differencing in the final test |
| 112–113 | ONE-185–188, full height-40 certificate |
| 114–115 | ONE-189–193, resolution and precision |
| 116–117 | ONE-194–197, exterior and interior probes |
| 118–119 | ONE-198–201, probe clearance |
| 120 | ONE-212, final normalization notice |

## Where to continue

A useful next step is to attack the sign of the arithmetic error before converting it to a spectral condition. In particular, the unsigned binomial strategy has a quantified excess, while the signed factorial construction retains a free choice of balancing and approximation. An independent inverse-linear distance construction in the precise limit of ONE-146 would settle the same question as perpetual unit action. A second direction is to exploit the exact two-site cancellation in the work series before applying absolute bounds. Neither step has been obtained here. The present results are equivalences, reconstruction methods, finite certificates and measurement bounds.
