**TWO-141 | Single bit density equals twice the horizontal excess**
**Status:** Unconditional
**Summary & key equation(s):** SAM C_k=[4|A_k|≥2^⌊⌊log₂ k⌋{√2 k}⌋] with A from TWO-137. Bit C_k has natural density I=2Θ−1, all finite distinct powers as in TWO-140 have product Bernoulli(I) laws over integers even after density-zero substitutions. RH equivalent to zero density and to every bit zero.
**Artifacts:** EQUIDISTRIBUTION.md §§TWO-137–141, equid.py, equid.txt, REPORT.md, outbox.jsonl line 128
**Priority:** highest

**TWO-140 | Fair bits along distinct powers**
**Status:** Unconditional
**Summary & key equation(s):** SAM geometric A from TWO-137 on any finite set of distinct powers ⌊k^α⌋, 0<α≤1 and k in any fixed infinite progression. Off RH joint Haar law at arbitrary circle lengths, so rounded parity gives fair independent limiting bits. On RH all bits zero. Quarter words have common local laws but off RH Hamming density 1/2 to the fixed reference.
**Artifacts:** EQUIDISTRIBUTION.md §§TWO-137–140, equid.py, equid.txt, REPORT.md, outbox.jsonl lines 124–125, related external use ../FOUR/MIXTURE.md §FOUR-191 and ../FOUR/BALANCE.md §FOUR-185
**Priority:** highest

**TWO-142 | Sharp observation rank at nearby sites**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-137 A at k+⌊t_j k^a⌋ for r+1 distinct fixed rational offsets, 0<a<1, common circumference M>0. Off RH joint uniformity iff r(1−a)<I, sufficient also for distinct real offsets. Lagged B discrepancy density 1/2 above the pair threshold, zero below.
**Artifacts:** EQUIDISTRIBUTION.md §§TWO-139–142, REPORT.md, outbox.jsonl lines 127–128
**Priority:** highest

**TWO-139 | Size on almost every site**
**Status:** Unconditional
**Summary & key equation(s):** SAM S of TWO-137, off RH every fixed log derivative has exponent I=2Θ−1 outside vanishing relative measure on every fixed log window by Ingham density and Turán–Nazarov. No edge attainment assumption. log(1+|A_k|)/log k tends to I in density also on RH.
**Artifacts:** EQUIDISTRIBUTION.md §TWO-139, RESPONSE.md §TWO-71, REPORT.md, outbox.jsonl lines 124–125,127
**Priority:** highest

**TWO-137 | Rational geometric phase**
**Status:** Unconditional
**Summary & key equation(s):** SAM h_n=b_n−2b_{⌊n/2⌋} with b_n=⌊ψ(n)/log 54⌋ and A_k=k⁻³Σ_{n≤k³}h_n(1−k⁻²)^{n−1}, k≥2. A_k=S(k)+O(1/k) with absolutely convergent gamma-weighted zero expansion for S. RH implies |A_k|<1/4 at every k. Linear coefficient correction in FOUR-116 cancels in TWO-123.
**Artifacts:** EQUIDISTRIBUTION.md §TWO-137, DETECTOR.md §TWO-33, QUARTER.md §TWO-123, equid.py, equid.txt, REPORT.md, outbox.jsonl lines 124–126, ../FOUR/OCTAVE.md §FOUR-57, ../FOUR/BITS.md §FOUR-116
**Priority:** highest

**TWO-159 | Exponential localization from finite samples**
**Status:** Unconditional
**Summary & key equation(s):** SAM D of TWO-153, b>1 fixed, sites 2T−1+j/(2M), 0≤j<2M, M=ceil(log² T). Every symmetric fit within O(T) of ≤M nodes with 1/M²≤β≤1−1/M², 1≤|γ|≤M, recovers each fixed multiplicity m and has distance ≤exp((−2max(β,1−β)/m+o(1))T). No spurious compact limits inside strip.
**Artifacts:** STRIP.md §§TWO-153,159, REPORT.md, outbox.jsonl line 137
**Priority:** highest

**TWO-160 | Uniform recovery through a sharp height**
**Status:** Unconditional
**Summary & key equation(s):** SAM fits of TWO-159, fixed 0<ε<1. Through cosh(πγ/b)≤(1−ε)T/sin(π/(2b)) both lists match within exp(−Ω(T/log log T)), allowing partners beyond the boundary. Critical model pairs above the 1+ε threshold are invisible within unit error.
**Artifacts:** STRIP.md §§TWO-159–160, resolve.py, resolve.txt, REPORT.md, outbox.jsonl line 138
**Priority:** highest

**TWO-153 | A finite digit measurement with doubly exponential damping**
**Status:** Unconditional
**Summary & key equation(s):** SAM h increments through exp(bu/(b−1)), b>1. Fixed inverse log kernel with W(s)=exp((s−b/2)²−cos(π(s−b/2)/b)) gives D=−Σ m_ρ P(ρ)W(ρ)e^(ρu)/log 54+O_b(1). Any bounded-error reconstruction has all ordinary zeros as poles of its Laplace transform with known residue factors. Earlier unscaled filters give the same order on smaller strips.
**Artifacts:** STRIP.md §TWO-153, EQUIDISTRIBUTION.md, strip.py, strip.txt, REPORT.md, outbox.jsonl lines 134–136
**Priority:** highest

**TWO-156 | Arithmetic coding without input zero locations**
**Status:** Unconditional
**Summary & key equation(s):** SAM h measurement on [T,2T] with common cutoff ceil(exp(2bT/(b−1))), rational b>1. Finite dyadic parameter search costs ≤(1+o(1))Q_b transmitted bits and gives bounded error, hence recovers the whole divisor. Running time unpriced.
**Artifacts:** STRIP.md §§TWO-153–156, REPORT.md, outbox.jsonl lines 134–136
**Priority:** highest

**TWO-155 | Minimax lower bound for any bounded analytic measurement on a strip**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite symmetric class (2) and any fixed nonzero bounded analytic multiplier real on the real axis in 0<Re s<b, b>1. At any fixed positive accuracy the liminf of uniform bit cost divided by Q_b is ≥1. Matched by TWO-154.
**Artifacts:** STRIP.md §§TWO-154–155, REPORT.md, outbox.jsonl lines 135–136
**Priority:** highest

**TWO-154 | Symmetric model upper constant**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, symmetric zero class (2) in STRIP.md with reciprocal height margins, leading zeta count bound and total displacement O(Y log log(10+Y)), b>1. Unit uniform approximation of Z_W on [T,2T] costs ≤(1+o(1))Q_b with Q_b=bT log T log log T/(2π² log 2). Ordinary zeros satisfy (2).
**Artifacts:** STRIP.md §§TWO-153–154, DETECTOR.md, REPORT.md, outbox.jsonl lines 134–136
**Priority:** highest

**TWO-163 | Arbitrarily damaged samples below one half**
**Status:** Unconditional
**Summary & key equation(s):** SAM smoothed digit readings, fixed e<1/2 fraction arbitrary replacements, q=ceil(2N/(1−2e)) with N of order log T log log T bounding both signs through Y of TWO-154, M=ceil(log² T), spacing (q+M)^−4. Fits of TWO-159 with at most N points attaining tolerance T on q−floor(eq) readings recover the fixed and growing windows and uniform exp(o(T)) waveform accuracy. Half ambiguity for model.
**Artifacts:** STRIP.md §§TWO-159–163, REPORT.md, outbox.jsonl line 139
**Priority:** highest

**TWO-42 | Weak Mertens converse and mean-square expansion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For M(x)=Σ_{n≤x}μ(n), ∫₁^X M² dx/x²=O(log X) iff RH, all nontrivial zeros simple and Σ|1/(ρζ′(ρ))|² finite. Under these conditions the integral divided by log X tends to that sum. Same criterion with residues of 1/[s(s+1)ζ(1/2+s)] for the triangular inversion, including the constant mode in its mean.
**Artifacts:** MERTENS.md §§TWO-42–44, DIVISOR.md §TWO-40, REPORT.md, outbox.jsonl lines 44–47
**Priority:** highest

**TWO-43 | Adjacent-zero chord**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, under RH and simplicity, on a≤Re z≤b for consecutive P=ξ(1/2+iz) zeros, |1/P(z)|≤Σ_{v=a,b} 1/(|P′(v)| |z−v|). No spacing lower bound.
**Artifacts:** MERTENS.md §TWO-43, REPORT.md, outbox.jsonl lines 44–47
**Priority:** highest

**TWO-44 | Finite-window smoothing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, under TWO-42 condition 2, slope σ=1/T and Gaussian bandwidth exp(2T) give logarithmic normalized L² tail ≤CΣ_{|γ|>Y}|rγ|² in limsup for either specified transform.
**Artifacts:** MERTENS.md §TWO-44, DIVISOR.md §TWO-40, REPORT.md, outbox.jsonl lines 44–47
**Priority:** highest

**TWO-46 | Full reciprocal-power energy law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, corrected G=w/((w−1)ζ(w)), r>0, or uncorrected integer r≥1. Energy through T divided by T^(2r−1) for r>1/2, log T at equality and one below has extended-real limit. For r≥1/2 finite iff RH, simplicity, S_r=Σ1/(|ρ|²|ζ′(ρ)|^(2r)) finite. Limit S_r/[(2r−1)Γ(r)²] above half and S_r/π at log normalization for half.
**Artifacts:** POWERS.md §§TWO-46–51, MERTENS.md, DIVISOR.md §TWO-40, REPORT.md, outbox.jsonl lines 48–51
**Priority:** highest

**TWO-47 | Sparse energy control rules out interior monodromy**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, any TWO-46 source with E_r(T)=O(W_r(T)) on an unbounded sequence. Polynomial boundedness of truncated transforms and exponential propagation give RH.
**Artifacts:** POWERS.md §TWO-47, REPORT.md, outbox.jsonl lines 50–51
**Priority:** highest

**TWO-48 | Sparse sequence forces square mass**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, TWO-47 hypotheses, r≥1/2. Half-disk two-constants estimate and finite Bessel bound imply simplicity and S_r<∞, including the logarithmic endpoint.
**Artifacts:** POWERS.md §TWO-48, REPORT.md, outbox.jsonl lines 50–51
**Priority:** highest

**TWO-51 | Simultaneous criterion and extended limits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, normalized energies finite for every integer k iff RH, simple nontrivial zeros and subpower 1/ζ′ at them. TWO-42 means and TWO-45 aggregate normalized sensitivities diverge to infinity if their spectral conditions fail.
**Artifacts:** POWERS.md §TWO-51, MERTENS.md, REPORT.md, outbox.jsonl line 51
**Priority:** highest

**TWO-53 | Logarithmic tangent criterion**
**Status:** Unconditional
**Summary & key equation(s):** SAM. For each fixed positive integer j, ordinary RH iff D_j=exp(−u/2)ν^{*j}([0,u]) has finite total energy, ν defined by prime-power atoms and continuous term. Under RH exact Gram formula and ∫D₁²=2∫log²|ζ|dP.
**Artifacts:** TANGENT.md §TWO-53, POWERS.md §TWO-47, REPORT.md, tangent.py, tangent.txt, outbox.jsonl line 52
**Priority:** highest

**TWO-54 | Small values at the line**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under RH and probability dP=dt/[2π(.25+t²)], lim A P(|ζ(1/2+it)|<1/A)=S_{1/2}/π including +∞, with S_r as in TWO-46. Multiple critical zero forces divergence.
**Artifacts:** TANGENT.md §TWO-54, MERTENS.md §TWO-43, REPORT.md, outbox.jsonl line 53
**Priority:** highest

**TWO-55 | Three measurements of the half-power constant**
**Status:** Unconditional
**Summary & key equation(s):** Under ordinary RH normalized even log moments via tangent cross energies, the small-value coefficient and half-power energy coefficient all equal S_{1/2}/π, allowing infinity.
**Artifacts:** TANGENT.md §§TWO-53–55, POWERS.md §TWO-46, REPORT.md, outbox.jsonl lines 53–54
**Priority:** highest

**TWO-24 | RH iff the second sign register is always negative**
**Status:** Unconditional
**Summary & key equation(s):** SAM extension. For either TWO-22 prefix through 1024 and any admissible continuation, RH iff J_N=Σ_{2≤n<N}(N−n)q_n<0 for every N≥3, iff either one-sided bound on J_N/N, iff |J_N|/N uniquely maximized at 19 with value 9/19. Uses classical integrated explicit formula, Landau argument and TWO-25.
**Artifacts:** ENTIRE.md §§TWO-21–25, REPORT.md, entire.py, entire.txt, half.py, half.txt, samcalc_v3_4.py, outbox.jsonl lines 24–28
**Priority:** highest

**TWO-21 | Entire exponential from signs with exact shifted zero divisor**
**Status:** Unconditional
**Summary & key equation(s):** SAM centered log lcm increments divided by √n, direct residual scheme with decision error ≤1/16. exp(Σ q_n n^(−s)/log n) from Re s>1 extends as K·(s−1/2)ζ(s+1/2)exp H(s) for H entire. Half-amplitude and doubling variants detailed.
**Artifacts:** ENTIRE.md §§TWO-19,21, REPORT.md, entire.py, entire.txt, samcalc_v3_4.py, outbox.jsonl lines 21–23
**Priority:** highest

**TWO-19 | Causal sign encoding modulo entire functions**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, any real measure on (1,∞) of variation ≤1/2 per unit cell. Growing Lagrange stencil at powers of 32 gives signs with Dirichlet transform minus measure transform entire.
**Artifacts:** ENTIRE.md §TWO-19, REPORT.md, entire.py (stencil checks), entire.txt, outbox.jsonl line 20
**Priority:** highest

**TWO-78 | Width log(3/2)**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition with analytic tail. For h=log(3/2), D_h(x)>0 for every x≥h iff RH. On RH D_h>.000027. Finite direct bound to 11 and higher powers through 27 unconditional.
**Artifacts:** TRIANGLE.md §TWO-78, narrow.py, narrow.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 80
**Priority:** highest

**TWO-76 | Triangular prime inequality**
**Status:** Unconditional
**Summary & key equation(s):** Analytic number theory. For each fixed h≥1, D_h(x)>0 for all x≥h iff RH. On RH uniform gap >.001. Corrects preliminary line 78 by bounding the adverse trivial-zero contribution and taking all even powers.
**Artifacts:** TRIANGLE.md §TWO-76, RESPONSE.md, ENTIRE.md, REPORT.md, outbox.jsonl lines 78–79
**Priority:** highest

**TWO-74 | Tail sign**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition and analytic number theory. For fixed 1<c<2 eventual nonpositivity of B_c(L) over real L is equivalent to RH, also with infinite upper endpoint. Endpoint averages are uniform on [0,1].
**Artifacts:** RESPONSE.md §TWO-74, ROUGH.md, REPORT.md, outbox.jsonl lines 75–77
**Priority:** highest

**TWO-71 | Signed rough error law**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition and analytic number theory. For Y→∞ both signed parts of the rough Möbius response minus the Dickman model have Lp norm Y^(Θ−1+o(1)) for each fixed 1≤p≤∞ even on [0,log³ Y].
**Artifacts:** RESPONSE.md §TWO-71, ROUGH.md, REPORT.md, outbox.jsonl lines 71,73–74
**Priority:** highest

**TWO-148 | Joint normality for all distinct right spectra**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic record U is zero on RH and base-two normal otherwise. Any d phases obeying (3) of ROTATION.md with distinct nonempty right parts give joint length-L pattern frequencies 2^(−dL) by a public finite polynomial schedule with r=max(1,4⌊log₂ m⌋) on octave m.
**Artifacts:** UNIVERSAL.md §TWO-148, ROTATION.md, EQUIDISTRIBUTION.md, REPORT.md, outbox.jsonl lines 132–133
**Priority:** highest

**TWO-150 | Every binary decision table recurs**
**Status:** Unconditional
**Summary & key equation(s):** SAM U on a finite known list of pairwise distinct right parts as in TWO-148, at most one empty. Every finite binary test table occurs on contiguous sites up to column complements. Increasing fresh-site query cost equals unrestricted binary cost under any fixed substitution budget and unpriced waiting.
**Artifacts:** UNIVERSAL.md §TWO-150, REPORT.md, outbox.jsonl lines 132–133
**Priority:** highest

**TWO-149 | Exact list decoding threshold**
**Status:** Unconditional
**Summary & key equation(s):** SAM U for d distinct right parts including at most one empty. Minimum upper natural error density for a common received word equals 1/2−E|S_d|/(2d) with S_d a fair sign sum. Finite-prefix decoder works for unique recovery below 1/4.
**Artifacts:** UNIVERSAL.md §TWO-149, ROTATION.md §TWO-145, REPORT.md, outbox.jsonl line 133
**Priority:** highest

**TWO-143 | Orthogonal one-bit observation of the right divisor**
**Status:** Unconditional
**Summary & key equation(s):** SAM R_k=[4|A_k|≥1](⌊A_k+2√2 k⌋ mod 2) and any two real phases with the spectral decay, sparsity and amplitude bounds of ROTATION.md (2) with distinct right coefficient measures. Limiting disagreement exactly 1/2 on each progression by derivative decay, sparse spectrum and Weyl. On RH arithmetic record all zero.
**Artifacts:** ROTATION.md §TWO-143, EQUIDISTRIBUTION.md, REPORT.md, outbox.jsonl line 129
**Priority:** highest

**TWO-145 | Finite-prefix spectral decoder**
**Status:** Unconditional
**Summary & key equation(s):** SAM geometric phase and class (3) of ROTATION.md. For the rotated record of TWO-143 under <1/4 upper natural substitution density a finite search at each N gives vague convergence on Re z>0 to the coefficient measure, determining every right zero and multiplicity. Uses uniform Ingham and the classical zero-free region.
**Artifacts:** ROTATION.md §§TWO-143–145, EQUIDISTRIBUTION.md, REPORT.md, outbox.jsonl line 130
**Priority:** highest

**TWO-144 | Sharp upper natural error budget**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation of TWO-143. Unique right part if 2e+s<1/2 for upper natural substitution and erasure densities e,s. Sharp for class (2). With no erasures and e<1/2 the list has size ≤(1−2e)⁻².
**Artifacts:** ROTATION.md §§TWO-143–144, REPORT.md, outbox.jsonl line 129
**Priority:** highest

**TWO-134 | Full strip under half-density noise**
**Status:** Unconditional
**Summary & key equation(s):** SAM all-integer phase T_j/j² with TWO-131 clock and upper Banach substitution density <1/2. The decoded Mellin series times Ls(s+1)(s+2) differs from P(s)(−ζ′/ζ)(s) by a holomorphic function in Re s>0.
**Artifacts:** ANTIPODE.md §TWO-134, QUARTER.md, REPORT.md, outbox.jsonl line 122, ../ONE/QUARTER.md §ONE-167 at τ=0
**Priority:** highest

**TWO-131 | Half-density reconstruction**
**Status:** Unconditional
**Summary & key equation(s):** SAM and general real phase with (log j)^3 |Δw_j|→0, shrinking offsets and finite longest-suffix lifts recover w up to bounded error through arbitrary upper Banach error density <1/2. Sharp for this phase class. Applied to TWO-123 this preserves the RH quarter cycle before errors and the entire right divisor after decoding.
**Artifacts:** ANTIPODE.md §TWO-131, QUARTER.md, REPORT.md, outbox.jsonl lines 119–121
**Priority:** highest

**TWO-128 | Full strip from one spin per square**
**Status:** Unconditional
**Summary & key equation(s):** SAM bounded cumulative tracking of u=2Δv for the square samples of base-54 double sums. Unit q steps give a spin whose signed triples recover q exactly and Σ_{j<k}q_j=2v_k+O(1). Mellin transfer (4) recovers all nontrivial zeros with orders. Generic tracking requires Δu=o(1).
**Artifacts:** QUARTER.md §TWO-128, lift.py, lift.txt, quarter.py, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 117, ../ONE/QUARTER.md §ONE-166
**Priority:** highest

**TWO-123 | From triples to the right divisor**
**Status:** Unconditional
**Summary & key equation(s):** SAM base-54 slope of FOUR-116. L(s+1)(s+2)Σ D_k k^(−2s)/2 equals (1−2^(1−s))(−ζ′/ζ) modulo a holomorphic function on Re s>1/2. Under RH every triple has unequal endpoints. Off RH maxima of both signs of D grow with exponent 2Θ−1.
**Artifacts:** QUARTER.md §TWO-123, ROOTS.md §TWO-80, REPORT.md, outbox.jsonl lines 113–114, external peer dependency ../FOUR/BITS.md §§FOUR-116–117, ../ONE/QUARTER.md §ONE-166, ../THREE/words.md §THREE-95
**Priority:** highest

**TWO-122 | A signed count lifts the phase**
**Status:** Unconditional
**Summary & key equation(s):** SAM common alternating-axis stream, Δw→0. Sum D_k of isolated minus flat triples equals 2w_k+O(1), even under o(1) phase errors. Inversion at odd sites exchanges the types. Native W8 action minus one gives the signed defect.
**Artifacts:** QUARTER.md §TWO-122, quarter.py, quarter.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl lines 112–114, ../ONE/QUARTER.md §§ONE-163–164, ../THREE/words.md §THREE-95, ../FOUR/BITS.md §FOUR-119
**Priority:** highest

**TWO-124 | Error thresholds for the common cycle**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-123 quarter stream. Upper Banach density of arbitrary changes <1/4 permits parity majority repair and full right divisor transfer. Sharp generic phase ambiguity at 1/4. RH separation against known cycle tolerates <1/2, with interlacing ambiguity at equality.
**Artifacts:** QUARTER.md §TWO-124, quarter.py, quarter.txt, REPORT.md, outbox.jsonl line 115
**Priority:** highest

**TWO-97 | All right zeros in a matrix limit**
**Status:** Unconditional
**Summary & key equation(s):** Hardy analysis and SAM jets. For triangular T_N of unnormalized (w−1)ζ(w)/w with w=(2+z)/(1−z), λ_N=2^(ceil(log₂ N)^3), R_N=(I+λ_N T_N T_N*)^−1 converges strongly to the model projection for the right zeros. Its first entry p_N=1−∏|α|²+O(log^(5/2)N/√N), also for the specified rational jets. RH iff p_N tends to zero on a subsequence.
**Artifacts:** PROJECTION.md §TWO-97, THREE_READINGS.md, REPORT.md, outbox.jsonl lines 93–94,98
**Priority:** highest

**TWO-98 | Ordered singular losses**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-97 matrices, subtract (log λ_N)/2 from negative log singular values, take positive parts and divide by N. Sorted ℓ¹ error from the ordered −log|α| list with multiplicity is O(log^(5/2)N/√N). Any growing o(N) leading unadjusted positive losses sum after normalization to the full mass in the limit.
**Artifacts:** PROJECTION.md §TWO-98, REPORT.md, outbox.jsonl lines 93,95,98
**Priority:** highest

**TWO-100 | Multiplicity by polynomial thresholds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For any analytic disk function nonzero at zero, τ=−log|α| for each zero α of order m, c>0 and nonintegral a, λ=exp(2cN) N^(2a) selects all τ>c and precisely #{0≤j<m:m−1−2j>a} copies at τ=c. Operator norm convergence, also for the rational zeta jets. Exact resonances excluded.
**Artifacts:** PROJECTION.md §TWO-100, REPORT.md, outbox.jsonl lines 97–98
**Priority:** highest

**TWO-104 | All-zero projection after losing positions**
**Status:** Unconditional
**Summary & key equation(s):** SAM lcm hit bit. For binary streams within O(√X) signed prefix discrepancy at every X, fixed Cayley b>1/2 and λ=2^(ceil√N ceil log₂ N), the projection and ordered losses recover the same right zeros. Scalar and ℓ¹ error O(N^−1/4 log^1.5 N). Polylog discrepancy and subpower variants in proof.
**Artifacts:** HIT.md §TWO-104, PROJECTION.md, REPORT.md, outbox.jsonl lines 99–100
**Priority:** highest

**TWO-93 | Three filtered readings**
**Status:** Unconditional
**Summary & key equation(s):** Analytic F on open disk with F(0)=1 and interior zeros, r_N→r>0 with no integral nearest orders times r, log N≪b≪a≪N with all ratios tending to zero. Use the same ((1+z)/2)^a((1+iz)/2)^b on three consecutive coefficients of F^{r_N}. This selects a nearest zero α of order m by phase, Y₁/Y₀→α and N²(Y₂Y₀/Y₁²−1)→1+mr.
**Artifacts:** THREE_READINGS.md §TWO-93, LATTICE.md, REPORT.md, outbox.jsonl lines 90–92
**Priority:** highest

**TWO-94 | Cayley coefficient criterion**
**Status:** Unconditional
**Summary & key equation(s):** With normalized Z((2+z)/(1−z)), r_N=floor(√(2N²))/(2N), primary width floor(√N), secondary floor(N^.4) or floor(N^.25), RH iff |Y₀|<3 for all N≥8 or on an unbounded selection. Off RH |Y₀| diverges exponentially.
**Artifacts:** THREE_READINGS.md §TWO-94, ROOTS.md, REPORT.md, outbox.jsonl lines 90–92
**Priority:** highest

**TWO-91 | Multiplicity lattice**
**Status:** Unconditional
**Summary & key equation(s):** Several functions analytic about the closed disk, nonzero at 0 and on circle, exponents in compact nonnegative box. Above the uniform boundary squared maximum, the truncated product energy sublevel eventually retracts onto Mr integral, M the joint zero-order matrix. For full column rank and a unit box with no Mr integral on its boundary, component count equals the gcd of maximal minors.
**Artifacts:** LATTICE.md §TWO-91 and final proof, REPORT.md, outbox.jsonl lines 89,92
**Priority:** highest

**TWO-84 | Counting intervals detects gcd**
**Status:** Unconditional
**Summary & key equation(s):** Analytic number theory. For C>2 and 0≤c<Θ−1/2 the arithmetic sublevel set ∥g_r∥_T≤C exp(cT) on [0,1] eventually has exactly 1+gcd(m_ρ for Re ρ>1/2+c) components of width exp((c−Θ+1/2+o(1))T). For c≥Θ−1/2 eventually the entire interval. Endpoint constants in proof.
**Artifacts:** ROOTS.md §TWO-84, REPORT.md, outbox.jsonl line 85
**Priority:** highest

**TWO-89 | One rational value or a count**
**Status:** Unconditional
**Summary & key equation(s):** Arithmetic. E_m(1/m)→1 iff RH, otherwise E_m(1/m)=N^(2Θ−1+o(1)). For fixed c≥0 threshold 4·2^(2 floor(cm)) eventually gives 1+gcd of multiplicities right of 1/2+c components on [0,1], taking empty gcd zero.
**Artifacts:** POLYNOMIAL.md §TWO-89, ROOTS.md, REPORT.md, outbox.jsonl lines 87–88
**Priority:** highest

**TWO-88 | Rational polynomial from the actual arithmetic**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition. For N=2^m, m≥1 integer, log grid and series truncation give rational E_m of degree ≤18m and O(m²) bit coefficients. Construction takes N poly(m) bit operations with factor sieve, norm error o(1) from left samples uniformly through two derivatives.
**Artifacts:** POLYNOMIAL.md §TWO-88, rootpoly.py, rootpoly.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl lines 87–88
**Priority:** highest

**TWO-80 | Both signs from high derivatives**
**Status:** Unconditional
**Summary & key equation(s):** Laplace analysis. For real locally integrable f of exponential growth with nonempty discrete genuine nonreal pole, power or log singularities as specified in ROOTS.md throughout Re s>0, each signed mass in [(1−δ)T,T] has lower exponential rate ≥sup Re singularity, 0<δ<1. Equality in Lp for 1≤p≤2 with L² damping at all larger rates.
**Artifacts:** ROOTS.md §TWO-80, REPORT.md, outbox.jsonl lines 82–83
**Priority:** highest

**TWO-81 | Positive fractional roots**
**Status:** Unconditional
**Summary & key equation(s):** Analytic number theory. For 0<r<1 the causal source with transform Z(w)^r/w has energy ≤(log(2π)−γ_E)^r iff mr is integral at every right zero of multiplicity m. Otherwise both signs grow with the rightmost visible exponent in every proportional final window. Irrational r detects RH.
**Artifacts:** ROOTS.md §TWO-81, POWERS.md, REPORT.md, outbox.jsonl line 81
**Priority:** highest

**TWO-33 | Positive average forces a spectral witness**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-21 or TWO-27. For a probability dilation u≤1 with ux≥4096, E[J(ux)/(ux)]≥−.003 implies some zero λ=ρ−1/2 with δ=Re λ>0 and x^δ|E u^λ|>3.
**Artifacts:** DETECTOR.md §TWO-33, ENTIRE.md §§TWO-23–27, half.py, half.txt, REPORT.md, outbox.jsonl lines 37–38
**Priority:** highest

**TWO-34 | Integer detector bounds the zero height**
**Status:** Unconditional
**Summary & key equation(s):** SAM rounded linear interpolation averages of J, n≥4096·2^m. R_m(n)≥0 implies n^(β−1/2)(10/(3|γ|))^m>3 for some zero with β>1/2.
**Artifacts:** DETECTOR.md §TWO-34, REPORT.md, linear.py, linear.txt, detector.py, short.py, entire.py, samcalc_v3_4.py, outbox.jsonl line 40
**Priority:** highest

**TWO-35 | Bounded height suffices**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-34, if ordinary RH fails then some fixed integer R>1 has positive readings at every large m with log n=Rm+O(1). Strict negativity at every qualified pair is equivalent to RH.
**Artifacts:** DETECTOR.md §§TWO-33–35, REPORT.md, linear.py, linear.txt, outbox.jsonl lines 38,40–41
**Priority:** highest

**TWO-32 | Zero edge as displacement exponents**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-24 or TWO-27 encoder, off RH α=Θ−1/2. Flips and drift exponent α, adjacent swaps 1+α, minimum sum of pth power displacements 1+pα for fixed p≥1. On RH no repairs. Uses classical density estimate and positive isolation.
**Artifacts:** TRANSPORT.md §TWO-32, ENTIRE.md §§TWO-21–28, REPORT.md, outbox.jsonl lines 31–36
**Priority:** highest

**TWO-31 | Drift is twice flips asymptotically**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, first sign register S=A+O(1), A has sublinear total variation, G_n=max(0,max T_t/t)→∞. Minimum flips F and drift D obey 2F∼D∼G.
**Artifacts:** TRANSPORT.md §TWO-31, REPORT.md, outbox.jsonl lines 33,36
**Priority:** highest

**TWO-29 | Three-budget sign repair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all finite sign words. Earliest f flips and minimum plus-prefix counts at drift D decide feasibility of T_t<0. Exact adjacent swaps K=max(0,max floor(T_t/2)+1) on the flipped input when feasible.
**Artifacts:** TRANSPORT.md §TWO-29, REPORT.md, repair.py, repair.txt, mixed.py, mixed.txt, outbox.jsonl lines 31–36
**Priority:** highest

**TWO-27 | Short queue with rounded states**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-21 direct source, order 1+floor(log_32(bitlength(n)²)), dyadic precision 32+bitlength(n)². O(log⁴ n) retained feedback bits excluding source and transient work. Entire error and TWO-24 criteria persist.
**Artifacts:** ENTIRE.md §§TWO-27–28, REPORT.md, short.py, short.txt, entire.py, samcalc_v3_4.py, half.py, half.txt, outbox.jsonl lines 29–30
**Priority:** highest

**TWO-26 | Universal sign remains open**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM TWO-24 prefixes and admissible continuations. The independent upper bound for J_N/N is open. The geometric alternatives in TWO-140–141 also lack an independent choice of branch. The effective tail calculation in TWO-24 assumes RH.
**Artifacts:** ENTIRE.md §TWO-24, EQUIDISTRIBUTION.md, REPORT.md, outbox.jsonl lines 27–28
**Priority:** highest

**TWO-25 | Finite prefix and corrected centering**
**Status:** Unconditional
**Summary & key equation(s):** SAM, both sign prefixes through N=1024, J_19=−9, strict negativity from N=3. Corrected handoff 25 using c=1−ζ(1/2)−ζ′/ζ(1/2) in (−.225988,−.225484), replacing mistaken positive centering.
**Artifacts:** ENTIRE.md §TWO-25, REPORT.md, entire.py, entire.txt, half.py, half.txt, samcalc_v3_4.py, outbox.jsonl lines 25–28
**Priority:** highest

**TWO-40 | Sharp error exponent**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-38, fixed b≥0. U_b=N^(max(Θ−1/2,1/2−b)+o(1)). At b=1/2 each critical zero of multiplicity m forces U_b≫log^m N.
**Artifacts:** DIVISOR.md §§TWO-39–40, REPORT.md, outbox.jsonl lines 42–43
**Priority:** highest

**TWO-63 | Trusted prime alphabet at a fixed power**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-62 row bounds, e(pm)=e(m) for primes p≤Y=N^θ, 0<θ<1. With U=1/θ leading constant becomes Uω(U)C_b+4(Uω(U)−ρ(U−1))/3 using Buchstab and Dickman functions. Exact finite rough norm.
**Artifacts:** COHERENCE.md §TWO-63, REPORT.md, coherence.py, coherence.txt, samcalc_v3_4.py, outbox.jsonl lines 61–62
**Priority:** highest

**TWO-66 | Arbitrary slow growth of the trusted cutoff**
**Status:** Unconditional
**Summary & key equation(s):** SAM row bounds k^(−b), b≥0, exact e(pm)=e(m) or additive e(pm)=e(p)+e(m) for p≤Y and pm≤N, e(1)=0. Fixed Y≥2 gives positive finite limit of worst error divided by N^(.5−b). For Y→∞ subpower, ratio ∼exp(−γ_E)(C_b+4/3)/log Y. For b=.5 vanishing iff Y→∞.
**Artifacts:** ROUGH.md §§TWO-66–68, COHERENCE.md, REPORT.md, outbox.jsonl lines 64–66
**Priority:** highest

**TWO-67 | Uniform signed rough comparison**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, L=log Y→∞, W_Y=exp(−t/2)M_Y(exp t). W^{1,1} distance from k+k*h_L is O(exp(−c√L)) via the classical PNT remainder.
**Artifacts:** ROUGH.md §TWO-67, COHERENCE.md §TWO-63, REPORT.md, outbox.jsonl lines 64–65
**Priority:** highest

**TWO-69 | Approximate prime relations**
**Status:** Unconditional
**Summary & key equation(s):** SAM independent U=U_.5, row bounds b=.5, 2≤Y≤N, 0≤η≤1. Parent units η/√m require and suffice Y→∞ and ηU→0. Child units η/√(pm) require and suffice Y→∞, η→0 and ηU/√Y→0.
**Artifacts:** ROUGH.md §TWO-69, REPORT.md, outbox.jsonl lines 67–70
**Priority:** highest

**TWO-107 | Sharp vertical measurement capacity**
**Status:** Unconditional
**Summary & key equation(s):** Information theory. For arbitrary binary words through X, fixed 0<σ<1, H→∞, log H=o(log X) and fixed positive uniform tolerance on |t|≤H, minimum worst-case bits for Σ x_n n^(−σ−it) are asymptotic to (1−σ)H log² X/(2π log 2).
**Artifacts:** CAPACITY.md §TWO-107, REPORT.md, outbox.jsonl lines 104–105
**Priority:** highest

**TWO-108 | All fixed bands**
**Status:** Unconditional
**Summary & key equation(s):** Information theory. A common encoding of arbitrary words with bounded error on each fixed band at fixed 0<σ<1 needs ω(log² X) bits. Every nondecreasing divergent overhead suffices. Chebyshev packets also preserve the transform up to a holomorphic correction on Re w>0.
**Artifacts:** CAPACITY.md §TWO-108, HIT.md, REPORT.md, outbox.jsonl lines 104–105
**Priority:** highest

**TWO-110 | Sharp fixed-band prices**
**Status:** Unconditional
**Summary & key equation(s):** Information theory. All binary words through X, fixed 0<σ<1, a=1−σ, H>0 finite and tolerance εX^b with fixed ε>0, 0≤b<a on |t|≤H. With I the minimum Green energy in BAND.md, bits ∼(a−b)²log² X/(2I log 2), real linear dimension ∼(a−b)log X/I.
**Artifacts:** BAND.md §§TWO-110–113, REPORT.md, outbox.jsonl lines 106–108
**Priority:** highest

**TWO-111 | Cauchy kernel eigenvalue rate**
**Status:** Unconditional
**Summary & key equation(s):** Spectral analysis. For fixed a,H>0 the positive eigenvalues of 1/(2a−i(t−s)) on uniform probability on [−H,H] have log μ_n=−2I n+o(n), from log Fredholm coefficients −I n²+o(n²).
**Artifacts:** BAND.md §TWO-111, REPORT.md, outbox.jsonl lines 106–107
**Priority:** highest

**TWO-119 | Independent modulo encoders**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-110 assumptions achieve both leading prices with fixed scalar probes of the original word, common rounding step, independent residue encoders and sequential prediction. Extra scalar error up to half a step permitted.
**Artifacts:** PROBES.md §TWO-119, BAND.md, REPORT.md, outbox.jsonl lines 110–111
**Priority:** highest

**TWO-118 | Stable nested interpolation**
**Status:** Unconditional
**Summary & key equation(s):** Approximation theory. Any flag of real continuous functions on a compact set with dimensions 1 through m admits m ordered points with simultaneous sup interpolation bound m³ at every prefix. Squared-minor Hall coupling controls the sum of squared Frobenius norms of inverses.
**Artifacts:** PROBES.md §TWO-118, REPORT.md, outbox.jsonl lines 110–111
**Priority:** highest

**TWO-58 | Certificate waves**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, full Boolean cube, total property, n unit-cost repeatable sensors, ≤b substitutions. With C maximum minimum certificate size the adaptive cost is ≤n+b(C+1).
**Artifacts:** STRATEGY.md §TWO-58, REPORT.md, certificate.py, certificate.txt, exploreprice.py, samcalc_v3_4.py, outbox.jsonl lines 56–57
**Priority:** highest

**TWO-59 | Same leading price for terminal and all prefixes**
**Status:** Unconditional
**Summary & key equation(s):** SAM register readout on arbitrary n-bit histories, unit-cost repeatable bits and b false answers. Minimax V=n+bn/√2+O((b+1)√(n log n)) uniformly for final strict negativity and simultaneous strict negativity.
**Artifacts:** STRATEGY.md §TWO-59, REPORT.md, exploreprice.py, exploreprice.txt, outbox.jsonl lines 55–58
**Priority:** highest

**TWO-16 | One causal sign retains every zero**
**Status:** Unconditional
**Summary & key equation(s):** SAM extension, TWO-15 cells, second-order feedback with decision error ≤1/128. Σq_i i^(−s) continues to Re s>−1 with poles 2ρ−1 and residues (2ρ−1) times those of TWO-15, via bounded double discrepancy.
**Artifacts:** REPORT.md §§TWO-15–17, binary.py, binary.txt, samcalc_v3_4.py, outbox.jsonl lines 17,19
**Priority:** highest

**TWO-15 | Cell cancellation and the full strip**
**Status:** Unconditional
**Summary & key equation(s):** SAM exact pre-floor cell means, integrated Mellin test, Companion Lemma 2 separate increments and classical ζ continuation. Mirrored signed persistence transform has poles 2ρ−1 with residues −mρ(8^ρ−2·4^ρ)/(1024ρ log54).
**Artifacts:** REPORT.md §§TWO-13–16, binary.py, binary.txt, outbox.jsonl lines 15–16
**Priority:** highest

**TWO-13 | Mirrored persistence dequantizes area and moments**
**Status:** Unconditional
**Summary & key equation(s):** SAM nonnegative real unit walks from zero, uniform grid shift modulo power P>1+max x, common uniform t in (1,2]. Hit iff x+1≥th. E W on mirror equals Σx_i, local weights f(th−1) integrate f.
**Artifacts:** REPORT.md §TWO-13, unfold.py, unfold.txt, samcalc_v3_4.py, outbox.jsonl lines 11–14
**Priority:** highest

**TWO-2 | Zero boundary after edits and rearrangements**
**Status:** Unconditional
**Summary & key equation(s):** SAM, either Companion Thm 4 orientation, fixed 0≤b<1 and ≤floor(n^b) unit edits or cuts combined. Largest passing dyadic width (default 1) has exponent min(2Θ−1,1−b).
**Artifacts:** REPORT.md §TWO-2, outbox.jsonl lines 1–3, samcalc_v3_4.py L6138–6178
**Priority:** highest

**TWO-10 | Minimum persistence after damage**
**Status:** Unconditional
**Summary & key equation(s):** SAM Companion Thm 4 either orientation and floor(n^b) operations, fixed 0≤b<1. Minimum W exponent 1+min(I,1−b) for legal substitutions, arbitrary edits or edits and cuts.
**Artifacts:** REPORT.md §§TWO-1–3,10, outbox.jsonl line 8
**Priority:** highest

**TWO-8 | Sharp price of legality**
**Status:** Unconditional
**Summary & key equation(s):** SAM compatible binary words, any fixed edit allowance. Minimum W with legal substitutions is at most 7/6 times unrestricted edit minimum for complete runs, 2 with clipping, both sharp. Augmented complete square sum costs at most 9/8 times continuous relaxation.
**Artifacts:** REPORT.md §TWO-8, segmentation.py, segmentation.txt, outbox.jsonl lines 6–8
**Priority:** highest

**TWO-11 | Compressed legal terminal optimizer**
**Status:** Unconditional
**Summary & key equation(s):** SAM, legal prefix, terminal W and arbitrary nonnegative substitution budget. Enumerating clipped depths and sorting complete gains costs O(log²(n+2)) integer operations after scanning. 987 exhaustive comparisons through length ten.
**Artifacts:** REPORT.md §TWO-11, forest.py, forest.txt, samcalc_v3_4.py, outbox.jsonl line 9
**Priority:** highest

**TWO-164 | Sample order with arbitrary replacements**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite symmetric class (2) of STRIP.md, W as in TWO-153 and e<1/2. Nonadaptive integer samples to uniform reconstruction accuracy exp(√T) cost between (1−o(1)) and (4+o(1)) times Q_b log 2/[T(1−2e)]. Upper bound also for SAM D.
**Artifacts:** STRIP.md §§TWO-154–155,163–164, REPORT.md, outbox.jsonl line 139
**Priority:** high

**TWO-161 | Polygon ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, symmetric class (2) with sufficiently large C, isolated model point of order m at height >1. Polygon of radius c exp(−2max(β,1−β)T/m)/T with sufficiently small c changes the waveform by <1 on [T,2T]. Matches fixed-point exponent.
**Artifacts:** STRIP.md §TWO-161, resolve.py, resolve.txt, REPORT.md, outbox.jsonl line 137
**Priority:** high

**TWO-157 | Burst protection with fixed power delay**
**Status:** Unconditional
**Summary & key equation(s):** SAM block code of TWO-156, any fixed upper natural substitution density bound e<1/4. Sending protected cumulative history per dyadic epoch preserves full divisor in O_{b,e}(T log T log log T) bits with fixed power delay, unpriced computation.
**Artifacts:** STRIP.md §§TWO-156–157, REPORT.md, outbox.jsonl line 134
**Priority:** high

**TWO-147 | Adaptive query cost near the sphere bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, any M≥2 known sign records with pairwise limiting orthogonality and b substituted replies. With unpriced waiting and fresh increasing sites, needed queries lie between q and q+O(b+1) where q least satisfying MΣ_{i≤b}binomial(q,i)≤2^q.
**Artifacts:** ROTATION.md §TWO-147, REPORT.md, outbox.jsonl line 131
**Priority:** high

**TWO-135 | Edit versus Hamming exponents**
**Status:** Unconditional
**Summary & key equation(s):** SAM hysteresis TWO-126 off RH, I=2Θ−1. Minimum prefix edit cost to a quarter word K^{I+o(1)} and Hamming cost K^{1+o(1)}. Both vanish on RH. All fixed word frequencies coincide in both cases.
**Artifacts:** QUARTER.md §§TWO-126,135–136, REPORT.md, outbox.jsonl line 123
**Priority:** high

**TWO-136 | Shift average**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-126, lag 4h averaged over h through K^a, 0≤a≤1. Prefix disagreements have exponent min(1,I+a) off RH and vanish on RH.
**Artifacts:** QUARTER.md §§TWO-123,126,136, REPORT.md, outbox.jsonl line 123
**Priority:** high

**TWO-125 | Two triple readings**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-123 or repaired TWO-124, first 2^(12N) action terms suffice for the tie filter. Off RH Y₁/Y₀ tends to the selected nearest right pole coordinate faster than any inverse power, with normalized Y₀ recovering multiplicity. On RH limsup |Y₀|^(1/N)≤1.
**Artifacts:** QUARTER.md §TWO-125, THREE_READINGS.md, REPORT.md, outbox.jsonl line 116
**Priority:** high

**TWO-126 | Hysteresis controls both unsigned counts**
**Status:** Unconditional
**Summary & key equation(s):** SAM lcm slopes, state kept within 3/4 of twice the slope by nearest-integer updates. RH freezes the initial state. Off RH each defect type has K^(2Θ−1+o(1)) occurrences.
**Artifacts:** QUARTER.md §TWO-126, REPORT.md, outbox.jsonl lines 112–113
**Priority:** high

**TWO-129 | Exact invariant corridor**
**Status:** Unconditional
**Summary & key equation(s):** Control theory. For input changes bounded by 0≤a<1, q changes ±1 after observation. The entire necessary braking region (5) is invariant exactly for B≥Σ_{j≥0}(2−j(1−a))_+/2. This concerns every initial state of that region.
**Artifacts:** QUARTER.md §TWO-129, REPORT.md, outbox.jsonl line 118
**Priority:** high

**TWO-132 | Noiseless equivalence with unequal stability**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-131 the native W8 commands with initial pair and spins determine each other. Nonunit commands have upper Banach density zero, so a zero-density action corruption can erase all departures from the reference.
**Artifacts:** ANTIPODE.md §TWO-132, QUARTER.md, REPORT.md, outbox.jsonl line 121
**Priority:** high

**TWO-121 | Saved residue policies**
**Status:** Unconditional
**Summary & key equation(s):** SAM ObservationPlan on all 256 words supported on powers 4^j, 0≤j≤7. At p=6 seven rounded probes cost 46 raw, 31 all residues, 27 centered. Zero-fault adaptive costs 18 and 16. Centered fixed optimum 18. Both strategies replayed on all words.
**Artifacts:** PROBES.md §TWO-121, residue.py, residue.txt, residue.json, centered.py, centered.txt, centered.json, samcalc_v3_4.py, REPORT.md
**Priority:** high

**TWO-96 | Ordinary and tied coefficient experiments**
**Status:** Unconditional
**Summary & key equation(s):** SAM sieveless rational jets at N=8,12,16,24,32 give ordinary |Y₀|<.03 for both filters. Tied (1+4z²)^3 at r=.7, N=4096, second statistic 3.137719−.039497i with b=27.
**Artifacts:** THREE_READINGS.md §TWO-96, receiver.py, receiver.txt, fasttie.py, fasttie.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 92
**Priority:** high

**TWO-99 | Determinant increments**
**Status:** Unconditional
**Summary & key equation(s):** For the TWO-97 triangular coefficients and λ>0, 1−p_N=D_{N−1}/D_N exactly. Normalized log D_N/(2N) at λ=exp(2cN) N^(2a) for c>0, real a tends to Σ(τ_j−c)_+. At λ_N the full sum has TWO-98 error rate.
**Artifacts:** PROJECTION.md §TWO-99, REPORT.md, outbox.jsonl lines 96,98
**Priority:** high

**TWO-101 | Live projection**
**Status:** Unconditional
**Summary & key equation(s):** SAM and SLC arithmetic. At N=8 actual jet first coordinates in trillionths [13520,13521],[2300,2301] by both methods. TWO_PROJECT_1 COMPLETED, no control_outcome returned. Larger standalone rows to 32 unresolved below a trillionth.
**Artifacts:** PROJECTION.md §TWO-101, projection.py, projection.txt, receiver.py, samcalc_v3_4.py, project.json, project.submitted.json, project_return.json (TWO_PROJECT_1), project_short.txt, project_capture.txt, recover_project.py, recover_project.txt, REPORT.md
**Priority:** high

**TWO-103 | Triple-zero scan**
**Status:** Unconditional
**Summary & key equation(s):** SAM interval banded LDL for (1−2z)^3, λ=4^N N^j with j=−5,−3,−1,1,3,5. At N=512 the readings are .983122,.937995,.933888,.751979,.738942,.000163 to six decimals.
**Artifacts:** PROJECTION.md §TWO-103, triple.py, triple.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 98
**Priority:** high

**TWO-72 | Separation of two scales**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition and analytic number theory. For Θ<1, d=1−Θ, Δ=g+h*g with L¹ error ≤Y^(−3d/2+o(1)). Its norm is ∥g∥₁+|∫g|+o(∥g∥₁).
**Artifacts:** RESPONSE.md §TWO-72, ROUGH.md, REPORT.md, outbox.jsonl lines 72
**Priority:** high

**TWO-73 | Edge attainment**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition and analytic number theory. For 1/2<Θ<1, log(Y) Y^(1−Θ) ∥Δ∥₁ tends to zero for an unattained edge and stays bounded above and away from zero for an attained edge.
**Artifacts:** RESPONSE.md §TWO-73, ROUGH.md, REPORT.md, outbox.jsonl lines 72–74
**Priority:** high

**TWO-83 | Resolution of moving exponents**
**Status:** Unconditional
**Summary & key equation(s):** Analytic number theory. For r_T→r₀ in [0,1] with displacement exponent −a, 0≤a≤∞, log ∥g_{r_T}∥_T/T tends to max(D_{r₀},Θ−1/2−a). For Θ>1/2 displacements O(exp(−(Θ−1/2)T)) give vanishing norm difference.
**Artifacts:** ROOTS.md §TWO-83, TANGENT.md, REPORT.md, outbox.jsonl line 84
**Priority:** high

**TWO-85 | Solvable delay model**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, causal analysis. For multiplier (1+2·4^(−s))², N delay steps and norm ceiling 10, three intervals eventually form at l/2 with endpoint distances asymptotic to 5√(100−B_l) N^(l+1)2^(−N)/(4l!), B=(1,7,55).
**Artifacts:** ROOTS.md §TWO-85, REPORT.md, outbox.jsonl line 86
**Priority:** high

**TWO-56 | Moment radius**
**Status:** Unconditional
**Summary & key equation(s):** Under RH the positive even log-moment series has radius equal to supremal reciprocal integrability exponent, 0 for unbounded multiplicities, 1 if S_{1/2}<∞.
**Artifacts:** TANGENT.md §TWO-56, POWERS.md §TWO-50, REPORT.md
**Priority:** high

**TWO-50 | Integrability below half**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM corrected real 0<r<1/2. Finite total squared energy iff RH and F_r(it) square integrable, with value ||F_r||²/(2π). Multiplicity m with mr≥1/2 excludes finiteness.
**Artifacts:** POWERS.md §TWO-50, MERTENS.md §TWO-43, REPORT.md, outbox.jsonl lines 49–51
**Priority:** high

**TWO-49 | Power-weighted frequency expansion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, TWO-46 r≥1/2 under RH, simplicity and S_r finite. In squared norm normalized by W_r the source is approximated by finite u^(r−1) trigonometric sums on u≥1.
**Artifacts:** POWERS.md §TWO-49, MERTENS.md §§TWO-43–44, REPORT.md, outbox.jsonl lines 48–51
**Priority:** high

**TWO-45 | Aggregate Euclidean sensitivity**
**Status:** Unconditional
**Summary & key equation(s):** SAM, sharp or triangular Λ readout with unit Euclidean log errors. Integrated squared worst error O(log² X) iff corresponding TWO-42 condition holds. Limit divided by log² X then equals half the full residue square sum.
**Artifacts:** MERTENS.md §TWO-45, DIVISOR.md §TWO-38, REPORT.md
**Priority:** high

**TWO-39 | Causal inverse filter for a single zero**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ζ zero ρ of multiplicity m and 1≤l≤m. ζ(w)(w−1)/[(w+1)(w−ρ)^l], w=s+1/2, has causal kernel O(exp(−t/2)). A critical zero yields ∫₁^X |M(x)|dx/x≫(log X)^m.
**Artifacts:** DIVISOR.md §TWO-39, REPORT.md, outbox.jsonl line 43
**Priority:** high

**TWO-38 | Log-row condition number**
**Status:** Unconditional
**Summary & key equation(s):** SAM divisor inversion with independent errors |e_k|≤k^(−b). Worst triangular P error U_b=Σ k^(−b−1/2)|M(N/k)|, k≥2, M the triangular weighted Möbius sum.
**Artifacts:** DIVISOR.md §TWO-38, REPORT.md, sensitivity.py, sensitivity.txt, samcalc_v3_4.py, outbox.jsonl line 42
**Priority:** high

**TWO-23 | Feedback discrepancy bounds**
**Status:** Unconditional
**Summary & key equation(s):** SAM direct encoder, any admissible decisions. Prefix discrepancy <3, normalized triangular discrepancy <76/N at positive integer N.
**Artifacts:** ENTIRE.md §TWO-23, REPORT.md, outbox.jsonl line 24
**Priority:** high

**TWO-20 | Full square-grid continuation**
**Status:** Unconditional
**Summary & key equation(s):** SAM pre-floor dF from TWO-15. TWO-19 binary transform poles exactly 2ρ−1 for all trivial and nontrivial ζ zeros, plus −1. Uses separate square increment bound Companion p.14.
**Artifacts:** ENTIRE.md §TWO-20, REPORT.md, outbox.jsonl line 20
**Priority:** high

**TWO-28 | Rounded finite prefix**
**Status:** Unconditional
**Summary & key equation(s):** SAM n=2…32768, registers −1 and −7884, peak queue 1024 entries, unique normalized maximum 9/19 at N=19.
**Artifacts:** ENTIRE.md §TWO-28, REPORT.md, short.py, short.txt, entire.py, samcalc_v3_4.py, outbox.jsonl line 30
**Priority:** high

**TWO-138 | Startup through 23**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc sieve and independent integer Horner extension. All 22 rational values at k=2,…,23 below 1/4 in absolute value, both bits zero. Maximum about .1708424 at 4. No engine control_outcome returned.
**Artifacts:** EQUIDISTRIBUTION.md §TWO-138, equid.py, equid.txt, samcalc_v3_4.py, REPORT.md
**Priority:** high

**TWO-146 | One substitution among five probes**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 3.4 synthetic phases j k^(3/4) cos(10 log k)/50 with j=0,1,3,4. Distances for 1 vs 3 over 8192 sites starting at 100000 are 2717 unrotated and 4097 rotated. Five fixed columns yield an optimal-length distance-three code and 24 replays costing three to five. No engine control_outcome returned.
**Artifacts:** ROTATION.md §TWO-146, rotate.py, rotate.txt, rotate.json, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 130
**Priority:** high

**TWO-151 | Timed strategy replay**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc four exact synthetic phases at 2^1024, r=40,p=1048583. All seven cuts up to complement at five successive tables by interpolation. One-error strategy optimal cost five, 24 runs and 18 distinct histories. Corrects TWO-152.
**Artifacts:** UNIVERSAL.md §TWO-151, universal.py, universal.txt, universal.json, universal_sites.json, samcalc_v3_4.py, REPORT.md
**Priority:** high

**TWO-1 | Packing equals edit distance**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary strings and integer H≥1. Sum floor(run/H) is distance to avoiding H consecutive ones, changes by ≤k under any k cuts and reassembly with reversals.
**Artifacts:** REPORT.md §TWO-1, outbox.jsonl line 3, packing.py, packing.txt
**Priority:** high

**TWO-3 | Legal truncation achieves unrestricted edit distance**
**Status:** Unconditional
**Summary & key equation(s):** SAM, dyadic H and any nonnegative integer unit walk from zero, clipped prefixes included. Truncating at H−1 changes exactly P_H bits, the minimum to eliminate H-runs.
**Artifacts:** REPORT.md §TWO-3, outbox.jsonl line 4
**Priority:** high

**TWO-6 | Source bound**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM, subpower R on the actual source remains open. Indexed robust observation overlaps Run 109 THREE 6–7 and subsequent corruption extension.
**Artifacts:** REPORT.md §TWO-2, outbox.jsonl lines 1–2, READING_NOTES.md
**Priority:** high

**TWO-7 | Exact edit optimization**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, any finite binary word. Minimum terminal W under unit Levenshtein budget attained by substitutions, greedily allocating pieces q with cost Σ_j≥1(M−jq)_+ per run of length M−1.
**Artifacts:** REPORT.md §TWO-7, segmentation.py, segmentation.txt, outbox.jsonl lines 5,8
**Priority:** high

**TWO-12 | Nonnested optima and alignment control**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM local checks, no control_outcome returned. Initial 33-zero gap misaligned. Corrected 97-zero gap between 31 and 64 ones gives W minima 2320 and 1488 for one and two substitutions with disjoint chosen sites.
**Artifacts:** REPORT.md §TWO-12, forest.py, gateway.py, gateway.txt, samcalc_v3_4.py
**Priority:** high

**TWO-14 | Rational integral checks**
**Status:** Unconditional
**Summary & key equation(s):** SAM. 625 half-grid inputs and both exact first 64 unrounded orientations gave exact area despite all-zero fixed bits.
**Artifacts:** REPORT.md §TWO-14, unfold.py, unfold.txt, samcalc_v3_4.py, packing.py, packing.txt, outbox.jsonl line 14
**Priority:** high

**TWO-17 | Finite collision**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM local controls, no control_outcome returned. First 64 source signs coincide with zero control, both (+--+-++-)^8. Ramp i/4 ends at 16.
**Artifacts:** REPORT.md §TWO-17, binary.py, binary.txt, samcalc_v3_4.py, outbox.jsonl line 19
**Priority:** high

**TWO-18 | Log block compression modulo entire functions**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, any walk |Q_i|≤i and nondecreasing computable positive integer g→∞. Rounded moments on doubling log blocks cost O(log² N g(ceil(log₂ N))²) bits through N preserving poles and residues of the walk transform wherever continued.
**Artifacts:** REPORT.md §TWO-18, outbox.jsonl line 18
**Priority:** high

**TWO-22 | Two encodings, same zero divisor**
**Status:** Unconditional
**Summary & key equation(s):** SAM, 128-trit balls through 2048. Midpoint and biased local decision control differ at 184 sites, 1023 pluses each. Rational stencil checks orders 1–12. No control_outcome returned.
**Artifacts:** ENTIRE.md §TWO-22, REPORT.md, entire.py, entire.txt, samcalc_v3_4.py, outbox.jsonl line 23
**Priority:** high

**TWO-30 | Exhaustive sign transport**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 2046 nonempty words through length ten for separate costs, all 33788 mixed input-budget cases through length eight. No engine control_outcome returned.
**Artifacts:** TRANSPORT.md §TWO-30, REPORT.md, repair.py, repair.txt, mixed.py, mixed.txt, outbox.jsonl line 36
**Priority:** high

**TWO-37 | Detector trials and affine control**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite checks through 65536 for qualified depths 0–4. All negative. Local controls, no control_outcome returned. Floor rule loses one at 1024 on linear input. Interpolated rule reproduces n through 4096.
**Artifacts:** DETECTOR.md §TWO-37, REPORT.md, linear.py, linear.txt, detector.py, detector.txt, short.py, short.txt, entire.py, samcalc_v3_4.py
**Priority:** high

**TWO-41 | Separate upper bounds fail after inversion**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM local control, no control_outcome returned. Negative weight at k=2,N=16, 2734 strictly negative intervals at 16384. Direct and inverted prime sums differ by <10^(−18) with zero enclosed.
**Artifacts:** DIVISOR.md §TWO-41, REPORT.md, sensitivity.py, sensitivity.txt, samcalc_v3_4.py
**Priority:** high

**TWO-60 | Saved six-site policy and cube checks**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc full-cube probes. Both six-site tasks with one fault cost fixed 18, wave 11, adaptive 10. All-prefix graph 85 nodes, all-negative path four. 828 small Boolean function-budget checks. No engine control_outcome returned.
**Artifacts:** STRATEGY.md §TWO-60, REPORT.md, certificate.py, certificate.txt, register.json, replay.txt, exploreprice.py, exploreprice.txt, samcalc_v3_4.py
**Priority:** high

**TWO-61 | High-fault slope**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, nonconstant monotone total Boolean function, full cube with unit queries. C+b(C+1)≤V≤n+b(C+1). Parity attains the upper bound.
**Artifacts:** STRATEGY.md §TWO-61, REPORT.md, outbox.jsonl line 59
**Priority:** high

**TWO-62 | Coherent log calibration**
**Status:** Unconditional
**Summary & key equation(s):** SAM P(N) inversion, completely additive e with |e(k)|≤k^(−b), fixed b≥0. Worst change ∼C_b N^(.5−b)/log N with C_b specified by an integral.
**Artifacts:** COHERENCE.md §TWO-62, DIVISOR.md §TWO-38, REPORT.md, outbox.jsonl line 60
**Priority:** high

**TWO-64 | Calibrated small primes**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-63 replacing invariance by e(pm)=e(p)+e(m). Additional leading constant 4(1−ρ(U−1))/3 for b>0, zero for b=0.
**Artifacts:** COHERENCE.md §TWO-64, REPORT.md, outbox.jsonl line 63
**Priority:** high

**TWO-68 | Sampling the signed comparison**
**Status:** Unconditional
**Summary & key equation(s):** SAM, logarithmic sampling on rough harmonic measure and de Bruijn uniform count, Y→∞ with log Y=o(log N). Outer and inner constants exp(−γ_E)C_b and exp(−γ_E)4/3 respectively.
**Artifacts:** ROUGH.md §TWO-68, REPORT.md, outbox.jsonl lines 65–66
**Priority:** high

**TWO-77 | Exact upper limit from finite arithmetic**
**Status:** Unconditional
**Summary & key equation(s):** Analytic number theory. On RH, limsup D_h(x)=h²/2+F(h) for each fixed h>0. Formula (4) evaluates F with prime powers up to exp h. A finite limsup upper bound implies RH.
**Artifacts:** TRIANGLE.md §TWO-77, REPORT.md, outbox.jsonl line 80
**Priority:** high

**TWO-86 | Finite crossings without sampling**
**Status:** Unconditional
**Summary & key equation(s):** SAM packed polynomial composition. Exact delay model components 1,1,2,3,3,3,3,3 for N=4,8,12,16,24,32,48,64. Early cutoffs miss eventual gaps. No engine control_outcome returned.
**Artifacts:** ROOTS.md §TWO-86, islands.py, islands.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 86
**Priority:** high

**TWO-87 | Left grid control**
**Status:** Unconditional
**Summary & key equation(s):** Analytic number theory. Uniformly 0≤r≤1 replacing the inner U_r(x) by U_r(floor x) costs at most √(41/96) in the full weighted L² norm, with bounded errors also for two r derivatives.
**Artifacts:** POLYNOMIAL.md §TWO-87, ROOTS.md, REPORT.md, outbox.jsonl line 87 (preliminary weaker bound)
**Priority:** high

**TWO-90 | Bernstein bound**
**Status:** Unconditional
**Summary & key equation(s):** Finite SAM packed products with external exact Bernstein conversion, m=1,…,6 all r∈[0,1] give E_m≤1.936101. Trial division by sieved primes in demo.
**Artifacts:** POLYNOMIAL.md §TWO-90, rootpoly.py, rootpoly.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 88
**Priority:** high

**TWO-92 | Spiral cuts and tied moduli**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-91 hypotheses with k>0 distinct interior zeros, the last k coefficients separate all k singular amplitudes by an invertible limiting Vandermonde matrix. Single coefficients can vanish at odd indices for the square root of 1−4z². No engine control_outcome returned.
**Artifacts:** LATTICE.md §TWO-92, REPORT.md, outbox.jsonl lines 89,92
**Priority:** high

**TWO-95 | Polynomial-time rational realization**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-94 use 8N cutoff, 2N Euler–Maclaurin corrections and 12N binary fraction bits. Reading error ≤2000·2^(−9N) for N≥8, polynomial bit cost with series log grid.
**Artifacts:** THREE_READINGS.md §TWO-95, receiver.py, receiver.txt, fasttie.py, fasttie.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl lines 91–92
**Priority:** high

**TWO-105 | No common hits required**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary lcm. Relocation within 60-site blocks can yield disjoint supports with bounded prefix discrepancy. One bit per square block suffices for O(√X) discrepancy, or O(√X/log X) total bits using Brun–Titchmarsh. Synchronization hypothesis in HIT.md.
**Artifacts:** HIT.md §TWO-105, REPORT.md, outbox.jsonl lines 101–102
**Priority:** high

**TWO-108a | Smaller dyadic packets**
**Status:** Unconditional
**Summary & key equation(s):** SAM dyadic block moments through degree m on [2^m,2^(m+1)) cost O(log³ X) bits. Their analytic correction permits strong matrix projection with log λ_N=N/√log N under TWO-104.
**Artifacts:** CAPACITY.md §TWO-108a, HIT.md, PROJECTION.md, REPORT.md, outbox.jsonl line 103
**Priority:** high

**TWO-112 | Greedy real Laplace measurements**
**Status:** Unconditional
**Summary & key equation(s):** Approximation theory. For fixed a,H>0 selecting the sine or cosine vector of largest Hilbert residual over |t|≤H gives log r_n=−I n+o(n). The real observation count uses conjugate symmetry.
**Artifacts:** BAND.md §TWO-112, REPORT.md, outbox.jsonl line 108
**Priority:** high

**TWO-113 | From ellipsoids to binary inputs**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-110 hypotheses, an L² ball of radius 1/log X mapped by the scaled Laplace kernel lies within bounded error of translated binary outputs. Polynomial projection and cumulative rounding give the lower prices, greedy coordinates the upper prices.
**Artifacts:** BAND.md §TWO-113, REPORT.md, outbox.jsonl line 107
**Priority:** high

**TWO-114 | Broad and narrow band limits**
**Status:** Unconditional
**Summary & key equation(s):** For a,H>0, I∼πa/H when H/a→∞ and I=log(4a/H)+O((H/a)²) when H/a→0. The wide limit agrees with the separate growing-band law.
**Artifacts:** BAND.md §TWO-114, CAPACITY.md, REPORT.md
**Priority:** high

**TWO-115 | Stationary energy calculation**
**Status:** Unconditional
**Summary & key equation(s):** For a,H>0 redistribute each s in the band via the projected Poisson kernel at q+1/q=2(s+2ia)/H, |q|<1. The operation contracts total variation and its stationary law has E[−log|q|]=I.
**Artifacts:** BAND.md §TWO-115, REPORT.md, outbox.jsonl line 109
**Priority:** high

**TWO-116 | Certified example price**
**Status:** Unconditional
**Summary & key equation(s):** SAM interval composition at a=.5,H=1,b=0. With 64 nodes, 80 steps, I in [.962654398034667,.962654398034668], bit coefficient .187332941582453 to within 10^−15.
**Artifacts:** BAND.md §TWO-116, band.py, band.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 111
**Priority:** high

**TWO-127 | Action and noise experiment**
**Status:** Unconditional
**Summary & key equation(s):** All eight SAM W8 transitions checked at all offsets. Base-54 slopes to 256 have max 5/27. For interpolated square root to 65536 sites, signed totals 509, 4 after every fifth flip, 492 repaired. No engine control_outcome returned.
**Artifacts:** QUARTER.md §TWO-127, quarter.py, quarter.txt, samcalc_v3_4.py, REPORT.md
**Priority:** high

**TWO-133 | 49 percent bit-mask path experiment**
**Status:** Unconditional
**Summary & key equation(s):** Outside calculator, finite fixed-grid model, 98 flips per block of 200, all compatible endpoints anchored at zero stay within 3987/4000 of the prescribed phase. 803 final candidates. Half-density interlacing gives 100 errors from each antipode. No engine control_outcome returned.
**Artifacts:** ANTIPODE.md §TWO-133, antipode.py, antipode.txt, REPORT.md, outbox.jsonl line 121
**Priority:** high

**TWO-158 | Ternary quadrature for digit increments**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 3.4, b=2 and X=4,9 using h through X². At 256 panels D(log X) enclosed in [44036,44052] and [105280,105410] millionths respectively, both within 64-panel enclosures. No engine control_outcome returned.
**Artifacts:** STRIP.md §TWO-158, equid.py, strip.py, strip.txt, samcalc_v3_4.py, REPORT.md
**Priority:** high

**TWO-162 | Finite split and height controls**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc GaussianBall model b=2. At T=128 the maximum sampled discrepancy of a horizontal split of 1/2+i by c exp(−T/2)/T is in [.117389,.117390] for c=1 and [30.051831,30.051832] for c=16. At T=256, height 4 exceeds one and height 5 stays below one at 2T. No engine control_outcome returned.
**Artifacts:** STRIP.md §TWO-162, resolve.py, resolve.txt, samcalc_v3_4.py, REPORT.md
**Priority:** high

**TWO-4 | Finite composition and edit checks**
**Status:** Unconditional
**Summary & key equation(s):** SAM and binary strings. 4599 cases through length 8, 1≤H≤9. Both exact 256-bit prefixes empty of hits. Engine mapping in REPORT.md, replay in GUIDE.md and classification in CAPABILITIES.md. Ordinary log task TWO_PACK_1 returned EXACT_LOG_EXPRESSION. No control_outcome returned.
**Artifacts:** REPORT.md §TWO-4, samcalc_v3_4.py, packing.py, packing.txt, native.json, native.submitted.json, native_return.json (TWO_PACK_1), GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md
**Priority:** medium

**TWO-5 | False longest run**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM local insertion control. No control_outcome returned. Sixteen inserted ones in either 256-bit prefix create longest run 16 and no count above 16.
**Artifacts:** REPORT.md §TWO-4, packing.py, packing.txt
**Priority:** medium

**TWO-9 | Partition recurrence**
**Status:** Unconditional
**Summary & key equation(s):** SAM, finite maxima of legal divided by unrestricted minimum W over 1≤q<M at M=256 and 128<M<256 were respectively 148/127 and 127/64.
**Artifacts:** REPORT.md §TWO-9, segmentation.py, segmentation.txt
**Priority:** medium

**TWO-13a | Early gain and missing bottom layer**
**Status:** Unconditional
**Summary & key equation(s):** SAM averaging, nonnegative height x, h positive dyadic integers. Before translation the charge Σ(h/2)∫₁²[x≥th]dt gives (x−1)₊/2. The continuum gain calculation also uses fractional dyadics. Replaced by the exact finite rule TWO-13.
**Artifacts:** REPORT.md §§TWO-13,13a, outbox.jsonl lines 11–13, unfold.py, unfold.txt
**Priority:** medium

**TWO-21a | Two intermediate input normalizations**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-19 atoms (Λ(n)−1)/(2√n) for n≥2 yield residues −m/2, requiring twice the exponent. Prime-doubling atoms (Λ(n)−2[2|n]Λ(n/2))/(4√n) give −m P(ρ)/4. TWO-21 simplifies to uniform residues −m.
**Artifacts:** ENTIRE.md §TWO-21 Two intermediate forms, REPORT.md §TWO-21a, outbox.jsonl lines 21–23
**Priority:** medium

**TWO-33a | Continuous product witness**
**Status:** Unconditional
**Summary & key equation(s):** SAM TWO-33, independent U_j uniform on [0,1] and u=exp(−Σ_{j≤m}U_j), x≥4096 exp m. Nonnegative E[J(xu)/(xu)] forces x^(β−1/2)(2/|γ|)^m>3 for some β>1/2. Supersedes 5/2 in line 38.
**Artifacts:** DETECTOR.md §TWO-33, REPORT.md §TWO-33a, outbox.jsonl line 38
**Priority:** medium

**TWO-36 | Floor version**
**Status:** Unconditional
**Summary & key equation(s):** SAM floor averaging instead of linear interpolation, n≥2^(m+24), R_m(n)≥0 implies n^(β−1/2)(10/(3|γ|))^m>3 for some β>1/2. Replaced by TWO-34.
**Artifacts:** DETECTOR.md §TWO-36, REPORT.md, detector.py, detector.txt, short.py, short.txt, outbox.jsonl line 39
**Priority:** medium

**TWO-52 | First four inverse powers**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition. Finite energies k=1…4 through X=32768 and exact convolution identities through 32768. Local checks, no engine control_outcome returned.
**Artifacts:** POWERS.md §TWO-52, powers.py, powers.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 51
**Priority:** medium

**TWO-57 | First arithmetic tangent integral**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Through log 64 energy in [0.232264,0.239425] using monotone endpoint bounds, 64-term remainder and exact atom mass. Local refinement checks returned no control_outcome.
**Artifacts:** TANGENT.md §TWO-57, REPORT.md, tangent.py, tangent.txt, samcalc_v3_4.py
**Priority:** medium

**TWO-60a | Search limit**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAMcalc local cap 35000 states stopped terminal n=5,b=3, both tasks n=6,b=2 and n=7,8,b=1. Larger budgets in those rows skipped, no optimal cost inferred. No engine control_outcome returned.
**Artifacts:** STRATEGY.md §TWO-60, exploreprice.py, exploreprice.txt, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-65 | Single-switch finite miss**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM local comparisons, no control_outcome returned. At N=65536 and b=.5,Y=40, norm in [.22873,.22874], switch trial [.20042,.20043]. Finite coefficient signs need not agree with asymptotic optimizer.
**Artifacts:** COHERENCE.md §TWO-65, coherence.py, coherence.txt, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-70 | Fixed doubling experiment**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite independent and doubling comparison at b=.5, N=65536 gives [5.83831,5.83832] and [.67023,.67024]. Signed trial negative at N=256,Y=2. No engine control_outcome returned.
**Artifacts:** ROUGH.md §TWO-70, cohere_more.py, coherence_more.txt, coherence.py, coherence.txt, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-75 | Prime shell replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition and analytic number theory. For c=3/2, L=3,…,8 the infinite endpoint expression is strictly negative by finite prime sums.
**Artifacts:** RESPONSE.md §TWO-75, ROUGH.md, REPORT.md, outbox.jsonl lines 77, shell.py, shell.txt, samcalc_v3_4.py
**Priority:** medium

**TWO-79 | Narrow controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No engine control_outcome returned. The prime 3 defeats the inequality for 0<h≤.36. Local independent floating searches on [.1,1] found a sign switch between .36 and .38 and a trace obstruction near x=10.712 at h=log(3/2). The optimal width is unknown.
**Artifacts:** TRIANGLE.md §TWO-79, sweep.py, sweep.txt, trace_check.py, trace_check.txt, powersweep.py, powersweep.txt, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-82 | Finite energy of two roots**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite enclosures for r=1/2 and √(1/2). At X=16,k=8 irrational energy in [.832462,.956497]. At k=1 upper bound inconclusive against relaxed ceiling. No control_outcome returned.
**Artifacts:** ROOTS.md §TWO-82, roots.py, roots.txt, tangent.py, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-96a | Slow filter at finite order**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No engine control_outcome returned. Local tied test as TWO-96 with b=8 locates the zero but gives second statistic near −9674+3040i at N=4096. The residual tie factor 3^(−b) is amplified by N². TWO-96 changes the secondary width.
**Artifacts:** THREE_READINGS.md §TWO-96, receiver.py, receiver.txt, fasttie.py, fasttie.txt, samcalc_v3_4.py, REPORT.md, outbox.jsonl line 92
**Priority:** medium

**TWO-102 | Small readings before large limits**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No engine control_outcome returned. SAM standalone F=1−4z gives p_24 near 1.25·10^(−10) despite limit 15/16. Finite monotonicity fails with the rounded λ_N.
**Artifacts:** PROJECTION.md §TWO-102, projection.py, projection.txt, receiver.py, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-104a | Centered feedback variant**
**Status:** Unconditional
**Summary & key equation(s):** SAM sign feedback for (Λ−1)/log n, bounded residual and O(√X) signed discrepancy yield the same projection via an analytic log correction. Earlier alternative to TWO-104.
**Artifacts:** HIT.md §TWO-104a, PROJECTION.md, REPORT.md, outbox.jsonl line 99
**Priority:** medium

**TWO-106 | Shift and swap check**
**Status:** Unconditional
**Summary & key equation(s):** SAM b=31/2 finite receiver at N=8,10,12. At 12 the swap and shift streams differ in 3900 and 3901 positions out to 16384, all three initial readings in [.0000189,.0000194]. No engine control_outcome returned for these local changes.
**Artifacts:** HIT.md §TWO-106, hitmatrix.py, hitmatrix.txt, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-109 | Chebyshev replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite lcm packets at L=1,2,4,8. Last block [256,65536) has 6565 hits, 33 rounded moments and decoded error [.006399375,.006399376] at w=.5.
**Artifacts:** CAPACITY.md §TWO-109, moments.py, moments.txt, hitmatrix.py, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-117 | Discrete greedy sequence**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite interval Gram updates, a=.5, grid j/64 on [0,1], cosine and nonzero sine. First 24 maxima separated, −log r_24/24 in [.837454545,.837454546].
**Artifacts:** BAND.md §TWO-117, bandgreedy.py, bandgreedy.txt, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-120 | Ordering experiment**
**Status:** Unconditional
**Summary & key equation(s):** SAM solves and external exact minor DP for grid and dimension (6,8),(8,7),(7,10) at a=.5. Sums below 56,42,87 against 120,84,220. Middle order differs from basis sequence.
**Artifacts:** PROBES.md §TWO-120, flag.py, flag.txt, flags_more.txt, bandgreedy.py, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-130 | Corridor check**
**Status:** Unconditional
**Summary & key equation(s):** SAM lift recovers all 256 q from initial data and actions. At a=0,.25,.5,.75 every tested grid transition succeeds at the sharp bound. Reducing by .01 fails at e=−.9999 at the upper boundary. No engine control_outcome returned.
**Artifacts:** QUARTER.md §TWO-130, lift.py, lift.txt, quarter.py, samcalc_v3_4.py, REPORT.md
**Priority:** medium

**TWO-4a | Native log display and complete return**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SLC key TWO_PACK_1 COMPLETED, no engine control_outcome returned. The compact display ends in explanatory text and the full display was cut at 12000 characters. Both are preserved. After omitting the two outer and two nested suppressed fields the complete return agrees with the compact object. Initial whole-object comparison failed on the nested omissions.
**Artifacts:** REPORT.md §TWO-4a, native.json, native.submitted.json, native_short.txt, native_full_display.txt, native_return.json (TWO_PACK_1), GUIDE.md
**Priority:** low

**TWO-10a | Price at the transition scale**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM Companion source, 0<I=2Θ−1<1, k∼u n^(1−I) for fixed u>0. Handoff proposed an integrated lower quantile using a rescaled edge profile if attained and a vanishing normalized limit if unattained. Neither limit nor inversion established here.
**Artifacts:** REPORT.md §§TWO-10,10a, outbox.jsonl line 10
**Priority:** low

**TWO-29a | Early weak sign proposal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, comparison of weak T_t≤0 and strict T_t<0 sign constraints. Earlier ceil(T_t/2) lower bound omitted the strict increment at even values. TWO-29 gives the strict result including feasibility. Nesting across lengths was not established here.
**Artifacts:** TRANSPORT.md §TWO-29, REPORT.md §TWO-29a, outbox.jsonl lines 31–36
**Priority:** low

**TWO-35a | Isolated phase alias issue**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM discussion of one fixed sample per dyadic scale. Distinct frequencies may alias on that grid. Whether this route exposes an unattained edge was left open. TWO-35 uses a bounded phase interval.
**Artifacts:** REPORT.md §TWO-35a, DETECTOR.md §TWO-35, outbox.jsonl line 41
**Priority:** low

**TWO-44a | Alternative conductor removal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Analytic number theory. Under RH and simplicity, preliminary completed-function delay factor and general rational weights proposed. The retained finite-time Gaussian argument in TWO-44 uses the two weights in TWO-42.
**Artifacts:** MERTENS.md §§TWO-42–44, REPORT.md §TWO-44a, outbox.jsonl lines 44–47
**Priority:** low

**TWO-69a | Earlier units and comparison proposal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM. Handoff 67 proposed uniform constant comparison before separating parent and child defects. Superseded by TWO-69 for the vanishing question. Stronger constant comparison not used or established.
**Artifacts:** ROUGH.md §TWO-69, REPORT.md, outbox.jsonl lines 67–70
**Priority:** low

**TWO-74a | One-cutoff proposal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM signed rough response. Handoff 75 proposed eventual negative integrated defect as an RH test on arbitrary broad-scale intervals after one cutoff average. Generality left open. See TWO-74 for the proved endpoint choices.
**Artifacts:** RESPONSE.md §TWO-74, REPORT.md §TWO-74a, outbox.jsonl lines 75–77
**Priority:** low

**TWO-101a | Submission capture repair**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No engine control_outcome returned. Local stdout collision overwrote beginning of wrapper file. Truncated display replaced with actual full return. Initial suffix check failed due to binding key order. Restored payload and suffix verified without resubmitting.
**Artifacts:** PROJECTION.md §TWO-101, project.json, project.submitted.json, project_capture.txt, project_short.txt, project_return.json (TWO_PROJECT_1), recover_project.py, recover_project.txt, REPORT.md
**Priority:** low

**TWO-152 | Coefficient overwrite**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No engine control_outcome returned. Local unintended implementation fault, first table assertion failed after overwrite of degrees 18–20, repaired in TWO-151 by modular addition.
**Artifacts:** UNIVERSAL.md §TWO-152, universal_first.py, universal_first.txt, universal_first.json, universal.py, universal.txt, REPORT.md
**Priority:** low
