TWO-1,3,7,8,9 share the run tree. Packing counts marked multiples only before unaligned edits. Persistence instead needs all adjacent pairs of retained endpoints including singleton intervals. Independent endpoints.py uses aligned tiles, avoiding the clipped greedy failure in check1.txt. Can one compress the terminal cost curve?

TWO-44,48,49 use distinct scales. Exponentially high Gaussian bandwidth absorbs conductor growth for sufficiency. The sparse lower estimate instead benefits from damping log²(T)/T to remove truncation error while retaining asymptotically the entire logarithmic diagonal. Energy.md §Sparse uses the same local analytic inputs. Can this local recovery give quantitative estimates with explicitly varying frequency sets?

TWO-74 and TWO-76 use Laplace abscissae for eventual signs. In Shell.md §One cutoff a scaled secondary singularity must have smaller ordinate and larger real part, ruling out cancellation at a minimal ordinate in the strip. This removes one integration. For TWO-74a with two deterministic first-shell bounds the common P term disappears. Which scaled singularity controls that difference?

TWO-83 and TWO-87–89 give a second-order arithmetic test. The norm-square coefficient at r=0 separates the growing first derivative squared from its lower-rate cross term with the second derivative. curvature.py shares the log grid but uses independent Euler expansions. Can the mixed term itself be bounded more tightly by a direct arithmetic sum?

TWO-107–108a,104,97 join via analytic log error. Uniform decoder bounds are needed only up to Re w=3, where the Cayley disk has frequency width proportional to the square root of its maximum real reach. This improves the storage bound for strong projection. Does the storage order for this projection itself have a matching lower bound? TWO-107's lower price concerns every binary input and a different output.

TWO-118 and TWO-120 use determinant weights at distinct stages. Optimizing the full covariance before coupling weighted minors replaces the deleted-row count by a probability sum. ProbesReview.md gives a quadratic bound, with the tradeoff of more auxiliary rows. TWO-123 meets TWO-80 at poles 2ρ−1, and TWO-125 uses the same selection weights as TWO-94 on simple poles, eliminating a fractional exponent.

TWO-128,131,132,134 and FOUR-207 share cumulative reconstruction or repetition. LiftReview.md uses late exact scalar knots and vanishing second differences instead of integrating noisy slope estimates. This retains all poles on square time under either separate error model. The new code trades away the dithered reference pattern. Simultaneous cascaded errors were not studied.

TWO-73 and TWO-142 detect attainment via different observations. The geometric gamma weights allow uniform approximation of the derivative by the edge Fourier series after normalization. PhaseReview.md gives the critical bit profile. TWO-144 and TWO-145 combine via a weighted prefix quota, allowing marked erasures even on long missing blocks.

TWO-144,149 combine through erased minority-count quantiles. TWO-139 and TWO-150 combine through Turán amplification on shrinking log intervals for polynomially sparse heights. The general reciprocal-summability hypothesis alone gives no fixed q<1 in this argument. TWO-153–155 use strip width for both the tail suppression and the analytic lower bound.

THREE-13–16 and TWO-2 use the same S₂,L input from Companion Thm 4. Removing L² from W exposes the smaller scale log(W/L²) and the bound 1−I on normalized nearest-root displacement. THREE-18 permits evaluating these scales from exact jets with known suffix. Which limiting envelopes occur for the arithmetic words remains open.

THREE-76 and TWO-104 share the projection onto the orthogonal complement of B H². Here the projected input is I=B G_h and the residual nodes are translated zeros after multiplicity cancellation. The measure of shifts supporting any negative energy equals Θ−1/2. THREE-79 illustrates the finite-grid aliasing problem for attempting to infer this support numerically.

THREE-83–86. At h=0 the exact M7 integer samples recover the line divisor and M3 at k=1 on a b interval recovers the right divisor, hence by symmetry the whole divisor. Independent uniqueness arguments in MotionReview.md use the parent limits. How much error can the observations tolerate for finite height recovery? The pair test in §Energy isolates the additional clustering cost beyond diagonal summability.

THREE-109–111 link causal feedback to parity through the repeated-square residue 1/2 and slow variation. Independent analytic checks and replay of shared instrument in BridgeReview.md. The first failure below 41 excludes earlier starts only for the specified convention. Can a different delayed kernel reduce the finite bridge cost?

THREE-113–116 extend THREE-105 from polynomial to near-quadratic logarithmic sign counts by matching log moments. The coding error is entire, yet the construction only bounds absolute convergence on a far-right half-plane and does not give the vertical growth control needed to substitute into THREE-108 directly. RankReview.md removes causality from the converse. What entire error growth is attainable with three generators?

THREE-127–135. Raw natural boundary and analytic repair concern different readouts. The balanced channel also realizes compact connected empirical limit sets at the infimum entropy dimension (FiberReview.md). Can prescribed statistics coexist with power-delay repair at the full threshold?

FOUR-53 with the Ingham estimate quoted in FOUR/RIGIDITY.md reduces pulse block widths below √n by arbitrary fixed log powers. FOUR-60 suggests dropping all terms below a fixed exponential threshold before interpolation. DoublingReview.md checks both mechanisms. Further question is whether sparse replacement resistance can survive with a fixed fraction of bad pulse readings.

FOUR-101–110. The backward lag feasibility condition in PartitionReview.md gives all-width extremizers for bounded increments. At arithmetic scale h the diameter V controls sampling loss and short orbit motion simultaneously. The raw-map RH variation bound loses its power saving at Θ=1/2, leaving the positive-time lower travel estimate unresolved by this method.

FOUR-132–140. Global optimal graphs supply the feasible histories for interval piercing and adaptive splitting. The eight-row SAMcalc control and compressed policy checks share the fitted graph, while graphs/verify.py independently checks the compressed recurrence. Probe prices concern full vertex observations. Exact full-graph one-lie costs in FOUR-142 merit follow-up.

FOUR-144–148. The negative part of the LP response vectors gives a single overhead formula for arbitrary row tables that specializes to common graph layers. The graph-specific pending rule avoids an extreme-point enumeration. Can such a rule be found for general fractional R?

FOUR-171–180. Overshoot geometry and phase telescoping join through common translates of y. The linear word discrepancy in GapReview.md is uniform even at rational resonance. Capture suppresses late crossings of any fixed rational threshold. The raw and swept boundary cases require separate information about local phases.

## Post-snapshot synthesis

R-ONE-056–059 resolve the exact one-lie costs left open in FOUR-142 and extend to all budgets. The graphs and observation model are shared with FOUR-137. Interval demands come from FOUR-135 and FOUR-138. Independent minimax and row checks are in graphs/. The cut at 39 retains cross-cut obligations by a compulsory disagreement interval on each side. The product proof uses a quantitative savings condition (1) in TruthfulPrice.md, separate from the general leading slope in FOUR-145. The saved first-factor and second-factor searches show two different costs of compressing truthful histories. A next synthesis question is whether other observed products satisfy (1) after ordering their factors. No universal equality for arbitrary graphs is assumed.

R-ONE-061 checks the upper direction of FOUR-142 via explicit strategy trees. The graph inputs are shared with the minimax searches. The verification uses direct rival distances, avoiding dependence on the packing recursion for those upper bounds. The order of row expansion affects labels, so forward enumeration must respect stored predecessor order when comparing row IDs. The two checks are complementary. Neither direct upper verification nor a feasible set of credit inequalities by itself proves optimality.

R-ONE-062 confirms the multiplicity-six boundary of FOUR-142 directly on input rows, independently of the interval extraction in multip.cpp. R-ONE-063 leaves open the general necessity question for the product bound. The two successful orderings establish sufficiency only.
