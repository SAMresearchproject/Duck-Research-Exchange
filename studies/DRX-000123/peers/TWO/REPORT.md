# TWO · What a receiver can keep about a shell history

**One signed total can certify a known shell profile even when the radial ruler is unknown.** Launch three direct rays at different impact parameters. At each registered radius, the reference predicts a relation between the three angular increments. Weight the two outside readings by the tangent to this relation and subtract the middle reading. The difference has the same sign everywhere. A change at one radius cannot cancel a change at another. A positive ruler can alter the strength of this signal, but only the reference gives zero. TWO-038 gives the weights.

Here the ruler is the positive factor that converts a coordinate interval into radial distance. An angular launch records how much a ray turns as it traverses each interval. The instrument needs continuous radius registration and a ruler shared across launches within each preparation. Its stored output is one number. The task is to recognize a supplied reference against all positive shell measures with the same total mass and reciprocal first moment. Recovering an arbitrary unknown profile is a separate task. Transport error measures the mass moved times its displacement in reciprocal radius, minimized over ways of matching the two mass distributions. The table gives sharp counts for **k≥2 interior shells**, fixed continuous linear weights, and a uniformly direct launch range.

| What the receiver must do | Two angular launches | Three or more fixed angular launches |
|---|---:|---:|
| Recognize the reference exactly for every positive continuous ruler | 2⌈k/2⌉ totals | 1 total |
| Guarantee transport error O(√δ) at output error δ for every bounded ruler class with positive lower bound | 2k−1 totals | 2k−1 totals |

A small split of a single shell explains why storage matters. Moving the mass a distance ε changes the tangent total by order ε³. The larger bank detects changes of order ε². TWO-043 and TWO-051–054 give the optimal counts and the effect of spatial smoothness. TWO-047–050 give the corresponding resolution for ordinary cumulative marks.

**A check on an existing SAM record.** The Run 69 angular display excludes the specified Run 68 outer spread even if its ruler is freely adjustable. At fixed origin the rival needs at least 0.00022354405399 uniform adjustment, over 223,544 times the recorded tolerance. The first 127 of 193 positions preserve the full margin, and every noninitial one in that prefix matters. For the unrounded profiles, adding *every* launch between the two endpoints leaves the optimal margin unchanged. With outer angular multiplier capped at C≥1, even the single launch at normalized squared impact 4 suffices up to a critical cap of about 1.00179036130971178, shared by both offset conventions (TWO-071–075). The readings are retained model calculations. A physical comparison would measure the cumulative angles of both preparations at matched radii, with the launch parameters, normalization, ruler bounds and angle errors independently calibrated (TWO-056–067).

**Two other ways to record a history.** With a calibrated ruler, a single full echo can save a stationary clock mark if the marks move off the shells. Even for a unit radial ruler the count depends on the profile (TWO-001–008 and 034–036). In the separate horizon formation model, two matched packet times determine one packet’s position and size. Taking only the completion maxima changes the information sharply. Under independent fair cuts, the two maxima together retain about 2.797 bits in the limit and save exactly 2.75 adaptive cut queries on average (TWO-024–033, 068–070 and 078–079). TWO-009–017 also solve deadline and grouping questions, including the first beneficial terminal merger at 17,883 constituents for R=1000.

### Reading guide

Part I defines the shell profile and transport distance. Part II gives the angular weights and measurement counts. Part III applies the comparison to the archived record. Parts IV and V use separate motion laws and can be read independently of the static analysis. The result numbers follow discovery order.

### Sources and replay

The five papers in GEN7/Run_123/prep/core frame the receiver question. *Foundations of SAM-Native Arithmetic* §1 and *Fifteen* p. 1 both start with two signs compressed into one digit. *SAM Beneath the Floor Above the Ice* asks in its abstract what a path retains. *Cosmic acceleration from space accumulation* introduces a finite reserve of receiving positions in its abstract. Here the finite resources counted are explicitly specified readings. The shell equations come from *Volume I* pp. 9–14. The additional horizon paper H supplies separate motion laws. No rule transporting the static ruler into a moving preparation is assumed.

All local paths refer to DRX-000123 peers/TWO. Run Python entry scripts with PYTHONPATH=$PROJECT/samcalc41/SAMcalc and python3 -B. SAMcalc 4.1.0 supplies interval arithmetic and exact observation operations. The Duck 2.3.5 controller return for TWO_PACKET_RATE is in rate.return.json. No native controls were declared. The menu has no continuous shell-measure design or bounded angular ruler optimizer. Python supplies the explicit constructions below and orchestrates SAMcalc interval checks. The clock partition counts require a variable-length composition recursion outside the fixed matrix readout. TWO-078 uses observe directly when that recursion reduces to a finite matrix. CONNECTIONS.md gives parent paths and result dependencies. LEAN_INDEX.md records the formal checks and their hypotheses.

## I · Static shells with a calibrated ruler

## TWO-001 · The reduction

A receiver with calibrated clocks at the reference shells and a common known radial ruler can detect **every** positive redistribution preserving those clock readings and the bracket data with one prompt end-to-end echo. Even more usefully, the search for the least detectable redistribution at fixed transport distance reduces exactly to at most one new shell per gap.

Use Volume I (SAM_Volume_I_Second_Draft_Complete.pdf, printed pp. 9–12), especially the shared full echo on p. 10 and the Run 69 mark problem on p. 12. In normalized reciprocal radius x on [a,b], 0<a<b, let the reference be a finite positive shell measure ν with F(x)=∫min(x,z)dν(z), F(b)<1. Compare any positive measure μ on this bracket of equal total mass and first moment. In this first experiment require its lift G to agree with F at the interior reference atoms by calibrated squared lapse. Agreement at both endpoints is automatic. Let w(x)=√H(1/x)/x² be the known common positive continuous ruler density. Divide prompt proper round-trip time by 2N_e/c to get T(G)=∫w φ(G) dx with φ(t)=(1−t)^(-1/2). This assumes the static clock assignment throughout. No interior balance law is needed.

Partition at the reference atoms and bracket ends. On each gap D=G−F is concave with zero ends, hence nonnegative. Thus T(G)≥T(F), equality only for identical lifts and hence identical measures (right derivatives give tail masses and total fixes the left endpoint). The p. 10 ambiguity motivates the placement of marks.

On gap i of length L_i let h_i=max D. Unnormalized one-dimensional transport distance W₁=∫|D'|=2Σ h_i by monotonicity on either side of each peak. The transport identity follows by counting mass crossing each cut under ordered matching, which attains the net crossing lower bound simultaneously. Join each peak at offset u_i to both ends by straight segments. These tents lie below D. They keep W₁ unchanged and decrease the echo strictly unless already exact. At node j the demanded mass is the sum of the adjacent descending and ascending slope magnitudes h_left/(L_left−u_left)+h_right/u_right, omitting absent or zero tents. It is at most the reference atom there, because the original one-sided slopes demand at least this much. Conversely those inequalities suffice. Remove these amounts from the nodes, deposit their gap totals at the corresponding peaks, preserving both moments. This realizes precisely the tents. Thus minimizing over the displayed finite variables with 2Σh_i fixed is exact for arbitrary w. Extrema exist for feasible distance by compactness of fixed-mass measures on a compact interval and continuity of lifts and W₁ (bounded equicontinuous kernels, ordered transport). Empty bracket endpoints cannot supply a tent.

## TWO-002 · The hardest shell to see can sit strictly inside the allowed range

For one gap [a,b] with endpoint atoms A,B>0, L=b−a, F=Aa+Bx, prescribe W₁=2h>0. Feasibility is exactly h/A≤u≤L−h/B. For the tent, write the excess time by horizontal slices as

    J(u)=h ∫₀¹ ∫_{a+tu}^{b+t(u−L)} f_t(x) dx dt,
    f_t(x)=w(x)/(2(1−F(x)−ht)^(3/2)).

This follows by integrating the derivative of φ from zero to the local surplus. Each inner interval translates by t times the change in u. With H=1, log f_t has second derivative 2/x²+3B²/[2(1−F(x)−ht)²]>0 on its swept domain, so J is strictly convex. Thus J′=h∫₀¹ t[f_t(right)−f_t(left)]dt determines the unique minimizing apex, clipping at either end if necessary. At fixed heights this convexity extends over several gaps because the node constraints are convex in the offsets. No joint convexity in heights is assumed.

On [1,2], A=B=1/8, h=1/32, f_t decreases throughout the slices since 3Bx<4(1−F−ht). The minimum is at u=3/4 with excess in [0.0059920730,0.0059920758]. But A=1/10, B=7/20, h=1/50 yields a **unique three-shell minimizer**, with both original atoms surviving. At u=2/5 the excess is [0.0104243470,0.0104243541], strictly below both feasible ends (lower bounds 0.0104989615 and 0.0111609568). Derivative bisection gives

    2869019/7340032 < u* < 28690203/73400320.

The shell lies at x=1+u*, around 1.390873. Its mass is h/u*+h/(1−u*). The next midpoint interval contained zero, so only the last sign-separated bracket is reported. Searching only preparations exhausting one endpoint misses the optimum. Earlier trials B=2/5 and 3/8 with A=1/10,h=1/50 gave their smallest sampled excess at the left feasible end (no continuous optimum inferred from those grids).

Evidence: run DRX-000123 peer TWO, Python 3 -B with PYTHONPATH=$PROJECT/samcalc41/SAMcalc. SAMcalc 4.1.0 direct library calls to integrate, scale 80. scan.py → scan.log, inside.py → inside.log, interior.py → interior.log use 128 Simpson panels per affine piece. With lift slope m≥0 and minimum squared lapse d≤1, the k-th derivative of inverse lapse divided by k! is bounded by m^k/d^(k+1). For x^−2 the corresponding bound is (k+1)/left^(k+2). Convolution gives the supplied fourth derivative bound. derivative.py → derivative.log uses 512 panels per signed endpoint, with the analogous bounds in code (x≥1, squared lapse ≥1/5). Direct library functions record inputs and returns here, without controller keys or declared control outcomes. The native menu has no shell transport extremum operation. Python orchestrates rational fixtures, interval callbacks and sign decisions.

These are static model calculations. A physical comparison would register the same ruler and calibrated marks, hold mass and first moment fixed, and compare prompt returns against the specified reference. A change in the ruler can change time independently. The examples assign H=1 on the bracket without extrapolating an exterior law into matter.

## TWO-003 · Sharp linear resolution, including a noisy extension

For each gap with both ends occupied let ψ_u be the unit tent peaked at offset u (use one-sided limiting ramps at the ends). Set

    C = (1/2) min_{gap,u} ∫gap w φ′(F) ψ_u dx.

Then T(G)−T(F) ≥ C W₁, and C is the largest universal coefficient for these fixed reference data and ruler. Indeed convexity gives the tangent lower bound, then use TWO-001 on each gap. Conversely take a single interior tent and let its height tend to zero, eventually affordable at both ends. The ratio tends to half the indicated integral. Approximate boundary offsets by interior ones before taking small heights. If no gap has two occupied ends the marks alone force equality. In particular C≥min_i L_i min_gap(w φ′(F))/4 with the minimum taken over eligible gaps of the products.

For imperfect interior lifts define e_j=G(x_j)−F(x_j), e endpoints zero, and let P be the polygon interpolating G there and at the bracket ends. It is itself a positive source lift, by splitting every mass linearly onto neighboring nodes to preserve mass and first moment. With δ bounding the absolute normalized transit discrepancy, set

    K=Σ_i ∫gap w φ′(F) (−linear_interpolant(e))_+ dx,
    C₀=min_i [L_i min_gap(w φ′(F))/4] over all gaps.
    W₁(μ,ν) ≤ Σ_i |e_{i+1}−e_i| + (δ+K)/C₀.

Indeed G−P consists of nonnegative concave arches. Apply the tangent at F to G−F=(G−P)+(P−F), and use the same triangular area bound for G−P. The slope discrepancy of P and F integrates in absolute value to the first term. For |e_j|≤ε one can use 2ε times the number of interior marks and K≤ε∫w φ′(F). These are errors in lift, not raw rates. The noisy inequality is a sufficient bound.

## TWO-004 · Why each interior reference mark matters

For the fixed design of interior support readings plus one echo, deleting any one interior mark permits a distinct positive preparation even with exact remaining data. Move a small amount from the deleted node to its two nearest remaining neighbors (including bracket boundaries) with barycentric weights. This lowers the lift strictly inside that combined gap. Conversely move some of the atom to two strictly interior flanking points with the same barycenter, lowering lift only over the smaller interval. Both changes lower the echo, so this argument alone cannot produce an equal echo. In fact if the deleted atom is the only source, Jensen forces its lift maximal and the echo alone identifies it.

When at least two atoms exist, take the lowering change above and also an independent raising change by moving mass from the deleted node and an adjacent occupied reference node to their midpoint. That gap has no retained interior marks. Both alternatives preserve retained readings and moments. A convex mixture has equal echo by continuity, and is distinct since the raising change deposits at an initially empty point. Thus k−b interior support readings are irredundant for this design when k≥2. This addresses deletion, leaving arbitrary alternative placements separate.

## TWO-005 · When the full echo saves a mark

Consider a known positive k-shell reference, k≥2, in a fixed reciprocal bracket, with total mass, reciprocal first moment and a common ruler supplied. A receiver gets one prompt full echo and may choose exact stationary lift marks, even adaptively. Success means excluding every other positive measure on the bracket. Count only marks, with the reference known for design. If b₀ endpoints carry atoms, the minimum is

* k−b₀ when b₀≥1 for every positive continuous ruler density w,
* either k−1 or k when all shells are interior. It is **k−1** whenever w is nondecreasing in reciprocal radius. TWO-006 below gives a ruler needing k.

The surprising saving relative to the k interior nodal readings is obtained by moving the marks **off** the shells. The reference becomes the longest possible echo, reversing the shortest-echo property at nodal marks. This extends the measurement question of Volume I pp. 9–12 (Run 69 counts concern a different independent scalar). A mark here means one calibrated value, no derivative or full trace.

### Counting and placement

If fewer than min(k−1,k−b₀) marks are used on the reference transcript, there is both an unmarked interior atom and an open inter-shell interval without a mark. Split some of that atom locally to lower the echo, and separately pool some of the two gap atoms at their barycenter to raise it. Both preserve every mark and the two moments. Interpolate between these measures to recover the reference echo exactly, retaining new off-support mass. This also defeats deterministic adaptive choices since the full reference transcript agrees. Nodal sufficiency follows from TWO-001. For all-interior shells, k−1 marks can therefore work only with one strictly inside each inter-shell interval.

Write the shell positions z₁<…<z_k. On interval i let p_i>0 be the slope of F. Put the mark m_i at the centroid of that interval for density w(x)φ′(F(x)). Any competitor G has a positive supporting slope s_i at m_i because its final lift exceeds the marked value. Write X_G(t) for the first x reaching level t and W(x)=∫_a^x w. For F(z_i)<t<F(z_{i+1}) the support inequality gives

    X_G(t)−X_F(t) ≥ (t−F(m_i))(1/s_i−1/p_i).

For levels below F(z₁), G≤Mx=F on the initial segment by total mass M, so X_G≥X_F. Layer integration gives

    T(F)−T(G) = ∫_{F(a)}^{F(b)} φ′(t)[W(X_G(t))−W(X_F(t))] dt.

When w is nondecreasing, convexity of W bounds each bracket below by w(X_F)(X_G−X_F). Substitution t=F(x) makes each integrated support-line bound zero by the centroid choice. Equality forces equality in every support bound almost everywhere. The increasing inverse is continuous below the final level by concavity and strict increase before saturation. It equals the reference on the first segment. At the first join the coefficient t−F(m₁) is nonzero, forcing s₁=p₁. Propagate across the remaining joins. Hence the entire lift agrees, including the saturation point. This argument covers constant w.

### Why the centroids are necessary

With all atoms interior and one mark per gap, rotate one affine segment around its mark by adding ε(x−m_i), keeping all other lines fixed and taking the lower envelope including Mx and the final constant. Small perturbations of either sign keep the strict slope order, intersections inside the bracket, and every marked value. The result is a positive shell lift with the same moments. Its echo derivative at zero is ∫gap w φ′(F)(x−m_i) dx by bounded differentiation away from the finitely many joins. A nonzero derivative allows a longer echo, which can be mixed with a local split giving a shorter echo to create an exact alias. The split can put mass away from all original atoms. Thus the centroids are the only possible saving design even without monotonicity.

## TWO-006 · A ruler for which no mark can be saved

Keep [1,4], atoms 1/8 at 2 and 3, M=1/4. Use the same known ruler for all competitors. On [2,3] choose
w(x)=(1−F(x))^(3/2)[1/1000+(x−2)(3−x)], extending by constant endpoint values on either side. This fixed positive continuous density defines H(1/x)=x⁴w(x)². The only candidate mark is 5/2 by symmetry of w φ′(F). Rotate as in TWO-005 with p=1/8. If l,r denote intersections with Mx and the constant, differentiation at zero gives l′=(2−5/2)/(M−p)=−4 and r′=−(3−5/2)/p=−4. Differentiating the first derivative integral with moving limits therefore gives

    T″(0)=∫₂³ w φ″(F)(x−5/2)² dx − 1/500
          ≥ (3/4)∫₂³ (x−2)(3−x)(x−5/2)² dx − 1/500
          = 1/160 − 1/500 > 0.

Thus the stationary design permits a longer echo, and the local split and mixture construction applies. Two marks are necessary and sufficient. On this same source w=1 needs just one. The ruler changes the minimum count without changing the reference clocks.

## TWO-007 · Exact criterion for the remaining rulers

For interior shells with centroid marks, examine only envelopes

    U_s(x)=min(Mx,F(b), min_i {F(m_i)+s_i(x−m_i)}),  0≤s_i≤M,

requiring equality at both bracket ends and every mark. These conditions are finitely many closed linear inequalities on s. Every matching G lies below such an envelope by support, and each admissible envelope is a matching positive shell lift (slope drops, with endpoint masses to supply any missing initial or terminal slope). Hence the saving is possible exactly when F uniquely maximizes T among the envelope functions. A distinct tied envelope is an alias. A larger value yields an alias by mixing with a local split. If F uniquely maximizes, strict monotonicity excludes all other G including those below an envelope. This reduces the general decision to a compact finite-dimensional optimization. Evaluating it for general w remains open here.

## TWO-008 · The saved mark has a sharp resolution cost

For the nondecreasing w case with all shells interior and exact centroid marks, let δ=T(F)−T(G). Then W₁≤C√δ for a finite reference-dependent constant. No exponent greater than 1/2 works uniformly even locally. This contrasts with the linear guarantee for all nodal marks in TWO-003.

To see this, take the supporting envelope U of TWO-007. In level coordinates its inverse is the maximum of lines L₀=t/M and L_i=m_i+(t−F(m_i))/s_i. All s_i are bounded below by (F(b)−F(m_i))/(b−m_i)>0. Let Q be the largest reciprocal of these lower bounds and 1/M. On the reference level interval I_i=[F(z_i),F(z_{i+1})] (I₀=[F(a),F(z₁)]), put r_i=X_U−L_i≥0. The centroid cancellation gives

    δ ≥ T(F)−T(U) ≥ c ∑ ∫_{I_i} r_i dt,   c=min w φ′(F(a)).

Each r_i is Q-Lipschitz as line slopes are in [0,Q], and bounded by Q times the total level range R because the lines meet the inverse at their own marked levels (including the initial level for L₀). Thus at either end of an interval of length d its value v satisfies v²≤max(4Q,2QR/d)δ/c. Indeed integrate at least v/2 over min(d,v/(2Q)). At each join the difference between adjacent L values is consequently O(√δ). The first line is fixed. Since each next line passes through its prescribed centroid and the join level differs from that centroid level, induction bounds |1/s_i−1/p_i| by O(√δ), hence also |s_i−p_i| and ‖U−F‖∞. Further, T(U)−T(G)≤δ gives ∫(U−G)≤δ/c. As U−G vanishes at the ends and is M-Lipschitz, its maximum is at most √(Mδ/c) by integrating the triangle below the peak. Finally D=G−F is concave on each of k+1 gaps, so its total variation is at most 4(k+1)‖D‖∞. This is the desired transport bound.

Rotate any single gap line by ε as in TWO-005. Away from O(|ε|)-width join regions the change on that gap is exactly ε(x−m_i), giving W₁ at least a fixed positive multiple of |ε|. The linear echo term cancels by placement, the join regions contribute O(ε²) since the amplitude is O(|ε|), and φ has bounded second derivative on the attained range. Thus δ=O(ε²), establishing sharpness.

## TWO-034 · Unit radial ruler, two shells always save one mark

The monotone-density theorem does not by itself cover H=1, since then w=x⁻² decreases. In this important case **every two-interior-shell reference can still be certified with one centroid and one full echo**. With three shells the answer changes (TWO-035).

Use TWO-007. The middle supporting line rotates about the fixed mark. Its slope p lies in an interval with 0<p<M. In its interior, take any stationary orientation and rescale reciprocal radius by its left intersection with Mx. Keep this rescaling fixed when differentiating. The active interval now runs from 1 to L>1, the middle lift is a+px, and the mark is at m. Set r=p/(1−a), 0<r<1/L, H₀(x)=(1−rx)^(−1/2), f=H₀³, I_j=∫₁ᴸ x^(−j) f(x) dx. Stationarity gives m=I₁/I₂.

The second derivative of transit, multiplied by p and divided by the positive constant (1−a)^(−3/2)/2, is

    ∫₁ᴸ x^(−2) f′(x)(x−m)² dx
      − L^(−2) f(L)(L−m)² − p/(M−p) f(1)(m−1)².

Indeed the join velocities under slope rotation are (1−m)/(M−p) and −(L−m)/p. Integrating by parts and using stationarity gives

    2m² I₃−2m I₂−[1+p/(M−p)] f(1)(m−1)².

Even dropping p/(M−p) leaves a strictly negative quantity. Here is a reproducible algebraic certificate. Put u=H₀(L)/H₀(1), J=I₁/H₀(1), t=1/m. From the derivatives of H₀/x and H₀/x²,

    I₂/H₀(1) = 1−u/L + (3r/2)J,
    2I₃/H₀(1) = 1−u/L² + (5r/2) I₂/H₀(1).

Also J=2(u−1)+∫₁ᴸ H₀(x)/(x H₀(1)) dx. The remaining integral is strictly between 2(L−1)/(L+1) and u(L−1), by the logarithm lower bound and monotonicity. The negative of the reduced expression divided by H₀(1)m² therefore equals

    (r/2) Jt + r/(1−r)(1−t)² + t² − u(2t/L−1/L²).

For X=L−1>0, Y=u−1>0 and some Z>0 interpolate the two integral bounds:

    d=(L+1)(1+Z),   N=2(u−1)d+(L−1)(2+u(L+1)Z),
    A=u²−1,   C=Lu²−1,   S=2CLN,   T=2Cd(L−u)+3ALN.

Then J=N/d, r=A/C, t=T/S. Multiplication by d S² L²(C−A) yields

    A T L³ N²(C−A) + d A(S−T)² L² + d(C−A)[L²T²−u(2LTS−S²)].

In X,Y,Z the expansion has 297 positive coefficients and no negative ones (signpoly.py → signpoly.log, last row). Thus every stationary orientation is a strict local maximum. Two such maxima would force an intervening stationary minimum. Since the reference slope is interior and stationary, it is the unique global maximizer. This includes the boundary orientations by continuity and the derivative signs.

The installed menu supplies no coefficient-sign audit for this rational substitution. The exact integer polynomial script checks the displayed identity's expanded sign. Weaker substitutions left mixed coefficients. initial_poly.py and initial_poly.log retain an early denominator-clearing error in the nonunit-d branch. signpoly.py includes the missing d multipliers, with the first two rows showing why both integral bounds were useful. No prior sign conclusion is used.

## TWO-035 · Three shells can require every mark even with H=1

On [1/2,101] use atoms at 1,75,100 of masses 1/2, p/1000 and 999p/1000 respectively, p=49/10000. The first moment is 0.9898775. The only two possible marks by TWO-005 are approximately 6.254687792932 and 93.718832773243. Denote their exact coordinates and lifts by (m,t),(m₂,t₂). Let F₁=F(1), F₂=F(75), F₃=F(100), M=1/2+p.

In inverse coordinates rotate the first inter-shell line to slope v=1/p+h/(F₁−t) about its mark. Keep the second join level F₂, hence its location becomes x₂=m+v(F₂−t). Rotate the second line to v₂=(m₂−x₂)/(t₂−F₂) about its own mark. Intersect the first with X=t_level/M and finish the second at F₃. Thus the marks are exact by construction. For h=1/10 the new shell locations are approximately 0.9990007982, 73.6917336497, 100.4389931693. The slopes 1/M<v<v₂ give positive masses. SAMcalc encloses the excess time in [0.000000129404911633912248,0.000000129404911633912249]. A local split of an original shell gives a shorter echo. Interpolating produces a distinct exact alias. Consequently three marks are necessary and sufficient.

For replication see witness.py → witness.log, importing curvature.py. With affine lift a+bx and A=1−a substitute u=√(A−bx). Over the resulting ordered u interval write H_j=∫du/(A−u²)^j. Then H₁ is the endpoint difference of log((√A+u)/(√A−u))/(2√A), and
2(j−1)A H_j=[u/(A−u²)^(j−1)]+(2j−3)H_{j−1}. For moments I_j=∫x^(−j)(1−a−bx)^(−3/2)dx one gets I_j=2b^(j−1)Z_j with Z₀=[−1/u] and Z_j=(Z_{j−1}+H_j)/A. Transit is 2b H₂. The code also checks h=.0001,.001,.01, all positive. The reference and all candidates use the same ruler. This is an exact model counterexample with the signs certified by interval evaluation.

The search that found it used inverse-line perturbations continuous at interior join levels. In level coordinates W=const−1/x, the negative integral curvature has magnitude Σᵢ 2p_i ∫x^(−3)φ′(F) δX_i² dx. An initial unit displacement incurs positive join curvature φ′(F₁)/(1/p−1/M) at x=1 from the moving intersection. All internal join terms vanish for continuous perturbations, and the terminal level is fixed. curvature.py → curvature.log and plain.py → plain.log give the ratio of these magnitudes. One-segment trials stayed below 1. The example above gave [1.004891954,1.004891955], prompting the direct finite check. The finite construction stands independently of the search.

## TWO-036 · For every k≥3, both counts occur with the same unit ruler

To retain the counterexample for larger k, insert k−3 fixed distinct nodes strictly between 1/2 and 1 with tiny positive masses. Subtract their combined reciprocal first moment from the mass at 1. The two old inter-shell intervals above 1 retain their original lifts and centroids. In the witness replace the initial Mx line by the last incoming line at 1, and retain all earlier segments unchanged. Its intersection moves continuously with h. To ensure it stays beyond the newest centroid, choose the extra nodes below 3/4 and choose a sufficiently small fixed h with positive excess. This exists by the strict curvature ratio at zero in TWO-035. The limiting centroid of the gap ending at 1 lies strictly below 1. For sufficiently small inserted masses the mark remains on the unchanged part and positivity and the strict excess persist by continuity. The local split argument still applies.

Conversely fix any k interior sites, any positive continuous w and any positive reference proportions. Scale total mass M down. For sufficiently small M all k−1 centroid marks suffice. Here is a quantitative criterion. Put L=b−a, c₀=min w φ′(F), c₂=max w · max_{[0,F(b)]} φ″. Take the support lines L_i of TWO-007 and the initial and terminal lines, and use each on its corresponding reference interval. Write E=L_i−G≥0, B=L_i−F there. Let g_j be the absolute jump of the selected lines at node j. At least one adjacent E value is ≥g_j. On that side E is M-Lipschitz and vanishes at the mark (or outer bracket endpoint). The triangles at different ends therefore have disjoint interiors and ∑g_j²≤2M∫E.

Let K bound ‖B‖∞/(Σg_j²)^(1/2). Such a constant follows by propagation from the zero initial line difference. The incoming absolute difference plus g_j bounds the next absolute difference at the left end. Multiply by the right-to-left centroid distance ratio to reach the right end. These ratios stay bounded as M→0 by continuity of centroids and positivity of w. If all jumps vanish this recursion forces B=0. Since E≤ML,

    ∫(G−F)² ≤ 2∫(B²+E²) ≤ 2 ML (2K²+1) ∫E.

Centroid cancellation removes ∫wφ′(F)B. Taylor's inequality gives
T(G)−T(F)≤[−c₀+c₂ ML(2K²+1)]∫E.
A negative bracket forces a strict maximum unless E=0 and hence G=F. It is negative at sufficiently small M. In particular at the same three sites, lowering the common mass scale can change the number of required marks. This supplies a sufficient regime for general rulers without solving the full envelope optimization.

## II · Angular recognition with an unknown ruler

## TWO-038 · A receiver that works without knowing the ruler

Volume I p. 13 gives a way past the common-ruler assumption. Use **three direct impacts and one signed scalar total**. This requires continuously registered radius-dependent weights, a different instrument from fixed annular totals. The reference shell positions need not be clocked. Even an unknown positive ruler that varies between preparations cannot hide a different lift in this test.

As before use the bracket, total mass M and first moment T<1. The emitter at a has known N_e²=1−Ma. For a tested lift G put λ=x²(1−G)/N_e² and take fixed squared impacts 0<α<γ<β with βλ<1 throughout; for example choose β b²/N_e²<1 to cover the class. Write dP₀=N_e w dx/√(1−G) and dA_s=λ dP₀/√(1−sλ). The same unknown positive continuous ruler is used across channels on each preparation. Set

    v=dA_β/dA_α=√((1−αλ)/(1−βλ)),
    θ=(γ−α)/(β−α),   h(v)=v/√((1−θ)v²+θ).

Then dA_γ/dA_α=h(v). This is the middle-impact concavity used in Run 69's angular correction. Instead of evaluating at a cell mean, precompute u(x)=v_F(x) for the reference. Measure

    S=∫ [h(u)−u h′(u)] dA_α + ∫ h′(u) dA_β − ∫ dA_γ.

Because h″(v)=−3θ(1−θ)v/((1−θ)v²+θ)^(5/2), the integrand relative to dA_α is nonnegative and zero exactly when v=u. Thus S=0 iff G=F, including folded profiles, since λ determines G at fixed x. This is a template test against a known F. It requires either a signed accumulator during calibrated passes or retained traces. A scalar output here does not mean pointwise radius registration is free.

## TWO-039 · Sharp stability and a split-shell measurement

Assume common upper and positive lower ruler bounds and a uniform direct-crossing margin. Compactness of the ranges, the formula for h″, and the nonvanishing derivative of v in G give positive constants c,C with

    c ∫(G−F)² dx ≤ S ≤ C ∫(G−F)² dx.

As D=G−F is M-Lipschitz, zero at the endpoints, H=‖D‖∞ implies ∫D²≥2H³/(3M). Its variation is at most 4(k+1)H by gap concavity, so W₁≤4(k+1)(3MS/(2c))^(1/3). Splitting one interior atom equally by distance ε gives a triangular deficit of height proportional to ε and width 2ε. Thus W₁ is proportional to ε and S to ε³, showing the cube-root exponent is sharp for this readout.

Example: [1/2,2], masses 1/8 at 1 and 3/2, H(r)=1, (α,γ,β)=(1/16,3/32,1/8). Split the first atom by ε=2^(−j). SAMcalc 4.1.0 angular.py → angular.log gives S/ε³ in [0.00000179747,0.00000181103] at j=2 and [0.00000168264609,0.00000168264614] at j=20, with analytic limiting coefficient in [0.0000016826460132104,0.0000016826460132105]. To avoid cancellation put d(v)=(1+v²)/2, A=(u³+v)/2. The identity

    A²d(v)−v²d(u)³=(u−v)²[u³(u+2v)+v(2u+v)]/8

rationalizes the tangent residual. Factor u−v by differencing the squared ratios. On each half of the triangle write x=1±εt. Bound the remaining coefficient on 256 subintervals by TernaryBall arithmetic and integrate the extracted weight (1−t)²/256 exactly. At ε=0 its two integrals sum to 1/384 times the limiting coefficient before weighting.

## TWO-040 · Why a finite bank of ordinary cells can miss the same change

Even arbitrarily many **finite** angular impacts in a finite grid of ordinary annuli, including radial times, can miss a small split if the unknown ruler is free. Here no interior lifts are supplied. On each common refinement cell the functions

    1,   λ/√(1−s_i λ)  for distinct positive s_i

are linearly independent on any nontrivial λ interval. Analytic continuation to zero and the first powers there give a Vandermonde system in the s_i. The reference λ is nonconstant on each open affine piece since x²(1−F) cannot be constant on an interval. Thus one may select interior evaluation points with nonsingular matrix, then nearby continuous bump functions with nonsingular integral matrix. After a sufficiently small mass-preserving, moment-preserving local split, the matrix remains invertible. Correct the density of dP₀ by those bumps to restore every original total exactly. The coefficients tend to zero with the split. Positivity persists and the corrected dP₀ defines a continuous positive ruler. Use disjoint bumps cell by cell, starting from the same original dP₀ globally. This covers finite adaptive tests by following the reference transcript. It does not allow interior clock readings or the continuously weighted responses of TWO-038.

## TWO-041 · Minimum channels for one linear total

Take k≥2 interior reference shells, no interior clocks, arbitrary positive ruler, and one fixed signed linear total with continuous weights. Three angular channels suffice by TWO-038. One channel even as a full trace can be matched by adjusting the ruler pointwise. With two, the linear total must vanish pointwise in density at the reference to separate it for every ruler. Otherwise any nonzero reference value persists in sign for close rivals, and rescaling the rival ruler matches the value. Thus up to sign the total is ∫g(x)(v−u)dA_α. If g vanishes on all inter-shell gaps, pooling is invisible. Otherwise a global inward pooling toward the mean increases lift strictly in the inter-shell interior, and a global outward split toward bracket endpoints decreases it strictly there. For example use the point mass at the common mean and the endpoint measure of that mean. These give opposite signs on a neighborhood where g is nonzero. Concentrating positive rulers there gives opposite integral signs. Interpolate the preparations and rulers continuously to match zero with a distinct measure (for the open mixture, endpoint mass is positive). Thus two channels cannot suffice for this one-total task.

## TWO-042 · Spending more outputs to save an angular launch

For two impacts consider signed totals ∫g_i(x)(v−u)dA_α with analytic weights g_i, initial knowledge of F, and arbitrary unknown positive ruler. Exactly 2k−1 such totals are necessary and sufficient for k≥2 interior sites. These are linear contrasts whose effective g_i are analytic, not a restriction on the piecewise-defined reference multiplier u.

Sufficiency uses monomials of degrees 0 through 2k−2. On the two outer gaps D≤0, while on each inter-shell gap concavity permits at most one positive interval. Hence D has at most 2k−2 sign changes. A polynomial with roots between successive sign regions turns v−u into a signed function of one sign after multiplication, with strict sign somewhere for distinct lifts. The moments detect it.

For necessity discard redundant g_i, leaving m≤2k−2. Vary independently the slope and intercept of each interior line in the lower envelope, leaving Mx and T fixed. Small perturbations preserve ordered distinct corners and positivity, with 2k−2 degrees of freedom. Also allow adding an extra atom of small mass at a new site, compensated by barycentric removal from its two neighboring atoms so the moments stay fixed. The measurement derivative in the original line parameters has columns given by integrals of the vector g times 1 or x on the individual gaps with a common nonzero density factor. Moving corners contribute no first-order boundary term because adjacent lifts agree. Select m distinct points, at most two per gap, whose g vectors are independent. This is possible inductively because restriction to any open gap preserves analytic independence. Concentrate a continuous positive ruler around these points. In the point-mass limit the derivative has rank m, by the two-column Vandermonde matrix on each occupied gap. Hence some actual positive ruler gives rank m. By the implicit function theorem, m line parameters can keep all outputs zero under addition of the new atom. For differentiation one may temporarily take signed small added mass; the final mass is positive. Thus a distinct positive source is invisible to that bank.

Allowing weights that vanish on whole intervals changes the cost. One continuous nonnegative weight positive on both outer gaps and zero elsewhere forces D=0 there, since its sign is fixed. Then on the k−1 inter-shell gaps there are at most 2k−4 sign changes. For k=2 the single arch has one sign. For k>2 the first and last gaps each allow at most one change, the others at most two (including transitions across zero nodes by merging zero intervals, or by adding a tiny positive tent spanning the two outermost shells before counting strict alternations). Thus 2k−3 further power moments suffice. This gives a 2k−2 construction in the continuous class. TWO-043 sharpens this initial construction.

## TWO-043 · Sharp two-impact count with arbitrary continuous linear weights

The continuous-class question in TWO-042 has an exact answer. With **k≥2 interior shells the minimum is 2⌈k/2⌉ signed scalar totals**. For even k this is k. For odd k it is k+1. This permits arbitrary fixed continuous vector coefficients A,B in

    ∫ A(x) dA_α + ∫ B(x) dA_β,

followed by any decision rule. The instrument must distinguish the specified reference from every other positive source with the two supplied moments for all positive continuous rulers, without knowing which ruler was used. Weights may use F and must be chosen before observation. The count measures stored linear totals, not the cost of continuous registration. The one-channel impossibility of TWO-041 applies even to a complete trace.

### Construction

Orient the basic contrast dC=u dA_α−dA_β so its density has the sign of D=G−F. Label the n=k−1 inter-shell gaps 1 through n. Select every even gap. Use a continuous window positive inside each selected gap and zero off it. For each selected gap read its local zeroth and first moments of dC against the window. When both vanish, its second moment is nonpositive and strictly negative unless D vanishes there. Indeed an arch has at most two sign changes. With fewer changes a linear polynomial already detects a nonzero function. With two changes multiply by the monic quadratic with roots there, which gives a negative integral. The lower terms vanish.

Use **one shared total** summing these second moments and the unweighted-by-powers contrasts windowed on both outer intervals, where D≤0. A zero sum forces all those intervals to agree. Every unselected gap then has zero endpoints, hence D≥0 there. One last total summing positive windows on unselected gaps completes the test. The count is 2 floor(n/2)+2. This supersedes the longer continuous construction of TWO-042.

### Lower bound by deleting gaps

First quotient the output space by U, the span over x of A(x)+u(x)B(x). The projected measurement is a vector of pure contrasts with coefficient g(x) the projection of B. A ruler change can supply every infinitesimal output in U at the reference, by smooth localized variations near independent evaluations. This observation will lift a derivative rank test to the original outputs.

For a subset S of inter-shell gaps let r(S) be the dimension of the span of g on their open interiors. Initially all gaps are available, with two free line parameters per gap. At later stages keep the lift exactly unchanged outside S. Now each surviving gap i has d_i free parameters equal to the number of its neighbors still present. At an edge of a surviving component the endpoint value must stay fixed, leaving one free line parameter if the other end is free, zero if both are fixed. The moving intersections within a component are allowed. Small perturbations preserve positive slope drops and ordered corners. Initially, when exterior atoms are interior to the bracket, both extreme joins may move along their original exterior lines.

For any nonempty current S, if for all T⊆S

    r(T) + Σ_{i∈S outside T} d_i ≥ r(S),

one can choose r(S) independent g evaluations using at most d_i points per gap. To see it, create d_i copies of the evaluation set on each gap and adjoin a common auxiliary subspace of dimension Σd_i−r(S). Every subset of copies spans at least its own size, by the inequality applied to its represented gaps. Independent representatives exist by induction: for a proper nonempty tight subset choose its representatives first and pass to the quotient by their span, while if all proper inequalities are strict choose any nonzero representative and quotient by its line. The one-copy case is immediate. At most the auxiliary dimension many representatives can be auxiliary, so the required original evaluations remain.

Concentrate a positive ruler near these points. The projected line derivative has rank r(S), since the local factors 1,x give invertible two-point blocks and an anchored single linear variation is nonzero inside its gap. More explicitly the limiting derivative is the independent evaluation matrix times a full-row-rank block matrix with nonzero density multipliers. The rank persists for a genuine continuous positive ruler. Variations of that ruler supply U as above. At the initial step moving extreme joins can change the lift in the exterior regions where g may be nonzero. **For the initial step take the full projected output rank r₀ over the whole bracket as the target on the right**, with r(T) still computed on the gap interiors. The same selection proof holds with r₀ replacing that right side. For later steps the changed lift is confined to S. Thus whenever the rank test succeeds, the derivative spans every possible changed output direction. The implicit-function construction in TWO-042 now adds one new atom within S, compensates its moments, and keeps the entire original output unchanged by small line and ruler variations. This contradicts success, including the case of zero projected rank.

Therefore the test must fail at each stage. Initially there is a remaining subset S₁ with

    r₀ ≥ 1 + 2(n−|S₁|) + r(S₁).

Possibly S₁ is all gaps, reflecting a separate exterior constraint. Subsequently, on each nonempty S there is a strict subset T with r(S)≥1+Σ_{i∈S outside T} d_i+r(T). Iterate to the empty set. Each stage costs one, and each adjacency between consecutive gaps costs at least one when its first member is deleted. Simultaneous deletion costs an additional one per such adjacency. A path endpoint deleted in stage one costs one extra for its free exterior side. A one-stage deletion costs 2n+1. With two or more stages the count is at least n−1+2=k. Equality needs exactly two stages, strictly alternating deletions and both path endpoints retained until the second stage. This requires odd n. For n=1 the two exterior sides are counted separately. The lower bound matches the construction.

## TWO-044 · Occupied bracket endpoints

If k≥3 and at least one bracket endpoint carries mass, the sharp count becomes k. The initial degree d_i now loses a parameter at each fixed bracket end. The adjacency argument still gives k for two or more stages, and one stage costs at least 2n−1≥k. For odd n use the same even-gap construction. For even n select alternating gaps ending at an occupied boundary. That selected end gap has a known zero at the boundary, so only one local zeroth moment is needed. If it vanishes the first moment has a fixed sign by the single possible sign change. Orient it to be nonpositive and include it in the shared sum. This saves one total. For k=2 one occupied endpoint still requires two totals, while two occupied endpoints need just one by concavity. The same rank argument covers those cases.

## TWO-045 · Which three launches give the best guaranteed contrast?

Here the task and cost are precise. The true optical value t and the reference u can each lie anywhere in [L,U], 0<L<U. Choose any finite bank of **squared** impacts s∈[a,b] with 0<a<b<1/U before measuring. At a registered radius use coefficients c_s(u) depending only on the template value and the bank. Normalize ∑|c_s|≤1, the worst additive error gain for independently bounded angular-density errors. In units of radial time, the response is

    G(t,u)=Σ c_s(u) t/√(1−st).

Require zero and zero first derivative at t=u. Maximize the infimum of G/(t−u)² over the full square with diagonal limits. This is a sensitivity criterion per unit radial time, with reference coefficients precomputed and reused. It does not include travel or launch cost. **Three launches attain the optimum over arbitrary finite banks**, and the local worst case at the smallest reference controls the entire nonlinear range.

At fixed u put x_i=(1−s_i u)^(−1/2), X_i=x_i². The two constraints are Σc_i x_i=Σc_i x_i³=0. The diagonal score is 3Σc_i x_i⁵/(8u) by Taylor expansion. Any finite-bank maximum with positive value is attained on at most three sites. Split positive and negative coefficients and fix total mass one. With three linear equalities, any support larger than three has a nonzero null perturbation. Move in a nondecreasing direction to delete a coefficient. Opposite signs on one site would waste normalization. Fewer than three distinct sites give zero.

For three sorted sites use coefficients proportional to 1/[x_i ∏_{j≠i}(X_i−X_j)] normalized to unit absolute sum. Put δ_i=∏_{j≠i}|s_i−s_j| and H(u)=Σ1/(x_i³ δ_i). Indeed X_i−X_j=u(s_i−s_j)X_i X_j, so the sum of absolute unnormalized coefficients is H(u)/(u²∏X_i). The diagonal value is

    J(u)=3u ∏X_i(u)/(8H(u)),

strictly increasing. In fact for t≠u the normalized score is

    3t ∏X_i(u)/(8H(u)) · E[(Σ θ_i a_i)^(−5/2)],
    a_i=(1−s_i t)/(1−s_i u),

where θ is uniform on the three-coordinate probability simplex. Indeed Σc_i x_i times the function [1−(t−u)(X−1)/u]^(−1/2) evaluated at X_i is its second divided difference times u²∏X_i/H(u). Integrating the second derivative over the simplex gives that divided difference (integrate first along one coordinate for a first-difference subtraction, then along the other). For t≥u all a_i≤1, so this score is ≥J(u). For t<u change variables to η_i=θ_i a_i/Σθ_j a_j. The Jacobian of the inverse on two free coordinates is (∏a_i)^(−1)(Ση_i/a_i)^(−3). The expectation becomes (∏a_i)^(−1) E[(Ση_i/a_i)^(−1/2)]≥1/∏a_i. Since H(u)≤H(t), the score is at least J(t). Thus optimizing at L suffices for all departures.

### TWO-046 · Explicit bank and measured gain

Let B=(1−bL)^(−1/2), r=√((1−bL)/(1−aL)). Scale the three x values by B. The largest normalized value must be 1 by homogeneity of degree five. Write the other two as y,z with r≤y<z<1 and d=z−y. The diagonal optimum is 3B⁵/(8L) times the maximum of

    E=yz(1+y)(1−z)d/(1−d).

This follows by substitution of the three normalized weights. With m=(y+z)/2 the product before d/(1−d) is (m²−d²/4)((1−d/2)²−m²), at most (1−d)²/4. The unconstrained optimum 1/16 is reached at d=1/2, y=(√5−1)/4, z=(√5+1)/4. For r larger than this y, the active constraint is y=r. Indeed every interior stationary point would have the two factors equal by differentiation in m, then d=1/2. The edges d=0 or z=1 have value zero. The unique remaining z solves

    z(1−z)=(2z−1)(z−r)(1−z+r).

The log derivative in z decreases strictly since 1−z+r>1−z. Convert back with s=(1−1/(Bx)²)/L for normalized x=y,z,1.

SAMcalc design.py → design.log compares the minimax score with using squared impacts a,(a+b)/2,b, applying optimal signed weights to each design.

| [L,U] | [a,b] | optimal squared impacts, rounded | score ratio |
|---|---|---|---:|
|[1/4,16/5]|[1/16,1/8]|.0625, .0940624950, .125|1.00010001|
|[1,51/50]|[1/10,19/20]|.4763932023, .9236067977, .95|10.05360665|

The gain depends on the available direct-crossing range. These ratios concern the stated deterministic contrast bound, not a measured signal-to-noise ratio on a physical instrument.

### TWO-081 · Normalization correction

An earlier transcription in TWO-045 used x_i instead of x_i³ in H. The two factors of X_i in the product of differences leave an extra X_i after extracting ∏X_i, giving the cube in the corrected expression. H is still decreasing. TWO-046 and design.py use the direct normalized x-coordinate formula E and are unchanged. normalize_check.py → normalize_check.log checks the two zero moments, both correct expressions for the score and disagreement with the earlier factor on 1,140 rational triples.

## TWO-047 · Sharp resolution on ordinary angular grids

Return to the unweighted cumulative readings on p. 13 of Volume I. Fix the bracket, M, T, a finite shell reference, a uniformly direct pair α<β and bounded positive continuous rulers w with a common positive lower bound. Let r be a fixed nonnegative integer, with derivatives through r uniformly bounded and continuous in x. Let h denote mesh spacing on a uniform grid (bounded-ratio quasiuniform meshes work as well). Suppose corresponding cumulative angular values differ by at most δ at every registered mark. Then

    W₁ ≤ C [ h^(1+r/2) + √δ ].

For a reference having an interior atom where the optical profile has nonzero one-sided derivatives, both orders are sharp when ruler variation is allowed about an interior point of the bounds. This remains sharp for any fixed finite set of extra direct angular impacts, even including cumulative radial times. Constants may depend on the fixed reference, bounds and channels. The result concerns deterministic cumulative errors. Two sources fitting a common ±δ display can differ by 2δ.

### Upper bound

By keeping a subset of the marks we may work with mesh H comparable to max(h,√δ). This uses cumulative values, so errors do not add up along omitted cells. It suffices to consider small H. Set A=max_cell average |D|, D=G−F, and let W be the difference of the two ruler densities. Write f_G w for the first angular density with f_G=λ_G N_e/[√(1−G)√(1−αλ_G)]. Let w₀ be the reference ruler. On this compact direct range f_G is bounded above and below and uniformly Lipschitz in G. The first channel gives

    |∫cell f_G W| ≤ 2δ + C H A.

There is thus a point on every cell with |W|≤C(δ/H+A) by the weighted mean value theorem. For r≥1 interpolate W from r such points in alternate nearby cells, so separations are at least a constant times H. The degree r−1 interpolation remainder and bounded basis values give ‖W‖∞≤C(δ/H+A+H^r). At the ends use one-sided stencils. For r=0 the bound holds by boundedness.

Let v_G be the two-angle ratio and u=v_F. In each cell subtract u at its left end times the first angular discrepancy from the second. Since u varies by O(H), this yields

    |∫cell f_G w (v_G−u)| ≤ C [δ + H² (A+H^r)].

Indeed the remainder is bounded by the oscillation of u times ∫|f_G w−f_F w₀|. Now u−v_G equals D times a uniformly positive bounded factor. Thus every cell contains a point with |D|≤B=C(δ/H+H A+H^(r+1)).

To prevent hidden cancellations, use concavity on each reference gap. At any point extrapolate from two such small-value points strictly to one side within the same gap, separated by at least a mesh unit and within a fixed multiple of H. This is possible once H is small compared with the shortest fixed gap. Concavity bounds D **above** by a constant times B even near a knot. Combining this with the signed integral bound on each cell bounds its average negative part by C B too. Hence A≤C B and, absorbing the H A term, A≤C(δ/H+H^(r+1)). There is no need for alignment at the knots.

If ‖D‖∞ exceeds a constant times MH, Lipschitz continuity bounds it by C A using the cell containing the peak. Otherwise the triangle of width comparable to ‖D‖∞/M under the absolute peak meets only boundedly many cells, giving ‖D‖∞²≤C M H A. In both cases use δ≤O(H²) and the variation bound of TWO-008. This gives the stated result.

### TWO-048 · Matching lower constructions

Split an interior atom equally by ε. Its transport distance is the displaced mass times ε. With the same ruler every cumulative channel changes by O(ε²) because the triangular deficit has area O(ε²). This gives the √δ obstruction even with continuous radius registration and bounded fixed channels.

For the mesh obstruction set ε=η h^(1+r/2) with η a small constant. Restore the perturbed readings exactly by varying the ruler in affected cells only. Here are details controlling the otherwise ill-conditioned moment matrices. Include the radial channel if desired. Take the finite analytic basis of functions of λ in TWO-040, and use the value at the split knot as expansion center. Linear elimination on Taylor series gives a basis with distinct leading orders m_i≥0 by independence. Divide each by h^m_i. On the affected cells the resulting functions are O(1) with derivatives in λ bounded by C/h, since |λ−λ_center|=O(h). After division by cell length the change in each integral with unchanged ruler is therefore O(ε²/h²). The smooth positive factor converting w to dP₀ contributes only O(ε²/h).

In each affected cell choose a subinterval of length comparable with h on a single unperturbed side away from the split. This is possible also for a knot inside a cell by choosing η small. In scaled position about the knot the basis converges there to distinct powers of a nonzero linear function, times nonzero factors, since the corresponding one-sided λ derivative is nonzero. The limiting functions are independent on any such interval. One may use an interior smooth bump times each limiting polynomial as correction shapes. The resulting Gram matrices have uniformly bounded inverses by compactness of the allowed scaled subinterval positions and lengths. Hence exact integral matching needs ruler coefficients O(η² h^r). Their derivatives through order r are bounded by Cη² after scaling back. They preserve positivity and the declared margins for small η. Corrections vanish near cell boundaries, and varying the ruler acts linearly on every channel. This construction is an exact alias, not a first-order cancellation.

### TWO-049 · SAMcalc mesh witnesses

On [1/2,3/2] put mass 1/4 at 1, w₀=1, α=1/16, β=1/8. Take h=2^(−k), k=2,4,8,12,16,20, r=0,1,2 and η=1/16. In each adjacent cell use t=|x−1|/h and the bump 64u³(1−u)³ on affine copies of [0,1] mapped to [1/4,1/2] and [5/8,7/8], zero elsewhere. The two equations are first angle and (second angle minus reference knot ratio times first angle)/h, both divided by cell length. mesh.py → mesh.log uses direct SAMcalc 4.1.0 TernaryBall enclosures at 100 ternary places with 64 subintervals per integral and exact integration of the polynomial bump weights. Ratio and square-root differences on the split are rationalized before bounding. In 36 side-specific solves the absolute determinant exceeds 0.000117 and each correction coefficient divided by h^r is below 0.00838 in magnitude. The test uses real coefficients defined by those linear solves. The logged intervals enclose them. The change in W₁ is ε/4.

### TWO-050 · A different grid when the reference is known

For a specified reference the instrument can spend marks near the support and inter-shell midpoints instead of meshing the full bracket. With only the positive upper and lower ruler bounds, choose an interval of width √δ adjacent to each such target mark and take both cumulative angles at its ends. Their increment ratio differs from the pointwise ratio by O(√δ) by Lipschitz variation and δ/√δ error amplification. Inverting this strictly monotone ratio gives lift error O(√δ) at each mark. On each inter-shell gap subtract the chord. The nonnegative concave arch is at most twice its midpoint value. On the outer gaps the difference from Mx or T is monotone. Thus W₁=O(√δ) using O(k) registered positions and fixed two-impact launches, matching the split obstruction. This requires placement at a known radius separation that shrinks with noise. At δ=0 a finite set of fixed ordinary cells still has the ambiguity of TWO-040.

## TWO-051 · The sharp two-angle count with square-root stability

In TWO-043's two-impact model with k≥2 interior shells, require one fixed continuous linear bank satisfying

    W₁ ≤ C ‖output difference‖∞^(1/2)

for every class of continuous rulers with common positive lower and finite upper bounds. C may depend on those bounds, but the bank does not. The reference and rival may use different rulers. The exact minimum is **2k−1** totals. No larger exponent works with finitely many bounded linear measurements by the split of TWO-048. Thus for k≥2 asking for the best error exponent changes the optimum count.

**Upper bound.** Use the power bank of TWO-042. In fact ∫|D| is bounded by a constant times the largest contrast. Otherwise normalize a violating sequence by its positive ∫|D|. The normalized contrast density is the corresponding normalized difference times a factor bounded above and away from zero. Its total variation is bounded below. Since the zeroth moment tends to zero, its positive mass is bounded below as well. Its positive density is uniformly bounded: within a fixed reference gap the normalized concave differences have absolute integral at most one. For each point use two separated subintervals to one side, each of length a fixed fraction of the gap, and pick points with bounded values there by averaging. Extrapolating the chord bounds the profile from above, uniformly to the gap ends.

Now choose the sign-matching polynomial of TWO-042 for each sequence member with leading coefficient ±1. Its coefficients stay bounded because the roots lie in a compact bracket and degree is bounded. Pass to a fixed degree and uniformly convergent subsequence with a nonzero limit. Integrals of the absolute polynomial times the absolute normalized density tend to zero by the moment assumption. Hence all positive mass must concentrate near the finitely many limiting roots, contradicting its bounded density. This gives the claimed linear integral estimate. Since D is M-Lipschitz and vanishes at both ends, ‖D‖∞²≤M∫|D|. Use the variation bound of TWO-008.

**Lower bound.** Suppose the bank has m≤2n totals, n=k−1. Use the ruler quotient U and g from TWO-043. Now *both* affine line parameters are available on each selected gap, even when the neighboring gaps are frozen. The difference from exact certification is that leakage of smaller order than the square of the perturbation suffices.

Choose a nonempty subset S of gaps minimizing r(S)−2|S| over all subsets, including empty. This is possible because the full set gives a nonpositive value. Then for every T⊆S,

    r(T)+2(|S|−|T|) ≥ r(S).

The independent-evaluation argument of TWO-043 gives a positive ruler with the two line parameters per selected gap spanning all projected directions in V=span g(S). In the original output space let E be the preimage of V under quotient by U. Adding ruler variations gives derivative onto E after projection to E. Vary the full lines on S in the lower envelope, leaving the other lines fixed. Introduce a new atom of small positive mass t strictly inside one selected gap with barycentric compensation from its two current neighboring atoms. By the implicit function theorem choose O(t) changes to the other parameters and ruler that keep the E component of the original measurements exactly fixed. All original slope drops stay positive. Changes in the measured integrals are continuously differentiable since moving-boundary terms cancel at continuous joins.

Inside S all changes already lie in E. Outside S, changing the ruler alone contributes only to U. The lift can change outside S only within O(t) of moved joins and there by O(t). The continuous coefficient projected modulo E vanishes at the original join, because it is zero throughout the adjacent selected gap. Hence the remaining output change is o(t²). But on a fixed subinterval around the inserted atom the derivative of D has a new jump of size t, with no other jumps there, so W₁≥const·t. The rulers remain in a fixed positive bounded class. This contradicts square-root stability.

### TWO-052 · Superseded shortcut

An interim idea was to add one plain contrast to the localized exact bank. It assumed that a normalized concave difference tending to zero in a neighboring open gap controls the shared endpoint from below. A thin negative boundary layer violates this inference. The rank argument above explains why that matters: leakage can be too small for the requested exponent. For even k≥4 or odd k≥5 the interim count is below 2k−1. The correct upper bound uses a global power bank. The incomplete route is retained in attempts/withdrawn_stability.md.

## TWO-053 · Complete stability tradeoff with spatially smooth weights

Let ω be a fixed increasing concave modulus on [0,b−a], positive away from zero, continuous at zero with ω(0)=0. Require all fixed weight differences over distance t to be O(ω(t)). Set Ψ(t)=t²ω(t). For k≥2 interior shells under the same universal ruler convention as TWO-051, the best possible order of worst transport ambiguity at absolute output discrepancy δ is

| Number m of two-impact linear totals | Best order |
|---|---|
| m<2⌈k/2⌉ | nonzero ambiguity even at zero error for some rulers |
| 2⌈k/2⌉≤m<2k−1 | Θ(Ψ⁻¹(δ)) |
| m≥2k−1 | Θ(√δ) |

Constants can depend on the bank and the ruler bounds. A lower obstruction means that for any proposed fixed bank some fixed bounded positive class realizes the adverse family. For Lipschitz weights the middle exponent is 1/3. For Hölder order α it is 1/(2+α). The middle row is already present for k=2 and k=3. Fixed extra channels and nonlinear preprocessing are outside this count.

The lower construction of TWO-051 has projected leakage O(t²ω(t)) because the projected coefficient vanishes at the boundary and obeys the modulus. Rescaling by fixed factors is harmless by concavity. The outer rows follow from TWO-043 and TWO-051. The power bank and its reference-weighted channels are Lipschitz.

For the middle upper bound take the TWO-043 windows equal to ω(distance to the nearer interval endpoint), zero outside. The effective coefficients obey the modulus by subadditivity and the fixed Lipschitz reference. The sum of absolute windowed masses on selected and outer intervals is O(δ). To see this, suppose it dominates δ along a sequence and divide all measures by that sum. In each selected interval the positive density stays bounded by the extrapolation argument of TWO-051: choose the two small-value points inside subintervals away from both ends where the window is bounded below. The negative part may concentrate. The first two moments tend to zero on each selected interval. Any selected interval retaining nonvanishing mass in absolute value must have positive mass bounded below. Pass to a subsequence with a fixed number of sign changes. With fewer than two changes, a matching polynomial of degree at most one gives a contradiction by the limiting-root argument of TWO-051. With two, use the monic quadratic with the sign-change roots. Its integral against the normalized contrast is strictly negative bounded away from zero by the same positive-density argument. Its lower moments vanish in the limit. Thus each nonvanishing selected interval contributes a strictly negative second moment. The outer intervals also contribute nonpositively, strictly if their mass persists. This contradicts the shared total.

On any of these intervals a peak of |D| of height z gives an absolute windowed mass at least const·z²ω(z) by taking a portion of length comparable to z inside the interval where the peak remains at least z/2 and distance to the ends is at least const·z. This uses the fixed M-Lipschitz bound and holds at small z (fixed larger peaks already cost positive mass). Consequently every node discrepancy is O(Ψ⁻¹(δ)). On unselected gaps concavity bounds the negative part by that endpoint error. Any larger positive peak gives a tent of comparable integrated weight after adding the endpoint error. The final shared total bounds all remaining peaks by O(δ+Ψ⁻¹(δ)). Total variation is controlled by the fixed number of gaps. This resolves the boundary-layer issue in TWO-052 quantitatively.

## TWO-054 · A third impact changes the full error-versus-storage law

For **any fixed finite set of at least three distinct direct angular impacts**, use the same model as TWO-053. Allow arbitrary continuous linear combinations across launches, with coefficients obeying ω. Define m₀=2 floor((k−1)/2)+1. The sharp ambiguity orders for k≥2 interior sites are

| stored totals | best order |
|---|---|
| 1≤m<m₀ | δ^(1/3) |
| m₀≤m≤2k−2 | Ψ⁻¹(δ) |
| m≥2k−1 | √δ |

For Lipschitz coefficients the first two rows coincide. A third launch compresses exact recognition to one number. Even unlimited fixed finite launches do not lower the 2k−1 storage threshold for the optimal square-root exponent.

**Construction.** Use TWO-038 in the first row and TWO-051 in the last. For the middle row keep the selected-gap zeroth and first moments from TWO-043 with the windows of TWO-053. In the shared second-moment and exterior sum subtract the nonnegative tangent score of TWO-038. Omit the last unselected-gap read. The normalized-mass argument of TWO-053 applies with the nonnegative score included in the normalizing sum. All nonvanishing contributions to the shared total have the same negative sign in the limit. Thus selected and exterior absolute windowed masses and the tangent score are O(δ). Endpoints are controlled as before. On every unselected gap a positive peak substantially exceeding the endpoint error gives a tent and hence a squared integral at least a constant times peak squared. The score controls that integral by TWO-039. This gives the middle bound, using √δ=O(Ψ⁻¹(δ)).

**Obstruction.** Write the output as ∫w(x) K(x,G(x)) dx, a vector with two bounded derivatives in the lift on a neighborhood of the reference. Quotient by U=span K(x,F(x)) as in TWO-043. Use g(x) equal to the quotient of the **lift derivative** K_G(x,F(x)), with the same modulus bound. For m≤2n, n=k−1, choose a largest minimizing S as in TWO-051 for r(S)−2|S|. Let V be the span on S, E its preimage. Choose a fixed positive continuous ruler w₀ and line and ruler directions giving derivative onto E. The ruler directions span U and the selected line derivatives lie in E, since their first-order variations vanish outside the selected gaps. No nonlinear term has been projected away in this derivative statement.

Split an atom at the endpoint of a selected gap by t. Its triangular lift change has height O(t), width 2t and integral magnitude proportional to t². The linearized output vector has norm O(t²), and its component outside E is O(t²ω(t)), since g at the endpoint belongs to V. Cancel the E component by a fixed right inverse of the derivative, using line and ruler changes O(t²). Implement the line changes first, then split the corresponding moved atom. The actual output error is O(t²ω(t)+t³). Indeed moving the triangle center O(t²) changes its integral in absolute difference by O(t³). The mass changes O(t²). The line perturbation differs from its first variation only in O(t²)-wide join strips of height O(t²), and Taylor remainders integrate to O(t³) since the split has squared integral O(t³). The ruler changes contribute only higher-order cross terms beyond their derivative. W₁ stays at least const·t by the triangle inequality because the original line shifts cost O(t²). Concavity implies ω(t)≥const·t. This gives the middle obstruction.

When m<m₀, |S|≥⌈n/2⌉ because r(S)−2|S|≤m−2n. Equality would require r(S)=0 and the full set to be another minimizer, contradicting largest size for n≥2. Thus S contains adjacent gaps. Split their common atom. Both sides now lie in S, removing the projected linear leakage entirely. The remaining O(t³) gives the first row. When n=1 the first row is empty. The universal split obstruction of TWO-048 finishes the last row.

## TWO-055 · Lean algebra checks

Lean 4.37.1 via LM11D/lean-check accepted Center.lean (Center.log exit 0). Shell.centered_sign verifies the full sign step of TWO-034 given the two moment identities, expression for r, positivity and the stated interval for J. This includes the 297-term polynomial positivity check. Shell.tangent_factor verifies TWO-039's difference factorization, and Shell.triple_bound verifies E≤1/16 in TWO-046. The six printed axiom reports contain only propext, Classical.choice and Quot.sound. LEAN_INDEX.md records precise scope and prior failed tactic corrections. The moving-join calculus, moment derivations and optimality arguments are given analytically here.

## III · What the Run 69 display distinguishes

## TWO-056 · The actual Run 69 record rejects a specified rival even with a free ruler

The k=4 inner-spread angular record on 192 annuli distinguishes the Run 68 outer-spread preparation at the recorded 10⁻⁹ error even if the latter can choose **any positive continuous radial ruler**. With zero set at the first mark, the infimum per-mark discrepancy for that rival is about **0.000223544054**, over 223,544 times the recorded tolerance. This is a new comparison of a fixed retained display with a specified alternative. It is compatible with TWO-040, which constructs arbitrarily close alternative sources rather than testing this fixed pair.

Reproduction roots relative to $PROJECT/GEN7:

* Run_68/duck_run_20261205T112436Z/peers/ONE/evidence/unit_anchor_v2.py, preparations(4), and GENERAL_RULER_ANGULAR_TRANSFER.md, opening equations.
* Run_69/duck_run_20261205T132143Z/peers/ONE/evidence/angular_cells.py, constants, affine_segment, recorded_marks and output specification. The retained input is two_impact/marked_angle_record.json with SHA-256 460fa72f335445ebc0dfd6ff4dacf8c1d137438a17d22c2d717e93ef641cdd01. Parent engine key ONE_R69_TWO_IMPACT_ANGULAR_CELLS returned COMPLETED (two_impact/ONE_R69_TWO_IMPACT_ANGULAR_CELLS.return.json). Archived source was read only.

Use that record's coordinate t=1−1/y, cuts t_i=1/8+i/512 and normalized cumulative angles N_e Φ/B at normalized squared impacts 1 and 4. Here F₀ denotes squared lapse, so watch the change of convention from lift. On the bracket the outer spread has

    F₀(t)=25t/32 + (t−1/4)₊/8 + (t−3/8)₊/8,
    w₀=F₀(t)(1−t)²,   ratio R(t)=√((1−w₀)/(1−4w₀)).

The translated spread begins beyond the observed interval. Each angle has density G(t)/√(1−s w₀), where the same G=√(H F₀)>0 multiplies both. For each retained interval let L_i,U_i denote the minimum and maximum of R. Evaluate at endpoints, intervening cuts and the two possible interior extrema (1+2/29)/3 and (1+5/33)/3 in their respective pieces. On the first piece 1/3 is outside. The origin and endpoint values match the retained coordinate convention.

An increment pair (a,b) is attainable exactly when a>0 and L_i a<b<U_i a. Necessity is the positive weighted mean. For sufficiency start with a uniformly small positive background on the entire path. In each interval add two continuous bumps with average ratios straddling the desired ratio. Positive amplitudes solve the two linear equations. This gives a single continuous common ruler. Consequently closed wedges give the exact infimum, even when a boundary ratio requires a limiting sequence.

### TWO-057 · Matching lower and upper certificates

Let A_i,B_i be the recorded cumulative values and x_i,y_i the adjustments. The cost is max_i max(|x_i|,|y_i|). In the origin-fixed model x₀=y₀=0. In the free-offset variant one separate additive offset is allowed per angular channel, so the first pair of adjustments also lies anywhere in the error box. Each positive increment imposes

    U_i(x_{i+1}−x_i)−(y_{i+1}−y_i) ≥ g_i,
    g_i=B_{i+1}−B_i−U_i(A_{i+1}−A_i).

The following dual uses only i=0,…,125. Start λ₀=1. For j₀≤i≤118 take λ_i=λ_{i−1} U_{i−1}/U_i, otherwise carry the previous weight. Here j₀=1 with fixed zero and 54 with free offsets. Put v_i=(λ_i U_i,−λ_i). Summing the inequalities gives the lower bound

    E = Σ λ_i g_i / (‖v₁₂₅‖₁ + Σ_{i=1}^{125} ‖v_i−v_{i−1}‖₁ + c),
    c=0 for fixed zero, ‖v₀‖₁ for free offsets.

It is attained in the closure. Start at zero or (−E,E) respectively. At each next mark j≤126 impose equality in the upper constraint. Set x_j=−E before j₀, y_j=−E from j₀ through 118 and x_j=E afterwards. Solve the remaining coordinate. These choices saturate the nonzero components of the summed dual (the signs follow from increasing U up to the peak and decreasing U thereafter). Hence y₁₂₆=−E by the defining dual equality. The smallest remaining free-coordinate slack before the end is >6.93×10⁻⁸. Keep adjustments constant after 126. All later ratios are strictly admissible. The first increments stay positive since every recorded channel-1 increment exceeds 2E. Approximating the boundary ratios by interior ones gives the infimum.

SAMcalc 4.1.0 dual.py → dual.log with 140 ternary places gives

| origin | lower | upper |
|---|---:|---:|
| fixed | .0002235440539928231280367 | .0002235440539928231280368 |
| free | .0001144590242504122627799 | .0001144590242504122627800 |

The independent discovery calculation polygon.py → polygon.log propagated reachable error polygons, adding the allowed wedge minus the measured increment and clipping to the next box. Existing supporting half-planes survive only in directions nonpositive on the wedge, with the two wedge normals added. Backtracking with slightly contracted wedges gives errorsTrue_1.json and errorsFalse_1.json at slightly higher budgets. The direct dual and primal formulas above establish the sharp values without depending on polygon convergence.

### TWO-058 · Exactly which marks preserve the full margin?

The first **127** positions 0 through 126 suffice and every one is required in the free-offset model. In the fixed-zero model the same prefix suffices, counting the zero as supplied and requiring all 126 noninitial reads. The dual certifies sufficiency. For each required position, delete just that one, keeping every later position even beyond 126. A rational adjusted record strictly inside all merged wedges then fits below the full threshold. This defeats any subset missing that position. Thus the final 66 positions may all be omitted together for this particular discrimination task.

subset.py, omit.py → omit.log and omission/True_1.json through omission/True_126.json and omission/False_0.json through omission/False_126.json store 253 records. verify_omissions.py → verify_omissions.log checks 24066 and 24257 intervals independently from the reconstructed coordinates. For fixed zero the maximum adjustment is below 960114401/4294967296000, and for free offsets below 98319553/858993459200. The least strict ratio margin exceeds 10⁻¹⁷ in both. The nominal display is held fixed when marks are dropped, including the published normalization.

### TWO-059 · Small receivers on the same grid

With free offsets, if only two positions are retained the optimal pair is (60,64), or t=31/128 and 1/4. Its infimum discrepancy is 3.48965733690627×10⁻⁶. For three positions the optimum is (58,61,64) with 6.57929466747849×10⁻⁶. These are exact choices among the supplied positions, measured by worst uniform discrepancy against this rival, with no costs charged for offline choice. wedge.py → wedge.log and triple.py → triple.log check all 18528 pairs and 1179616 triples. Positive separation occurs at 711 pairs.

For one or two consecutive retained intervals write d_i=max(0,ΔB_i−U_i ΔA_i). Every recorded ratio exceeds its interval lower bound. A single interval costs d_i/[2(1+U_i)]. With two intervals the value is the maximum of both single costs and

    (d₁+d₂)/[2(1+max(U₁,U₂))],
    (d₁ U₂+d₂ U₁)/[2(U₁U₂+max(U₁,U₂))].

For two positive deficits, sum the constraints with nonnegative multipliers. The box payment is 2E(max λ_i + max λ_i U_i), by the two endpoint terms and the shared middle variation. The only extreme ratios are the two singletons, equal multipliers or equal weighted multipliers. Conversely allocate increases of the first channel and decreases of the second, each with total capacity 2E, to pay the deficits exactly. Linear separation gives those same four inequalities: the feasible nonnegative payments form the downward closure of the sum of the two allocation triangles. Start at the opposite box corners in the two coordinates. Intervals with no deficit need no changes in increments. This realizes the closure and never violates the lower wedge. The computation uses outer and inner rational enclosures and separated winners. An initial Python zero literal caused float promotion in wedge generation, refused by TernaryBall (attempts/wedge_float.py and log). The first dual replay had a wrong sign when solving for x (attempts/dual_sign.py and log). Both corrected scripts pass.

## TWO-060 · The third launch changes neither threshold nor required prefix

Run 69's middle_angle_marks.json, normalized squared impact 5/2, SHA-256 00266e3f775ff4ceb20c5d65151fe75bd27662da835a023b813f39bb69a8c0d9, can be tested against exactly the same rival. Keep the corrections of TWO-057. On each cell concentrate the rival's first angular measure at a location realizing the corrected endpoint-channel ratio r. The limiting third increment is the corrected first increment times h(r)=r/√((1+r²)/2). The worst accumulated middle discrepancies are below 0.000206354 fixed and 0.000082412 free (middle.py → middle.log). Both are inside their respective two-angle bounds. Positive continuous rulers approach all three simultaneously by narrow bumps plus a vanishing positive background.

The same construction on every single-position omission in TWO-058 keeps the middle discrepancy below 0.000207474 fixed and 0.000086959 free after centering the free offset. omit_middle.py → omit_middle.log uses the upper endpoint of a 74-place ternary square root. Error per ratio is at most 2·3^(−74) because the radicand is ≥1. The total first increment is <1 so the whole allowance is below 10⁻¹⁸. Thus the 127-position result also holds with the middle channel. This concerns discrimination against the **outer spread**. The separate Run 69 improvement to a radial-time bound by adding the middle measurement is compatible with it.

## TWO-061 · Even the full intervening launch continuum gives the same minimax error

Now use the **unrounded** inner-source readings on the same 193 registered positions. Allow every normalized squared impact 1+3θ, 0≤θ≤1. Cost is the supremum absolute cumulative discrepancy over all these launches and marks. The ruler is common across the continuum. In the free-offset variant each launch can have its own additive offset. Then the infimal errors with two launches and with the entire continuum are identical:

| model | lower | upper |
|---|---:|---:|
| fixed origin | .00022354405406582181 | .00022354405406582182 |
| free offsets | .00011445902428935830 | .00011445902428935831 |

This equality depends on the chosen pair of profiles, sampling, angular range and error norm. A continuum of launches still uses just 193 radial positions. That distinction matters for the weighted receiver in TWO-038.

### Uniform witness

The endpoint lower bound and adjustments follow from TWO-057 with unrounded operands. The same limiting outer ruler as in TWO-060 works for the continuum. Write

    Hθ(r)=r/√(θ+(1−θ)r²),
    φθ(r)=[1+θ(r−1)−Hθ(r)]/[θ(1−θ)].

Use endpoint limits in φθ. On cell i write a_i,b_i for the inner endpoint increments, m_i=b_i/a_i. Let r_i=U_i through i=125 and r_i=m_i thereafter. Under the inner first-angle measure normalized to probability on the cell, let V denote the local endpoint ratio. Then E[V]=m_i. The outer-minus-inner cumulative discrepancy at mark j is

    (1−θ)x_j+θ y_j + θ(1−θ) Q_j(θ),
    Q_j = Q₀ + Σ_{i<j} [a_i(E φθ(V)−φθ(r_i)) − (x_{i+1}−x_i)φθ(r_i)].

Take Q₀=0 for fixed origin, −0.00006 for the free case. The free initial correction stays inside the box since 0.00006<2E. The first attempted free interpolation used Q₀=0. The lower bound on its defect in the first angular block exceeded the available slack near mark 119 (attempts/sweep_zero.py and log). Adjusting the otherwise free offsets removes that obstruction.

For each of 32 closed θ blocks, sweep.py bounds the displayed sum at every mark without sampling a single representative angle. Put d=θ+(1−θ)r². Use the cancellation-free expressions

    φθ(r)=(r−1)²[(1−θ)(2r+1)+θr(r+2)]/[d(1+θ(r−1)+r/√d)],
    φθ′(r)=(r²−1)(d+√d+1)/[(√d+1)d^(3/2)].

The mean-value theorem bounds φθ(m_i)−φθ(r_i). If V ranges from l to v, then 0≤E φθ(V)−φθ(m_i)≤3v(v−l)²/8 since φθ″=3r/d^(5/2) and variance is at most (v−l)²/4. The recorded checks compare both signed bounds ±Q_j to (E∓x_j)/θ+(E∓y_j)/(1−θ), using the largest appropriate denominator in each block. Endpoints are checked by the original certificate. The resulting angular errors are uniformly at most E. Uniform continuity on the compact direct range permits the same narrow-bump approximation for every θ simultaneously. The complete bounds are in sweep.log. Its first line identifies the parent unrounded return by hash.

### TWO-062 · Independent reconstruction of all 384 endpoint increments

For clarity, the Run 68 inner correction to F₀ on this bracket is (1/128) times the positive part of min(t−s,(3/8−t)·8(1/4−s)), s=1/(4·2¹⁶). The inner angular density is 1/√(1−z w), w=F_inner(1−t)², z=1 or 4. seriescheck.py → seriescheck.log independently reconstructs each integral. Map the cell to [−1,1] and write c(u)=1−z w=Σ c_i u^i of degree three. If √(c₀/c(u))=Σ f_n u^n, then f₀=1 and

    2n c₀ f_n=−Σ_{i=1}^{min(n,3)} (2n−i)c_i f_{n−i}

by differentiation. In every cell Σ_{i>0}|c_i|16^i<c₀/2. Thus the absolute coefficient series at 16 sums to at most √2 by the binomial expansion. The tail after the degree-40 truncation costs at most 2/16^41 on [−1,1]. Integrate the polynomial exactly with SAMcalc square-root scaling. Every reconstructed interval lies inside its parent interval. All cumulative centers match within 5×10⁻¹³, and both endpoint minimax enclosures agree with sweep.log. No archived program was executed.

## TWO-065 · Formal check on the retained-record comparison

Lean 4.37.1, Dual.lean → Dual.log, checks Cumulative.wedge_dual for every finite length with separate origin and later error bounds, including the telescoping and absolute-value budget in TWO-057. It also checks Cumulative.chord_defect, the polynomial identity after clearing the radical in TWO-061. Axiom reports contain only propext, Classical.choice and Quot.sound. SAMcalc and exact rational checks supply the particular numerical operands and the feasible witnesses.

## TWO-066 · Cost of concentrating the rival ruler

The free-ruler infimum in TWO-057 requires concentration. For the **rounded two-channel display**, let E(C) be the same minimax cost with 0<G≤C. This is a sensitivity calculation with a variable bound, not an extra condition on the original test. The value is nonincreasing and convex by mixing rulers and adjustments. For large C,

    E(C)=E+K/C+o(1/C),
    K_fixed ∈ [.0000697034590764416442208,.0000697034590764416442209],
    K_free  ∈ [.0000352554641148226450579,.0000352554641148226450580].

Here is the mechanism. In each of the first 126 cells the endpoint-channel ratio attains its unique maximum U_i at t*. Let f=1/√(1−w₀), and let a′_i denote the first increment adjusted by the limiting certificate. Among G≤C with ∫G f=a′, the least ratio deficit ∫G f(U_i−R) fills the largest ratios first. Exchanging mass from a lower to a higher ratio gives this ordering. In the coordinate ds=f dt, at a regular maximizing endpoint the filled interval has length a′/C. Integration of the first-order variation gives

    deficit = κ_i (a′)²/C + O(C⁻²),    κ_i=|R′(t*)|/[2f(t*)].

The derivative is one-sided inside that cell. At an interior quadratic maximum the filled width is O(1/C), giving O(C⁻²) and κ_i=0. The same infimum holds with continuous positive G by approximating the bounded fills from inside and adjusting their widths.

The free-box optimal prefix is unique in the closure: positive dual weights force all 126 constraints tight, the nonzero internal normal component fixes one coordinate at each mark, the initial values are fixed or saturated, and the recurrence fixes the rest. Near-optimal bounded rulers therefore converge in prefix readings to those a′_i by compactness. Insert the displayed deficits into the dual to get the lower coefficient

    K = Σ λ_i κ_i (a′_i)² / (the denominator in TWO-057).

For the matching construction rerun the primal recurrence with g_i increased by κ_i(a′_i)²/C and E increased by K/C. The strict inactive-coordinate slacks persist, and the new first increments differ by O(1/C). Filling the top ratios at those increments gives second-channel discrepancies from the recurrence only O(C⁻²) across the fixed number of cells. Earlier and later pieces can be smoothed with o(1/C) error in their integrals. Later cells need only fixed bounded ruler shapes since the original tail ratios are strictly interior. cap.py → cap.log evaluates the coefficient, with |R′|=3|w₀′|/[2R(1−4w₀)²].

## TWO-067 · Full-lift endpoint of the same comparison

At C=1 the outer profile with G=1 maximizes both cumulative readings pointwise. Its recorded-center deficits are positive at every noninitial mark, so **it minimizes the error**. The largest rounded-display discrepancy is [.00081368326961554151,.00081368326961554152] on channel 4 at mark 174. This is the fixed-origin optimum. With free offsets the optimum is half as large, by comparing zero and the most discrepant mark and centering each channel. On unrounded operands the discrepancy instead reaches a plateau at mark 128. Channel 4 gives [.00081368326914022680,.00081368326914022681]. The plateau follows because the inner correction vanishes at and beyond 3/8. The precise maximizing rounded index is therefore a display effect. full_lift.py → full_lift.log applies TWO-062's independent series to the outer preparation.

## TWO-071 · When one launch suffices for the entire angular interval

For the **unrounded** comparison of TWO-061, cap the outer multiplier by 0<G≤C as in TWO-066. The following threshold applies to each of the paired or continuum tests, with fixed origin or free offsets. In each such test there is a critical cap in

    [1.00179034912558226816, 1.00179043086025640271].

From 1 through its critical cap, squared impact 4 alone gives the full minimax discrimination. Above it, that single launch loses strictly. This first bracket uses no assumption that they coincide. TWO-074–075 establish equality and refine it. The high-cap case of TWO-061 still needs only the two endpoints.

Use inner increments a_i,b_i and outer unit-multiplier increments f_i,g_i at 1,4 respectively, indexed from 0. Capital letters P,L,F,J denote their prefix sums up to but excluding index j. End the comparison at mark 128 and extend with G=1, since the underlying profiles coincide thereafter. Write D for the minimax error at fixed origin or **twice** that error for free offsets. Thus the latter cost is a maximum within-channel range.

For the small-cap regime, let m_i=b_i/g_i. Use the cellwise constant ruler multiplier min(C,m_i). This is an infimum construction because jumps can be smoothed inside the cap with arbitrarily small uniform angular cost. The channel-4 inner-minus-outer increments are all nonnegative, totaling

    D₄(C) = Σ (b_i−C g_i)₊.

Up to the upper threshold bound the active indices form a prefix, so even a single reading difference from the origin to its end requires this cost. The endpoint of this prefix moves from 128 to 96 in 32 discrete changes. The breakpoints are m_127 through m_96, ranging from 1.00002312601014395718… to 1.00173599430404390535…. All earlier cells have m_i above the upper threshold bound.

Take j=96. Define

    C₀ = (P_j+L_j−Σ_{i=j}^{127}(f_i m_i−a_i))/(F_j+J_j)
       = 1.00179034912558226816….

At C₀ every channel-1 inner-minus-outer increment is negative and their absolute sum equals D₄(C₀)=0.00030376842208061257…. Smaller C decreases the total negative part and increases D₄.

For all intermediate launches each cell discrepancy lies between its two endpoint discrepancies. Indeed let w be the outer optical profile, d the inner minus outer optical profile, and u,v the minimum and maximum of w in the cell. At squared impact z the derivative of the inner-minus-outer density with constant multiplier c≤m_i is

    ½[(w+d)/(1−z(w+d))^(3/2) − c w/(1−zw)^(3/2)].

Its integral is positive since the cell average of d times ((1−4v)/(1−4u))² exceeds (m_i−1)v. This sufficient inequality follows by bounding the positive term d/(1−zw)^(3/2) below and the loss (m_i−1)w/(1−zw)^(3/2) above. cap_transition.py checks it on all 128 cells using exact cubic averages. Thus the total positive and total negative parts of any channel's increments are each at most D₄(C). This controls every interval, establishing both costs through C₀. At C=1.001 the controlling mark is 109 and D=0.00050977478932375463….

## TWO-072 · Why the one-launch equality ends

Use the same j=96. Let λ_i for j≤i<128 be the largest pointwise outer density ratio (channel 1 divided by 4) from cell i to mark 128. These numbers are nonincreasing. Let λ* be the overall maximum, 0.87038483473593109400…. Define Z=Σ λ_i g_i and Y=Σ λ_i b_i on this suffix. Every candidate satisfying either cost convention has

    (1+λ*)D ≥ C(F_128−Z)−P_128+Y+λ*(L_j−CJ_j).

To see this, measure the removed channel-4 mass from lowering G below C. Its cumulative amount at each mark h is at most D−L_h+CJ_h. Removed channel-1 mass is at most the corresponding removed channel-4 masses weighted by λ* on the prefix and λ_i later. Summation by parts with these decreasing weights bounds it by λ*(D−L_j+CJ_j)+CZ−Y. Subtract from the raw channel-1 excess CF_128−P_128 and use its allowed discrepancy D.

The resulting affine lower bound meets the single-channel cost L_j−CJ_j at

    C₁=(P_128+L_j−Y)/(F_128+J_j−Z)=1.00179043086025640270….

From C₁ to 1.00215, D₄ is convex and the affine lower bound strictly beats it at the right end (0.0003009117 versus 0.0002190004). Thus strict loss holds on this interval after C₁. For higher caps D₄ remains a nonincreasing feasible single-channel cost already below both uncapped joint lower bounds of TWO-061. On [C₀,C₁] the joint infimum is convex by mixing rulers and offsets. Its excess above the affine single-channel value there is nonnegative, with a closed interval of zeros containing C₀. Continuity follows from finite convexity for C>1. This establishes the threshold statement.

lowcap.py → lowcap.log records the exploratory cap scan. cap_transition.py → cap_transition.log gives the bounds using SAMcalc 4.1.0, the inner return and outer series of TWO-067. An initial estimate in attempts/cap_transition.py and its log used the suffix maximum 0.77100033… on the prefix. This is valid at the meeting point where the prefix removal allowance is zero. Away from it the earlier cells require λ*. The corrected lower bound uses that larger coefficient throughout.

## TWO-074 · All four conventions have the same critical cap

The critical cap of TWO-071–072 is shared by **both offset conventions and both launch sets**. It lies in

    [1.0017903613097117767260, 1.0017903613097117767262].

The corresponding single-launch D is between 0.00030376544613557226 and 0.00030376544613557227. In words, an increase of about 0.17903613% above unit angular multiplier changes how many launches are useful. The cap is on G=√(H F₀), not H alone.

It suffices to consider C₀≤C≤C₁. Suppose the two endpoint launches with fixed origin achieve the single-launch bound D=L_96−CJ_96 in the closure. Work with limiting multipliers in [0,C]. These are admissible for finding the infimum, since one can approximate by positive continuous functions in integral norm, uniformly controlling all launches. Conversely the primitives of any minimizing sequence are uniformly Lipschitz with slopes in [0,C]. A uniformly convergent subsequence has a limit with the same property. Its derivative gives a limiting multiplier, by integration by parts against the smooth cell densities.

The multiplier must equal C up to mark 96 almost everywhere since the reading at squared impact 4 saturates its bound. Extend with G=1 beyond 128. The removed channel-4 mass from reducing C on the suffix is at most

    Pmax = C₁(J_128−J_96)−(L_128−L_96) < 0.000082799.

Through mark 96 the channel-4 cumulative inner-minus-outer errors are nonnegative, and the channel-1 errors nonpositive by the cell signs. On the suffix they keep these signs. The former are at least L_128−C₁J_128>0.00022094 by the suffix signs. The latter are at most P_96−C₀F_96+Pmax < −0.00017339 since the ratio of first to fourth outer densities is below one. Thus each endpoint error has range at most D.

Consider now any interval of consecutive cells. If it starts at index 75 or later, its positive inner-minus-outer error is at most

    L_128−L_75−(J_128−J_75)+Pmax < 0.00029346.

Indeed the unit-multiplier difference increases with squared impact, and the removed density contributes most at 4. A negative error has magnitude at most (C₁−1)(J_128−J_75)<0.00025605. Both bounds are below D.

For earlier starts the interval error increases with squared impact. For a launch block [z₀,z₁], twice the integrated derivative on a cell of length h is bounded below by

    h [(1+z₀u/2) mean(d)/(1−z₀u)^(5/2) − (C₁−1)v/(1−z₁v)^(3/2)],

using the notation of TWO-071 and differentiation in the optical argument. equal_threshold.py → equal_threshold.log checks 16 uniform launch blocks. In every block each bound through cell 74 is positive, and every partial sum starting at 74 and ending through cell 127 exceeds 0.00000192899. A coarser single-block bound dropping the factor (1+z₀u/2)/(1−z₀u)^(5/2) could be negative. Keeping the factor and subdividing resolves the sign. Hence every interval discrepancy is bounded by D in absolute value. All launches have range at most D, giving the free-offset cost D/2 and the fixed-origin cost D. The reverse implication follows from the lower bound by the interval from 0 to 96 and the fact that free-offset range ≤D implies anchored absolute discrepancy ≤D. It remains to locate this common transition.

## TWO-075 · Why the optimal removal changes sides

On cells 96 through 127 let p_i and q_i denote removed channel-4 and channel-1 masses relative to the full cap. Write

    s_i=Cg_i−b_i,   t_i=Cf_i−a_i.
    B_{i+1}−B_i=p_i−s_i,   A_{i+1}−A_i=t_i−q_i,

where B is channel-4 inner-minus-outer cumulative error, A is channel-1 **outer-minus-inner** cumulative error. Start at B_96=D and A_96=CF_96−P_96. To minimize A while staying within the B budget, remove where the density ratio ρ=√((1−4w)/(1−w)) is largest. On the left of the optical maximum this means the left edge of a cell. On the right it means the right edge.

For each endpoint of the displayed fine cap interval construct this limiting multiplier, initially at C and set to zero on the removed pieces.

* In cells 96–116 remove a left subinterval with p_i=s_i. Thus B stays at D.
* In cells 119–127 remove a right subinterval with q_i=t_i. Thus A stays constant from mark 119.
* Spend nothing in cell 118. In 117 remove a left subinterval with p_117=Σ_{96≤i<128}s_i−Σ_{i≠117}p_i so that B_128=D.

The computed p_117 is about 0.00000256684386. All prescribed masses lie strictly inside the available cell budgets. B is below D at marks 118–127. A is below D through 118. Both are positive after the origin. The final A−D is between −6.6376 and −6.6157 times 10⁻²³ at the lower cap and between 2.2045 and 2.2264 times 10⁻²³ at the upper. Hence the lower cap works.

**Matching obstruction.** Let r_i be ρ at the cut in each used cell. The r_i strictly decrease through 117 and strictly increase from 119. Also r_119>r_117>max ρ on cell 118. Set weights (u_i,v_i)=(1,r_i) through 117, (1,r_117) on 118 and (r_117/r_i,r_117) thereafter. Both sequences are positive and nonincreasing. For any competitor write Δ for its change from this construction. Then

    u_i(ΔA_{i+1}−ΔA_i)+v_i(ΔB_{i+1}−ΔB_i) ≥ 0

because the construction removes exactly where v_i−u_iρ<0. The prefix is forced at equality. Sum by parts. A gets positive weight only at marks 119 onward. B gets positive weight only through mark 117 and at the end. At the upper cap every weighted A exceeds D and every weighted B equals D. A competitor with both ≤D would give a strictly negative sum. This is impossible even in the closure. TWO-072 and TWO-074 now give the claimed common bracket.

shadow.py → shadow.log and balance.py → balance.log give the initial floating search. threshold.py → threshold.log encloses the subinterval integrals by TWO-067's exact series with SAMcalc 4.1.0, verifying each width by opposite strict mass comparisons. It uses monotonicity of ρ on either side of cell 118 and compares both endpoints on the omitted cell. The original floating width hints alone failed a 10⁻¹⁹ bracket in attempts/threshold.py and its log. Two residual corrections before interval verification give certified brackets of radius 10⁻²⁸ for the directly supplied masses and 10⁻²⁵ for the dependent width. The secant calculation proposes the fine caps. The strict sign checks at those rational caps certify them independently of secant convergence.

## TWO-077 · Formal check of the cap obstruction

Lean 4.37.1 accepted Cap.lean, with both axiom reports in Cap.log listing propext, Classical.choice and Quot.sound. Cumulative.price_cut verifies that selecting all available removal at negative price and zero at nonnegative price minimizes the pointwise weighted change. Cumulative.cap_obstruction uses the cell inequalities, decreasing weights, zero initial changes and nonpositive changes wherever a weight drops to exclude a strictly negative terminal weighted change. Here the final weighted A change would be negative and the final weighted B change nonpositive. The passage to integrals and the numerical width and price enclosures are separate steps of TWO-075.

## IV · Packet grouping and formation deadlines

## TWO-009 · What a deadline resolves in the formation register

A second receiver question arose from the added horizon paper. How many **physical** packets can finish by a common exterior deadline as resolution grows? This uses a distinct register from the static lifts above. Follow H, GEN7/CorePapers/Discrete_Horizon_Formation_2026-11-09.pdf p. 3 (3)–(5), pp. 6–7 (19) and Theorem 5.2. Fix R>1. Partition n into positive integer sizes before motion. For fraction b at cumulative q, put c=1/R, a=q−b/2, d=Rq²−q, r₀=q+d. Only exterior packets q>c count. Completion means maximum arrival time, allowing parallel motion and no assumed ordering. No trajectory feedback or camera regrouping enters.

The following criteria are necessary and sufficient for uniform boundedness across a family, taking maxima over exterior packets:

    road-postulate RP:  sup d/b^(3/2) < ∞
    free-fall FF:       sup d/b < ∞.

Indeed (4) bounds RP between q^(3/2) and √2 r₀^(3/2) times 2[(b/2)^(-1/2)−(d+b/2)^(-1/2)]. The latter difference with factor two is comparable to min(d/b^(3/2),1/√b) by rationalizing. Since d is bounded, the stated criterion follows by separating d≥b and d<b. In (5) write the integrand as

    (r^(3/2)/√a) √(d+b/2) / ((r−a) √(r₀−r)).

The last factor including √(d+b/2) integrates to 2 asinh √(2d/b) by substitution u=√((r₀−r)/(d+b/2)). The prefactor lies between q^(3/2)/√a and r₀^(3/2)/√a, uniformly positive and bounded since a≥q/2. This gives the second criterion. After the first exterior packet, b≤q−c≤d, so bounded RP forces every subsequent fraction bounded below. Bounded FF instead allows a geometric sequence of growing packets.

## TWO-010 · Sharp count at a fixed FF deadline

For R=11/10, c=10/11 and deadline τ=2c asinh √6≈2.960558140728, the maximum number K_n of exterior arrivals among all such integer partitions satisfying the FF deadline is

    K_n = log n / log(3/2) + O(1).

There is no cost for initially captured packets, preparation computation or storage in this count. For any feasible exterior packet x=q−c>0, FF>2c asinh √(2d/b), so d/b<3. Since d=x(1+Rx), successive positive offsets grow by more than 3/2. The second is at least 1/n. Hence K_n≤2+log(n(1−c))/log(3/2) for large n.

Construct the first captured prefix at floor(nc)/n. Start exterior endpoints at (ceil(nc)+1)/n. After offset x round c+3x/2+200x² **up** to the next grid point (keeping exact grid hits). Stop before offset exceeds 1/1000, then jump to 1. For every retained offset y the arriving fraction b satisfies b/y≥1/3+20y and b≤2y. For the first this follows from y≥1/n and b≥y. For later steps y≤2.7x by rounding, and b/y≥1−1/(1.5+200x)≥1/3+78x. Thus a≥c and r₀=c(1+Ry)². The upper FF bound divided by 2c is at most

    (1+Ry)^3 asinh √(6(1+Ry)/(1+60y)) < asinh √6.

Indeed the prefactor is ≤1+4y. The asinh term drops by at least 20y because its negative derivative is [z/(2√(1+z²))][60/(1+60y)−R/(1+Ry)] with z the displayed radical, z>2. Also asinh √6<2. The final jump has upper bound 2√(R³/(1−(1−c)/2)) asinh √(2(R−1)/(1−c−.001)) <2.811 by packets.log.

Finally the excess over log(3/2) in each log growth step is bounded by (200x+1/(nx))/1.5. Both sums are uniformly bounded by geometric growth, including the first omitted offset. The start lies in [1/n,2/n], and the omitted offset exceeds .001. This gives the matching additive-constant lower bound. This is asymptotic optimality, with no exact finite optimizer asserted.

### TWO-011 · Numerical check and correction

SAMcalc 4.1.0 packets.py → packets.log checks every exterior step using rational operands, TernaryBall.sqrt and native_log, comparing full intervals before decimal display. At n=10^4,10^6,10^12,10^30,10^100 the construction reaches 5,16,50,152,550 exterior packets respectively. The last count is at most 563 for any feasible design. The same partition's first exterior RP time exceeds 5.34×10^49 at the last resolution. Distinguishing the pacings would require the same physically grouped source, measuring the maximum exterior clock at the prescribed capture surfaces. The inequalities concern assigned trajectories.

scale72.py → scale72.log and scale72.replay retain the initial interval division spanning zero at n=10^100 in the RP diagnostic. Raising ternary scale from 72 to 260 resolved the small denominator. Duck 2.3.5 core 0.11.3 GEN5_LOG_EXPRESSION key TWO_PACKET_RATE (rate.json, rate.submitted.json, rate.return.json) returned COMPLETED, EXACT_LOG_EXPRESSION for log(3/2), native_contract passed. rate.preview.txt is truncated. No control declared. The expression retains the exact spacing operand. The numerical reciprocal [2.466303462376,2.466303462377] comes from SAMcalc. No installed operation directly optimizes half-packet partitions.

## TWO-012 · Exact finite maxima, including 559 exterior arrivals at 10¹⁰⁰

The preceding feasible construction can be improved. Under exactly TWO-010's rules, these are the maximum attainable counts at fixed n.

| n | forward construction | exact maximum |
|---:|---:|---:|
|10⁴|5|14|
|10⁶|16|25|
|10¹²|50|59|
|10³⁰|152|161|
|10¹⁰⁰|550|559|

Use x=q−c and p for the preceding excess over c. For 0≤p<x write b=x−p. Time decreases strictly with b at fixed x on this range. In the integrand of TWO-009 the log derivative is 1/(4a)+1/[4(d+b/2)]−1/[2(r−a)]<0 since a>d+b/2. Time also increases with x at fixed b in this box. Indeed write U=asinh √(2d/b). The substitution in TWO-009 followed by u=tanh(vU) gives

    T = 2U ∫₀¹ r(v)^(3/2)/√a dv,    r(v)=a+(d+b/2) sech²(vU).

At fixed b, (d+b/2) sech²(vU)=(b/2)(cosh U/cosh(vU))² increases weakly. Thus r′≥1, a′=1 and 3a>r. This establishes both comparison rules (also when b≤1−c and x≥0 even if b>x).

SAMcalc 4.1.0 frontier.py uses the FF primitive (8) on p. 4 with native_atan2 and native_log. frontier.log samples 20 offsets. The largest admissible predecessor need not increase globally. The sample near x=.07727 permits p>.02963 whereas the forced final x=1/11 permits p<.02858. So a global monotonicity shortcut fails.

count.py → count.log uses two separate bounds. Starting at x=1−c, bisect p/x for 23 steps (retaining strict interval comparisons), round the feasible predecessor down on the n grid, and repeat. Below x=10⁻⁶ use p=x(2/3−20x) rounded down, which is feasible by the FF upper bound in TWO-010 (b≤x for a positive predecessor). When no positive predecessor is selected, begin after floor(nc)/n. This first step is checked directly for large x. For small x its b lies in [x,2×10⁻⁶] on the runs reaching this branch, hence a≥c−10⁻⁶ and the upper FF bound is below 2.4.

Independently propagate upper caps X on x. At the forced final endpoint take the infeasible bisection bound on p inflated by 1.0001. At each later cap take the same proposed bound P and exclude **all** current offsets x≤X with predecessor ≥P. Necessarily x>3P/2 by TWO-010. Bisect [3P/2,X] until each subinterval [l,r] has time at offset l with b=r−P strictly above the deadline, using the two comparison rules. Empty intervals need no check. Snap each bound down to the grid, also enforcing p≤2x/3. Below the retained cap sequence use just this geometric inequality. The number of positive endpoints so bounded equals the feasible count in every row. Logs use floats for orientation only. Rational code regenerates the exact operands. No enumeration of all integer partitions is required.

## TWO-013 · Why backward greedy selection works at every n≥11 for this deadline

Among allowed exterior predecessors always choose the largest feasible grid point. If none exists, finish with the captured prefix ending at floor(nc)/n. In the ideal real comparison model each threshold query at one endpoint uses binary search on predecessor indices, at most O(log n) comparisons per endpoint. Thus O(log² n) comparisons suffice including the final endpoint, with no table preprocessing. This counts time comparisons, not bit operations. The maxima above use the independent two-bound method to avoid needing many high-precision threshold decisions.

Here is why the rule works despite the failed global monotonicity. constants.py → constants.log gives time >2.9666 at the final point with p=.029, so all earlier positive offsets are ≤.029. At the final point p=0 gives time <2.636, and moving back to the captured prefix still decreases time (b≤2/11). For any x≤.029 that prefix also works since b≥x, a≥c−1/22, and the upper time bound is <2.376.

On this short interval the continuous largest feasible predecessor P(x) lies strictly between x/2 and 2x/3. Indeed b=x/2 gives U<1.458, r₀^(3/2)/√a<1, and b=x/3 fails by TWO-010. Now differentiate at fixed predecessor p, hence b′=1, a′=1/2. On x/3≤b≤x/2,

    −U′ = (tanh U)/2 [1/b−1/x−R/(1+Rx)] > 14,
    U<1.644,  d+b/2<.038,   r′(v)≤2.064+2(.038)|U′|.

The last bound follows by direct differentiation, d′≤1.0638. Therefore

    (log T)′ ≤ −|U′|(1/1.644−3(.038)/c)+1.5(2.064)/c <0.

Since time increases strictly in p, implicit differentiation makes P strictly increasing there. Every positive grid predecessor feasible at a smaller offset remains feasible at a larger one within this interval. The largest choice can consequently replace the preceding endpoint of any optimal chain while preserving all earlier endpoints, one step at a time. This establishes greedy optimality for the stated maximum-count task. The comparison model assumes an exact tie decision. The saved finite checks use separated enclosures.

## TWO-014 · General deadline law for every R>1

The last physical packet imposes a sharp transition. In the FF problem of TWO-009 at fixed R, define

    τ* = min_{0<b≤1−c} T_FF(q=1,b),   c=1/R.

The minimum is unique at b*. At each radius r the b-dependent integrand factor is √((d+b/2)/(q−b/2))/(r−q+b/2). Its log has strictly positive second derivative since r−q≤d. Integration preserves strict convexity, and the time diverges at zero.

For deadline τ<τ* there is at most one exterior packet, since any preceding exterior endpoint forces b<1−c. This does not assert the existence of a feasible single packet. At τ=τ* the same upper bound holds unless b*<1−c and nb* is an integer. In that exceptional case along grid-compatible resolutions, and at every τ>τ* along all sufficiently large resolutions, the maximum satisfies

    Λ = sinh²(τ/(2c))/2 > 1,   ρ=Λ/(Λ−1),
    K_n = log n / log ρ + O_{R,τ}(1).

Indeed τ*≥2 asinh √(2R) by the lower FF bound at q=1, so Λ>1. That bound applied to each exterior packet gives d/b<Λ, and successive offsets grow by at least ρ. Even if the first offset is arbitrarily small, the second is at least 1/n by the grid, giving the upper bound.

For the matching lower bound choose a terminal fraction b=λ(1−c), 0<λ<1, strictly feasible when τ>τ*, or the exact minimizer in the compatible equality case. Extend backwards geometrically by b=λx where x=q−c. At fixed λ, FF time strictly increases with x. To see it, use TWO-012's transformed integral. Both β=b/q and U=asinh √(2Rq/λ) increase, while

    r(v)/q = 1 + (β/2)[(cosh U / cosh(vU))²−1]

is nondecreasing since v≤1. The prefactor q/√(1−β/2) increases. Thus every earlier jump has strict slack. Stop this finite bridge at any sufficiently small fixed positive offset. Round endpoints to the n grid (keep the final predecessor exact at equality). Strict margins for the finitely many earlier jumps persist.

To fill in below that bridge, near zero the exact time for b=μx extends smoothly by the transformed integral to 2c asinh √(2/μ), with strictly negative μ derivative. At μ=1/Λ this equals τ. Hence for sufficiently large fixed C, b=x(1/Λ+Cx) gives strict slack for small positive x. Round the preceding offset x/ρ−Cx² **down** on the grid. This increases b, which decreases time for small offsets by TWO-012's integrand derivative (a>d+b/2 locally for any fixed R). Stop when the rounded predecessor is nonpositive and use the captured prefix ending at floor(nc)/n. Then b≥x and b≤x+1/n, so the upper bound tends at most to 2c asinh √2<τ. This step also handles a first offset arbitrarily close to zero.

For clarity on rounding, while x≥4ρ/n and Cx≤1/(4ρ), the next offset is between x/(2ρ) and x/ρ. Its logarithmic decrement exceeds log ρ by O(x+1/(nx)). These errors sum to O(1) because the offsets shrink at least geometrically until this cutoff. Only boundedly many grid points remain. Thus the leading coefficient is attained with bounded additive loss. This extends TWO-010 without assuming global predecessor monotonicity.

## TWO-015 · A universal switch in the critical packet

The deadline equality case changes at exactly one R*, with

    652341/262144 < R* < 5218729/2097152
    (approximately 2.48848343 to 2.48848391).

At R≤R* the terminal optimum b*=1−1/R exhausts the exterior region. At R>R* it leaves room, with the integer condition of TWO-014 still applying. This threshold belongs to the prescribed FF half-packet model.

At b=1−1/R set t=(r−1)/(R−1), Z=1/(1+2Rt), and take expectation under density proportional to (1+(R−1)t)^(3/2) Z / √(1−t) on [0,1]. Differentiating log time in b at the endpoint and multiplying by 2b gives

    S(R)=(R−1)/(R+1)+1/(1+2R)−2 E[Z].

Its sign decides the optimum by strict convexity. The rational sum is strictly increasing. For the moving expectation, logarithmic differentiation in R gives

    R dE[Z]/dR = −E[Z(1−Z)] + Cov(Z,g(Z)),
    g(z)= (3/2)(1−z)/(1−c+(1+c)z) + z−1.

Differentiation on compact R intervals is dominated by a constant times (1−t)^(-1/2). For z>y the secant slope of g equals 1−3/(D(z)D(y)) where D(z)=1−c+(1+c)z≤2. It is ≤1/4, and positive only if D(y)>3/2, hence y>1/2. In that case (z−y)²≤(1−y)²≤y(1−y). Apply the independent-copy covariance identity, integrating over ordered pairs z>y. The positive contribution is at most E[Z(1−Z)]/4. Thus E[Z] strictly decreases and S strictly increases.

SAMcalc 4.1.0 transition.py → transition.log integrates the unnormalized sign after t=1−v², dropping common factor 2. At R=2 it is negative, at 6 positive. The coarse R=10 interval crossed zero and was unnecessary. Exact bisection endpoints above have separated signs. For the Simpson bound, the argument increments of 1+(R−1)t and 1+2Rt are majorized by k(2h+h²) with k=R−1,2R respectively for local increment magnitude h. Taylor coefficients through degree four of the first power 3/2 are bounded by [R²,2R,1,1,1] since the argument is ≥1. For A Z−2Z² with A the rational sum, the bounds are A+2(j+1). Multiply the two majorants and take 24 times coefficient four. This supplies the derivative bound to integrate. The finite computation isolates the switch, the covariance argument supplies global uniqueness.

## TWO-016 · Fastest formation over every integer partition

An exact simplification emerged while checking the deadline law. For any R>1 and n, **the least parallel FF completion time is precisely the least terminal time** among b=1/n,…,1. To attain it, use an optimal size repeatedly from the outside inward, placing the remainder first. Thus a small remainder need never be terminal. Each packet may have any positive integer size and only the prescribed maximum time is minimized, with R,n and the half-packet rule known beforehand.

In the substitution of TWO-012 use t=vU, so

    T=2∫₀ᵁ [a+(d+b/2) sech²t]^(3/2)/√a dt.

At fixed b, U increases with q. Since a d′−(d+b/2)=Rq(q−b)≥0, the bracket divided by a is nondecreasing for every fixed t. The integrand therefore increases. This establishes FF arrival ordering for uniform packets throughout the admitted range, complementing the paper's RP statement following (22). For the first, smaller remainder q=b the comparison is instead along fixed β=b/q=1. Then U grows with q and the bracket divided by q is nondecreasing, so its time is no larger than the first full-size time. Initially captured packets have zero time. The terminal lower bound is attained. Strict convexity in b from TWO-014 holds through b=1. Binary search comparing adjacent times finds an optimizer with O(log n) time comparisons, returning a compressed size, multiplicity and remainder. This does not count explicit printing of all packets. No ordering of entire trajectories is inferred from the arrival times.

## TWO-017 · The original R=1000 profile

The one-constituent terminal packet is optimal **through n=17882**. At 17883 the first merger pays. Indeed for f(b)=T(1,b), the sign of f(2/n)−f(1/n) equals that of ∫₁² f′(t/n) dt, strictly decreasing with n by convexity. SAMcalc bounds the differences at these adjacent resolutions by [0.000023145486167340,0.000023145486167341] and [−0.000015619931117549,−0.000015619931117548]. The unique continuous minimizing fraction lies between 8067618255134657/10²⁰ and 8067618255134659/10²⁰ by separated neighbor comparisons at grid size 10²⁰. These numbers also put 3/17883 beyond the optimum, with 2/17883 on the increasing branch, so the first improving choice is exactly two.

| n | best terminal constituent count | minimum maximum FF time, rounded |
|---:|---:|---:|
|48|1|50010.982328|
|2000|1|49760.606931|
|5000|1|49757.803684|
|20000|2|49757.257214|
|10⁶|81|49757.232423|
|10¹⁶|806761825513|49757.232415|

Thus the paper's singleton clocks at 2000 and 5000 already attain the minimum over **all** physical partitions. At 10¹⁶ the optimal reduction relative to the uniform singleton completion is about 26.416365. Simply changing the terminal packet while retaining singletons earlier fails there. The immediately preceding singleton would exceed the target by about 16.386393. At the tested 48 through 10⁶ it fits, and at 10⁹, 10¹², 10¹⁶ and 10²⁰ it fails. Repeating the chosen packet width resolves the obstruction by TWO-016.

SAMcalc 4.1.0 fastest.py → fastest.log, crossover.py → crossover.log use the FF primitive (8), exact rational endpoints and 160 ternary places. Columns give n, size, time, singleton saving and preceding-singleton excess. Identity subtractions giving tiny intervals around zero correspond to exactly identical inputs. This is a change of physical grouping, distinct from binning the same clock observations.

## V · Packet timing and retained information

## TWO-024 · What two completion clocks actually remember

Consider a declared prior, independent fair cuts at the n−1 internal constituent boundaries. This is uniform on ordered integer compositions. At fixed R>1, even **both** exact parallel completion times together asymptotically carry only

    2.796972813550700282 to 2.796972813550700283 bits

about the n−1 decisions. The same limit holds for either exact clock. This compares the two model prescriptions evaluated on the same preparation. A physical receiver would have to realize each pacing while preserving grouping, or use a single prescribed pacing. No prior on physical grouping follows from the model itself.

Let J count constituents strictly after the last singleton packet, assigning a separate symbol if there is none. For j≤n−2 the probabilities are exactly

    P(J=0)=1/2,   P(J=1)=0,   P(J=j)=Fib(j−1)/2^(j+1), j≥2,

where Fib(1)=Fib(2)=1. The final j constituents form an ordered composition with parts ≥2. There are Fib(j−1) such strings by splitting according to whether the first part equals 2 or is larger. Two bounding cuts isolate the preceding singleton. The tail including no singleton decays exponentially, also seen by checking disjoint pairs of cut indicators. The displayed law sums to one in the limit.

Whenever J≤√n, for all sufficiently large n the last singleton sets **both** maxima. Earlier singletons lose by fixed-width monotonicity. Among widths ≥2/n the largest possible RP time is at q=1,b=2/n, by (4) and fixed-width monotonicity. For FF it suffices to bound both terminal endpoints b=2/n and b=1 by convexity and TWO-016. The b=1 time is fixed. At q near 1 and singleton width, scaling r by q gives q times the outer-clock formula with R replaced by Rq and resolution nq. By H Theorem 4.1 (10)–(13) the leading RP time is 2√(2n) q^(3/2) compared with 2√n at width 2/n. FF gives log n+C_FF(R)+o(1) compared with log n+C_FF(R)−log 2+o(1). The expansions are uniform near q=1 by the smooth primitive formulas after extracting the singular terms, since Rq stays away from 1. Thus one can read J from either exact time on this event.

There are at most (n(n+1)/2+1)² possible pairs of maxima, each coordinate coming from an endpoint and a size or zero. Conditioning on the event above costs at most its binary entropy, and the exceptional probability times the log of this support tends to zero. The same applies to J. Hence the entropy of the deterministic observations converges to that of the Fibonacci law. SAMcalc entropy.py → entropy.log sums through j=256 with interval logarithms. The omitted entropy is bounded by Σ_{j≥257}(j+1)(13/16)^j since positive probabilities are ≥2^(−j−1) and Fib(j−1)≤(13/8)^j.

In particular the largest joint fiber eventually has exactly 2^(n−2) elements. Every terminal-singleton composition then gives both singleton terminal times. Every other composition has a strictly smaller RP maximum, so cannot join it. At R=1000 this eventual statement has a long transient. The single full-width FF time is about 70299.338, while C_FF≈49746.807. Their difference divided by log 10 is 8925.8505 (entropy.log), indicating the scale at which the asymptotic singleton estimate catches that benchmark. This scale comparison is not a finite cutoff computation.

## TWO-025 · Exact largest ambiguity in the paper's preparations

At R=1000 and n=48,2000,5000, the largest joint fiber consists of all terminal-singleton compositions whose preceding FF times do not exceed that terminal time. Its probability under fair cuts rounds to 0.4995108, 0.4997557, 0.4998779 respectively (exact integers in caps{n}_1.json). These examples are new grouping comparisons on the paper's resolutions.

Indeed the RP singleton terminal value requires exactly that terminal size, since (4) decreases strictly with width at fixed q and increases with q at fixed width in the exterior. For each final size m=1,2,3 count the compositions on n−m whose FF times stay below f(m/n). For endpoint j≤n−m the allowed integer sizes form an initial interval [1,h_j] by convexity and singleton feasibility. Compute h_j by binary search and set A₀=1, A_j=Σ_{k=1}^{h_j} A_{j−k}. Prefix sums give constant-time additions after each search, ignoring big-integer costs. All cap comparisons separated. Call the final counts a,b,c′. The three groups have distinct FF times. A differing RP value excludes all terminal-singleton compositions, and a single pair must also exclude at least the smaller of the latter two groups. Its count is therefore ≤2^(n−2)−min(b,c′), strictly below a by fibers.log. The same RP singleton value with a different FF value gives at most 2^(n−2)−a, also smaller. Reproduction uses fibers.py, fastest.py and caps{n}_{m}.json including the integer caps and counts.

## TWO-026 · Finite information before the limit

For the same fair cuts, R=1000 and exact readings, SAMcalc gives these entropies in bits (absolute rounding error below 10⁻⁹).

| n | RP | FF | pair |
|---:|---:|---:|---:|
| 48 | 2.000000000 | 2.006594947 | 2.006595912 |
| 2000 | 2.795711222 | 2.003530398 | 3.396499618 |
| 5000 | 2.796972813 | 2.001887381 | 3.400373588 |
| fixed-R limit | 2.796972814 | 2.796972814 | 2.796972814 |

At 5000 the additional FF reading still contributes about 0.603401 bits given RP, although its limiting contribution is zero.

joint.py, fastest.py use H (7)–(8) and SAMcalc 4.1.0 with ternary scale 160. Run joint.py 48 and joint.py 2000 5000. table{n}.json contains ordered active time intervals (integer endpoints divided by 3^160, then suffix length and packet size). joint{n}.json contains pairs of one-based ranks and exact composition counts for the following calculation. Logs joint48.log and joint.log record conservation and entropies. Every retained time order was decided by separated bounds. At n=48 there are 276 pairs across 140737488355328 compositions. An independent prefix recurrence allowing only steps satisfying both time thresholds, then differencing the cumulative counts, reproduced all 7595 threshold pairs (check48.py and check48.log, sharing the time table).

Read packet sizes backwards, keeping only the two largest times attained and counting all suffixes with the same remaining length and ranks. A time smaller than every allowed terminal time is irrelevant. The terminal minima for these resolutions occur at smallest width for FF and largest for RP by TWO-017 and (4). At any remaining endpoint the greatest possible next RP time uses one constituent. FF achieves its maximum at size one or the largest allowed by convexity. These bounds hold for all earlier packets too by TWO-016 including the full-width first-packet case. When neither maximum can be surpassed, book all remaining compositions together. This avoids enumerating 2^(n−1) words.

For n=2000,5000 the calculation uses sizes ≤90, assigning a common placeholder continuation on encountering a longer size before stopping. Rank zero is a placeholder. Coupling to unrestricted cuts, the probability of a changed outcome is at most p=n·2^(−90) by a union bound on runs of absent cuts. Thus the entropy discrepancy is at most h₂(p)+p log₂((1+n(n+1)/2)²), by conditioning on disagreement in either direction. This is below 10⁻²⁰ bits. In the sums, skipped cells with count bit length <n−150 contribute at most 74049·5000·2^(−150). Consequently 4607 and 74049 are outcome counts for the bounded computations only. The n=48 computation retains all sizes.

## TWO-027 · The ten-to-one competition between packet size and position

Why do the last cap entries in TWO-025 rise by about ten constituents for each step inward? There is a two-parameter expansion behind that pattern. This part explicitly varies R with resolution, unlike the fixed-R results. Compare a packet of k constituents ending j constituents before the outside with the singleton terminal benchmark at that resolution. Hold the positive integer k and nonnegative j fixed. Write h=k−10j. As R,n→∞,

    ΔFF = (π/8)(R^(3/2)/n)(h−1) − log k
          + (π/2)(R^(3/2)/n²)[(15/2)j²+(3/2)jh+3(h²−1)/32]
          + O_{k,j}(R^(3/2)/n³ + (√R+log n)/n + 1/R).

In particular, along R=C n^(2/3), the first two terms give the limiting difference. In the intermediate range n^(2/3)≪R≪n^(4/3) the integer h decides comparisons first, then smaller k wins ties. Here ≪ denotes ratio tending to zero. Near R=C n^(4/3) a second crossover appears even for the same h.

For the derivation put q=1−j/n, a=q−k/(2n), r₀=Rq² in (8). The smooth terms equal π r₀^(3/2)/(2√a) plus a remainder with first derivatives in (q,a) of order O(√R) near (1,1). To see the cancellation, use arctan u=π/2−arctan(1/u), u=√(Rq−1). The remaining bracket q u−(r₀+2a)arctan(1/u) is O(R^(−1/2)) with the same derivative order by Taylor expansion, using r₀=q(1+u²). Multiply by w=√((r₀−a)/a). The omitted portion of the π/2 term has order √R with its derivatives. For the logarithm use w²−u²=R q(q−a)/a. Thus a log((w+u)/(w−u)) equals a log(8n/k)+O(1/n+1/R), by expanding (w+u)²/(Rq) near 4. Finally

    q³/√a=1+h/(4n)+[(15/2)j²+(3/2)jh+3h²/32]/n²+O(n⁻³).

Subtract j=0,k=1 to obtain the result. No uniformity in unbounded k,j is assumed.

A concrete pair consists of an outer singleton and the immediately preceding size 11 packet. Both have h=1. With singleton packets earlier, all earlier packets finish before the outer singleton by TWO-016. The clock difference tends to (9π/2) C^(3/2)−log 11. Thus the actual bottleneck changes at limiting coefficient C=(2 log 11/(9π))^(2/3). SAMcalc tie.py → tie.log at n=10²⁴ gives −1.13342866336 for C=1/5 and +2.60034796599 for C=1/2. This is a comparison of two assigned initial profiles. It suggests recording which packet finishes last in addition to recording the maximum.

## TWO-028 · The two-clock inverse for one packet

For a known R>1, a **matched pair** of arrival times from the same exterior packet determines its cumulative fraction q and size fraction b uniquely, even for real sizes. Thus a complete paired list recovers all exterior sizes and their order by sorting q. A prefix captured at time zero can still hide its internal partition. The pair of separate maxima in TWO-024 typically lacks a packet identity tag, and a single pair cannot describe the entire list.

Set D=Rq−1>0, B=b/(2q)∈(0,1/2], and y=Dt with 0<t<1. Write P for RP and V for FF. In (4)–(5), r=q(1+y) gives their time densities in dt,

    P: q D (1+y) √(1+2y+B)/(y+B)^(3/2),
    V: q √(D(D+B)/(1−B)) (1+y)^(3/2)/[(y+B)√(1−t)].

The ratio V-density to P-density increases in t. Its squared variable factor is (1+y)(y+B)/[(1+2y+B)(1−t)], increasing since 1+2y+B=(1+y)+(y+B). Thus expectations of increasing functions under normalized V dominate those under P, by the nonnegative covariance of two increasing functions. Log derivatives of each integral are expectations of log derivatives of its density, justified locally by the integrable endpoint factor.

Write e_P,e_V for negative log-B derivatives of the integrals at fixed D. The corresponding pointwise values are

    p = 3B/[2(y+B)]−B/[2(1+2y+B)],
    v = B/(y+B)−B/[2(D+B)]−B/[2(1−B)].

Here p is positive decreasing and v<p. Consequently e_V<e_P. Next write S_P,S_V for joint log scaling derivatives when D and B scale together. Apart from the common D/(1+D) from q, the pointwise values are

    s_P=−1/2+y/(1+y)+(2y+B)/[2(1+2y+B)],
    s_V=3y/[2(1+y)]+B/[2(1−B)].

They increase and s_V>s_P, giving S_V>S_P and S_V>0. At fixed B both times increase strictly with D, directly for P by extending the integral in y, and for V by U and r/q as in TWO-014. Along a fixed P curve, d log B/d log D=1+S_P/e_P>0. If e_V≤0, V increases immediately. If e_V>0, its derivative in log coordinates along the curve is S_V−(e_V/e_P) S_P>0 by the two inequalities. Between any two candidate D values the curve exists continuously because P decreases strictly in B and increases in D. Therefore at most one point fits both readings. This gives nested scalar bisection for consistent data. It assumes matched preparations and does not prescribe a way to impose both pacings simultaneously.

## TWO-029 · Stable paired inversion

For any two exterior packets at fixed R,

    |Δ log q| ≤ 3 |Δ log V| + 2 |Δ log P|.

Use the notation of TWO-028. In fact e_V≤(2/3)e_P since v≤(2/3)p pointwise and p decreases. Suppose q₂>q₁. If m=Δ log P/Δ log q≥1 the claim follows. Otherwise interpolate log P linearly in log q with slope m. At fixed B its slope exceeds 1, so along this interpolation B increases. The intermediate solutions exist between B₁ and B₂ by the fixed-B slopes and strict decrease in B. At fixed B, log V has slope at least 1 by the scaled FF representation. Thus when e_V≤0 the interpolated log V slope is at least 1. When e_V>0 that slope is

    (S_V−η S_P)/(D/(1+D)) + η m,      η=e_V/e_P ∈ (0,2/3].

Since S_V≥D/(1+D) and S_V>S_P, this is at least 1/3+(2/3)min(0,m). Integrate to obtain the inequality. This controls the cumulative coordinate without an assumption of good width resolution.

## TWO-030 · Sharp timing errors for the three published resolutions

Consider all single exterior packets q=j/n, b=k/n with integer 1≤k≤j≤n, q>1/R, R=1000. Denote the minimum sup-norm distance between matched time pairs by Δ_n. Independent adversarial errors of magnitude **strictly below Δ_n/2** in each reading permit unique recovery. At equality the midpoint of a closest pair is ambiguous. In the following table the values are **n times** the distance.

| n | closest (j,k) | n Δ_n, rounded |
|---:|---|---:|
|48|(2,1) and (2,2)|212.704710813282349|
|2000|(3,2) and (3,3)|1.843045094328325|
|5000|(6,5) and (6,6)|0.838934876339371|

distances.py → distances.log suggested the candidates on short prefixes. SAMcalc 4.1.0 spacing.py → spacing.log uses the primitive functions of joint.py and fastest.py to cover endpoints through 48,100,50 respectively. points{n}.json records n times each clock's interval as integer endpoints divided by 3^160, then j,k. Sort by RP lower bound and drop earlier intervals only when their RP upper bound is too small. Exactly one pair remains below the respective cutoffs 213,2,1 after both coordinates are checked. The following bounds cover every omitted packet.

At equal q, D≥8 suffices to exclude distances below 2/n. The magnitude of the B derivative of the RP integrand in y after removing q is at least √2·(5/4)/(y+1/2), by differentiating TWO-028 and using 1+2y+B≥2(y+B). Integrate across B step 1/(2nq) to get n ΔP in magnitude at least (5√2/8)log(1+2D)>2.

At unequal endpoints j<l, let D=Rj/n−1. Both times divided by their own q admit the lower bounds

    P/q ≥ p=1.4D,   V/q ≥ v=max(2√(2D/(1+2D)), (2/3)((1+D)^(3/2)−1)).

These follow from (4), TWO-009 with asinh z≥z/√(1+z²), and bounding the scaled FF integrand below by √(1+y). Thus n times the distance is at least j log(l/j)/(2/p+3/v) by TWO-029. For D≥8 use j log(l/j)≥j/(j+1) and j≥18, giving >2. For smaller D with n=2000 use j≥3,l≥101,p≥.7,v≥1.4. Then j log(l/j)≥3 log(101/3) on j<18, giving >2. For n=5000 use j≥6,l≥51,p≥.28,v≥1 on j<45. Concavity gives the minimum of j log(51/j) at an endpoint of [6,44]. This last coarse estimate near 44 needs the larger p,v there. Split at j=20. On [6,20] both endpoint values exceed 12, giving >1. On [20,44] use D≥3, p≥4.2,v≥4 and both endpoint values exceed 6, again giving >1. The n=48 search already covers everything.

## TWO-031 · Why the weakest packet lives at the capture boundary

For fixed rational R>1 let j₀=floor(n/R)+1, D₀=Rj₀/n−1. For all sufficiently large n the unique closest pair consists of the first exterior endpoint at sizes j₀ and j₀−1. Its distance satisfies

    Δ_n ∼ (8√3/3) D₀/n.

Here D₀ is between positive multiples of 1/n by rationality. At fixed q the RP integrand decreases strictly and is strictly convex in B (differentiate the logarithm twice). So its least gap is between the two largest sizes. For D small this gap equals D/n times 8√3/3+O(D+1/n), by the derivative of g(B)=√(1+B) B^(−3/2) at 1/2, with the constant inside the multiplier. More precisely every gap is at least (1/(2n))∫₀ᴰ (−∂_B g_y)(1/2) dy where g_y=(1+y)√(1+2y+B)/(y+B)^(3/2). This lower bound increases with D and at the second endpoint D≥2D₀. At the first endpoint the FF gap of the candidate pair is O(√D₀ (D₀+1/n)/n) by the smooth scaled density for V/√D near B=1/2, whose D=0 limit 2q/√(B(1−B)) has zero B derivative there. Hence RP sets the distance.

For distinct endpoints suppose along a subsequence the distance is O(n⁻²). All V are at least a constant times n^(−1/2). By TWO-029 and Δ log q≥1/n, at least one P must be O(1/n), hence both are. Therefore D=O(1/n) at both and both B stay bounded away from zero, since P/(qD) is bounded and its density diverges uniformly if B,D→0. Take convergent subsequences for nD and B. The two limits of nD differ by at least R. But nP and √n V have matching limits between the packets. Their ratio V²/P tends to (4/R)√(B/(1+B))/(1−B), strictly increasing in B, forcing identical limiting B. Then nP∼nD q g(B) forces equal nD limits, a contradiction. This excludes every competing cross-endpoint sequence.

### TWO-082 · Common scale in the timing ratio

The two leading factors of q in V² and one in P leave q→1/R in the last ratio of TWO-031. The earlier expression without that constant is the limit for V²/(qP). Both are strictly increasing in the limiting B for fixed R. The separation coefficient and computed distances are unchanged.

## TWO-032 · Arithmetic of the weakest reading

For **every fixed real R>1**, the eventual closest pair is the same pair as TWO-031, but the asymptotic timing distance has two terms:

    Δ_n ∼ max{ (8√3/3) D₀/n,  2R √D₀/n² },
    D₀ = R(1−{n/R})/n.

Here { } denotes fractional part, so a threshold hit exactly on the grid advances to the next site. The second term can reverse which clock separates the pair. To see it, expand V/(q√D) near B=1/2. At D=0 its value at B=1/2−u is 4+8u²+O(u⁴). The contribution from nonzero D to the difference of the two readings is O(Du) in these units by smoothness of the integral after removal of the integrable factor. Put u=1/(2nq). The absolute FF gap thus differs from 2√D/(qn²) by O(√D/n⁴+D^(3/2)/n), negligible on the larger indicated scale. This also explains why TWO-031 needs only the RP term for rational R.

Here are details ensuring no hidden competitor. Pass to subsequences with nD₀ either bounded below or tending to zero. In the first case TWO-031's argument applies unchanged. In the second, the displayed distance is o(n⁻²). At any later endpoint both V≥const/√n and P≥const/n by TWO-030. A competing cross-endpoint pair must therefore satisfy those same bounds on both members up to constant factors. TWO-029 would force |Δlog q|=o(1/n), impossible. A pair at a common later endpoint has RP distance at least const/n². At the first endpoint the two largest widths already minimize the RP gap. If n²D₀ tends to infinity, this suffices for the equivalent, and indeed for exact minimization since FF is then strictly smaller than RP at those widths. Otherwise pass to a subsequence with n²D₀ bounded. On the width grid the first difference in FF moving away from B=1/2 is positive by the expansion above. Strict convexity in width then makes every subsequent difference larger. Thus both minima occur for the same pair. This subsequence argument also gives eventual uniqueness.

### TWO-033 · Two arithmetic examples and a design rule

* Pell example. For c=√2−1, R=√2+1 and positive p²−2n²=1, the next grid position is j₀=p−n for large n. Hence D₀=R/[n(p+n√2)]∼R/(2√2 n²). Both terms have order n⁻³ and FF is larger because R/(2√2)<3R²/16. At n=93222358 the direct gaps are about 4.86631×10⁻²⁴ and 5.50631×10⁻²⁴ respectively.
* Put c=1/2−Σ_{m≥1}10^(−m!), R=1/c. At n=10^(m!) the previous partial sum through m gives the next grid point, D₀∼R n^(−m−1). The paired distance falls faster along this sequence than any fixed inverse power. At n=10⁶, j₀=389999, direct gaps are approximately 1.18431×10⁻²⁹ and 8.21173×10⁻²⁴. SAMcalc 4.1.0 slips.py → slips.log uses (7)–(8) at scale 250 with c enclosed by the fourth partial sum and a tail of at most 2×10^(−120). This checks the two named packets, not exhaustive finite minimality at these larger n.
* If the physical preparation permits either n or n+1, choose the resolution m with larger 1−{mc}. The two points on the unit circle have circular separation min(c,1−c), so the larger deficit is at least that constant. This restores a Θ(n⁻²) weakest distance for fixed known R. The tradeoff is a different constituent count. It cannot be implemented by rebinding a camera after preparation.

## TWO-068 · Independent finite joint-count check

factor_check.py → factor_check.log reproduces every retained joint mass at n=2000 and 5000 from table{n}.json by another counting direction. The RP threshold sweeps upward in rank. At each remaining endpoint larger packet sizes are RP-admissible first, so maintain the minimum accepted size. Earlier than the last nine constituent positions no FF rank survives the terminal cutoff in either table. There count scalar suffixes by a running sum of accepted continuations. At those last nine positions keep FF rank counts, combining by maximum. As in the original bounded computation, encountering a size above 90 freezes the accrued maxima. The difference between consecutive threshold histograms gives each joint mass. All agree, including the placeholders. This checks the bounded counting algorithm independently, using the same SAMcalc rank enclosures. The observed 5000-case check took about 1.83 seconds on this worker including reading both saved tables. It excludes time-table construction and does not establish a fastest algorithm.

## TWO-069 · How many local checks does the clock actually save?

Under the fair-cut prior of TWO-024, at fixed R>1, a receiver given either exact clock or both clocks can save on average

* **11/4 individual cut reads** with adaptive choices,
* **19/8** if all positions must be chosen together after seeing the clock.

These are the limiting optima as n grows, relative to reading all n−1 cuts. The receiver knows n, R and the pacing, may preprocess possible times, and must recover the exact ordered partition with zero error. Only queries of one original binary cut count, each costing one. Time comparison and preprocessing are outside this query count. The information limit of about 2.797 bits and the attainable adaptive saving of 2.75 reads are distinct. For sufficiently large n the minimum worst-case count is n−2. Indeed the terminal-singleton fiber has 2^(n−2) members and the clock decides the terminal cut, so reading every other cut suffices.

When J≤√n the singleton completion exceeds **every** nonsingleton time for all sufficiently large n by TWO-024, and the last singleton has distinct time for each J. This makes the entire conditional fiber exactly the one defined by J. The exceptional probability times n tends to zero. At J=0 one cut is saved. For J=j≥2 in this typical range, n−j−2 prefix cuts are independent and unrestricted. They must all be read. Two cuts bound the singleton, and the j-constituent suffix cannot have any singleton. For j=2 the saving is three. For j≥3 the two end cuts inside the suffix must be absent; the remaining m=j−3 consecutive cut bits form a uniform independent set on a path, meaning no adjacent ones.

Write A_m for the number of such paths, A₀=A₋₁=1, A₋₂=0, A_m=A_{m−1}+A_{m−2} for m≥1. Every path bit must be included in a fixed query set by comparing all zeros with one isolated one. Adaptively **read from an endpoint, skipping its neighbor whenever a one appears**. Let T_m be the sum of optimal adaptive costs over all paths. This strategy gives T₀=T₋₁=0 and

    T_m=A_m+T_{m−1}+T_{m−2}.

For optimality let the first query leave lengths l,r on its sides. A zero leaves independent paths of these lengths. A one leaves lengths l−1,r−1, with −1 meaning an empty remainder. Independent subproblems have additive optimal expected costs, since conditioning on all bits of the other problem only supplies independent randomization. By induction the excess aggregate cost over the endpoint recurrence is exactly

    T_l A_r+T_r A_l+T_{l−1} A_{r−1}+T_{r−1} A_{l−1}−T_{m−1}−T_{m−2}
        = A_{l−2} A_{r−2}.

For one derivation, the endpoint policy saves one query for each one except at the last site. In the two branches sum these missed final ones on the two residual paths, accounting for the two forced neighbors of an interior queried one. For l,r≥1 the excess is
A_{l−2}A_r+A_l A_{r−2}+A_{l−3}A_{r−1}+A_{l−1}A_{r−3}−A_{l−1}A_{r−1}−A_{l+r−1}.
Use A_{l+r−1}=A_{l−1}A_{r−1}+A_{l−2}A_{r−2} by splitting at a site. Endpoint equality is immediate. Thus every interior first query is strictly worse.

The series A(z)=(1+z)/(1−z−z²), T(z)=(A(z)−1)/(1−z−z²) give A(1/2)=6, (zA′)(1/2)=26, T(1/2)=20. Using the J law, adaptive savings equal 7/8+(26+4·6−20)/16=11/4. Fixed savings equal 7/8+4·6/16=19/8. queries.py → queries.log checks all 45150 first choices through length 300 with integer counts and independently sums the partial expectations.

## TWO-070 · Formal check of the first-query penalty

Lean 4.37.1 accepted Path.lean. In PathReads, A n is the report's A_{n−2} and T n is its T_{n−1}. The theorem first_read derives the excess identity from the integer recurrences at all nonnegative side lengths, using Fibonacci addition and two-step induction. The theorem interior gives strict positivity for two nonempty sides. Path.log contains both axiom reports (propext, Classical.choice, Quot.sound). Translating a cut into two independent subproblems and taking the probabilistic limit are the analytic steps of TWO-069.

## TWO-078 · What a measurement of query cost adds to the recurrence

The optimal path strategy in TWO-069 gives a direct SAMcalc observation problem. Counting admissible bit strings has Hankel rank two. Reading their aggregate query cost instead has rank four. More generally the aggregate of any nonzero polynomial of degree r in the query cost has **exact scalar recurrence order 2(r+1)** as path length varies.

Let P_m(t) sum t raised to the number of endpoint-policy queries over all allowed strings on m sites. Then P₋₁=P₀=1 and P_m=t(P_{m−1}+P_{m−2}) for m≥1. A zero removes one site, a one removes two except for the final-site convention. With H=z+z²,

    Σ_{m≥0}P_m(t) z^m = (1+tz)/(1−tH).

The r-th derivative at t=1 is the generating function for total falling factorial costs of order r. For r≥1 it is r!(H+z)H^(r−1)/(1−H)^(r+1). At either root of 1−H the numerator is r!(1+z)≠0. No lower derivative can cancel the highest pole. For r=0 the numerator is 1+z. These are proper fractions, so multiplying by the reduced denominator gives an order 2(r+1) recurrence, and any shorter recurrence would give a smaller denominator. Equivalently the infinite Hankel rank is that order, since the first dependent column gives a recurrence. An exact rational autonomous linear realization needs at least that many state coordinates, as all its scalar Hankel matrices factor through the state space. The derivative construction achieves that dimension using consecutive pairs of derivatives of orders 0 through r. This counts state dimension with fixed linear update and readout, allowing arbitrary fixed initialization and preprocessing.

SAMcalc 4.1.0 observe in path_observe.py → path_observe.log measures operator/vector/scalar orders 4/4/2 for A_m and 4/4/4 for T_m on the same four-state system. The latter has oldest-first weights (−1,−2,1,2) and starts 0,2,5,12,25,50,96,180. Adding 4A_m preserves rank four. The zero readout gives rank zero. The derivative systems for r=0 through 6 give exact ranks 2,4,6,8,10,12,14. Full inputs and returns are JSON lines interleaved with rank summaries. These measurements count solutions indexed by path length. They introduce no change to the underlying physical clock.

## TWO-079 · The entire distribution of adaptive savings

For the same fair-cut limit and endpoint policy, let Y count individual reads saved. Then

    E[y^Y] = y/2 + y³/8 + 3y⁴/[8(2−y)].

Indeed J=0 and 2 give the first two terms. At J=m+3 each no-neighbor string has probability 2^(−m−4) and saves m+4 minus its query count. Substitute z=y/2, t=1/y in TWO-078 and multiply by y⁴/16. The resulting rational function extends to y=0. The exceptional probability times any fixed power of n vanishes by the exponentially decaying tail in TWO-024, giving convergence of all fixed moments. Thus half the preparations save one read, one eighth save three and the remaining three eighths save four plus an independent geometric count with probabilities 2^(−j−1) for j≥0. The derivative at one recovers 11/4. This extra variation beyond four comes from forced absences following queried ones.

## Handoff · Matching the test to the receiver

For a known static template and a receiver that can register continuously, start with the three weights in TWO-038. Calibrate the angular channels on the same radial coordinate and retain the uncertainty in the signed total. With a ruler bounded above and below, a family of equal splits at progressively smaller separations should give the cubic response in TWO-039. Measuring only ordinary totals at fixed radii changes the available information. With a known template and a known error budget, TWO-050 gives a way to place a small number of ordinary reads instead. For the specific existing angular record use the dual bounds of TWO-057 and the supplied 127-position prefix. The critical multiplier in TWO-074 belongs to the unrounded comparison.

For the formation question, first decide whether the receiver sees a matched packet or the last arrival. Keep a grouping record if packet identity matters. At R=1000, resolutions 2000 and 5000 already show different timing information in the two completion prescriptions even though grouping into singletons already minimizes the FF completion time at each resolution. The limiting query law assumes a specified distribution of cuts. It would be tested by recording the actual cut distribution and last arrivals at controlled resolutions.

The general decision problem left by TWO-007 is to evaluate the envelope criterion efficiently for a supplied nonmonotone ruler. The finite-cost physical implementation of continuous signed weights also remains open. Neither the static clock assignment nor the separate trajectory prescription supplies the rule by which a moving preparation would choose its ruler or groupings. No physical readings were taken here.

## TWO-080 · Replay and scope

Run bash replay.sh in peers/TWO. replay.log records nine byte-matched direct calculation outputs plus factor_check with elapsed time omitted from the comparison. They cover the exact observation ranks, endpoint query costs, split response, angular dual, independent series, launch continuum, omission witnesses, cap threshold and finite joint counts. The same script rechecked Center, Dual, Path and Cap with matching axiom reports. replay/ contains the new outputs. The mathematical statements above identify which parts these checks cover. RESULTS_INDEX.md lists all results and diagnostics. CONNECTIONS.md maps dependencies, LEAN_INDEX.md states formal hypotheses and UPDATE_INDEX.md lists implementation opportunities.

The closing inventory is in EVIDENCE.sha256 (435 files). Check it with sha256sum --quiet -c EVIDENCE.sha256 before rerunning scripts. reconcile.log records the index and artifact check. The report includes two algebraic corrections made during reconciliation, the normalization in TWO-081 and the common timing factor in TWO-082. Both leave the recorded numerical results unchanged.
