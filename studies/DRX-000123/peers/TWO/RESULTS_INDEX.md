# DRX-000123 TWO

Source IDs S, M (Run 69), A, H, C, R68 and R69 and execution paths are expanded in CONNECTIONS.md. All entries belong to DRX-000123. No native controls declared.

**TWO-001 | One-shell reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** S M. Matched nodal lifts imply T(G)≥T(F), W1=2Σh, least echo attained with one peak per active gap and adjacent slopes paid by node masses.  
**Artifacts:** REPORT.md §TWO-001. outbox.jsonl  
**Priority:** highest

**TWO-002 | Interior minimizer**  
**Status:** Unconditional  
**Summary & key equation(s):** S. H=1 fixed h. Strict convexity in u. For (A,B,h)=(1/10,7/20,1/50), 0.390872819<u*<0.390872997. Boundary case 1/8,1/8,1/32 minimizes at 3/4.  
**Artifacts:** REPORT.md §TWO-002. interior.py interior.log derivative.py derivative.log scan.py scan.log  
**Priority:** high

**TWO-003 | Transport bound**  
**Status:** Unconditional  
**Summary & key equation(s):** S M. Sharp tangent constant C=½ min ∫wφ′ψ, with noisy nodal interpolation bound in report.  
**Artifacts:** REPORT.md §TWO-003. REPORT.md  
**Priority:** high

**TWO-004 | Deleting a mark**  
**Status:** Unconditional  
**Summary & key equation(s):** M. For k≥2 any omitted interior nodal mark allows an echo alias by splitting and pooling. Lone atom is maximal.  
**Artifacts:** REPORT.md §TWO-004. REPORT.md  
**Priority:** medium

**TWO-005 | Sharp echo plus mark count**  
**Status:** Unconditional  
**Summary & key equation(s):** S M. k≥2, b₀ occupied ends. k−b₀ when b₀≥1. For interior shells k−1 iff centroid design succeeds. Nondecreasing w sufficient by inverse area inequality.  
**Artifacts:** REPORT.md §TWO-005. outbox.jsonl  
**Priority:** highest

**TWO-006 | Counterexample ruler**  
**Status:** Unconditional  
**Summary & key equation(s):** S. For two equal 1/8 atoms at 2,3 a fixed positive density gives T″≥1/160−1/500 at the only candidate mark. Both marks needed.  
**Artifacts:** REPORT.md §TWO-006. REPORT.md  
**Priority:** highest

**TWO-007 | Envelope criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** S. Interior k−1 design iff F uniquely maximizes T over feasible envelopes of supporting lines.  
**Artifacts:** REPORT.md §TWO-007. REPORT.md  
**Priority:** high

**TWO-008 | Resolution tradeoff**  
**Status:** Unconditional  
**Summary & key equation(s):** S M. Exact centroids with nondecreasing w give W1≤C√δ and exponent ½ sharp by rotation.  
**Artifacts:** REPORT.md §TWO-008. REPORT.md  
**Priority:** highest

**TWO-009 | Uniform completion**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Half-packet, R>1. Uniform RP iff bounded d/b^(3/2), FF iff bounded d/b. RP exterior count bounded under fixed deadline.  
**Artifacts:** REPORT.md §TWO-009. outbox.jsonl  
**Priority:** highest

**TWO-010 | Sharp count law**  
**Status:** Unconditional  
**Summary & key equation(s):** H. R=11/10, τ=(20/11)asinh√6, K=log n/log(3/2)+O(1). Generalized in TWO-014.  
**Artifacts:** REPORT.md §TWO-010. rate.json rate.submitted.json rate.return.json TWO_PACKET_RATE COMPLETED EXACT_LOG_EXPRESSION, no control declared  
**Priority:** highest

**TWO-011 | Forward certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** H. SAMcalc 260 ternary places. n=10^100 gives 550≤K≤563, replaced for exact optimum by TWO-012. RP first >5.34×10^49.  
**Artifacts:** REPORT.md §TWO-011. packets.py packets.log  
**Priority:** high

**TWO-012 | Finite optima**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Under TWO-010, n=10^(4,6,12,30,100) gives K=(14,25,59,161,559), by predecessor caps and feasible grid chains.  
**Artifacts:** REPORT.md §TWO-012. frontier.py count.py count.log  
**Priority:** highest

**TWO-013 | Restricted greedy**  
**Status:** Unconditional  
**Summary & key equation(s):** H. TWO-010 for n≥11. Final predecessor offset <.029. Largest feasible predecessor greedy optimal by monotonicity below cap.  
**Artifacts:** REPORT.md §TWO-013. constants.py constants.log frontier.py  
**Priority:** high

**TWO-014 | Deadline transition**  
**Status:** Unconditional  
**Summary & key equation(s):** H. R>1. τ*=minimum terminal FF for b≤1−1/R. Below at most one exterior. Above or compatible interior equality K=log n/log ρ+O(1), ρ given in report.  
**Artifacts:** REPORT.md §TWO-014. REPORT.md  
**Priority:** highest

**TWO-015 | Critical radius ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Unique transition at R*∈(652341/262144,5218729/2097152) by covariance and certified integration.  
**Artifacts:** REPORT.md §TWO-015. transition.py transition.log  
**Priority:** highest

**TWO-016 | Reverse packing**  
**Status:** Unconditional  
**Summary & key equation(s):** H. All R>1,n. FF time increases q for fixed width. Minimum parallel time equals least terminal time. Pack inward with first remainder.  
**Artifacts:** REPORT.md §TWO-016. outbox.jsonl  
**Priority:** highest

**TWO-017 | First profitable merger**  
**Status:** Unconditional  
**Summary & key equation(s):** H. R=1000. Singleton optimal through 17882, merger improves at 17883. Continuous best b≈.00008067618255134658. Table in report.  
**Artifacts:** REPORT.md §TWO-017. fastest.py fastest.log crossover.py crossover.log  
**Priority:** highest

**TWO-018 | Grid and bracket trials**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** S. B=2/5 and 3/8 smallest sampled excess at left end. B=7/20 led to TWO-002. Last derivative interval spans zero, previous bracket retained.  
**Artifacts:** REPORT.md §TWO-002. scan.py scan.log inside.py inside.log derivative.log  
**Priority:** medium

**TWO-019 | Two lowering splits**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** M. Both split perturbations lower echo. Replace one by pooling as in TWO-004.  
**Artifacts:** REPORT.md §TWO-004. REPORT.md  
**Priority:** low

**TWO-020 | Precision and preview corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** H. n=10^100 interval division at scale 72 spans zero. TWO-011 scale 260 resolved. Truncated CLI preview replaced by durable JSON. No declared control.  
**Artifacts:** REPORT.md §TWO-011. scale72.py scale72.log scale72.replay rate.preview.txt rate.return.json  
**Priority:** medium

**TWO-021 | Global monotonicity fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** H. Largest feasible predecessor at .07727… exceeds final one. TWO-013 restricts to reachable states.  
**Artifacts:** REPORT.md §TWO-012. frontier.py frontier.log  
**Priority:** medium

**TWO-022 | Terminal-only shortcut fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** H. R=1000 earlier singleton fails at 10^9,10^12,10^16,10^20 despite best terminal. TWO-016 fixes by reverse packing.  
**Artifacts:** REPORT.md §TWO-017. fastest.py fastest.log  
**Priority:** high

**TWO-023 | Remaining tests**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** S H. Efficient envelope decision for arbitrary rulers, finite-cost implementation of continuously registered weights, implementation of physical preparations and spin feedback all remain open. No dynamics inferred from static echo.  
**Artifacts:** REPORT.md §TWO-007. REPORT.md  
**Priority:** medium

**TWO-024 | Fibonacci readout**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Fixed R>1, fair independent cuts. Either exact maximum or both have limiting entropy 2.79697281355070028 bits. Terminal singleton eventually gives exactly half of the compositions.  
**Artifacts:** REPORT.md §TWO-024. entropy.py entropy.log outbox.jsonl  
**Priority:** highest

**TWO-025 | Largest joint ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** H. R=1000 at n=48,2000,5000 the largest joint fiber is terminal singleton plus earlier FF ≤ terminal time. Exact masses by prefix sums.  
**Artifacts:** REPORT.md §TWO-025. fastest.py fibers.py fibers.log caps{48,2000,5000}_{1,2,3}.json  
**Priority:** highest

**TWO-026 | Finite entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** H. n=48 exact 276 joint observations, 2.006595912 bits. n=2000 bounded entropy 3.396499618. n=5000 3.400373588. Independent 48 CDF verification.  
**Artifacts:** REPORT.md §TWO-026. joint.py joint48.log joint.log table48.json table2000.json table5000.json joint48.json joint2000.json joint5000.json check48.py check48.log  
**Priority:** highest

**TWO-027 | Ten-to-one score**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Fixed packet size k and deficit j. FF contrast leading score k−10j, logarithmic and second-order corrections. Tied 11 and 1 reverse at C=(2 log11/(9π))^(2/3) on R=C n^(4/3).  
**Artifacts:** REPORT.md §TWO-027. tie.py tie.log fastest.py joint.py  
**Priority:** highest

**TWO-028 | Matched pair inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Every real exterior (q,b) uniquely determined by matched RP and FF at fixed R. Density ratio order and scaling derivatives imply FF increases along RP contours.  
**Artifacts:** REPORT.md §TWO-028. outbox.jsonl  
**Priority:** highest

**TWO-029 | Stable paired inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** H. At fixed R, absolute log q change bounded by 3 absolute log FF change plus 2 absolute log RP change.  
**Artifacts:** REPORT.md §TWO-029. outbox.jsonl  
**Priority:** highest

**TWO-030 | Sharp timing spacings**  
**Status:** Unconditional  
**Summary & key equation(s):** H. R=1000 at 48,2000,5000. nΔ=212.70471081328,1.84304509433,.83893487634. Adversarial sup error threshold Δ/2.  
**Artifacts:** REPORT.md §TWO-030. distances.py distances.log spacing.py spacing.log points{48,2000,5000}.json  
**Priority:** highest

**TWO-031 | Rational boundary law**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Fixed rational R>1, eventual closest exterior packets at first exterior q and two largest sizes. Δ∼(8√3/3)D₀/n. Extended by TWO-032.  
**Artifacts:** REPORT.md §TWO-031. outbox.jsonl  
**Priority:** high

**TWO-032 | All-real timing law**  
**Status:** Unconditional  
**Summary & key equation(s):** H. For every fixed R>1, same eventual minimizer, Δ∼max((8√3/3)D₀/n,2R√D₀/n²).  
**Artifacts:** REPORT.md §TWO-032. REPORT.md  
**Priority:** highest

**TWO-033 | Arithmetic control**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Pell n⁻³ and factorial faster-than-any-power subsequences. Choosing between n,n+1 restores Θ(n⁻²).  
**Artifacts:** REPORT.md §TWO-033. slips.py slips.log  
**Priority:** highest

**TWO-034 | Unit ruler for two interior shells**  
**Status:** Unconditional  
**Summary & key equation(s):** S M. H=1 always permits one centroid plus echo for k=2. Strict maximum via 297 positive coefficients.  
**Artifacts:** REPORT.md §TWO-034. signpoly.py signpoly.log  
**Priority:** highest

**TWO-035 | Three-shell unit-ruler obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** S. At 1,75,100 two marks fail. Coherent inverse rotation raises echo by 1.294049116…×10^−7 at h=.1. Three marks suffice.  
**Artifacts:** REPORT.md §TWO-035. curvature.py curvature.log plain.py plain.log witness.py witness.log  
**Priority:** highest

**TWO-036 | Both counts at every k≥3**  
**Status:** Unconditional  
**Summary & key equation(s):** S. Extend TWO-035 by small atoms below 1. For any w sufficient small mass restores centroid uniqueness if c₂ ML(2K²+1)<c₀.  
**Artifacts:** REPORT.md §TWO-036. REPORT.md  
**Priority:** highest

**TWO-037 | Coefficient search correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** S. Weak bounds leave mixed coefficients. Early nonunit-d polynomial omitted denominator factor. Corrected expansion and bounded interpolation in TWO-034.  
**Artifacts:** REPORT.md §TWO-034. initial_poly.py initial_poly.log signpoly.py signpoly.log  
**Priority:** medium

**TWO-038 | Three-angle scalar**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Unknown positive ruler. Continuous tangent weighting of direct α<γ<β gives S≥0 with equality iff identical lift.  
**Artifacts:** REPORT.md §TWO-038. angular.py angular.log  
**Priority:** highest

**TWO-039 | Sharp split exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Common positive bounds and crossing margin. W1≤C S^(1/3), sharp by splitting. At ε=2^-20 S≈1.45946×10^-24.  
**Artifacts:** REPORT.md §TWO-039. angular.py angular.log  
**Priority:** highest

**TWO-040 | Ordinary finite annuli fail**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. No finite set of direct angular and radial cell totals identifies a split under freely varying positive ruler without interior clocks. Local Gram correction.  
**Artifacts:** REPORT.md §TWO-040. REPORT.md  
**Priority:** high

**TWO-041 | One total channel minimum**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. For k≥2 interior shells, one continuous linear total requires three impacts. One full angular trace can be matched by varying ruler.  
**Artifacts:** REPORT.md §TWO-041. REPORT.md  
**Priority:** highest

**TWO-042 | Analytic contrast count**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Two angular channels and analytic multipliers need exactly 2k−1 outputs. Initial 2k−2 continuous upper superseded as optimum by TWO-043.  
**Artifacts:** REPORT.md §TWO-042. outbox.jsonl  
**Priority:** high

**TWO-043 | Sharp continuous linear totals**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. With two impacts arbitrary continuous fixed linear weights and unknown ruler, exactly 2 ceil(k/2) totals for k≥2 interior. Interim k+1 bank superseded for even k.  
**Artifacts:** REPORT.md §TWO-043. outbox.jsonl  
**Priority:** highest

**TWO-044 | Endpoint variant**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. At least one bracket atom, k≥3, exactly k totals. k=2 one end two totals, both ends one.  
**Artifacts:** REPORT.md §TWO-044. REPORT.md  
**Priority:** high

**TWO-045 | Global minimax angular bank**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Under ℓ¹≤1 normalized linear density gain, reference-null tangent, fixed [L,U], optimum lower quadratic score over any finite bank attained at three impacts, worst at L,L.  
**Artifacts:** REPORT.md §TWO-045. design.py design.log  
**Priority:** highest

**TWO-046 | Optimal impact locations**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Wide optimum E=1/16, normalized positions (√5±1)/4 and 1. Narrow cubic. Ratios 1.00010001 and 10.05360665 vs equally spaced squared impacts.  
**Artifacts:** REPORT.md §TWO-046. design.py design.log  
**Priority:** highest

**TWO-047 | Angular grid upper**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Two cumulative impacts, uniform mesh h, positive C^r rulers with bounded norm and crossing margin. W1≤C(h^(1+r/2)+√δ).  
**Artifacts:** REPORT.md §TWO-047. REPORT.md  
**Priority:** highest

**TWO-048 | Sharp grid obstructions**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Split at regular interior atom by ηh^(1+r/2) hidden by scaled ruler bumps for every fixed finite impact set. Split by c√δ needs no ruler changes.  
**Artifacts:** REPORT.md §TWO-048. REPORT.md  
**Priority:** highest

**TWO-049 | Grid witness**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. 36 interval solves with r=0,1,2 at h=2^−k.   
**Artifacts:** REPORT.md §TWO-049. mesh.py mesh.log  
**Priority:** high

**TWO-050 | Targeted marks**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Use O(k) paired increments separated √δ near support and midpoint marks for W1=O(√δ).  
**Artifacts:** REPORT.md §TWO-050. REPORT.md  
**Priority:** high

**TWO-051 | Stable count**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Two impacts with k≥2 interior sites, square-root stability iff ≥2k−1 continuous linear totals for every bounded ruler class.  
**Artifacts:** REPORT.md §TWO-051. outbox.jsonl  
**Priority:** highest

**TWO-052 | Withdrawn plain-extra-total argument**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** S A. Zero profile limits on selected gaps do not fix neighboring endpoint lower bounds. Replaced by TWO-051 and TWO-053.  
**Artifacts:** REPORT.md §TWO-052. attempts/withdrawn_stability.md outbox.jsonl  
**Priority:** medium

**TWO-053 | Two-impact accuracy law**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. For 2ceil(k/2)≤m<2k−1, continuous linear weights with concave modulus ω have optimal ambiguity inverse of t²ω(t).  
**Artifacts:** REPORT.md §TWO-053. outbox.jsonl  
**Priority:** highest

**TWO-054 | Multi-impact accuracy law**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Any fixed finite ≥3 impacts. Sharp transitions from cube-root to inverse of t²ω(t) at m₀=2floor((k−1)/2)+1, then square-root at 2k−1.  
**Artifacts:** REPORT.md §TWO-054. outbox.jsonl  
**Priority:** highest

**TWO-055 | Lean sign theorem and angular algebra**  
**Status:** Unconditional  
**Summary & key equation(s):** S A. Lean 4.37.1 verified centered_sign given moment identities and interval bounds, plus tangent_factor and triple_bound. Earlier failed tactics corrected.  
**Artifacts:** REPORT.md §TWO-055. Center.lean Center.log center.tail center.sh Algebra.lean Algebra.log Sign.lean Sign.log attempts/Algebra.lean attempts/Algebra.log attempts/Center1.log attempts/center1.tail LEAN_INDEX.md  
**Priority:** high

**TWO-056 | Inner versus outer source**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 A. Fixed Run 69 inner display, arbitrary positive outer ruler. Cell wedge characterization from optical extrema. Origin convention fixed or free.  
**Artifacts:** REPORT.md §TWO-056. wedge.py wedge.log CONNECTIONS.md  
**Priority:** highest

**TWO-057 | Sharp cumulative error**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 A. Original angular readings. Fixed infimum .00022354405399282313; free .00011445902425041226. Matching dual and primal.  
**Artifacts:** REPORT.md §TWO-057. dual.py dual.log polygon.py polygon.log errorsTrue_1.json errorsFalse_1.json  
**Priority:** highest

**TWO-058 | Indispensable marks**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 A. First 127 positions preserve full threshold. All 126 noninitial marks necessary at fixed origin, all 127 for free offsets. 253 witnesses.  
**Artifacts:** REPORT.md §TWO-058. subset.py omit.py omit.log omission/True_1.json through omission/True_126.json and omission/False_0.json through omission/False_126.json verify_omissions.py verify_omissions.log  
**Priority:** highest

**TWO-059 | Optimal small subsets**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 A. Free offsets. Best two (60,64), best three (58,61,64), over 18528 and 1179616 choices. Ratio costs 3.48965734e−6 and 6.57929467e−6.  
**Artifacts:** REPORT.md §TWO-059. wedge.py wedge.log triple.py triple.log  
**Priority:** high

**TWO-060 | Middle channel null**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 A. Middle launch does not improve either full margin or indispensable prefix. Same impact 5/2 serves a different purpose in Run 69.  
**Artifacts:** REPORT.md §TWO-060. middle.py middle.log omit_middle.py omit_middle.log  
**Priority:** high

**TWO-061 | Continuum launch null**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 A. Even all squared impacts [1,4] on 193 positions give the same infima as endpoints with unrounded inner data. Adjust free offsets by −.00006θ(1−θ).  
**Artifacts:** REPORT.md §TWO-061. sweep.py sweep.log  
**Priority:** highest

**TWO-062 | 384 independent increments**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 A. Degree 40 series encloses every unrounded endpoint increment inside retained intervals and centers within 5e−13.  
**Artifacts:** REPORT.md §TWO-062. seriescheck.py seriescheck.log  
**Priority:** high

**TWO-063 | Receiver implementation corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** R68 R69 A. First wedge max returned floating zero; corrected rational operand. Incorrect sign solving x corrected in TWO-057. No native control declared.  
**Artifacts:** REPORT.md §TWO-059. attempts/wedge_float.py attempts/wedge_float.log attempts/dual_sign.py attempts/dual_sign.log  
**Priority:** medium

**TWO-064 | Free origin interpolation failed**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** R68 R69 A. Linear interpolation alone breached upper slack at mark 119 near θ=0. Corrected in TWO-061 by quadratic origin term.  
**Artifacts:** REPORT.md §TWO-061. attempts/sweep_zero.py attempts/sweep_zero.log sweep.py sweep.log  
**Priority:** high

**TWO-065 | Lean cumulative bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** R69 A. Interval count n+1, separate origin bound e. Wedge inequalities and nonnegative weights imply two-component absolute charge bound. Also chord-defect identity.  
**Artifacts:** REPORT.md §TWO-065. Dual.lean Dual.log attempts/Dual.lean attempts/Dual.log  
**Priority:** high

**TWO-066 | Bounded ruler limit**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69. For the two nominal channels, 0<G≤C gives error E+K/C+o(1/C) with K=.00006970345907644 fixed or .00003525546411482 free.  
**Artifacts:** REPORT.md §TWO-066. cap.py cap.log  
**Priority:** highest

**TWO-067 | Full-lift limit**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69. C=1 fixed discrepancy .00081368326961554 at rounded index 174. Exact profile plateau from 128, .00081368326914023. Free offsets halve.  
**Artifacts:** REPORT.md §TWO-067. full_lift.py full_lift.log  
**Priority:** high

**TWO-068 | Factored count verification**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Independent RP threshold sweep with 9 active FF endpoint positions reproduces all saved n=2000,5000 bounded joint frequencies.  
**Artifacts:** REPORT.md §TWO-068. factor_check.py factor_check.log joint2000.json joint5000.json table2000.json table5000.json  
**Priority:** high

**TWO-069 | Optimal local reads**  
**Status:** Unconditional  
**Summary & key equation(s):** H. Fair cuts, fixed R>1. Exact clock saves limiting 11/4 adaptive or 19/8 fixed-after-clock original cut queries on average. Worst n−2 eventually. Endpoint first saves A_(l−2)A_(r−2) aggregate vs interior.  
**Artifacts:** REPORT.md §TWO-069. queries.py queries.log  
**Priority:** highest

**TWO-070 | Path query Lean check**  
**Status:** Unconditional  
**Summary & key equation(s):** H TWO-069. Integer recurrences imply exact excess A_(l−2)A_(r−2) for all l,r≥0 and strict penalty for l,r≥1. Earlier index mismatches fixed by normalizing shifted sums and recurrences.  
**Artifacts:** REPORT.md §TWO-070. Path.lean Path.log attempts/Path.lean attempts/Path.log attempts/Path2.lean attempts/Path2.log  
**Priority:** high

**TWO-071 | Bounded single launch**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 TWO-061/067. Unrounded actual profiles, squared impact 4 alone equal to full continuum in minimax error through C₀=1.00179034912558226816… via clipped cell ratios. 32 switches. Fixed and free costs related by factor two here.  
**Artifacts:** REPORT.md §TWO-071. lowcap.py lowcap.log cap_transition.py cap_transition.log  
**Priority:** highest

**TWO-072 | End of single-launch sufficiency**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 TWO-071. Each critical cap in [C₀,1.00179043086025640271] via decreasing dual prices for removed channel 4. Strict loss above threshold.  
**Artifacts:** REPORT.md §TWO-072. cap_transition.py cap_transition.log  
**Priority:** highest

**TWO-073 | Prefix price correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-072. Suffix price .771… fails to price free prefix removals, replaced by .87038… in TWO-072. Crossing calculation unchanged.  
**Artifacts:** REPORT.md §TWO-072. attempts/cap_transition.py attempts/cap_transition.log cap_transition.py cap_transition.log  
**Priority:** medium

**TWO-074 | Four cap thresholds coincide**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 TWO-071/072. At equality the forced saturated prefix gives both endpoint signs. All intervals controlled by derivative blocks or late-start absolute bounds. Single critical cap for two or continuum launches and both offsets.  
**Artifacts:** REPORT.md §TWO-074. equal_threshold.py equal_threshold.log  
**Priority:** highest

**TWO-075 | Sharp common cap**  
**Status:** Unconditional  
**Summary & key equation(s):** R68 R69 TWO-074. C* in [1.0017903613097117767260,1.0017903613097117767262] via changing removal side across cell 118, dual price inequalities. Unrounded D there .00030376544613557226…  
**Artifacts:** REPORT.md §TWO-075. shadow.py shadow.log balance.py balance.log threshold.py threshold.log  
**Priority:** highest

**TWO-076 | Derivative and width attempts**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-074/075. Single coarse derivative estimate negative on some suffixes. Retain optical derivative factor and use 16 blocks. Floating width rejected at 1e−19, corrected twice before strict enclosure.  
**Artifacts:** REPORT.md §TWO-075. equal_threshold.py equal_threshold.log attempts/threshold.py attempts/threshold.log threshold.py threshold.log  
**Priority:** medium

**TWO-077 | Lean cap obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-075. Pointwise linear-price minimization plus decreasing-weight finite obstruction. Both checks accepted.  
**Artifacts:** REPORT.md §TWO-077. Cap.lean Cap.log  
**Priority:** high

**TWO-078 | Query cost observation order**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-069 C. Sum of a nonzero degree r polynomial in endpoint-policy queries over all admissible length m paths has minimal order and Hankel rank 2r+2 by generating-function poles. observe ranks through r=6 are 2 to 14 in steps of 2. Zero readout rank zero.  
**Artifacts:** REPORT.md §TWO-078. path_observe.py path_observe.log  
**Priority:** high

**TWO-079 | Full query saving law**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-024/069/078. Fair cuts and fixed R>1. Limiting PGF y/2+y³/8+3y⁴/[8(2−y)] via substitution in query enumerator. All fixed moments converge.  
**Artifacts:** REPORT.md §TWO-079. REPORT.md  
**Priority:** highest

**TWO-080 | Closing replay**  
**Status:** Unconditional  
**Summary & key equation(s):** C H R68 R69. Ten direct outputs matched, excluding elapsed seconds for factor_check. Four Lean entry points reaccepted with identical axiom reports. Replays verify numerical outputs and formal statements only.  
**Artifacts:** REPORT.md §TWO-080. replay.sh replay.log replay/ reconcile.py reconcile.log  
**Priority:** medium

**TWO-081 | Normalization correction**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-045/046. Earlier H used x_i instead of x_i³ in the denominator. Corrected via X_i−X_j=u(s_i−s_j)X_iX_j in TWO-045. E and numerical scores unchanged. 1140 rational triples checked.  
**Artifacts:** REPORT.md §TWO-081. normalize_check.py normalize_check.log design.py design.log  
**Priority:** high

**TWO-082 | Common scale in paired timing**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-028/031. The limit of V²/P includes the common 1/R factor from q. Earlier expression was for V²/(qP). Strict increase and distance result unchanged.  
**Artifacts:** REPORT.md §TWO-082. REPORT.md  
**Priority:** medium

