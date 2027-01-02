**R-THREE-001 | ONE-87 Lower bounds and exact word count**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Independent jump windows force binary branching even for K>2. Tick t cuts t segments plus one crossing per reduced d≤t not dividing t per numerator.  
**Artifacts:** REVIEW.tsv row 1. Parent RESULTS_INDEX.md:493 REPORT.md:1071-1081. Divisor sum of phi cancels t. Summing increments gives stated cubic count with factor two for initial bit. N=2 gives four. clocks/blind_check.txt confirms N=17 normalized 498 maxima 14,15,12,10 for K=2,3,7,61. SAMcalc 3.1, same-name .py scripts.  
**Priority:** high

**R-THREE-002 | ONE-88 Period from a single bend**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For consecutive floors N≥2 positive interior width vanishes at ends so bends. Reduced bend p/q ties indices separated by multiple of q hence a full residue cycle and adjacent tied pair q apart.  
**Artifacts:** REVIEW.tsv row 2. Parent RESULTS_INDEX.md:499 REPORT.md:1083-1088. At minimum remainder the first and last k<q displacements over this pair are floor and ceiling of kp/q, distinct by reduction. Maximum swaps them. Thus shortest period q fixes p by its block sum, excludes smaller denominator and lower contact realizes q. q=1 vacuous.  
**Priority:** high

**R-THREE-003 | ONE-89 Exact width triangle and compression**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 88 gives width 1/q by complete residues. One-sided derivatives D and −E give horizontal legs 1/(qD),1/(qE).  
**Artifacts:** REVIEW.tsv row 3. Parent RESULTS_INDEX.md:505 REPORT.md:1089-1103. Half height times total base gives area. Multiply denominator by K for physical replay. clocks/blind.jsonl and period.txt reproduce trillion K=2 replay p=609345887281,c=13,q=689611610680 and all small endpoint pairs. SAMcalc 3.1, same-name .py scripts.  
**Priority:** high

**R-THREE-004 | ONE-90 Minimum physical replay via two bases**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 89 cones use positive lower coefficient and nonnegative others. Subtract V from W and expand determinant along unit intercept to obtain ±1.  
**Artifacts:** REVIEW.tsv row 4. Parent RESULTS_INDEX.md:511 REPORT.md:1104-1115. Integral inverse fixes coefficients mod K for each denominator class. Positive ray heights minimize independently at least legal residues. Adjacent increments occupy two consecutive integers hence unique orientation modulo K≥3 for nonconstant differences, constant differences affine. K=2 try both signs.  
**Priority:** high

**R-THREE-005 | ONE-91 All compatible clocks by exact modulus**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 90 with second outer coefficient positive partitions central seam once. Tick 0 and 1 fix lift representative. Binary reflection subtracts residue from m−gcd(m,2), preserving allowed range.  
**Artifacts:** REVIEW.tsv row 5. Parent RESULTS_INDEX.md:517 REPORT.md:1116-1125. Opposite lifts coincide iff affine by subtracting whole turns. Independent K steps cost Q,Q,H so fixing outer step j leaves choose(L_j+2,2) pairs even at L=0. Quadratic floor sum follows.  
**Priority:** high

**R-THREE-006 | ONE-93 First time forcing the future**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 91 nested candidate sets stabilize by 2M since v shift preserves a whole u cycle.  
**Artifacts:** REVIEW.tsv row 6. Parent RESULTS_INDEX.md:529 REPORT.md:1142-1157. Indeed u+v−gcd(u,v) suffices by residue cycles when gcd=1 dropping last edge closes cycle automatically, generally one edge per class. clocks/identify.txt matches all 15 including K=7 length 812078021371, 1 survivor from 4. identify_check.txt exhaustive M=2..8. SAMcalc 3.1, same-name .py scripts.  
**Priority:** high

**R-THREE-007 | ONE-95 First departure from shortest-period continuation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 90 left determinant gives integer n=(t−i−Dr)/q. Downward crossing needs γn>β+(α+β)r. Right uses complementary remainder and ≥α+(α+β)(q−1−r).  
**Artifacts:** REVIEW.tsv row 7. Parent RESULTS_INDEX.md:541 REPORT.md:1171-1188. Minimize t=i+qn+Dr at r=0, n=floor(β/γ)+1. Right minimum at complementary zero and ceil(α/γ). Overshoot ≤γ below total height, opposite crossing excluded by endpoint order. γ=0 fixed. q=1 simultaneous opportunities.  
**Priority:** high

**R-THREE-008 | ONE-96 Ray updates for later observations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 95 survival subtracts lγ from β or rγ from α preserving weak and strict inequalities respectively.  
**Artifacts:** REVIEW.tsv row 8. Parent RESULTS_INDEX.md:1363 REPORT.md:1189-1195. Left change leaves αV+(γ−β)X+β(W+X), split minimum of first two positive coefficients into V+X. Right leaves α(V+X)+βW+(γ−α)X, split last two into W+X. Zero residual legal. Binary affine sign ambiguity remains.  
**Priority:** high

**R-THREE-009 | ONE-92 Unique source at seven bins**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 91 applied to fibers.jsonl each retained base with j outer steps gives triangular multiplicity.  
**Artifacts:** REVIEW.tsv row 9. Parent RESULTS_INDEX.md:523 REPORT.md:1126-1141. proof.py and proof.txt independently sum through M yielding 28,71,7,1,1. clocks/physical.jsonl and fibers.jsonl regenerated from blind.jsonl. physical_check.txt and fibers_check.txt match 26822 records through modulus 21. SAMcalc 3.1, same-name .py scripts.  
**Priority:** high

**R-THREE-010 | ONE-94 Four clocks and a deciding tick**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Split each pair at its real crossing so lifted floor differences have one sign. Zero interval sum implies every difference zero.  
**Artifacts:** REVIEW.tsv row 10. Parent RESULTS_INDEX.md:535 REPORT.md:1158-1170. proof.py and proof.txt SAMcalc 3.1 from identify_check.txt: all agree before t=812078021370 then 3,3,3,4. clocks/identify_check.txt confirms 24 queries via centered.plan (ONE-83 REPORT.md:1023-1031, fourfold extrapolation error ±3 unique modulo seven) and enumerates both cones at previous length. Exhaustive freeze sweep M=2..8. SAMcalc 3.1, same-name .py scripts.  
**Priority:** high

**R-THREE-011 | ONE-346 One million rate bins from exact probability data**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 327 uniform scale and exact forward equality plus elementwise recovery at p=1000003. Inspected parent 30 products, four iterations per channel, historical times and RSS.  
**Artifacts:** REVIEW.tsv row 11. Parent RESULTS_INDEX.md:19 REPORT.md:4343-4348 million.py:1-4 million.txt:1-2. heads.py heads.txt direct T=488002207 and all four leading measurements match. Full replay/million.py session ended without output in replay/million.txt. Completed SAMcalc 3.1 replay in replay/million_full.txt confirms exact equality, steps [4,4], 30 calls, peak 446552 KiB.  
**Priority:** highest

**R-THREE-012 | ONE-234 Exact adaptive binary cost**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 233 gives ceiling log depths 2L−1 unrestricted and 2L−2 odd for L≥2. First dyadic flip identifies m. Inverse probe residual 1/P+z/H<1 so parity isolates next bit.  
**Artifacts:** REVIEW.tsv row 12. Parent RESULTS_INDEX.md:43 REPORT.md:2871-2884. Threshold time flips iff z≥d. Cost L−l+1+2l−2≤2L−1. Short periods ≤L+1. L=1 costs 2 or 1. replay/ring_probe.txt.  
**Priority:** highest

**R-THREE-013 | ONE-235 One displaced fixed reading**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Adjacent unit-step phases demand every residue mod N. Odd halves complement and even repeat, hence masked intersection iff XOR attainable.  
**Artifacts:** REVIEW.tsv row 13. Parent RESULTS_INDEX.md:49 REPORT.md:2885-2922. mask.py mask.txt exhaust L≤4 then missing mask 2. Stride M/32 preserves parity and drops phase remainder, so displace that time by N. Small rings add parity probe.  
**Priority:** highest

**R-THREE-014 | ONE-229 Twelve floor moment calls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 226 permutes residual y since primitive. Per sign use y=B+Kx and expand D r−r² for r=px+q−D floor((px+q)/D), total degree two. Three pairs four terms.  
**Artifacts:** REVIEW.tsv row 14. Parent RESULTS_INDEX.md:55 REPORT.md:2804-2815 fast_carry.py:7-40. If g=gcd(f,M) divides m all phase gates aligned on reduced grid, rate multiplicity g and phase multiplicity g. triples.py last loops independently compare 1706 point errors and 2228 counts to 230, including d=1. triples.txt huge result.  
**Priority:** highest

**R-THREE-015 | ONE-345 Sharp single-tick trial cost**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 344 unitary coordinate variance O(N/M) times inverse square sum divided by N. For M<N⁶ uniform estimate gives constant upper.  
**Artifacts:** REVIEW.tsv row 15. Parent RESULTS_INDEX.md:79 REPORT.md:4337-4342. Opposite cosines at frequency two amplitude c min(1,N³/√M) give integrated separation squared Θ(amplitude²), conditional Bernoulli KL O(amplitude²/N⁶) since p in [1/4,3/4]. Chain rule bounds adaptive KL by small constant. Complement symmetry leaves only equality.  
**Priority:** highest

**R-THREE-016 | ONE-342 Optimal pair span**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At k=2^j folded D=N/k heights average over congruent bins. Centered triangular second difference impulses at zero and antipode, split odd antipode equally. Peak averaging correction adds 2sin²(θ/2) in D² scaling.  
**Artifacts:** REVIEW.tsv row 16. Parent RESULTS_INDEX.md:85 REPORT.md:4296-4314. Odd multiplier −4+4(−1)^r cos(θ/2)+2sin²(θ/2) vanishes only at DC. Even D reads odd modes. D/2 rows each plus b−1 telescope to N−1. Odd harmonics cannot reach 2^a (or N/2 if pure dyadic) below stated span. replay/short_pairs.txt.  
**Priority:** highest

**R-THREE-017 | ONE-329 Twenty-trit rate measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 313 cosine alias tail π²/8−1 and inverse sinc≤π/2 give weight error π³/[144(2−π²/8)]<.282. Moving one unit makes midpoint ambiguous at 1/(2T).  
**Artifacts:** REVIEW.tsv row 17. Parent RESULTS_INDEX.md:109 REPORT.md:4133-4148 noisy_prime.py:5-46. 326 inverse noise ≤1/(18·.12√2)<.328 plus .022 rounding and .1 transient <.5. 1.5/Q≤1/(36T). replay/noisy_prime.txt 20 trits Q=3486784401 T=31982729 calls 28 local 10.5818s.  
**Priority:** highest

**R-THREE-018 | ONE-281 Exact coincidence at every order**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 276 row/column inclusion-exclusion for s≥3. Disjoint leading s(s−1)A^(s−2)fg doubled. Same-side adds 2s A^(s−1)h to corresponding f² term. q=1 merged gives 2s+s(s−1), binary multiply by 2^(1−s).  
**Artifacts:** REVIEW.tsv row 18. Parent RESULTS_INDEX.md:133 REPORT.md:3504-3522. Relative q/n errors summable since r≥4. For two nonconstant endpoint columns a differing pair in first either differs in both or comparison with a third yields one. Thus large q bounded by 278 pair estimate times O(n^(2−s)) after scaling. duration.md mean.  
**Priority:** highest

**R-THREE-019 | ONE-278 Arithmetic of exact durations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 277 scaled n⁴ divisor errors O(τ(m)/m) plus harmonic edge m=2q. Coprime main 4Ah+4f² gives 5/q². Large q cancellation replaces f−h by 1/[2q(D+q)(D+2q)].  
**Artifacts:** REVIEW.tsv row 19. Parent RESULTS_INDEX.md:145 REPORT.md:3451-3475 exact_run.py:1-end. Tail O(sum 1/(mD)+1/m) vanishes. Divisor Euler factor telescopes to 1+1/p−p^(−a−1). q=1 total 6 or 3 yields binary −3. replay/exact_run.txt all 183 comparisons plus long cases. See duration.md for mean.  
**Priority:** highest

**R-THREE-020 | ONE-347 Standalone pair and packed demonstrations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 96-trit verified solve width <10^−30 compared to minimum spacing 10^−6 at denominators ≤1000. Packed uses 327 and materialized factors.  
**Artifacts:** REVIEW.tsv row 20. Parent RESULTS_INDEX.md:271 REPORT.md:4349-4482 read_rate.py:1-end read_packed.py:1-end. replay/read_rate.txt gives odd quarters 1 through 7. replay/read_packed.txt p=257 total 125349 steps 3,3 products 24. Both standalone original 3.1.  
**Priority:** highest

**R-THREE-021 | ONE-135 Last collisions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Distinct phases from zero imply divergent least periods. Strict width forces determinant one for 2K≥M(M−1). Integer between scaled endpoints for s=mn−K decomposes uniquely since s<mn.  
**Artifacts:** REVIEW.tsv row 21. Parent RESULTS_INDEX.md:679 REPORT.md:1758-1772. Strict side requires corresponding positive coefficient. Both positive give ±v around zero, otherwise only one, no finite path repeats. Maximizing mn−min(m,n) and mn−m−n at M,M−1 works from M=3 and 5 respectively. At M=2 only L=1.  
**Priority:** high

**R-THREE-022 | ONE-136 Last bin count for arbitrary fixed reading budget**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For M≥4d² candidate >H/(d+1) by H>d(d+1)(2M−1). Signed offsets below d+1 span ≥2d−1 steps, forcing unit step and coprimality unless already periodic.  
**Artifacts:** REVIEW.tsv row 22. Parent RESULTS_INDEX.md:685 REPORT.md:1773-1795. Interior Farey gaps cost ≥2(d−1) denominator product, d=2 none. Edge forces dB+e≤m. B<A loses since d(A−1)+e>A. At A saving ≤d−1 cannot offset losing A. Determinant-one multiples −d through d−1 avoid upper equality on positive side, include +d if odd.  
**Priority:** high

**R-THREE-023 | ONE-138 Exact sensor design for every budget**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For 4≤t<M maximize floor((m−e)/d)n−m over coprime grids ≥t. 136 construction works since c=1 and maximizing K≥M+1. 139 handles M≤65.  
**Artifacts:** REVIEW.tsv row 23. Parent RESULTS_INDEX.md:691 REPORT.md:1798-1847. gaps.md reconstructs 140–142 unit and parity exclusions. At M=18,t=14 pair 14,17 gives 34−14=20 rather than 19.  
**Priority:** high

**R-THREE-024 | ONE-221 Three labels at arbitrary separation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Continuous uniform rate survives gcd multiplication, translation shears phase. Given first two phases the a rate lifts permute last choices since gcd(a,c)=1. Reflect negative term to sum widths a,b,c.  
**Artifacts:** REVIEW.tsv row 24. Parent RESULTS_INDEX.md:871 REPORT.md:2711-2724. At c−abs(z)≤c joint upper violations have zero volume. Differentiate simplex terms and divide by abc K². Evenness removes contrast sign, split at zero for six square sums. triples.py law.  
**Priority:** high

**R-THREE-025 | ONE-222 Sharp triple list size**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 221 second differences give (1+X)[a][b][c] up to shift. If K divides a width its folded vector is flat. Else test common p at primitive k root with K=k p^e.  
**Artifacts:** REVIEW.tsv row 25. Parent RESULTS_INDEX.md:877 REPORT.md:2725-2739. For k>1 only one width can vanish, multiplicity ≤p^(e−1) or zero when e=0. Extra root −1 needs k=2 and odd p,e≥1, insufficient. At k=1 divide out simple root per width, total ≤p^(e−1). Hence primitive. All contrasts attained by Bezout, so denominator is minimal.  
**Priority:** high

**R-THREE-026 | ONE-225 Sparse grid error period**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At rate mesh 1/m phase endpoints align so count equals m times length. Length is continuous piecewise affine with collision denominators dividing differences.  
**Artifacts:** REVIEW.tsv row 26. Parent RESULTS_INDEX.md:883 REPORT.md:2752-2765. Mesh cell hinge triangle area Jθ(1−θ)/(2m²) times m² gives count error. θ=0 contributes zero, reflection preserves product, difference lcm preserves every residue.  
**Priority:** high

**R-THREE-027 | ONE-227 Doubling breaks exactness**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 222 forces 6800=2^4·5²·17 dividing m² hence 340 divides m. 225 gives period 3400.  
**Artifacts:** REVIEW.tsv row 27. Parent RESULTS_INDEX.md:889 REPORT.md:2780-2793. triples.py measure compares all contrast representatives for ten multiples. triples.txt exact at r=1,9,10 only. 2040 gives −8 on 000, independently replayed in replay/boxes.txt. No control_outcome returned.  
**Priority:** high

**R-THREE-028 | ONE-230 Three-gate count for any ring**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Translate initial phase, effective step mesh g with multiplicity g. 221 box inclusion-exclusion gives eight sums. Crossing velocity difference d gives jump −dσσ′w. Product jump equals sum of individual jumps times opposite averages, giving half at triple contacts.  
**Artifacts:** REVIEW.tsv row 28. Parent RESULTS_INDEX.md:895 REPORT.md:2816-2842 any_grid.py:20-74. 225 mesh g multiplies by g² yielding −σσ′w r(dg−r)/(2d). Invert B mod d to enumerate third hits consecutively since dg divides Md. 229 quadratic expansion per endpoint pair. Full gate repeated endpoints sum to one, d=1 unique residue. replay/boxes.txt.  
**Priority:** high

**R-THREE-029 | ONE-232 Reconstruct by arbitrary rank**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 230 bisect gates in lex order retaining valid residual rank. Bezout gives fU=t mod M.  
**Artifacts:** REVIEW.tsv row 29. Parent RESULTS_INDEX.md:901 REPORT.md:2847-2855 unrank_box.py:5-end. Positive count ensures compatibility. g lifts sorted by M/g preserve all sites after phase reset. M=1 one rank. replay/unrank_box.txt confirms 236 plus three large.  
**Priority:** high

**R-THREE-030 | ONE-233 All binary ring records**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Discard phase remainder below step gcd since bins aligned. Odd reduced step flips at half period excluding all proper divisors.  
**Artifacts:** REVIEW.tsv row 30. Parent RESULTS_INDEX.md:907 REPORT.md:2859-2869. Reflection pairs starts within bins for m≥4. Decoder 234 independent of count ensures uniqueness. Sum m²/4 over periods plus four constant or alternating gives (4^L+8)/3.  
**Priority:** high

**R-THREE-031 | ONE-238 Exact two-batch construction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 235 yields coarse state. Dyadic times flip next bit, possible cuts distinct even by valuation. Each rate feasible on interval by intersection. B runs cost k−B internal probes.  
**Artifacts:** REVIEW.tsv row 31. Parent RESULTS_INDEX.md:913 REPORT.md:2937-2958. Lowest differing P forces switch. N/P+k displaces it by common nonzero multiple of k preserving flip since 2N divides kP. B−1 separators. All odd cuts retained, masking top bit across them forces crossing intervening even cut for k≥4.  
**Priority:** high

**R-THREE-032 | ONE-239 Two-batch sharpness**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 237 gives deviations ≤h+sqrt(kh)<k/4. Slack kh permits ≤4h short gaps thus ≤10h² close pairs. Odd dilation brings cross pairs close with probability ≥1/k leaving ≤20kh²/(k+s)≤27h² outsiders.  
**Artifacts:** REVIEW.tsv row 32. Parent RESULTS_INDEX.md:919 REPORT.md:2959-2974. Missing grid site isolated with probability ≥1−54h²/k>0 from h=14. Full grid forces s,t≥0. Averaging retains >k/4 rates for ≤2^s strings. Two cannot share odd cuts by invertibility so union ≥3k/2−1 exceeds budget.  
**Priority:** high

**R-THREE-033 | ONE-241 Optimal total with forty batches**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Time scale N/n preserves coarse canonical start. k divides 2n so 238 cuts agree and shifted displacement common mod 2nk.  
**Artifacts:** REVIEW.tsv row 33. Parent RESULTS_INDEX.md:925 REPORT.md:2983-2993. Extras scheduled one batch early. k+(r−1)(k+h−2) gives 4r=2L−2 at k=4 by 234. Even start n=2 retains divisibility.  
**Priority:** high

**R-THREE-034 | ONE-243 Three-batch complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 237 log concavity gives O(sqrt(kh)) deviations and O(hk²) slack. 239 dilation forces grid. Averaging then 244 retains Ω(k²/2^s) rates. Widths n,l require A=ceil(k²/(l+1))−1 active cuts.  
**Artifacts:** REVIEW.tsv row 34. Parent RESULTS_INDEX.md:931 REPORT.md:2999-3036. Common gap ≥k²/(n+1) forces distinct transcripts by odd cut union. Ordered dyadic P_i divide later ones so active prefix depends only on lift parity. Sum 2^(n−i+1) for i≥A gives ≤2^(n−A+2), AM-GM yields 3k+2h−O(1), matched by 241.  
**Priority:** high

**R-THREE-035 | ONE-244 Geometric obstruction to sharing probes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 243 common active times k+o(k). Rows proportional mod N give d-minors divisible by N^(d−1). Cube permits ≤6 tetrahedra so coplanar. Collinear slopes near ±1 separated by k/gcd(differences)≥1−o(1).  
**Artifacts:** REVIEW.tsv row 35. Parent RESULTS_INDEX.md:937 REPORT.md:3037-3056. Projection Ω(k) triangles area ≥N/2 forces diameter-height Ω(k⁴). Cramer slopes bounded, denominator ≤area times two divided by Ω(k)N. Equal slopes imply times congruent mod N/gcd(N,ΔU)≤(1+o(1))k by cut spacing. Dyadic rounding forces rates equal mod k².  
**Priority:** high

**R-THREE-036 | ONE-246 Ten bins recover step for free**  
**Status:** Unconditional  
**Summary & key equation(s):** corrected Known step gives one cut per probe after initial bin, hence ≥p+1. 247 achieves for K≥10 p≥2. 248 fails for K=8 starting p=4.  
**Artifacts:** REVIEW.tsv row 36. Parent RESULTS_INDEX.md:943 REPORT.md:3065-3099. eight.md corrected iff and scale proof. eight.py and eight.txt distinct 1024 states at p=4 after initial bin. K=8 p=80 optimum 81.  
**Priority:** high

**R-THREE-037 | ONE-248 Mirrored phase obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** corrected K=4,6 adjacent pairs always intersect modulo K/2, preserving two steps. K=8 changing lift by 8·2^j preserves sum modulo 4·2^(j+1) and cannot force divisibility.  
**Artifacts:** REVIEW.tsv row 37. Parent RESULTS_INDEX.md:949 REPORT.md:3089-3096. eight.md prefix 021 steps 1,15 sum 16 at j=3. h=25 separates. eight.txt exhaustive balanced failure at p=2,3 and success at 4. Smaller p counting KN²/2>K^p.  
**Priority:** high

**R-THREE-038 | ONE-252 Programmable bin offsets**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Coarse time scaling fixes step mod KB. Offset jN/B adjustable by odd inverse mod B. Shifted edge residual <N/B plus span ≤M−1−KN/B prevents wrap ambiguity.  
**Artifacts:** REVIEW.tsv row 38. Parent RESULTS_INDEX.md:955 REPORT.md:3116-3135 odd_bins.py:1-58. Width ≤D/t gives t′≥ρt−1. Worst B=16,K=3 gives ρ≥44/17>2. B≥p makes log loss O(1/p), bounded cost per recursive level. Base K=3 half-turn separation 1.5 exceeds label width plus phase uncertainty <1.5.  
**Priority:** high

**R-THREE-039 | ONE-254 A false step bit is one signed power**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Given correct bin, hA=1 mod 2^j and odd b preserve quotient parity. Truth bit=C leaves carry unchanged by halving or averaging with one. Otherwise D changes by ±2^j. D₁=1 and D_L≡b.  
**Artifacts:** REVIEW.tsv row 39. Parent RESULTS_INDEX.md:961 REPORT.md:3142-3185. 255 seventh shifts keep 1/7 below baseline 5/32, 4/7 truncation ≥1/2 always flips, cyclic successor absent identifies primary. 256 late-lie rounding sum 3/2 leaves ≤2 sites. Early locator and late search pay log L on disjoint branches. Distinct padded flips require 2^n≥4^(L−1)(n+1). L=2 signs coincide.  
**Priority:** high

**R-THREE-040 | ONE-273 Agreement lifetime**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 271 integer s≥2 Z_s~C_s n^(−s). Stationarity makes conditional survival ratio Z_s(n+l+r)/Z_s(n). Uniform tail comparison against powers allows summing.  
**Artifacts:** REVIEW.tsv row 40. Parent RESULTS_INDEX.md:1003 REPORT.md:3377-3382. Integral gives n/(s−1), s-th moment increments times tail harmonic. Run start difference monotone by nested event, εn telescoped averages squeeze to s C_s n^(−s−1) before alphabet factor.  
**Priority:** high

**R-THREE-041 | ONE-274 Logarithmic waiting correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Small q uniform contacts give mean D,E=n−q so first squared-area correction 2q/n. Small D with reflected side contributes integral of x^(r−4) over [1/2,1].  
**Artifacts:** REVIEW.tsv row 41. Parent RESULTS_INDEX.md:1009 REPORT.md:3383-3408. Integrals 7/3,3/2,1 plus 2,1,0 give 13/3,5/2,1. O(D²) endpoint count error times O(1/(nD²)) sums bounded, overlap compact. Tail integral halves log coefficient then denominator subtracts full, giving −13ρ/(6C). replay/scale.txt.  
**Priority:** high

**R-THREE-042 | ONE-280 A dense singular law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Uniform lengths give independent geometric valuations in finite limits and expected log tails O(1/x). Prescribe finite primes then small independent tail for support via 279. Enabled primes ≥11 give infinitely many fair bits, strict increase makes each level antichain.  
**Artifacts:** REVIEW.tsv row 42. Parent RESULTS_INDEX.md:1015 REPORT.md:3488-3503. Chain bound O(j^−1/2) excludes atoms. Dyadic binomial estimates give E log V≤C log x and positive probability of empty (x,x^B]. Liminf along empty windows tail invariant so almost surely ≤2C. Markov summable dyadic tails yield covers x^(2C+1) radii x^(−B/3). Intersect over B for dimension zero.  
**Priority:** high

**R-THREE-043 | ONE-325 Two signed convolutions read any odd prime grid**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 314 integrate each folded bin, subtract linear part and telescope to J_i F(ki). Odd extension doubles sum. Even k makes two lifts equal and odd k negates one.  
**Artifacts:** REVIEW.tsv row 43. Parent RESULTS_INDEX.md:1123 REPORT.md:4082-4100 prime_reader.py:21-53. Pairing ±a cancels factor two. g^h=−1 so X^−i=−X^(h−i) for i>0. Negative-index convolution yields H, verified dense through 257 replay/prime_small.txt.  
**Priority:** high

**R-THREE-044 | ONE-326 Prime transform nearly preserves lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 325 reversal preserves norms. At odd character full sum doubles block. Substitution a=2x adds unit phase. Orthogonality gives Gauss square p−1 minus sum of character away from 1, hence p.  
**Artifacts:** REVIEW.tsv row 44. Parent RESULTS_INDEX.md:1129 REPORT.md:4101-4112. Sine same modulus by oddness. Tail 7ζ(3)/8−1<.052 per replay/coincidence.txt. 960(1±.052)²/π⁶ inside (.88,1.12), symmetry gives contraction.  
**Priority:** high

**R-THREE-045 | ONE-327 Verified packed integer inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 326 geometric error plus nearest-grid perturbation ≤sqrt(h)/(1.76S)<.022. After bit lengths plus seven even replacing .12 by .5 gives transient <1/64.  
**Artifacts:** REVIEW.tsv row 45. Parent RESULTS_INDEX.md:1135 REPORT.md:4113-4126 prime_reader.py:54-75. Below half rounding exact. Nonsingular H excludes wrong acceptance. Jump integration leaves one offset fixed by T, re-encode. replay/read_packed.txt.  
**Priority:** high

**R-THREE-046 | ONE-328 Exact large rate histogram**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Original decimal-length scale exceeds 27√p on these twelve primes. Inspected trial compares all weights plus rational direct inputs through 257.  
**Artifacts:** REVIEW.tsv row 46. Parent RESULTS_INDEX.md:1141 REPORT.md:4127-4132 prime_small.py:56-95 prime_reader.txt:1-end. replay/prime_small.txt 65537 T=31982729 steps 4,4 calls 30. Local inverse 11.51534s, parent 8.5775s historical.  
**Priority:** high

**R-THREE-047 | ONE-330 Dyadic jump decomposition**  
**Status:** Unconditional  
**Summary & key equation(s):** checked v₂(5^(2^j)−1)=j+2 by doubling. Kernel at a+b<m scales by 4^(a+b), period r flips halfway if r>1. Split removes other periods and multiplies by 2^b repeats and half-difference factor.  
**Artifacts:** REVIEW.tsv row 47. Parent RESULTS_INDEX.md:1147 REPORT.md:4149-4166 dyadic_reader.py:11-96. r=1 total scalar. Odd primitive character vanishes on even-frequency transform by R-shift. Parseval gives √(2R) on odd. Quarter full sum gives 2√2 R^(5/2)/π³, same 326 contraction with 120. Double geometric series O(d). replay/dyadic_reader.txt.  
**Priority:** high

**R-THREE-048 | ONE-331 Certified dyadic recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 330 exact split/merge divisions and signed flatten invert, nonnegative profile re-encoded and compared elementwise. Direct rational inputs through 256.  
**Artifacts:** REVIEW.tsv row 48. Parent RESULTS_INDEX.md:1153 REPORT.md:4167-4170 dyadic_reader.py:97-end dyadic_reader.txt:1-end. replay/dyadic_reader.txt twelve sizes, d=65536 T=31982292 max 5 iterations 1665 products. Local inverse 4.2338s, historical 6.7745s.  
**Priority:** high

**R-THREE-049 | ONE-332 Universal conditioning of the jump matrix**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Sine basis norm √(d/2). Odd extension doubles squared norm on both sides. Multiplication by j has ≤gcd(j,2d) preimages even at composite d.  
**Artifacts:** REVIEW.tsv row 49. Parent RESULTS_INDEX.md:1159 REPORT.md:4171-4180. Odd j=3..9 sum j^(−5/2) plus 1/(3·9^1.5)<.11. 960(1±.11)²/π⁶ lies within .24 of unity. Later 335 sharpens.  
**Priority:** high

**R-THREE-050 | ONE-344 Quarter-bin recovery at span one**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Quarter-bin shift pairs even-r aliases ±odd N+r with opposite phase and opposite cubic signs, hence adding. First pair dominates by alternating decrease. Odd-r tail ≤7ζ(3)/8−1.  
**Artifacts:** REVIEW.tsv row 50. Parent RESULTS_INDEX.md:1171 REPORT.md:4319-4336 short_shift.py:1-end. Inverse squares sum O(N⁶) by ΣN⁶/r² and Σr⁴. Cauchy-Schwarz yields N³ sup gain, frequency two absolute alias sum gives lower at arbitrary offsets. replay/short_shift.txt omitted row N=35 gain 144042.6638264.  
**Priority:** high

**R-THREE-051 | ONE-348 No loss of precision order from omitting one row**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Missing probability recovered from N/2. Fourier error coefficients become differences ≤2/√N retaining variance order. Deterministic even reciprocal after N² has simple imaginary pole by 344 positive smooth D.  
**Artifacts:** REVIEW.tsv row 51. Parent RESULTS_INDEX.md:1177 REPORT.md:4483-4497. Conjugate pairing leaves sin(jθ)/j, uniformly bounded by splitting at 1/absθ then geometric summation by parts. Inverse entries O(N²) hence N³ gain including missing row. Centered ΣN⁴/r² divided by N gives N³ entries, N⁴ gain by 343.  
**Priority:** high

**R-THREE-052 | ONE-134 Fine resolution graph**  
**Status:** Unconditional  
**Summary & key equation(s):** checked K≥M injective sites. m+1 matches force larger grid to repeat after m. Ordered pair specifies translation, predecessor-free paths disjoint per step so sum O(M⁴).  
**Artifacts:** REVIEW.tsv row 52. Parent RESULTS_INDEX.md:1423 REPORT.md:1750-1757. At M+1 bins smaller site z gets extra floor(2z/(M−1)), so starting at switch synchronizes until larger reaches b−1 while smaller returns b. M bins start both zero. design.txt M=4 confirms 1,2,2,1.  
**Priority:** high

**R-THREE-053 | ONE-139 Independent table of last delays**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 134 translation graph prunes m≤best and sets with ≤best sites since no repeated finite state. 135 excludes K>2080.  
**Artifacts:** REVIEW.tsv row 53. Parent RESULTS_INDEX.md:1429 fine_table.py:1-34 fine_table.txt:1-61. design.py/design.txt regenerates 1891 thresholds with additional necessary endpoint membership pruning and compares each with retained table and 138.  
**Priority:** high

**R-THREE-054 | ONE-140 Step reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked M>65 d≥3. Step magnitude <2H/[C(t−1)]. For d≤9 check 65(d−2)>4d(d−1). For d≥10,A≥4 use A−1−1/d>(A+1)d/[2(d−1)] by minimum margin at 4,10.  
**Artifacts:** REVIEW.tsv row 54. Parent RESULTS_INDEX.md:1435 REPORT.md:1810-1822. A=3 gives C≥H/(t−1) via M≤4d and C≥2M+1 when u<M, else M≤3d+1 and C≥2M−3. A=2 gives 2H/C<2(M−1)≤3(t−1). Constant nonzero offset repeats by gcd<t, using gcd≤M/2 for A=2.  
**Priority:** high

**R-THREE-055 | ONE-223 Trillion tick triple**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Integrate first-bin phase lengths by trapezoid at all rational slope crossings including nonprimitive schedules. Compare every word against 221 and denominator lcm against 222.  
**Artifacts:** REVIEW.tsv row 55. Parent RESULTS_INDEX.md:1663 REPORT.md:2740-2743. triples.py measure and triples.txt SAMcalc 3.1 floor_div gives 21315 masses, 735 denominators. Huge case residues 1,1,2 mod 3 so 18abc as printed.  
**Priority:** high

**R-THREE-056 | ONE-224 Sparse pair criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Pair zero probability g times sum of squared coset counts over M² minimized exactly at balanced counts g divides m. Common factor reduces rate grid by gcd(f,M) dividing m.  
**Artifacts:** REVIEW.tsv row 56. Parent RESULTS_INDEX.md:1669 REPORT.md:2744-2750. Normalized K-divisible difference fixed by 1/K shift, remaining distance unit by primitivity hence transitive. For 1,4,5 differences all coprime to 3 so pair tests automatic. triples.txt only m=20 matches. No control_outcome returned.  
**Priority:** high

**R-THREE-057 | ONE-226 Exact collision correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Primitive shifts act freely on K² words per contrast. At pair switch third fractional part is ((t_k−t_i)n mod d)/d so negative signed remainder gives post-switch contrast.  
**Artifacts:** REVIEW.tsv row 57. Parent RESULTS_INDEX.md:1675 REPORT.md:2766-2779. Outer gaps each lose slope d, two intermediate labels each gain d. Multiply 225 by 1/d² residue factor, sum d−1 over a,b,c gives 2c−3. d=1 empty. triples.py point loop.  
**Priority:** high

**R-THREE-058 | ONE-231 Unequal bins at huge scale**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Replayed inspected 230 source with seed 116, direct site pair enumeration on 1200 boxes. Large gates use ceiling endpoints.  
**Artifacts:** REVIEW.tsv row 58. Parent RESULTS_INDEX.md:1681 REPORT.md:2843-2846 any_grid.py:75-end. replay/any_grid.py and replay/boxes.txt SAMcalc 3.1. Exact area and bias share denominator 666666666673666666666691000000000028 and sum to 1000000000000000500. Independent 227 counts agree.  
**Priority:** high

**R-THREE-059 | ONE-236 159-probe replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Exhaustive canonical decoding and fixed dictionary checks through L=8,7 respectively per 233–235.  
**Artifacts:** REVIEW.tsv row 59. Parent RESULTS_INDEX.md:1687 REPORT.md:2923-2926 ring_probe.py:1-end. replay/ring_probe.txt confirms. L=80 floor(M/3) odd and floor(M/5)<M/4 canonical gives 1+158 probes.  
**Priority:** high

**R-THREE-060 | ONE-237 Batched phase bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Fixed odd step phases distinct by 233. First n probes cut ≤2n arcs length ≤N. Antipodal thresholds add ≤1 per later probe per arc.  
**Artifacts:** REVIEW.tsv row 60. Parent RESULTS_INDEX.md:1693 REPORT.md:2929-2936 gap_odd.py:1-end. Multiply capacities then halve. Translation fixes zero without changing gaps in replay/gap_odd.txt. Staircase finite only.  
**Priority:** high

**R-THREE-061 | ONE-240 Two-batch exhaustive check**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 238 planned second times depend only on first word. Check distinct outputs within each 2k-state group.  
**Artifacts:** REVIEW.tsv row 61. Parent RESULTS_INDEX.md:1699 REPORT.md:2975-2980 two_pass.py:1-end. replay/two_pass.txt gives k⁴ canonical transcripts each k=4,8,16,32 as 233 predicts.  
**Priority:** high

**R-THREE-062 | ONE-242 Many-batch reconstruction checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At each enlargement test both top bits and all residual phases, require unique match.  
**Artifacts:** REVIEW.tsv row 62. Parent RESULTS_INDEX.md:1705 REPORT.md:2995-2998 many_pass.py:1-end. replay/many_pass.txt 4096 and 65536 exhaustive, seeded 100 each costs 26,70,160 per 241.  
**Priority:** high

**R-THREE-063 | ONE-247 Concurrent phase and step bisection**  
**Status:** Unconditional  
**Summary & key equation(s):** checked ha+2d≡−1 mod B cuts both phase halves. Alternate lift shifts K/2 because h odd so four labels distinct.  
**Artifacts:** REVIEW.tsv row 63. Parent RESULTS_INDEX.md:1711 REPORT.md:3075-3088. For q even choose 7 else 5, giving residues 3,1 mod 4. Adjacent pairs separated by 3 or 2 modulo K/2≥5. Equality K=10 still disjoint. replay/multibin.txt.  
**Priority:** high

**R-THREE-064 | ONE-249 Multibin enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Direct equality of decoded pair for every odd step and phase, uniform costs checked by singleton sets.  
**Artifacts:** REVIEW.tsv row 64. Parent RESULTS_INDEX.md:1717 REPORT.md:3097-3100 multibin.py:1-end. replay/multibin.txt SAMcalc 3.1 p=80 costs 82,81,81. K=8 is original implementation cost, superseded for optimality by corrected 246.  
**Priority:** high

**R-THREE-065 | ONE-250 Odd sensor lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Odd K, p≥2. Two lifts differing by 2K have identical first bisection and cell, but odd h′ at next changes displacement by h′K/2.  
**Artifacts:** REVIEW.tsv row 65. Parent RESULTS_INDEX.md:1723 REPORT.md:3103-3106. Half-bin disagreement cannot bisect same interval. At p=1 after phase bin 2K states exceed K labels. p=0 excluded.  
**Priority:** high

**R-THREE-066 | ONE-251 Wide odd sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Odd half-neighbor e unit mod 2K since 2e=K±1. Two classes distance K−1 after inverse probe.  
**Artifacts:** REVIEW.tsv row 66. Parent RESULTS_INDEX.md:1729 REPORT.md:3107-3116. Time one interval width 2N−2<K−1 even at K=2N+1. Unique step then p−1 cuts. Lower bound 250. replay/odd_more.txt.  
**Priority:** high

**R-THREE-067 | ONE-253 Odd sensor replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Wide tests enumerate range(1,M,2) times all starts. Recursive seed 117 checks both parameters and records counts.  
**Artifacts:** REVIEW.tsv row 67. Parent RESULTS_INDEX.md:1735 REPORT.md:3136-3139 odd_more.py:1-end. replay/odd_more.txt confirms through p=4 and K=3 p=4096 costs 6685,6683,6684 via original SAMcalc 3.1.  
**Priority:** high

**R-THREE-068 | ONE-275 Exact and ternary power sums**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Integral finite differences of j^−3 have integrand x^(j−1)(1−x)^i log²x/2, bounded integral ≤1. Euler tail ≤2^−128 before 4/3.  
**Artifacts:** REVIEW.tsv row 68. Parent RESULTS_INDEX.md:1801 REPORT.md:3409-3416 coincidence.py:1-end coincidence_scale.cpp:1-end. replay/coincidence.txt at 160 trits matches six prefixes and all 99 exact power comparisons. replay/scale.txt confirms 8192 residuals 3.6506013797,2.8838189446,1.5337559686. Files match originals.  
**Priority:** high

**R-THREE-069 | ONE-276 Double endpoint extension**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Stationary inclusion-exclusion yields κR=Δ²Z₂. 95 and time reversal restrict departures to contacts. Extending same triangle twice gives second difference of 1/(2q²D).  
**Artifacts:** REVIEW.tsv row 69. Parent RESULTS_INDEX.md:1807 REPORT.md:3417-3435. Common denominator cancels 2q² to give h=1/[D(D+q)(D+2q)]. Opposite corners paired twice give B, disjoint triangles give 2fg. replay/exact_run.txt.  
**Priority:** high

**R-THREE-070 | ONE-277 Divisor and coprime cases**  
**Status:** Unconditional  
**Summary & key equation(s):** checked m=n+1 divisible by q gives same class, other contact shifted by unit r. D=m−2q+r,E=m−q−r. Else determinant congruence forces gcd=1, D=m−2q positive, E from last upper minus first lower.  
**Artifacts:** REVIEW.tsv row 70. Parent RESULTS_INDEX.md:1813 REPORT.md:3436-3450 exact_run.py:9-32. At m=2q only divisor case D=r,E=q−r both positive. Affine K≥3 merges continuations but separates signed departures so single-end squares (2a−2f)²+2f². Binary two separate B. replay/exact_run.txt.  
**Priority:** high

**R-THREE-071 | ONE-279 All limiting amplitudes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked R=5ζ(2)B/A. New prime decreases sum iff p−1<R, so exclude ≥11 and repeated powers. Even with 3,5,7 ratio exceeds 1, with 2,5,7 exceeds 2. At 6 ratio <4.  
**Artifacts:** REVIEW.tsv row 71. Parent RESULTS_INDEX.md:1819 REPORT.md:3476-3487 pulse_min.py:1-end. replay/pulse_min.txt gives 55/36,2/3 and 3.588947 ratio. Remote prime log increments tend to zero but divergent sum, B tail uniformly negligible. Greedy overshoot gives every limit including floor via single remote prime.  
**Priority:** high

**R-THREE-072 | ONE-343 Centered offsets lose fourth-order precision**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 342 odd r-index formula at frequency two has squared numerator Θ(N^−4) and denominator 2N²sin²(2π/N)=Θ(1).  
**Artifacts:** REVIEW.tsv row 72. Parent RESULTS_INDEX.md:1945 REPORT.md:4315-4318 short_pairs.py:1-end. Inverse row sums omit fixed normalization column. replay/short_pairs.txt N=35 gain 916300 versus 128.177093872.  
**Priority:** high

**R-THREE-073 | ONE-133 Coprime endpoint gap**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Each squarefree divisor contributes floor error <1. M>K gives positive count if phi≥6·2^w.  
**Artifacts:** REVIEW.tsv row 73. Parent RESULTS_INDEX.md:2005 REPORT.md:1744-1748. At w=5 minimum phi 480>192 then each extra factor ≥12. For w≤4 ratio ≥8/35 and K>420 suffices. design.py/design.txt only exception (6,10), R=7.  
**Priority:** medium

**R-THREE-074 | ONE-137 Range of last-bin rule**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 136 outside M≥4d² versus 138. Three exceptions through 24.  
**Artifacts:** REVIEW.tsv row 74. Parent RESULTS_INDEX.md:2011 REPORT.md:1796 delays.py:18-30. design.txt independently gives K=20,24,26. M=1000 witnesses within 136. No control_outcome returned.  
**Priority:** medium

**R-THREE-075 | ONE-228 Divisor scan**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Pairwise coprime a,b,c split q uniquely into square divisors. 2q² divides abc ensures d divides m² so doubled weights integral.  
**Artifacts:** REVIEW.tsv row 75. Parent RESULTS_INDEX.md:2095 REPORT.md:2794-2797 alias_final.cpp:1-34. triples.py sq,error recompute all three contrasts with signed residues after reduction. Factors ≤sqrt(600)<25. triples.txt all 15 agree, minimum span 25. Scope excludes arbitrary multiples.  
**Priority:** medium

**R-THREE-076 | ONE-240b Reused separator**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context k=4 first 01000 reusing 2 leaves ≤4 outputs for eight states.  
**Artifacts:** REVIEW.tsv row 76. Parent RESULTS_INDEX.md:2101 REPORT.md:2977 two_pass.py:36-42. Shift to 6 adds common displacement 4a moving switch outside, as 238. replay/two_pass.txt. No control_outcome returned.  
**Priority:** medium

**R-THREE-077 | ONE-245 Shared sign rank route**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context d=r+2 gives Θ(k^d) combinations versus O(k^(r+1)) sums. Divide exact relation by common twos. Error ≤N/4.  
**Artifacts:** REVIEW.tsv row 77. Parent RESULTS_INDEX.md:2107 REPORT.md:3057-3060. Parity dependence on common active times misses varying positions. 243 orders capacities. Arbitrary r open here. No control_outcome returned.  
**Priority:** medium

**R-THREE-078 | ONE-349 General width of parity probes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 109–113 parity slope minimization beyond tested widths.  
**Artifacts:** REVIEW.tsv row 78. Parent RESULTS_INDEX.md:2131 REPORT.md:4499-4501. 1/4+2^−b construction gives upper only. Dyadic and unrestricted lower bounds separate. No control_outcome returned.  
**Priority:** medium

**R-THREE-079 | ONE-350 First-batch gap law**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 237 minimizes worst odd-dilation gap. Finite staircase.  
**Artifacts:** REVIEW.tsv row 79. Parent RESULTS_INDEX.md:2137 REPORT.md:4501-4503. replay/gap_odd.txt covers N=8,16 and N=32 through seven probes. 239 near-square rigidity does not settle arbitrary widths. No control_outcome returned.  
**Priority:** medium

**R-THREE-080 | ONE-351 General odd-bin optimum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 250–253 odd K optimum between midpoint lower and recursive upper except wide case.  
**Artifacts:** REVIEW.tsv row 80. Parent RESULTS_INDEX.md:2143 REPORT.md:4502-4504. eight.md requires even K lift invariance. Odd K two lifts displace threshold by half bin, so corrected 246 cannot supply this missing optimum. No control_outcome returned.  
**Priority:** medium

**R-THREE-081 | ONE-133a Empty maximum**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context ONE-132 empty P when K=2 M=3 since gcd(1+1,2)=2.  
**Artifacts:** REVIEW.tsv row 81. Parent RESULTS_INDEX.md:2233 middle_failed.txt:1-6 middle.py:7-10. StopIteration repaired by default zero, leaving R branch. No control_outcome returned.  
**Priority:** low

**R-THREE-082 | ONE-137a Threshold ties**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context At M=8 K=9 grids 7,8 determinant sites 1,1. Multiples ±1..3 and zero match.  
**Artifacts:** REVIEW.tsv row 82. Parent RESULTS_INDEX.md:2239 delays.err:1-8 delays.py:16. Both endpoints admitted since 0<3/8<6/7<1. Correct threshold ≥6. No control_outcome returned.  
**Priority:** low

**R-THREE-083 | ONE-228a Premature residue signs**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Negating before mod d replaces −z by d−z changing contrast when 3 does not divide d. Use 226 order.  
**Artifacts:** REVIEW.tsv row 83. Parent RESULTS_INDEX.md:2281 REPORT.md:2798 alias_final.cpp:5-12. triples.txt set differences scan 3/6, correct 3/15, final 0/15 false. No control_outcome returned.  
**Priority:** low

**R-THREE-084 | ONE-228b Single component diagnostic**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Single-component fold diagnostic tests j=1..q−1 across K=3..15,q≤220 and reduced h up to reflection.  
**Artifacts:** REVIEW.tsv row 84. Parent RESULTS_INDEX.md:2287 REPORT.md:2800 sparse_alias.py:3-16. Nonconstant components can still cancel across pairs by 227, so empty search cannot exclude matching. No control_outcome returned.  
**Priority:** low

**R-THREE-085 | ONE-240a Duplicate rate interval**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context k=4 first 00000 gives a=1,b=0. Time 2 gives 2+z<16 throughout.  
**Artifacts:** REVIEW.tsv row 85. Parent RESULTS_INDEX.md:2293 REPORT.md:2977 two_pass.py:23-32. A=1 repeats so merge at 2. No control_outcome returned.  
**Priority:** low

**R-THREE-086 | ONE-245a Subset maximization detour**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Maximizing common cuts loses subgroup size. Union of O(h) subsets smaller than 1/h² misses a member.  
**Artifacts:** REVIEW.tsv row 86. Parent RESULTS_INDEX.md:2299 REPORT.md:3061-3062. Nested intersection retaining that member gives ≥1/h², logarithmic loss superseded by 243 geometric tail. No control_outcome returned.  
**Priority:** low

**R-THREE-087 | ONE-253a Odd modulus count display**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context For odd M there are (M−1)/2 odd steps giving M(M−1)/2 clocks.  
**Artifacts:** REVIEW.tsv row 87. Parent RESULTS_INDEX.md:2305 REPORT.md:3138 odd_more.py:32-46. replay/odd_more.txt gives 3,10 replacing 4,12. Loops unaffected. No control_outcome returned.  
**Priority:** low

**R-THREE-088 | ONE-279a Type control in product ratio**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context At m=1 empty products are ints so division creates float. Fraction(b,a) keeps exact type.  
**Artifacts:** REVIEW.tsv row 88. Parent RESULTS_INDEX.md:2323 REPORT.md:3482 pulse_min.py:3-7. replay/pulse_min.txt reproduces TypeError TernaryBall endpoints and scale must be integers then exact prefixes. No control_outcome returned.  
**Priority:** low

**R-THREE-089 | ONE-327a Iterator versus factor list**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Comparing generator object to [(p,1)] fails regardless of factors.  
**Artifacts:** REVIEW.tsv row 89. Parent RESULTS_INDEX.md:2359 REPORT.md:4125 prime_iter.err:1-end. Materialize list in prime_reader.py:13. replay/prime_small.txt p=3 succeeds. No control_outcome returned.  
**Priority:** low

**R-THREE-090 | ONE-329a Scaled acceptance bound**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Q-scaled data require multiplying tolerance by Q. Original p=3 unresolved.  
**Artifacts:** REVIEW.tsv row 90. Parent RESULTS_INDEX.md:2365 REPORT.md:4147 noisy_scale.err:1-end. 18 abs(Qz−2kpTc)≤kpQ restored in noisy_prime.py:15. replay/noisy_prime.txt all eleven pass. No control_outcome returned.  
**Priority:** low

**R-THREE-091 | TWO-356 Unrestricted forecast shrinkage at five levels**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 161 adjacent reduction by weighted average. At m=2 seed determinant 1/(N+1), first output ≥(1−x)^(k₁+1)/(k₁+1) by integrating t. Decreasing transpose then pays only polynomial mass cost. 352–354 give strictly negative joins except nines.  
**Artifacts:** REVIEW.tsv row 91. Parent RESULTS_INDEX.md:25 REPORT.md:5276-5301. Finite margins and linear tails absorb log end losses including N,k₁. Boundary ones pay l₁<0 except bounded joins. Taking floor(n/9) copies leaves N=1..9, positive scalar and wedge projections via 300 attain gn+O(1), g=.0992149389…. replay/lossfive.txt and replay/fivesand3.txt.  
**Priority:** highest

**R-THREE-092 | TWO-364 Every finite leading list stabilizes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For fixed K, reducing copies by 0..K−1 supplies K adjacent candidates. 360 gives K distinct favorable fixed stretches if two grow, ruling out split limits. Interior cuts with nonzero centered prefix each yield distinct strictly better prefix or suffix.  
**Artifacts:** REVIEW.tsv row 92. Parent RESULTS_INDEX.md:31 REPORT.md:5388-5399. ≤2(K−1) edges touch marked cuts. Others equal mean by subtraction. One selected adjacent edge suffices to locate interval. Trimming two periods per neighbor leaves prefix interior since extrema have ≤1 A. Fixed ends then compare by 361 modulo 18, preserving ties. Derivation here.  
**Priority:** highest

**R-THREE-093 | TWO-201 Unrestricted large-width optimizer and sharp first correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 183 periodic reduction. 193 strict on all-long cycles, 198 all-short. 199–200 pay endpoints. Abrupt gains Ω(K^1/2) after small coefficient choice. Rollback reserves Ω(K^1/4) from disjoint short samples.  
**Artifacts:** REVIEW.tsv row 93. Parent RESULTS_INDEX.md:61 REPORT.md:2611-2640. chain.md verifies partition and strict per-copy margin. Thus β equals best pure for sufficiently large m, log loss by 192. No explicit onset.  
**Priority:** highest

**R-THREE-094 | TWO-166 Sharp two bits of precision per turn letter**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For j rising k-chains denominator ≥one quarter times both-half sorted probability to j. Nonzero minor at fall sorts entire low chain before next high, disjoint across links.  
**Artifacts:** REVIEW.tsv row 94. Parent RESULTS_INDEX.md:67 REPORT.md:2147-2176. Numerator ≤(k!)^−2((2k)!)^(1−j) gives stated central binomial power with 16. j=k=floor√n loses O(√n log n) in log. 164 matches rate. turns/chainpair.txt.  
**Priority:** highest

**R-THREE-095 | TWO-91 Exact-dimensional surviving distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 69 ℓ-weighted stationary path word probabilities telescope, primitive G gives mixing. Injectivity yields interval log mass increments with forward and reverse conditioning.  
**Artifacts:** REVIEW.tsv row 95. Parent RESULTS_INDEX.md:133 REPORT.md:1201-1247. irr.md reconstructs integrable differentiation, ergodic limit, distortion and ball comparison. 92 yields .8276687032<d<.8387403254, full-measure dimension by packing. No control_outcome returned.  
**Priority:** highest

**R-THREE-096 | TWO-158 Decode huge alphabets by signed comparison cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Expand each weak down as one minus strict up. Last cut leaves k samples with s strict steps, shift subsequent ranks down to weak list on m−s levels. Continuous chooses k ranks. Reversal plus complement preserves weak ties.  
**Artifacts:** REVIEW.tsv row 96. Parent RESULTS_INDEX.md:151 REPORT.md:2042-2055 cuts.py:1-end. Coefficient ratios exact by factorial cancellation, zero once s≥m. Two counters decode by 117 in quadratic time and linear storage in integers. turns/cuts.txt 6138 round trips, D=3^100 denominator 18331 bits.  
**Priority:** highest

**R-THREE-097 | TWO-305 Exactly two exceptions for repeated runs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 302,304 cover k=2..12 and ≥64. Seven-step trial residual isolation on 13..63. 300 permits derivative with leading sign opposite c since dh/dm=−h².  
**Artifacts:** REVIEW.tsv row 97. Parent RESULTS_INDEX.md:187 REPORT.md:4171-4174 modemid.py. SAMcalc 3.1 replay/modemid.txt all 51 lower endpoints positive (40.2887744 to 984.0837669). At k=1 ratio 3−4sin²(π/(4m+2)) increases, so two exceptions at fixed k eventually.  
**Priority:** highest

**R-THREE-098 | TWO-343 Uniform end cost with no upper duration limit**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 341 retained edge and bad mass penalties bound cuts. 330–331 small nodes pay O(1/(m²x)), absorbed by half U for K large. Delete b/m zone at each monotone q end, then 314 dyadic sparsity sums errors to O(1/(Km)+1/m). 310 strict bonus gap excludes tiny input.  
**Artifacts:** REVIEW.tsv row 98. Parent RESULTS_INDEX.md:205 REPORT.md:4987-5034. At S≤m, 332 and 342 rate error S/m²≤1/m. Above m residual ≤k*/2=O(m) distributed over Ω(m) middle nodes costs O(m/m²), unaffected nodes pay zero exactly. Thus no accumulated S error, with tail loss O(K/m), K=o(m). Derivation here.  
**Priority:** highest

**R-THREE-099 | TWO-348 Exact 100-trit winner**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 345–347 exclude outside [3,3.2] at m=(3^100−1)/2 using 296 unimodality. Differentiating xf=ψ gives xf‴=ψ‴−3f″. Checked 200 cells and large displacement bound −.0005u²+abs(u)+2 for abs(u)≥10000.  
**Artifacts:** REVIEW.tsv row 99. Parent RESULTS_INDEX.md:211 REPORT.md:5099-5114 losswinner.py. SAMcalc 3.1 replay/losswinner.txt residual .362586227942304101… leaves scaled margin >.000780501224 far above twice 10^−14. Unique k=791110925097386843580046239260410748317606433444.  
**Priority:** highest

**R-THREE-100 | TWO-349 Mixed periods at 100 trits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 341 and 346–348 at 100 trits for all runs ≥10^8. Deviation ≤.002 gives update contraction ≤.008 and reverse transverse growth ≤.012 against ≥.996. Positive corner overlap includes first rank pair. Four-length stencil remainder only charged at changes by contraction.  
**Artifacts:** REVIEW.tsv row 100. Parent RESULTS_INDEX.md:217 REPORT.md:5115-5149. On [2,4] lattice convert absolute change and count to m and m² times squared change. Combined coefficient (10^8+10^32+10^26)/m<.001. Bad replacements cost (1.5+.66+1.584) million/m below .05·10^8/m, larger bad nodes have fixed slack. Strict per nonconstant period. Arithmetic here.  
**Priority:** highest

**R-THREE-101 | TWO-360 Only one growing stretch**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 356–359 fix bounded exceptions, project penultimate divergent stretch to identify scalar inputs up to scale. Last stretch sides have monotone nonconstant ratio to u₉ by 351 even at lengths 8 or 10. Positive ordered wedge gives strict covariance with mode two under u₉².  
**Artifacts:** REVIEW.tsv row 101. Parent RESULTS_INDEX.md:223 REPORT.md:5341-5357. Thus E≠0. X²<Y makes quadratic log error negligible in D(−X)^t−2E(−Y)^t. Choose large fixed favorable parity by D or by E when D=0, transferring remainder to preceding stretch. Strict fixed gain contradicts o(1) deficit. Derivation here.  
**Priority:** highest

**R-THREE-102 | TWO-54 Denominator bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 48 forced suffix preserves ordering and cannot raise reduced denominator. 53 slack nonnegative, Δb>log₂3 Δn makes it strictly decrease. AA and BA inverses give denominators bounded by q(1−δ) or qδ.  
**Artifacts:** REVIEW.tsv row 102. Parent RESULTS_INDEX.md:235 REPORT.md:650-663 short.py:1-end. Middle rounds contract by .9. Near one maps below 2/9, near zero grows ≥4 until middle so O(log²q) letters. replay/short.txt longest 38 at 557/188, q=10^300+7 lengths 3878,3977. No control_outcome returned.  
**Priority:** high

**R-THREE-103 | TWO-55 Live exact feedback identity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 30 before dividing by 729 ln2. Signed products of m^(mn) independently reduce to 3^27·5^30/2^108 in suffix.py.  
**Artifacts:** REVIEW.tsv row 103. Parent RESULTS_INDEX.md:439 REPORT.md:664-667 replay.txt:1-2 gain.full.json:629-730. gain.submitted.json gain.full.json THREE_GAIN_REVIEW GEN5_LOG_EXPRESSION 128 bits COMPLETED EXACT_LOG_EXPRESSION exact_zero true matches TWO_GAIN_ID. No control_outcome returned.  
**Priority:** high

**R-THREE-104 | TWO-56 Fifth power without checkpoints**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 53 inverse A sends (p,q) to (2q,p−q) reduced, odd difference adds scale bit. B subtracts q. Remaining sum ≤initial, length ≥ℓ+e. Cache requires both exact operands and dominance.  
**Artifacts:** REVIEW.tsv row 104. Parent RESULTS_INDEX.md:445 REPORT.md:620-648,670 fast.cpp:1-55 fast.txt:1-5. suffix.py validates tables. replay/fast.txt k=5 128504825 calls matches. Add two preparation to 1+225+3j yields 228..243. Matrix action on 3 excludes any better whole map. No control_outcome returned.  
**Priority:** high

**R-THREE-105 | TWO-57 Seven efficient times without checkpoints**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 56 same pruning. Verified k=6 target and 128-bit sum, 800 cutoff, power table independently. Exact operand check before cache hit, overwrite only loses pruning. Parent exhaustive run finishes past all base assertions.  
**Artifacts:** REVIEW.tsv row 105. Parent RESULTS_INDEX.md:451 REPORT.md:672 fast.cpp:1-55 fast.txt:6. suffix.txt and posterior.md. Parent row 14939691113 calls audited, replay through k=5. 273+3j for 0≤j≤6, ratio 32/27. No control_outcome returned.  
**Priority:** high

**R-THREE-106 | TWO-58 Unbounded efficient stopping times with only the final posterior specified**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For sufficiently large sequential spacings, DA=−D fixes valuation through D(Mf)≠0. Growth versus incumbent bounds adjusted time and B count uniformly in H. Last diverging A run forces C to preserve e by convergence and f by unbounded divisibility.  
**Artifacts:** REVIEW.tsv row 106. Parent RESULTS_INDEX.md:457 REPORT.md:674-721. posterior.md reconstructs dyadic centralizer and induction with 59. m+1 times 3+H+ΣL+45m+3j. Whole map by evaluation at three.  
**Priority:** high

**R-THREE-107 | TWO-59 Six matrix classes for the separator**  
**Status:** Unconditional  
**Summary & key equation(s):** checked det gives B=u−2d. d≥−2 by f, comparison above 48 bounds B≤52. Even h≥4 forces ≥64 Bs, nonnegative image of −f gives even j≥−2, sum ratio ≥2/167 excludes j≥4.  
**Artifacts:** REVIEW.tsv row 107. Parent RESULTS_INDEX.md:463 REPORT.md:722-735 barriers.txt:1-15. suffix.py and suffix.txt normalized inverse matrix enumeration reproduces all six plus extra cases. Negative j only (48,15), else also (45,10). No control_outcome returned.  
**Priority:** high

**R-THREE-108 | TWO-87 Common fractional exponent of finite-graph irrationals**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 84 finite irrational cutoff returns P,R. Cross ratio with conjugate diagonalizes, det 4,−2 divided by squared bottom factors gives signed contraction. 69 left weighting cancels variable normalization.  
**Artifacts:** REVIEW.tsv row 108. Parent RESULTS_INDEX.md:601 REPORT.md:1135-1166 exponent.py:1-end. Strictly increasing pD₁^s+qD₂^s. irr/exponent.txt 140 trits 65 bisections yields opposite residual signs within stated bracket. 88 gives common positive side limit, propagated through y and forced smooth branches. No control_outcome returned.  
**Priority:** high

**R-THREE-109 | TWO-88 Irrational log ratio and convergence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Even lift root of X²+X−8 is 0 mod 8 by odd derivative, so cleared powers have valuations 4m+n versus 2m. Delay ratio irrational.  
**Artifacts:** REVIEW.tsv row 109. Parent RESULTS_INDEX.md:607 REPORT.md:1167-1184. irr.md details both parity classes and conserved integral. Uniform continuity from initial band and convex recurrence excludes log-periodic remainder. No control_outcome returned.  
**Priority:** high

**R-THREE-110 | TWO-89 Two return generators and the earliest exact collision**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 84 forced inverse paths parse fixing words. P=R+I, hence commute. Equal projective products give identical absolute derivative forcing equal exponents by 88.  
**Artifacts:** REVIEW.tsv row 110. Parent RESULTS_INDEX.md:613 REPORT.md:1185-1198 returnwords.py:1-end. irr/returnwords.txt confirms cancelled seven-letter matrices and multiplicities. At n=10 central class choose(10,5)=252. No control_outcome returned.  
**Priority:** high

**R-THREE-111 | TWO-90 Complete transfer classes from x to finite-graph irrational targets**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 84 at y two first paths U,V return to x. UP=2VR. Substitute U=2VRP⁻¹ then cancel V, use 89 derivative independence even for integer exponent differences.  
**Artifacts:** REVIEW.tsv row 111. Parent RESULTS_INDEX.md:619 REPORT.md:1199. Requires a−1=c,b+1=d, scalar two. Forced outer maps injective. irr/returnwords.txt rows 3–8. No control_outcome returned.  
**Priority:** high

**R-THREE-112 | TWO-92 Certified bounds by interval cuts and projective collisions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Coarse current bin increases reverse entropy, prior point plus normalized product decreases it. Within class primitive matrix scalar times 2^A controls conditional letter weights. Gcd grouping preserves homogeneous entropy.  
**Artifacts:** REVIEW.tsv row 112. Parent RESULTS_INDEX.md:625 REPORT.md:1248-1273 dimension.py:1-end. irr/dimension.txt 85 trits, 415694 classes and 68 ratios, bounds .00394499358202 to .01123551828769. Chord error ≤width² since second derivative <8. irr.md. No control_outcome returned.  
**Priority:** high

**R-THREE-113 | TWO-94 Uniform interior lower mass and inverse CDF regularity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked In δ or 1−δ both branch maps gu/(1−u) have increasing derivative. Taking low factor and minimum across all floor and child cells, rounding down, gives certified lower transfer sum.  
**Artifacts:** REVIEW.tsv row 113. Parent RESULTS_INDEX.md:631 REPORT.md:1275-1305 lowerbound.py:1-end subgrow.py:4-21. irr/lowerbound.txt 47 rounds index 1150 minimum 206513755575695>3^30. irr.md justifies extension past selection changes and inversion exponent 25/38. No control_outcome returned.  
**Priority:** high

**R-THREE-114 | TWO-155 Compute arbitrary forecasts without width-sized storage**  
**Status:** Unconditional  
**Summary & key equation(s):** checked B+Bᵀ=11ᵀ+I gives TU identity after J conjugation. Repeated commuting alternates signs, diagonal h sum survives odd degrees. Test k=1 coefficient V₁+h, next −1.  
**Artifacts:** REVIEW.tsv row 114. Parent RESULTS_INDEX.md:931 REPORT.md:1983-1998 wordseries.py:1-end. Each B updates ≤L monomials in O(L²), series convolution quadratic, arrays linear. turns/wordseries.txt 508 comparisons to independent turns/popword.py matrix reader at original SAMcalc 3.1.  
**Priority:** high

**R-THREE-115 | TWO-156 Prefix law of the minimizing width**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Fixed B-ending prefix. 150,153 tail derivative control survives finite polynomial combination. Consecutive second modes differ by −4/3 giving slope −K·3^−j at even j. Projection ratio derivative −3Cov(4c₀²−3,g/f)>0 by 145.  
**Artifacts:** REVIEW.tsv row 115. Parent RESULTS_INDEX.md:937 REPORT.md:1999-2028. Curvature π/6 gives x*=6K·3^−j/π. Reciprocal odd grid asymptotically dense there. Grouped Taylor objective adjacent tie requires K=π·3^−d/9 impossible since P has positive linear coefficient at x=0, ratio derivative regular in r at zero unlike 1/r.  
**Priority:** high

**R-THREE-116 | TWO-157 Arbitrarily large alphabet offsets**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 156 prefix B^(n−1)AB. Cosine zero at one bounds g tail by O(n∫t^n(1−t)²)=O(n^−2). Derivative −3[−r³/n−r³/(3n)]/r⁴=4/(nr).  
**Artifacts:** REVIEW.tsv row 116. Parent RESULTS_INDEX.md:943 REPORT.md:2029-2041 prefixwidth.py:1-end. K~16/(27n) so nearest geometric width shifts log₃ n+O(1) in iterated limit. turns/prefixwidth.txt j=14 and turns/wordseries.txt j=18. Finite offset scan only.  
**Priority:** high

**R-THREE-117 | TWO-159 Adaptive minority comparison cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 158 flip comparisons by rank reflection. Product of rising k−s and falling s concatenates numerator. Last min(m,d+1) cuts suffice.  
**Artifacts:** REVIEW.tsv row 117. Parent RESULTS_INDEX.md:949 REPORT.md:2056-2073 sparsecuts.py:1-end. Each polarity cache advances at most d+O(1) when selected as minority. Encoding O(n+(d+1)min(m,d+1)), decoding n evaluations. turns/sparsecuts.txt 5115 matches and 200-letter summands.  
**Priority:** high

**R-THREE-118 | TWO-160 Uniform linear forecast precision**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 161–162 suffix rectangles give uniform constants. Seed comparison via 119 extremal branch and order reversal. Measurement error <half gap preserves pivot or terminates.  
**Artifacts:** REVIEW.tsv row 118. Parent RESULTS_INDEX.md:955 REPORT.md:2074-2081. Pigeonhole 2^n probabilities in unit interval requires linear trits. Bases 49 or 16 sufficient, improved by 164–165.  
**Priority:** high

**R-THREE-119 | TWO-161 Continuous rectangle propagation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Ordered pair determinants propagate without cancellation. A then k−1 B normalized kernel k(1−x−s)₊^(k−1), large-large term absent a.e. Both off-diagonal integrals ≥(1/4)^k.  
**Artifacts:** REVIEW.tsv row 119. Parent RESULTS_INDEX.md:961 REPORT.md:2082-2102. Initial B uses shifted sources giving diagonal integrals instead. Initial W≥2^(1−N)/4, terminal area times separation ≥1/64 and denominator ≤1. Thus 16^−n/1000 safe.  
**Priority:** high

**R-THREE-120 | TWO-162 Discrete rectangle propagation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked q=max(1,floor(m/4)). Product change in first factor ≥1/4, remaining larger factors ≥1/2. Each contiguous supported q entries sum at least binomial(q+k−1,k) by hockey stick.  
**Artifacts:** REVIEW.tsv row 120. Parent RESULTS_INDEX.md:967 REPORT.md:2103-2108. Divide by maximum row sum gives ≥(q/m)^k each strand. m=2,3 endpoint pairs still supported. q/m≥1/7 yields prefactor ≥1/980. 160 follows.  
**Priority:** high

**R-THREE-121 | TWO-163 Continuous closest pair through sixteen letters**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Pure A gaps through 16 suggested base three. Opposite successive spectral errors combine by factor four.  
**Artifacts:** REVIEW.tsv row 121. Parent RESULTS_INDEX.md:973 REPORT.md:2109-2112 permgap.py:1-end. turns/permgap.txt depth 16 scaled .12575667. Superseded for global rate by 166 and reversal 167. No control_outcome returned.  
**Priority:** high

**R-THREE-122 | TWO-164 Two independent histories give base-four precision**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Retain opposite halves at L+1 samples. B preserves strands, A swaps. Rescaling removes cross constraints and duplicates the same comparison count, canceling upper denominator C².  
**Artifacts:** REVIEW.tsv row 122. Parent RESULTS_INDEX.md:979 REPORT.md:2113-2134. Initial ≥2^−N(1+v−u), exit (1+y−x)/2. Difference variances ≤1/2 give product expectation of parentheses ≥1/2. Jacobian 4^(−L−1) yields ≥4^−n/32 with equality of bounds at N=1. turns/chainpair.txt checks.  
**Priority:** high

**R-THREE-123 | TWO-165 Finite precision and adjacent-rank averaging**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Finite halves normalized gaps mean ≥1/2 and variance ≤1/8 hence expected product ≥1/8. Adjacent merge with k visits has ≤2^k preimages. Averaging visits ≤(L+1)/q, Jensen bounds C_m/C_2q.  
**Artifacts:** REVIEW.tsv row 123. Parent RESULTS_INDEX.md:985 REPORT.md:2135-2146. Pair merge thereafter costs 2^(L+1), triple alternative 3^(L+1). Squaring gives β=min(9,4·4^(1/q)) odd, four even. Forecast factor ≥4/5 gives 1/10 then 1/90 as β≤9.  
**Priority:** high

**R-THREE-124 | TWO-167 Equal chains beat alternating comparisons**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Compare W,AW versus longest pure A pair in 166. Enumerate all factorizations jk up to first strict win.  
**Artifacts:** REVIEW.tsv row 124. Parent RESULTS_INDEX.md:991 REPORT.md:2177 chainpair.py:1-end. turns/chainpair.txt first 8×8 ratio .9259183341. Tested D=9,27,81 losses preclude direct finite extrapolation. No control_outcome returned.  
**Priority:** high

**R-THREE-125 | TWO-168 Five grouped trits defeat the all-turn spectral extrapolation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 166 discrete denominator C subtracts monochromatic weak chains. Relax strict link to weak gives H. Gap ≤16(T/C)²(H/C²)^(j−1).  
**Artifacts:** REVIEW.tsv row 125. Parent RESULTS_INDEX.md:997 REPORT.md:2179-2192 chainwidth.py:1-end. turns/chainwidth.txt exact first m=78 k=11 for k<150. At m=121 k=12 inverse base 3.1373>3. Sufficient witness only. No control_outcome returned.  
**Priority:** high

**R-THREE-126 | TWO-169 Joint width and memory precision limit**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Choose k=floor min(√n,m^(1/3)), hence k²/m→0. Log rising-product distortion O(k²/m) per block. Removed monochromatic fraction ≤2(1/2+o(1))^k.  
**Artifacts:** REVIEW.tsv row 126. Parent RESULTS_INDEX.md:1003 REPORT.md:2193. 168 raised to floor(n/k) costs o(n) in log, central binomial yields base four. 165 lower exponent approaches same for any joint divergence.  
**Priority:** high

**R-THREE-127 | TWO-171 All odd D≥123 beat the all-turn law by counting**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Strict missed fall reduces available ranks by one. Forget previous link to bound bad extensions by H S_(j−2). With z=H/T²<.01, ratio recurrence 1−z/r sends .25 to ≥.96 then ≥1−1.5z.  
**Artifacts:** REVIEW.tsv row 127. Parent RESULTS_INDEX.md:1009 REPORT.md:2197-2220 chainbound.py:18-end. Inverse growth >1/z−3. Log derivative positive since 9(m−1)>m+18 for k=10. turns/chainbound.txt first sufficient m=61.  
**Priority:** high

**R-THREE-128 | TWO-172 D=121 by iterated positive comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Prefix then suffix sums preserve strict ratio by nested weighted averages. Positive exterior action iterates b∧a upper and a lower so distance O((U/L²)^j).  
**Artifacts:** REVIEW.tsv row 128. Parent RESULTS_INDEX.md:1015 REPORT.md:2221-2231 chainbound.py:1-17. turns/chainbound.txt exact rational comparisons at m=60 k=9,10 positive. D=121 combined with 171 covers larger widths.  
**Priority:** high

**R-THREE-129 | TWO-192a Unrestricted large-width optimizer**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 192 optimizes constant periods only. 201 excludes all other periodic maximizers asymptotically.  
**Artifacts:** REVIEW.tsv row 129. Parent RESULTS_INDEX.md:1123 REPORT.md:2464-2493,2611-2640. chain.md covers switch penalties. Finite onset separate. No control_outcome returned.  
**Priority:** high

**R-THREE-130 | TWO-193 Long-chain mixing strictly loses**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 194 trace limits plus 195 and 196. Each unequal join loses Ω(1/min length) against pure product even if switches sparse.  
**Artifacts:** REVIEW.tsv row 130. Parent RESULTS_INDEX.md:1129 REPORT.md:2490-2499. chain.md. Choose fixed cutoff with exp loss smaller than gain, then m large. Length truncation compares to best pure even if shortened list constant.  
**Priority:** high

**R-THREE-131 | TWO-194 Local cyclic representation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Two-row staircase minor is 1 exactly for interlacing. Pair low i with high i+1, shift strict boundary by one yielding H. Remaining events use adjacent lists.  
**Artifacts:** REVIEW.tsv row 131. Parent RESULTS_INDEX.md:1135 REPORT.md:2500-2518. Subset shift to distinct positions magnifies tolerance by ≤1+C. Falling factorial success moments ≤p^d give exponential tails. Removing two neighboring tests then restoring costs ≤.8^−2<2 even conditioning on arbitrary subset.  
**Priority:** high

**R-THREE-132 | TWO-195 Unequal join gain**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Differentiate log increment to get −(m−2)/[(m+s−1)(s+1)]. Summing over squared length mismatch gives Ω((a−b)²/(a+b)) under cap.  
**Artifacts:** REVIEW.tsv row 132. Parent RESULTS_INDEX.md:1141 REPORT.md:2519-2534. At ratio>2 moving levels through .55 gives slope difference ≥(1/.55−.5/.45−o(1))a/m before bounded log denominator. Linear gain absorbs log splitting cost. chain.md.  
**Priority:** high

**R-THREE-133 | TWO-196 Uniform switch cost and length truncation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Ramp gap ≥1/3 dominates 2/40 plus mesh. Delete only tests touching switches, restore via 194. Bounded overlap charges O(exp(−c l)) per switch against 195.  
**Artifacts:** REVIEW.tsv row 133. Parent RESULTS_INDEX.md:1147 REPORT.md:2535-2550. At k=40m, 2log(41e)<20 log2 and successive squared binomial ratio ≤(41/40)²<2. Compound dominates shortened by nonnegative staircase minors and diagonal ones. chain.md.  
**Priority:** high

**R-THREE-134 | TWO-197 Exact finite switching comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Adjacent minor normalized by product of neighboring scalar coordinates is a ratio difference. Summing differences then undoing scaling gives s r²/t² and u t²/r².  
**Artifacts:** REVIEW.tsv row 134. Parent RESULTS_INDEX.md:1153 REPORT.md:2551-2554 mixcheck.py:1-end. chain/mixcheck.txt exact Fraction upper endpoint below 1 all 21 cases after nine period iterations. Does not determine asymptotic cutoff.  
**Priority:** high

**R-THREE-135 | TWO-198 Bounded monotone runs give uniform precision slack**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Rank conditioning leaves summed tails nt. Downset shrinking costs ≤(2K+1)t per coordinate. Reflect first path so cross inequalities are increasing, finite soft-order weights log-supermodular.  
**Artifacts:** REVIEW.tsv row 135. Parent RESULTS_INDEX.md:1159 REPORT.md:2555-2576. chain.md derives strict net widening after rounding and jitter. Both directions needed on cycles for positive volume.  
**Priority:** high

**R-THREE-136 | TWO-199 Attachment cost to a peak or valley**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Raise upper-lane successor set toward fixed top, lower reflected predecessor set toward bottom. Stronger overlap scaling preserves order since contraction increases up-setwise.  
**Artifacts:** REVIEW.tsv row 136. Parent RESULTS_INDEX.md:1165 REPORT.md:2577-2590. Jacobian log loss −l log(1−(δ+σ+3ε)/a) gives 2δl+O(l(δ²+σ+ε)). Tip margins exceed one rank. chain.md.  
**Priority:** high

**R-THREE-137 | TWO-200 Open long-cluster allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Free end replaces half log H(2L) by sorted count on expanded lane. Multiplying successive level gains 1+L/u costs at most half log(2L+1) baseline.  
**Artifacts:** REVIEW.tsv row 137. Parent RESULTS_INDEX.md:1171 REPORT.md:2591-2610. chain.md. For L>2K derivative ≥cδ absorbs O(εL) strips, remaining log loss maximized at O(1/δ)=O(K) or endpoint. Repeated copies isolate end charges.  
**Priority:** high

**R-THREE-138 | TWO-201a Onset and ties remain open**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 201 uses sequential unspecified thresholds. 202 leaves possible adjacent ties.  
**Artifacts:** REVIEW.tsv row 138. Parent RESULTS_INDEX.md:1177 REPORT.md:2611-2619,2641-2648. 203 tests pure lengths only. Finite unrestricted onset unknown here. No control_outcome returned.  
**Priority:** high

**R-THREE-139 | TWO-202 No skipped periods asymptotically**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 191–192 exponential relative approximation in optimizing band. Exact consecutive factorial ratios yield kΔF−F=.5(log(πk)−1)−k²/m+o(1).  
**Artifacts:** REVIEW.tsv row 139. Parent RESULTS_INDEX.md:1183 REPORT.md:2641-2668. chain.md differences in k and m have opposite signs. Width overshoot negligible versus next length deficit, spacing ∼2M_k/k so no skipped length or nonadjacent tie.  
**Priority:** high

**R-THREE-140 | TWO-203 Best constant period through half-width 1000**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Primitive compounds via diagonal and unit-index moves force positive simple roots. Alternating partial bounds use decreasing coefficient ratios. a+2c>T excludes unaccounted larger root. Rational cross powers decide.  
**Artifacts:** REVIEW.tsv row 140. Parent RESULTS_INDEX.md:1189 REPORT.md:2669-2684 stairs.py:1-end chainpoly.py:6-7. chain.md and chain/stairs.txt match 941 rows, unique pure winners 9..47. Monotone tail ratio bound excludes all later lengths. k=2 below 3.  
**Priority:** high

**R-THREE-141 | TWO-205 Sharp finite-history correction to two-bit precision**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Continuous minimum log(4^n δ_n). 206 and 207–208 match at J³=6π²n/log n.  
**Artifacts:** REVIEW.tsv row 141. Parent RESULTS_INDEX.md:1195 REPORT.md:2687-2698. chain.md substitute π²n/J²=J log n/6 yielding half (6π²)^(1/3) coefficient. Relative asymptotic of log correction.  
**Priority:** high

**R-THREE-142 | TWO-206 Sine-square chain design**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 166 disjoint sorted joins give D with zero endpoint lengths. arctanh t≤t/√(1−t²) by derivative comparison gives upper energy. Rounded sine-square lengths sum n.  
**Artifacts:** REVIEW.tsv row 142. Parent RESULTS_INDEX.md:1201 REPORT.md:2699-2724. Minimum ideal ∼log n/3. Perturbation energy ≤4J, cross term O(√(JT))=o(T). Sine eigenvalue yields π²n/J² and Stirling logs J log n/3. chain/taper.txt.  
**Priority:** high

**R-THREE-143 | TWO-207 Open-path gain accounting**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 161 reduces to extremal pair. Continuous 198–201 free-lane gain linear beyond 2K. Tip weights ≥constant times (2/5)^N leave N log(8/5).  
**Artifacts:** REVIEW.tsv row 143. Parent RESULTS_INDEX.md:1207 REPORT.md:2725-2756. chain.md separates fixed K charges from arbitrary selected comparable D−C. Unbalanced gain linear since log1.1+.5log.9>0. All discarded lengths except comparable interiors cost Ω_K(1) per sample.  
**Priority:** high

**R-THREE-144 | TWO-208 Dirichlet energy lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 207 permits O_K(T) runs. Square-root clipping removes squared change ≤O_K(T)n^(2/3)/log²n=o(n). Active lengths dominate T so touch only comparable edges of vanishing relative mismatch.  
**Artifacts:** REVIEW.tsv row 144. Parent RESULTS_INDEX.md:1213 REPORT.md:2757-2774. chain.md. Stirling contributes ≥(1/3−o(1))log n per incident edge. Positive runs have two zero neighbors, sine eigenvalue bounded below by that for J. J diverges by energy budget.  
**Priority:** high

**R-THREE-145 | TWO-209 Tapered 4096-letter design**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 206 explicit integer list. Log multiplicities 4+2n+2Σ(k−1) on 2, minus log binomials and twice logs of 2^(k−1)−1.  
**Artifacts:** REVIEW.tsv row 145. Parent RESULTS_INDEX.md:1219 REPORT.md:2775-2778 taper.py:1-end. chain/taper.txt SAMcalc 3.1 native_log 72 trits all four sizes. n=4096 J=31 [127.769317711012,127.769317711013] upper certificate. First import path fixed before replay.  
**Priority:** high

**R-THREE-146 | TWO-210 Native formal log of the 4096-letter bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 209 list translated into exact log terms. 211 local expanded copy overwritten, use native_payload.  
**Artifacts:** REVIEW.tsv row 146. Parent RESULTS_INDEX.md:1225 REPORT.md:2779-2781 taper.json taper.full.json. taper.submitted.json chain/native.json THREE_TAPER 192 bits GEN5_LOG_EXPRESSION COMPLETED EXACT_LOG_EXPRESSION exact_zero false 77 atoms 432 gcd splits 0 expanded powers matching TWO_TAPER4096. No control_outcome returned.  
**Priority:** high

**R-THREE-147 | TWO-269 Low-cost restoration of omitted comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 268 order graphs. Leaving a directed interior requires a collar. Only one low-high crossover possible so a different long run is reachable only across one reversed edge or via z. Same-run exits compare corresponding ends.  
**Artifacts:** REVIEW.tsv row 147. Parent RESULTS_INDEX.md:1531 REPORT.md:3617-3647. paths.md reconstructs margins and triangular injection. O(p(h₀+1)) touched vertices. Summable ranked limiting fractions imply p times next tends to zero.  
**Priority:** high

**R-THREE-148 | TWO-270 Square cancellation and bipartite bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 267 square terms cancel twice for common, once auxiliary. Each joined list adds rt. Scalar alignment cancels one possible initial merger.  
**Artifacts:** REVIEW.tsv row 148. Parent RESULTS_INDEX.md:1537 REPORT.md:3648-3655. Remaining edges skip two indices or attach auxiliary leaf. Alternating colors in each path bound by XY≤(X+Y)²/4≤n²/4. Unmarked terms O(n h₀) by degree ≤2. paths.md.  
**Priority:** high

**R-THREE-149 | TWO-271 Exact two-turn witness**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Strict concatenation removes η=H(a+b)/(S(a)S(b)). Terminal unused gap means change from (m−1)/(b+1) to (m−2)/(a+b+1). Conditional correction η/(1−η) times 2/(2m+1).  
**Artifacts:** REVIEW.tsv row 149. Parent RESULTS_INDEX.md:1543 REPORT.md:3656-3666 joinwitness.py:1-end. turns/joinwitness.txt 484 pairs each of seven models. m→∞ gives a/[(b+1)(a+b+1)(binomial(a+b,a)−1)]. Balanced a,b attain 1/4. No control_outcome returned.  
**Priority:** high

**R-THREE-150 | TWO-272 Sharp law for n=o(m)**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 267 log remainder O(n³/m²)=o(n²/m). Unbounded n²/m still o(n), so weighted exceptional event exp(−cn+O(n²/m)) negligible.  
**Artifacts:** REVIEW.tsv row 150. Parent RESULTS_INDEX.md:1549 REPORT.md:3667-3670. Bounded including vanishing n²/m uses mean absolute convergence and exponential Lipschitz. Subsequences exhaust. paths.md.  
**Priority:** high

**R-THREE-151 | TWO-273 Nonlinear width regime**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 274 replaces square by mF(k/m). Mixed difference integral kernel 1/(1+u+v) nonnegative. 275 realizes each finite path and bounds all component ratios.  
**Artifacts:** REVIEW.tsv row 151. Parent RESULTS_INDEX.md:1555 REPORT.md:3671-3684. Min/m tends zero by fixed pair and nonnegative asymptotic. V(s)≤s²/4 by 270, balanced two vertices give ≥s²/[4(1+s)]. paths.md.  
**Priority:** high

**R-THREE-152 | TWO-274 Discrete restoration at linear width**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 269 split sorted portions proportional to lengths. Homogeneous Stirling term preserves leading log. Single descent costs bounded log. Reserve δ margins then shift rounded remainder by vertex height.  
**Artifacts:** REVIEW.tsv row 152. Parent RESULTS_INDEX.md:1561 REPORT.md:3685-3692. paths.md. (m±h)^d₀ sandwich costs O(nh/m), negligible successively. Each long-list Riemann sum mF(k/m)+o(m), bounded collars negligible.  
**Priority:** high

**R-THREE-153 | TWO-275 Paths realize the supremum**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Concatenation adds nonnegative edge. Each partial derivative ≤2log(1+s), so rescaling gives uniform local Lipschitz even before supremum.  
**Artifacts:** REVIEW.tsv row 153. Parent RESULTS_INDEX.md:1567 REPORT.md:3693-3698. 259 with N=1 rising lists rounded to n+1 samples and single reverse links realizes chosen positive path asymptotically. Zero removal harmless. paths.md.  
**Priority:** high

**R-THREE-154 | TWO-276 Finite support and optimal ordering**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At fixed support cap compact simplex, positive entries have common derivative λ. Summing pλ≤2s and scaling sλ≥objective via t²/(1+tu) gives stated support bound.  
**Artifacts:** REVIEW.tsv row 154. Parent RESULTS_INDEX.md:1573 REPORT.md:3699-3708. paths.md threshold adjacency reconstruction via 226. Two sites symmetric, transferring outer mass to new endpoint strictly raises objective.  
**Priority:** high

**R-THREE-155 | TWO-277 Only short supports at the first switch**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 276 rearrange without changing length. For ≥5 sites both neighbors of third ≥t. Third equation forces c≥√(1+t). If t<1, c=(1+b)(t−1+t/b) decreases for b≥t.  
**Artifacts:** REVIEW.tsv row 155. Parent RESULTS_INDEX.md:1579 REPORT.md:3709-3716. c≤t(1+t) implies t²(1+t)≥1. At .754 product <1 and 1.508+√1.754>2.83. t≥1 stronger. paths.md.  
**Priority:** high

**R-THREE-156 | TWO-278 Stationary branches and an unstable alternative**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Outer strict concavity at fixed middle. Three-site derivative numerator (1+s/2)²−b²/4−(1+b)² strictly decreases. Four-site constrained middle sign (b−c)(1−bc).  
**Artifacts:** REVIEW.tsv row 156. Parent RESULTS_INDEX.md:1585 REPORT.md:3717-3734. Unequal bc=1 is minimum since product decreases with separation. Equal b≤1 loses by splitting. b>1 gives a=b²/(1+2b) hence s>8/3. paths.md.  
**Priority:** high

**R-THREE-157 | TWO-289 A single path of macroscopic runs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 274 diagonal extraction gives forest, omitted tail bounded by twice maximum tail mass times s. Unused mass improves an incident vertex, equal positive marginal plus bounded sum forces finite support, joining components strictly improves.  
**Artifacts:** REVIEW.tsv row 157. Parent RESULTS_INDEX.md:1639 REPORT.md:3872-3883. 277–279 leave one 3/4 path. Endpoint marginal strictly below λ via t²(1+t)<1 on winning three and b<1.1 on four. paths.md.  
**Priority:** high

**R-THREE-158 | TWO-290 Tail price from geometric gaps**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At ordinary end adjoining p predecessors contributes p log(1+x) for weak link canceled by scalar extension, (p−1) log for strict. Geometric failure correction pays ≤one factor 1+x. Total charged p≤d.  
**Artifacts:** REVIEW.tsv row 158. Parent RESULTS_INDEX.md:1645 REPORT.md:3884-3926. paths.md gives bounded and growing d checks and disjoint endpoint condition. Macroscopic auxiliary first rank already belongs to strict list and costs no extra factor.  
**Priority:** high

**R-THREE-159 | TWO-291 Bounded integer radius**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Adding d=o(m) samples earns dλ+o(d) exceeding 290 by strict endpoint price. Thus d=0 and 287 AA encoding forced. Restricted Hessian negative by 278 and symmetric derivative.  
**Artifacts:** REVIEW.tsv row 159. Parent RESULTS_INDEX.md:1651 REPORT.md:3927-3936. paths.md. Rounding competitor within O(1/m) normalized and smooth C imply cm e²≤O(e+1/m), so integer distance O(1). No explicit radius.  
**Priority:** high

**R-THREE-160 | TWO-292 Exact all-pairs distortion control**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Identical strict order makes each nonneighbor ratio a convex combination weighted by continuous gaps. Sort exact rational pairs before selecting extrema.  
**Artifacts:** REVIEW.tsv row 160. Parent RESULTS_INDEX.md:1657 REPORT.md:3937-3940 distortenumerate.py:1-end. turns/distortenumerate.txt uses independent triangular actions in turns/popword.py and SAMcalc 3.1 _matvec. n=16 m=2 log peak 6.239237623.., remaining m balanced two turns. No control_outcome returned.  
**Priority:** high

**R-THREE-161 | TWO-293 Alternating long runs shrink finite gaps**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 294–295 fixed compact positive scaled lengths. Each run supplies 1/(1+x_i) curvature ratio, endpoints and internal variances cancel to initial 1/(1+H₀₁) and factors (1+x_next)/(1+H)².  
**Artifacts:** REVIEW.tsv row 161. Parent RESULTS_INDEX.md:1663 REPORT.md:3941-3955. paths.md. j=1 leaves only initial ratio. Uniform o(1) log per vertex allows growing j. turns/shrink.txt.  
**Priority:** high

**R-THREE-162 | TWO-294 Separable corner factors**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Successive kernel ratios have negative log increment x/[(1+x)m]+O((z+1)/m²), continuous log curvature x/m to first order. Integrating across minor rectangle supplies both differences.  
**Artifacts:** REVIEW.tsv row 162. Parent RESULTS_INDEX.md:1669 REPORT.md:3956-3978. paths.md handles tiny real differences and remote support. Log box relative errors O(polylog(m)/m), uniform exponential tails after scalar enlargement. Positive limiting endpoint factors on compact ranges.  
**Priority:** high

**R-THREE-163 | TWO-295 Variance and endpoint factors**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Ordered squared differences sum to variance. Geometric variance q/(1−q)² at q=1/((1+x)(1+y)) divided by 1/(x+y)² gives stated factor.  
**Artifacts:** REVIEW.tsv row 163. Parent RESULTS_INDEX.md:1675 REPORT.md:3979-3988 shrink.py:1-end. Initial covariance divided by mean gives qr/(1−qr), continuous 1/(x₀+x₁). turns/shrink.txt all 15 cases including 54/125 limit and m=128 log −.852782529.. for (1,2,1).  
**Priority:** high

**R-THREE-164 | TWO-296 Most contracting lengths in the alternating family**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Jensen on convex log(1+1/(2z)) at reciprocal lengths bounds total loss by Σψ+O(1)+o(j). Constant lengths attain. Derivative xψ″ changes sign at √2.  
**Artifacts:** REVIEW.tsv row 164. Parent RESULTS_INDEX.md:1681 REPORT.md:3989-4000 shrinkbest.py:1-end. turns/shrinkbest.txt SAMcalc 3.1 scale 80 gives x in (3.07002495558494,3.07002495558495), rate (.14877663668964,.14877663668965).  
**Priority:** high

**R-THREE-165 | TWO-296a Opposite extreme for arbitrary words**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 296 only alternating long blocks compactly scaled. Arbitrary histories can have short links and varying scales.  
**Artifacts:** REVIEW.tsv row 165. Parent RESULTS_INDEX.md:1687 REPORT.md:3999. 349 restricted periods and 356 m=2 address distinct regimes. No control_outcome returned.  
**Priority:** high

**R-THREE-166 | TWO-298 Exterior trace parity in alphabet width**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For m ranks interlacing staircase minors give weak within-lane and strict cross-lane edges, dimension d=2kpr. Reversing labels replaces descent count by d−1−D, giving reversed inequalities at −m since d even.  
**Artifacts:** REVIEW.tsv row 166. Parent RESULTS_INDEX.md:1693 REPORT.md:4005-4029. Run height shifts m−k labels to swap strictness. Chains to both extrema force inverse bounds. Thus P(−m)=P(m−k), and empty p-tuples at 0..p−1 plus strict height k and reflection give all stated zeros. Derivation here.  
**Priority:** high

**R-THREE-167 | TWO-299 Narrow recurrences yield wide characteristic data**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 298 at r=1 needs kp+1 square nodes (m+k/2)^2. Full Krylov order identifies the monic characteristic recurrence and its signed coefficients.  
**Artifacts:** REVIEW.tsv row 167. Parent RESULTS_INDEX.md:1699 REPORT.md:4030-4035 runparity.py. SAMcalc 3.1 replay/runparity.txt all 25 pairs incl kp+1,+3, reflections and k=1 binomial. Width (3^100−1)/2 gives 7733 bits ending 127142736975 at k=p=5.  
**Priority:** high

**R-THREE-168 | TWO-300 Analytic even expansions of the run spectrum**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 298 gives even normalized exterior coefficients. Interpolating d=2kp at 0..d sums inverse denominator moduli to 2^d/d!, with counts ≤binom(d,p)^(2k). Thus A^p(abs(z)+1/p)^d permits normal convergence locally at z=0.  
**Artifacts:** REVIEW.tsv row 168. Parent RESULTS_INDEX.md:1705 REPORT.md:4036-4055. HS step convergence gives trace norm for squares. Differentiating k times excludes kernel. Positive near-diagonal exterior transitions (small moves up then down inside ordered simplex) connect any interior pair by chains. Absolute Rayleigh equality forces one sign and simplicity, hence even implicit branches for fixed index. Argument here.  
**Priority:** high

**R-THREE-169 | TWO-301 Second correction by endpoint and derivative**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Centered product offsets have sum of squares k(k−1)(k−2)/12 so second term is −kh³Kxx/24. For k=2 missing half cell contributes −2fh²/8+2fh²/24. For k≥3 top omission is O(h^k).  
**Artifacts:** REVIEW.tsv row 169. Parent RESULTS_INDEX.md:1711 REPORT.md:4056-4076. Isolated eigenvalue residual O(h²) costs O(h⁴) beyond Rayleigh. Integrating −k∫ff″ with f(1)=0 adds k f(0)f′(0) to twice this endpoint product, yielding 24c=k∫f′²+(k+2)f(0)f′(0). Evenness via 300. Derivation here.  
**Priority:** high

**R-THREE-170 | TWO-302 Opposite signs for two and three**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 301 trial monomials map to (1−x)^(i+k)/binom(i+k,k). Opposite signs and HS square k/[2(2k−1)] minus two lower squares isolate both. Projection error ≤2ρ/(abs(r)−cap), twice this times form norms bounds quadratic errors.  
**Artifacts:** REVIEW.tsv row 170. Parent RESULTS_INDEX.md:1717 REPORT.md:4077-4090 mode2.py. SAMcalc 3.1 replay/mode2.txt k=2 difference in (−.044620,−.044619), k=3 in (1.24235,1.24236), positive through 12. At k=2 second derivative is twice reflection.  
**Priority:** high

**R-THREE-171 | TWO-303 Large run limit of the coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 301 after scaling ε=1/k gives exponential multiplier 1+ε(z−z²/2)+ε²(z²−5z³/6+z⁴/8), exponentially small tail past k^1/8. Compress first correction off constant in sqrt(2)exp(−s) basis to −vvᵀ/8, v=1−2s.  
**Artifacts:** REVIEW.tsv row 171. Parent RESULTS_INDEX.md:1723 REPORT.md:4091-4116. Moments j!/2^j give orthogonal corrections (s−s²)/2 and s/2−5s²/2+s³. In 24c/k³ slopes −3 and −9 give k²/4+O(k) after subtraction. Fixed mode expansion precedes k limit. Independent slope enclosure in replay/modeuniform9.txt.  
**Priority:** high

**R-THREE-172 | TWO-304 Uniform two-mode certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 303 scaled kernel Taylor remainder bounded by next term across cutoff since ninth derivative bounded by falling factorial. Beta moments G_n=n!/∏(2−lz). Second derivative multiplies both basis factors by (1−zs)^−2, hence binomial fourth power in norm error. Rank two caps third singular by z²G₄/2.  
**Artifacts:** REVIEW.tsv row 172. Parent RESULTS_INDEX.md:1729 REPORT.md:4117-4170 modeuniform.py. Checked dropped products and residual division at z=0. Quadratic form errors scale as z^(R−t), dividing by zλ and λ² gives exponents R−2t−1 and R−3t. SAMcalc 3.1 replay/modeuniform9.txt lower endpoint 5.8224579 for 24c_k/k² throughout k≥64.  
**Priority:** high

**R-THREE-173 | TWO-306 Geometric tail beats the bulk loss rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 293 fixed finite list. With u=5−2√6 tangent to r/(1+r) at √6/3 has slope 3u and intercept 2u. Interior optimizer solves (1+r)²+r(1+r)y=2/u.  
**Artifacts:** REVIEW.tsv row 173. Parent RESULTS_INDEX.md:1735 REPORT.md:4175-4200. Envelope derivative u(r²−2)−1/(1+y) is negative by displayed factorization (quadratic negative throughout 0..1+√6). Summing leaves ux_j credit. Scaling to zero before extending geometric tail kills both quadratic losses and final credit. Single link ≤1/4. Derivation here.  
**Priority:** high

**R-THREE-174 | TWO-342 Rounding phase of the best rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 334 uniform third-order error and 341 localization. Curvature gives d²≤O(d/m+1/m²), d=abs(x−q), so complete square in m(x−q) with center −h′/f″.  
**Artifacts:** REVIEW.tsv row 174. Parent RESULTS_INDEX.md:1921 REPORT.md:4967-4986 losspeak.py. Difference of squared distances at two nearest integers is twice half-grid distance, so ambiguity restricted to O(1/m). SAMcalc 3.1 replay/losspeak.txt six roundings incl shift 1.52992025354451.  
**Priority:** high

**R-THREE-175 | TWO-344 Exponential stabilization in fixed-width residue classes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Fixed sufficiently large m and K through smallest winner. 341 deficits bounded via one constant competitor per residue. Finite good grid gives positive minimum nonzero deficit and change penalty. Thus some winning block has Ω(n) repetitions.  
**Artifacts:** REVIEW.tsv row 175. Parent RESULTS_INDEX.md:1927 REPORT.md:5035-5046. Insert/delete d/k copies centrally for d=lcm of winners. 341 contraction makes displacement exponentially small and suffix log perturbations geometrically summable. Two directions bracket centered differences, whose tails remain exponential. No minimal period assumed. Argument here.  
**Priority:** high

**R-THREE-176 | TWO-345 Short candidate exclusion at 100 trits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At 100 trits projection on both sides in opposite Gram matrices costs 8k⁴h² in squares. 301 continuous two-interval compression determinant ≥1/(36·8·144k)>1/(50000k) since crossed minors agree in sign.  
**Artifacts:** REVIEW.tsv row 176. Parent RESULTS_INDEX.md:1933 REPORT.md:5047-5068. k=2 cutoff costs 2h², higher centered products have no linear term, k=1 sine ratio negative. Log bound divided by k/m gives 5·10^10 k^5/m <0.0251 at 10^7. Calculation here.  
**Priority:** high

**R-THREE-177 | TWO-346 Explicit intermediate comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 328 coupled scalar and pair kernels, 10^7≤k≤m/2. Exponential sum E shape eight. Same-argument 10(1+w)² plus derivative 4(1+w)(12+2E) ≤22(4+E)² after multiplying by m. Two bounded factors and prefactor give 200(4+E)².  
**Artifacts:** REVIEW.tsv row 177. Parent RESULTS_INDEX.md:1939 REPORT.md:5069-5078. Fourth shifted moment 8·9·10·11+16·720+96·72+256·8+256<40000. Thus HS errors below 50000/m, top stays within .005 of one in continuous case. Three log payments give objective <.09+.018. Boundary replay/losswinner.txt.  
**Priority:** high

**R-THREE-178 | TWO-347 Explicit large-run remainder**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 334 at x≥1/2. Log expansion on disk R=1/[100(1+W)²] cancels continuous linear term. Outside half disk use actual kernel bound plus coefficient bounds. Exponential moment gives L² cubic constant ≤10^9 sqrt(12·12!·10^12)<10^21.  
**Artifacts:** REVIEW.tsv row 178. Parent RESULTS_INDEX.md:1945 REPORT.md:5079-5098. Complement resolvent differs by ≤2δ/(1−2δ), so λ error ≤4δ³ for δ≤2·10^8/m. Six log terms at 10^29/m³ fit 10^32/m³ even for unbounded x. Arithmetic here.  
**Priority:** high

**R-THREE-179 | TWO-350 Nine among constant lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** checked m=2 characteristic roots θ and −1/θ. 304 first neglected term norm k/[(2k−1)(2k−3)] by integrating x²(1−x)^(2k−4). Rank-one norm divided by error minus one is 2k−4.  
**Artifacts:** REVIEW.tsv row 179. Parent RESULTS_INDEX.md:1951 REPORT.md:5150-5163 lossfive.py. SAMcalc 3.1 replay/lossfive.txt 302 residuals and k=1 exact give winner 9 through 39. Tail log argument at 40 exceeds e² while its log derivative times k stays below two, hence tail ≤.154821.  
**Priority:** high

**R-THREE-180 | TWO-351 Two-sided projection and angle test**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 300 continuous mode positivity. Operator majorants rI+(1−r)P and tI+(1−t)Q give trace c²(1−r)(1−t)+r+t and determinant rt on span, complement rt. Coincident modes give one.  
**Artifacts:** REVIEW.tsv row 180. Parent RESULTS_INDEX.md:1957 REPORT.md:5164-5191. Dividing decreasing-input output by h_(j−1) gives decreasing ratio and changing variables by h_j gives increasing ratio. Opposite covariance under middle square bounds both directions by outer overlap from below, integral sqrt((2i+1)(2j−1))/(i+j). At j=1 outer power zero allowed. Derivation here.  
**Priority:** high

**R-THREE-181 | TWO-352 All joins except length one**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 351 transpose symmetry of constant ends permits mean log. At j=2 project spectral absolute onto w_i. Cauchy gives diagonal ≤C+sqrt((B−C)(1−C)), off-diagonal square ≤B−C². Complement sandwich costs s_i.  
**Artifacts:** REVIEW.tsv row 181. Parent RESULTS_INDEX.md:1963 REPORT.md:5199-5224 fivewide.py fivecert.py fivetail.py. SAMcalc 3.1 replay/fivewide.txt 243 angular cases no failures, replay/fivecert.txt all 88 negative. replay/fivetail.txt at 91 bounds .729266 and .919667, derivative ≤3/i−g/2<0. Equal case by 350.  
**Priority:** high

**R-THREE-182 | TWO-353 Signed transfer between two neighbors**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 351 half-powers remain on both outside joins. For t≥2 sandwich E₁² against sI+(1−s)wwᵀ to bound each squared side by s+(1−s)b. At t=1 preserve sign of E₁ and split at each w.  
**Artifacts:** REVIEW.tsv row 182. Parent RESULTS_INDEX.md:1969 REPORT.md:5225-5250. Subtract d² from each squared column/row norm before multiplying complementary component by sqrt(s). Remaining block ≤sqrt(s_i s_j). Tail 161 via SAMcalc 3.1 replay/fivetail.txt gives .185715 exp(1.56)<1. Extra t−2 copies pay negative l₁ by 350.  
**Priority:** high

**R-THREE-183 | TWO-354 Complete singleton bridge certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 353 signed trial Rayleigh squares lower-bound consumed HS square by opposite extremal modes. Replace through 109. Cross determinant uses exact post-application moments. Entrywise upper bound monotone for nonnegative 2×2 norm.  
**Artifacts:** REVIEW.tsv row 183. Parent RESULTS_INDEX.md:1975 REPORT.md:5251-5264 fivegate.py fivegate2.py fivesand2.py fivesand3.py. SAMcalc 3.1 replay/gate.txt and gate2.txt match both parent tables. replay/fivesand3.txt 5739+6295+686=12720, upper .9992974869 at (137,31), all longer side bounds negative.  
**Priority:** high

**R-THREE-184 | TWO-357 Nine residue limits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 356 bounds exceptions, forcing Ω(n) contiguous nines. Normalize each scalar and ordered wedge power by top growth. Compactify lengths by infinity via 300 rank-one limit.  
**Artifacts:** REVIEW.tsv row 184. Parent RESULTS_INDEX.md:1981 REPORT.md:5302-5309. At each interior ordered output choose small first input and second straddling cutoff so crossed product survives. Thus positive mass persists at all compact limits. Insert/delete nine gives exponentially small centered increment even if adjacency changes, summable by residue. Derivation here.  
**Priority:** high

**R-THREE-185 | TWO-358 One repeat reverses the long-run effect**  
**Status:** Unconditional  
**Summary & key equation(s):** checked For (AB⁸)^j vs dropping initial A, continuous single gap 1/1320 divided by finite 2/1155 gives 7/16.  
**Artifacts:** REVIEW.tsv row 185. Parent RESULTS_INDEX.md:1987 REPORT.md:5310-5313 nines.py lossrows.py. SAMcalc 3.1 replay/nines.txt j=2 log per comparison .010667153576…, 20→40 divide by 180 gives .099214938999… . No control_outcome returned.  
**Priority:** high

**R-THREE-186 | TWO-359 Three signed modes for nine comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** checked K₉ eighth powers on 1,t,t² orthogonalized. Disjoint signed residual intervals consume HS square 9/34 except fourth cap. Negative wedge square gives leading ab, next −ac and remaining ≤max(ad,bc).  
**Artifacts:** REVIEW.tsv row 186. Parent RESULTS_INDEX.md:1993 REPORT.md:5316-5340 ninemodes.py. SAMcalc 3.1 replay/ninemodes.txt X²<.004<Y=.029429404…<X=.06246344…, d/b<.006282 and θ₉^−2<.01205. Both errors o(Y^t).  
**Priority:** high

**R-THREE-187 | TWO-361 Fixed winning templates modulo eighteen**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 360 leaves finitely many ends, 161 extremal branch and interval order give adjacency. Modulo 18 stretch powers advance by two. Cross multiply positive ratios, spectral coefficients absolutely summable by Cauchy–Schwarz.  
**Artifacts:** REVIEW.tsv row 187. Parent RESULTS_INDEX.md:1999 REPORT.md:5358-5365. Only finitely many products above each positive threshold so largest uncancelled positive base determines eventual sign. Zero bases vanish, total cancellation yields ties. Nonadjacent maxima require every constituent maximal. Derivation here.  
**Priority:** high

**R-THREE-188 | TWO-362 A fixed near-optimal margin**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Diagonal contradiction from 360 gives fixed adjacent margin, discard lower limiting scores. Unimodular letter products preserve abs det of (1,1),(N+1,N), giving finite gap 2/(5dd′).  
**Artifacts:** REVIEW.tsv row 188. Parent RESULTS_INDEX.md:2005 REPORT.md:5366-5379. Good endpoint masses comparable to θ₉^(n/9). Shorter neighbor bounded by suffix monotonicity, longer adds bounded prefix. One neighboring bad gap thus has weight comparable from below to total good weight, enforcing fixed loss on any mixed interval. Argument here.  
**Priority:** high

**R-THREE-189 | TWO-363 Two decay scales**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 362 finite good set and 359 expansions. Offset copies multiply coefficients by signed fixed powers. Distinct incoming scalar masses now require separate second-mode terms.  
**Artifacts:** REVIEW.tsv row 189. Parent RESULTS_INDEX.md:2011 REPORT.md:5380-5387. Since X²<Y<X the log remainder is o(Y^h) uniformly on finite list. Both terms switch sign together, forcing lexicographic max at even h and min at odd h. D ties resolved at E scale. Derivation here.  
**Priority:** high

**R-THREE-190 | TWO-86D Incoming constant congruence repaired**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context AA constant ±F(1) can be 2 mod 4. 84 negative conjugate BA permutation excludes n=0 since normalized constant ±2a versus c divisible by four.  
**Artifacts:** REVIEW.tsv row 190. Parent RESULTS_INDEX.md:2101 REPORT.md:1095-1106,1133. Conjugate below −1 forces AA offset n−1 by disjoint open intervals. No control_outcome returned.  
**Priority:** medium

**R-THREE-191 | TWO-93D Preliminary entropy diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Exploratory reverse information at depth seven starts with both last letters in same projective classes per 89–90.  
**Artifacts:** REVIEW.tsv row 191. Parent RESULTS_INDEX.md:2107 REPORT.md:1273 collisionentropy.txt:1-19. Finite lower bound superseded for precision by 92. Equality of limits not inferred. No control_outcome returned.  
**Priority:** medium

**R-THREE-192 | TWO-164a Endpoint Jacobian correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context L transitions have L+1 sample pairs. First handoff missed one Jacobian 1/4.  
**Artifacts:** REVIEW.tsv row 192. Parent RESULTS_INDEX.md:2179 REPORT.md:5472. 164 corrects 1/8 to 1/32. No control_outcome returned.  
**Priority:** medium

**R-THREE-193 | TWO-173 Run-length screening and unresolved smaller widths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Endpoint proxy ignores interior extrema so cannot certify full comparison. 172 uses all minor ratios.  
**Artifacts:** REVIEW.tsv row 193. Parent RESULTS_INDEX.md:2185 REPORT.md:2232 chainrate.txt chainbound.txt. turns/chainbound.txt m=59 tests 8..10 fail, k=10 threshold 61. See 179–180 for later scope. No control_outcome returned.  
**Priority:** medium

**R-THREE-194 | TWO-204 Root isolation stopped at 167**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context T/2 lower endpoint gave uncertainty at larger scale than second root at 167.  
**Artifacts:** REVIEW.tsv row 194. Parent RESULTS_INDEX.md:2203 REPORT.md:2685 stairs_first.txt:last. T−2H/T scales with second root. chain/stairs.txt through 1000. No control_outcome returned.  
**Priority:** medium

**R-THREE-195 | TWO-297 First width slope scan in short periods**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Width derivative differences over two repetition counts diagnose cancellation in single blocks. Other periods such as AAB retain slope.  
**Artifacts:** REVIEW.tsv row 195. Parent RESULTS_INDEX.md:2239 REPORT.md:4001-4004 shrinkjet.txt. 300 supplies exact spectral explanation for fixed k. No control_outcome returned.  
**Priority:** medium

**R-THREE-196 | TWO-358b Short exact optima**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At m=2 compare adjacent exact rational slopes after sorting 2^(n+1)−1 words. Nonadjacent slopes are convex averages by positive finite differences.  
**Artifacts:** REVIEW.tsv row 196. Parent RESULTS_INDEX.md:2263 REPORT.md:5314 nines.py lossrows.py. SAMcalc 3.1 replay/nines.txt common strict order n=1..13, maxima 585/67 at 9 and 1796500/126753 at 13. No control_outcome returned.  
**Priority:** medium

**R-THREE-197 | TWO-363D Remaining boundary choices**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 361–363 give eventual finite templates without explicit ends, onset, constants or minimal period.  
**Artifacts:** REVIEW.tsv row 197. Parent RESULTS_INDEX.md:2269 REPORT.md:5358-5387. 358b through 13 cannot determine those. Open selection problem. No control_outcome returned.  
**Priority:** medium

**R-THREE-198 | TWO-53C Preliminary pruning rule superseded**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Unsupported 300-gap cutoff and negative comparison exponents invalidate preliminary completeness. 53 uses integer 3^j≥2^i and remaining sum bound.  
**Artifacts:** REVIEW.tsv row 198. Parent RESULTS_INDEX.md:2281 REPORT.md:620-635 prune_first.py. suffix.txt verifies revised table and 800 cutoff for k≤6. No control_outcome returned.  
**Priority:** low

**R-THREE-199 | TWO-55D Display truncation corrected**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Truncated previews cannot establish full 55 receipt. Use returned and top-level status.  
**Artifacts:** REVIEW.tsv row 199. Parent RESULTS_INDEX.md:2335 REPORT.md:668 gain.full.json:629-730. Copied local native record gain.full.json directly, corroborates full parent return. TWO_SWITCH3 scope TWO-4. No control_outcome returned.  
**Priority:** low

**R-THREE-200 | TWO-60 Eigenvector arithmetic correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context D(Mf)=(1213439−1899793)−2(472960−740479)=−151316, not negated D(M(1,1)).  
**Artifacts:** REVIEW.tsv row 200. Parent RESULTS_INDEX.md:2341 REPORT.md:736 barriercheck.txt:1. suffix.txt valuation two retains d≥−2 in 59. No control_outcome returned.  
**Priority:** low

**R-THREE-201 | TWO-60C Continued fractions of the first powers**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Repeated interior digits of M^k(3) for k=1..4 encode repeated matrix action.  
**Artifacts:** REVIEW.tsv row 201. Parent RESULTS_INDEX.md:2347 REPORT.md:736 barriercheck.txt:3-6. Continued fraction uniqueness does not enforce A,B spelling, hence no exclusion for k>6. 58 uses separators instead. No control_outcome returned.  
**Priority:** low

**R-THREE-202 | TWO-93 Bin endpoint exception**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context At z=1/2 ratio one gives undefined 2/(r−1); endpoint atom zero by 69.  
**Artifacts:** REVIEW.tsv row 202. Parent RESULTS_INDEX.md:2365 REPORT.md:1273 dimprobe.py:9-14. Return two zero vectors before inverse. irr/dimension.txt partitions sum to one by assertion. No control_outcome returned.  
**Priority:** low

**R-THREE-203 | TWO-170 Overlap approach and short links**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Widening halves treats short links as local but 166 forces entire sorted chains through one edge.  
**Artifacts:** REVIEW.tsv row 203. Parent RESULTS_INDEX.md:2407 REPORT.md:2195. Interlacing upper bound rules out uniform smaller precision base. No control_outcome returned.  
**Priority:** low

**R-THREE-204 | TWO-304a Insufficient rank**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Rank six error cannot separate second slope in 304. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 204. Parent RESULTS_INDEX.md:2413 REPORT.md:4117-4129 modeuniform.py. SAMcalc 3.1 replay/modeuniform6.txt error upper 16.6753246, lower-bound interval crosses zero and assertion fails. Superseded by rank nine.  
**Priority:** low

**R-THREE-205 | TWO-355a Isolation and directed bound**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 0.22 exceeds 2/(3π), while 0.13 covers 2/(5π) and isolates second. Directed (3,1),(6,2) still positive.  
**Artifacts:** REVIEW.tsv row 205. Parent RESULTS_INDEX.md:2449 REPORT.md:5265-5269 fiveband.py fiveband2.py. 352 symmetric and 353 bridge required. No control_outcome returned.  
**Priority:** low

**R-THREE-206 | TWO-355b Truncated half-products**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Truncated 512-cell midpoint half-products still positive both ways (4,1).  
**Artifacts:** REVIEW.tsv row 206. Parent RESULTS_INDEX.md:2455 REPORT.md:5270 fiveprobe.py. Approximation motivates keeping signed middle 353. No control_outcome returned.  
**Priority:** low

**R-THREE-207 | TWO-355c Moment relaxations**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context At (3,2) successive moment relaxations move −.202217 toward −.190774.  
**Artifacts:** REVIEW.tsv row 207. Parent RESULTS_INDEX.md:2461 REPORT.md:5271 fivearrow.py fivearrow2.py fivearrow3.py. Pilot superseded by exact 352. No control_outcome returned.  
**Priority:** low

**R-THREE-208 | TWO-355d Crude bridge bounds**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Unsubtracted s+b leaves 5..8 positive. Maximal cross bound at (6,6) exceeds 1.84.  
**Artifacts:** REVIEW.tsv row 208. Parent RESULTS_INDEX.md:2467 REPORT.md:5272 fivebridge.py fivecheck.py. 353–354 retain (1−s)b and actual signed d. No control_outcome returned.  
**Priority:** low

**R-THREE-209 | TWO-355e Loose side cap**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Loose longer-string side costs near 40..51 positive.  
**Artifacts:** REVIEW.tsv row 209. Parent RESULTS_INDEX.md:2473 REPORT.md:5273 fivegate.txt fivegate2.txt. 354 replaces overlapping rows by signed Rayleigh cap through 109. No control_outcome returned.  
**Priority:** low

**R-THREE-210 | TWO-355f Wrong integrated power**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Discard eleven flags through 111. At l=1,x=1/2 wrong numerator 1−x²=3/4 versus (1−x)²=1/4.  
**Artifacts:** REVIEW.tsv row 210. Parent RESULTS_INDEX.md:2479 REPORT.md:5274 fivesand.py fivesand2.py. 354 applies exact step before moments via fivesand2.py, extending pilot through 118 to 160. No control_outcome returned.  
**Priority:** low

**R-THREE-211 | FOUR-01 Error tomography**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Uniform phase u on q real cyclic cells, m samples. Substituting v=(u+i)/m selects km and multiplies by m, jump integration divides by 2πikm. Parseval doubles positive terms.  
**Artifacts:** REVIEW.tsv row 211. Parent RESULTS_INDEX.md:7 REPORT.md:53-62. Tail dilation norm ≤ζ(2)−1<1 even when residues merge. Inverse DFT gives D and expanding differences gives Δ²H=2D, H₁=D₀. At q=2 E₁=(x₁−x₀)²/4. Derivation here.  
**Priority:** highest

**R-THREE-212 | FOUR-06 Sharp integer profile separation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 05 Parseval gives squared norm ≤5.76. Even fixed points cost ≥6 with balance. Remaining two opposite unit pairs give difference F(md/q)−F(me/q) by 02.  
**Artifacts:** REVIEW.tsv row 212. Parent RESULTS_INDEX.md:13 REPORT.md:83-98. Distinct kernels allow ≥2/9. Same order n, multiplier a=2 gives (n−1)(n−3)/(4n²) increasing from 2/25. For a≥3 ceiling n/(4a) ≤n/(2a), both endpoint values ≥1/9. Stretching 10000 and 11000 keeps order five, midpoint ambiguous. Calculation here.  
**Priority:** highest

**R-THREE-213 | FOUR-193 Polynomial encoder above .651**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 168 order-one multiplier gives four roots separated by weight and even-site parity. 186 select R independent columns or switch to w−2. Pigeonhole leaves ≥floor((w−1)/8)−1 columns, removing correction at zero loses ≤1 dimension. r<R leaves >2log₂n independent relations.  
**Artifacts:** REVIEW.tsv row 213. Parent RESULTS_INDEX.md:19 REPORT.md:1836-1851,1792-1825. Nonzero conditional branch counts implement averaging. 189 folded U injective off endpoints, d≤e+c+1 bounds affine Y freedom by e/2+c+2. 194 combined radix fits secondary family, public weight prevents recursion. Linear solves and interval bit lengths polynomial. rings/escape.py audit.  
**Priority:** highest

**R-THREE-214 | FOUR-445 Unique seven-level multiplication table**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 446–449 force period 21, δ magnitude 2/21 and 440 table, no weight cap.  
**Artifacts:** REVIEW.tsv row 214. Parent RESULTS_INDEX.md:25 REPORT.md:4365-4372. Repeating each cell k times inserts zero jumps away from multiples of k, preserving every scan. Swapping changes δ only by sign.  
**Priority:** highest

**R-THREE-215 | FOUR-382 Optimal fixed-radius observation law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 383–384 balance C Pr(F>2c) against one, strict directions. 352,358 ensure continuity and a.e. derivative zero.  
**Artifacts:** REVIEW.tsv row 215. Parent RESULTS_INDEX.md:43 REPORT.md:3672-3704. Finite hits force F arbitrarily low. Initial misses plus Markov on tail permit F near one. Hence C=1 fails even at tiny fixed positive c, c≥1/2 has no visible fraction.  
**Priority:** highest

**R-THREE-216 | FOUR-05 Uniform noise margin**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 01 absolute convergence permits regrouping Möbius inverse at every composite q. Squarefree weight ζ(2)/ζ(4) times 2π² gives 30.  
**Artifacts:** REVIEW.tsv row 216. Parent RESULTS_INDEX.md:55 REPORT.md:75-82. Inverse DFT omits zero frequency so 1/60 errors give ≤(q−1)/(2q)<1/2 even at equality. Round integral D before H recurrence. Derivation here.  
**Priority:** highest

**R-THREE-217 | FOUR-08 Correction at the optimal radius**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 05 squared error <1.44 allows two ordinary edits costing ≥.5 apiece or one fixed edit costing ≥1. Double steps cost ≥4.5. 06 separates zero-sum lattice at strict radius.  
**Artifacts:** REVIEW.tsv row 217. Parent RESULTS_INDEX.md:61 REPORT.md:103-110 robust.py. SAMcalc 3.1 rings/robust.txt q=2..9 all 14040 signed perturbations ±.0399 pass. Candidate count 1+2h+4 binom(h,2) with h folded length including zero. No control_outcome returned.  
**Priority:** highest

**R-THREE-218 | FOUR-10 Exact one-site measurement improves separation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 05 with equal E₁ and squared spectrum <8+√2 leaves norm ≤8 even. Monotone F excludes two distances incl fixed points. Four unit pairs imply Gram diagonal eight. Two-site and induced path tests force cliques with negative triangle products, zero sum yields 9I−11ᵀ.  
**Artifacts:** REVIEW.tsv row 218. Parent RESULTS_INDEX.md:67 REPORT.md:111-126. 12 repair essential. Mod two B*B forces bijective doubles onto eight nonzero subgroup elements. Since R³=9R, mod three each tripling fiber sums to zero. Preimages doubling to ±h of order three are opposites with same triple and sign, no third since zero double absent. ±2 impossible even for shifted lifts. Argument here.  
**Priority:** highest

**R-THREE-219 | FOUR-14 Marker reads ordered bits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 01 marker at 0 and payload in 1 mod 3 at q=3n. Weight w≤q/2 for n≥2, hence E₁ determines w. Directed correlation w−H/2 at 3i+1 receives only bit i.  
**Artifacts:** REVIEW.tsv row 219. Parent RESULTS_INDEX.md:73 REPORT.md:137-144. Isolation forces A,−A,A−A disjoint, last contains A−a. Equality gives subtraction closure of translate, hence index three coset. At n=2 full weight reaches exactly half. Derivation here.  
**Priority:** highest

**R-THREE-220 | FOUR-15 Noisy marker decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 14 three counts 1,k,0 give E(n)=2(k²−k+1)/9. Distinct k except 0,1 separated ≥4/9. Equal k via 10. For 0 vs 1 adjacent marks use 06 formula at floor(q/2), ≥4/27 for odd q≥9.  
**Artifacts:** REVIEW.tsv row 220. Parent RESULTS_INDEX.md:79 REPORT.md:145-152. For d≥2 second difference gives B₀=2, B₁≤−1, B_d≥1. Fixed d costs total ≥10, ordinary would require another pair for balance at norm eight. 05 gives √10/30. Try both weights with 13. n=1 fails by complement. Argument here.  
**Priority:** highest

**R-THREE-221 | FOUR-17 Optimal ring length with one marker**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Reflection forbids opposite pairs and distinct sums in A. Half-turn gives ≥4n−4. Otherwise off ±A sum of translation losses equals n(q−3n)+2E for E doubled sites. Each doubling loses an endpoint on any nonzero shift, multiplicity ≤3.  
**Artifacts:** REVIEW.tsv row 221. Parent RESULTS_INDEX.md:85 REPORT.md:157-174. At 3n−2 all losses zero despite E=n. At 3n−1 losses ≥1 then E≥n−1 and losses ≥2 for n≥5, impossible. n=4 modulo 11 doubling orbit size ten. 18 handles n=2,3 with exception {1,2,4} mod 7. 14 supplies upper. Derivation here.  
**Priority:** highest

**R-THREE-222 | FOUR-19 Short-layout uniqueness and first stability bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 17 sum E≤3L over n+r−1 shifts yields E(n+r−7)≤3nr. Then difference set size n+r+2E or smaller is <1.5n. Every difference occurs >n/2 times by intersecting translates.  
**Artifacts:** REVIEW.tsv row 222. Parent RESULTS_INDEX.md:91 REPORT.md:179-194 optimal.py. Two differences share a start, proving subtraction closure. Index strictly between two and four, nonzero coset forced by disjoint negatives. rings/optimal.txt q=3n counts 12 then 2,2,2,2 for n=4..8. 20 strengthens range.  
**Priority:** highest

**R-THREE-223 | FOUR-20 Sharp rigidity threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 17 excludes half-turn for n≥15 below 7n/2. A−a has ≤1 positive and ≤2 negative exceptional differences by doubling. Two translates overlap in ≥n−r−6≥2 even n=15,r=7.  
**Artifacts:** REVIEW.tsv row 223. Parent RESULTS_INDEX.md:97 REPORT.md:195-202. Every difference occurs twice, excluding doubling differences with unique representation. Apply 19 subgroup argument. At q=7h classes 1,3 avoid 6,4 and differences 0,2,5. Differences generate by 2,7 so no mod-three coset containment. Calculation here.  
**Priority:** highest

**R-THREE-224 | FOUR-21 Divisor law for direct isolation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 14 disjoint A,−A,A−A. Smallest minimizer of additive boundary has exterior of at least same size by duality. Intersecting translates have proper expanded union and minimizing intersection by submodularity, hence equal. If κ≤size(S)−2, missing <h sites in occupied cosets fills all difference cosets, contradicting aperiodicity.  
**Artifacts:** REVIEW.tsv row 224. Parent RESULTS_INDEX.md:103 REPORT.md:203-229. Quotient stabilizer size h, k occupied classes. d=q/h satisfies 4k−2<d<4k above quarter rate. Thus least prime p≡3 mod 4 dividing q gives best q(p+1)/(4p), attained lifting small odd representatives. Without p first floor(q/4) odds work. rings/capacity.txt.  
**Priority:** highest

**R-THREE-225 | FOUR-23 Exact unrestricted marker capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 17 filters leave C_a=b_a(1+b_2a) except half-turn 2b_a. At δ=4n−q≥5 a doubling edge gives unique translated intersection. Union in B bounds δ≤5 odd or 6 even since two preimages exclude source plus half-turn. Equality by parity.  
**Artifacts:** REVIEW.tsv row 225. Parent RESULTS_INDEX.md:109 REPORT.md:234-267. Even case predecessor and successor force bijection contradicting total indegree three. Odd cover forces −3a,4a present and equal, then a 3-cycle cannot alternate at nonzero B. B={0} permits q=7. Thus q≥8 capacity max(21,1+floor(q/4)), weight identifiable. Constructions verified rings/flexible.txt, q=2,3 weights separate only at two and 18 covers 4..7.  
**Priority:** highest

**R-THREE-226 | FOUR-25 Asymptotically optimal two-marker rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Reflection exchanging two markers has at most two fixed points, so floor(q/2) payload bound. At q=2p odd prime, X₀=1,X₁=0. Odd lags give S=X+RX, even lags T after subtracting impulse. X RX=zT hence S²−4zT=(X−RX)².  
**Artifacts:** REVIEW.tsv row 226. Parent RESULTS_INDEX.md:115 REPORT.md:272-281. In rational quotient by prime geometric polynomial (Eisenstein after shift), square determines sign, mean zero completes representative and A₀ pins sign. Thus p−2 bits, including p=3. Alternative derivation here.  
**Priority:** highest

**R-THREE-227 | FOUR-26 Exact sign recovery from cyclic power**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 25 u=z−1 shifted geometric sum reduces to u^(p−1) mod p. Anchors preclude zero residue for A. Subtract f(0)/p times monic relation then divide by u. Injectivity and nonzero residual constant mod p give exactly 2r divisions for square.  
**Artifacts:** REVIEW.tsv row 227. Parent RESULTS_INDEX.md:121 REPORT.md:282-298 prime.py. Series recurrence divides by 2l₀ nonzero even p=3. Restore constant via reflected fixed point and sign via anchor. O(p²) after B. SAMcalc 3.1 rings/prime.txt 2+8+32+512+50=604, r=5 at eleven.  
**Priority:** highest

**R-THREE-228 | FOUR-29 Optimal interleaved ternary layout**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 25 n=3^a. Zero pins cost n/(3d)+(n/d−1)/2+(d−3)/2. At m=3h>d compare folded A₀>0≥A_h, orienting each Eisenstein factor 1+z^h+z^(2h).  
**Artifacts:** REVIEW.tsv row 228. Parent RESULTS_INDEX.md:127 REPORT.md:309-329. Product telescopes to (z^n−1)/(z^d−1), so differences d-periodic. Pinned reflected pairs and self-pair kill all. c(3d)−c(d)=d−5n/(9d) changes sign at optimal 3^ceil(a/2). n=9 costs two. Lower via 30. Derivation here.  
**Priority:** highest

**R-THREE-229 | FOUR-30 Matching obstruction by reflected fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 29 largest unprotected m=3h, t=n/m. Free class-1 site with zero gives symmetric anchor mod m, forcing (m−3)/2 other pins. Else anchor 0,h,2h folds periodically mod h. Two free child pairs allow reflected full fibers with equal parent totals.  
**Artifacts:** REVIEW.tsv row 229. Parent RESULTS_INDEX.md:133 REPORT.md:330-341. Two blocks per ordinary nonanchor parent pair plus one self block give h−2, L=t+(t−1)/2+h−2. L−c(m)=2t/3−m/6−1/2≥0 at m≤3t. L−c(m/3)=m/6−t−1/2≥0 at m≥9t. Ternary powers leave no intermediate case. Derivation here.  
**Priority:** highest

**R-THREE-230 | FOUR-41 Component law for every prime-power list**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 40 one compatible solution at n=p^a. Conditional second moment at level j equals M_j² plus finer variances by zero conditional means. S fixes A_i², forcing all M_j magnitudes.  
**Artifacts:** REVIEW.tsv row 230. Parent RESULTS_INDEX.md:169 REPORT.md:418-431. At nonzero parent and increment squaring forces shared sign. At zero parent sign resets. Pin last contributing layer at each fixed nonzero site. Components free independently by orthogonality, 2^b solutions including b=0. Derivation here.  
**Priority:** highest

**R-THREE-231 | FOUR-42 Sharp prime-power ambiguities**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 41 odd p shell on 2i−1≡±p^(j−1) mod p^j has zero parent mean and disjoint valuation, only first pinned. Binary first two layers share at most one component, if third adds on remaining zero parents it fills them, preventing a fourth new component.  
**Artifacts:** REVIEW.tsv row 231. Parent RESULTS_INDEX.md:175 REPORT.md:432-439. If both early layers absent, two components already lost. At a=3 signs on 0 vs 1 mod 4 and 2,3 vs 6,7 mod 8 leave one free. For a≥4 starting layer three free parents recur F↦2(F−2)≥4 after first pair. Hence 2^(a−3). Derivation here.  
**Priority:** highest

**R-THREE-232 | FOUR-44 Integral projection criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 40 signed subset projection v. Binary change requires integral v from X′=X−v. Orthogonality yields sum v_i(v_i−A_i)=0.  
**Artifacts:** REVIEW.tsv row 232. Parent RESULTS_INDEX.md:181 REPORT.md:444-449. Integral v and ternary A make each term nonnegative, forcing 0 or A_i even at A_i=0. Thus coordinate mask and pins require v_i=0. Derivation here.  
**Priority:** highest

**R-THREE-233 | FOUR-45 Cube-free ambiguity graph**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 44 group by prime-free order. Whole group and selected sum p-integral via projection on complementary CRT factor. Among ≤3 nonintegral layers a nontrivial split has singleton side, impossible.  
**Artifacts:** REVIEW.tsv row 233. Parent RESULTS_INDEX.md:187 REPORT.md:450-457. Components orthogonal masks with disjoint supports, one site each necessary and sufficient. At pq independent p and q masks intersect by CRT, leaving at most two components before pin, attained via 27. Derivation here.  
**Priority:** highest

**R-THREE-234 | FOUR-46 Quadratic site changes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 44–45 n=8s odd cube-free s. In four-level group a missing membership pattern yields integral intersection locally, otherwise singleton top layer denominator ≤2 forces same for others. Thus XOR integral. Higher intersections half-integral by crossing pair or laminar decomposition after excluding reference.  
**Artifacts:** REVIEW.tsv row 234. Parent RESULTS_INDEX.md:193 REPORT.md:458-465. Inclusion-exclusion coefficients (−2)^(j−1) then vanish modulo two from j=3. Anchor normalization via global negation adds anchor indicator at nonzero sites, preserving degree ≤2 on complement. Derivation here.  
**Priority:** highest

**R-THREE-235 | FOUR-47 First non-power-of-two list**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 44 enumerate seven active scaled layers modulo 24. Anchor retains four, direct count profiles coincide, X₂=0 eliminates only 101110100110100001100000.  
**Artifacts:** REVIEW.tsv row 235. Parent RESULTS_INDEX.md:199 REPORT.md:466-475 witness.py. SAMcalc 3.1 rings/witness.txt. Below 24 any length with cubed divisor and a distinct prime would be ≥8·3, so 41 or 45 applies. No control_outcome returned.  
**Priority:** highest

**R-THREE-236 | FOUR-50 Exact dyadic layout overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Dyadic 29 analogue. Orient above d by folded 0 vs h, pin residual pairs. 51 lower via missing orders m,h,k and 52 binary child-sum collision test. Additional all-protected step in dyadic.md.  
**Artifacts:** REVIEW.tsv row 236. Parent RESULTS_INDEX.md:205 REPORT.md:486-537 dyad.py. rings/dyad.txt and dyadic.md. Optima 1,1,2,4,7,11 through 64 then min 3n/(2d)+d/2−2. Distinguish restricted search None from collision None.  
**Priority:** highest

**R-THREE-237 | FOUR-71 Symmetric central choice**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 69 divisor bound 2^b. Four fixed outer bits ensure nonzero a+a* independent of central mirrors. Each degree ≥2u divisor of this or x^(2m)−1 with nonzero constant can hit only one candidate.  
**Artifacts:** REVIEW.tsv row 237. Parent RESULTS_INDEX.md:283 REPORT.md:680-692,700-707. Two hits would divide nonzero shifted difference of degree <2u after stripping monomial. Thus ≤2^(b+1) excluded among 2^(b+2). Requires m even, 2u+4≤m. Derivation here.  
**Priority:** highest

**R-THREE-238 | FOUR-72 Same rate without full dictionary**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 71 weight and tag fix aa*. On H=b+4u+2 low rows rank loss ≤m−1−r_Z≤1+g+h<4u+1 by 68. Thus reachable distinct addresses exceed earlier masks. Later pivots vanish there.  
**Artifacts:** REVIEW.tsv row 238. Parent RESULTS_INDEX.md:289 REPORT.md:663-679,708-719. Sign budget ≥w+m−6u−H as three outer ones supplement w. Entropy H₂(2/3)+2/3+1=log₂6 per quarter-length. Candidate visits ≤2^(u+b) times polynomial, factorization separate. Derivation here.  
**Priority:** highest

**R-THREE-239 | FOUR-76 Modulo-eight encoded rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 66 opposite spin tracks. Flipping v changes signed correlations by twice crossing sum, so equality mod eight requires N even then crossing parity N/2. Odd z makes exactly one complement even.  
**Artifacts:** REVIEW.tsv row 239. Parent RESULTS_INDEX.md:295 REPORT.md:734-747,760-771. 78 list bound and 69 tag cost give H₂(.4)+2−.4 log₂(1.5)=log₂(20/3), divide by four. Conditioning Bernoulli .6 on nearest odd weight costs O(sqrt(m)) while reciprocal tail ratio .6√2<1. Counting along dyadic m only. Derivation here.  
**Priority:** highest

**R-THREE-240 | FOUR-77 Two disjoint determining sets**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 76 odd z unit as x^(2m)−1=(x+1)^(2m). Even zero-syndrome v=zc for symmetric even c. Products ce vanish at fixed indices by reflection cancellation and c₀=c_m.  
**Artifacts:** REVIEW.tsv row 240. Parent RESULTS_INDEX.md:301 REPORT.md:748-759. Thus ordinary dot products vanish. Systematic generator [I B] gives BBᵀ=I so two disjoint information sets, Cauchy–Schwarz sums each to (3/2)^d including d=0. Derivation here.  
**Priority:** highest

**R-THREE-241 | FOUR-78 Crossing equations and mean list**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 76 even flip leaves odd complementary support u. Restrict paired translates of u to v. Before restriction rank m−1 by unit, self-orthogonal via 77. Kernel supported on 2m−wt(v) sites has dimension ≤m−wt(v)/2.  
**Artifacts:** REVIEW.tsv row 241. Parent RESULTS_INDEX.md:307 REPORT.md:760-771. Thus probability ≤2·2^(−wt(v)/2) even if inconsistent. Double for complement and sum via 77. Cauchy on list sizes gives ≥2^(m+k)/(4·1.5^d) outputs, stronger than k/4 gain. Calculation here.  
**Priority:** highest

**R-THREE-242 | FOUR-103 47 bits with 5660 bytes of stored table data**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 102 per weight 4096 flag bytes and two threshold bytes, compressed. Reconstruct admitted sorted union locally using same seeded order.  
**Artifacts:** REVIEW.tsv row 242. Parent RESULTS_INDEX.md:373 REPORT.md:969-979 tiny.py tiny_pack.py. SAMcalc 3.1 rings/tiny.txt 172140 orientations, 141241006555136 addresses, 64 matches. rings/flags.xz 5660 bytes excludes executable and working space. No control_outcome returned.  
**Priority:** highest

**R-THREE-243 | FOUR-104 Exact parity label fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Dyadic y=x+x⁻¹, U=1+x^m square zero. Unit folded f makes norm variations Uff*(c+c*) dimension m/2−1, no leading y^(m/2) term by vanishing augmentation. Multiplying by 1+y^(m/4) toggles it for m≥4.  
**Artifacts:** REVIEW.tsv row 243. Parent RESULTS_INDEX.md:379 REPORT.md:980-993. m=2 base eight odd masks norm one. Unit homomorphism gives 2^(m+1) per norm. Valuation k≤m−2 cancels 2^k completions against multiplication kernel. Valuation m−1 and ≥m each have 2^m masks. Derivation here.  
**Priority:** highest

**R-THREE-244 | FOUR-106 Direct 47-bit code**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 105 affine union per orientation, balanced counted once. Sweep 102 thresholds over smaller union sizes per tag.  
**Artifacts:** REVIEW.tsv row 244. Parent RESULTS_INDEX.md:385 REPORT.md:1000-1010 lift_stats.py direct.py. SAMcalc 3.1 rings/lift_stats.txt expanded 162634676436992, shared 148211251544064, full at all 8192 labels for 14,16. rings/direct.xz 4388 bytes. rings/direct.txt 64 round trips. No control_outcome returned.  
**Priority:** highest

**R-THREE-245 | FOUR-108 Forty-seven bits without an external data table**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 107 width depends only on fold and weight. Each admitted orientation gets width·2^23 addresses by 8 high bits and 15 opposite signs. At w=16 one orientation.  
**Artifacts:** REVIEW.tsv row 245. Parent RESULTS_INDEX.md:391 REPORT.md:1021-1037 simple.py formula.py. rings/simple.txt checks all 262144 widths incl missing as zero. SAMcalc 3.1 rings/formula.txt 672 blocks, 140965322948608 addresses, 64 matches. Uses local lift binary regenerated from source. No control_outcome returned.  
**Priority:** highest

**R-THREE-246 | FOUR-109 Exact sign rank balance**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Paired shifts W self-orthogonal by autocorrelation cancellation. In W⊥/W image on T has dimension w−A−r+B=m−r−e, on Z m−r+e. Hence abs(e)≤m−r.  
**Artifacts:** REVIEW.tsv row 246. Parent RESULTS_INDEX.md:397 REPORT.md:1038-1053. At full rank odd w both indicators odd hence outside W. Even m,w odd-lag sum forbids both parity populations even, so indicators again outside W. Both quotient dimensions one. rings/paritylaw.txt.  
**Priority:** highest

**R-THREE-247 | FOUR-113 Exact residual pairing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 111 duplicate ambiguity cancels against V by duality. Invisible folds are in U and annihilate V after orientation correction, hence dimension u₀−rank B. Duplicate freedom v₀−s/2. Complement and occupied indicators kill f on both sides.  
**Artifacts:** REVIEW.tsv row 247. Parent RESULTS_INDEX.md:403 REPORT.md:1080-1095 pairing.py. Subtract from m, yielding m−u₀−v₀+s/2+rank B. Fixed lifts affine by symmetric multipliers. rings/pairing.txt all eligible balanced m=4,8 incl dependent D,E matched. No control_outcome returned.  
**Priority:** highest

**R-THREE-248 | FOUR-117 Six singles defeat the common kernel test**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 113 f=9036 D=3233. x=b₂+b₅ and y=b₁+b₂+b₄+b₅ independent. Rows (x,1+y),(y,0) always rank one for Boolean y though row and column unions span both dimensions.  
**Artifacts:** REVIEW.tsv row 248. Parent RESULTS_INDEX.md:409 REPORT.md:1106-1114 vanish.py. rings/uncommon.txt and rings/vanish.txt 64 rank-14 orientations, determinant y+y². At s≤4 singular residual family must be zero scalar or impossible. No control_outcome returned.  
**Priority:** highest

**R-THREE-249 | FOUR-120 Uniform prescribed-label sampler**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 104 unit recursion. Lag m/2 detects missing bit because higher powers have zero such coefficient. Folded toggle squares to one, pairing compatible and incompatible roots. Uniform lift corrected by linear section preserves uniform kernel.  
**Artifacts:** REVIEW.tsv row 249. Parent RESULTS_INDEX.md:415 REPORT.md:1127-1144 target.py. Free highest completion and two unit preimages give uniform prescribed masks with fair bits. rings/target.txt 100 seeded norms per m=4..128 dyadic, balanced full counts 56,21,7,7,4,1. No control_outcome returned.  
**Priority:** highest

**R-THREE-250 | FOUR-133 All finite-state Markov entropy rates**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 130 padded equal-endpoint alternatives in cyclic class give fixed Δ. Project residue field linearly over field generated by g^h sending Δ to one. Order ≥q^.25/h gives 132 on N≥q^.2. Disjoint starts in best residue modulo L/h give product exp(−Ω(sqrt N)).  
**Artifacts:** REVIEW.tsv row 250. Parent RESULTS_INDEX.md:445 REPORT.md:1265-1276,1186-1248. Q₀ determines p and is 1 mod d/gcd(d,h) unramified, so sum n/Q₀ costs O_h(log²q). Ramified t small costs ≤t; otherwise ≤O(hn/t). Exceptional Δ ideals count O(n/log q) and total exponents O(n), Jensen gives target. Exponential entry tail bounds transient entropy, no path choice gives bounded support. Argument here.  
**Priority:** highest

**R-THREE-251 | FOUR-136 Reversible candidate header**  
**Status:** Unconditional  
**Summary & key equation(s):** checked q=kb, k even, 3 divides b. Summing H over shifts j mod b counts every ordered column pair once, giving 2k weight minus twice column correlation. Centering changes only common offset.  
**Artifacts:** REVIEW.tsv row 251. Parent RESULTS_INDEX.md:451 REPORT.md:1291-1304. 3t+1 isolates marker vs full or empty, unused 3r+1<b gives reference. Both cross overlaps known by uniform blank column sums. Header indexes ordered blank candidates whenever index fits incl r=0. Argument here.  
**Priority:** highest

**R-THREE-252 | FOUR-138 Constructive rate one for every payload**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 136 complementary strip yields multiplier ζ^start(1−ζ^b), zero exactly d dividing b where sums already fixed. For d>√q and t≥√d, N=min(t,floor√q)≥q^.2, hence 132 controls nonexceptional ideals uniformly in fixed payload. Multiplier norm ≤2^φ(d).  
**Artifacts:** REVIEW.tsv row 252. Parent RESULTS_INDEX.md:457 REPORT.md:1318-1329. 127,130 exceptional charge O(q log log q/log q). Divide by r for o(1) failure per payload. r/b=O(log(q)^−1/3), strip=o(b), log₂binom(k,k/2)≥k−log₂(k+1). Deterministic exhaustive search suffices, no simultaneous-strip claim. Derivation here.  
**Priority:** highest

**R-THREE-253 | FOUR-140 Half-exponent search at rate one**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 138 dyadic variant b>6r+2 keeps wrapped differences above marker band. Perturb marker weight by one, keeping all blank column sums fixed and even-track mass odd since b even and k/2 even.  
**Artifacts:** REVIEW.tsv row 253. Parent RESULTS_INDEX.md:463 REPORT.md:1344-1349. 139 at n=q/2 gives ≤2n choices per guess. 2^(q/2) guesses times 2^floor√q strips and q prefix passes remain 2^(q/2+o(q)), polynomial space by streaming. Count only distinct roots when discriminant zero. Argument here.  
**Priority:** highest

**R-THREE-254 | FOUR-194 Eight-bit pivot coding**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 193 pivot groups of eight. Bernoulli u=.23 parity probabilities (1±.54^8)/2 ≤β. Conditioning multiplies word mass by ≥β^−c. Linear cost l+c combines to worst c=l. Half-open interval length P contains grid point with ceil(log₂(1/P))+1 bits.  
**Artifacts:** REVIEW.tsv row 254. Parent RESULTS_INDEX.md:577 REPORT.md:1852-1867. Duck 192-bit GEN5_LOG_EVALUATE THREE_ESCAPE COMPLETED CERTIFIED_LOG_EVALUATION lower >.03609828 nats after paying surplus. rings/THREE_ESCAPE.submitted.json rings/THREE_ESCAPE.return.json. No control_outcome returned.  
**Priority:** highest

**R-THREE-255 | FOUR-199 Finite onset of fallback budget**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 193–194 e even below 2l by symmetry. Fixed subspace dimensions ≤l−e/2+1 and ≤floor((e+1)/2)+1+c give l+c+2. Replace c by l since 2β≥1. Integer ceiling via bit_length of floor((num−1)/den).  
**Artifacts:** REVIEW.tsv row 255. Parent RESULTS_INDEX.md:583 REPORT.md:1892-1901 cutoff.py. rings/cutoff.txt 512 gives 235,7,498≤499 and 2643 bits. 1024 fits. From 2048, .036n>3log₂n+16+log₂(n+1) persists by doubling, paying all rounding and headers. No control_outcome returned.  
**Priority:** highest

**R-THREE-256 | FOUR-200 End-to-end forced fallback**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 193 n=64 w=31 forced R=2. Rank-one periodic mask switches to 29 via 56-bit description fitting 58. Endpoints retain 31. Quotient and remainder recover original label and sign index.  
**Artifacts:** REVIEW.tsv row 256. Parent RESULTS_INDEX.md:589 REPORT.md:1902-1908 outer.py outer_direct.py outer_check.py. SAMcalc 3.1 rings/outer.txt last three lines equal rings/outer_direct.txt and rings/outer_check.txt with python-flint 0.8.0 inverse. All three exact. Separate from 199 onset. No control_outcome returned.  
**Priority:** highest

**R-THREE-257 | FOUR-202 Product-only exact dyadic inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 02 q dyadic, even samples divide by four and fold, odd differences indexed by powers of five give K=q/4−r. Multiplication by (1−x)/2 integral on kernel and output, new kernel sum K_last odd so residual nilpotent mod 2.  
**Artifacts:** REVIEW.tsv row 257. Parent RESULTS_INDEX.md:595 REPORT.md:1913-1928 dyadinverse.py. Newton squaring then doubles precision. M>4q² centers differences since each fold uses disjoint full lags bounded by q. Recover odds then divide remaining contributions by four. Two half recursions plus linear slots and cached reciprocals give O(q log q) slots. rings/dyadtest.txt includes bases 2,4.  
**Priority:** highest

**R-THREE-258 | FOUR-205 Matrix-free forward and byte route**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 202 forward cyclic jumps and one even-lag recursion. Odd units fold each scale with quadratic scaling, terminal q=2 subtracts scaled lag one. Geometric aggregate O(q).  
**Artifacts:** REVIEW.tsv row 258. Parent RESULTS_INDEX.md:601 REPORT.md:1935-1940 dyadforward.py dyadbyte.py. SAMcalc 3.1 rings/dyadbyte.txt and dyadforward.txt through 16384, built-in through 512 and direct through 1024. Timing local to each run. No control_outcome returned.  
**Priority:** highest

**R-THREE-259 | FOUR-206 4096-cell composed demonstration**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 199 budget and 205 byte-packed forward/inverse with no side information beyond half-profile and public fields. Reconstruct sign digits and outer label.  
**Artifacts:** REVIEW.tsv row 259. Parent RESULTS_INDEX.md:607 REPORT.md:1941-1944 fullscan.py. SAMcalc 3.1 rings/fullscan.txt four n=64 incl forced 29 and three n=512 endpoint/interior at w=235 R=7, all 2643-bit-range cases recovered. No control_outcome returned.  
**Priority:** highest

**R-THREE-260 | FOUR-207 All-length integer scan transform**  
**Status:** Unconditional  
**Summary & key equation(s):** checked a,b additive orders. At prime valuation t of q, c=ab/gcd(ab,q) has exponent max(0,v(a)+v(b)−t)≤both. Thus unit reductions valid and (q/c)(q/g)=q²/(ab). Center for c=1.  
**Artifacts:** REVIEW.tsv row 260. Parent RESULTS_INDEX.md:613 REPORT.md:1945-1960 allscan.py. Reverse unit coordinates and convolve in radix 2k−1 per axis. At most ω(q)+1 axes give padding factor ≤2^(ω+1), subpower by divisor bound, as are divisor pairs. rings/allscan.txt includes q=2 trivial unit group.  
**Priority:** highest

**R-THREE-261 | FOUR-208 Euler-filtered inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 01 six dilation differences remove divisible k even for nonunits. Tail ≤1/13. Filtered residual ≤14/(13·2π²) times error <1/16. Cosine rounding and restoring zero cost ≤2q/(16L), plus jump rounding q/S.  
**Artifacts:** REVIEW.tsv row 261. Parent RESULTS_INDEX.md:619 REPORT.md:1961-1976 allscan.py. L=S=128q gives contraction <.1 and limiting error <.009. Exact forward certifies nearest candidate. SAMcalc 3.1 rings/allscan.txt all 77 through 1155 including direct jumps, built-in through 315. No control_outcome returned.  
**Priority:** highest

**R-THREE-262 | FOUR-210 Constant list at sharp radius**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 208 S=1024q residual cap feasible as (10/9)/(1024·12)<1/4096. At q=2 worst 30(.04+1/4096+1/32768)<sqrt(1.5). 05 Parseval and folded normalization force sum t²+1−2t_i<.75 to edit.  
**Artifacts:** REVIEW.tsv row 262. Parent RESULTS_INDEX.md:625 REPORT.md:1981-1994. At four qualifying sites smallest t gives 4t²−2t+1≥.75. Each alternative contributes ±2 sum change, complement negative choices fixes cardinality among ≤3, at most three candidates. 06 strict forward test unique. Argument here.  
**Priority:** highest

**R-THREE-263 | FOUR-221 Unique exceptional rounding pair**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 217 normalized errors magnitude <1. Negative errors contribute fractional part 1+error, larger than all positive errors when pair difference <1. Zero sum fixes number to round up.  
**Artifacts:** REVIEW.tsv row 263. Parent RESULTS_INDEX.md:649 REPORT.md:2096-2101. 223 exceptional norm 25 still safe strictly below .04. Only at 25 dividing q can two decisions exchange. 02 gives 6/25−4/25=.08 size-one separation, larger than twice actual error. Derivation here.  
**Priority:** highest

**R-THREE-264 | FOUR-223 Full exceptional contrast classification**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 222 doubled b>100 trapezoid variation ≤20π²+24π gives A<.831. Comparable short orders tested on 2N since doubles factor through N. Fixed lags via 212.  
**Artifacts:** REVIEW.tsv row 264. Parent RESULTS_INDEX.md:655 REPORT.md:2122-2133 narrowcert.py. SAMcalc 3.1 rings/narrowcert.txt maximum .810228 or less. Order-five character q=5 direct row contrast 25. Push by 5 vanishes unless 25 divides q, then disjoint support valuation one adds 25/25. Other prime indicators independent via CRT. No control_outcome returned.  
**Priority:** highest

**R-THREE-265 | FOUR-224 Finite-precision one-reading repair**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 210 arithmetic slack ≤1/65536+1/(4q²S) at S=32768q. Added to .04 below 1/24.96 at q=2 already. Recheck original first reading at every multiple of five.  
**Artifacts:** REVIEW.tsv row 265. Parent RESULTS_INDEX.md:661 REPORT.md:2134-2139 onecheck.py. SAMcalc 3.1 rings/onecheck.txt 14040 small cases including 32 exchanges at q=5, eight larger, eight forced exchanges, noise .04−10^−15. No control_outcome returned.  
**Priority:** highest

**R-THREE-266 | FOUR-225 Sharp five-free lattice separation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 226 forces energy eight. 227–229 reduce smallest nonzero fold to two patterns at 17, then lifts to same after scaling. Multiplication by three permutes patterns up to sign choices.  
**Artifacts:** REVIEW.tsv row 266. Parent RESULTS_INDEX.md:667 REPORT.md:2140-2188. rings/short17.txt hits (1,4 vs 2,8) and (3,5 vs 6,7). At m=1 both signed r(17−r) differences have magnitude 34, giving exactly 2/17. Stretching preserves readings, strict uniqueness radius 1/17 for lattice. Binary attainment separate via 230.  
**Priority:** highest

**R-THREE-267 | FOUR-293 Critical quarter-fill law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 287 integrality max Fourier ≤ squared variation and t small multiple C^−2 force RMS ratio Ω(C^−2). At q=NL quarter fill N≈C²L/20..40 in stated interval, 3N<r, midpoint sine orthogonality gives power NL sin(πl/L) times coefficient.  
**Artifacts:** REVIEW.tsv row 267. Parent RESULTS_INDEX.md:817 REPORT.md:2747-2772. 294 correction required. N⁴/q ideal energy, O(NL) rounding cost gives O(L²/N²)=O(C^−4) plus vanishing tail. Conditioned W only, fixed large C then M grows. Calculation here.  
**Priority:** highest

**R-THREE-268 | FOUR-296 Sharp half-fill critical exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 297–299 choose separated Fibonacci blocks signs +,+,− with zero total. Odd D convolution changes Fourier term by purely imaginary multiple of squared modulus and preserves mean.  
**Artifacts:** REVIEW.tsv row 268. Parent RESULTS_INDEX.md:823 REPORT.md:2777-2782,2807-2836. Rounding gives O(1/M+L²/N²), N/L comparable to C² with T fixed. 287 lower applies at half weight. Subsequent 312 concerns optimized distribution on different lengths. Derivation here.  
**Priority:** highest

**R-THREE-269 | FOUR-297 Odd convolution interval correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Row difference d(x)−d(x−v), column d(−y)−d(u−y), identical rotation on u+v. Endpoint conditions telescope total H to zero. Coprime step yields one additive degree of freedom.  
**Artifacts:** REVIEW.tsv row 269. Parent RESULTS_INDEX.md:829 REPORT.md:2783-2796. Subtract row total/(uv) to fix both since grand totals equal. Coordinate −v unused. Separation prevents unintended responses on third interval, reflected signs impose oddness. rings/fib_correct.txt.  
**Priority:** highest

**R-THREE-270 | FOUR-299 Twenty erased tones and fifteen constraints**  
**Status:** Unconditional  
**Summary & key equation(s):** checked T=20, k≤M dividing L forces k dividing l≤T. At T!-aligned starts every limiting jump sum has nonconstant first-start phase with coefficient nonzero by irrational length proportion. Finite residue choices allow simultaneous avoidance. Fifteen real constraints leave dimension ≥5.  
**Artifacts:** REVIEW.tsv row 270. Parent RESULTS_INDEX.md:835 REPORT.md:2807-2836. Fourier b₀=PÂ/(N abs(Ĵ)²) gives required cross term and normalized high coefficients O(1/L), low O(1). 297–298 clear forced sites. Even free count permits total-preserving 294 rounding. Error O(NL) in both norms from jump bound six. Derivation here.  
**Priority:** highest

**R-THREE-271 | FOUR-312 Optimized critical exponent four**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 313–316 at primorial q with fixed large C. Draw g per 306, preserve its law by conditional restriction for each g. Each retained size has expected squared reading O(q), ideal RMS Ω(C²√q) dominates rounding O(√q).  
**Artifacts:** REVIEW.tsv row 271. Parent RESULTS_INDEX.md:853 REPORT.md:2965-3036. For any law ratio of expectations bounds some nonzero pair by O(C^−4), without exchanging max and expectation. 287 conditioned W lower applies. Equal half weights by balanced starts and free gaps. Derivation here.  
**Priority:** highest

**R-THREE-272 | FOUR-313 Extra erased tones cancel near-zero aliases**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 307 extend erased amplitudes by e^−2 for e dividing g. Outside small alias fixes b=ke dividing gl since N>K. Then b≤gT<K and gcd(b,g)>1 consists of simple primes absent from l.  
**Artifacts:** REVIEW.tsv row 272. Parent RESULTS_INDEX.md:859 REPORT.md:2969-2989. All divisor terms present, pair e with prime toggle to cancel μ(b/e). Outside relative RMS O(sum e^−2 for e>1 plus sum p^−3/2 over g primes). Fixed-site tail O(C⁴ q^1.5 g log q/K²)=o(q). rings/marker_cancel.txt.  
**Priority:** highest

**R-THREE-273 | FOUR-318 Rich prime divisor condition**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 319–323 replace primorial by 40 disjoint prime pools in [Y^.5,Y^.9] with reciprocal sums bounded below. Product bounds Y²⁰..Y³⁶ and 306 uniform cost constant ∏(1+1/Z_i) survive. 287 supplies lower.  
**Artifacts:** REVIEW.tsv row 273. Parent RESULTS_INDEX.md:865 REPORT.md:3041-3090. Odd singleton requires 321 clipping and 322 odd convolution, not ordinary even reflection. Large-k O(Y⁶g/q^.12) absorbs q^.04. 323 parity correction leaves both weights floor(q/2). Factorials include whole pool range eventually. Argument here.  
**Priority:** highest

**R-THREE-274 | FOUR-352 Atomless staircase law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked After freezing competing hits only finite reciprocal weight is lost in expectation. Fair thinning gives infinitely many opportunities.  
**Artifacts:** REVIEW.tsv row 274. Parent RESULTS_INDEX.md:925 REPORT.md:3335-3346. Positive product makes each level an antichain of n independent bits, mass O(n^−1/2). Any recurrent Y-filter atom forces a product-filter atom via 351, impossible since the final coefficient survives.  
**Priority:** highest

**R-THREE-275 | FOUR-353 Smooth staircase limit**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 354–356 give uniform decay for every fixed exponent after block inclusion. L² convergence passes each frequency.  
**Artifacts:** REVIEW.tsv row 275. Parent RESULTS_INDEX.md:931 REPORT.md:3347-3350. For derivative m take exponent m+2, integrable at infinity after weighting. Bounded characteristic function controls zero. Folding asserted away from zero only.  
**Priority:** highest

**R-THREE-276 | FOUR-356 Rapid characteristic decay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 355 correlation forces variance of unit exponential ≥t²/(9p²), error relative O(tP^−5/6)=O(t^−1/4).  
**Artifacts:** REVIEW.tsv row 276. Parent RESULTS_INDEX.md:937 REPORT.md:3376-3391. 354 on d≥P² gives tP^−3/4=t^−1/8. Choose D>4(B+1), even k>8B. Each truncated product freezes O(kD) primes, leaving exponential suppression beating t^(k(D+1)).  
**Priority:** highest

**R-THREE-277 | FOUR-357 Smooth or singular filter test**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Translated correlation flips j wrapped signs at cost O_m(p^−1/2) after scaling by p using 354. Thus C(−1) controls 356.  
**Artifacts:** REVIEW.tsv row 277. Parent RESULTS_INDEX.md:943 REPORT.md:3392-3402. Zero case divides by 1+x and uses 358. Independent parity modulo 2r substitutes −x for x. Duplicate sampling inserts zero differences.  
**Priority:** highest

**R-THREE-278 | FOUR-358 Zero-dimensional neighbor law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Independent hit-free power intervals make liminf log cost ratio arbitrarily small with positive probability, hence a.s. by tail invariance.  
**Artifacts:** REVIEW.tsv row 278. Parent RESULTS_INDEX.md:949 REPORT.md:3403-3412. Dyadic truncation error exceeds x^−1/2 with summable probability. Integer and label costs each ≤O(x^δ). Cover sum converges for b>4δ, countable intersection gives dimension zero. 352 excludes atoms.  
**Priority:** highest

**R-THREE-279 | FOUR-360 Smooth even after revealing hits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Freeze labels and hits. Removing boundedly many residues costs O(p^−7/4) per correlation by p^1/4 background bound. Center parity anew.  
**Artifacts:** REVIEW.tsv row 279. Parent RESULTS_INDEX.md:955 REPORT.md:3417-3430. Miss probability leaves half block except superpolynomial tail. 356 errors integrated before conditioning. Conjugate phase multiplier takes L¹ conditional modulus, Tonelli then inversion controls expected derivative suprema.  
**Priority:** highest

**R-THREE-280 | FOUR-381 Any-reader lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Reveal through aP, C<a<1. Unknown h-hit product spans ≤h/(aP), quantization cost O(h) nats after encoding counts.  
**Artifacts:** REVIEW.tsv row 280. Parent RESULTS_INDEX.md:1021 REPORT.md:3658-3671. n/T asymptotic constant times log P so binomial entropy gives C/a times log state count. Rounding before multiplying by known product stays within c/P.  
**Priority:** highest

**R-THREE-281 | FOUR-387 Sharp second observation term**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Finite derivative, 0<c<1/2. 388–390 prove recovery for λ<1. 391 band S~P/B, T~S/B gives log(n/T)=B+D+O(1).  
**Artifacts:** REVIEW.tsv row 281. Parent RESULTS_INDEX.md:1027 REPORT.md:3713-3772. Multiplying T gives relative correction (1−λ)D/B, multiple hits cost o(SD/B). λ>1 fails, λ=0 succeeds. λ=1 unresolved.  
**Priority:** highest

**R-THREE-282 | FOUR-435 Eight marks give six phases**  
**Status:** Unconditional  
**Summary & key equation(s):** checked ζ²=ζ−1 gives coordinate turn (−b,a+b). 436 excludes smaller sextic imaginary examples.  
**Artifacts:** REVIEW.tsv row 282. Parent RESULTS_INDEX.md:1123 REPORT.md:4214-4241. rings/six_phase.py and .txt 3.1 match 3969 products and 63 turns. φ(63)=36 gives six per phase and 27 zeros.  
**Priority:** highest

**R-THREE-283 | FOUR-436 Complete atlas through eight**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 437 reduces all lengths and 438 decides each distance pair. 439 includes two marks.  
**Artifacts:** REVIEW.tsv row 283. Parent RESULTS_INDEX.md:1129 REPORT.md:4242-4280. rings/more_phase.jsonl, level_cases.txt, level_pairs.txt, level_check.txt byte match retained atlas with 212 cases and 87 successes. 3.1 verifies emitted differences at every size.  
**Priority:** highest

**R-THREE-284 | FOUR-440 One-size multiplication table**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Units ±2^j map to centered 3^j mod seven, nonunits absorbing. Recurrence follows on six phases.  
**Artifacts:** REVIEW.tsv row 284. Parent RESULTS_INDEX.md:1135 REPORT.md:4295-4334. rings/seven_levels.py and .txt 3.1 match 441 products. 2→3 and 4→2 give 8→−1.  
**Priority:** highest

**R-THREE-285 | FOUR-441 Seven-level precision and weight**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 443 sextic lists have minimum gaps 8,8,6 over 169 and 42/441. Pure imaginary repeats values.  
**Artifacts:** REVIEW.tsv row 285. Parent RESULTS_INDEX.md:1141 REPORT.md:4335-4340. Difference uncertainty twice per-reading error, hence strict 1/42. Opposite errors attain midpoint. rings/rotated_match.txt shows minimum heavier weight three.  
**Priority:** highest

**R-THREE-286 | FOUR-447 Energy forces short period**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 432 insertion preserves integrality. Unit energy ≥2φ/3. Möbius inverse norm ≤2π²ζ(2)/ζ(4)=30 since nonunit dilations vanish.  
**Artifacts:** REVIEW.tsv row 286. Parent RESULTS_INDEX.md:1147 REPORT.md:4381-4394. Six squares total 28. Unnormalized Parseval gives p≤900·7δ²≤393.75 by binary variance. Bound is on shortest period.  
**Priority:** highest

**R-THREE-287 | FOUR-449 First and fifth harmonic exclusions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At first harmonic positive cosine integral 1/π bounds power by 4. At doubled 21, y(1−y)≤5/84<13/196 forces y<1/14.  
**Artifacts:** REVIEW.tsv row 287. Parent RESULTS_INDEX.md:1153 REPORT.md:4401-4408. rings/seven_exclude.py and .txt 3.1 intervals at 50 trits give >5 and doubled <−9 respectively. (10π/14)²<9 excludes latter on all lifts.  
**Priority:** highest

**R-THREE-288 | FOUR-02 Integer inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 01 cosine series with Bernoulli polynomial cancels constant by zero sum. Fold residues ±d once at half-turn and twice elsewhere, obtaining −(2−[2d=q])r(q−r) for 2q²E.  
**Artifacts:** REVIEW.tsv row 288. Parent RESULTS_INDEX.md:1171 REPORT.md:63-70. Zero-lag extension arbitrary half vector bijective onto even zero-sum space and 01 acts invertibly there via DFT. q=2 matrix [−1]. Calculation here.  
**Priority:** high

**R-THREE-289 | FOUR-03 Exhaustive and live recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 02 jump inversion vs direct cyclic products at q=2..12. For 11001010 multiplying (−4,1,0,0) by matrix gives (32,64,96,128).  
**Artifacts:** REVIEW.tsv row 289. Parent RESULTS_INDEX.md:1177 REPORT.md:71-74 scan.py solve.json. SAMcalc 3.1 rings/scan.txt all 8192−4 inputs. GEN3_COMPLEX_SOLVE 192 bits THREE_SCAN COMPLETED same exact solution residual 0. rings/FOUR_SCAN.submitted.json rings/THREE_SCAN.json. No control_outcome returned.  
**Priority:** high

**R-THREE-290 | FOUR-09 Plain rounding fails and midpoint is ambiguous**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 08 independent full rounding misses while lattice search succeeds. Midpoint q=5 outside strict promise.  
**Artifacts:** REVIEW.tsv row 290. Parent RESULTS_INDEX.md:1183 REPORT.md:103-110 robust.py. rings/robust.txt failures 32+128+1024=1184, midpoint (1/5,1/5) returns None. No control_outcome returned.  
**Priority:** high

**R-THREE-291 | FOUR-11 Equal-weight gap search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Finite q=4..18 equal-weight minimum 2/13 at q=13. Strict initializer 2q² lost q=4 gap one, superseded by q⁵.  
**Artifacts:** REVIEW.tsv row 291. Parent RESULTS_INDEX.md:1189 REPORT.md:127-130 weight.py. Equal weights force 2/q lattice by count-square parity. 10 lower bound leaves universal value open here. No control_outcome returned.  
**Priority:** high

**R-THREE-292 | FOUR-13 Known-weight decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 10 exact E₁ gives squared error <2.36 hence ≤4 one-step changes. Partition by first two ordered edits and remaining two, matching sum and first row. For residual e use t=3600e²−8, accept t<0 or t²<2.  
**Artifacts:** REVIEW.tsv row 292. Parent RESULTS_INDEX.md:1195 REPORT.md:131-136 known.py. SAMcalc 3.1 rings/known.txt all 7020 signed trials at .0511 with missing first placeholder replaced before fraction conversion. No control_outcome returned.  
**Priority:** high

**R-THREE-293 | FOUR-16 Marker trials and open sharp radius**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 15 n=2..8 finite alternating ±.0511 trials, 2(512−4)=1016. Minimum 4/27 in this range.  
**Artifacts:** REVIEW.tsv row 293. Parent RESULTS_INDEX.md:1201 REPORT.md:153-156 reference.txt. All-length sharp radius unresolved in this entry. No control_outcome returned.  
**Priority:** high

**R-THREE-294 | FOUR-18 Exceptional layouts and failed shorter designs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 17 filter checks all distinct sums when final member of triple is introduced, allowing doubled positions. Every subset then compared by 01 direct D tuple.  
**Artifacts:** REVIEW.tsv row 294. Parent RESULTS_INDEX.md:1207 REPORT.md:175-178 layouts.py. rings/layouts.txt q=4,5 all 2,4 candidates fail. At 7,8 all 2,10 pass. No survivors at 3n−2,3n−1 for n=4..9. No control_outcome returned.  
**Priority:** high

**R-THREE-295 | FOUR-22 Direct enumeration and initial raw upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 4n−q≥8 excludes half-turn by 17 and forces overlap ≥2 in 20, excluding doubling, hence isolation. Otherwise n≤floor((q+7)/4).  
**Artifacts:** REVIEW.tsv row 295. Parent RESULTS_INDEX.md:1213 REPORT.md:230-233 capacity.py. SAMcalc 3.1 rings/capacity.txt independent ternary choices per opposite pair q=4..30 match 21. Half-turn self-opposite excluded. Improved by 23. No control_outcome returned.  
**Priority:** high

**R-THREE-296 | FOUR-24 Raw capacity check and full decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 22 bounds descending candidate search above M. 23 decode using total mismatch sum 2w(q−w) then H<2w to detect positive lag.  
**Artifacts:** REVIEW.tsv row 296. Parent RESULTS_INDEX.md:1219 REPORT.md:268-271 raw.py flexible.py. SAMcalc 3.1 rings/raw.txt q=4..40 and rings/flexible.txt 3152 payloads q=8..30, including seven at 25. No control_outcome returned.  
**Priority:** high

**R-THREE-297 | FOUR-27 Exact composite exception**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 25 composite half-length n≥6. Full class 0 mod proper divisor a≥3 sees cross terms only through class totals. L and reflection swap 2 and −1 classes with same totals and same internal differences.  
**Artifacts:** REVIEW.tsv row 297. Parent RESULTS_INDEX.md:1225 REPORT.md:299-304 composite.py. At a=3 single 2 reflects to n−1 distinct even n=6. At a>3 shifts by a nonzero. rings/composite.txt 113 collisions plus four distinct profiles at n=4. No control_outcome returned.  
**Priority:** high

**R-THREE-298 | FOUR-28 Two-marker census**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Two-marker search q=5..32 quotients separation by gcd via unit lifts, permuting lags. Reflection pair pruning follows 25.  
**Artifacts:** REVIEW.tsv row 298. Parent RESULTS_INDEX.md:1231 REPORT.md:305-308 two.txt. At q=18 seven bits at separation two despite 27 interleaved failure. General optimum open. No control_outcome returned.  
**Priority:** high

**R-THREE-299 | FOUR-49 Sharp one-quarter branch bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 46 fixing actual query path multiplies k quadratic indicators on b free bits. Nonzero degree r≤2k has ≥2^(b−r) hits since fixing outside highest monomial preserves its coefficient.  
**Artifacts:** REVIEW.tsv row 299. Parent RESULTS_INDEX.md:1261 REPORT.md:482-485. Include trivial ≥1 floor. 47 X₂ splits four into one and three, showing both endpoints sharp despite worst-case depth ≥b. rings/witness.txt.  
**Priority:** high

**R-THREE-300 | FOUR-73 On-demand examples through 256 cells**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 72 unrank outside slots by remaining binomial count, test four mirrors u=2 and H=4. Actual MSE inversion restores tag and ordered pivot signs.  
**Artifacts:** REVIEW.tsv row 300. Parent RESULTS_INDEX.md:1309 REPORT.md:720-723 demand.py. SAMcalc 3.1 and python-flint 0.8.0 rings/demand.txt identical for twelve ranks incl last binomial index. m=64 slots 102,101,102 with 48 whole rank bits, individual examples. No control_outcome returned.  
**Priority:** high

**R-THREE-301 | FOUR-74 Address crowding and finite guarantee**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 72 finite short address crowding at (m,w,tag)=(16,9,30518), H=0..4 retains 1,2,4,8,10. All 56 ranks tested at both endpoints.  
**Artifacts:** REVIEW.tsv row 301. Parent RESULTS_INDEX.md:1315 REPORT.md:724-729 address.py. SAMcalc 3.1 plus python-flint 0.8.0 rings/address.txt. No control_outcome returned.  
**Priority:** high

**R-THREE-302 | FOUR-75 Single-message readout**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 72 public fields split integer by low b sign bits and high lexicographic index. At m=16 floor log₂56=5 and 74 gives ≥20 slots, supporting all 25 bits.  
**Artifacts:** REVIEW.tsv row 302. Parent RESULTS_INDEX.md:1321 REPORT.md:730-733 reader.py. SAMcalc 3.1 and python-flint 0.8.0 rings/reader.txt matches both 12345678 and 10^43+116. 33 slots impossible even at total rank 30, explicit rejection. No control_outcome returned.  
**Priority:** high

**R-THREE-303 | FOUR-79 Exact modulo-eight checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 78 direct signatures compared with affine elimination. Each consistent rank r contributes 2^−r and global sign doubles.  
**Artifacts:** REVIEW.tsv row 303. Parent RESULTS_INDEX.md:1327 REPORT.md:772-775 mod8.py. SAMcalc 3.1 rings/mod8.txt all 2+32 odd endpoint masks at 4,8. T=3617319723 rank 31, d=11, mean 2147485729/1073741824 at m=32 via equations only. No control_outcome returned.  
**Priority:** high

**R-THREE-304 | FOUR-80 Rank-based avoidance of ambiguous signs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 79 fix first sign. Each affine event count additive across children, clipping negative lower bounds to zero makes child sum dominate parent. Leaf with positive bound excludes every alternative since even flips represent complement pairs.  
**Artifacts:** REVIEW.tsv row 304. Parent RESULTS_INDEX.md:1333 REPORT.md:776-779 skip.py. SAMcalc 3.1 rings/skip.txt 12 round trips at first, middle, last. m=32 has 2046 consistent nonzero events and size 4398042249216. Inverse adds skipped left capacities. No control_outcome returned.  
**Priority:** high

**R-THREE-305 | FOUR-101 Folded parity replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 100 reducing x^32−1 to x^16−1 pairs parity j and 16−j, complement cancels under folding. Skipped candidates never first in union.  
**Artifacts:** REVIEW.tsv row 305. Parent RESULTS_INDEX.md:1393 REPORT.md:953-960 replay.cpp compact.py. Rebuilt C++ from source, SAMcalc 3.1 rings/compact.txt matches combined.txt all 64 including last. rings/sizes.xz 249256 bytes by pack.py. No control_outcome returned.  
**Priority:** high

**R-THREE-306 | FOUR-102 Threshold selection**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 101 downward quantization with l=2^b−1. Between observed shared sizes threshold times accepted count increases to upper endpoint. Sweep downward with larger threshold tie-break.  
**Artifacts:** REVIEW.tsv row 306. Parent RESULTS_INDEX.md:1399 REPORT.md:961-968 thresholds.py. rings/thresholds.txt b=2 total 135017805447168 below 2^47, b=3 total 145553287839744 above. Balanced weight counted once. No control_outcome returned.  
**Priority:** high

**R-THREE-307 | FOUR-105 Direct label generation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 104 lift is affine even for nonunit folds. Dihedral operations preserve cyclic readings and act by transporting antiperiodic extension for D. Swapping halves is rotation. Odd-lag XOR equals product of parity populations, so even weight needs both odd for full rank.  
**Artifacts:** REVIEW.tsv row 307. Parent RESULTS_INDEX.md:1405 REPORT.md:994-999 lift.cpp. Checked lift.cpp elimination retains every zero-column dependency as free choice. Rebuilt rings/lift.txt all 97764 rows identical, w=9..16, complementary rank 15. At 16 use D only. No control_outcome returned.  
**Priority:** high

**R-THREE-308 | FOUR-107 Folded labels and multiplier symmetry**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 101 first seven bits recovered by XOR after high eight chosen. Paired shift P₂ᵣ=Pᵣ² gives quadratic term iff r odd, hence 2222 hex check. Odd multipliers permute ordinary lags and signed antiperiodic lags.  
**Artifacts:** REVIEW.tsv row 308. Parent RESULTS_INDEX.md:1411 REPORT.md:1011-1020 rule.py folded.py. rings/rule.txt 3,5 preserve shared sizes. rings/folded.txt minima include missing labels as zero, yielding 144626950340608. 256 completions before weight restriction. No control_outcome returned.  
**Priority:** high

**R-THREE-309 | FOUR-110 Odd half-length rank correction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 109 odd m even w full rank. Even and odd class indicators form orthonormal quotient basis. Opposite of U maps to (1,1), hence U image lies on its line. Zero iff even restriction belongs to projected row span.  
**Artifacts:** REVIEW.tsv row 309. Parent RESULTS_INDEX.md:1417 REPORT.md:1054-1061 balance.py paritylaw.py. rings/balance.txt and rings/paritylaw.txt exhaustive m=2..9, seeded 10000 per larger m for histograms. Mask 5 gives e=1 at m=3 and deficient 4. m=9 has 28476 each sign. No control_outcome returned.  
**Priority:** high

**R-THREE-310 | FOUR-111 Self-dual lift criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Multiplicity one gives self-dual F,G by adjoining parity-odd mask to paired rows. Half-turn preserves G by orthogonality. Fold onto F has duplicate kernel by dimensions. E independence precludes invisible duplicates, D contributes its full size by double sums.  
**Artifacts:** REVIEW.tsv row 310. Parent RESULTS_INDEX.md:1423 REPORT.md:1062-1073. Thus m/2+(m−s)/2. E dependence gives extra invisible duplicate independent of complement, similarly D by 109. Complementary bases exist by duality and deleting singles then moving outside smaller span balances sizes. Derivation here.  
**Priority:** high

**R-THREE-311 | FOUR-112 Two labels despite exponential full rank count**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 111 f=3 reflection-constant F by dimension. Split m/2−1 nonsingle pairs freely and orient two singles. Double swaps add U times F-word so preserve norm by paired orthogonality.  
**Artifacts:** REVIEW.tsv row 311. Parent RESULTS_INDEX.md:1429 REPORT.md:1074-1079 double.py. Single flip adds Uy nonzero, both cancel. SAMcalc environment rings/double.txt full counts 8,32,512 at m=4,8,16 two labels, explicit examples to 128. No control_outcome returned.  
**Priority:** high

**R-THREE-312 | FOUR-114 Minimum number of successful orientations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 113 independent dimensions s/2 give determinant order s/2−1. Multilinear reduction cannot increase degree. Fix outside a highest monomial as in 49 to obtain ≥2^(s/2+1) successes if any.  
**Artifacts:** REVIEW.tsv row 312. Parent RESULTS_INDEX.md:1435 REPORT.md:1096-1099. rings/pairing.txt at m=8,s=4 finds 128 choices attaining eight of sixteen, so lower bound sharp. Empty determinant at s=2 always succeeds.  
**Priority:** high

**R-THREE-313 | FOUR-115 Failed independent partitions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 113 independent partitions need not lift. m=16 f=25096 D=32979 zero scalar leaves rank 14.  
**Artifacts:** REVIEW.tsv row 313. Parent RESULTS_INDEX.md:1441 REPORT.md:1100-1105 orient.py obstruct.py. rings/orient.txt and rings/obstruct.txt reproduce five failures with common null vector on at least one side. No control_outcome returned.  
**Priority:** high

**R-THREE-314 | FOUR-118 Classification of singular binary affine planes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 117 abstract affine singular plane. If every rank-one pair shares a line, two with distinct columns force a common row line. Otherwise put disjoint pair in projector bases, yielding translation by I.  
**Artifacts:** REVIEW.tsv row 314. Parent RESULTS_INDEX.md:1447 REPORT.md:1115-1120. det(C+I)=det C+tr C+1 forces trace one. Off-diagonal linear image contains zero but excludes (1,1), hence dimension ≤1 along axis. I translation supplies both diagonals. Derivation here.  
**Priority:** high

**R-THREE-315 | FOUR-119 Boolean reduction and higher dimensional failures**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 113 determinant terms cancel mod two by multiplicity first, then support. A smallest surviving support evaluated on itself leaves only its monomial. Singular affine images checked by accumulating XOR translates.  
**Artifacts:** REVIEW.tsv row 315. Parent RESULTS_INDEX.md:1453 REPORT.md:1121-1126 uncommon.py vanish.py. rings/uncommon.txt 20000 m=64,s=8 draws no witness, 24 failed independent choices. rings/vanish.txt five formal counts 8,8,36,52,24 all reduce to zero. No control_outcome returned.  
**Priority:** high

**R-THREE-316 | FOUR-131 No-adjacent-ones profile entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 130 paths 00 and 10 differ in one monomial, a unit at all roots. Stationarity π₁=π₀/2 yields conditional emission entropy π₀=2/3; 128 remainder applies without exceptional ideals.  
**Artifacts:** REVIEW.tsv row 316. Parent RESULTS_INDEX.md:1489 REPORT.md:1249-1254 constrained.py. SAMcalc 3.1 rings/constrained.txt q=12 has 377 paths and 55 profiles. GEN5_ENTROPY THREE_CHAIN 192 bits COMPLETED CERTIFIED_ENTROPY both endpoints round to 3.4398151562913095 nats. rings/chain.submitted.json rings/THREE_CHAIN.json full return avoids display truncation. No control_outcome returned.  
**Priority:** high

**R-THREE-317 | FOUR-132 Geometric interval estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 124 ratio set proper implies outsider via +1 or g since stability implies every translation. Numerator and denominator lengths 4L,2L yield 6L²; exponents ≤2D+1. Full ratio set gives collision averaging doubling growth until sqrt(Q).  
**Artifacts:** REVIEW.tsv row 317. Parent RESULTS_INDEX.md:1495 REPORT.md:1255-1264,1168-1185. B≤1+.003 ln N gives log C² ≤O(1)+.024 ln(6) ln N<.25 ln N. Exponent budget O(sqrt(N)log N)<N/2. Averaging z over field then Cauchy on shifted representations gives floor(N/2)/(16C²)>sqrt N eventually. Derivation here.  
**Priority:** high

**R-THREE-318 | FOUR-134 One-zero geometry change**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At q=2k forced odd zeros imply H₁=2w and lag 2j wraps among free sites. At 2k−1 a wrap switches parity and cannot contribute. E₁ ambiguity only k−1 vs k.  
**Artifacts:** REVIEW.tsv row 318. Parent RESULTS_INDEX.md:1501 REPORT.md:1277-1284 periodic.py. SAMcalc 3.1 rings/periodic.txt q=11..22, k=11 gives 559 vs 126 profiles. Period-two source retains rate 1/2 by 133. No control_outcome returned.  
**Priority:** high

**R-THREE-319 | FOUR-135 Worst-case list with odd alternating support**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 134 full free support vs weight k−1 requires deleting an endpoint by last lag and either works for every lag. Includes k=2 giving three words. Trim zeros and infer degree by last overlap.  
**Artifacts:** REVIEW.tsv row 319. Parent RESULTS_INDEX.md:1507 REPORT.md:1285-1290. Product with reversal fixed mod two. At most O(sqrt k) small irreducibles with O(k) multiplicities each, larger total multiplicity O(k/log k). Log shifts, weights and zero branch absorbed for every law. Derivation here.  
**Priority:** high

**R-THREE-320 | FOUR-137 Header budgets and failures**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 136 finite blank maxima 32,12,8,4 against 2,4,8,8 slots at 24,36,48,72. First two insufficient despite selected successful checks.  
**Artifacts:** REVIEW.tsv row 320. Parent RESULTS_INDEX.md:1513 REPORT.md:1305-1317 ordinal.txt. Separate from 138 strip guarantee. No control_outcome returned.  
**Priority:** high

**R-THREE-321 | FOUR-139 Quadratic completion of one track**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Known weight gives overlaps R=U+YY*, M=YX*+z⁻¹XY*. W=YX* has conjugate partner M−W and product z⁻¹U(R−U). Each cyclotomic field gives ≤2 roots even for zero discriminant.  
**Artifacts:** REVIEW.tsv row 321. Parent RESULTS_INDEX.md:1519 REPORT.md:1330-1343. Unit X allows division and CRT reconstruction, ≤2^τ(n) completions. Dyadic odd mass excludes z−1 and every other cyclotomic factor by evaluation at one. Valid discriminant roots bounded by 2n² vs center spacing ≥4·4n². Derivation here.  
**Priority:** high

**R-THREE-322 | FOUR-191 Certified sign count above .651**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 186 sign capacity log₂ C=4n−2+(n−w)log₂(5/4)+r log₂(8/5). 188 entropy gap at p=.46 permits r/n→p/8. Loss factor four per norm subexponential.  
**Artifacts:** REVIEW.tsv row 322. Parent RESULTS_INDEX.md:1657 REPORT.md:1826-1835 surplus_gap.py. Duck 192-bit THREE_GAP, THREE_RATE COMPLETED EXACT_LOG_EXPRESSION nonzero. Corresponding _BOUND keys CERTIFIED_LOG_EVALUATION lower >.0100512 and >.0000180863 nats. rings/THREE_{GAP,RATE}*.submitted.json and *.return.json. No control_outcome returned.  
**Priority:** high

**R-THREE-323 | FOUR-195 Mixed radix implementation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 186 rank guarantee each extending double gives two extra signs, hence five choices incl empty. Removing sign bits in reverse radix order inverts digits. Negacyclic baseline subtracts twice wrapped overlap.  
**Artifacts:** REVIEW.tsv row 323. Parent RESULTS_INDEX.md:1663 REPORT.md:1868-1873 aggregate.py. SAMcalc 3.1 rings/aggregate.txt 3 sizes ×10 masks ×3 addresses=90 with actual r supplied. Excludes fallback. No control_outcome returned.  
**Priority:** high

**R-THREE-324 | FOUR-196 Constructing exceptional masks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 186 Y=1+P periodic correction leaves U+V* periodic since adjacent pair part reflection symmetric. On K restriction to w reflected Y sites has ≤k independent columns. At most k removed there by basis.  
**Artifacts:** REVIEW.tsv row 324. Parent RESULTS_INDEX.md:1669 REPORT.md:1874-1881 periodic_escape.py. w−1 leftovers have ≤k−1 outside, so rank ≤2k−1. rings/periodic_escape.txt n=4096,d=128,k=58 gives w=1855, r=115<R=203. No control_outcome returned.  
**Priority:** high

**R-THREE-325 | FOUR-197 Outer compressor executed**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 194 linear fields 447+129, interval 1422, header 3·12+3=39 give 2037 of 3924. Pascal pivots triangular, interval decode first upper bound strictly above point.  
**Artifacts:** REVIEW.tsv row 325. Parent RESULTS_INDEX.md:1675 REPORT.md:1882-1887 escape.py periodic_escape.py. rings/periodic_escape.txt decompress exact at 4096 and rings/escape.txt lengths 56,91,159,290. Compressor only. No control_outcome returned.  
**Priority:** high

**R-THREE-326 | FOUR-203 Fold bound failure and repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 202 initial q bound fails on repeated 10000000 despite expanded block control. Intermediate folds may exceed q.  
**Artifacts:** REVIEW.tsv row 326. Parent RESULTS_INDEX.md:1681 REPORT.md:1929-1934 dyad_initial.py. rings/dyadtest.txt lag one −32 vs correct −64 with q². No control_outcome returned.  
**Priority:** high

**R-THREE-327 | FOUR-222 Prime-two contrast estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 218–219 sine product. Splitting half mass per doubling preimage works for even q (two) or odd q (one). Other factors ≤30/(1+1/4)=24. Unequal order ratios except two bounded by 3√3/(2π) or .5+1/π via centered integrals.  
**Artifacts:** REVIEW.tsv row 327. Parent RESULTS_INDEX.md:1729 REPORT.md:2102-2121. No doubling gives nonnegative cross mean. Sine coefficients same sign imply positive covariance for doubled orders ≥6. 13/15−(2+√3)²/36+√5/4<1.04. Order-four case uses doubled mean one, 13/15−1/2+√7/4<1.04. Arithmetic here.  
**Priority:** high

**R-THREE-328 | FOUR-226 Fourth moment sparsity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 212 bound kills even fixed entries. Off-zero autocorrelation has integer sum −E hence squared sum ≥E. E multiple four, E+1≤(60/17)² leaves 4,8. 06 amended by 246 excludes two distances.  
**Artifacts:** REVIEW.tsv row 328. Parent RESULTS_INDEX.md:1735 REPORT.md:2151-2160,2322-2325. At ratio three n≥11 nearest third gives lower 2/9−10/(9n)−1/(9n²)>2/17 even at 11. Smallest nonzero fold P supported on units. φ/n≤1/2 impossible, factor 3 gives (60/17)²·.81·2/3<8 after removing 3 dilations. Argument here.  
**Priority:** high

**R-THREE-329 | FOUR-227 Short relation reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 226 primitive signed sites. Cramer clearing by all maximal minors identifies rational span when gcd unit. Full rank even determinant ≤100 by row norm √10, so odd period ≤50.  
**Artifacts:** REVIEW.tsv row 329. Parent RESULTS_INDEX.md:1741 REPORT.md:2161-2170 relations.py lowrelations.py. rings/relations.txt 96 normalized rows, 80,1632,7680 spans minima 144,120,96. rings/lowrelations.txt all 64 low spans max coordinate 11, sixth moment 1340>96(60/17)². No wrapping at n>66. No control_outcome returned.  
**Priority:** high

**R-THREE-330 | FOUR-228 Torsion quotient check**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 227 two-row gcd excludes primes >5. Three rows exceptional gcd 7,14,28,22,26 has one relevant simple prime p. Cofactor h primitive, V independent mod p gives np solutions λh+(n/p)μV by Smith count.  
**Artifacts:** REVIEW.tsv row 330. Parent RESULTS_INDEX.md:1747 REPORT.md:2171-2180 minors.py torsion.py. p times equality forces λ multiple n/p, then independence separates μ. Nonzero μ imposes extra mod-p coincidence test in span. rings/minors.txt rings/torsion.txt distinct-site minimum 128 excludes these. No control_outcome returned.  
**Priority:** high

**R-THREE-331 | FOUR-229 Survivors and lifts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 226–228 scan all three pairings through 66 coprime to 30. Eight projected sites force bijective lift. Common factor of projected lags and fold modulus divides original sites. Remaining primitive maps to 17 up to units.  
**Artifacts:** REVIEW.tsv row 331. Parent RESULTS_INDEX.md:1753 REPORT.md:2181-2188 short17.py lift17.py. rings/short17.txt only two at 17. rings/lift17.txt four compatible rows all of length four in ℓ¹, proper minor gcd one, determinant magnitude 34. Thus no division by two needed, primitive lifts 34 and 51 empty. No control_outcome returned.  
**Priority:** high

**R-THREE-332 | FOUR-230 Binary weight obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 01 overlap recurrence gives total −34k² by linear interpolation. Difference of w²−17kw at weights gives d(17k−s)=34k². k=1 d=1 impossible, d=2 gives s=0, larger divisors violate s≥d.  
**Artifacts:** REVIEW.tsv row 332. Parent RESULTS_INDEX.md:1759 REPORT.md:2189-2201 short17b.py weights17.py. rings/short17.txt and short17b.txt both none at 17. rings/weights17.txt restricted diagnostic through k=80 only. No control_outcome returned.  
**Priority:** high

**R-THREE-333 | FOUR-241 205 forward checks suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 240 floor lower debits j²/100 and (999−j)²/100. Change costs ≥2500 so seventh cannot fit 15600. Branch max over sign accounts for predetermined direction and allows independent suffixes.  
**Artifacts:** REVIEW.tsv row 333. Parent RESULTS_INDEX.md:1783 REPORT.md:2270-2278 list17.cpp ordered17.cpp. Rebuilt C++ rings/list17.txt 597 unconstrained,405 constrained. rings/ordered17.txt j outer then increasing budget restricts suffix to ≤j, giving 261 and 205 at net one. No control_outcome returned.  
**Priority:** high

**R-THREE-334 | FOUR-243 One transform after inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 241 at most 205. Each separated duel eliminates at least one candidate since open intervals disjoint. Base transform reusable because corrections have ≤12 full entries per candidate. Nonzero folds descend transitively.  
**Artifacts:** REVIEW.tsv row 334. Parent RESULTS_INDEX.md:1789 REPORT.md:2289-2301. Odd folded H<12 with fixed ±2 leaves 6 or 10 by half parity. Even opposite halves force both fixed entries jointly, otherwise H multiple four. 226,244 cover all cases in polylog work given prime list. Later 249 removes that input. Argument here.  
**Priority:** high

**R-THREE-335 | FOUR-244 Constructive moment separation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 243 H≥12 lower H(H+1); H=8 even or 3 gives 128 or 96 by support. Worst positive slack 100−12.48·8=.16. Sixth alternative 1340−12.48·96>0. Halving cumulative loss ≤.02.  
**Artifacts:** REVIEW.tsv row 335. Parent RESULTS_INDEX.md:1795 REPORT.md:2302-2317. Geometric denominators ≥4/n. 60/17+6π²/65536<sqrt(12.48), similarly .9 times main for 11.5. H=10 mean ≥4/(3π²), truncating 1024 loses <.0005. Hence one of bounded multiples succeeds. Derivation here.  
**Priority:** high

**R-THREE-336 | FOUR-246 Corrected ratio-three size in FOUR-226**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 226 original ratio-three ceiling at n=11 gives t=1, F(3/11)−F(1/11)=14/121<2/17.  
**Artifacts:** REVIEW.tsv row 336. Parent RESULTS_INDEX.md:1801 REPORT.md:2322-2325 separator_initial.txt. Revised t=4 gives 18/121, nearest third from n≥11 and t=1 at 7,8. No control_outcome returned.  
**Priority:** high

**R-THREE-337 | FOUR-247 Sparse geometric sum implementation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 244 sine sum telescopes by 2sin(πj/n)cos(2πmj/n). Width assertions bound total halving loss .001. H=10 cutoff 128 costs <.004 before and after location, still above 2/17.  
**Artifacts:** REVIEW.tsv row 337. Parent RESULTS_INDEX.md:1807 REPORT.md:2326-2337 separator.py. SAMcalc 3.1 rings/separator_test.txt q=17·2^512 projects to 17 size 8 scaled back. Lipschitz F gives gap ≤m/q for ±1 vs ±2. No control_outcome returned.  
**Priority:** high

**R-THREE-338 | FOUR-249 No prime list needed**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 243 stop after nonzero descents by 2 then 3. A vanished fold stays zero at all its divisors. Needed even and triple moment restrictions survive. 227 uses no other nonunit vanishings at coprime periods.  
**Artifacts:** REVIEW.tsv row 338. Parent RESULTS_INDEX.md:1813 REPORT.md:2338-2341. Odd H=10, B₀=2, one positive and two negative pairs. Averaging F over order a gives (1−a^−2)/6, thus mean ≥(2−2/9−2/49)/12>.135 as only one negative pair can have order three. Derivation here.  
**Priority:** high

**R-THREE-339 | FOUR-250 Integer energy-ten witness**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 249 kill positive pair by order u. If either negative survives move it nearest half by unit inversion, other adds same sign. Else divide by gcd and normalize positive distance to one.  
**Artifacts:** REVIEW.tsv row 339. Parent RESULTS_INDEX.md:1819 REPORT.md:2342-2344. Larger negative a≥3. Ceiling u/(4a) gives x in [1/(4a),1/(2a)]. At a=3 combined 4x−12x²≥1/4; a≥4 first difference alone exceeds 2/17 at both endpoints by 226. Derivation here.  
**Priority:** high

**R-THREE-340 | FOUR-291 Bounded synthesis at prime erased sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 289 √q≤X≤q^.55, m prime in [X/2,X], K=q^.30 floored. gcd(k,q) must divide m>k thus equals one when alias exists. For k>1 integer equality impossible, so distance ≥(q−m)/k.  
**Artifacts:** REVIEW.tsv row 340. Parent RESULTS_INDEX.md:1879 REPORT.md:2717-2730. Two aliases per k suffice to bound extra amplitude O(XK/q)=o(1), even without log loss. Sum absolute spectrum bounded by 4π²ζ(2). Cauchy on differences gives O(X) total variation. Derivation here.  
**Priority:** high

**R-THREE-341 | FOUR-292 Primary frequency protection**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 291 and 290 menu rounding protect O(J) coordinates with J=floor(q^.05). Count error O(Jq/X) repaired at O(J) jump cost by 271. Fourth moment O(X²) and mixed term O(J²/X²) times ideal primary power.  
**Artifacts:** REVIEW.tsv row 341. Parent RESULTS_INDEX.md:1885 REPORT.md:2731-2746. For fixed k,j at most one target prime so expectation O(log X/X), tail gains 1/J. Secondary powers q^−1.4,q^−1.05 and inverse tail q^−1.10 up to logs. Minkowski through A, denominator via reverse triangle for large X/√q. 312 later improves scope. Derivation here.  
**Priority:** high

**R-THREE-342 | FOUR-294 Four tones remove alias leakage**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 293 k=3 aliases at L/3±1 canceled by −P₃/9. M! divisible by 3k for k≤M eventually, so added indices coprime to each such k. Zero sum via inverse sin² weighting gives P₁/P₃→−1/9.  
**Artifacts:** REVIEW.tsv row 342. Parent RESULTS_INDEX.md:1891 REPORT.md:2763-2772. Pair martingale preserves total, off-diagonal covariances nonpositive and row sums zero, so absolute row sum ≤twice variance. O(N²L) per mode times W mass O(1/N). No control_outcome returned for algebraic leakage.  
**Priority:** high

**R-THREE-343 | FOUR-298 Uniform control of rotation sums**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 297 low harmonic derivative vanishing gives total second differences of cut H O(L^−2), hence normalized coefficients O(1/(Lr²)). Fibonacci approximation gives distance ≥c/r or grid 1/s at large r, so partial sum cost O(1/r²).  
**Artifacts:** REVIEW.tsv row 343. Parent RESULTS_INDEX.md:1897 REPORT.md:2797-2806. High center separated from zero makes product r(1+distance) ≥const·s times smaller factor. O(h) indices in dyadic group, reciprocal sum O(s log(2h)), contribution O(log(2h)/h) summable. Mean adjustment O(1/L). Argument here.  
**Priority:** high

**R-THREE-344 | FOUR-311 Simultaneous control and sparse-cap closure**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 306–310 spare-width clipping and start arcs give O(log²L) using joint mass O(L⁻³), rotation sum O(log²L), prime phase inverse square O(k log q). Thus high costs O(C²log⁶q/g)=o(1) for g≥Y²⁰.  
**Artifacts:** REVIEW.tsv row 344. Parent RESULTS_INDEX.md:1939 REPORT.md:2867-2964. Coprime pairs have positive probability via ∏(1−3/p²) and summable large-prime exclusions. After conditioning, 50−30−6≥14 dimensions. Leakage squared O(C⁴qY^−1/2) under cap, rounding O(q). Removes only capped case until 312. Argument here.  
**Priority:** high

**R-THREE-345 | FOUR-314 Two physical markers open the missing modes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Opposite intervals Fourier sum z^s(1−z^H)(1−z^(tL))/(1−z). H unit and t unit mod g give nonzero exactly outside multiples g, including cancellation at DC.  
**Artifacts:** REVIEW.tsv row 345. Parent RESULTS_INDEX.md:1945 REPORT.md:2989-2999. Two jump factors yield 8 times three absolute sines. Setting outside solution zero at g multiples equivalent by length-L inverse transform to zero repeat-class sums. rings/marker_cancel.txt.  
**Priority:** high

**R-THREE-346 | FOUR-315 Outside target cost tends to zero**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 313 outside h not 0,k. H>K prime keeps Hh/k at distance ≥1/k, perturbation o(1/k). For d=gcd(k,g/e), N has ≤Td admissible residues. Brun–Titchmarsh below Y^60 gives O(d log(2k)/k) and O(log²(2k)) for H reciprocal.  
**Artifacts:** REVIEW.tsv row 346. Parent RESULTS_INDEX.md:1951 REPORT.md:3000-3022. Uniform unit t costs O(log g). Sum over h harmonic and over k weighted d/k². e=1 forces d>1, divisor bound omitting one gives O(Y^−.5), e>1 weights O(Y^−1). Large k cost O(Y⁵g/Y^60)=o(1). Fixed C. Arithmetic here.  
**Priority:** high

**R-THREE-347 | FOUR-316 Repairing the marker cells**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 314 marker odd, even adjustment about c preserves outside real cross power. Since forced phases whole repeat classes, reflected adjustment also has zero class sums. Short-width avoidance costs ≤36 short sums times fiber two, NH=o(L).  
**Artifacts:** REVIEW.tsv row 347. Parent RESULTS_INDEX.md:1957 REPORT.md:3023-3036. Within each marker class redistribute over g−2 free cells preserving parity. O(H) amplitude harmless since H²=o(q). Conditional class rounding covariance gives O(q) outside, zero inside. 306 rank/length cancels product of divisibility counts, yielding O(q) inside too. Argument here.  
**Priority:** high

**R-THREE-348 | FOUR-319 Repeated prime factors allowed**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 318 even q. Unselected pool primes remain independent divisibility tests conditional on g by CRT even with repeated factors. At x=gNj divide congruence by g to modulus L, then cancel unit N.  
**Artifacts:** REVIEW.tsv row 348. Parent RESULTS_INDEX.md:1963 REPORT.md:3041-3046. 313 needs only g squarefree, 315 congruence uses gcd(k,g/e) irrespective of L. Removing O(log q) forbidden primes negligible against both polynomial-size prime intervals. Derivation here.  
**Priority:** high

**R-THREE-349 | FOUR-320 Odd parity by one negative marker**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Odd 318 choose K=q^.26,H≈q^.27, tail exponent 1.50−.52<1. Single negative marker changes S by −δ/g and variation by ≤2/g. One odd free gap makes counts integral after singleton removal.  
**Artifacts:** REVIEW.tsv row 349. Parent RESULTS_INDEX.md:1969 REPORT.md:3047-3089. 321 bad cutoff sum ≤O(gK/q^.5) plus sum k/(ek)^4 on e>1 or k sharing pool prime. 322 constant phase cutoff across markers costs HNq^.12/L=o(1) at low k. 323 totals −1 and zero imply equal floor-half weights. Argument here.  
**Priority:** high

**R-THREE-350 | FOUR-351 Negative peaks and neighbor product**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 349–350 conditional means at shifted center give Z=2−∏(1+1/p), arbitrarily negative.  
**Artifacts:** REVIEW.tsv row 350. Parent RESULTS_INDEX.md:2071 REPORT.md:3327-3334. At wrap d divides i both signs +1 since d odd. Other terms cancel. Expected reciprocal hit weight finite gives a.s. positive product with 2/g→π²/4.  
**Priority:** high

**R-THREE-351 | FOUR-354 Prime interaction moments**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Centered expansion via averaging d/p progressions. Coefficient on h_e is μ(e)g_(r/e)/(e g_r).  
**Artifacts:** REVIEW.tsv row 351. Parent RESULTS_INDEX.md:2077 REPORT.md:3351-3365. Singleton prime kills tuple even without index set closure. After charging M each remaining prime contributes O_k(p^(−1−ε)) or less, giving uniform even moments.  
**Priority:** high

**R-THREE-352 | FOUR-355 One-prime alternating signal**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Split f_pd by u then progression modulo d. On d≤√p incomplete cycles cost O(p^(−1/2+ε)); 354 controls rest.  
**Artifacts:** REVIEW.tsv row 352. Parent RESULTS_INDEX.md:2083 REPORT.md:3366-3375. Markov with k>8B controls fixed tolerance. Jensen on p²E_u X² gives arbitrary inverse powers at p^(1/6). Parity mean 1/p explains p^−3 term.  
**Priority:** high

**R-THREE-353 | FOUR-383 Uniform visibility on progressions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Uniform progression CRT omits step prime. Tail drop ≤Σ1/q²+O(log log P/H) on average. Use 380 with visibility slightly below ρ.  
**Artifacts:** REVIEW.tsv row 353. Parent RESULTS_INDEX.md:2131 REPORT.md:3685-3690. Parallel exponent 2+k−(k+1)C(ρ−ε) negative for large k. Ascending middle range moment per site O(1/log log P) and exponent >2. Small range 2cp/(Pb)=O(1/log P).  
**Priority:** high

**R-THREE-354 | FOUR-384 Invisible hits count negligibly**  
**Status:** Unconditional  
**Summary & key equation(s):** checked At b≤2ac a common midpoint hides zero and single large hits. 381 visible entropy shrinks by finite product tail probability.  
**Artifacts:** REVIEW.tsv row 354. Parent RESULTS_INDEX.md:2137 REPORT.md:3691-3704. Conditional pair expectation O(n/log²P) leaves multiplicity ≤n/log^1.5 P except O(log^−.5 P). Encoding those counts and values costs o(P), including equality at midpoint.  
**Priority:** high

**R-THREE-355 | FOUR-385 Parallel finite setback and closure principle**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Passing requires z−eps≤b(1−1/p). Lower b shrinks passing set while true class stays. Closure dominates either successful schedule.  
**Artifacts:** REVIEW.tsv row 355. Parent RESULTS_INDEX.md:2143 REPORT.md:3705-3708. rings/joint_hits.py and .txt 3.1 reproduce five lists, 509 counts 4,3,19,4. No control_outcome returned.  
**Priority:** high

**R-THREE-356 | FOUR-386 Singleton closure sample improvement**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 385 induction with simultaneous singletons, every continuing pass eliminates ≥1 prime. Lower noise corner maximizes passing.  
**Artifacts:** REVIEW.tsv row 356. Parent RESULTS_INDEX.md:2149 REPORT.md:3709-3712. rings/hit_closure.py and .txt 3.1 reproduce six and 23 gains at 127 and 509. All 30 at 1018, no positionwise minimum inferred. No control_outcome returned.  
**Priority:** high

**R-THREE-357 | FOUR-388 Fine visibility estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Pattern polynomial truncated below m=B/(30 log B) rounded down. CRT discrepancy ≤1/H per monomial.  
**Artifacts:** REVIEW.tsv row 357. Parent RESULTS_INDEX.md:2155 REPORT.md:3721-3732. m log(3K)~B/5 versus log H≥B−O(log B). Factorial cost beats (3Σ1/q)^m by exp(−(1/30+o(1))B). Markov at B^−2 and differentiability suffice.  
**Priority:** high

**R-THREE-358 | FOUR-389 Strong children in unresolved sets**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Non-strong root gives k far children automatically strong. Otherwise any root has enough distinct hitters by pair intersections ≤1.  
**Artifacts:** REVIEW.tsv row 358. Parent RESULTS_INDEX.md:2161 REPORT.md:3733-3745. Condition on alignments alone. Deleting intersections and fixed classes costs O(k) per child, negligible against LD/B. Near strong child loses <k further hits since each far prime hits once.  
**Priority:** high

**R-THREE-359 | FOUR-390 Two weights on a growing witness list**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Near tilt exp(B+D−log D) cancels near band D/B. Exceptional q divides a site difference, hence O((kL)²) such q.  
**Artifacts:** REVIEW.tsv row 359. Parent RESULTS_INDEX.md:2167 REPORT.md:3746-3760. k(B+D)=o(log P) keeps exceptional cost negligible. Near gain D−log D~D limits both exponents. k log L=o(log P) permits M>2/(1−λ).  
**Priority:** high

**R-THREE-360 | FOUR-431 Order and period reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Even scan forces χ(−1)=1. Double angle gives rational algebraic integer 2cos in (−2,2), hence orders 3,4,6.  
**Artifacts:** REVIEW.tsv row 360. Parent RESULTS_INDEX.md:2275 REPORT.md:4174-4179. Shift by multiplicative generator recovers cosine because sine nonzero. If prime missing from period, repeated period shifts reach its zero from 1.  
**Priority:** high

**R-THREE-361 | FOUR-432 Sparse jump bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Local nontrivial reduction kernel kills imprimitive frequencies. Principal prime factors contribute −1. Conjugates independent on units imply some unit frequency survives.  
**Artifacts:** REVIEW.tsv row 361. Parent RESULTS_INDEX.md:2281 REPORT.md:4180-4187. Nonunit lags cannot generate it under multiplication. Sinusoid loses ≤2 phases (one for odd h). Twelve directed pair terms times three jump positions give totient bounds 72 or 54.  
**Priority:** high

**R-THREE-362 | FOUR-433 Two rows per orbit**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Stabilizer trivial under χ permits two columns. Generator shift gives independent samples since sin angle nonzero. FOUR-02 uniqueness gives square inversion.  
**Artifacts:** REVIEW.tsv row 362. Parent RESULTS_INDEX.md:2287 REPORT.md:4188-4197. Inserted jumps yield slopes C_(i+1)−C_i. Their gcd equals entry gcd since C₀=0. Lift contributes ≥k times primitive mass from knots alone so k≤6.  
**Priority:** high

**R-THREE-363 | FOUR-434 Complete three-mark census**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Least coset return r requires r times assigned phase equal old value. Recursing covers all extensions up to conjugacy.  
**Artifacts:** REVIEW.tsv row 363. Parent RESULTS_INDEX.md:2293 REPORT.md:4198-4213. rings/{quartic,hex_phase,phase_verify}.py and .txt 3.1 match 66/34/53 lists. At 15,16 no signed triangle closure, 17 shared lag 1. Cubic matches 1,1,1,2,2. No sextic.  
**Priority:** high

**R-THREE-364 | FOUR-437 Finite budget at arbitrary weight**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Equal diagonal removes w, each side contributes w(w−1). Apply 432 to 3S support. S≤112 implies k≤56.  
**Artifacts:** REVIEW.tsv row 364. Parent RESULTS_INDEX.md:2299 REPORT.md:4266-4273. Each prime exponent of k≤5 and support inside p so k divides p^6. Nonzero integral peak bounds multiplier by w. rings/more_phase.py and level_cases.py screened 550/1169/1287, retained 8/7/6.  
**Priority:** high

**R-THREE-365 | FOUR-438 Anchored pair proof**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Split signed distance demands after halving half-turn. Oriented occurrence translates to anchored pair. Remaining pair capacity bounds deficit.  
**Artifacts:** REVIEW.tsv row 365. Parent RESULTS_INDEX.md:2305 REPORT.md:4274-4279. rings/level_pairs.cpp compiled locally GNU C++17 O3. Sorted extra marks can precede second anchor. w=2 starts at leaf. 63-cell 19034396 nodes, 346 vectors in level_pairs.txt.  
**Priority:** high

**R-THREE-366 | FOUR-442 Weight mismatch limits length**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Nonunit spectrum zero except DC for overlap, averaging p shifts gives pΔ/q integer. Distinct primes force q divides Δ.  
**Artifacts:** REVIEW.tsv row 366. Parent RESULTS_INDEX.md:2311 REPORT.md:4341-4352. At q>Δ kernel squares equal one mod p by count congruence. Thus p≤13 and q/p≤64. Enumerating powers above 64 gives 81,121,125,128,169,343.  
**Priority:** high

**R-THREE-367 | FOUR-443 Rotated orbit inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Size one fixes e. Phase one gives integral f. A nonzero integrated sine coordinate fixes f once integer overlap tried. Add w−r at zero normalization.  
**Artifacts:** REVIEW.tsv row 367. Parent RESULTS_INDEX.md:2317 REPORT.md:4353-4364. rings/rotated.py and rotated_match.py 3.1 reproduce rotated.jsonl and rotated_match.txt 52 to 33, sextic rows 44,45,48,50. Anchor covers all by translation.  
**Priority:** high

**R-THREE-368 | FOUR-446 Reduction from residue monoids**  
**Status:** Unconditional  
**Summary & key equation(s):** checked CRT factor zero idempotent one forces constant one. Otherwise nilpotent nonunits map to zero and units invert.  
**Artifacts:** REVIEW.tsv row 368. Parent RESULTS_INDEX.md:2323 REPORT.md:4373-4380. Surjectivity yields all six unit values. Centering is injective so periods coincide. Generator 3 gives 1,3,2,−1,−3,−2 satisfying second-order recurrence.  
**Priority:** high

**R-THREE-369 | FOUR-448 Three seven-level candidates**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Clear rational jump denominators then divide gcd. Bézout forces integral multiples of primitive vector.  
**Artifacts:** REVIEW.tsv row 369. Parent RESULTS_INDEX.md:2329 REPORT.md:4395-4400. rings/seven_bound.py and .txt 3.1 match 548 directions. Floor of quarter divided by minimum scale gives two options at 21 and one at 157.  
**Priority:** high

**R-THREE-370 | FOUR-450 Sparse catalog at minimum period**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Sparse case (5,2) only. 451–452 correction adds three to ordinary lag target for (10,4).  
**Artifacts:** REVIEW.tsv row 370. Parent RESULTS_INDEX.md:2335 REPORT.md:4409-4426. rings/seven_records.py and .txt 3.1 canonical overlap search returns two and 33 respectively. Orbit totals 1323 and 53361. Initial zero for dense class superseded.  
**Priority:** high

**R-THREE-371 | FOUR-04 Duplicate row**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 03 replace fourth row by first, RHS 128 vs 32 inconsistent.  
**Artifacts:** REVIEW.tsv row 371. Parent RESULTS_INDEX.md:2359 REPORT.md:71-74 dup.json. GEN3_COMPLEX_SOLVE 192 bits THREE_SCAN_DUP COMPLETED INVERTIBILITY_UNRESOLVED control_outcome COMPLETED_AS_DECLARED as parent. rings/FOUR_SCAN_DUP.submitted.json rings/THREE_SCAN_DUP.json.  
**Priority:** medium

**R-THREE-372 | FOUR-07 Inverse row norms**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Separate inverse row norm at half-turn reaches 191/12 at q=60. 05 gives upper 30, 06 exploits joint integrality instead.  
**Artifacts:** REVIEW.tsv row 372. Parent RESULTS_INDEX.md:2365 REPORT.md:99-102 norms.txt. Subsequently resolved by FOUR-212 REPORT.md:1999ff, sharp bound 16. No control_outcome returned.  
**Priority:** medium

**R-THREE-373 | FOUR-12 Correction of support inference**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Fourier zeros on annihilator force only zero sums by coset. Difference of two points in a nonidentity coset illustrates failure.  
**Artifacts:** REVIEW.tsv row 373. Parent RESULTS_INDEX.md:2371 REPORT.md:123-126. 10 uses modular doubling and tripling to bypass unsupported containment. No control_outcome returned.  
**Priority:** medium

**R-THREE-374 | FOUR-43 Graph controls and repaired witness**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 41 scale p times child sum against parent. Reversed scaling and duplicate reflected assignment at eight superseded.  
**Artifacts:** REVIEW.tsv row 374. Parent RESULTS_INDEX.md:2383 REPORT.md:440-443 waves.txt. Direct grouping n=4,8,9,16 and shell checks scope only. No control_outcome returned.  
**Priority:** medium

**R-THREE-375 | FOUR-48 Divisibility filter correction and checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 46 crossing test needs only mod eight at 2. Mod twelve discarded valid odd contributions. 171967 reduced groups, 119606 outside graph criterion at 24.  
**Artifacts:** REVIEW.tsv row 375. Parent RESULTS_INDEX.md:2389 REPORT.md:476-481 links.py cross8.txt. rings/witness.txt confirms order-three half-integral intersection. Graph silence is not an exclusion. No control_outcome returned.  
**Priority:** medium

**R-THREE-376 | FOUR-116 Common kernel question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context 115 five shared-kernel examples motivate necessity question.  
**Artifacts:** REVIEW.tsv row 376. Parent RESULTS_INDEX.md:2401 REPORT.md:1105-1115. Resolved negatively by 117, six singles. No control_outcome returned.  
**Priority:** medium

**R-THREE-377 | FOUR-198 Valuation defect and repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 197 supersedes differing halves left intact with XOR because z^h=1 mod (1+z)^h. Equal halves divide out that power. n=64 c,e change 0,0 to 2,4.  
**Artifacts:** REVIEW.tsv row 377. Parent RESULTS_INDEX.md:2437 REPORT.md:1888-1891 escape_checks.py. rings/escape_checks.txt all words at 8,16 then 100 each at 32,64,128 and 372 interval trials. No control_outcome returned.  
**Priority:** medium

**R-THREE-378 | FOUR-204 Dense and product inverse timing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 202 direct equality per dyadic 2..512 with caches cleared before cold run, warm repeat, dense through 128. Sampling excluded.  
**Artifacts:** REVIEW.tsv row 378. Parent RESULTS_INDEX.md:2443 REPORT.md:1933 dyadtest.py. SAMcalc 3.1 rings/dyadtest.txt matches exact outputs. Parent .00276 vs .748 seconds at 128 describes that run only. No control_outcome returned.  
**Priority:** medium

**R-THREE-379 | FOUR-209 Nonzero cosine at zero**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 208 omitting cosine at zero fails q=12 since e.g. 3·4 vanishes mod 12.  
**Artifacts:** REVIEW.tsv row 379. Parent RESULTS_INDEX.md:2449 REPORT.md:1977-1980 allscan_initial.txt. rings/allscan.py centers by table value at zero then restores z times input sum. No control_outcome returned.  
**Priority:** medium

**R-THREE-380 | FOUR-242 Five-free boundary controls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 240 debit exact step-weighted squared distance with fixed sites normalized at step two. Decreasing t makes excess monotone, permitting early break. Strict residual excludes ambiguous midpoint.  
**Artifacts:** REVIEW.tsv row 380. Parent RESULTS_INDEX.md:2473 REPORT.md:2279-2288 decode17.py. SAMcalc 3.1 rings/decode17.txt all q=2..9 except 5 signed extremes and six larger. At both 17 patterns midpoint six candidates, none valid, ±10^−13 relative selects opposite endpoints. No control_outcome returned.  
**Priority:** medium

**R-THREE-381 | FOUR-245 Seventeen candidates at length seventeen**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 243 direct search threshold 4q² on 17 times scaled gap. If incumbent fails, replace even if challenger also invalid, then check survivor everywhere.  
**Artifacts:** REVIEW.tsv row 381. Parent RESULTS_INDEX.md:2479 REPORT.md:2318-2321 duel17.py. SAMcalc 3.1 rings/duel17.txt 700 seeded cases, max 17 at 17, rejects ties at 17 and 1037 and selects either side. No control_outcome returned.  
**Priority:** medium

**R-THREE-382 | FOUR-248 Separating size census**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 247 direct sparse integer threshold tested on all ordinary pairs at 6..40 five-free and seeded four or six distances on fourteen lengths.  
**Artifacts:** REVIEW.tsv row 382. Parent RESULTS_INDEX.md:2485 REPORT.md:2336 separator_test.py separator_more.py. rings/separator_test.txt 1339+228+185=1752. rings/separator_more.txt 560 including 270 first-multiple moment hits, independently summed by lag. No control_outcome returned.  
**Priority:** medium

**R-THREE-383 | FOUR-300 Exact simultaneous interval tests**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 297 solve both rotations scaled by uv before global denominator ab(a+b), odd extension at separated differences. Correlation with A then odd because A*A* is even.  
**Artifacts:** REVIEW.tsv row 383. Parent RESULTS_INDEX.md:2539 REPORT.md:2837-2840 fib_correct.py. SAMcalc 3.1 rings/fib_correct.txt periods 800,2100,5500,14400 match imposed values, peak scaled corrections 27040,631176,14645840,313543440 and sums zero. Arbitrary responses test algebra only. No control_outcome returned.  
**Priority:** medium

**R-THREE-384 | FOUR-317 Exact marker controls**  
**Status:** Unconditional  
**Summary & key equation(s):** checked 313 one tone control gcd(H,q)=gcd(t,g)=1. Marker reflection odd and adjustment even imply odd cross correlation, zero response off target correction in real part.  
**Artifacts:** REVIEW.tsv row 384. Parent RESULTS_INDEX.md:2557 REPORT.md:3037-3040 marker_cancel.py. SAMcalc 3.1 rings/marker_cancel.txt g=3,15,21,35 uncanceled counts 1,3,3,3 to zero, missing nonzero modes L−1. Algebra only. No control_outcome returned.  
**Priority:** medium

**R-THREE-385 | FOUR-359 Prime deletion and neighbor checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Prime deletion, expansion and wrap tested with exact fractions on five radicals.  
**Artifacts:** REVIEW.tsv row 385. Parent RESULTS_INDEX.md:2581 REPORT.md:3413-3416 staircase_check.py:1-end. rings/staircase_check.py and quarter_only.py extracted recurrence, staircase_check.txt confirms 5009 and 32 at 15015. No control_outcome returned.  
**Priority:** medium

**R-THREE-386 | FOUR-439 Weight-two extension**  
**Status:** Unconditional  
**Summary & key equation(s):** checked Starting at three excluded two-mark examples. Reinstating them leaves 434 fixed.  
**Artifacts:** REVIEW.tsv row 386. Parent RESULTS_INDEX.md:2635 REPORT.md:4280-4294. rings/level_cases.txt and level_pairs.txt add cubic 7,9. One mark has invariant overlaps hence minimum two. No control_outcome returned.  
**Priority:** medium

**R-THREE-387 | FOUR-192 Reference admission corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context FOUR_GAP_VALUE and FOUR_RATE_VALUE rejected KeyError('output') at admission. No returns or control_outcome.  
**Artifacts:** REVIEW.tsv row 387. Parent RESULTS_INDEX.md:2683 REPORT.md:1834 gap_rejected.txt. 191 explicit operand BOUND tasks succeeded. Replayed corrected keys only.  
**Priority:** low

**R-THREE-388 | FOUR-201 Filename reuse repaired**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context 191 generator renamed surplus_gap.py after overwriting earlier two-distance script. Reconstructed 06 q=5..39 and both witnesses.  
**Artifacts:** REVIEW.tsv row 388. Parent RESULTS_INDEX.md:2689 REPORT.md:1909-1912 gap.py. rings/gap.txt matches retained parent output. Source reconstruction, no control_outcome returned.  
**Priority:** low

**R-THREE-389 | FOUR-295 Coarse half-fill rank search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context Balanced coarse trial sought full d row rank with extra sum. No hits on stated ranges or sampled triples.  
**Artifacts:** REVIEW.tsv row 389. Parent RESULTS_INDEX.md:2713 REPORT.md:2773-2776 quarter_search.txt quarter_three.txt. 296 replaces sufficient condition by unequal intervals. No control_outcome returned.  
**Priority:** low

**R-THREE-390 | FOUR-444 Prime power list correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context Initial coarse list missed 7³. 442 restores it.  
**Artifacts:** REVIEW.tsv row 390. Parent RESULTS_INDEX.md:2737 REPORT.md:4363-4364. 343 requires Δ multiple 49 and w²−r²=49 implies (w−r,w+r)=(1,49) or (7,7), impossible here. No control_outcome returned.  
**Priority:** low

THREE_SCAN_DUP control_outcome COMPLETED_AS_DECLARED. See individual rows for other receipts.
Unless specified in the cited row, no control_outcome returned. Local reproduction uses SAMcalc 3.1.0. See REPORT.md for environments and CONNECTIONS.md for joins.

**R-THREE-391 | Label-dependent gain**  
**Status:** Unconditional  
**Summary & key equation(s):** For hit labels at fixed finitely many offsets and measurable finite A,B with absolute A bounded below by a positive constant, AY+B has bounded smooth density. Derivative j is bounded after conditional averaging by the expected conditional bound times inf(abs A)^(−1−j).  
**Artifacts:** REVIEW.tsv FOUR-358 row 278, FOUR-360 row 279, CONNECTIONS.md, label conditioning. No control_outcome returned.  
**Priority:** high

**R-THREE-392 | Survivor and neighbor projection**  
**Status:** Unconditional  
**Summary & key equation(s):** Given the TWO-68–70 full-measure countable cover bound supplied by reviewer ONE, arbitrary coupling with the neighbor vector has Lipschitz images of dimension at most 47/50. Cross the covers at common dyadic scales.  
**Artifacts:** REVIEW.tsv FOUR-358 row 278, CONNECTIONS.md and ../ONE/CONNECTIONS.md lines 7–11. No control_outcome returned.  
**Priority:** high

**R-THREE-393 | Second boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** At λ=1 the second-order signs cancel. Exceptional thresholds also require finer local variation information.  
**Artifacts:** REVIEW.tsv FOUR-387 row 281, FOUR-388 row 357, REPORT.md, Which information survives adding neighbors. No control_outcome returned.  
**Priority:** high
**R-THREE-394 | Grouped partition pruning**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Peer handoff outside the assigned rows. Initial union needs the positive successive gap j−i. The reversed gap weakens pruning and does not affect exactness.  
**Artifacts:** CONNECTIONS.md last paragraph, histogram_check.py and histogram_check.txt. No control_outcome returned.  
**Priority:** medium

**R-THREE-395 | Doubling obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the residual and integrality assumptions of doubling.md, at most 29 (28 at parent precision) same-direction two-of-nine pairs coexist by averaging over disjoint edit pairs and bounding the odd Möbius deficit.  
**Artifacts:** doubling.md, parent FOUR/REPORT.md:75–81,2265–2273, reviewer ONE handoff 3338 s and TWO 3436, 3498, 3534 s. No control_outcome returned.  
**Priority:** high

**R-THREE-396 | Cross edges of the 26-edge join**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** True cross edges excluded, true clique edges need summed error ≥1.4105 under the nine-site common baseline assumptions.  
**Artifacts:** doubling.md final section, FOUR handoff 3622 s. No control_outcome returned.  
**Priority:** medium

**R-THREE-397 | Uniform mixed covariance bound**  
**Status:** Unconditional  
**Summary & key equation(s):** For 5∤q and distinct nonfixed half-lags, absolute oriented sum below 1.403 at δ≤.05884. Resolves the clique case of R-THREE-396.  
**Artifacts:** doubling.md final section, crosscov.py, crosscov.txt, parent FOUR/REPORT.md:2022–2037, ONE handoff 3677 s, shared stronger result in CONNECTIONS.md and ../FOUR/auditjoint.log. No control_outcome returned.  
**Priority:** high

**R-THREE-398 | Shared joint threshold refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** Same five-free assumptions as 397. TWO's covariance refinement gives a .685 minimum sum and at most 25 pair-only candidates.  
**Artifacts:** REPORT.md last two paragraphs, ../TWO/four/peak.py and peak.out, ../TWO/pair685.py and pair685.out. Shared calculation, no control_outcome returned.
**Priority:** high

**R-THREE-399 | Two hubs and twelve leaves**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-240 precision and 5∤q the same-direction two-edit layer has at most 23 candidates. The 12-leaf exclusion also applies to opposite pairs with eleven double links.  
**Artifacts:** pair23.md, balanced23.py, balanced23.txt, TWO 4117 s layout and 4148 s compact obstruction, ../FOUR/mesh.py, ../TWO/pair685.py and pair685.out, ../TWO/four/peak.py. No control_outcome returned.  
**Priority:** highest

**R-THREE-400 | Singleton exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** Valid five-free scans at FOUR-240 precision admit at most 23 singleton candidates by the positive-copy bound on the doubling push.  
**Artifacts:** singleton.md, doubling.md, ../FOUR/mesh.py, TWO 3498 s quadratic inequality. No control_outcome returned.  
**Priority:** highest

**R-THREE-401 | Global screened list audit**  
**Status:** Unconditional  
**Summary & key equation(s):** Valid binary scans, 5∤q, error strictly below 1/17. At most 23 candidates after the indicated screens, combining the pure cases and mixed prefix proof.  
**Artifacts:** audit/NOTES.md, audit/mixplus.cpp and audit/mixplus.txt (corrected in 403), original audit/mixfinal.cpp, audit/mixfinal.txt, audit/trace, audit/low.py and audit/low.txt. Shared sources ../ONE/ring and ../TWO/opposite.py, ../TWO/oppshow.py. No control_outcome returned.  
**Priority:** highest

**R-THREE-402 | Pure pair Fourier veto**  
**Status:** Unconditional  
**Summary & key equation(s):** Same-direction 23 under the scalar screens forces a complete two-by-ten rectangle, impossible under the additional FOUR-05 Fourier test.  
**Artifacts:** pair23.md final section, TWO 4393 s, ../TWO/pair685.py, audit/mixed427.py and audit/mixed427.txt from FOUR 4386 s. No control_outcome returned.  
**Priority:** highest

**R-THREE-403 | Corrected global 22**  
**Status:** Unconditional  
**Summary & key equation(s):** Same valid scan hypotheses as 401 plus necessary Fourier screen. At most 22 remain. Root residual rounding corrected for odd s in both enumerations.  
**Artifacts:** audit/NOTES.md, audit/mixplus.cpp, audit/rectplus.cpp and matching .txt and .trace files. Original mixfinal.cpp and rect.cpp runs superseded. TWO handoffs 4528 and 4552 s. No control_outcome returned.  
**Priority:** highest

**R-THREE-404 | Exchange clique certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Five-free distinct nonfixed folded lags, uniform cosine contrast ≤1.7652. At most four mutually compatible lags. The necessary graph has 28 additional small-order directions beyond tripling and third shifts.  
**Artifacts:** exchange.md, exchange.py, exsmall.py, exclique.py and corresponding .txt. Handoffs ONE 4628 s, TWO 4654 s, FOUR 4662 and 4688 s. No control_outcome returned.  
**Priority:** highest

**R-THREE-405 | Pure pair overlap audit**  
**Status:** Unconditional  
**Summary & key equation(s):** At most 14 pure pairs per net type with the Fourier filter and previous assumptions.  
**Artifacts:** exchange.md, overlap_check.py and overlap_check.txt, FOUR 4775 and 4792 s, R-FOUR-456. No control_outcome returned.  
**Priority:** high

**R-THREE-406 | Fourteen-edge exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the previous Fourier hypotheses neither pure pair layer admits fourteen edges. Ten opposite patterns still pass these degree checks at thirteen edges.  
**Artifacts:** exchange.md, overlap_check.py and bip.py with corresponding .txt, TWO 4817 and 4854 s, FOUR 4851 s. No control_outcome returned.  
**Priority:** high

**R-THREE-407 | Global exchange-screened cap 20**  
**Status:** Unconditional  
**Summary & key equation(s):** On valid binary scans with 5∤q and absolute MSE errors below 1/17, the Fourier-screened list has at most 20 candidates.  
**Artifacts:** audit/NOTES.md, audit/cap20.cpp, audit/cap20.txt, audit/cap20.trace, exchange.md. Inspected source ../ONE/ring/cap20.cpp. Independent alternate ../TWO/rectaudit/safe20.out. FOUR-243 tournament needs ≤19 comparisons. No control_outcome returned.  
**Priority:** highest
