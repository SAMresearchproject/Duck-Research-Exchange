# TWO findings

Serials 001–387 correspond exactly to REVIEW.tsv lines. Serials 388–428 record synthesis, repairs and extensions. Parent paths relative to the source peer. No control_outcome returned unless specified in the review.

**R-TWO-001 | ONE-51 · Mixed universal batch threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-55 with ψ=id,f=b yields A_j=2^j−1. Least balanced p forces 2^(t−min e_i)≤p−1. If cap b binds at that p then b<max A so threshold already passes (e≤pt). REVIEW.tsv:1,6  
**Artifacts:** REVIEW.tsv:1, ONE/RESULTS_INDEX.md:265 REPORT.md:608–639  
**Priority:** highest

**R-TWO-002 | ONE-52 · Last unseen sites lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under failure b≥1 forces p≤b+1 since pt−e≥p−2 when e<2t (minimal p gives e<(p−1)t). Omitting site i spends 1+y_i extra misses-equivalent giving cap 1+y_i. b=0 two sites each once per batch while erased so e>2t defeats final pair. REVIEW.tsv:2  
**Artifacts:** REVIEW.tsv:2, ONE/RESULTS_INDEX.md:391 REPORT.md:640–654  
**Priority:** high

**R-TWO-003 | ONE-53 · Mixed damage verification**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Enumerate either null or ≥b+1 true columns, choose erasures then flips from complement. replay/mixed.out b=2,e=3 gives 7 patterns times Σ C(10,z)Σ C(10−z,i)=96237 for z≤3,i≤2. 41×11×10 seeded cases.  
**Artifacts:** REVIEW.tsv:3, ONE/RESULTS_INDEX.md:1285 mixed.py:49-end  
**Priority:** high

**R-TWO-004 | ONE-54 · Independent false alarms and misses**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-55 ψ=0 gives p=2, A_j=j so threshold 2t. Fixed pair requires >b+f+e disagreements by splitting damage. Erase e then N_b−1 NO leaves alternative with ≤b misses, truthful f more mimics null. Repeat until NO or >f YES gives matching N_b+e+f. REVIEW.tsv:4  
**Artifacts:** REVIEW.tsv:4, ONE/RESULTS_INDEX.md:397 REPORT.md:660–667  
**Priority:** high

**R-TWO-005 | ONE-55 · General superadditive error charge**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Superadditivity bounds outside-D charge below by sum of separate charges. Missing NO columns grow by A recurrence. Balanced erasures minimize cost since marginal savings ψ(A_j) fall. REPORT.md §Charge gives matching adversary including p=b+2.  
**Artifacts:** REVIEW.tsv:5, ONE/RESULTS_INDEX.md:403 REPORT.md:670–704  
**Priority:** high

**R-TWO-006 | ONE-56 · Five charge models**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Terminal enumeration filters alternative by misses+ψ(false) and null by false alone. replay/charge_test.out counts 2484,2104,1924,2104,2324. floor(x/2) superadditive by remainder carry. 33×10 per specialization.  
**Artifacts:** REVIEW.tsv:6, ONE/RESULTS_INDEX.md:1987 charge_test.py:32-end  
**Priority:** medium

**R-TWO-007 | ONE-57 · Direct depth inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For e<2t least p equals 2+ψ(A_u) by shrinking, u=t−floor(e/p). r columns at u−1 and p−r≥1 at u justify V_u stop. Dropping columns and redistributing erasures only reduces cost. e≥2t fails iff f+e>2t giving initial floor. replay/depth_fast.out matched 25850.  
**Artifacts:** REVIEW.tsv:7, ONE/RESULTS_INDEX.md:1291 REPORT.md:710–720  
**Priority:** high

**R-TWO-008 | ONE-58 · Endpoint formula for linear charging**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For z=1+λ, pV_u=z(z^(2u)−1)/λ. u≥U+2 forces pV_(u−1)≥f via previous level. C caps u. Second derivative sign z^u−1≥0 so floor of maximum attained at endpoint. f=0 by erased base. replay/linear_depth.out 50000 matches.  
**Artifacts:** REVIEW.tsv:8, ONE/RESULTS_INDEX.md:1297 REPORT.md:722–732  
**Priority:** high

**R-TWO-009 | ONE-59 · Count stability and a trillion-tick record**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Each genuine edge floor monotone in rate at nonnegative ticks, first crossing changes count even if endpoints alias (0 and 1 versus 1/2). polygon.py:5–15 integer sqrt bracket and two half-open gaps by alternating floors give 692307692311 in polygon.out.  
**Artifacts:** REVIEW.tsv:9, ONE/RESULTS_INDEX.md:409 REPORT.md:734–762  
**Priority:** high

**R-TWO-010 | ONE-60 · Stable clock polygon**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Affine displacement changes sign at most once. Each side admits directed floor test. Four active lines enclose reference. polygon.py:16-end and polygon.out certify four closure vertices by one-sided lattice offset. Convexity extends to hull, exclude upper facets.  
**Artifacts:** REVIEW.tsv:10, ONE/RESULTS_INDEX.md:415 REPORT.md:763–772 registers.txt:1  
**Priority:** high

**R-TWO-011 | ONE-158 · Finite remainder and 58 exceptions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. T=2d+e. Bn−m=K and m≥Bd+e allow d ticks one side, d−1+e other. Consecutive denominators use distance from common integer ≤1/d with strict odd case. replay/center_count.txt and center_exceptions.out. Graph paths exceeding shorter period revisit both states by label injectivity and never fail, validating pruning. 145,330 gives 61<64.  
**Artifacts:** REVIEW.tsv:11, ONE/RESULTS_INDEX.md:1489 REPORT.md:2027–2037 center_bound.cpp:7-end  
**Priority:** high

**R-TWO-012 | ONE-159 · No tick loop for fine grids**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under ONE-154 first separating integer lies strictly above lower scaled endpoint and at most upper. Minimal mediant by positive integer coordinates. Maximal jumps alternate hence Fibonacci growth up to ceil(mn/K). replay/centered_solver.out 4623 matches. K≥mn both first distances 1 so baseline holds.  
**Artifacts:** REVIEW.tsv:12, ONE/RESULTS_INDEX.md:721 REPORT.md:2039–2045  
**Priority:** high

**R-TWO-013 | ONE-160 · Edge-only search fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. K=52 unit rates on 22,21 give residuals 4/11,10/21. First distinguishing fractions ±2/5 with signs reflected, no denominator ≤4 inside. replay/edge_scan.out sole miss 8 vs 9. Interior Farey gap needed.  
**Artifacts:** REVIEW.tsv:13, ONE/RESULTS_INDEX.md:2041 REPORT.md:2047–2051  
**Priority:** medium

**R-TWO-014 | ONE-161 · Universal resolution plateaus**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-154 edge B=b gives m≤bM−K else B>b gives m/B≤M/(b+1), c=0 one-sided. Interior j≥3 gives j+l≤jl/3+3. Half-gap loses ≥1/(2M) unless touching (h≤2). Either c=1 endpoint loses ≤2·4^ω(K)+1 via inclusion-exclusion error ≤2^ω and density ≥2^−ω. K≤M² implies ω!≤M² hence subpower. Larger K gives L=1. REVIEW.tsv:14  
**Artifacts:** REVIEW.tsv:14, ONE/RESULTS_INDEX.md:727 REPORT.md:2053–2076  
**Priority:** high

**R-TWO-015 | ONE-162 · Exact two-search compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-161 discarded c≥2 halves m bounds, B≥b+2 gives 2M/(b+2)+1. At m=Bd equality costs one sign. Candidate ≥U therefore exact. At junction third competitor deficit 1/(b+1)^2. Interior b=2 deficit ≥4/33, b≥3 use 2/(b+1)−2/(2b−1). M/(b+1)^2 dominates subpower loss except diagonal handled separately. REVIEW.tsv:15  
**Artifacts:** REVIEW.tsv:15, ONE/RESULTS_INDEX.md:733 REPORT.md:2078–2089  
**Priority:** high

**R-TWO-016 | ONE-163 · Adding 250 billion bins buys seven ticks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. B=3 gives m=999999999999 and 999999999989. Twice quotient plus nonzero remainder indicator yields seven tick difference. replay/plateau.out verifies 666666666666 and 666666666659 and four comparison ranges.  
**Artifacts:** REVIEW.tsv:16, ONE/RESULTS_INDEX.md:1495 REPORT.md:2090–2101  
**Priority:** high

**R-TWO-017 | ONE-164 · Rational correction dichotomy**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-162 fixes strict winner. For r=1 omit primes of u dividing z from radical to make offset coprime. r=2 odd u use radical of 2u on z/2 when even. Fixed offsets periodic modulo r rad(uδ), rounding modulo rB. For r≥3 force δ≡−1 mod r and z multiple of all coprime candidates ≤D. For r=2 even u force az≡1 mod4 blocking 1. Dyadic binomial bounds log z=O(D), while r²u divides z permits δ=r. Junction bounded by descent. REVIEW.tsv:17  
**Artifacts:** REVIEW.tsv:17, ONE/RESULTS_INDEX.md:739 REPORT.md:2103–2120  
**Priority:** high

**R-TWO-018 | ONE-165 · Unbounded correction witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At 3/2 r=3, at 22/5 r=2 and u even so separate ONE-164 constructions apply. replay/rational_plateau.out D=256 corrections 514/3 and 263. Seven scaled ranges.  
**Artifacts:** REVIEW.tsv:18, ONE/RESULTS_INDEX.md:1501 REPORT.md:2121 rational_plateau.py  
**Priority:** high

**R-TWO-019 | ONE-166 · Discrete limiting law with all moments**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. If δ>D then n=1 ensures positive interval of ≥floor(D/r) candidates. Common primes with z divide offsets. Inclusion-exclusion as row 14 forces k≈log₄D distinct small factors less fixed ω(u). Uniform tail ≤(C log log D)^k/k! by reciprocal product union and dyadic prime count. Stirling gives exp(−(1/log 4+o(1))log D log log D), hence all moments by truncation. Fixed atoms periodic by row 17. REVIEW.tsv:19  
**Artifacts:** REVIEW.tsv:19, ONE/RESULTS_INDEX.md:745 REPORT.md:2123–2135  
**Priority:** high

**R-TWO-020 | ONE-167 · Exact distribution at ratio three halves**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. B=3 implies exact E=2δ/3. Mod 9 excludes 3 divides n and each remaining prime of δ must miss z. Conditional independent divisibility by CRT gives survival differences. replay/scale_law.out support 82 through 360 and period 9×2×5×7×11=6930 through 12. δ=1 has two surviving classes of nine.  
**Artifacts:** REVIEW.tsv:20, ONE/RESULTS_INDEX.md:1507 REPORT.md:2137–2147  
**Priority:** high

**R-TWO-021 | ONE-201 · Shortest repeated span**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-200 with s=1 gives V≥p(c−1−e). Inside shortest maximal span another label cannot tie c. Subtract p(c−1)+1 agreements and e losses from qV+1. Using V≥c−1 too gives H≥max(r,p²r−qe). Under ONE-199, C/33≥H+e allows absorption factor 33p/(33p−1), overhead ≤(e+1)/16. REVIEW.tsv:21  
**Artifacts:** REVIEW.tsv:21, ONE/RESULTS_INDEX.md:823 REPORT.md:2518–2532  
**Priority:** high

**R-TWO-022 | ONE-202 · Negative shifts attain the budget**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Nested sorted alphabets with extra symbol at join. For r=Rₚ distribute min(e,r(p−1)) as p−v, so shorter advances (v+1)p vs vq. Unprotected qΣv−pr=max(r,p²r−qe)≤H. Suffix deletions complete exact budget, r=0 uses only ordinary joins. replay/mixed_clock.out  
**Artifacts:** REVIEW.tsv:22, ONE/RESULTS_INDEX.md:1609 REPORT.md:2533–2541  
**Priority:** high

**R-TWO-023 | ONE-203 · One more ambiguous tick**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At p=942, R=floor((944+943×940)/942²)=1. At 943 it vanishes. T difference 942×942−943×941=1. replay/mixed_clock.out K=944 gives 889248 vs 889247 for K=945, H=944 split equally.  
**Artifacts:** REVIEW.tsv:23, ONE/RESULTS_INDEX.md:1615 REPORT.md:2541 mixed_clock.py  
**Priority:** high

**R-TWO-024 | ONE-204 · Mixed decoder with exact ambiguity detection**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under n−1>2(e+2h) intact transitions exceed half. Canonical sorted index ceil((Py−R)/A) constant on membership cells. At most h outside and e+h missing copies. ONE-197 reflected interval finds smallest denominator q with pq≤M. Splitting around R finds second distinct alphabet since coprime P,A expose each boundary. Same votes and timing across cell. p=1 inverse mod 1 is 0. replay/mixed_tests.out  
**Artifacts:** REVIEW.tsv:24, ONE/RESULTS_INDEX.md:829 REPORT.md:2543–2555 mixed_repair.py:51-end  
**Priority:** high

**R-TWO-025 | ONE-205 · Alignment by modular distance**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Free origin absorbs first residual. Nonnegative deletion increments require least forward modular distances, attained independently with suffix slack. Reinsert equal run copies for free. Deleting one removes ≤2 changes. At weight k skip if processed−k≤h, take with cost a−b+p[b>a]. Dual Fenwick searches use strict upper side, ≤h+1 weights per run. replay/mixed_tests.out  
**Artifacts:** REVIEW.tsv:25, ONE/RESULTS_INDEX.md:835 REPORT.md:2556–2572 mixed_repair.py:9–50  
**Priority:** high

**R-TWO-026 | ONE-206 · One true tick resolves the mixed example**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 4Σp⁶=19560 for p=1..4. At extended N, n−1=888308>3768 so decoder applies. replay/mixed_tests.out brute words and five extensions. 471 phase shift on unit cycle preserves rotation class.  
**Artifacts:** REVIEW.tsv:26, ONE/RESULTS_INDEX.md:175 REPORT.md:2573–2578 mixed_tests.py  
**Priority:** highest

**R-TWO-027 | ONE-207 · Optimal independent clock sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform independent rate and phase, K≥2. All-zero adaptive path span T includes lift between same-bin endpoints of mass 1/(TK²). Uniform word requires T≥K^(n−2). Condition on V,KU mod 1. K lifts permute inserted label for coprime tick, retaining dilated readings. Start 0,1 gives equality including n=2. REVIEW.tsv:27  
**Artifacts:** REVIEW.tsv:27, ONE/RESULTS_INDEX.md:187 REPORT.md:2581–2594  
**Priority:** highest

**R-TWO-028 | ONE-208 · Phase-independent scheduling**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Positive times. Reduced divisibility orders K-supported factors D by KD_i dividing D_next. Shift by 1/(KD_i) fixes later labels, cycles current via unit even with offsets. Failure at zero offsets gives relation (b/g,−a/g), nonzero contrast product proportional to sum k^−2 over 1 mod K by row 29. REVIEW.tsv:28  
**Artifacts:** REVIEW.tsv:28, ONE/RESULTS_INDEX.md:1621 REPORT.md:2595–2606  
**Priority:** high

**R-TWO-029 | ONE-209 · Triple rule**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For 0,a,a+b primitive kernel (b,−a−b,a) after two Haar averages. Bin integration selects frequency congruent to contrast, zero contrast forces zero frequency. Fejér means bounded by one. Primitive contrast forces multiplier 1 mod K, paired cube sum strictly positive K>2. Divisible coordinate precludes contribution. K=2 always has even difference. REVIEW.tsv:29  
**Artifacts:** REVIEW.tsv:29, ONE/RESULTS_INDEX.md:1627 REPORT.md:2607–2618  
**Priority:** high

**R-TWO-030 | ONE-210 · First binary dependence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Even product periodic in doubled phase with alternating gaps. Ordering changes at integral pair differences times doubled rate, exact linear trapezoids between. replay/examples.out 1/3,0,−1/15. Middle vanishes also by half-rate shift.  
**Artifacts:** REVIEW.tsv:30, ONE/RESULTS_INDEX.md:1633 REPORT.md:2619–2624 four_moment.py  
**Priority:** high

**R-TWO-031 | ONE-211 · Two odd times and two even**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Normalized two-even two-odd quartets through 175. Odd sum shift cannot decide these. Open beyond finite count. ONE-213/214 cover progression and rectangle subsets. REVIEW.tsv:31  
**Artifacts:** REVIEW.tsv:31, ONE/RESULTS_INDEX.md:1639 REPORT.md:2625–2634  
**Priority:** high

**R-TWO-032 | ONE-212 · Denominator shortcuts fail**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Early denominator divisibility by 3 and odd parity both fail. replay/examples.out extensions 0127 and 0,1,3,16 give 1/35 and 1/130.  
**Artifacts:** REVIEW.tsv:32, ONE/RESULTS_INDEX.md:2275 REPORT.md:2635–2638  
**Priority:** low

**R-TWO-033 | ONE-213 · Extending a progression**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Primitive −d,0,d,t. Odd t flips under half-rate shift. Even t permutes d odd lifts giving s(dz+tu)/d. Integrating symmetric interval yields 4[A(d+t)−A(d−t)]/(dt). Triangle half-period area gives A(k)=1/4−(−1)^floor(k/2)/(8k), even under k→−k. Substitute to recover signed reciprocal. replay/symmetric_ticks.out 780 cases.  
**Artifacts:** REVIEW.tsv:33, ONE/RESULTS_INDEX.md:841 REPORT.md:2639–2654  
**Priority:** high

**R-TWO-034 | ONE-214 · Four labels with fixed dependence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Distinct rectangle. Mixed residual has variance 1/3 and integer support ±1,0 via ONE-215, binary product is parity. Expectation 1−2/3=1/3 without sine expansion. replay/symmetric_ticks.out 590 cases.  
**Artifacts:** REVIEW.tsv:34, ONE/RESULTS_INDEX.md:847 REPORT.md:2655–2663  
**Priority:** high

**R-TWO-035 | ONE-215 · Universal carry**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Affine lifts cancel. Signed residual sum integer in (−2,2) has mean zero, pair independence gives second moment Σc²/12. Four distinct coefficients ±1 give each sign 1/6, repeated middle gives 1/4. Binary merges signs. replay/carry_grid.out and REVIEW.tsv:35  
**Artifacts:** REVIEW.tsv:35, ONE/RESULTS_INDEX.md:853 REPORT.md:2665–2670  
**Priority:** high

**R-TWO-036 | ONE-216 · Fourth label prediction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. K≥3. Carry determines fourth given first three, conditioning reduces entropy. −Σp log p=log3−log2/3. Zero guess succeeds 2/3. carry.submitted.json → carry.out TWO_CARRY COMPLETED CERTIFIED_ENTROPY 256 bits width 6/2^255. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:36, ONE/RESULTS_INDEX.md:1645 REPORT.md:2671–2676 carry.return.json  
**Priority:** high

**R-TWO-037 | ONE-217 · Exact grid covariance**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Grid denominator m=M/gcd(K,M). Conditional on common residue mod g=gcd(m,d), quotient pair uniform independent. Thus covariance (g²−1)/(12m²). Expand variance with signs +−−+ yielding numerator 2m²−2g(a)²−2g(b)²+g(a+b)²+g(a−b)² over 6m². m=1 zero. replay/carry_grid.out 2940 cases.  
**Artifacts:** REVIEW.tsv:37, ONE/RESULTS_INDEX.md:1651 REPORT.md:2677–2684  
**Priority:** high

**R-TWO-038 | ONE-218 · Finite emulation criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. K divides M by marginal. Row 37 with a=b=1 forces g(2)=2 then a=1,b=d−1 forces g(d)=d. T=1 needs marginal only. Conversely KL divides M puts all crossing knots and grid-rate phase boundaries on mesh. Periodic trapezoids and half-open counting exact. replay/exact_law.out  
**Artifacts:** REVIEW.tsv:38, ONE/RESULTS_INDEX.md:859 REPORT.md:2685–2692  
**Priority:** high

**R-TWO-039 | ONE-219 · Sharp uniform record budget**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Constant prefixes force K²L by unique lift, first positive exit at d costs 1/(2K²d(d−1)) for K≥3. Largest dyadic d forces factor 2. Knot p/q collision slopes congruent mod q, hinge integral J(K−p/q)²/2 cleared by 2L. Binary reflection doubles half integral. T=1 uniform. replay/exact_law.out  
**Artifacts:** REVIEW.tsv:39, ONE/RESULTS_INDEX.md:865 REPORT.md:2693–2707  
**Priority:** high

**R-TWO-040 | ONE-220 · Exact joint law by quadrature**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. With first label zero fix initial bin, sorted phase boundaries give gap lengths affine between pair knots even for nonconsecutive ticks. Rotate by common shift for all labels. replay/exact_law.out 56 denominator cases and 308 grid checks. T=1..6 unique m counts 12,12,12,13,14,14 times four.  
**Artifacts:** REVIEW.tsv:40, ONE/RESULTS_INDEX.md:1657 REPORT.md:2708–2711 exact_law.py  
**Priority:** high

**R-TWO-041 | ONE-264 · Restart and multi-error checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Canonical M²/4 states times choose(L−1,2) give 16,192,1536 for L=3..5. Sensor flips by adaptive call number, equality assertion checks both parameters. replay/test_many_lies.out and lie_stress.out phase 176,1184,7863, sweep 350 restarts 252..256.  
**Artifacts:** REVIEW.tsv:41, ONE/RESULTS_INDEX.md:1771 REPORT.md:3250–3254 test_many_lies.py:4-end  
**Priority:** high

**R-TWO-042 | ONE-264a · Phase harness scope**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. NameError x outside nested scope. Explicit parameter restores target. replay/lie_stress.out phase counts as ONE-264. Local harness only.  
**Artifacts:** REVIEW.tsv:42, ONE/RESULTS_INDEX.md:2317 lie_stress_setup.err:last3 lie_stress.py  
**Priority:** low

**R-TWO-043 | ONE-265 · Two batches with b false answers**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fixed b, w=2b²+2b+1, a dyadic, k=wa. Rows 44–45 yield exact known-step 2k−1. Rows 46–48 imply Θ_b(log a) extra. Reflection sends phase v to N−1−v and u to −u preserving labels. Rate tests in first batch, phase plan uses full b regardless. replay/batch_fault.out  
**Artifacts:** REVIEW.tsv:43, ONE/RESULTS_INDEX.md:985 REPORT.md:3258–3269  
**Priority:** high

**R-TWO-044 | ONE-266 · Triangular phase profile**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Adjacent allowances r,s require r+s+1 cuts in ≤N sites. Summing counts endpoints once, internal twice, giving triangular weights sum 2b+1+2b². Empty arcs remove ≤2b endpoint allowance. Regular grid window 4b distinct flips. Oriented observed ones differ from compatible prefix weight by ≤errors. Thus center profile dominates and costs wa−1. replay/batch_fault.out  
**Artifacts:** REVIEW.tsv:44, ONE/RESULTS_INDEX.md:1777 REPORT.md:3270–3281  
**Priority:** high

**R-TWO-045 | ONE-267 · Stability and exact known-step price**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Averaging implies s²≤n(J+2b). Consecutive geometric sums lack common zeros, so reciprocal Laurent series converges absolutely on unit circle, folded convolution bounds L1 gap fluctuations by O_b(k(J+1)). Each zero gap costs Θ(a), hence O_b(1) at J=0. Endpoint deductions only around zeros give O(1/k) average, integrality rounds AM-GM bound to 2k−1. REVIEW.tsv:45  
**Artifacts:** REVIEW.tsv:45, ONE/RESULTS_INDEX.md:1783 REPORT.md:3282–3295  
**Priority:** high

**R-TWO-046 | ONE-268 · Grid rigidity under unit multiplication**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Units randomize each gcd class. Radius a/2 detects nonmultiples of a/Q with Ω_b(1/k), short chains count O_b((J+1)^2). Cross pairs ≥n(n−largest class)/2. Quantized gap errors then O_b((J+1)^2). Radius wa repeats with cubic exceptional count. Hole isolated from polylog outsiders and duplicates by O_b(1/k) per point, doubling central gap violates k+o(a). Untouched window forces s≤J. REVIEW.tsv:46  
**Artifacts:** REVIEW.tsv:46, ONE/RESULTS_INDEX.md:1789 REPORT.md:3296–3307  
**Priority:** high

**R-TWO-047 | ONE-269 · Extra probes form an error code**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Grid identical for lifts 1+2kj. Averaging excludes O_b(s/k) fraction with extra cuts. Distance ≤b would require sharing center cuts. Window shorter than 2k forces identical sites and a divides 2Δj times query time. 0<abs(Δj)<a/2 forces even times so Ω(a) extra cuts. Packing radius floor(b/2) on remaining a/2(1−o(1)) words gives s≥h+floor(b/2)log₂ h−O_b(1). REVIEW.tsv:47  
**Artifacts:** REVIEW.tsv:47, ONE/RESULTS_INDEX.md:991 REPORT.md:3308–3315  
**Priority:** high

**R-TWO-048 | ONE-270 · Logarithmic rate test**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. First harmonic ≥1/π vs transformed odd frequency distance ≥3 giving ≤1/6 by sine chord. Uniform random O(log M) probes miss each pair with probability <M^−5, union over M^4, repeat 2b+1. replay/batch_fault.out finite seeded widths 20,28,28,36. Distinct reflection classes required.  
**Artifacts:** REVIEW.tsv:48, ONE/RESULTS_INDEX.md:1795 REPORT.md:3316–3330,3226  
**Priority:** high

**R-TWO-049 | ONE-271 · Concentration transition at 3/2**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Using ONE-116–118 cells, qφ(q) areas ≍1/(nq²) yield sum n^−s Σφ(q)q^(1−2s). Small D contributes O(n^(1−2s)ΣD^(1−s)) by ≤2D choices per q, likewise E. After n^(3s−3) scaling small q tail O(ε^(3−2s)), contact tail O(ε^(2−s)) below critical, leaving coprime Riemann integral. At equality harmonic coefficient ρ, above summable with q=1 β adjustment. REPORT.md §Concentration  
**Artifacts:** REVIEW.tsv:49, ONE/RESULTS_INDEX.md:139 REPORT.md:3335–3366  
**Priority:** highest

**R-TWO-050 | ONE-272 · Matching clocks concentrate at rational slopes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Normalize row 49 by C_s, giving φ(q)q^(1−2s)/C_s for q>1. Mean at s=2 diverges by harmonic sum. Fixed q cell Jacobian q²(n−1) gives area tending to one containing unit square. Excess area fraction equals TV distance to uniform square. Conditional independent clocks factor, binary reflection required. Critical truncation q≤n^u gives u. REPORT.md §Concentration  
**Artifacts:** REVIEW.tsv:50, ONE/RESULTS_INDEX.md:997 REPORT.md:3367–3376  
**Priority:** high

**R-TWO-051 | ONE-299a · Tightening an L-series display**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. 10000 pairs did not settle 22 displayed places at r=4. Increase to 300000 in ONE-299. Endpoint display disagreement concerns precision only. REVIEW.tsv:51  
**Artifacts:** REVIEW.tsv:51, ONE/RESULTS_INDEX.md:2341 REPORT.md:3780–3790 three_line.err:end  
**Priority:** low

**R-TWO-052 | ONE-300 · A triangular filter measures direction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under ONE-291 odd periodic b kills even H. For each divisor d partial sums b(m) on multiples bounded by period times sup by pairing. Abel in one index controls weighted average uniformly. Fixed d has no constant Fourier term so O(N)×O(1)/N²→0. Absolute summability permits limit. replay/window_line.out  
**Artifacts:** REVIEW.tsv:52, ONE/RESULTS_INDEX.md:1057 REPORT.md:3791–3801  
**Priority:** high

**R-TWO-053 | ONE-301 · Orientation at every denominator**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Harmonic b kills q not divisible by k. Local positive powers for p outside k sum to (I−p^−r P_p)/(1−p^−r). Unit mean z of sine squared ≥1/4 from Ramanujan sum at k/gcd(k,2). Tail/main ≤π(ζ(4)−1)/√z<1, hence negative for k≥3. k=2 sine zero. REVIEW.tsv:53  
**Artifacts:** REVIEW.tsv:53, ONE/RESULTS_INDEX.md:1063 REPORT.md:3803–3814  
**Priority:** high

**R-TWO-054 | ONE-302 · Rate profile encoded by durations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-276/277/281 for s≥3,K≥3. Small q triangle widths O(1/n) replace joint continuous densities by product at rational slope. Large q tail multiplied by product suprema. Shifts average K lifts, sign pairs evenize, unit sum for q dividing n+1 vs inverse for coprime. Lipschitz error O(1/n). replay/weighted_duration.txt  
**Artifacts:** REVIEW.tsv:54, ONE/RESULTS_INDEX.md:1069 REPORT.md:3816–3834  
**Priority:** high

**R-TWO-055 | ONE-303 · Isolate rate contrasts by divisibility**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. CRT fixes inverse classes through P^j, other prime powers divide m eventually. Divisor terms cancel, only P powers survive coprime contrast. After P^r/λ scaling tail ≤2 sup(B)/(P^r−1). Dense differences and all-divisible shift multiplier ζ(r−1)/ζ(r)+λ>0 recover constant. REVIEW.tsv:55  
**Artifacts:** REVIEW.tsv:55, ONE/RESULTS_INDEX.md:1861 REPORT.md:3835–3844  
**Priority:** high

**R-TWO-056 | ONE-304 · Invert duration averages on prime grids**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Conditional unit class kills divisor terms containing P. At Pj eligible inverse lifts exclude common d by inclusion-exclusion, reindex to d^−1a mod P with j/d lifts. P_d and T_j separately multiplicative. Dirichlet convolution μ*1=identity in both inversions. Tails by integral test, norms ≤ζ(r+1),ζ(r) after scaling. REVIEW.tsv:56  
**Artifacts:** REVIEW.tsv:56, ONE/RESULTS_INDEX.md:157 REPORT.md:3845–3864  
**Priority:** highest

**R-TWO-057 | ONE-305 · Polynomial sufficient sampling length**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Incomplete period ≤q gives mean error O(q^(2−r)/T), summable even r=4. Forward error O(1/PT) for Lipschitz inputs. P^r amplification with T≥P^(r+1) leaves grid interpolation order 1/P including endpoints. Missing additive constant fixed by normalization for single density. REVIEW.tsv:57  
**Artifacts:** REVIEW.tsv:57, ONE/RESULTS_INDEX.md:1867 REPORT.md:3865–3869  
**Priority:** high

**R-TWO-058 | ONE-306 · Complete sensor symmetry and calibrated recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform references invariant under common shifts j/K and reflection. ONE-303 recovers folded B. Each support-localized reference isolates one preimage on open half-bin. Fewer than 2K leading profiles leave continuous null section via maximal minor. Disjoint bumps cancel total integral, small scaling maintains positivity. Finite nonuniform probabilities outside lower bound. REVIEW.tsv:58  
**Artifacts:** REVIEW.tsv:58, ONE/RESULTS_INDEX.md:163 REPORT.md:3870–3877  
**Priority:** highest

**R-TWO-059 | ONE-307 · Quadratic contact quadrature**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Triangle coordinate density 2(1−z) gives E z=1/3,E z²=1/6. Expand 6(x+tz)(1−x−tz), replacing exactly one area factor before inclusion-exclusion. replay/weighted_duration.txt 24×3 exact second differences. Negative side at integer uses reflection.  
**Artifacts:** REVIEW.tsv:59, ONE/RESULTS_INDEX.md:1873 REPORT.md:3878–3886  
**Priority:** high

**R-TWO-060 | ONE-307a · Two lengths insufficient in a direct comparison**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. m,2m leave primes outside 2,3,7 active. At 504 scaled contrast positive versus −12/25. Combining m,4m preserves P=5 reflected residues. replay/weighted_duration.txt and weighted_pairs.out. Finite correction does not implement ONE-303 CRT limit.  
**Artifacts:** REVIEW.tsv:60, ONE/RESULTS_INDEX.md:2119 REPORT.md:3886 weighted_pairs.py  
**Priority:** medium

**R-TWO-061 | ONE-333 · Packed transform at every histogram size**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. N=2d, k=Nu/q, i=qj/r mod q reduces ki to Nuj/r mod N. Orders 1,2 vanish. CRT unit coordinates give correlation by reversing second input. Digit sums ≤2n_j−2 so no carry base 2n_j−1. Product ≤2^(ω(r)+1)φ(r). Sum over r dividing q uses Σφ=q. replay/any_reader.out  
**Artifacts:** REVIEW.tsv:61, ONE/RESULTS_INDEX.md:103 REPORT.md:4181–4192 any_reader.py  
**Priority:** highest

**R-TWO-062 | ONE-334 · General integer recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For d≤256 direct jump sum checks encoding. All trials compare recovery to explicit quadratic residues mod 1009 and reencode. replay/any_reader.out 99+16 sizes, 10000 total 4876939, 4 iterations, 3900 products.  
**Artifacts:** REVIEW.tsv:62, ONE/RESULTS_INDEX.md:1921 REPORT.md:4193–4196 any_reader.py:trial  
**Priority:** high

**R-TWO-063 | ONE-335 · Exact supremum condition number**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ONE-332 odd dilation norm ≤√j and μ inverse bound Z(5/2)/Z(5). CRT valuation levels equally weighted after p^v amplitude square. Each selected prime multiplies by σ√p until truncation. Cesàro squared geometric sums approach (1−σp^−5/2)^−2. Log tail absolutely summable, both signs on same dimensions force ratio Z(5/2)^2/Z(5). replay/sharp_rates.out  
**Artifacts:** REVIEW.tsv:63, ONE/RESULTS_INDEX.md:97 REPORT.md:4197–4218  
**Priority:** highest

**R-TWO-064 | ONE-336 · Optimal universal scalar step**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Scaled normal eigenvalues 32[m²,M²]/π⁶. Equal opposing endpoint errors force c=π⁶/(16(m²+M²)). Sharp via row 63. replay/sharp_rates.out c=29.3540607520874952317075026 contraction 0.1915913640796058398362400. Euler alternating differences ≤1 by integral, tail ≤2^−160.  
**Artifacts:** REVIEW.tsv:64, ONE/RESULTS_INDEX.md:1927 REPORT.md:4219–4230  
**Priority:** high

**R-TWO-065 | ONE-337 · One bit without references**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Given x={KkU}, two consecutive increments take adjacent values distinct even K=2. Equality from two low or two high requires phase lengths (1−2x)+ and (2x−1)+. Total abs(1−2x) equals triangle response. x=1/2 always switches. REVIEW.tsv:65  
**Artifacts:** REVIEW.tsv:65, ONE/RESULTS_INDEX.md:1933 REPORT.md:4232–4235  
**Priority:** high

**R-TWO-066 | ONE-338 · A quarter turn restores direction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Half-circle symmetric difference length twice distance to nearest integer. Integrate triangle twice by parts for odd coefficients 4/(πj)^2. Quarter shift gives minus χ₄ sine. Odd μ inversion by multiplicativity and absolute summability. Trig density covers atoms. replay/quarter_reader.out  
**Artifacts:** REVIEW.tsv:66, ONE/RESULTS_INDEX.md:1165 REPORT.md:4236–4250  
**Priority:** high

**R-TWO-067 | ONE-339 · Two readings per trial recover the full histogram**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Harmonics Nh±a integrate to ±a/n cosine and a/n sine factors. Tail row norm ≤π²/8−1. Alternating sine only at Nyquist. N−1 midpoint moments plus normalization. Fewer admit zero-sum perturbation. replay/quarter_reader.out includes N=2 and four-bin profile.  
**Artifacts:** REVIEW.tsv:67, ONE/RESULTS_INDEX.md:13 REPORT.md:4251–4269  
**Priority:** highest

**R-TWO-068 | ONE-340 · Sharp one-bit sample complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fresh binary trial risk. Alias norm ≤√j by gcd preimages, odd tail ≤3^−1.5+1/√3<1. Equal allocation sums variances O(N²/M). Paired sign flips cost summed KL ≤32ε²/N per trial by centering at channel mean. Chain and average over floor(N/2), TV ≤1/2 at small ε≈min(1,N/√M), wrong pair costs ≥2ε²/N. REVIEW.tsv:68  
**Artifacts:** REVIEW.tsv:68, ONE/RESULTS_INDEX.md:73 REPORT.md:4270–4285  
**Priority:** highest

**R-TWO-069 | ONE-341 · Finite quarter-turn experiment**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. G multiple N and 4k aligns kinks. Rate midpoint times k plus quarter offset lies on 1/(2G) phase grid, giving exact linear quadrature. replay/quarter_sample.out nine seeded cells, N=16 n=4096 M=61440 error 0.01414018846 normalized 3.39364523.  
**Artifacts:** REVIEW.tsv:69, ONE/RESULTS_INDEX.md:1939 REPORT.md:4286–4292  
**Priority:** high

**R-TWO-070 | ONE-341a · Private helper import**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Star import skipped private _inverse. Explicit import restores solver. replay/quarter_sample.out complete after fix.  
**Artifacts:** REVIEW.tsv:70, ONE/RESULTS_INDEX.md:2371 quarter_import.err:end quarter_sample.py:2  
**Priority:** low

**R-TWO-071 | THREE-00 · Source identity and offline routes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Verify paired bytes against mappings.txt and original returns. All six paths match, 3.1.0 hash bda04cc5… and eleven separate COMPLETED results. tri/source  
**Artifacts:** REVIEW.tsv:71, THREE/RESULTS_INDEX.md:1627 REPORT.md:3225  
**Priority:** medium

**R-TWO-072 | THREE-01 · Bundling dominates fixed thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. D=2b+e+1 copies survive e removals with strict majority. Old separating interval between marked tests has ≤D−1 bits. Erase to ≤2b, sorted midpoint within b of every prefix simultaneously, including odd remaining length. tri/robust.out  
**Artifacts:** REVIEW.tsv:72, THREE/RESULTS_INDEX.md:277 REPORT.md:151–156  
**Priority:** highest

**R-TWO-073 | THREE-02 · Robust partition equivalence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-01 permits refining to min(n,1+floor(q/D)) interval blocks under nonnegative weights. Repeated boundaries realize any partition. Balanced binary recursion on block count costs ceil log₂K even with zero mass. tri/robust.out  
**Artifacts:** REVIEW.tsv:73, THREE/RESULTS_INDEX.md:283 REPORT.md:157–162  
**Priority:** highest

**R-TWO-074 | THREE-03 · Monotone optimization**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Monge cross difference equals left width times right mass plus right width times left mass. Leftmost optima monotone even at ties. M endpoints per row, overlapping searches only at pivots give O(KM log(2M)+n). tri/robust.out  
**Artifacts:** REVIEW.tsv:74, THREE/RESULTS_INDEX.md:925 REPORT.md:163–167  
**Priority:** high

**R-TWO-075 | THREE-04 · Finite checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Sum multiset counts Σ_n C(n+4,5) over n=2..5 times four budgets gives 836. Containment and optimum comparisons reproduced including 17/7. tri/robust.out  
**Artifacts:** REVIEW.tsv:75, THREE/RESULTS_INDEX.md:1423 REPORT.md:168–172  
**Priority:** medium

**R-TWO-076 | THREE-05 · Median shortcut**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Median cut 0 for [4,3,2,1] yields (4+3×6)/10. Cut 1 gives 2 and cut 2 gives 2.8. Tripling tolerates one flip. tri/example.out  
**Artifacts:** REVIEW.tsv:76, THREE/RESULTS_INDEX.md:1429 REPORT.md:172  
**Priority:** medium

**R-TWO-077 | THREE-06 · Count sufficiency and two batches**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Sorting simultaneously minimizes cost for every truth by nesting. Adjacent residuals r,s need r+s+1 tests in disjoint cut ranges. Spacings add for distant pairs. t=x caps multiplicity and last 2b entries determine all future windows including b=0. tri/batches.out  
**Artifacts:** REVIEW.tsv:77, THREE/RESULTS_INDEX.md:271 REPORT.md:110–115  
**Priority:** highest

**R-TWO-078 | THREE-07 · Shared lie capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Padded paths uniquely recover truth then offsets. V_r counts signed compositions by support. Separate old runs by 2b blanks so at most one contributes. Child ≤ceil(T/V_r)V_r≤T+V_r−1. Constant losses negligible for fixed b,R. Renewed budgets instead iterate THREE-01. tri/volume.out  
**Artifacts:** REVIEW.tsv:78, THREE/RESULTS_INDEX.md:265 REPORT.md:116–138  
**Priority:** highest

**R-TWO-079 | THREE-08 · Batch checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. 35 endpoint designs replayed in tri/batches.out. Packed [1,2,…] recurrence equals signed ball by last displacement. 747,91,2012 achieved for specified schedules after correction. tri/volume.out  
**Artifacts:** REVIEW.tsv:79, THREE/RESULTS_INDEX.md:1435 REPORT.md:139–144  
**Priority:** medium

**R-TWO-080 | THREE-09 · Rounding correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Previous volume misses concurrent rounding at neighbors. For b=1,r=3 current V=7 vs previous 5. THREE-07 charges 7−1, corrected 20³ schedule reaches 747. tri/volume.out  
**Artifacts:** REVIEW.tsv:80, THREE/RESULTS_INDEX.md:1441 REPORT.md:143  
**Priority:** medium

**R-TWO-081 | THREE-10 · Offset entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE_OFFSET parent ent.return.json 128 bits. Six signed unit vectors plus origin equiprobable injectively for fixed truth. Entropy −7(1/7)log(1/7)=ln7, CERTIFIED_ENTROPY. tri/source  
**Artifacts:** REVIEW.tsv:81, THREE/RESULTS_INDEX.md:1447 REPORT.md:174–175  
**Priority:** medium

**R-TWO-082 | THREE-11 · Finite widths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. THREE-07 finite gap left by padded volume. THREE-12 resolves via recursion with implementation size limits. tri/finite.out  
**Artifacts:** REVIEW.tsv:82, THREE/RESULTS_INDEX.md:1453 REPORT.md:143–181  
**Priority:** medium

**R-TWO-083 | THREE-12 · Exact arbitrary finite feedback**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For each nondecreasing count assignment require all t children feasible after subtracting absolute deviations. Empty schedule leaves ≤1. Bad prefix persists by subsequence. Discard intervals ending below future minimum. 6²×3=108 two-stage matches. tri/finite.out  
**Artifacts:** REVIEW.tsv:83, THREE/RESULTS_INDEX.md:259 REPORT.md:177–184  
**Priority:** highest

**R-TWO-084 | THREE-13 · Eventual affine periodicity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Multiplicity cap M by truthful report. Zero-padded windows test all counts. Replace H+3b final labels by zeros then route from reset within H. Only loses candidates around seam. Bounded integer normalized scores must cycle. b=2 tail 3,3 gives gain 5 every 6 from q=10. tri/periodic.out  
**Artifacts:** REVIEW.tsv:84, THREE/RESULTS_INDEX.md:253 REPORT.md:185–191  
**Priority:** highest

**R-TWO-085 | THREE-14 · Batch order reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For h=3,4 first, triangular sums 10/11 and 20/18. Last cycles gain two per two, hence opposite placements. tri/orderlaw.out  
**Artifacts:** REVIEW.tsv:85, THREE/RESULTS_INDEX.md:247 REPORT.md:193–195  
**Priority:** highest

**R-TWO-086 | THREE-15 · Fixed first width harmonic weights**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. K sum of two box Gram matrices. Interior maxima propagate by b steps to endpoints or exterior zero so symmetric endpoints positive, u nonnegative. Km≤q+2b+1 by endpoint discounts, multiply by u. Floor(qu) suffices. Direct [1,3,1] convolution of 3223 and 53435 gives constants 11,18. tri/slopes.out  
**Artifacts:** REVIEW.tsv:86, THREE/RESULTS_INDEX.md:241 REPORT.md:197–212  
**Priority:** highest

**R-TWO-087 | THREE-16 · Unique one-lie slope reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. b=1 empty center costs ≤2(floor(h/3)+1)≤h−1 at h≥7. Slack pays adjacent missing discounts. Endpoints only O(1) loss vs first slope (h+1+2u₀)/5. h=1 tie, only h=3 loses. tri/orderlaw.out  
**Artifacts:** REVIEW.tsv:87, THREE/RESULTS_INDEX.md:229 REPORT.md:213–230  
**Priority:** highest

**R-TWO-088 | THREE-17 · Energy bound for batch order**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. On maximizing return cycle with Z holes, total negative slack ≤2bZ by counting missing ends. Difference of two box sums recovers shifted deviation. Mean≥c forces Zc²/2≤energy≤2bMZ, so c²>4bM eliminates holes. Zero slack forces integer constant, attained by truncation. REVIEW.tsv:88  
**Artifacts:** REVIEW.tsv:88, THREE/RESULTS_INDEX.md:235 REPORT.md:231–243  
**Priority:** highest

**R-TWO-089 | THREE-18 · Second width recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Positive u bounds each slack by weighted sum divided by min u. Invert fixed K to get m=qu+O(1). Full support preserves endpoint discounts under ±du so exact gain dΣu eventually. Determinant expansion 3D_prev−D_prevprev verifies tridiagonal inverse bound. tri/fixed.out  
**Artifacts:** REVIEW.tsv:89, THREE/RESULTS_INDEX.md:919 REPORT.md:244–248  
**Priority:** high

**R-TWO-090 | THREE-19 · Inverse bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Residual convolution L1 56<10235 implies Neumann norm ≤633/377 including folding. Binary hole indicator selects inverse coefficients by sign. Thus cZ≤4Z×633/377 below 88Z/13 for Z>0, forcing no holes at h≥87. tri/inverse.out  
**Artifacts:** REVIEW.tsv:90, THREE/RESULTS_INDEX.md:931 REPORT.md:249–263  
**Priority:** high

**R-TWO-091 | THREE-20 · Two-lie order classification**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-19 removes h≥87. Compare exact elimination checked by convolution with graph gain/period. tri/tail2.out continues through 87. Last wins 4,5,6,10 only, ties 1,2. At 5 difference (268−266)/469. tri/twolie.out  
**Artifacts:** REVIEW.tsv:91, THREE/RESULTS_INDEX.md:223 REPORT.md:278–281  
**Priority:** highest

**R-TWO-092 | THREE-21 · Integer range of circular loads**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. D=2b+1, K(I+A) at 0 is D+1, elsewhere D by symmetric ±b offsets. Thus m=(I+A)y−DΣy/V. Common parity ensures averages integral, V divides total. Since V odd, even adjustment spans all totals, index V2^(D−1). tri/circle.out  
**Artifacts:** REVIEW.tsv:92, THREE/RESULTS_INDEX.md:937 REPORT.md:264–270  
**Priority:** high

**R-TWO-093 | THREE-22 · One-period sharp packing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Positive D-period design. Odd slack below D impossible by parity. Subtracting one candidate adds odd V, yielding feasible even slack. Step-b floor differences balance adjacent pairs with discrepancy <1 each. Inverse fluctuations <2 about mean >2, retaining positivity. b=2 H=42 gives 16. tri/circle.out  
**Artifacts:** REVIEW.tsv:93, THREE/RESULTS_INDEX.md:943 REPORT.md:272–277  
**Priority:** high

**R-TWO-094 | THREE-23 · Growing adversarial allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Prior counts each consume ≤2b variation. Group range d=floor√(b³/Q) and spread evenly. Child radial weights decompose into nested intervals, rounding costs one peak. Parent inflation dominates max child. Guard loss b²/(d+1)≤√(bQ)=o(Q), d=o(b), fixed R. tri/growing.out  
**Artifacts:** REVIEW.tsv:94, THREE/RESULTS_INDEX.md:217 REPORT.md:282–302  
**Priority:** highest

**R-TWO-095 | THREE-24 · Sparse volume evaluation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Signed offset generating function (1+x)^k/(1−x)^(k+1) gives (1−x²)V′=(2k+1+x)V. Compare coefficients including j=1. Symmetry streams shorter axis. 33×101 matches. tri/fast.out  
**Artifacts:** REVIEW.tsv:95, THREE/RESULTS_INDEX.md:913 REPORT.md:304–311  
**Priority:** high

**R-TWO-096 | THREE-25 · Guard loss and finite parameter scan**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. R=4 q=b floor√b guards exhaust slots even though singleton needs none. Scan improves b=1000 to 8296. THREE-26 removes grouping. tri/fast.out  
**Artifacts:** REVIEW.tsv:96, THREE/RESULTS_INDEX.md:1417 REPORT.md:302–311  
**Priority:** medium

**R-TWO-097 | THREE-26 · Gap allocation and growing-round capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Gaps dominate allowance changes so child unimodal. Log-concavity via Toeplitz minors gives shifted likelihood ratio decreasing, quantile motion ≤1 per unit. Common quantile plus jitter makes interval events disjoint. Positive left error telescopes postpeak drops ≤V_prev(b)/T. Box bound makes relative losses geometric when bΣ1/Q→0. tri/gap.out  
**Artifacts:** REVIEW.tsv:97, THREE/RESULTS_INDEX.md:211 REPORT.md:74–103  
**Priority:** highest

**R-TWO-098 | THREE-27 · Gap replay and refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Unimodal child costs ≤2b variation rather than accumulating 2b per prior round. q=160,b=8,R=3 gives 4007 vs 261 tri/growing.out. Large rows population only. tri/gap.out  
**Artifacts:** REVIEW.tsv:98, THREE/RESULTS_INDEX.md:907 REPORT.md:104–106  
**Priority:** high

**R-TWO-099 | THREE-28 · Many-round capacity with endpoint correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fixed b. Typical paths have neighbor mass D/J+O(R^⅔) per segment. Choose b segments, one first deviation each, then J→∞ gives D^b/b!. THREE-32 exact weights. Only b-near cuts transfer O(1/z), contraction balances. Rounding costs O(R^b/B), atypical prefix union exponentially small. Corrected THREE-30 retains suffix. REPORT.md#ordered-search  
**Artifacts:** REVIEW.tsv:99, THREE/RESULTS_INDEX.md:205 REPORT.md:313–349  
**Priority:** highest

**R-TWO-100 | THREE-29 · Static prefix failure**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Truth 1 on 0..3 routed wrongly right sees ≤2 instead of ≤0. One flip changes both nominal digits. THREE-28 uses actual-node weights. REVIEW.tsv:100  
**Artifacts:** REVIEW.tsv:100, THREE/RESULTS_INDEX.md:901 REPORT.md:331–335  
**Priority:** high

**R-TWO-101 | THREE-30 · Ordered cleanup**  
**Status:** Unconditional  
**Summary & key equation(s):** corrected. Large group update coefficient for lower allowance is 8/G after division, order 1/K at minimal large width. O_b(1/K) reset absorbs bounded stretch. Protected prefix isolates arrival and exp(O_b(L²)) cross costs occur ≤b times. THREE-28 unchanged. REPORT.md#ordered-search  
**Artifacts:** REVIEW.tsv:101, THREE/RESULTS_INDEX.md:895 REPORT.md:351–373  
**Priority:** high

**R-TWO-102 | THREE-31a · Oversized bin item**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Unrestricted item may exceed C−U at (4,4,4). Delayed admission and small ratio precondition needed. tri/cleanup.out  
**Artifacts:** REVIEW.tsv:102, THREE/RESULTS_INDEX.md:1399 REPORT.md:375–377  
**Priority:** medium

**R-TWO-103 | THREE-31b · Unprotected branch**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. At five 256 blocks singleton label alone admits other erroneous reports. Repeating both comparisons b+1 times prevents entry. tri/cleanup.out  
**Artifacts:** REVIEW.tsv:103, THREE/RESULTS_INDEX.md:1405 REPORT.md:375–377  
**Priority:** medium

**R-TWO-104 | THREE-31c · Protected branch checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Abstract packing checked separately from true comparisons. tri/cleanup.out 62,363,1364. Protected index 6 only among 13 for b=1..4. tri/protect.out  
**Artifacts:** REVIEW.tsv:104, THREE/RESULTS_INDEX.md:1411 REPORT.md:375–377  
**Priority:** medium

**R-TWO-105 | THREE-32 · Exact count conservation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Factor common child generating function. Each nonempty side telescopes to t(1−t). Adding truthful factor gives 1−t² at endpoints and inside. (1−t²)F′=(z+1+(z+1−2r)t)F. z≥r sufficient for internal children, z=r−1 binary. Replaces slack weights. tri/balance.out  
**Artifacts:** REVIEW.tsv:105, THREE/RESULTS_INDEX.md:199 REPORT.md:379–397  
**Priority:** highest

**R-TWO-106 | THREE-33 · Run-length branch balancing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Ordered runs split at M−1 cuts hence ≤runs+M−1 pieces, each ≤2b+1 destinations by support. 272 volume matches. Cumulative floor targets imply adjacent loads differ ≤1. Single-node demo. tri/balance.out  
**Artifacts:** REVIEW.tsv:106, THREE/RESULTS_INDEX.md:889 REPORT.md:399–403  
**Priority:** high

**R-TWO-107 | THREE-34 · Binary trailing capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Maximal feasible yes cut minimizes no burden. If a+n≥H use H−n spent, else full core when feasible adds H−g spent, else split at maximal i with G(a,i)+n−i≤H. Remaining no branch has i spent,n−i fresh in split. Base a+n at r=0, n=0 gives a. tri/strategy.out  
**Artifacts:** REVIEW.tsv:107, THREE/RESULTS_INDEX.md:949 REPORT.md:405–417  
**Priority:** high

**R-TWO-108 | THREE-35a · Cache and helper**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Triple cache filled by depth 18, interrupted at 19. Endpoint helper uses a+n at zero even for n>1. Transcript pruning made original called case n=1. REVIEW.tsv:108  
**Artifacts:** REVIEW.tsv:108, THREE/RESULTS_INDEX.md:1459 REPORT.md:409–425  
**Priority:** medium

**R-TWO-109 | THREE-35b · Constant cut**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Constant maximizing cut possible at depth five. Unchanged child fits one fewer round so any genuine split makes both easier. tri/strategy.out  
**Artifacts:** REVIEW.tsv:109, THREE/RESULTS_INDEX.md:1465 REPORT.md:417–427  
**Priority:** medium

**R-TWO-110 | THREE-35c · Strategy replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. 14365 boundary checks against triple states. Branch counts 37,347,1515,6427 using bounded_replies after clamping. tri/strategy.out  
**Artifacts:** REVIEW.tsv:110, THREE/RESULTS_INDEX.md:955 REPORT.md:427  
**Priority:** high

**R-TWO-111 | THREE-36 · Arbitrary ordered allowances**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Appended zero-room is maximized by last feasible yes cut. If whole core fits, split tail across remaining rooms of core and decremented core, otherwise tail all goes no. Singleton capacity complement is binomial sum by Pascal. 7Σ3^i=2541 comparisons and depth 13 gives 500,62,12. tri/core.log  
**Artifacts:** REVIEW.tsv:111, THREE/RESULTS_INDEX.md:961 REPORT.md:429–435  
**Priority:** high

**R-TWO-112 | THREE-37 · Pivot counting**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At last feasible yes cut two adjacent losing children overlap pivot. Spent repeated contributes 1 canceled by negative deficit, fresh repeated charges r−1 and conserves n−1. At j, mass≥L nodes ≤root mass/L. Smaller require both ends ≥L so earlier end supplier is heavy split supporting ≤2 such heirs. Σ(j−1)/L=45 gives 135(n−1), hence denominator r+136. REVIEW.tsv:112  
**Artifacts:** REVIEW.tsv:112, THREE/RESULTS_INDEX.md:193 REPORT.md:437–463  
**Priority:** highest

**R-TWO-113 | THREE-38 · Exact depth curve**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Midpoint minimizes harder reflected child. Direct mapped hit compares full key with disjoint depth marker. r=1 never reaches division by r−1. depths.sh rebuilt to 28. N=8565632, unused 20032128 divided by N reduces to 156501/66919. tri/depth.log  
**Artifacts:** REVIEW.tsv:113, THREE/RESULTS_INDEX.md:865 REPORT.md:465–472  
**Priority:** high

**R-TWO-114 | THREE-38b · Depth resource boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Parent stopped after 28 of 31. Local window transition interrupted at 27. Restart through 28 completed in tri/depth.log. No inference for 29–31. tri/depth.interrupted  
**Artifacts:** REVIEW.tsv:114, THREE/RESULTS_INDEX.md:1639 REPORT.md:467  
**Priority:** low

**R-TWO-115 | THREE-39a · Initial height-17 interval**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At fixed n scan a to first infeasible. Extreme trailing c=2^s−G, loss at c+1. Minimum winning and maximum losing deficits therefore cover all ends. tri/rows.log regenerated through height 17. Tail 12(l+136)/2^l from THREE-37 gives outer 2.066,2.644 with cutoff 20. tri/sandwich.log  
**Artifacts:** REVIEW.tsv:115, THREE/RESULTS_INDEX.md:871 REPORT.md:473–510  
**Priority:** high

**R-TWO-116 | THREE-39b · Extending the upper levels**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Replace tail through l=28 by exact 3/ceil(N_l/2), multiply by l for losing pivot charges. Same height-17 envelope improves to 2.157,2.521. Shared lower rows with 39a. tri/deep.log  
**Artifacts:** REVIEW.tsv:116, THREE/RESULTS_INDEX.md:877 REPORT.md:473–510  
**Priority:** high

**R-TWO-117 | THREE-39c · Depth-20 certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fresh winning split i,j permits ends H−G(j,i),H−G(i,j). Losing pivot adds one fresh on each side and forces ends one beyond feasible. Cap G at H+1, inherit spent pivot bounds. Regenerated tri/envelope.log and merge.log. Summing intercepts over ≤1+C n nodes gives 2.27865,2.39444. Centering exact integer with range assertions. tri/bound20.log  
**Artifacts:** REVIEW.tsv:117, THREE/RESULTS_INDEX.md:187 REPORT.md:473–510  
**Priority:** highest

**R-TWO-118 | THREE-40 · Limiting cost of one wrong threshold answer**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Remove m,l edge truths losing ≤min(m,N_j) options per side at height j by ordered truthful intervals. Replace with exhausted positions. Frontier inherited ends travel single branches so last d=ceil(3log₂t) levels cost dn and earlier ends O(n). Replace A ends by O((A+2^(t−d))/t+1) removed truths per node. Summed deficit ≤δ_t n+O(n log²t/t), liminf subsequence gives convergence. tri/replace_check.log  
**Artifacts:** REVIEW.tsv:118, THREE/RESULTS_INDEX.md:181 REPORT.md:512–558  
**Priority:** highest

**R-TWO-119 | THREE-40b · Two-sided replacement checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Two-sided replacements share only mixed truthful intervals. At no-retained-fresh subtree ordinary binary leaf count suffices. At t=12 triangular pair count 269×270/2=36315 reproduced. tri/replace_check.log  
**Artifacts:** REVIEW.tsv:119, THREE/RESULTS_INDEX.md:1393 REPORT.md:517–524  
**Priority:** medium

**R-TWO-120 | THREE-40c · Constant value**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. One-sided comparison does not constrain approach from above. THREE-41 supplies reverse bound. Constant bracket sharpened by THREE-44 and later THREE-99. REVIEW.tsv:120  
**Artifacts:** REVIEW.tsv:120, THREE/RESULTS_INDEX.md:883 REPORT.md:558–564  
**Priority:** high

**R-TWO-121 | THREE-41 · Effective convergence rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Prefix d≈log₂t gives M>population and ≤2 mixed truthful cells. Promote floor(e_i/(h+1)) positions. New exhausted arrivals total dΣp_i. Rebuild affected cells by replacement, deleting all truthful if necessary. Σ rebuilt y_i≤(2M+A)/(h+1), I coefficient O(log h/h²). Loss O(Tlog²t/t³+Alog t/t²) before scaling. F=O(nt/T),S=O(n log t) give reverse O(log²t/t). REVIEW.tsv:121  
**Artifacts:** REVIEW.tsv:121, THREE/RESULTS_INDEX.md:175 REPORT.md:560–600  
**Priority:** highest

**R-TWO-122 | THREE-42 · Compressed monotone frontiers**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Split corners monotone by changing one fresh to spent, exterior cuts add shifted inherited rows H−n. Dominated corners cannot affect maximal trailing capacity. Re-reduced retained stairs22.log using reduce.py. Heights 21,22 give 2.29838–2.37775 and 2.30871–2.36891. Shared compressed data, independent dense through 20. tri/estimate.out  
**Artifacts:** REVIEW.tsv:122, THREE/RESULTS_INDEX.md:169 REPORT.md:602–613  
**Priority:** highest

**R-TWO-123 | THREE-42b · Encoding diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. At 50.72% dictionary hits expected bytes .5072+3×.4928=1.9856 before overhead. Small gain over two bytes. Pipe closure affects display only. REVIEW.tsv:123  
**Artifacts:** REVIEW.tsv:123, THREE/RESULTS_INDEX.md:1387 REPORT.md:604  
**Priority:** medium

**R-TWO-124 | THREE-43 · Occupancy-weighted certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For deficit D and exhausted A, Q=D+(t+1)n+A. Winning affine inequality implies Q+K≥(t+1+α)n+A. Losing inequality bounds row count by dividing through Q−J−t−1. Sum using S=34209/3200. Reoptimized intercepts give 2.33341–2.34715. tri/weighted22.out  
**Artifacts:** REVIEW.tsv:124, THREE/RESULTS_INDEX.md:163 REPORT.md:614–630  
**Priority:** highest

**R-TWO-125 | THREE-44 · 23-level finite interval**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Same occupancy bound with Q=8388608. Tail S at d=9 is 9+2Q×6.01×74/2^32=137437/12800. Re-reduced tiles23.log and scanned retained 318493 rows. 2.3351033192≤γ≤2.3435610849. Shares frontier with THREE-45. tri/weighted23.out  
**Artifacts:** REVIEW.tsv:125, THREE/RESULTS_INDEX.md:157 REPORT.md:631–649  
**Priority:** highest

**R-TWO-126 | THREE-45 · Public replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Lie at third cut 18 spends allowance for truth 16. Lists 22,11,6,6,5,4,2,1 and outward 64-trit bounds reproduced after depth 28 available. tri/reader.out  
**Artifacts:** REVIEW.tsv:126, THREE/RESULTS_INDEX.md:859 REPORT.md:650–653  
**Priority:** high

**R-TWO-127 | THREE-46 · One saved question**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. N(r+1)≤2^r forces 8 and 10 at 27 and 81. One order capacities 22,76 insufficient, 40,142 suffice next. All pairs achieve lower bound by explicit traversal with true or one flipped reply per word. tri/channels.out  
**Artifacts:** REVIEW.tsv:127, THREE/RESULTS_INDEX.md:151 REPORT.md:654–668  
**Priority:** highest

**R-TWO-128 | THREE-47 · A single alternate reading**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Minimize sum of child alternate counts plus root indicator. Decrement path allowance on both sides. Primary completion by THREE-36. tri/threeviews.out confirms four uses and eight nodes at n=3. n=4 channel 3 costs three nodes with one use or two with two. Channels 1,2 cost seven,five at two uses. tri/rareview.out  
**Artifacts:** REVIEW.tsv:128, THREE/RESULTS_INDEX.md:145 REPORT.md:669–674  
**Priority:** highest

**R-TWO-129 | THREE-47b · Wrong alternate demonstration**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. −+0+ has fourth reading 21 so reply yes at −7 is false. List 81→54→29 then primary channel reaches singleton despite forced lie. tri/tritgame.out  
**Artifacts:** REVIEW.tsv:129, THREE/RESULTS_INDEX.md:853 REPORT.md:675  
**Priority:** high

**R-TWO-130 | THREE-48 · Eight trits with one extra reading**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 6561×17>65536 and N17=6444. Explicit branches switch to arbitrary residual order after exceptional cut, early fresh terminal counts h+1. 6561×18=118098. 60+186+6+5+21=278 alternate nodes at steps 10–14. Visit ceilings on other channels do not imply impossibility. tri/play8.out  
**Artifacts:** REVIEW.tsv:130, THREE/RESULTS_INDEX.md:133 REPORT.md:677–685  
**Priority:** highest

**R-TWO-131 | THREE-54 · Switching orders at eleven trits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-38 single order insufficient. Fresh terminal with h remaining sends up to 2^i−1 spent aside at each split, reserving one for erroneous arrival. Each positive term exceeds sum of predecessors, greedy feasible. Rebuilt verifier checks all 118098 and 4074381 truth/error transcripts. policies.out  
**Artifacts:** REVIEW.tsv:131, THREE/RESULTS_INDEX.md:289 REPORT.md:742–762  
**Priority:** highest

**R-TWO-132 | THREE-54a · Stream name collision**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. manyverify_initial.cpp stream data collides with std::data. Renaming policy_stream compiles and passes both widths. policies.sh  
**Artifacts:** REVIEW.tsv:132, THREE/RESULTS_INDEX.md:1645 REPORT.md:748–751  
**Priority:** low

**R-TWO-133 | THREE-55 · Online terminal recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Strict no becomes negated integer ≤−t−1. Remaining absolute coefficients bound each branch. Two forced contradictions prune safely. Width 11 terminal 1501 assignments 498 compatible. Eight paths per width times (18+23)=328. policies.out  
**Artifacts:** REVIEW.tsv:133, THREE/RESULTS_INDEX.md:979 REPORT.md:764–767  
**Priority:** high

**R-TWO-134 | THREE-56 · Compress policies by departures from balance**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Feasible cut sequence regenerated in stable threshold order. Encode gaps to nondefault ranks with zero terminator. policies.sh bytewise round trips 7418/209239 decisions at 33/1478 bytes plus shared rule. policies.out  
**Artifacts:** REVIEW.tsv:134, THREE/RESULTS_INDEX.md:295 REPORT.md:768–782  
**Priority:** highest

**R-TWO-135 | THREE-56a · Tie order matters**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Unspecified sort ties change ranks without changing original tree. Reencoding original trees in alternative ordering raises 26,1473 to 1259,56783 bytes. policies.out  
**Artifacts:** REVIEW.tsv:135, THREE/RESULTS_INDEX.md:1477 REPORT.md:770  
**Priority:** medium

**R-TWO-136 | THREE-57 · Optimal through fourteen**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For widths ≥3 combine N(r+1)≤2^r with tri/depth.log or THREE-46,48,54 and 14-trit replay. 4782969×28=133923132 leaves slack 294596. n=2 at six forces 9+25>32, n=1 depth four fits only two. policies.out  
**Artifacts:** REVIEW.tsv:136, THREE/RESULTS_INDEX.md:301 REPORT.md:783–800  
**Priority:** highest

**R-TWO-137 | THREE-58 · Addressable departures**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Heap address appends answer bit. Prefix cylinders disjoint at first differing digit, wildcard mass splits equally. Increment h−1 fresh vs one spent makes imbalance monotone per side. path8/11 cost 34/1524 bytes and width-11 example peaks 1356 groups. policies.out  
**Artifacts:** REVIEW.tsv:137, THREE/RESULTS_INDEX.md:985 REPORT.md:801–806  
**Priority:** high

**R-TWO-138 | THREE-59 · Polynomial signed inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At layer k longest started matching suffix fixes all started matches. Comparisons before start use prefix rank. Started matches also reduce to prefix rank as suffix equal. Equality-inclusive rank ≤2q+1 times q+1 patterns and b+1 costs. Outside cuts constant, conflict retained. 800 histories. tri/test_diagram.out  
**Artifacts:** REVIEW.tsv:138, THREE/RESULTS_INDEX.md:307 REPORT.md:807–825  
**Priority:** highest

**R-TWO-139 | THREE-59a · Weighted rotated selection**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Select high suffix first by forward prefix counts times completion masses, reverse after leading digit. Then constrain suffix and recompute low prefix. Zero weights skipped. Selected end rank includes all copies. tri/census.out 11-trit channel 6 cut −24362 rank 25989. tri/test_diagram.out  
**Artifacts:** REVIEW.tsv:139, THREE/RESULTS_INDEX.md:313 REPORT.md:825–829  
**Priority:** highest

**R-TWO-140 | THREE-59b · Census at 128 trits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Opposite continuations satisfy A′_i+B′_i=A_i+A_(i−1) by one match and one miss per word. At n=11,6054+4557=10611. n=128 q=48 b=3 uses 63399 states peak 863. tri/census.out  
**Artifacts:** REVIEW.tsv:140, THREE/RESULTS_INDEX.md:991 REPORT.md:807–810  
**Priority:** high

**R-TWO-141 | THREE-60 · Sharp deterministic width**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Complement budget q−b−1 for acceptance. At join suffix one probes i≤a and suffix two t≤a with complementary D charges. Different r separated by paying remaining budget of smaller. m=Ω(q), e+1=Ω(min(b+1,q−b)) after complement. Extra positions keep residuals distinct. m=15 e=8 gives 2161≥2025. tri/sharp.out  
**Artifacts:** REVIEW.tsv:141, THREE/RESULTS_INDEX.md:319 REPORT.md:831–855  
**Priority:** highest

**R-TWO-142 | THREE-61 · Direct online decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Diagram mass r−1 per fresh and 1 per spent above base F yields same balance order as explicit search. Replan terminal retaining feasible axis. Width 11 peak 343. path_test.py compares addressed cuts against stored decisions. more.out  
**Artifacts:** REVIEW.tsv:142, THREE/RESULTS_INDEX.md:325 REPORT.md:861–867  
**Priority:** highest

**R-TWO-143 | THREE-62 · Nine consecutive axes suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Scan every packed node including negative terminal channel. Verify width-11 single-error tree using only 0..8 or 0..9. 4074381 transcripts each. Codec lengths 6757 and 2530. more.out  
**Artifacts:** REVIEW.tsv:143, THREE/RESULTS_INDEX.md:997 REPORT.md:867–870  
**Priority:** high

**R-TWO-144 | THREE-62a · Consecutive axis search limit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Consecutive sets 2..8 hit two-million visit limit. No infeasibility inference. THREE-63 changes spacing. P/THREE/few.log  
**Artifacts:** REVIEW.tsv:144, THREE/RESULTS_INDEX.md:1657 REPORT.md:869  
**Priority:** low

**R-TWO-145 | THREE-63 · Four spread channels**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Extracted signed axes match floor(11j/m) including 0,2,5,8 at m=4. Every m=4..8 tree verifies all 4074381 transcripts. more.out  
**Artifacts:** REVIEW.tsv:145, THREE/RESULTS_INDEX.md:1003 REPORT.md:871–874  
**Priority:** high

**R-TWO-146 | THREE-63a · Limited spread search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Two and three spread axes hit 20 million visits. m=3 axes 0,3,7 resolved by local scheduling THREE-63b. P/THREE/spread.log  
**Artifacts:** REVIEW.tsv:146, THREE/RESULTS_INDEX.md:1489 REPORT.md:873  
**Priority:** medium

**R-TWO-147 | THREE-63b · Three channels with local visit caps**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Local factor times 2^r caps new cuts while preserving correctness of returned trees. Direct axis scans and transcript replays pass 0 plus (3,7),(4,7),(4,8),(5,9) at four and (2,7) at sixteen. more.out  
**Artifacts:** REVIEW.tsv:147, THREE/RESULTS_INDEX.md:331 REPORT.md:875  
**Priority:** highest

**R-TWO-148 | THREE-63c · Local budget diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Ancestor and local stops are search heuristics. (3,6),(2,6) unresolved at factors 1,4,16. Earlier smaller factors superseded only for successful pairs. P/THREE/budget.log  
**Artifacts:** REVIEW.tsv:148, THREE/RESULTS_INDEX.md:1663 REPORT.md:875  
**Priority:** low

**R-TWO-149 | THREE-64 · Fourteen-trit address file**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Stable tree binary node count 2×5760454+1. Gap-coded heap indices locate 19696 deviations by answer path. Verified 133923132 transcripts and regenerated 49703-byte address file. Worked path uses 27 questions, peak 559. more.out  
**Artifacts:** REVIEW.tsv:149, THREE/RESULTS_INDEX.md:337 REPORT.md:877–880  
**Priority:** highest

**R-TWO-150 | THREE-65 · Padded native counts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Full multiples n preserve signed axes under row padding. Erase unused cells, encode no from t+1 or impossible interval. Repeated and impossible constraints preserved by additive mismatch. 128-trit graph 703×128=89984 cells versus full diagram. tri/bridge.out  
**Artifacts:** REVIEW.tsv:150, THREE/RESULTS_INDEX.md:1009 REPORT.md:881–885  
**Priority:** high

**R-TWO-151 | THREE-66 · Minimum transported cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Raw multiplication by 3 wraps with negation mod R=3^n+1. Inverse −3^(n−j) maps local adjacent cost jumps to odd edges. Noncut arcs constant iff all edges covered. Alternating reachable odd plus unreached even saturate matching. No edges requires bookkeeping only. tri/test_arc.out  
**Artifacts:** REVIEW.tsv:151, THREE/RESULTS_INDEX.md:343 REPORT.md:887–895  
**Priority:** highest

**R-TWO-152 | THREE-66a · Reflected open-arc histogram**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Winding multiplicity equals quotient difference plus start minus end indicators. Inverse route composed with reflection strictly decreasing contraction, unique interior fixed point solving Rx=0 mod R. Integer noncuts never hit cuts by permutation. Restore atoms minus hole. Final counts <packed radix, so modular truncation safe. 525 enumerations. tri/test_arc.out  
**Artifacts:** REVIEW.tsv:152, THREE/RESULTS_INDEX.md:349 REPORT.md:897–905  
**Priority:** highest

**R-TWO-153 | THREE-66b · Eight probes at 4096 trits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Each comparator permutes full range, sum losing counts equals histogram first moment regardless of dependence. n=4096 eight reports give 26 changes,19 cuts,9 stages. At 128 cost totals agree with diagram. tri/arc_census.out  
**Artifacts:** REVIEW.tsv:153, THREE/RESULTS_INDEX.md:1015 REPORT.md:905  
**Priority:** high

**R-TWO-154 | THREE-67 · Select by winding number**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Rotate start, reverse raw order inside signed digit run, replace local t by mass+1−t. Divide P[l]+t−1 by successor sum to choose winding and arc. Seam excludes zero, Nx−Ry=R−x gives x=y+1. Repeated mass end ranks checked on 224 cases. tri/test_unrank.out  
**Artifacts:** REVIEW.tsv:154, THREE/RESULTS_INDEX.md:355 REPORT.md:907–917  
**Priority:** highest

**R-TWO-155 | THREE-67a · First, median and last**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Insert chosen threshold. Prefix through cost i follows G_i=B_i−A_(i−1)+G_(i−1). First, lower median, last at channel 1001 have two misses and correct ranks in 6488-bit population. tri/far.out  
**Artifacts:** REVIEW.tsv:155, THREE/RESULTS_INDEX.md:361 REPORT.md:917  
**Priority:** highest

**R-TWO-156 | THREE-68 · Product evidence and all error marginals**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Product factors on individual jump arcs. Incoming times backward completion sums all paths through a flag exactly once, no division. Expand negative log posterior under normalized mass, dropping zero terms. 144 comparisons against sequential updates. tri/post_check.out  
**Artifacts:** REVIEW.tsv:156, THREE/RESULTS_INDEX.md:367 REPORT.md:919–931  
**Priority:** highest

**R-TWO-157 | THREE-68a · Empty posterior**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Disjoint certain bands leave no positive word at one trit. Z=0, M=[0,0], normalization undefined. tri/post_check.out  
**Artifacts:** REVIEW.tsv:157, THREE/RESULTS_INDEX.md:1669 REPORT.md:929  
**Priority:** low

**R-TWO-158 | THREE-68b · Native entropy agreement**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE_POST_3 weights Z=1123 M=235,151,267,919. Compare THREE_POST_3_VALUE and THREE_POST_DIRECT. Retained 192-bit GEN5_LOG_EVALUATE and GEN5_ENTROPY overlap at 2.5723616501006119144230223…; tri/evidence.out independently recreates operands. tri/compare_post.out  
**Artifacts:** REVIEW.tsv:158, THREE/RESULTS_INDEX.md:1021 REPORT.md:931  
**Priority:** high

**R-TWO-159 | THREE-68c · Entropy of 4096 trits with eight reports**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Full stochastic support includes >2 errors. Denominators 9,7,5,4,13,14,15,16 yield 22 individual cuts and 6508-bit Z. tri/evidence.out regenerated factors. THREE_POST_4096 and THREE_POST_4096_VALUE six-atom evaluation 4497.4373630237837103099090987… nats. tri/compare_post.out  
**Artifacts:** REVIEW.tsv:159, THREE/RESULTS_INDEX.md:373 REPORT.md:933  
**Priority:** highest

**R-TWO-160 | THREE-69 · Next noisy question**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Symmetric channel mutual information h(p+(1−2p)u)−h(p) maximized nearest half, flat at p=1/2. Include cumulative path factors in rank descent. Zero mass gaps preserve earliest tie. 16+28+45+76+90+90=345 order matches. tri/test_posterior.out  
**Artifacts:** REVIEW.tsv:160, THREE/RESULTS_INDEX.md:1027 REPORT.md:935–940  
**Priority:** high

**R-TWO-161 | THREE-93d · Fourteen-trit search with subtree reuse**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Three axes 0,4,9 at cap 96, 1.1 billion visits at checkpoint. Inconclusive then. FOUR-axis construction in THREE-93 remains separate. P/THREE/reuse.log  
**Artifacts:** REVIEW.tsv:161, THREE/RESULTS_INDEX.md:1633 REPORT.md:3227  
**Priority:** medium

**R-TWO-162 | THREE-94 · Nontrivial alarm witness**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. XOR reports with strict tests. Ranks 11,12 yield polarities 00000111 and 00000011, rank 10 changes twice. Final q=12 truthful bits 1,0 inverted by terminal polarity. Thus 0 identifies 11. REVIEW.tsv:162  
**Artifacts:** REVIEW.tsv:162, THREE/RESULTS_INDEX.md:1093 REPORT.md:1239–1242  
**Priority:** high

**R-TWO-163 | THREE-94b · A second switch swaps the answer**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Same two candidates exhausted change budget. Additional switch interchanges predictions. Outside b=1. REVIEW.tsv:163  
**Artifacts:** REVIEW.tsv:163, THREE/RESULTS_INDEX.md:1501 REPORT.md:1241  
**Priority:** medium

**R-TWO-164 | THREE-94c · Complete alarm counts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For each transcript and word XOR fixes unique polarity history. Complete wins subtracted from N binom(t,c) totals. Four feasible cases zero losses through b including t=16,b=3. Initial complement symmetry halves search. tri/alarm_test.out  
**Artifacts:** REVIEW.tsv:164, THREE/RESULTS_INDEX.md:1507 REPORT.md:1243  
**Priority:** medium

**R-TWO-165 | THREE-94d · Prefix guard does not fit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. n=2,t=11,b=2 gives G=4(3+18+36)=228, NG=2052>2048. No guard scale. Corrected harness reports absent scales including other two rejected cases. tri/alarm_test.out  
**Artifacts:** REVIEW.tsv:165, THREE/RESULTS_INDEX.md:1717 REPORT.md:1243  
**Priority:** low

**R-TWO-166 | THREE-94e · Prefix policy replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 64 trits T320 k59 b18 L5. Successive XOR updates compare rank between consecutive cuts. Sample 270 reports, replay exact. Front and even finish at 248 and 216. tri/alarm64.out  
**Artifacts:** REVIEW.tsv:166, THREE/RESULTS_INDEX.md:1513 REPORT.md:1245–1250  
**Priority:** medium

**R-TWO-167 | THREE-95 · Smaller policy reproduces THREE-71**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 177147 exceeds N22 while 21 fails volume. Memo hints affect proposals only. Verified memo11_5_64.bin 441363 nodes and 4074381 transcripts on original 3.1 basis. alarms.out  
**Artifacts:** REVIEW.tsv:167, THREE/RESULTS_INDEX.md:493 REPORT.md:1252–1257  
**Priority:** highest

**R-TWO-168 | THREE-95b · Cyclically equivalent pair directly solved**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Axis separation 6 reverses 5 mod 11. Verified memo11_6_64.bin independently 443111 nodes and 4074381 transcripts. alarms.out  
**Artifacts:** REVIEW.tsv:168, THREE/RESULTS_INDEX.md:1111 REPORT.md:1413–1416  
**Priority:** high

**R-TWO-169 | THREE-95c · Incomplete two-axis trials**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Factor four inconclusive for all second axes and 64 still inconclusive outside 5,6. Search limits do not rank feasibility. P/THREE/memo11.log  
**Artifacts:** REVIEW.tsv:169, THREE/RESULTS_INDEX.md:1735 REPORT.md:1415  
**Priority:** low

**R-TWO-170 | THREE-95d · Reusing complete branches**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Reusing whole subtrees preserves conclusion when independently verified for actual state. reuse11.bin 441319 nodes, 44 fewer than THREE-95. Full 4074381 checks. alarms.out  
**Artifacts:** REVIEW.tsv:170, THREE/RESULTS_INDEX.md:1309 REPORT.md:2735–2739  
**Priority:** high

**R-TWO-171 | THREE-96 · Clipping inside the protected set**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-91 protects through b so L=min(b+1,k) leaves no uncovered lower tail. Background charge differences sum a₀. Central binomial ratio gives 1/(2√H) through 2k+1 then negative-binomial tail ≤1. Floor sqrt plus two dominates sum. At 1253 changes uniform 4096-trit iid 1/10 risk ≤7.963515×10^−40. tri/selfcap.out  
**Artifacts:** REVIEW.tsv:171, THREE/RESULTS_INDEX.md:121 REPORT.md:1258–1273  
**Priority:** highest

**R-TWO-172 | THREE-96b · Earlier clipping still useful**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Shorter horizon t=12199 k=1217 fails doubled allowance at tested b=880..965. Earlier variable L remains useful. Scope limited to checked clipping. tri/selfcap.out  
**Artifacts:** REVIEW.tsv:172, THREE/RESULTS_INDEX.md:1723 REPORT.md:1266  
**Priority:** low

**R-TWO-173 | THREE-96c · Protected cap receiver**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 64-trit b=27 L28 clips entirely inside protection. Recovered 270 sample reports and same digest, front/even 264/237. tri/self64.out  
**Artifacts:** REVIEW.tsv:173, THREE/RESULTS_INDEX.md:1519 REPORT.md:1270–1273  
**Priority:** medium

**R-TWO-174 | THREE-97 · Local change in ordered capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Remove m≈3u/log₂u fresh paying ≥m(log₂m−2) spent by THREE-40. Interior slack ≥18 permits +17,−16 trade or absorb small sibling. Child change z≤17+C(2u+z)/log(2+2u+2z) up to absolute factor, absorb z. Exterior full child ends H−n,n also move but its centered error stays zero. THREE-99 sharpens. tri/oscillation.out  
**Artifacts:** REVIEW.tsv:174, THREE/RESULTS_INDEX.md:499 REPORT.md:1278–1320  
**Priority:** highest

**R-TWO-175 | THREE-98 · Nearly full exponential rate of convergence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. FOUR child ends sum a+c+n giving price increment d_t times n and O(t) slack. Root |d_t|N_t≤2D_h(N_t)+O(t). Multiply by min(Cu/(N_t log(2+u)),1)≤same base^α. For midpoint crossing unmatched free ≤u+o(u), right starts within u of zero, so B+Z costs 4<8. Noncrossing main term shrinks by 1/b, J,B,S,E close before D. Choose α+log₂b<η then sum geometric differences. REVIEW.tsv:175  
**Artifacts:** REVIEW.tsv:175, THREE/RESULTS_INDEX.md:505 REPORT.md:1321–1394  
**Priority:** highest

**R-TWO-176 | THREE-99 · Sharp child slack**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Height one admits only one fresh so replacement loses ≤h−1 of h+1 transcripts. Slack two permits x+2,y−1 or x+1,0 when y=0. At t=3 (0,1,1) x=0,y=1 gives slack one. Depth 12 counts 8121698 and 760754. tri/oscillation.out  
**Artifacts:** REVIEW.tsv:176, THREE/RESULTS_INDEX.md:1099 REPORT.md:1395–1400  
**Priority:** high

**R-TWO-177 | THREE-100 · Depth 25 limits the cost**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-43 with Q=2^25. d=9 tail gives 9+2Q×6.01×78/2^34=138639/12800. Rechecked intercepts against retained merge25.log, 1184049 rows. SAM outward 2.33685<γ<2.34045. No new streamed frontier. tri/reader25.out  
**Artifacts:** REVIEW.tsv:177, THREE/RESULTS_INDEX.md:511 REPORT.md:1405–1411  
**Priority:** highest

**R-TWO-178 | THREE-101 · Coupled capacity iteration**  
**Status:** Unconditional  
**Summary & key equation(s):** corrected. Exterior monotone n≤f(n) with clamp and checked unit crossing. Interior nondecreasing R∘L contracts differences to ceil(u/4). At fixed pair any larger y forces smaller x and x+R(x) cannot improve. Parent coupled.cpp overwritten by library wrapper. Restore clamp in coupled_first.cpp:43 as tri/repaired.cpp. tri/coupled_test.out 708132 matches and tri/repaired.out 67300 probes depth 28. coupled.sh  
**Artifacts:** REVIEW.tsv:178, THREE/RESULTS_INDEX.md:523 REPORT.md:1421–1447  
**Priority:** highest

**R-TWO-179 | THREE-111 · Continuity and first differences**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-110 movement: lowering costs O(1/t), so split motion v≤C(u+v/t). Sorted common prefix controls exterior suffix. Opposite exteriors force both free lengths O(u) via lowered retained feasibility. Prove B before D. Central crossing costs ≤4+40<100 after small δ, opposite ≤8C^α. Single continuation absorbs C^α2^ν by exp(−λ). Root e_tN bounded by continuity at T/t, arbitrary small λ,α yield 2^o(t) absolute. REVIEW.tsv:179  
**Artifacts:** REVIEW.tsv:179, THREE/RESULTS_INDEX.md:571 REPORT.md:1644–1702  
**Priority:** highest

**R-TWO-180 | THREE-112 · Price test for irregular ordered lists**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Pascal subtraction leaves summable e_t, defining c_k. At single surviving original run with k witness, cuts all agree there, so errors monotone away. Count run incidences by leaves plus spanned original boundaries using THREE-109. ≤t extra splits per path. Sum lower-tier and sorted-side errors and duplicated pivot charges linear in runs times subexponential. REVIEW.tsv:180  
**Artifacts:** REVIEW.tsv:180, THREE/RESULTS_INDEX.md:577 REPORT.md:1703–1714  
**Priority:** highest

**R-TWO-181 | THREE-113 · Arbitrary middle insertion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Child caps decrease by ≤1 per adjacent lowered insert. Increasing composition reaches fixed pair maximizing sum. If f(g(0))<0 any feasible central total must have f(total)≥0 hence ≤g(0). Search left exterior crossing including q=0. b=0 left uses pure feasibility. 50520 comparisons. tri/insert.out t15 gives 1788,198,33,7. tri/insert_test.out  
**Artifacts:** REVIEW.tsv:181, THREE/RESULTS_INDEX.md:583 REPORT.md:1715–1735  
**Priority:** highest

**R-TWO-182 | THREE-113b · Omitted edge cutoff**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. At t6 b1 L=(1,3) R=six zeros zero fits with inner edge. Old q≥1 excluded it. THREE-113 repairs by including zero. Larger t9 original 19 undercounts 20. tri/insert_test.out  
**Artifacts:** REVIEW.tsv:182, THREE/RESULTS_INDEX.md:1747 REPORT.md:1737  
**Priority:** low

**R-TWO-183 | THREE-114 · Lossless packed cache**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For internal r≤30 leading bit 2r separated from normalized ends. Reversible unsigned index shuffle retains all 61 bits across address and equality field. 27 available answer bits at 24-bit slots exceed 2^30/31+1. Depth 46 counters reproduced. Larger heights use exact triples. tri/compact49.out  
**Artifacts:** REVIEW.tsv:183, THREE/RESULTS_INDEX.md:1123 REPORT.md:1739–1745  
**Priority:** high

**R-TWO-184 | THREE-114b · Packed cache stop**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. At height 50 internal 21 cap 5000000001, not a state rejection. No depth 51 result from this attempt. P/THREE/compact.log  
**Artifacts:** REVIEW.tsv:184, THREE/RESULTS_INDEX.md:1753 REPORT.md:1744  
**Priority:** low

**R-TWO-185 | THREE-115 · Endpoint effects in fixed groups**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Adjacent count adversary exact. One neighbor per height outside mixed cell yields m log_M m−O(m) spent replacements. Reserving N_h each side costs O(H/h²) fresh per bin. Only two partial spent slots propagate E_h, contraction 2/M<1 gives O(T/t). REVIEW.tsv:185  
**Artifacts:** REVIEW.tsv:185, THREE/RESULTS_INDEX.md:589 REPORT.md:1746–1779  
**Priority:** highest

**R-TWO-186 | THREE-116 · Freeze the arriving error counts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Cumulative true mass boundaries within O(T/t), so freeze arrivals with O(T/t²) perturbation. Increase reserves by that order for lower bound, overflow leaves O(T/t³) fresh by sensitivity. Fixed reserves move one end across ≤2 slots, ω(C)≤2ω(2MC)/M tends to zero by boundedness. Compare ends sequentially for M=3. REVIEW.tsv:186  
**Artifacts:** REVIEW.tsv:186, THREE/RESULTS_INDEX.md:595 REPORT.md:1780–1820  
**Priority:** highest

**R-TWO-187 | THREE-117 · Extreme prefix effect**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Large child slack q permits adding q and removing ≤q/4 at each neighbor. Logarithmic prefix keeps polynomial slack and all bins active. Extreme columns have m arrivals vs ≤2m generally. Absorb O(m/t) in L1 perturbation. Only ≤2m direct receivers need little-o continuity. Sum changes (a+c)(1−m/p_h)/p_h, converting prices adds dm/p_h yielding d−1. REVIEW.tsv:187  
**Artifacts:** REVIEW.tsv:187, THREE/RESULTS_INDEX.md:601 REPORT.md:1821–1863  
**Priority:** highest

**R-TWO-188 | THREE-118 · Grouping creates a squared logarithm**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Root weighted degree sum dN_t+O(T/t²). Apply endpoint estimate THREE-117 to child neighboring counts. Increment d+(d−1)log_M t/t+o(log t/t) sums to squared-log coefficient (d−1)/(2 ln M). M=2 excluded from modulus contraction. REVIEW.tsv:188  
**Artifacts:** REVIEW.tsv:188, THREE/RESULTS_INDEX.md:607 REPORT.md:1864–1870  
**Priority:** highest

**R-TWO-189 | THREE-119 · Limiting boundary curve**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Iterate one-end modulus 2W_prev+O(T/t²+u/t) half log_M t steps, giving positive exponent δ. Integrating d−d_i over removed ends yields −B contributions. Φ=−B/d+Φ(Mx)/M matches boundary. Full-spent slots cancel by oddness, ≤2 partial errors contract by 2/M. REVIEW.tsv:189  
**Artifacts:** REVIEW.tsv:189, THREE/RESULTS_INDEX.md:613 REPORT.md:1871–1893  
**Priority:** highest

**R-TWO-190 | THREE-120 · Nonconstant periodic remainder**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Extreme receivers only get last-digit errors. THREE-119 plus quantitative modulus gives (19M). Neighbor tilt shifts average d by −Var(d_i)/(dh). D(x/M)/(x/M)=e+D(x)/x removes prefix cutoff. Integrate divided bracket with summable O(log h/h²) quadrature error. Odd D gives θ log(1/θ) singularity so primitive of centered Ψ nonconstant. Rounded geometric subsequences sample all phases. REVIEW.tsv:190  
**Artifacts:** REVIEW.tsv:190, THREE/RESULTS_INDEX.md:91 REPORT.md:1894–1941  
**Priority:** highest

**R-TWO-191 | THREE-121 · Natural log coefficient from two SLC evaluations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Substitute x=M^−θ. Integrate B/y² by parts. At M=3 finite terms give ln116/3−ln(19053942974/3134773957). Odd expansion has no linear term. Triangular matching diagonal 2j, geometric ratio bounded by ((2K+4)/59)^2. Parent THREE_PHASE_MEAN and THREE_PHASE_DEN 256 bits give μ=−0.2303296776364029116461282016435299744165698… tri/phase_cert.out  
**Artifacts:** REVIEW.tsv:191, THREE/RESULTS_INDEX.md:619 REPORT.md:1942–1963  
**Priority:** highest

**R-TWO-192 | THREE-121b · Native display and mantissa diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Display commentary and 12000-character clipping disrupt JSON. Use actual phase_mean.return.json and phase_den.return.json. Mantissa −2.303… requires exponent −1. tri/phase_cert.out  
**Artifacts:** REVIEW.tsv:192, THREE/RESULTS_INDEX.md:1759 REPORT.md:1961–1963  
**Priority:** low

**R-TWO-193 | THREE-121c · Correcting the mean of the periodic term**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Integrate −eθ contribution to −e/2, not positive. Subtract 1/3 at M=3 from +0.10300365…, preserving native logs. tri/phase_cert.out  
**Artifacts:** REVIEW.tsv:193, THREE/RESULTS_INDEX.md:1129 REPORT.md:1944–1963  
**Priority:** high

**R-TWO-194 | THREE-122 · Two-error search via separated runs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Two separated runs reduce to gap cut k. Left and right costs monotone opposite. Failure at k=0 on left forces earlier cut, only other child recurses with two runs. THREE-113 exterior uses min(l,q),abs(l−q). Approximate initialization restarts if negative outside admissible range. 10540 cases. tri/predict_test.out  
**Artifacts:** REVIEW.tsv:194, THREE/RESULTS_INDEX.md:1135 REPORT.md:1965–1978  
**Priority:** high

**R-TWO-195 | THREE-122a · Work reduction by price initialization**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Same fixed point optimum independent of starting value. t22 S count ratio 558200281/3972641≈140.5. tri/double_test.out and tri/predict_test.out 10540 each. Retained tri/double.log matches n=13336, predict t24 45814. tri/predict.out  
**Artifacts:** REVIEW.tsv:195, THREE/RESULTS_INDEX.md:1141 REPORT.md:1977  
**Priority:** high

**R-TWO-196 | THREE-122b · Two-error price residual**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At t24 subtract 1+24+276 and 25 times single-error excess using compact N24. Exact residual 47324558964/7028760973 finite only. tri/pricecheck.out  
**Artifacts:** REVIEW.tsv:196, THREE/RESULTS_INDEX.md:1525 REPORT.md:1979–1984  
**Priority:** medium

**R-TWO-197 | THREE-122c · Inner counter limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Inner F cap five billion at 25 versus 23 tri/double.log. Only completed rows compare. tri/predict.log  
**Artifacts:** REVIEW.tsv:197, THREE/RESULTS_INDEX.md:1765 REPORT.md:1977  
**Priority:** low

**R-TWO-198 | THREE-123 · Scalar solver for two thresholds per round**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Inactive bins reserve adjacent incoming x. Two-bin fixed pair optimal by unit sensitivity. For three, loss u below fixed s permits gain ≤2ceil(u/2)−u. Improvement requires both gains at s−1. If middle fails there iterate G downward to cover remaining y. tri/stable3_test.out 474 cases, corrected height 22 gives 957523546. tri/stable3.out  
**Artifacts:** REVIEW.tsv:198, THREE/RESULTS_INDEX.md:625 REPORT.md:1985–2002  
**Priority:** highest

**R-TWO-199 | THREE-135b · Indexed and bisection replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Same oracle rank by monotone bisection or indexed lookup. Four group-edge faults plus seven final faults and clean on 14 ranks. tri/fastplay240.out and 12 counterparts 168 each. Counts simulated, no physical transmission timing. tri/hugeplay240.out  
**Artifacts:** REVIEW.tsv:199, THREE/RESULTS_INDEX.md:1219 REPORT.md:2226–2257  
**Priority:** high

**R-TWO-200 | THREE-136 · √999 finds the exact optimal layout**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-132 raise slack-three site by three reducing positive neighbors by one. Residual bounded 258. Root z solves 5z²+64z+5=0. Diagonal margin 54 yields 4.78 error, rounding and interval radius <.55 need ±5. Smallest interior symbol bridges in two steps, normalized DP deficit ≤40 after four. tri/wavecheck.out  
**Artifacts:** REVIEW.tsv:200, THREE/RESULTS_INDEX.md:673 REPORT.md:2258–2288  
**Priority:** highest

**R-TWO-201 | THREE-136a · Pure offline capacity checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Compare periodic prices to boundary optimization and validate adjacent triple constraints plus multiplicities in compressed words. 512 prices,252 paths plus both giant totals. tri/wave240.out records 271 steps. Wall timings host dependent. tri/wavecheck.out  
**Artifacts:** REVIEW.tsv:201, THREE/RESULTS_INDEX.md:1225 REPORT.md:2288  
**Priority:** high

**R-TWO-202 | THREE-137 · Report-only signed 4337-trit receiver**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Count distance pays one step and leaves seven binary questions for residual profile. Strict rank cut in final stage reverses first-group convention. Report-only replay agrees twelve times at 4337 trits and tri/instrument12.out at 113. tri/instrument240.out  
**Artifacts:** REVIEW.tsv:202, THREE/RESULTS_INDEX.md:679 REPORT.md:2290–2296  
**Priority:** highest

**R-TWO-203 | THREE-138 · Nearest residue fixes the globally optimal split**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At T≥131072 residue advantage 5T/37 beats 37²α+2E+1. M+74 raises all x by 640, edge excess ≤50 each in reverse. Subtract 74u using THREE-133 periodicity to get 640(L−M−74)−232+[0,100], strict sign favors smaller at tie. THREE-139 fills transition. tri/cutoff.out  
**Artifacts:** REVIEW.tsv:203, THREE/RESULTS_INDEX.md:685 REPORT.md:2298–2341  
**Priority:** highest

**R-TWO-204 | THREE-138a · Uniform finite correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Edge radius discrepancy ≤258/54+89/37+27/296+0.01<8. At i=B remaining amplitude ≤2^−14. Close central by low symbol u−10 or insert two such guards around rotated optimal cycle. Cost ≤22 plus geometric tail <1 gives 16B+24 under stated L,M. tri/wave240.out  
**Artifacts:** REVIEW.tsv:204, THREE/RESULTS_INDEX.md:691 REPORT.md:2306–2321  
**Priority:** highest

**R-TWO-205 | THREE-139 · Exact onset and last failure**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Scale parabola by 222 using worst β endpoint. Beyond nearest per side extra quadratic penalty exceeds 2E+1. 74 exact survivors. T55849 challenger 27946 gains 14, next T loses 116. tri/cutoff_check.out tri/cutoff.out  
**Artifacts:** REVIEW.tsv:205, THREE/RESULTS_INDEX.md:697 REPORT.md:2342–2350  
**Priority:** highest

**R-TWO-206 | THREE-139a · Whole finite split inventory**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At T≥128 outer fifth excluded by 8M constant construction. Then (αM+4)(L+1) versus (αM−1)L near midpoint excludes displacement >2√T. Retained curves and best tables give 55828 unique and 18 ties, last at 33820. Period counts sum 28398. tri/split_read.out  
**Artifacts:** REVIEW.tsv:206, THREE/RESULTS_INDEX.md:1231 REPORT.md:2351–2361  
**Priority:** high

**R-TWO-207 | THREE-139b · Short group replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Exhaustive optimal short layouts through T=14 include all ranks and individual faults. 39564 replays. Minimum routine tested at and just above capacities. tri/split_read.out  
**Artifacts:** REVIEW.tsv:207, THREE/RESULTS_INDEX.md:1573 REPORT.md:2360  
**Priority:** medium

**R-TWO-208 | THREE-140 · One integer square root sets the minimum budget**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. t=floor√(37n/80). At t−1 upper correction below α(2t−1)/4, t+1 lower correction positive. Monotonic by ignoring tests. Decide at t and add five. 12 trits require 244+250+7=501. At 4338 later width exceeds earlier by 43, fifty recoveries. tri/minimum4338.out  
**Artifacts:** REVIEW.tsv:208, THREE/RESULTS_INDEX.md:97 REPORT.md:2362–2369  
**Priority:** highest

**R-TWO-209 | THREE-94f · Full alarm replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. T15000 k2005 b1165 L1023 prefix alarm under sampled changes Replayed 13856 bits to unique 4096-trit inverse, matching 5c8656ad digest and 2010 intervals. alarm4096_front.json has 13104 reports and same singleton. tri/alarm4096.out  
**Artifacts:** REVIEW.tsv:209, THREE/RESULTS_INDEX.md:1105 REPORT.md:1401–04  
**Priority:** high

**R-TWO-210 | THREE-96d · Full protected-cap replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Same T,k but b1253 L1254 self policy Replay to singleton in 13140, digest 70f6b425 and 1976 intervals. self4096_front.json has 13301 and same rank. Distinct cap from 94f. tri/self4096.out  
**Artifacts:** REVIEW.tsv:210, THREE/RESULTS_INDEX.md:517 REPORT.md:1417–20  
**Priority:** highest

**R-TWO-211 | THREE-154 · A turning point orders arbitrarily many pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. One error, paired m≥2 and wide rounds with fixed tail price p≥3 Expand each clipping as choice of +4 or f. Decreasing A moves shifts inward and monotonicity gives largest sizes to constants. Then arguments ≥7 allow 151 increasing-map exchange. No constants leaves exceptional final 3,4 below four. Binary +3 also goes inside. REVIEW.tsv:211  
**Artifacts:** REVIEW.tsv:211, THREE/RESULTS_INDEX.md:751 REPORT.md:2566–85  
**Priority:** highest

**R-TWO-212 | THREE-154a · Comparison against every permutation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Compare 154 with all permutations of sizes 2..7 through five pairs C(10,5)=252 at length five for each price, 91 beating both monotones at three. tri/multigroup.out  
**Artifacts:** REVIEW.tsv:212, THREE/RESULTS_INDEX.md:1279 REPORT.md:2584–88  
**Priority:** high

**R-TWO-213 | THREE-155 · Unimodal cost in the prefix size**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For prefix composition F the sign compares A_next(F(x)) with F(x+4)−F(x) Decrementing x raises first, lowers second by convexity. Appending larger m increases charge and contracts differences. Sign persists. Treat last unclipped case separately below four. REVIEW.tsv:213  
**Artifacts:** REVIEW.tsv:213, THREE/RESULTS_INDEX.md:757 REPORT.md:2589–96  
**Priority:** highest

**R-TWO-214 | THREE-156 · Million-group schedule by integer intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Integer endpoints scaled by R=3^d d≥10 for 155 Root error 2/R and power perturbation bounded by derivative m(.4)^(m−1)≤.48. Log sensitivities 5,3 and outer factor under five leave <100/R with flooring. Nonexpansion adds these. First million optimum 800020. tri/million.out  
**Artifacts:** REVIEW.tsv:214, THREE/RESULTS_INDEX.md:763 REPORT.md:2597–2617  
**Priority:** highest

**R-TWO-215 | THREE-156a · Integer accuracy and overlap**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Ten trits insufficient to choose adjacent minima Overlap 49,50 forces escalation. At p3 all f5(3)=7 gives genuine tie with +4. tri/ordercheck.out  
**Artifacts:** REVIEW.tsv:215, THREE/RESULTS_INDEX.md:1285 REPORT.md:2597–2617  
**Priority:** high

**R-TWO-216 | THREE-157 · One square root chooses the schedule**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. m_i=i²+2 p3, k≥18, apply 159 transitions to 155 Invert (i+2)²≤4k+15. For k=3^4096 next square adds 4·3^2048+1>15 so split 2·3^2048−2. tri/square4096.out  
**Artifacts:** REVIEW.tsv:216, THREE/RESULTS_INDEX.md:109 REPORT.md:2618–27  
**Priority:** highest

**R-TWO-217 | THREE-158 · A reciprocal cancels the large marginal**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Parallel trajectories T with gap h, η=4−h In Δη+2/Tnext−2/T coefficient 4(2−6/m+4/m²)−2(4−2/m)=−20/m+16/m². Retaining this term leaves derivative tails bounded by 8/(xT²)+220/T³. Telescoping cancels interior reciprocals. REVIEW.tsv:217  
**Artifacts:** REVIEW.tsv:217, THREE/RESULTS_INDEX.md:1291 REPORT.md:2628–52  
**Priority:** high

**R-TWO-218 | THREE-159 · Exact cutoff at eighteen**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Compare k_i=ceil(((i+2)²−15)/4) and predecessor d=m_i−x≤10 vs ≥11 separates d−d²/m from C∈(10.3,10.5) with error 400i/x+10/(i−1)<.102 past 4096 at switch. Recomputed both signs i4..4096. tri/square100.out checks start k18. tri/square_table.out  
**Artifacts:** REVIEW.tsv:218, THREE/RESULTS_INDEX.md:769 REPORT.md:2653–77  
**Priority:** highest

**R-TWO-219 | THREE-159a · Three incorrect transition predictions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Premature extrapolation of 157 Only misses (4,6),(5,9),(7,17). Last transition still chooses six at 17. tri/square_table.out  
**Artifacts:** REVIEW.tsv:219, THREE/RESULTS_INDEX.md:1297 REPORT.md:2653–77  
**Priority:** high

**R-TWO-220 | THREE-160 · Weighted history locates the switch**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform m_i=x+O(L), L=1+Σ(x/r_j)²/m_j=o(x), r_j=x+4(j−1) Block bound T/r=1+O(L/x). Substitute η=2/x−2/T+O(L/x²), cancel cubic −32+28+4. Scaled −4/(xT²) integrates to −(1−x/X)/2, endpoint −3x/X gives −1/2−5x/(2X), replacement O(L²/x). Summable reciprocals on ordered sizes force i/m_i→0 and dominated convergence away from integral threshold. REVIEW.tsv:220  
**Artifacts:** REVIEW.tsv:220, THREE/RESULTS_INDEX.md:775 REPORT.md:2678–2708  
**Priority:** highest

**R-TWO-221 | THREE-169 · Three short windows replace raw enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Independent drift one reversal seven sharp suffix. C counts tests wholly inside open-left span Common report fresh b..c spent extremes a,e iff C(b,c)=0, C(a,c),C(b,e)≤1,C(a,e)≤2. Pay mandatory sides first then allocate free disagreements. Minimal losers 13F,9S12F or reverse,9S11F9S give 13,21,29. tri/hardwarecheck.out  
**Artifacts:** REVIEW.tsv:221, THREE/RESULTS_INDEX.md:67 REPORT.md:2810–33  
**Priority:** highest

**R-TWO-222 | THREE-170 · Price of a mixture of useful tests**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Minimize intervals by containment, z_i=U_next−L_i Extra above ten needs spent flank ≤8. Paying from short sharp neighbor loses at least its gain, radius one can alternate 12,10 losing one on odd runs, d2..5 always supplies both sides for net 12−2d. Duplicates pay ≤2. tri/hardware.out  
**Artifacts:** REVIEW.tsv:222, THREE/RESULTS_INDEX.md:805 REPORT.md:2834–50  
**Priority:** highest

**R-TWO-223 | THREE-171 · A test useless alone can protect another**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. n sharp with guards r6..8,s9,t10..13 A guard can serve opposite demands only through eight, nine serves one side, larger only singles. Cap by 2n,2r+s+t, incident slots n−1+r+s, and double recipients n+r+floor(s/2). Upgrade r edges and fill end vacancies first to attain (44). tri/hardwarecheck.out  
**Artifacts:** REVIEW.tsv:223, THREE/RESULTS_INDEX.md:73 REPORT.md:2851–71  
**Priority:** highest

**R-TWO-224 | THREE-171a · Zero-gain extrapolation fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Standalone zero extrapolation Center both at 12. Matching reports give twelve fresh and ≤8 spent, mixed ≤8 fresh. Capacity 24 versus 22. tri/hardwarecheck.out  
**Artifacts:** REVIEW.tsv:224, THREE/RESULTS_INDEX.md:1333 REPORT.md:2851–54  
**Priority:** high

**R-TWO-225 | THREE-171b · Missing bound for double payments**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. n2 r0 s3 t1 Four payments would demand two extra double recipients but floor(3/2)=1. Gain three. REVIEW.tsv:225  
**Artifacts:** REVIEW.tsv:225, THREE/RESULTS_INDEX.md:1339 REPORT.md:2855–71  
**Priority:** high

**R-TWO-226 | THREE-172 · Price of losing test identities**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Count-only drift Ambiguity of a ≥7 guard across 13 ranks can offset a sharp step in total. Thus only sixes can earn both contributions. Pure runs through nine confirm loss. tri/labels.out  
**Artifacts:** REVIEW.tsv:226, THREE/RESULTS_INDEX.md:811 REPORT.md:2872–83  
**Priority:** highest

**R-TWO-227 | THREE-173 · One parity bit restores the full labeled optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Total and parity of reported sharp count for 171 Honest bins of same parity need two spanning checks, at most one possible. Extra spent two bins away forces f≤8, each outside flank ≤11+8. All Σ(13−f)=68 allocations fit. tri/labels.out 2387 mixed cases. tri/paritycert.out  
**Artifacts:** REVIEW.tsv:227, THREE/RESULTS_INDEX.md:817 REPORT.md:2884–95  
**Priority:** highest

**R-TWO-228 | THREE-173a · A symmetric padding estimate is too coarse**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Loose symmetric 36 spent Permits only six fresh. Retain shared internal budget 12−f to reach eight. tri/paritycert.out  
**Artifacts:** REVIEW.tsv:228, THREE/RESULTS_INDEX.md:1609 REPORT.md:2892–95  
**Priority:** medium

**R-TWO-229 | THREE-174 · Minimal first-message alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. n sharp with n radius6..8, h sixes at full capacity n+1 central full bins plus two arms per edge. Facing arms on one edge cover 2g, merge iff six. Inward across distinct edges forces 6S6F12S6F6S. Hence 3n+1−h. Replayed through seven edges. tri/arm.out  
**Artifacts:** REVIEW.tsv:229, THREE/RESULTS_INDEX.md:55 REPORT.md:2896–2918  
**Priority:** highest

**R-TWO-230 | THREE-175 · Two weights and three local bins**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Twice sharp plus guard count at uniform seven or eight Honest offset ≤1 around 3i, one fault adds ≤2, hence at most three bins. tri/tag.out recovers rank18 after wrong sharp answer. 37152 dialogues pass plus 6493 large checks. tri/tagcheck.out  
**Artifacts:** REVIEW.tsv:230, THREE/RESULTS_INDEX.md:61 REPORT.md:2919–26  
**Priority:** highest

**R-TWO-231 | THREE-176 · Depth 26 bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Depth26 one-error price via 98,99 Recomputed bounds on 2287379 retained intercept rows of merge26.log including tail rounding outward. Gives 2.337633<γ<2.339818. Uses parent stream reduction. tri/reader26.out  
**Artifacts:** REVIEW.tsv:231, THREE/RESULTS_INDEX.md:127 REPORT.md:2927–45  
**Priority:** highest

**R-TWO-232 | THREE-177 · Exact price list for arbitrary radius inventories**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Arbitrary independent integer radii under 169, combine 178–179 Full edges net 12−2d over initial twelve. Residual 10a+9b plus (47), subtract b parity for a=0. One per d0..13 yields 54, six-category family gives 56u+12 at u=3^4096. tri/tariff.out  
**Artifacts:** REVIEW.tsv:232, THREE/RESULTS_INDEX.md:13 REPORT.md:2946–60  
**Priority:** highest

**R-TWO-233 | THREE-178 · Four requested subsets suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Base minimal intervals have width below twelve Raise short vertices to ten losing at most two donations covered by deficit. Remaining vertices request subset of two sides. Opposed requests share guard iff radius≤8+d for d=0,1 by intersecting admissible centers. Single 11 may use radius13. Four states suffice. REVIEW.tsv:233  
**Artifacts:** REVIEW.tsv:233, THREE/RESULTS_INDEX.md:823 REPORT.md:2961–75  
**Priority:** highest

**R-TWO-234 | THREE-179 · Eliminate the table**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Eliminate 178 path DP Contract full edge to max(0,x+y−2) and append at end. j free donations cost ≥ceil(j/2) zeros. More than Z free doubles forces complete alternation j=q. Restore 2u in (48), increasing nine upgrades at fixed j+u weakly raises each bound. Remaining radius ones alternate before sharp block. REVIEW.tsv:234  
**Artifacts:** REVIEW.tsv:234, THREE/RESULTS_INDEX.md:829 REPORT.md:2976–95  
**Priority:** highest

**R-TWO-235 | THREE-180 · Exhaustive finite inventory checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Inventory optimum compared with 169 Σ C(13+j,j)=116279 for j1..7. For q≤3 clamping centers to 0..N suffices by constant answers. bank.sh rebuilds tiny.cpp on first excluded N and assemble.py checks attainment. tri/inventory_test_7.out  
**Artifacts:** REVIEW.tsv:235, THREE/RESULTS_INDEX.md:1345 REPORT.md:2996–3007  
**Priority:** high

**R-TWO-236 | THREE-181 · Sharp universal first-message bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At base count i read only adjacent guards Ordered endpoints permit sorting, ≤m+1+min(2g,2m)≤floor(3q/2)+1. Even q tight by 174, odd adds d2 edge whose four overlap misses nearest six on either sharp arm. REVIEW.tsv:236  
**Artifacts:** REVIEW.tsv:236, THREE/RESULTS_INDEX.md:7 REPORT.md:3008–21  
**Priority:** highest

**R-TWO-237 | THREE-181a · Worst inventories through fifteen tests**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Odd tight layouts of 181 Vary insertion among n+1 gaps and each radius-seven offset −1..1, central plus arm incompatibility lower bound 3n+2. See bank.sh. tri/incompatible_7.out  
**Artifacts:** REVIEW.tsv:237, THREE/RESULTS_INDEX.md:1357 REPORT.md:3067–70  
**Priority:** high

**R-TWO-238 | THREE-182 · Implicit drifting bank reads 4099 trits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Invert label I(i)+j via prefix watch sum L_i=sum preceding lengths minus twice crossed radii. Only second extrema needed for one error. Replayed 40 answers per scale, small word ++++0-+-+-0 and large length 4099. tri/instant_bank4096.json.out  
**Artifacts:** REVIEW.tsv:238, THREE/RESULTS_INDEX.md:43 REPORT.md:3022–46  
**Priority:** highest

**R-TWO-239 | THREE-183 · Constant number of integer operations for implicit addressing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Invert increasing piecewise parity-affine address On each parity take smaller of endpoint and quotient bounds, last if slope zero. Max admissible candidate solves query. Fixed categories imply bounded operations, operand widths grow. tri/instantcheck_compare_4096.out  
**Artifacts:** REVIEW.tsv:239, THREE/RESULTS_INDEX.md:49 REPORT.md:3047–54  
**Priority:** highest

**R-TWO-240 | THREE-183a · Implicit and explicit receiver checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Explicit versus implicit decoding 167477 labels and 167107 plays, tri/instantcheck_small_6.out checks 789983 queries. Large inverse 19836 probes and identical comparison traces in tri/instantcheck_large_4096.out and tri/instantcheck_compare_4096.out. tri/fieldcheck_test_6.out  
**Artifacts:** REVIEW.tsv:240, THREE/RESULTS_INDEX.md:1351 REPORT.md:3055–66  
**Priority:** high

**R-TWO-241 | THREE-184 · Minimum encoding for fully covered mixed banks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fully covered m base radii 0..5 with r guards for d≤1, nines only on ones Each mandatory base contributes 12−2d. A merged six gives union [t−6,t+6) even for d1. Retain arms ≥6. At most one lost per six, other retained facing unions 2g exceed twelve unless six. Hence m+1+2r−h. REVIEW.tsv:241  
**Artifacts:** REVIEW.tsv:241, THREE/RESULTS_INDEX.md:19 REPORT.md:3071–97  
**Priority:** highest

**R-TWO-242 | THREE-184a · Mixed message and separation checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Centered upper and seeded offset lower tests Σ11^i for i1..5=177155 words. Offsets sample separation, general offsets rely on 184. tri/fullalphabet.out  
**Artifacts:** REVIEW.tsv:242, THREE/RESULTS_INDEX.md:1363 REPORT.md:3096  
**Priority:** high

**R-TWO-243 | THREE-185 · Locality for every fixed ordered continuation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Independent drift b≥1 finite sharp suffix fresh capacity M On extreme survivor window only wholly contained cuts matter, others can be fixed honest constants. At most 2b force disagreement. Longer than (2b+1)M gives M+1 consecutive common honest ranks by pigeonhole, already losing. REVIEW.tsv:243  
**Artifacts:** REVIEW.tsv:243, THREE/RESULTS_INDEX.md:25 REPORT.md:3098–3109  
**Priority:** highest

**R-TWO-244 | THREE-186 · Eventual linear growth on any inventory ray**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Inventory e+nc with unused tests permitted under 185 Radius≥floor(B/2) irrelevant, identical copies truncate at 2b+1. Finite forbidden language gives semilinear inventory-length set. Slack equations via componentwise minima, no vertical growth by M(q+1). Reduce generators modulo best slope step. Monotonicity sandwiches adjacent residue classes to equal slope. REVIEW.tsv:244  
**Artifacts:** REVIEW.tsv:244, THREE/RESULTS_INDEX.md:79 REPORT.md:3110–23  
**Priority:** highest

**R-TWO-245 | THREE-187 · Exhaustive minimal forbidden windows**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Enumerate contained multisets ≤2b from M+1 to B, discard failed end truncations Any proper contiguous loss lies in a truncation. Replayed windows.py with odd widths and endpoint checks. At h7,b1 nine factors span≤29, maximum useful radius13. tri/windows.out  
**Artifacts:** REVIEW.tsv:245, THREE/RESULTS_INDEX.md:1369 REPORT.md:3124–49  
**Priority:** high

**R-TWO-246 | THREE-187a · Single added cut sometimes insufficient**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Added cut sometimes fails to rescue At h1 b1 two ranks with one cut and one later question can share the first answer while one still has a lie. Larger initial bank needed. tri/windows.out  
**Artifacts:** REVIEW.tsv:246, THREE/RESULTS_INDEX.md:1807 REPORT.md:3148  
**Priority:** low

**R-TWO-247 | THREE-188 · Inventory price from short chains**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For h5 b1 or h8 b2 charge chains across sharp edges, split at radius one Two fours separated by threes over k≤2b edges force extra interval 2d+1≤3k+4 iff k≥floor((2d−1)/3). Windows overlap ≤4, so large guards never reused. Unlimited cost 2b+1, disjoint sharp budgets justify greedy bonuses K in 4+2c+3a+K. REVIEW.tsv:247  
**Artifacts:** REVIEW.tsv:247, THREE/RESULTS_INDEX.md:31 REPORT.md:3150–74  
**Priority:** highest

**R-TWO-248 | THREE-188a · Price controls and radius-seven rescue**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Four sharp, b2 Budget four buys radius7 cost4 but not radius8 cost5. Thus 17 vs16. Replay change.py 8 compares raw and legal windows. tri/change.out  
**Artifacts:** REVIEW.tsv:248, THREE/RESULTS_INDEX.md:1375 REPORT.md:3160–74  
**Priority:** high

**R-TWO-249 | THREE-189 · Exact number of maximal reports before choosing a suffix**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Pointwise remaining error profiles with independent labeled thresholds At greatest survivor y set U>y to no. Force prefix through (a−b)th yes by L since earlier ranks impossible. Remaining j≤b yes among first b+j by U. Nested inner bits give incomparable costs immediately before L and at U. At 2b−1 unstopped strings number C(2b,b), each further outer prefix adds that many. tri/dominate.out  
**Artifacts:** REVIEW.tsv:249, THREE/RESULTS_INDEX.md:1 REPORT.md:3175–3202  
**Priority:** highest

**R-TWO-250 | THREE-189a · Branch list coverage**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Raw report dominance 873 permutations plus 600 seeded banks. 62962 profiles per budget b1..3 covered including ties and disjoint intervals. tri/covercheck.out  
**Artifacts:** REVIEW.tsv:250, THREE/RESULTS_INDEX.md:1615 REPORT.md:3203  
**Priority:** medium

**R-TWO-251 | FOUR-61 · Sharp symmetry-only rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. FOUR-60 symmetry separation k≥3 Reflection clashes require k|Z|≥q. Markers represent residues mod k, largest gap unique and adjacent gaps unequal so each remaining sum/difference has unpinned partner. O(k) patches give 1−1/k and optimize k≈√q. Reproduced 9699. four/ruler.out  
**Artifacts:** REVIEW.tsv:251, FOUR/RESULTS_INDEX.md:1291 REPORT.md:623–28  
**Priority:** high

**R-TWO-252 | FOUR-62 · Dense symmetry-free collisions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. q=3ab, a≥6,b≥2,ab>12 Multiples of three plus exceptional pins cover FOUR-60. Track swap at indices 3,3+a avoids fixed classes 0,−2, difference perturbation sums to zero per residue mod a, annihilating periodic part under convolution. Four same-profile pairs verified. four/dense.out  
**Artifacts:** REVIEW.tsv:252, FOUR/RESULTS_INDEX.md:247 REPORT.md:629–34  
**Priority:** highest

**R-TWO-253 | FOUR-63 · Three-marker finite half ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Raw three-marker q7..42 Reduce by units/translations, branch on first missing sum with at most three new residues per zero. Freezing excess bits preserves injectivity. Recompiled three.cpp matches verified3.txt, 7239 survivors at 42 all collide. four/three.out  
**Artifacts:** REVIEW.tsv:253, FOUR/RESULTS_INDEX.md:1297 REPORT.md:635–42  
**Priority:** high

**R-TWO-254 | FOUR-64 · First surviving layout and its prime-length collision**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. First symmetry survivor at q31 three.out first nonzero fourth column 31. Rechecked both seven-sets use no forbidden zero and identical half-mismatch (6,6,5,…,4,6), lower weights tested by increasing subsets. four/small31.out  
**Artifacts:** REVIEW.tsv:254, FOUR/RESULTS_INDEX.md:1303 REPORT.md:643–46  
**Priority:** high

**R-TWO-255 | FOUR-65 · Superseded signature buffer**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Supersede three_more.txt q42 floor(42/2)=21 exceeds initial 20 bytes. Revised 24-byte array with q≤48 suffices. four/three.out  
**Artifacts:** REVIEW.tsv:255, FOUR/RESULTS_INDEX.md:2647 REPORT.md:647–50  
**Priority:** low

**R-TWO-256 | FOUR-66 · Opposite cells split the profile**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. q4m opposite sum Z difference D Paired spin products cancel mixed terms. Half-turn fixes Z and negates D, adding/subtracting correlations gives factor four. For support in first m no wrapped D pair up to m−1. REVIEW.tsv:256  
**Artifacts:** REVIEW.tsv:256, FOUR/RESULTS_INDEX.md:253 REPORT.md:651–61  
**Priority:** highest

**R-TWO-257 | FOUR-67 · Two linear sign readouts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Signs on fixed mask A discordant edge costs ±2, divided by two modulo two ignores wrap. Each column XORs paired neighbor indicators unchanged by complement. Independent pivots give 2^(rD+rZ). four/channel.out  
**Artifacts:** REVIEW.tsv:257, FOUR/RESULTS_INDEX.md:259 REPORT.md:662–69  
**Priority:** highest

**R-TWO-258 | FOUR-68 · Complementary rank bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Endpoint mask weight w, gcd degrees g,h Zero D syndrome implies av*=va*, hence a/gcd divides v leaving ≤g+1 free. Full row loss ≤h. Kernel contains paired translates projecting with rank rD onto T, so deleting T costs ≤w−rD, giving rZ≥m−2−g−h. REVIEW.tsv:258  
**Artifacts:** REVIEW.tsv:258, FOUR/RESULTS_INDEX.md:265 REPORT.md:670–79  
**Priority:** highest

**R-TWO-259 | FOUR-69 · Exact asymptotic rate of paired sign encoder**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Weighted endpoint masks interior bias 2/3 under 68 Self-reciprocal divisor degree j has ≤2^ceil(j/2) choices and j−2 independent pivots, tail ratio 2√2/3<1. Split factors at half log₂m gives 2^o(m) divisors per polynomial controlling h and tag multiplicity. Sum 4·3^(m−2) times 2^(m−o(m)) gives log₂6/4. REVIEW.tsv:259  
**Artifacts:** REVIEW.tsv:259, FOUR/RESULTS_INDEX.md:271 REPORT.md:680–93  
**Priority:** highest

**R-TWO-260 | FOUR-70 · 64-cell codebook**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Max rank sum per parity tag Rebuilt offset table and SAM round trips, 5486 tags sum 103510892544 between powers 36 and 37. Larger m sampled, signs counted by rank. four/channel.out  
**Artifacts:** REVIEW.tsv:260, FOUR/RESULTS_INDEX.md:277 REPORT.md:694–99  
**Priority:** highest

**R-TWO-261 | FOUR-121 · Self-regenerating mask reader**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Seed per balanced rank label with cap4096 Determinism regenerates identical pivots. Max trials 44,95,103,190 m16..128 in sample. four/every.out through label8191, four/wideword.out twenty recovered. four/fastlabel.out  
**Artifacts:** REVIEW.tsv:261, FOUR/RESULTS_INDEX.md:1459 REPORT.md:1145–52  
**Priority:** high

**R-TWO-262 | FOUR-122 · Three-quarter rate question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Unknown large dyadic full-rank mask coverage Even 2^(m−o(m)) labels times 2^(2m−2) signs suffice for 3/4. 121 finite only. REVIEW.tsv:262  
**Artifacts:** REVIEW.tsv:262, FOUR/RESULTS_INDEX.md:1465 REPORT.md:1153–56  
**Priority:** high

**R-TWO-263 | FOUR-123 · Rate one for every length sequence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform binary all q exact MSE Conditional on profile uniform over fiber, log cardinality expectation bounded by 126–128. Markov gives subexponential typical list, H(Y) lower bounds log address count. Uniqueness unnecessary. REVIEW.tsv:263  
**Artifacts:** REVIEW.tsv:263, FOUR/RESULTS_INDEX.md:1 REPORT.md:1157–67  
**Priority:** highest

**R-TWO-264 | FOUR-124 · Bounded signed subgroup sums**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Generating H of size t in field Q≤t^B Outside ratio set, x+ry injective, clearing denominator multiplies signed lengths to ≤16L³. Full ratio case expected collisions ≤s²+s⁴/Q, hence output ≥s²/(1+s²/Q). Above √Q get >Q/2, differences cover. Fixed B needs bounded iterations. REVIEW.tsv:264  
**Artifacts:** REVIEW.tsv:264, FOUR/RESULTS_INDEX.md:1471 REPORT.md:1168–75  
**Priority:** high

**R-TWO-265 | FOUR-125 · Binary residue estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Nontrivial additive character, signed length C from 124 Average over z and h obtains one coset mean square ≥1/16. Triangle and Cauchy transfer to H at cost C². Independent fair factors bounded by exp(−2 distance²) yield inversion error exp(−t/(8C²)), even in characteristic two. REVIEW.tsv:265  
**Artifacts:** REVIEW.tsv:265, FOUR/RESULTS_INDEX.md:1477 REPORT.md:1176–85  
**Priority:** high

**R-TWO-266 | FOUR-126 · Frequency ambiguity by ideal exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Rational binary word at primitive d-root, n=φ(d) Product with conjugate fixes paired ideal sums, e+f+1≤(e+1)(f+1). Fixed ideal leaves unit with bounded powers by conjugate modulus, order ≤2n². Zero unique. Include q+1 weights, one value per order suffices by conjugacy. REVIEW.tsv:266  
**Artifacts:** REVIEW.tsv:266, FOUR/RESULTS_INDEX.md:421 REPORT.md:1186–99  
**Priority:** highest

**R-TWO-267 | FOUR-127 · Sublinear total ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. d>√q threshold Q=d^A Large ideal log loss ≤2φ(d)/A by norm. Unramified small Q≡1 mod d harmonic sum O_A(log q) by 125. Ramified order t<√d gives ≤t factors else expectation ≤2√d per p. Summing over q^o(1) divisors and small d costs o(q). Then A→∞. REVIEW.tsv:267  
**Artifacts:** REVIEW.tsv:267, FOUR/RESULTS_INDEX.md:427 REPORT.md:1200–14  
**Priority:** highest

**R-TWO-268 | FOUR-128 · Logarithmic redundancy bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. H-stable ratio set and natural A=ln(q)/256 Closure under +1 implies closure under H translations hence entire field. Outsider r+1 costs 6L². After ceil(log₂B)+1 steps and subtraction C≤2·6^(4B). At B=2A, ln6/16<1/4 so exponential beats 1/Q uniformly. Deterministic 512q/ln q plus residual q^(1/2+o(1)) in expectation gives stated tail. REVIEW.tsv:268  
**Artifacts:** REVIEW.tsv:268, FOUR/RESULTS_INDEX.md:433 REPORT.md:1215–28  
**Priority:** highest

**R-TWO-269 | FOUR-129 · Exact binary profile census**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Exhaust binary q3..20 Complement has identical mismatch and no binary fixed word, weight each representative twice. Recomputed q20 11959 profiles, largest fiber320, H(X|Y)=6.546468. four/census.out  
**Artifacts:** REVIEW.tsv:269, FOUR/RESULTS_INDEX.md:1483 REPORT.md:1229–32  
**Priority:** high

**R-TWO-270 | FOUR-130 · Entropy rate of primitive finite-state outputs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Primitive finite-state binary emissions Equal-length paths with common endpoints give fixed Δ after padding, else bounded support. Select disjoint starts retaining ≥1/L orbit energy per character. Conditional bridges independent with alternatives ≥η, squared modulus loss ≥16η²u. Exceptional Δ ideals Q≥q^1/4 number O(n/log q), total exponents O(n), Jensen charges O(n log log q/log q). Entropy bounded by expected log list even for biased source. REVIEW.tsv:270  
**Artifacts:** REVIEW.tsv:270, FOUR/RESULTS_INDEX.md:439 REPORT.md:1233–48  
**Priority:** highest

**R-TWO-271 | FOUR-91 · Forty-two whole bits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. FOUR-81 parity dictionary with 88 integer sum routing Within label multiply D addresses by sum-track count, prefix disjoint intervals. 5637206482148 exceeds 2^42 versus four/routed.out 2864861694976 odd-only. 24 trials each. four/fullroute.out  
**Artifacts:** REVIEW.tsv:271, FOUR/RESULTS_INDEX.md:337 REPORT.md:866–69  
**Priority:** highest

**R-TWO-272 | FOUR-92 · Exact difference routing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Endpoint masks m4,8,16 Exact correlation key distinguishes same-parity vectors. Keep maximal 90 capacity once per key, so no double counting. 4772412 vectors at 16 yield 8587823837270 below 2^43. four/exacttrack.out  
**Artifacts:** REVIEW.tsv:272, FOUR/RESULTS_INDEX.md:1375 REPORT.md:870–77  
**Priority:** high

**R-TWO-273 | FOUR-93 · Forty-three bits from two extents**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Add extent m−2 to 92 Last nonzero lag gives lone endpoint product ±1, visible even modulo two. Hence disjoint dictionaries, extra 4251703205953 addresses at 16 clears 43 bits. four/lengths.out  
**Artifacts:** REVIEW.tsv:273, FOUR/RESULTS_INDEX.md:343 REPORT.md:878–83  
**Priority:** highest

**R-TWO-274 | FOUR-94 · Forty-five bits by unrestricted masks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Unrestricted q64 mask Negacyclic reference a−(c−a)=2a−c. Checked every retained ring.txt weight, unique parity and rank, sum 41922014045704 over 259388 rows plus 104 end-to-end trials. four/unrestricted.out  
**Artifacts:** REVIEW.tsv:274, FOUR/RESULTS_INDEX.md:349 REPORT.md:884–99  
**Priority:** highest

**R-TWO-275 | FOUR-95 · Label coefficient constraint and saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Dyadic m, y=(x+1)²/x Residual odd mask has even product of even/odd populations. Sum odd lag coefficients picks linear term since higher odd j give 2^(j−1) terms. Thus after leading y^k next absent. Independently divided norms by x+1, balanced saturation all k1..16. four/bounds.out  
**Artifacts:** REVIEW.tsv:275, FOUR/RESULTS_INDEX.md:1381 REPORT.md:900–07  
**Priority:** high

**R-TWO-276 | FOUR-96 · Optimal whole bits for parity and mod-four design**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. One mask per weight and parity with mod4 signs ay^j distinct valuations K+2j below 2m give rank m−1−floor(K/2) clipped at zero. Each nonempty support loses global sign. Summing capped capacities gives 42372920336128<2^46. 94 attains whole bits. four/bounds.out  
**Artifacts:** REVIEW.tsv:276, FOUR/RESULTS_INDEX.md:355 REPORT.md:908–17  
**Priority:** highest

**R-TWO-277 | FOUR-97 · Middle-lag parity identity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Nonempty cyclic support z Ordinary rows sum at each occupied column counts every other support site except antipode. Thus middle bit B=sum rows+(|z|+1)z. Even weight adds rank exactly when some kernel vector odd. Divide middle difference by four due double edge. REVIEW.tsv:277  
**Artifacts:** REVIEW.tsv:277, FOUR/RESULTS_INDEX.md:1387 REPORT.md:918–25  
**Priority:** high

**R-TWO-278 | FOUR-98 · Partial gain from the middle**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Reselect augmented rank on 94 stream Checked 97 on retained middle.txt and differenced rank histograms. 23984 gains all even weights, 43821975963152 total still below 46 bits. four/compare.out  
**Artifacts:** REVIEW.tsv:278, FOUR/RESULTS_INDEX.md:2395 REPORT.md:926–29  
**Priority:** medium

**R-TWO-279 | FOUR-99 · Multiple masks per label reach 46 bits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Multiple small masks per label plus rank15 complement First representative of each affine syndrome removes overlap. Each union point carries 32768 independent large signs. 145310 oriented rows sum 89153530888192, 64 recovered. Additional column verification four/verify.cpp. four/multiplex.out  
**Artifacts:** REVIEW.tsv:279, FOUR/RESULTS_INDEX.md:361 REPORT.md:930–44  
**Priority:** highest

**R-TWO-280 | FOUR-100 · Forty-seven whole bits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 99 on weights 9..15 and balanced rank30 Balanced rows disjoint by weight and both ranks forced 15. Count 154876161490944 over 187334 rows beats 2^47. 64 trials. See four/verify.cpp for affine union reconstruction. four/combined.out  
**Artifacts:** REVIEW.tsv:280, FOUR/RESULTS_INDEX.md:367 REPORT.md:945–52  
**Priority:** highest

**R-TWO-281 | FOUR-151 · Adaptive information-set quotas**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Self-orthogonal dimension d Any word supported on information set pairs to zero against all coordinate patterns hence zero. Complement separates both shortened subcodes. Second quota on four membership cells multiplies 2/3 and 1/3 again, yielding 4d/9,d/9 plus rounding. At 256 max 56,15. four/quota.out  
**Artifacts:** REVIEW.tsv:281, FOUR/RESULTS_INDEX.md:1549 REPORT.md:1476–83  
**Priority:** high

**R-TWO-282 | FOUR-152 · Advice-free 11/96 exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Dyadic q=4n under 140,143,147 First strip fixes folds through n, second factor 1−x^n handles rest. At z2 quotas preserve H₂(2/3)+5/3=log₂6. K1 charge n(1/4+1/12+1/8)=11q/96, K2 n(3/8+1/16+1/48) same, K4 231/2048 smaller. Abort before branching as 144. REVIEW.tsv:282  
**Artifacts:** REVIEW.tsv:282, FOUR/RESULTS_INDEX.md:499 REPORT.md:1484–1501  
**Priority:** highest

**R-TWO-283 | FOUR-153 · Two-threshold rank potential**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Two independent thresholds, common within each information side Supported dimension gains one exactly if a word exists using added coordinate, monotone in others. Integrating thresholds makes derivative decreasing, between zero and one. Cases both full, one high, both high yield a²d+ab|H|+b²dim C_H. four/potential.out  
**Artifacts:** REVIEW.tsv:283, FOUR/RESULTS_INDEX.md:1555 REPORT.md:1502–19  
**Priority:** high

**R-TWO-284 | FOUR-154 · Enumerative chunk control**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fixed many bounded-step supermartingales on fair chunk of length L Azuma at L^(.75) gives exp(−Ω(√L)), union below half. Enumerate first half-space count of passing chunks. One bit loss each and total drift O(q/L^.25+L). REVIEW.tsv:284  
**Artifacts:** REVIEW.tsv:284, FOUR/RESULTS_INDEX.md:1561 REPORT.md:1520–23  
**Priority:** high

**R-TWO-285 | FOUR-155 · Uniform rate-one exponent 13411/131072**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Dyadic 140,143,147,153–154 Each update changes one coordinate per potential. Reserve 2R four-groups spans required parity from ≤2R to ≥6R absorbing O(k^.75). Parity-preserving strips cover orders above b. K1,2 charges 3/32,13/128. K4 (460/256−1+2/16384+1/128+9/1024+81/16384)/8=13411/131072 dominates. k=o(q), cap before branching gives stated time. REVIEW.tsv:285  
**Artifacts:** REVIEW.tsv:285, FOUR/RESULTS_INDEX.md:505 REPORT.md:1524–64  
**Priority:** highest

**R-TWO-286 | FOUR-156 · Three-stage 128-cell demonstration**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. b8 k16 conditional 44-bit writer Four payload columns, two parity bits per column then class and internal choices. Replayed 16 with singleton blank, strip zero, index zero. Failure allowed if no strip fits. four/stage.out  
**Artifacts:** REVIEW.tsv:286, FOUR/RESULTS_INDEX.md:1567 REPORT.md:1565–74  
**Priority:** high

**R-TWO-287 | FOUR-157 · Half-turn candidate control**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Artificial extra half-turn branch Half-turn preserves profile, moves marker. Candidate bit separates both. Replayed eight added bit combinations, no universal list claim. four/stageshift.out  
**Artifacts:** REVIEW.tsv:287, FOUR/RESULTS_INDEX.md:1573 REPORT.md:1575–80  
**Priority:** high

**R-TWO-288 | FOUR-158 · Injectivity inherited through doubling**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Full rank paired shifts on variable columns at even base Fold kernel to zero by convolution, leaving duplicate vector. Duplicate equations reduce to same smaller system hence zero. 156 base instead has nullities 1,1,2 through length32 over 256 settings. four/stagebounds.out  
**Artifacts:** REVIEW.tsv:288, FOUR/RESULTS_INDEX.md:1579 REPORT.md:1581–88  
**Priority:** high

**R-TWO-289 | FOUR-159 · Direct parity-column reader**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Even b≥4 dyadic k≥2, marker and even-weight variable columns Weight ≤1+k(b/2−1)<q/2. Paired shifts of delta restrict to identity. At each lift residual divided by 2^t loses quadratic term mod2 for t≥1. 158 keeps pivots. four/paritycols.out  
**Artifacts:** REVIEW.tsv:289, FOUR/RESULTS_INDEX.md:1585 REPORT.md:1589–94  
**Priority:** high

**R-TWO-290 | FOUR-160 · Constant and even weights**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fixed half weights versus arbitrary even weights At b16 k8 get 70^7 and 128^7=2^49. four/paritycols.out and inherit replay exhaustive 16,24,32 and ten each larger. four/inherit.out  
**Artifacts:** REVIEW.tsv:290, FOUR/RESULTS_INDEX.md:2413 REPORT.md:1595–98  
**Priority:** medium

**R-TWO-291 | FOUR-181 · Asymmetric track reader**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Dyadic n32,64,128 asymmetric Eight-fold odd M forces high-order signs to agree since any missing dyadic order ≥16 folds even. Evaluation at 11 mod17 excludes reflection. Nonconstant classes exclude shift. DP tracks parity, both symbols, residue. Replayed 60 with ≤256 roots. four/asymmetric.out  
**Artifacts:** REVIEW.tsv:291, FOUR/RESULTS_INDEX.md:1633 REPORT.md:1718–37  
**Priority:** high

**R-TWO-292 | FOUR-182 · Two-track polynomial reader**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Dyadic b≥4 L2 or4 even track 1+GZ Mod G four binary roots by 168, order-one M gives ≤2 lifts each, differences mod4 unambiguous excluding full columns. Integral half-sum and difference cannot both miss high orders since A has odd even-index sum. Pin rules out shifted reflection. Folded low kernel symmetric annihilated by order-one polynomial hence constant killed at zero. REVIEW.tsv:292  
**Artifacts:** REVIEW.tsv:292, FOUR/RESULTS_INDEX.md:559 REPORT.md:1738–61  
**Priority:** highest

**R-TWO-293 | FOUR-183 · Skipped heavy branch**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. quarter_light.py scheduled counts Heavy branch skipped because lighter overlap offset assumed. Superseded by 184 actual checks and allowing empty columns. four/quarter.out  
**Artifacts:** REVIEW.tsv:293, FOUR/RESULTS_INDEX.md:2671 REPORT.md:1762–65  
**Priority:** low

**R-TWO-294 | FOUR-184 · Weight-independent decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. L4 weight ambiguity Common even overlap shift zero mod G. Folding multiplies by L, division restores even shift invisible mod2. Verify with actual candidate weight. Reproduced 120+60 including 19 heavy. four/quarter.out  
**Artifacts:** REVIEW.tsv:294, FOUR/RESULTS_INDEX.md:1639 REPORT.md:1752–66  
**Priority:** high

**R-TWO-295 | FOUR-185 · Six choices per four cells**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. L2 b−1 bits plus b−3 ternary columns 2^63·3^61 gives 159 whole bits at b64 and limiting log₂6/4. Reproduced 24+80 including 13 heavy. four/half.out  
**Artifacts:** REVIEW.tsv:295, FOUR/RESULTS_INDEX.md:565 REPORT.md:1762–67  
**Priority:** highest

**R-TWO-296 | FOUR-186 · Surplus rank converts to addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 8n support code f=(1,Y) odd weight w, t=n−w Each one-track kernel is constant by order one and killed by singleton. Only f supported entirely on singles, so dim K=t. Even basis on empty side and j extra odd pivots leave deficiency ≤t−r−j. Sum factor 1+1/4 per extending odd column, two per other. Pin one odd orientation to prevent constant ambiguity. REVIEW.tsv:296  
**Artifacts:** REVIEW.tsv:296, FOUR/RESULTS_INDEX.md:1645 REPORT.md:1768–87  
**Priority:** high

**R-TWO-297 | FOUR-187 · Surplus sample**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Density 4/9 seeded forty per size Recomputed projection and descending pivot ranks, n64..512 reach all w−1 leftovers, including 226 at 512. four/surplus.out  
**Artifacts:** REVIEW.tsv:297, FOUR/RESULTS_INDEX.md:2431 REPORT.md:1788–91  
**Priority:** medium

**R-TWO-298 | FOUR-188 · Typical surplus for every basis**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Every even basis, entropy inequality in 189 Some aligned eighth contains ≥(w−1)/8 leftover. Discard first index and impose zero even-singleton correction, lose ≤2 dimensions. Surplus deficit beyond O(log n) gives relation space size ≥n². Average nonzero completion weight ≤w/2+O(1). No union over bases. REVIEW.tsv:298  
**Artifacts:** REVIEW.tsv:298, FOUR/RESULTS_INDEX.md:571 REPORT.md:1792–1807  
**Priority:** highest

**R-TWO-299 | FOUR-189 · Short relation entropy bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. l=n/8, c=min orders U,V, e=ord(U+U*) D(UY+V) identity forces ord D≤e+c+1 by different square parity or linear term. Symmetry leaves ≤half plus one among final powers by alternating leading pivots. Thus Y costs e/2+c+2 bits, U ≤l−e/2+O(1) by folding. V Bernoulli p/2 pivot cost (1−p/2)^c. Max at c=l yields H(p/2)+(2+log₂(1−p/2))/8. REVIEW.tsv:299  
**Artifacts:** REVIEW.tsv:299, FOUR/RESULTS_INDEX.md:1651 REPORT.md:1808–25  
**Priority:** high

**R-TWO-300 | FOUR-190 · Short-window correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Retracted truncated independence In z+1 valuation z²+z⁻²=(z+1)^4/z² actually starts at four, at degree two in y=z+1/z. Either way vanishes through degree one. Full half-block injectivity in 189 avoids issue. four/surplus.out  
**Artifacts:** REVIEW.tsv:300, FOUR/RESULTS_INDEX.md:2677 REPORT.md:1818  
**Priority:** low

**R-TWO-301 | FOUR-211 · Near-boundary all-length stress**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. FOUR-210 radius .039999999 Full signed inputs sum 2^(q+floor(q/2))=14040 over q2..9. Sixty corrections at five, larger trials through 1155 pass. Midpoint rejected. four/allnoise.out  
**Artifacts:** REVIEW.tsv:301, FOUR/RESULTS_INDEX.md:1687 REPORT.md:1995–98  
**Priority:** high

**R-TWO-302 | FOUR-212 · Sharp uniform inverse norm**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Full jump row from sup MSE Omit zero and average absolute even pushed weights. 213 fixes orders1,2, others Cauchy gives 2π²√(mean W²)<16 by 214,215. Dyadic half-turn approaches 16. Strict finite inequality permits error 1/32. REVIEW.tsv:302  
**Artifacts:** REVIEW.tsv:302, FOUR/RESULTS_INDEX.md:631 REPORT.md:1999–2036  
**Priority:** highest

**R-TWO-303 | FOUR-213 · Fixed-row exact weights**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Squarefree k split by gcd with q g preimages when g divides j, Euler factors 1−1/p then average cancels 1−1/p² denominator. Odd gcd preserves parity, even cancels unless 4|q then subtract alternating half on evens. Absolute bracket mean one, zero omitted costs 8/q on dyadic q≥4. REVIEW.tsv:303  
**Artifacts:** REVIEW.tsv:303, FOUR/RESULTS_INDEX.md:1693 REPORT.md:2009–21  
**Priority:** high

**R-TWO-304 | FOUR-214 · Grouped Möbius cross terms**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Nonfixed lag order L≥3 Fourier orthogonality reduces pair ha,hb to common hx with axh=d,bxh=±d. Bézout forces a≡±b units mod L. Multiplicity ≤h common to signed group, discard negative T_h. b≥jL or jL/2 gives 1.21(1+10(5/3)²/400)=9317/7200. REVIEW.tsv:304  
**Artifacts:** REVIEW.tsv:304, FOUR/RESULTS_INDEX.md:1699 REPORT.md:2022–34  
**Priority:** high

**R-TWO-305 | FOUR-215 · Small-order rational certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. L3..19 signed Möbius sum Upper round units 10^-15, progression tail ≤N^-2+1/(LN) at 2048 and h>80 tail ≤ζ(2)²/(2·80²). Recomputed maximum at five below 1.309910. Replaces exploratory 500 cutoff. four/rowbounds.out  
**Artifacts:** REVIEW.tsv:305, FOUR/RESULTS_INDEX.md:1705 REPORT.md:2035  
**Priority:** high

**R-TWO-306 | FOUR-216 · Nearest binary rival wins incorrectly**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Nearest binary jump rival q25 For each of four changed sites squared-distance difference 1−2(.5187)=−.0374, total −.1496. Forward MSE test needed. Positive half-lag norm 26 at 25 and 50. four/contrast.out  
**Artifacts:** REVIEW.tsv:306, FOUR/RESULTS_INDEX.md:1711 REPORT.md:2037–46  
**Priority:** high

**R-TWO-307 | FOUR-217 · Sharp constrained rounding threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Halve fixed entries to get integer half-array of sum zero 218–220 give error range <1 below 1/26. Negative errors have larger fractions than every nonnegative one. Raise precisely those to restore sum. Replayed 14040 near threshold, q25 tie and reversal. four/sumround.out  
**Artifacts:** REVIEW.tsv:307, FOUR/RESULTS_INDEX.md:637 REPORT.md:2047–54  
**Priority:** highest

**R-TWO-308 | FOUR-218 · Unequal order contrast**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Distinct nonfixed lags with unequal sum/difference orders gr,gs Conditional independence given residue mod g. Rearrange sine means by common center. Grid cosine integral factor z cot z≤1. Smaller r more central by monotone density ratio. Hence 2∫F1 F2=8/(3π), times 30 below 26. REVIEW.tsv:308  
**Artifacts:** REVIEW.tsv:308, FOUR/RESULTS_INDEX.md:1717 REPORT.md:2055–71  
**Priority:** high

**R-TWO-309 | FOUR-219 · Three harmonics suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Equal order N, unit permutation not ±1 Pair 1 must move. Either both neighbors ≥3 or an extra edge leaves pair 2. Parseval costs twice triangle sum of squared gaps. Positive even coefficients from xH′+H=x²+H² make gap losses decrease with N. N11 interval upper .866598, direct small grid through 10. four/sinebound.out  
**Artifacts:** REVIEW.tsv:309, FOUR/RESULTS_INDEX.md:1723 REPORT.md:2072–87  
**Priority:** high

**R-TWO-310 | FOUR-220 · Sharp normalized inverse contrast**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Exceptional equal orders seven and five At seven push13 preserves waveform, even when ramified absolute mass on multiples 1/13, saving 168/170. At five character-preserving primes yield independent savings by CRT. Compare exact q5 norm25 restoring only factor 26/25 for prime five. q25 achieves 26. four/contrast.out  
**Artifacts:** REVIEW.tsv:310, FOUR/RESULTS_INDEX.md:643 REPORT.md:2088–95  
**Priority:** highest

**R-TWO-311 | FOUR-261 · Binary transfer of uniform power ratios**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Reflected real nonzero P modulo n, q=nℓ prime ℓ coprime n Positive boxes on ℓ avoid zero and factor RMS by CRT, even if P(0) nonzero. Small multipliers permute boxes up to boundary, other multipliers contract or annihilate. 260 rounding o(b) preserved by summable k^-3/2. REVIEW.tsv:311  
**Artifacts:** REVIEW.tsv:311, FOUR/RESULTS_INDEX.md:721 REPORT.md:2444–55  
**Priority:** highest

**R-TWO-312 | FOUR-262 · Three-class pulse demonstration**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Three classes q=24a Nested choices give distance 4a. At q/3 Fourier difference from 6a,3a,3a has magnitude 3a against zero, jump factor squared three gives 27a²=3q²/64. Replayed through 98304. four/binary_power.out  
**Artifacts:** REVIEW.tsv:312, FOUR/RESULTS_INDEX.md:2503 REPORT.md:2456–59  
**Priority:** medium

**R-TWO-313 | FOUR-263 · Envelope principle**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Normalized R=900λ(E²)/H, reflected 0≤f≤C Lower via |P|≤30T|E|. For converse truncate inverse on signed boxes U f. μ signs cancel translation signs, tails O(Cb/K). Occupancy ≤Kb² preserves 260 error uniformly per size over target choices. Average before dividing by b² to allow arbitrary λ. REVIEW.tsv:313  
**Artifacts:** REVIEW.tsv:313, FOUR/RESULTS_INDEX.md:727 REPORT.md:2460–82  
**Priority:** highest

**R-TWO-314 | FOUR-264 · Total variation stability**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Δ total variation after reflection For g=sign(W−λ) use f=1+ug. Jensen gap ≥4uΔ−u². Divide by (1+u)² and substitute u=2Δ/(1+2Δ) to lose 4Δ²/(1+4Δ). Requires bounded f as in 263. REVIEW.tsv:314  
**Artifacts:** REVIEW.tsv:314, FOUR/RESULTS_INDEX.md:733 REPORT.md:2483–90  
**Priority:** highest

**R-TWO-315 | FOUR-265 · Removing a vanishing fraction can destroy power**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Prime q uniform delete zero and short preimages of ±(q−1)/2 At most 2√q+1 removed yet forward terms through √q zero on remainder. Tail contracts in RMS on prime ring, 260 error o(q^-1/2), so TV convergence insufficient. REVIEW.tsv:315  
**Artifacts:** REVIEW.tsv:315, FOUR/RESULTS_INDEX.md:1837 REPORT.md:2491–94  
**Priority:** high

**R-TWO-316 | FOUR-266 · Partial bias price at every length**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Selected bias primes, capped valuation classes Unit action transitive per class. Conditional RMS bounded by tensor M, Jensen handles applied primes. Products of nonnegative extremizers on omitted shells attain via 263 after truncating primes and heights. Tail converges by O(p^-3/2), f=p^(i/2) excluding last shell attains limiting shift √p. REVIEW.tsv:316  
**Artifacts:** REVIEW.tsv:316, FOUR/RESULTS_INDEX.md:739 REPORT.md:2495–2510  
**Priority:** highest

**R-TWO-317 | FOUR-267 · Certified efficiency table**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. L largest weighted squared singular value Positive leading minors of tW−MᵀWM decide t>L. Integer bisection with 60 binary steps and ternary interval products recovers 2310^20 values .61381262 uniform and .90392751 partially biased. four/bias_law.out  
**Artifacts:** REVIEW.tsv:317, FOUR/RESULTS_INDEX.md:2509 REPORT.md:2511–14  
**Priority:** medium

**R-TWO-318 | FOUR-268 · Square-root transition for one lost size**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. One erased folded m, W conditioned 269,270 give small and bounded m/√q. For diverging ratio prime q has bounded qW pair mass, choose K slowly increasing in 272 so qK¹²/m²→0 and tail vanishes. Composite high sites need density hypothesis. REVIEW.tsv:318  
**Artifacts:** REVIEW.tsv:318, FOUR/RESULTS_INDEX.md:745 REPORT.md:2515–24  
**Priority:** highest

**R-TWO-319 | FOUR-269 · Small missing sets**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Any deleted S with Σm²=o(q) Variance ≤m²/4 and ≤k preimages give o(1) entry perturbation at fixed K. Integer nonzero entries then retain ≥1−o(1) norm fraction. Tail O(√(H/K)) by dilation √k. Let K grow after q. REVIEW.tsv:319  
**Artifacts:** REVIEW.tsv:319, FOUR/RESULTS_INDEX.md:751 REPORT.md:2525–34  
**Priority:** highest

**R-TWO-320 | FOUR-270 · No collapse at fixed multiples**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. m≤C√q and supposed collapse, a=|E(m)|/q bounded First inverse term dominates remaining Σk^-2, giving Fourier coefficient ≫qa after small kept RMS error. LCM shift h≈tq/m forces mean absolute difference ≫at yet mean square O(a²(t+K^−.5)²). Integrality contradicts small t and large K. Bounded m already 269. REVIEW.tsv:320  
**Artifacts:** REVIEW.tsv:320, FOUR/RESULTS_INDEX.md:757 REPORT.md:2535–44  
**Priority:** highest

**R-TWO-321 | FOUR-281 · Simultaneous protection**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Protected simultaneous erasures of 279–280 Fixed loss implies z≥cq/N by absolute inverse sum. Unique preimages at u/p and protected density make kept error P²√(KN/D)z negligible against Kz. Parseval caps weighted sum O(n²q) while K=n³N forces Ω(n³q). Unprotected deletion collapses via 272. REVIEW.tsv:321  
**Artifacts:** REVIEW.tsv:321, FOUR/RESULTS_INDEX.md:787 REPORT.md:2622–34  
**Priority:** highest

**R-TWO-322 | FOUR-282 · Prime powers in placement**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Width-two assertion in mask_law_initial.py p|Q and p²|u makes gcd(u,Q²) include extra power. Check gcd against radical Q as in 283. four/mask_law.out  
**Artifacts:** REVIEW.tsv:322, FOUR/RESULTS_INDEX.md:2707 REPORT.md:2635  
**Priority:** low

**R-TWO-323 | FOUR-283 · Individual mask controls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Individual q=Q² masks Replayed CRT with radical check. Width12 four primes per group gives 4096 masks, 12·2048·4=98304 test lags. four/mask_law.out  
**Artifacts:** REVIEW.tsv:323, FOUR/RESULTS_INDEX.md:2527 REPORT.md:2635  
**Priority:** medium

**R-TWO-324 | FOUR-284 · Simultaneous window census**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Simultaneous q=Q⁴ Reserve prime separates starts, core congruences force target divisibility. Width12 gives 49152 distinct sizes and 98304 distinct lags in 1295-bit design. four/all_masks.out  
**Artifacts:** REVIEW.tsv:324, FOUR/RESULTS_INDEX.md:2533 REPORT.md:2637  
**Priority:** medium

**R-TWO-325 | FOUR-285 · Complete prefix transition**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Equal floor-half weights, prefix length r, x=r/√q 286 gives limit one at x→0, 287 positive for bounded x, 288–289 collapse for complete diverging prefix even after reallocation. First two also hold for subsets. REVIEW.tsv:325  
**Artifacts:** REVIEW.tsv:325, FOUR/RESULTS_INDEX.md:793 REPORT.md:2639–48  
**Priority:** highest

**R-TWO-326 | FOUR-286 · Improved small-erasure rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Prefix subset x≤1 Integrality sup |P|≤H and Parseval weighted sum ≤8π² imply low-band RMS O(u√(H/q)). Dilation multiplicity ≤2 before wrapping. Split Σmin(1,kx)/k² at 1/x, remaining wrapping tail O(√(r/q))≤O(x). REVIEW.tsv:326  
**Artifacts:** REVIEW.tsv:326, FOUR/RESULTS_INDEX.md:1867 REPORT.md:2649–62  
**Priority:** high

**R-TWO-327 | FOUR-287 · Positive critical-window bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. r≤C√q fixed C≥1 Small retained ρ requires Ω(qH) energy in KC√q band by forward truncation. LCM shift t√q/C and integer differences bound Fourier shift by O((ρ+t+L^−.5)²H). Lower multiplier and 286 give ρ+t+L^−.5≳√t/C. Small t proportional C^-2 yields efficiency ≳C^-4. REVIEW.tsv:327  
**Artifacts:** REVIEW.tsv:327, FOUR/RESULTS_INDEX.md:799 REPORT.md:2663–81  
**Priority:** highest

**R-TWO-328 | FOUR-288 · High interval collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Long high interval Dilation sends uniform mass ≤l/q+gcd(k,q)/q there. Sum through q using gcd≤k, tail O(1/q), hence some bounded density for l≥log q. Apply 272 when conditioning mild. Macroscopic erased mass handled by 263 indicator. REVIEW.tsv:328  
**Artifacts:** REVIEW.tsv:328, FOUR/RESULTS_INDEX.md:1873 REPORT.md:2682–91  
**Priority:** high

**R-TWO-329 | FOUR-289 · Redistribution cannot rescue a long lost prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Any law above r, X=min(r,q^.55)≥√q Random prime m≈X forces k≤q^.30 preimages unique and distant except k1. 290 protects first J=q^.05 frequencies. Mean spectral squared errors O(X^-2+J²log X/X³+log X/(JX²)), inverse tail O(log X/(XK²)). Denominator Ω(1/q) for large X/√q. Ratio of expectations gives O(q/X²)+o(1). REVIEW.tsv:329  
**Artifacts:** REVIEW.tsv:329, FOUR/RESULTS_INDEX.md:805 REPORT.md:2692–2701,2717–46  
**Priority:** highest

**R-TWO-330 | FOUR-290 · Constrained menu rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. b independent menus d tests Kernel dimension ≥N/4 for N>4d. Separation after diagonal scaling would give trace>N so U≤8diag U exists. Unit eigensteps consume quadratic variation, exponential drift −128 dominates second moment 26. cosh at 1/(512√b) gives fourth moment O(b²) before final ≤4d change. REVIEW.tsv:330  
**Artifacts:** REVIEW.tsv:330, FOUR/RESULTS_INDEX.md:811 REPORT.md:2702–16  
**Priority:** highest

**R-TWO-331 | FOUR-331 · Single-bit cumulative noise shaping**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Phase gaps integral total, p∈[3/8,5/8] Rounding two neighboring boundary totals shifts a group by <2/10 per site, hence feasible. Cumulative errors centered and independent beyond neighbors. Holding across isolated omissions preserves O(q) variance. Differencing gains β² in power cancelling response pole. REVIEW.tsv:331  
**Artifacts:** REVIEW.tsv:331, FOUR/RESULTS_INDEX.md:877 REPORT.md:3162–71  
**Priority:** highest

**R-TWO-332 | FOUR-332 · Cancellation and writer controls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Unit denominators through 200 and seeded rounding Recomputed cancellation and radical formula on five moduli. Boundary totals fix signs exactly. 1600-site trial maximum partial deviation 29/16 in output, no inference beyond tested settings. four/block_shape.out  
**Artifacts:** REVIEW.tsv:332, FOUR/RESULTS_INDEX.md:2569 REPORT.md:3172–75  
**Priority:** medium

**R-TWO-333 | FOUR-333 · Every limiting design curve has exponent four**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Optimized binary R above floor(C√q), fixed large C If p absent infinitely often, its first 50 powers give fixed units for 325 on one subsequence independent of C. Else 334–337. Lower by 287. Monotonicity interpolates integers. Constants can depend on subsequence. REVIEW.tsv:333  
**Artifacts:** REVIEW.tsv:333, FOUR/RESULTS_INDEX.md:37 REPORT.md:3176–85  
**Priority:** highest

**R-TWO-334 | FOUR-334 · Arbitrarily slow acquisition of prime divisors**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Every fixed prime eventually divides q Diagonal threshold B≤log q and divergent prime harmonic sum allow pool with min→∞ and Z≥1. Repeat g picked with mass 1/(gZ), L=q/g. g≤log q permits K=q^.26 below marker prime scales, and both gNl,Nl erased. 313 cancellation over divisors 1,g. REVIEW.tsv:334  
**Artifacts:** REVIEW.tsv:334, FOUR/RESULTS_INDEX.md:883 REPORT.md:3186–91  
**Priority:** highest

**R-TWO-335 | FOUR-335 · Repeated alias estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Multiples gNj, k≤q^.26 under 334 For kj=±l+hL nonprimary, gcd(h,k)≤l≤50 so denominator ≥k/50 and ≥2. N>K preserves denominator. 327–329 reciprocal estimates cost log^11(2gk)/k². Scale q/(g²L)=1/g makes summed envelope o(1). Grid cutoff errors O(g^-6+q^.26 L^−.45 polylog q). Low kernel times q^.29 still o(1). REVIEW.tsv:335  
**Artifacts:** REVIEW.tsv:335, FOUR/RESULTS_INDEX.md:2023 REPORT.md:3192–3203  
**Priority:** high

**R-TWO-336 | FOUR-336 · Slow-prime outside estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside g multiples, 313 cancellation and 315 with prime sampling Marker prime exponent .27 exceeds .26, so progression bound uniform. e1 needs k=gj, d=g stops at one g in numerator. e=g costs g^-2. Summing yields O(C² log^5(2g)/g). Tail q^−.12 absorbs q^.04 taper even at g=log q. REVIEW.tsv:336  
**Artifacts:** REVIEW.tsv:336, FOUR/RESULTS_INDEX.md:2029 REPORT.md:3204–11  
**Priority:** high

**R-TWO-337 | FOUR-337 · Joint marker rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Repeated and isolated markers under 334 Moving each sum one phase site gains β, cancelling repeated pole. g²q^.29=o(√q). Isolated skipped classes duplicate cumulative coefficients at most twice. Priority rounding 301–302 with reciprocal pool mass ≥1 gives O(q) mean square per frequency. Pair removals preserve parity, within-class clearing preserves repeated sums. REVIEW.tsv:337  
**Artifacts:** REVIEW.tsv:337, FOUR/RESULTS_INDEX.md:2035 REPORT.md:3212–19  
**Priority:** high

**R-TWO-338 | FOUR-338 · A half-billion-cell scan pulse**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Quarter-filled L4096 N131071 Recomputed retained power 7.944144150015775e−6 above 3N via 339. Removed fraction >.999992. Separate conditioned ratio .0000144912561. Direct small comparisons verify compression. four/pulse_writer.out  
**Artifacts:** REVIEW.tsv:338, FOUR/RESULTS_INDEX.md:889 REPORT.md:3220–23,3250–58  
**Priority:** highest

**R-TWO-339 | FOUR-339 · Exact repeated-sum compression**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. q=NL periodic X+Y, folded difference b Cross-correlation sees only b. Jump norm repeats N times. At size m only Fourier indices k with N|km survive, substitute k=(N/gcd(m,N))j. N/(N/d)²=d²/N, including composite N. Verified small controls in four/pulse_writer.out. REVIEW.tsv:339  
**Artifacts:** REVIEW.tsv:339, FOUR/RESULTS_INDEX.md:895 REPORT.md:3224–31  
**Priority:** highest

**R-TWO-340 | FOUR-340 · Odd-profile writer**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 4|L active first half, symmetric b sum zero Opposite shifts negate suffix C, so even frequencies vanish and E(1)=0 by C0. Invert suffix differences b0=D0/2, then increments D_i. Both dimensions L/4−1. Clearing parity and choosing N realizes rational direction. All 14 L through 60 pass. four/compressed.out  
**Artifacts:** REVIEW.tsv:340, FOUR/RESULTS_INDEX.md:901 REPORT.md:3232–43  
**Priority:** highest

**R-TWO-341 | FOUR-371 · Robust ascending reader**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Known odd squarefree list through P, h=floor(n/p)≥1 False progression gets ≤H/q+1 hits per larger q. Expanding smaller reciprocal factors gives mean noise amplification ≤A_p+B_p/h by CRT over subsets. Twice this times ε below displayed gap yields unique class inductively. REVIEW.tsv:341  
**Artifacts:** REVIEW.tsv:341, FOUR/RESULTS_INDEX.md:991 REPORT.md:3537–48  
**Priority:** highest

**R-TWO-342 | FOUR-372 · Logarithmic precision**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. n≈CP²/log P A bounded, B/h=o(1). For p/P→x>0 scaled large-prime penalty x²log(1/x)/C peaks at e^−.5 giving 1/(2eC). Small p bound by odd reciprocal-square tail. Midpoint of distinct P residues within 1/(2P) independent of n, so log₂P+O(1) bits. REVIEW.tsv:342  
**Artifacts:** REVIEW.tsv:342, FOUR/RESULTS_INDEX.md:997 REPORT.md:3549–58  
**Priority:** highest

**R-TWO-343 | FOUR-373 · Adversarial class perturbation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Adversarial normalized c=.1 through odd primorials Recomputed first n above sufficient radius 14,37,76,161. Raising true class and lowering false at target prime tests both sides. At 127 scaled radius .10359 exceeds .1. four/hit_noise.out  
**Artifacts:** REVIEW.tsv:343, FOUR/RESULTS_INDEX.md:2593 REPORT.md:3559–62  
**Priority:** medium

**R-TWO-344 | FOUR-374 · Nearly linear typical window**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform positions, n≈CP log P/log log P, C>2 Exclude b<a by bounding reciprocal tail after fixed K. Passing false progression forces weighted hits ≥βH. CRT makes fractional counts independent Bernoulli. At t=log log P exponent ≤−βC log P+o(log P), beats P² classes. Small primes deterministic. REVIEW.tsv:344  
**Artifacts:** REVIEW.tsv:344, FOUR/RESULTS_INDEX.md:1003 REPORT.md:3563–83  
**Priority:** highest

**R-TWO-345 | FOUR-375 · One-corner certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Pointwise threshold b(1−1/p)+ε True class always qualifies. On correct prefix increasing observations can only discard rivals. Unique success at lower corner therefore necessary and sufficient. Rearrangement p≥ceil(b/(b−z+ε)) with nonpositive denominator impossible. REVIEW.tsv:345  
**Artifacts:** REVIEW.tsv:345, FOUR/RESULTS_INDEX.md:2113 REPORT.md:3584–89  
**Priority:** high

**R-TWO-346 | FOUR-376 · Short-window census**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. ε=1/(20P) Replayed exhaustive 105 and 1155 positions at P7,11. First failure for 31 at 18867092810, resolved by 2P. At 509 seven pass by 2P and remaining 23 by 3P. four/certify.out  
**Artifacts:** REVIEW.tsv:346, FOUR/RESULTS_INDEX.md:2599 REPORT.md:3590–3603  
**Priority:** medium

**R-TWO-347 | FOUR-377 · Sharp leading threshold for this reader**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Full odd primorial, C<2 any c>0 Pick C/2<a<b near one with 1/a−1<2c. Fully covered test class passes at lower corner. Selection using only covering primes leaves chance ≤1/(aP) of true class. 378 supplies existence. REVIEW.tsv:347  
**Artifacts:** REVIEW.tsv:347, FOUR/RESULTS_INDEX.md:1009 REPORT.md:3604–09  
**Priority:** highest

**R-TWO-348 | FOUR-378 · Progression covering second moment**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Normalized injective covers from primes bP..P Conditioning no repeats costs 1+o(1) since H²log P/P→0. Unequal sites share ≤1 covering divisor. Equal-site cost O(log P), distinct progressions intersect at most once. Diagonal P^(C/a+o(1)) diluted by Θ(P²/log P), yielding variance o(1). REVIEW.tsv:348  
**Artifacts:** REVIEW.tsv:348, FOUR/RESULTS_INDEX.md:2119 REPORT.md:3610–25  
**Priority:** high

**R-TWO-349 | FOUR-379 · Two parallel passes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Same scale C>1 arbitrary odd squarefree list p≤P/3 has triple minimum length so 374 succeeds. Correct updates shrink thresholds, true classes persist. Remaining false survivors require hits at each retained site since b/p>2c/P. Apply 380 after two passes. REVIEW.tsv:349  
**Artifacts:** REVIEW.tsv:349, FOUR/RESULTS_INDEX.md:1015 REPORT.md:3626–37  
**Priority:** highest

**R-TWO-350 | FOUR-380 · Counting surviving false classes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Fixed k unresolved children for one surviving root Each hits at most one root site by spacing. k choices of prime and false class cost P^(2k+o(1)), prescribed true hits P^−k. O_k(L²) exceptional primes have multiple hits. Chernoff on remaining distinct sites beats P^(2+k) when (k+1)((1−η)C−1)>1. REVIEW.tsv:350  
**Artifacts:** REVIEW.tsv:350, FOUR/RESULTS_INDEX.md:2125 REPORT.md:3638–57  
**Priority:** high

**R-TWO-351 | FOUR-391 · Matching second-order obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform odd primorial, 0<c<1/2 finite ρ′, B=log log P,D=log B Top width P/B gives S∼P/B hidden log states. 388 visible budget S/B(1−λD/B+O(1/B)), log(n/T)=B+D+O(1). Cost ratio 1+(1−λ)D/B+o(D/B) including 384 multiple hits. For λ>1 deficit diverges. Equality unresolved. REVIEW.tsv:351  
**Artifacts:** REVIEW.tsv:351, FOUR/RESULTS_INDEX.md:1033 REPORT.md:3713–21,3761–72  
**Priority:** highest

**R-TWO-352 | FOUR-392 · Smooth conditional clock correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform profinite integer conditioned on valuations, r>2 Absolute summability fixes compact support and reflection reverses centered units. 393 independent contraction plus 394 smaller exponent give exp(−cP/log P), P=|t|^(1/(r−1)). All Fourier moments finite imply smooth density almost surely. REVIEW.tsv:352  
**Artifacts:** REVIEW.tsv:352, FOUR/RESULTS_INDEX.md:1039 REPORT.md:3773–84  
**Priority:** highest

**R-TWO-353 | FOUR-393 · Persistent first harmonic**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Freeze nonblock residues p≈AP Mean removed count O(log log X) makes dyadic √X exceptions summable. For q=pd geometric derivative gives d^(1−r)/(2p|sin(πd/p)|). Main 1/(2π) beats (ζ(r)−1)/(2π), residual summable tail and unit restriction O(1/p) preserve variance. Large fixed A keeps phase within π. REVIEW.tsv:353  
**Artifacts:** REVIEW.tsv:353, FOUR/RESULTS_INDEX.md:2173 REPORT.md:3785–96  
**Priority:** high

**R-TWO-354 | FOUR-394 · Interaction bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Conditional product expansion with j≥2 block factors Pay θ^−j per disturbed term. Extract distinct primes, remaining sum ≤ζ(r−1). T times squared block sum O(P^(3−r))=o(P/log P), so single-prime exponential survives. REVIEW.tsv:354  
**Artifacts:** REVIEW.tsv:354, FOUR/RESULTS_INDEX.md:2179 REPORT.md:3797–3804  
**Priority:** high

**R-TWO-355 | FOUR-395 · Unattained Gevrey infimum**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Conditional upper endpoint all remaining units −1 Fix prime powers through X at exp(−O(X)) cost. Any loss contains larger prime power, tail O(X^(2−r)/log X). Endpoint Taylor at order ε^−1/(r−2) contradicts this mass for s=r−1. 392 gives all larger orders. REVIEW.tsv:355  
**Artifacts:** REVIEW.tsv:355, FOUR/RESULTS_INDEX.md:1045 REPORT.md:3805–14  
**Priority:** highest

**R-TWO-356 | FOUR-396 · Optimal Fourier logarithmic power**  
**Status:** Unconditional  
**Summary & key equation(s):** corrected. L|u+1 in line3821 makes lift u, not (d−1)p+u. p11 d2 u9 gives 9 instead of20 Require L|p−1−u. Same count, lift pd−1−s for s=p−1−u. Total loss O(X^(2−r)W), cost O(XW). Taylor order X/log^((1+a)/2) X dominates cost for a<1. Sharp Fourier exponent survives. REPORT.md corrected congruence, endpoint.py. endpoint.out  
**Artifacts:** REVIEW.tsv:356, FOUR/RESULTS_INDEX.md:1051 REPORT.md:3815–32  
**Priority:** highest

**R-TWO-357 | FOUR-397 · Negative covariance criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Unit sawtooth lag zero gcd g Given common residue, independent lifts. Inclusion-exclusion d multiplies conditional lift by d and frequency 1/d cancels. If g divides 24 all units involutions so commuting I−P factors PSD. Otherwise 399 gives negative. g1 independent. REVIEW.tsv:357  
**Artifacts:** REVIEW.tsv:357, FOUR/RESULTS_INDEX.md:1057 REPORT.md:3833–46  
**Priority:** highest

**R-TWO-358 | FOUR-398 · Retracted factor objection**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. outbox.jsonl:180–181 retracted factor p p lifts sum to p f(x), not f(x). Replayed (3,21)=0 and (35,42)=−2. four/sign_cov.out  
**Artifacts:** REVIEW.tsv:358, FOUR/RESULTS_INDEX.md:2725 REPORT.md:3843  
**Priority:** low

**R-TWO-359 | FOUR-399 · Four-prime sign forcing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. g∤24, select u²≠1 Distinct primes by progressions. Real part of (1−z)³(1−z^−2) equals −2 sin²θ |1−z|². Strict by injective f and P²f≠f. 409 improves to three. REVIEW.tsv:359  
**Artifacts:** REVIEW.tsv:359, FOUR/RESULTS_INDEX.md:2185 REPORT.md:3847–50  
**Priority:** high

**R-TWO-360 | FOUR-400 · Skew product**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. A=(I−P)²(I−P^−2) Transpose replaces P by inverse, net exponent zero and three negative signs give −A. Opposite sides yield −‖Af‖² strictly since noninvolutory spectral component survives. REVIEW.tsv:360  
**Artifacts:** REVIEW.tsv:360, FOUR/RESULTS_INDEX.md:2605 REPORT.md:3851  
**Priority:** medium

**R-TWO-361 | FOUR-411 · Six cubic pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Cubic cancellation f+Pf+P²f=0 Multiply by I−P then sum at one gives g=2h odd h with primitive cube congruence. Primitive odd unit character killing v requires χ(2)=1 by nonvanishing. Vary exponent by six to force p^e|63, leaving 3,7,13. Quadratic pair excludes 91. h7,21,39 each give two verified roots. four/extremal_cov.out  
**Artifacts:** REVIEW.tsv:361, FOUR/RESULTS_INDEX.md:1081 REPORT.md:3958–67  
**Priority:** highest

**R-TWO-362 | FOUR-412 · Extremal covariance checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. 409 direct permutation check Replayed 6856 unit choices g3..150 and cubic census through even g<10000. Six outputs (14,9/11),(42,25/37),(78,55/61), ratios −1/2 and −27/2. four/extremal_cov.out  
**Artifacts:** REVIEW.tsv:362, FOUR/RESULTS_INDEX.md:2623 REPORT.md:3968–71  
**Priority:** medium

**R-TWO-363 | FOUR-413 · Finite hull for all lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Odd unit sawtooth normalize by 2^k V Average B_v=(I+P_v)/2. Hull rejection remains valid under every continuation by linearity. Commutation and 415 bound every label multiplicity by 3d³. Identity padding permits all longer lengths. REVIEW.tsv:363  
**Artifacts:** REVIEW.tsv:363, FOUR/RESULTS_INDEX.md:1087 REPORT.md:3972–79  
**Priority:** highest

**R-TWO-364 | FOUR-414 · Positive projector polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. P^d=I, d≥2 λ_j has argument πj/d, raising to ceil(d/2j) puts real part ≤0. Normalized conjugate factors nonnegative. Average t..t^d kills zero and supplies first d coefficients ≥2^−7d/d via product of cosines. Thus polynomial projects onto fixed space. REVIEW.tsv:364  
**Artifacts:** REVIEW.tsv:364, FOUR/RESULTS_INDEX.md:2221 REPORT.md:3980–93  
**Priority:** high

**R-TWO-365 | FOUR-415 · Power reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Binomial law modulo d Nonconstant Fourier modes ≤exp(−(n−1)π²/(2d²)). Substitute P=2B−I and multiply by B, correction ℓ¹ ≤d3^d exp(−3π²d/2) for n≥3d³+1, below 414 margin. Total mass unchanged. REVIEW.tsv:365  
**Artifacts:** REVIEW.tsv:365, FOUR/RESULTS_INDEX.md:2227 REPORT.md:3994–4001  
**Priority:** high

**R-TWO-366 | FOUR-416 · Universal saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform saturation over g≥3 For large g 405 bounds nonidentity R≤.51. 409 attains score <−1/20. Absolute correlations ≥1/40 force d|ab|≤100, bounded number of congruence solutions. Random subset product must have fixed positive atom. Apply 417 then 415, absorb finite small g by 413. REVIEW.tsv:366  
**Artifacts:** REVIEW.tsv:366, FOUR/RESULTS_INDEX.md:1093 REPORT.md:4002–25  
**Priority:** highest

**R-TWO-367 | FOUR-417 · Concentration limits multiplicities**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Finite abelian subset product maximum ≥α Process unused labels moving mode to mass <α/2, each averaging decreases squared norm ≥α²/16. Remaining distinct images ≤2/α. D copies of order>D would give binomial peak below α before further averaging. REVIEW.tsv:367  
**Artifacts:** REVIEW.tsv:367, FOUR/RESULTS_INDEX.md:2233 REPORT.md:4012–25  
**Priority:** high

**R-TWO-368 | FOUR-418 · Exact orbit hull examples**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Half-unit exact hull membership Artificial basis on augmented columns enforces affine weights summing to one. Replayed 18 completed moduli via cov.sh. At 22 retained 188 of 1042 generated. Excluded unresolved g13. four/hull.out  
**Artifacts:** REVIEW.tsv:368, FOUR/RESULTS_INDEX.md:2239 REPORT.md:4026–31  
**Priority:** high

**R-TWO-369 | FOUR-419 · Translated-score pruning**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Translated scores on units Every update averages two permutations, so minimum monotone. Sorted multisets suffice, ties only need shorter paths. Convex dependence of cyclic distribution caps all future powers. If −1 generated then odd scores converge to zero, prunable against negative incumbent. four/orbit_fast.out  
**Artifacts:** REVIEW.tsv:369, FOUR/RESULTS_INDEX.md:2245 REPORT.md:4032–39  
**Priority:** high

**R-TWO-370 | FOUR-420 · Orbit search recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Recover score separately from interrupted g13 hull Recomputed 21 searches without diagnostic cutoff. g13 871 nodes, −3881/11264 first at 11. g29 first at 27. Full hull size for 13 remains outside this check. four/orbit_fast.out  
**Artifacts:** REVIEW.tsv:370, FOUR/RESULTS_INDEX.md:2251 REPORT.md:4040–43  
**Priority:** high

**R-TWO-371 | FOUR-421 · Repeated-label screen**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Floating repeats g31..125 Scores only screen candidates up to twice order. g107 proposes 105 but 423 mixed witness wins. four/pure_cov.out  
**Artifacts:** REVIEW.tsv:371, FOUR/RESULTS_INDEX.md:2731 REPORT.md:4044–47  
**Priority:** low

**R-TWO-372 | FOUR-422 · Universal bound at least 51**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Exact targets versus 2^44 downward score bounds Arithmetic right shifts floor signed averages. A shortest counterexample excludes inverse pairs by B_v B_inv=(B_v+B_inv)/2. Simultaneous inversion permits first-label filter. Rebuilt 304993 nodes g53 certify 51 beats shorter, g37 79293 certify 35. Ultimate optimum separate. four/cov_bound.out  
**Artifacts:** REVIEW.tsv:372, FOUR/RESULTS_INDEX.md:1099 REPORT.md:4048–62  
**Priority:** highest

**R-TWO-373 | FOUR-423 · Mixed words beat long repeats**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Unresolved lower paths from 422 Exact rational recalculation beats long repeats at 49,59,83,107. At 49 eight twos and a three score −645/1984, below −57532650450949/187466732535808. four/mixed_cov.out  
**Artifacts:** REVIEW.tsv:373, FOUR/RESULTS_INDEX.md:2629 REPORT.md:4063–66  
**Priority:** medium

**R-TWO-374 | FOUR-424 · Four-way phase from three marks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. q17 triples 013 versus 017, d=17(E_Y−E_Z)/4 Distance differences give d on 1..8 equal 0,0,−1,0,−1,1,1,0. Powers of 3 span units, χ(3)=−i, signed second sample supplies real part. Recomputed all 17. four/three_phase.out  
**Artifacts:** REVIEW.tsv:374, FOUR/RESULTS_INDEX.md:1105 REPORT.md:4067–97  
**Priority:** highest

**R-TWO-375 | FOUR-425 · Integer scanner from binary calls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Integer levels r gaps w Centered count linear, constants vanish. Twice cross term equals two quadratic terms minus that of difference. Nested masks make each difference binary, giving r+C(r,2) calls. four/multilevel.out  
**Artifacts:** REVIEW.tsv:375, FOUR/RESULTS_INDEX.md:1111 REPORT.md:4098–4105  
**Priority:** highest

**R-TWO-376 | FOUR-426 · Exact five-free integer gap**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. X with one doubled site and shared Y,Z binary partners Direct 425 gives both sign patterns with uniform magnitude 2/17. Replicate cells k times preserves step function. 225 gives lower bound on five-free lengths, 230 rules out binary pair at 17. four/binary_phase.out  
**Artifacts:** REVIEW.tsv:376, FOUR/RESULTS_INDEX.md:1117 REPORT.md:4106–22  
**Priority:** highest

**R-TWO-377 | FOUR-427 · Ternary profile inventory**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Ternary q17 rotation classes (3^17+16·3)/17=7596483. Drops ≤34 and shift ≤5 cannot alias in base64 (signed difference digits <64). Rebuilt 1758946 profiles and 67612,50475 matches cost one. four/tri_shared.txt signed counts 12435,2503,1921,8730. four/tri17.txt  
**Artifacts:** REVIEW.tsv:377, FOUR/RESULTS_INDEX.md:2257 REPORT.md:4123–42  
**Priority:** high

**R-TWO-378 | FOUR-428 · Phase and level controls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Compare direct counts to 425 Σ4^j=1364, j1..5. Replayed two witness pairs through scale 7. four/pulse_phase.out and four/binary_phase.out checked 289 products each. four/multilevel.out  
**Artifacts:** REVIEW.tsv:378, FOUR/RESULTS_INDEX.md:2263 REPORT.md:4143–46  
**Priority:** high

**R-TWO-379 | FOUR-429 · Three marks are minimal**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At 17 d(1)=0 fixes common complemented weight ≤8 Group by required drop difference. Ordered matches 0,0,1,3,15,24,53,62 prove minimum three and unique profile pair there. four/phase_pairs.out  
**Artifacts:** REVIEW.tsv:379, FOUR/RESULTS_INDEX.md:2269 REPORT.md:4147–50  
**Priority:** high

**R-TWO-380 | FOUR-430 · Unique four-way triple ring**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Triple imaginary channels all q Rational algebraic integer 2cos forces h3,4,6. Primitive period unit Fourier support forces unit jump orbit, ≤36 jump sites implies φ(p)≤72 or 54. Integrated primitive lift costs ≥2k so k≤6. Replayed four/quartic.out and four/hex_phase.out. Impossible triangle sums at 15,16 leave quartic 17, cubic 7,9,13,14,18 only. four/phase_verify.out  
**Artifacts:** REVIEW.tsv:380, FOUR/RESULTS_INDEX.md:49 REPORT.md:4151–4213  
**Priority:** highest

**R-TWO-381 | FOUR-451 · Missing overlap offset**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. seven_records_initial.py false zero at 10,4 Overlap equals weight minus drop, weight difference changes 3 to 6. Add three to all lag targets. Restores 33 classes. four/seven_records.out  
**Artifacts:** REVIEW.tsv:381, FOUR/RESULTS_INDEX.md:2641 REPORT.md:4420–23  
**Priority:** medium

**R-TWO-382 | FOUR-452 · All 35 minimum-period pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. q21 positive table (w−v)(21−w−v)=42 leaves (5,2),(10,4) after complement. Enumerate dihedral representatives, shifting target per 451. Reproduced 2+33 matches and 1323+53361 labeled pairs with stabilizers. four/seven_records.out  
**Artifacts:** REVIEW.tsv:382, FOUR/RESULTS_INDEX.md:2341 REPORT.md:4424–27  
**Priority:** high

**R-TWO-383 | FOUR-453 · Exact multiplication table fiber**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. X fills I=[0,3k) in Y on 21k with fixed 440 difference Size one forces |Y|=2k. Subtract C_I to recover moving sums of Y+RY. Consecutive subtraction makes ambiguity 3k-periodic and zero throughout I hence zero. Exactly one mark per reflection pair in 2k orbits gives 4^k. REVIEW.tsv:383  
**Artifacts:** REVIEW.tsv:383, FOUR/RESULTS_INDEX.md:1159 REPORT.md:4428–43  
**Priority:** highest

**R-TWO-384 | FOUR-454 · Write data under a fixed multiplication table**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Either exact individual profile of 453 Opposite reflection parity cancels cross terms. Lags 3k+1+t give negative square convolution, 7k+1+t twice reversed cross for t<k. Fix a0=1 leaves triangular coefficients 2 and ±1. New parity-only recovery also proves 2k−1 bits. parity.md  
**Artifacts:** REVIEW.tsv:384, FOUR/RESULTS_INDEX.md:31 REPORT.md:4444–61  
**Priority:** highest

**R-TWO-385 | FOUR-455 · End-to-end table code**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. q=21k full forward and inverse Replayed all 340 choices k1..4, one per k8,31,128,512. All sizes table preserved. Last 1023 bits recovered. Independent jump parity check four/parity_band.out both tracks. four/table_code.out  
**Artifacts:** REVIEW.tsv:385, FOUR/RESULTS_INDEX.md:2347 REPORT.md:4462–65  
**Priority:** high

**R-TWO-386 | FOUR-456 · One trit per extracted lag**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Truncated ternary polynomials V=A², W=reverse(A)B Product F through index j squares to V^(3^(j+1)−1), hence V⁻¹ after truncation. VF is unique root constant one. Apply same inverse-root rule to reversed square adjusting sign. Geometric work lengths. parity.md replaces trits by jump bits. four/trit_code.out  
**Artifacts:** REVIEW.tsv:386, FOUR/RESULTS_INDEX.md:1165 REPORT.md:4466–77  
**Priority:** highest

**R-TWO-387 | FOUR-457 · Large ternary band controls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Post-inversion multiplication and decoding only Recomputed three sign pairs each at eleven lengths including nonpowers and k1. k65536 returns 131071 independent signs after fixing orientation. four/trit_code.out  
**Artifacts:** REVIEW.tsv:387, FOUR/RESULTS_INDEX.md:2353 REPORT.md:4478–81  
**Priority:** high


**R-TWO-388 | Exact binary extraction after the fixed edit**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-453–456 with q=21k, positive table and prescribed edit. Subtract reference jumps. Square overlap differences modulo two equal HU+U(z²), cross differences equal H(U*+V). Two bands totaling 2k−1 bits are sufficient and minimal. The complete noisy half-profile may first be inverted and rounded through 1/32 by FOUR-212.  
**Artifacts:** REVIEW.tsv rows 302,307,383–387, parity.md, four/parity_band.py, four/parity_band.out, four/parity_scan.py and four/parity_scan.out (688 end-to-end exact profile decodes). No control_outcome returned.  
**Priority:** highest

**R-TWO-389 | Critical clock window**  
**Status:** Unconditional  
**Summary & key equation(s):** Under ONE-271–272 with fixed real c and s=3/2+c/log n, log q/log n converges under normalized power weights to density proportional to exp(−2cu).  
**Artifacts:** REVIEW.tsv rows 49–50, REPORT.md section Concentration near the transition. No control_outcome returned.  
**Priority:** high

**R-TWO-390 | Endpoint rebates on arcs and lines**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-266 and THREE-15 share the residual kernel (2b+1−2|d|)₊ for individual thresholds on an arc shorter than half a turn. The extra rate coordinate remains in ONE-269.  
**Artifacts:** REVIEW.tsv rows 44–47,86, CONNECTIONS.md. No control_outcome returned.  
**Priority:** high

**R-TWO-391 | Sharp radius for independent rounding of selected parities**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-388, the open radius is 1/(2M) for the largest selected inverse row norm M. A maximizing sign perturbation just above threshold flips a bit, necessarily changing the decoded message.  
**Artifacts:** REVIEW.tsv rows 302,383–386, noise_note.md, four/parity_noise.py and four/parity_noise.out. No control_outcome returned.  
**Priority:** high

**R-TWO-392 | Known-weight margin at all binary lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Known w(q−w) excludes a normalized jump exchange. Full distance ≥√8 gives recovery through √2/30 sup MSE noise.  
**Artifacts:** REVIEW.tsv rows 302,307,383–386, FOUR/REPORT.md:63–82,1981–94, weight.md, four/weight_noise.py and four/weight_noise.out. No control_outcome returned.  
**Priority:** highest

**R-TWO-393 | Three coordinates replace the correction table**  
**Status:** Unconditional  
**Summary & key equation(s):** At FOUR-13's open radius √(8+√2)/60 with exact E(1), two changed sites outside the three largest rounding distances would cost ≥6/5 in normalized squared error. At most 27 trials suffice. Supersedes R-TWO-392's search and the 22-coordinate intermediate cutoff.  
**Artifacts:** FOUR/REPORT.md:111–136, REVIEW.tsv rows 302,307,383, three_note.md, four/known_three.py and four/known_three.out, four/known_short.py and four/known_short.out. No control_outcome returned.  
**Priority:** highest

**R-TWO-394 | Eight subsets, two candidates, one distinguishing size**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-212 reduces R-TWO-393 to eight subsets under FOUR-13. Pairwise squared distance ≥8 and the centroid identity leave at most two candidates. FOUR-10 separates them using one observed size selected by sparse forward differences.  
**Artifacts:** REVIEW.tsv rows 302,307,383, FOUR/REPORT.md:111–136, THREE handoff at 2564 seconds, eight_note.md, four/known_eight.py and four/known_eight.out. No control_outcome returned.  
**Priority:** highest

**R-TWO-395 | Common motion forces a double cut**  
**Status:** Unconditional  
**Summary & key equation(s):** For two radius-eight tests and sharp bins (5,6,2,2), the two central apparent ranks require reports at Hamming distance two. This forces (9,9), separating capacities 18 and 17. Seven singles retain 12 fresh with both spent ends.  
**Artifacts:** REVIEW.tsv row 221, THREE/REPORT.md:2766–2808, ../FOUR/THREE/exception.log, motion.md, motion_check.py and motion_check.out. No control_outcome returned.  
**Priority:** high

**R-TWO-396 | Unique separating suffix allocation**  
**Status:** Unconditional  
**Summary & key equation(s):** One reversal, bins (M,6,2,2), M≥4, spent ends a,c≤4. Unique maximum fresh vector is all threes with one extra at each zero exterior end.  
**Artifacts:** REVIEW.tsv row 221, THREE/REPORT.md:2038–2055, FOUR handoff 2647 seconds, family.md, motion_family.py and motion_family.out. No control_outcome returned.  
**Priority:** high

**R-TWO-397 | Exact sparse selector replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-394, tested single-size selection in the complete decoder and separately on the equal-weight FOUR-11 pair at squared distance eight. All 7020 full cases and 128 forced decisions passed.  
**Artifacts:** REVIEW.tsv rows 302,307, FOUR/REPORT.md:127–136, selector.md, four/known_one.py and four/known_one.out. No control_outcome returned.  
**Priority:** high

**R-TWO-398 | Labeled group bridge**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-395's exceptional endpoint conditions, the common pair or arbitrary triple criterion gives the grouped capacity. Shared proof from FOUR at 2749 seconds.  
**Artifacts:** REVIEW.tsv row 221, CONNECTIONS.md final grouped-motion paragraph, ../FOUR/THREE/group_test.log. No control_outcome returned.  
**Priority:** high

**R-TWO-399 | Exact grouped-motion alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-398 with H suffix transcripts, feasible N=m+J and q tests, the exact minimum message count is J+1+ceil(max(0,3J−q)/(H−m)). A faraway pair fault uses a central message after inspecting the intervening vote.  
**Artifacts:** REVIEW.tsv rows 221 and 229, THREE/REPORT.md:2038–2055,2896–2918, motion_labels.md, label_check.py, label_check.out. No control_outcome returned.
**Priority:** highest

**R-TWO-400 | Fixed-layout alphabet and interleaving**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-399, with one locked pair or triple at each boundary, partition pair indices into parts with union of mixed-witness intervals of size ≤H. Minimum messages equal J+1 plus minimum parts.  
**Artifacts:** REVIEW.tsv rows 221,229, ../FOUR/interleaving, fixed_labels.md, fixed_labels.py and fixed_labels.out. No control_outcome returned.  
**Priority:** high

**R-TWO-401 | Same inventory, two alphabet sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-400, m=17,H=120,J=109 with seven locked pairs and 102 triples. Consecutive intervals cover 24 ranks, correcting 23. Spaced intervals cover 126. Thus 111 versus 112 messages.  
**Artifacts:** spacing.md, fixed_labels.md, FOUR handoff at 2919 seconds, REVIEW.tsv rows 221,229. No control_outcome returned.  
**Priority:** high

**R-TWO-402 | At most four known-weight candidates at the five-free radius**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-240 and known weight, eight rounding distances suffice. The moment and centroid inequalities leave at most four candidates and hence at most three tournament comparisons.  
**Artifacts:** REVIEW.tsv rows 302,307,383, FOUR/REPORT.md:2140–2150,2265–2274,2289–2292, known17.md, four/known17.py and four/known17.out. No control_outcome returned.  
**Priority:** high

**R-TWO-403 | Nonconsecutive partition control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Under R-TWO-400, restricting parts to consecutive pair indices loses optimality for disjoint loads 60,120,60.  
**Artifacts:** FOUR handoff at 2977 seconds, interval_control.md, fixed_labels.md, REVIEW.tsv row 221. No control_outcome returned.  
**Priority:** high

**R-TWO-404 | Four lattice candidates attained**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** At q=68 known weight 34 the centroid of four arithmetic candidates passes squared distance three for each. A three-list cap using only R-TWO-402 filters fails. Forward residuals reject all four.  
**Artifacts:** REVIEW.tsv rows 302,307, four_tight.md, four/four_filter.py and four/four_filter.out. No control_outcome returned.  
**Priority:** high

**R-TWO-405 | Partition reduction check**  
**Status:** Unconditional  
**Summary & key equation(s):** The variable-M fixed layout reduction of FOUR from 3-PARTITION gives kH−m boundaries and no permissible run splits at k conflict messages.  
**Artifacts:** R-TWO-400, REVIEW.tsv row 221, partition_check.md, FOUR handoff 3047 seconds and ../FOUR/CONNECTIONS.md. No control_outcome returned.  
**Priority:** high

**R-TWO-406 | Spectral exclusion for the four-point control**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-402 the Fourier excess above 1.77 of a true candidate relative to the list centroid has mean square below 3.12−V, V the list variance. The entire scaled and translated R-TWO-404 configuration fails this test.  
**Artifacts:** REVIEW.tsv rows 302,307, FOUR/REPORT.md:75–82,2265–2274, spectrum_note.md, four/filter_spectrum.py and four/filter_spectrum.out. No control_outcome returned.  
**Priority:** high

**R-TWO-407 | Smaller live histogram for exact partition**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-400, opening parts on demand reduces the histogram to H−2m−1 counters. The whole alphabet admits the PTAS of FOUR's 3140-second handoff.  
**Artifacts:** REVIEW.tsv rows 221,229, histogram.md, histogram.py, histogram_cut.py and matching .out files. No control_outcome returned.  
**Priority:** high

**R-TWO-408 | Two exponential endpoint laws**  
**Status:** Unconditional  
**Summary & key equation(s):** Continuous uniform ONE-271/272 with real s→3/2 and word weights proportional to p_w^s. Uniform CDF error O(1/log n+|s−3/2|) against the moving exponential tilt yields mean-one exponential limits on both sides when |s−3/2| log n diverges with fixed sign.  
**Artifacts:** REVIEW.tsv:49–50, P/ONE/REPORT.md:3363–3365, REPORT.md §Uniform transition and both endpoint scales. No control_outcome returned.  
**Priority:** high

**R-TWO-409 | Period law of pooled exact runs**  
**Status:** Unconditional  
**Summary & key equation(s):** Integer s≥2 independent uniform clocks. Runs starting now of length N≤n<aN for fixed a>1 or a=∞ have whole-run period law tending in total variation to ONE-272. Periodic averaging combines both endpoint types.  
**Artifacts:** REVIEW.tsv:49–50, P/ONE/REPORT.md §§ONE-273,278,281, REPORT.md §Pooling exact runs. No control_outcome returned.  
**Priority:** high

**R-TWO-410 | Exclusion of outside truth and centered mixture**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 promised data, all two-of-nine edits with common sign. Integer sum excludes outside truth. A centered mixture puts probability 2/9 on truth, so the sign deficit bound excludes the family.  
**Artifacts:** REPORT.md §Why a true profile, P/FOUR/REPORT.md:2265–2276, ONE 3338 and THREE 3357,3383 handoffs. Extends R-TWO-406. No control_outcome returned.  
**Priority:** high

**R-TWO-411 | At most 29 same-direction pairs on nine sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-410 hypotheses with up to six pairs missing, weighted Hall matching reserves ≥1/9 probability for truth and preserves the centroid. This excludes every such list.  
**Artifacts:** REPORT.md §Thirty pairs, R-TWO-410, FOUR handoffs 3404 and 3413 seconds. No control_outcome returned.  
**Priority:** high

**R-TWO-412 | Quadratic doubling excludes the leaf**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240, same-sign pair layer on nine active vertices. At most 26 pairs. Shifted marginals bound true deficit below .14, while doubling gives squared norm below .63 versus above .80.  
**Artifacts:** REPORT.md §Resolving the leaf, R-TWO-410–411, FOUR 3465 and 3493 handoffs. No control_outcome returned.  
**Priority:** high

**R-TWO-413 | Eight-site localization**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 with ≥26 same-direction edges on eight sites forces truth among the 28 possible pairs. The two oriented errors together exceed 1.328 in magnitude.  
**Artifacts:** REPORT.md §Eight active sites, R-TWO-411–412 and P/FOUR/REPORT.md §FOUR-240. No control_outcome returned.  
**Priority:** high

**R-TWO-414 | Joint inverse requires a short relation**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-TWO-413, ad+be=0 mod q for some nonzero coefficient pair bounded by 40, or 20 at odd joint order. Otherwise the joint inverse error is below 1.303.  
**Artifacts:** REPORT.md §A short resonance, four/joint_grid.py and four/joint_grid.out, SAMcalc 3.1, grid 128² at 50 trits. No control_outcome returned.  
**Priority:** high

**R-TWO-415 | Both signs in the mixed covariance certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 five-free lengths, distinct nonfixed folded lags. Both signs at N=12 require multiplicity. Repaired upper bound <1.325 excludes ≥26 pairs on eight sites.  
**Artifacts:** REPORT.md §Closing all resonances, four/bothsign.py and four/bothsign.out adapted from ONE crosscert.py, ../ONE/ring/nonfixed, P/FOUR/REPORT.md:2022–2035. No control_outcome returned.  
**Priority:** highest

**R-TWO-416 | Joint pruning and scaled threshold graphs**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-240, joint inverse <1.315. Applying this necessary test to each proposed true profile leaves at most 25 same-direction two-edit choices per layer.  
**Artifacts:** REPORT.md §Joint pruning, four/peak.py and peak.out, pairscale.py, pair685.py and corresponding .out files, ONE revised crosscert.py. No control_outcome returned.  
**Priority:** highest

**R-TWO-417 | Opposite pair cap**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 with FOUR-221 contrast filter and retained order floors, at most 22 opposite pairs. Attained for the scalar pair inequalities.  
**Artifacts:** REPORT.md §Opposite-direction pairs, opposite.py, oppshow.py and matching .out files. ONE 3947, THREE 4019 and FOUR 4030 handoffs. No control_outcome returned.  
**Priority:** highest

**R-TWO-418 | Balanced scalar extremum**  
**Status:** Unconditional  
**Summary & key equation(s):** In the folded scalar relaxation q=427, zero-sum offsets with no ties admit exactly nearest and 22 opposite edits below 450/289. The 100-site balancing trial missed this stricter cutoff.  
**Artifacts:** REPORT.md §Zero-sum attainment, balanced.py and balanced.out, R-TWO-417, P/FOUR/REPORT.md:2047–2053. No control_outcome returned.  
**Priority:** high

**R-TWO-419 | Common pure bound and compact-layout veto**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 with the pair filters, either pure layer has ≤23 including nearest when applicable. Both q=427 layouts fail if one nonzero frequency maps the 13 special lags within ±26.  
**Artifacts:** REPORT.md §Common 23 bound, pair685.py and pair685.out, R-TWO-416–418, ../THREE/pair23.md and ../THREE/balanced23.py. No control_outcome returned.  
**Priority:** highest

**R-TWO-420 | Singleton projection**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 promised data with retained order floors. At most 22 single-edit candidates by a weighted projection of the doubling sum.  
**Artifacts:** singleton23.md, REPORT.md §The singleton layer, ../THREE/singleton.md, ../FOUR/mesh.py and mesh.log, R-TWO-412. No control_outcome returned.  
**Priority:** high

**R-TWO-421 | Fourier variance forbids six common leaves**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 with Fourier screening, fixed signs and a common base. Two hub choices cannot coexist for each of six nonfixed leaf lags. At most 21 opposite pairs plus nearest remain.  
**Artifacts:** rectangle.md, REPORT.md §A joint Fourier test, oppshow.out, R-TWO-417–419, P/FOUR/REPORT.md §FOUR-222, peer messages 4401–4428 seconds. No control_outcome returned.  
**Priority:** highest

**R-TWO-422 | Three-leaf refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** Same common-sign rectangle hypotheses as R-TWO-421. Three leaves already contradict the frequency range.  
**Artifacts:** rectangle.md §Three leaves, FOUR 4452–4478 handoffs. No control_outcome returned.  
**Priority:** high

**R-TWO-423 | Corrected 22-candidate mixed bound**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 promised five-free scans, no supplied weight. The filtered list has ≤22 candidates, hence ≤21 comparisons. Odd nearest-budget rounding repaired and 154217717 prefix calls cleared.  
**Artifacts:** rectaudit/README.md, safe.cpp, safe.out and safe.log in rectaudit/, ../ONE/ring/rect.cpp and low22.py, R-TWO-416–422. No control_outcome returned.  
**Priority:** highest

**R-TWO-424 | Odd exchange relation of length ten**  
**Status:** Unconditional  
**Summary & key equation(s):** R-TWO-421 Fourier test, q≥17. A surviving exchange of same-direction choices forces ad+be=0 modulo q with both coefficients odd and total absolute size ≤10.  
**Artifacts:** rectangle.md §Single-exchange, REPORT.md §A short arithmetic screen, ONE 4628 and THREE 4647 handoffs. No control_outcome returned.  
**Priority:** high

**R-TWO-425 | Tripling and exchange cliques**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 and individual Fourier consistency. A family differing by one same-direction exchange has at most four alternatives. Joint order >100 forces a triple or common triple.  
**Artifacts:** rectangle.md §Exchange clique, momentline.py, exchange_clique.py and corresponding .out files, ../THREE/exsmall.txt, ONE 4673 and THREE 4683 handoffs. No control_outcome returned.  
**Priority:** highest

**R-TWO-426 | Exchange blocks and degree counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the Fourier and pair filters, either pure two-edit layer has ≤13 edges. Only net zero can include nearest.  
**Artifacts:** rectangle.md §Degree and overlap, deg.py and deg.out, ../FOUR/overlap.log, R-TWO-422 and R-TWO-425. No control_outcome returned.  
**Priority:** high

**R-TWO-427 | Twenty candidates at the five-free radius**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 valid input, 5∤q, error strictly below 1/17, no weight supplied. With Fourier and order filters the candidate list has size ≤20 and requires at most 19 separating comparisons.  
**Artifacts:** rectaudit/README.md §Exchange update, rectaudit/safe20.cpp and safe20.out, R-TWO-423 and R-TWO-425, ../ONE/ring/cap20.cpp. No control_outcome returned.  
**Priority:** highest

**R-TWO-428 | Twelve same-direction pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** R-TWO-426 hypotheses. Union size ≥3h for h degree-four rows leaves two 13-edge degree patterns, both impossible by normalized cost.  
**Artifacts:** rectangle.md §Twelve same-direction edges, deg3.py and deg3.out, FOUR handoffs 4851,4867,4894. No control_outcome returned.  
**Priority:** high
