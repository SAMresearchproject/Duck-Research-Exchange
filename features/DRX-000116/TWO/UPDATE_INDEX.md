# Proposed order for implementation

Numbers in the detailed sections below are stable proposal IDs. This ranking follows the value of the completed capability. Dependencies can be implemented together. The working routes are offline compositions unless a native operation is explicitly identified.

| Rank | ID | Capability and reason |
|---:|---:|---|
| 1 | 10 | Decode a comparison history from one probability, including huge alphabets and continuous ranks. |
| 2 | 9 | Read the register that produces those probabilities and show its finite-width response. |
| 3 | 11 | Tell the reader what precision preserves a history and when a change of width matters. |
| 4 | 1 | Compute the maximum ambiguity of a switched sensor schedule, including the closed ternary formula. |
| 5 | 8 | Construct posterior branches, compare cost with success probability and sample the limiting law. |
| 6 | 14 | Certify a worst pattern against arbitrary competitors at five levels and expose failed joins elsewhere. |
| 7 | 2 | Bound the entropy rate of hidden processes from both sides. |
| 8 | 5 | Optimize finite observation policies exactly. |
| 9 | 6 | Certify the effect of feedback delay beyond a finite horizon. |
| 10 | 13 | Price repeated runs and their end corrections for large alphabets. |
| 11 | 4 | Measure the information in consecutive comparisons. |
| 12 | 7 | Reduce belief updates to one coordinate when the support allows it. |
| 13 | 3 | Test phase and rotation identities at grouped trit widths. |
| 14 | 12 | Isolate the effect of width on a single run. |

# 1. Switched observation counts and extremal certificates

Working composition TWO-1–3. 3.1 carry_table gives successors and carry_step adds emissions. Expose labeled rows given rotation and coordinate masks, then accept a schedule for list frequencies or allowed masks for worst-case continuation vectors. Return state order, witness and componentwise comparisons. Exact for finite synchronous trit machines within memory. Automatic discovery of affine induction families remains untested. See scan.py, scan.txt, back.py, back.txt, any_schedule.py, any.txt, max.py, max.txt, certify.py and certificate.txt. The fixed sensor is the comparison.

# 2. Entropy bounds for a hidden finite process

Working composition TWO-5–8. Supply nonnegative integer labeled transitions of constant row total after summing labels, stationary weights and a depth. Return bounds on conditional next-label entropy with and without starting-state disclosure, normalized posterior counts and mass checks. 3.1 has transfer_recurrence and native_log. Missing labeled filtering and two-sided entropy driver. See typical.py, typical.txt, reset.py, reset.txt and infinite.py, infinite.txt for why exact finite prediction can fail. Compare support.py, support.txt, rates.py and rates.txt for moment bounds. Automatic precision selection untested.

For proposal 1 include a specialized U345 two-sensor mode. Input a nonempty binary schedule and output alternating block lengths and the exact largest list, with zero witness. Working formula in factor.py and factor.txt, exhaustive comparison spacing.py, spacing.txt and failed negative generalization edit.py, edit.txt (TWO-9–12).

# 3. Block rotation and phase checks

Working TWO-14–15 composition. Accept h≥1 and binary schedule at block width h. Return U_D, diamond recurrence, largest list and growth enclosure. Current route uses carry_step h times per pair and transfer_recurrence on the folded diamond. See family.py, family.txt, triangle_first.py, triangle.py, triangle.txt, spectrum.py, spectrum.txt and failed spectrum_first.py, spectrum_first.txt (TWO-13,16). Proposed convenience change for Phase9 reflected subtraction via coercion, currently requires a Phase9 left operand. General cyclotomic support beyond ninth roots remains untested.

For proposal 2 add grouped balanced transitions. Working TWO-19 block.py, block.txt computes the exact D=9 rotated rows using GaussianRational, since carry_step consumes one trit pair. Inputs h, rotation and frame change. Outputs grouped residue pairs and destination. Compare hidden.py, hidden.txt (TWO-18 failed independence shortcut) and ceiling.py, ceiling.txt (TWO-20 information bound). No need to enumerate an entire table for a single step.

# 4. Comparison entropy certificates

Working composition, TWO-22–24. Current route builds integer prefix sums and calls native_log. Input degree d≥1, output lower and upper entropy intervals and total coefficient mass. Missing dedicated Bernstein integral and weighted entropy interfaces. The proven comparison application uses consecutive iid continuous uniforms. See continuum.py, continuum.txt, labels.py, labels.txt and frame control labels_first.py, labels_first.txt. Extending to other polynomial kernels would require nonnegative coefficients and a stationary law.

For proposal 4 include finite-D conversion to additional information using binary entropy enclosures. Working TWO-25–27 examples couple.py and couple.txt check the exact label law against labels.py. error.py and error.txt give explicit upper errors. The interface could take an odd base ≥9 and return the two one-sided errors with a stated hidden-input law.

# 5. Exact policy optimization for finite observation graphs

Working composition TWO-28–32. Input labeled carry transitions, horizon and objective (entropy, support or mean list). Return optimal product or count, action tree and tie range. Existing decision_tree concerns ordered thresholds. Here actions change the next hidden state. Product comparison is exact for equiprobable paths and grows quickly. Examples control.py, control.txt, adaptive.py, adaptive.txt, replay.py, replay.txt, criteria.py, criteria.txt, ties.py, ties.txt. For periodic rates use commands.py, commands.txt with padding correction documented against commands_first.py, commands_first.txt.

# 6. Long-run policy separation

Working composition TWO-33–35. Inputs finite transition table, action policy, command lag, prediction depth and value potentials. Return certified bounds with endpoint costs by checking each state or state-action inequality. Current 3.1 route uses carry_table, carry_step and native_log with external count propagation. Examples gap.py, gap.txt, gap.json, lag5.py, lag5.txt, lag5.json, finitegap.py, finitegap.txt. Shorter-window limitation lag4.py, lag4.txt, lag4.json. Loose approximations fixedupper.py, fixedupper.txt, fixed6.py, fixed6.txt, delay.py, delay.txt. Initial import collision gap_first.txt. Proposed generic wrapper untested outside this machine.

# 7. One-coordinate belief policies

Working composition TWO-36–39. Input a controlled carry machine, support templates and lag. Return verified affine posterior transitions, policy potential and two-sided information bounds when the templates close. The missing 3.1 layer is labeled probability filtering and interval subdivision at changes of interpolation. See geometry.py, geometry.txt, line.py, line.txt, grid.py, grid.txt, refined.py, boundgrid.py, boundgrid.txt, sandwich.py, sandwich1.txt, sandwich2.txt, sandwich3.txt, sandwich4.txt, potential1.json, potential2.json, potential3.json, potential4.json, fine.py, fine3.txt, fine3.json, fine4.txt, fine4.json, reader.py and reader.txt. Higher-dimensional generalization is untested.

# 8. Synthesize observation branches

Working ternary construction TWO-40–43. Input rational r≥1 and a variable support label. Output commands, compatible readings and final posterior counts. Current route uses carry_table, carry_step and custom rational maps. See alphabet.py, alphabet.txt, reach.py, reach.txt, dense.py, dense.txt, program.py, program.txt. Lifetime controls tails.py, tails.txt, survival_first.py, survival_first.txt, survival.py, survival.txt. Shortest-path synthesis is untested.

For proposal 8 add separate shortest and most probable nonreset objectives (TWO-44–46). Inputs reduced target ratio and initial ratio one. Return both words and scales, and check physical support feasibility separately. Working examples routes.py, routes.txt, compare.py, compare.txt, loops.py, loops.txt, words.py, words.txt, relation.py, relation.txt, transfercheck.py, transfercheck.txt. Controls routes_first.py, routes_first.txt, witnesses_first.txt, physical.py, physical.txt, witnesses.py, witnesses.txt. General shortest routes between arbitrary prescribed supports remain untested.

Proposal 8 now includes the zero-start case with resets (TWO-47–49). Input rational target and support index, output the efficient time/probability pairs for a single branch with realizing records. See full.py, full.txt, inventory.py, inventory.txt, front.py, front.txt, large.py, large.txt, auditfront.py, auditfront.txt. Applying coordinatewise pruning to variable targets directly would lose exact posterior information. Restrict it to prefixes ending on point labels.

For proposal 8 add a whole-map objective. Accept a positive projective two-by-two matrix with nonzero determinant, require a word acting identically on all input ratios, and return efficient length/scale pairs or an empty frontier. Working TWO-50–52: exactmat.py, checkpoints.py, checkpoints.txt, efficient.py, efficient.txt, quotient.py, quotient.txt, seeds.py, seeds.txt. Forced-run fix against exactmat_first.py. Resource controls powers.py, powers.txt, powerseed.py, powerseed.txt.

Proposal 8 can also expose a fast feasible route within 2<r≤3 and slack bounds on the frontier size. TWO-53–54 provide short.py, short.txt, slack.py, slack.txt, front.py, prune.py, prune.txt and the superseded preliminary check prune_first.py, prune_first.txt. The wider integer search in fast.cpp has a separate input generator limits.py, limits.txt and scale.txt.

Working composition TWO-58–61. Add a compact posterior design routine accepting number of choices and terminal support, producing a run-length encoded A,B program family with exact times and scaled probability numerators. Present route stagespace.py, stagespace.txt and checkpoints.py, checkpoints.txt uses Python scheduling and packed Gaussian checks. The calculator has no direct frontier constructor. Scope is this sensor from zero with equiprobable hidden trits and one specified branch. Preserve explicit integer lengths and support reconstruction without expanding every word. Controls and limits in barriers.py, barriers.txt, barriercheck.py, barriercheck.txt, spacing_first.py, spacing_first.txt, REPORT.md TWO-60–61D.

TWO-62–65 improve the preceding constructor. Use compact.py, compact.txt, compact_codes.txt with limitdepth.py, limitdepth.txt for the first sixty stages and linearspace.py, linearspace.txt thereafter. Offer both raw target and reduced ratio with explicit scale adjustment. Replay command and response in the graph as in full.py. The spacing bounds give sufficient lengths.

Working composition TWO-66–77. Given a rational ratio cutoff or interval in the surviving uniform-command experiment, return exact Q(√11) probability with certified decimal bounds, optional tail recurrence and pivot audit. No existing direct CDF operation. Current route distribution.py, distribution.txt, cdfexample.txt uses GaussianRational slots with the stated correction and TernaryBall.sqrt. Use iterative inverse traversal and adapt display precision for large coefficients. Checks in laggraph.py, laggraph.txt, iidsurv.py, iidsurv.txt, renew.py, renew.txt, pressure.py, pressure.txt, holder.py, holder.txt and pivotcheck.py, pivotcheck.txt, pivot.json, pivot.submitted.json, pivot.full.json (TWO_PIVOT). Keep the conditioned limit distinct from the four-mode probability of survival itself.

Working continuation of the CDF composition, TWO-71–83. Given an interior rational p/q and positive rational width h, offer the exact vertical factor, horizontal argument q²h/9, certified profile enclosure and omitted-term bound as separate fields. Present route resonance.py, resonance.txt, tangent.py, tangent.txt, phasecheck.py, phasecheck.txt, distribution.py, distribution.txt, holder.py, holder.txt. Requires distinguishing raw and compact coordinates and limiting profiles from finite masses.

Extension TWO-84–88. Support exact exceptional quadratic cutoffs by inputting the symbolic x or y of TWO-84 plus forced branches. Return CDF and optionally the local exponent interval using irrational.py, irrational.txt, exponent.py, exponent.txt. Current scalar cdf accepts rational inputs. Retain parity regressions quad.py, quad.txt, quad2.py, quad2.txt, quad3.py, quad3.txt as diagnostics.

Working composition TWO-91–93. Expose dimension bounds from number of bins and product depth, returning certified forward and reverse entropy brackets and contraction. Present route dimension.py, dimension.txt, distribution.py, dimprobe.py, dimprobe.txt, collisionentropy.py, collisionentropy.txt, words.py. Include endpoint handling from dimprobe_first.py, dimprobe_first.txt. Memory grows with distinct projective products. No existing direct dimension call.

Working sampler TWO-102–107. Proposed inputs are an iterator of balanced trits and a requested output precision, with an optional resumable state. Return most-significant-first balanced digits of z−1/2, source count and number of arithmetic letters. Present route samplelaw.py, samplelaw.txt, residual.py, residual.txt, guarded.py, guarded.txt, streamdemo.txt, samplecheck.py, samplecheck.txt, speedlaw.py, speedlaw.txt. Use the guarded residual update for the fast implementation and exact interval containment for replay. This specific law follows from independent uniform commands and hidden trits, conditioned on long survival. No general random sampler primitive is assumed.

# 9. Forecast register decoder and interpolation

Working composition, recommended alongside proposal 1. Input odd D≥5, register parity, one or two exact conditional forecasts and a length cap. Return decoded chronological letters and replay on success, or unresolved status at the cap. Current route TWO-108–120 in popword.py, popword.txt, readregister.py, readregister.txt, wideregister.py, wideregister.txt, oddregister.py, oddregister.txt. Grouped trit implementation for powers of three. Preserve the even tie in forecast.py, forecast.txt, tieprobe.py, tieprobe.txt. The engine has carry_step and matrix arithmetic, with no decoder for the constructed registers.

Untested interface extension for the odd register, TWO-121–133. Given forecast and precision return bracketing endpoint profiles and coordinate error via TWO-125. Retain gap certificates for supported widths from blockcone.py, blockcone.txt and controls block40.txt, revcounter.py, revcounter.txt. Corners matter for sensitivity as shown by arcslopes.py, arcslopes.txt, curveprobe.py, curveprobe.txt. Include exact D=7 rational descent from rowwalk.py, rowwalk.txt, rowlong.txt. Keep D=9 budget exhaustion distinct from nonmembership.

# 10. Decode comparisons directly from one conditional probability

Working composition with highest interface priority alongside 9. Accept a width (or permutation mode), exact forecast and cap. Return a chronological comparison signature up to inversion, a forward replay and a bounded diagnostic if unresolved. Use ordered cuts in TWO-142–159 for large alphabets. Current Python route cuts.py, cuts.txt, sparsecuts.py, sparsecuts.txt, turnread.py, turnread.txt, widthjet.py, popword.py. The SAMcalc transfer route checks finite widths. Keep grouping anomalies visible with crosswidth.py, crosswidth.txt and crossproof.py, crossproof.txt. Do not assume forecast monotonicity in width. Periodic-tail diagnostics at D=9 use cubicpast.py, cubicpast.txt, periodboth.py, periodboth.txt, periodpower.py, periodpower.txt and bracket4.py, bracket4.txt (TWO-134–140). They can accompany unresolved output.

# 11. Spacing certificates and precision planning

Working compositions, high priority after 10. Input odd D≥5 and optional certificate, output verified exponential base or explicit brackets and state count. Existing SAMcalc matrix operations lack the paired ordered-minor comparison graph. TWO-160–189 use colrate.py, colrate.txt, replay81.py, slimverify.py, slim59.txt, slimcheck59.txt, cycleverify.py, cycleroot.py, cyc60.edges, cyc60.result, cyc121.edges and cyc121.result. Keep chainbound.py, chainbound.txt and chainwidth.py, chainwidth.txt as controls on short screens. A failed sufficient test cannot exclude a larger rate. For optimal pure periods use TWO-190–204, chainpoly.py, chainpoly.txt, stairs.py, stairs.txt, mixcheck.py, mixcheck.txt. Preserve the root isolation diagnostic stairs_first.py, stairs_first.txt. Return the scope of each optimization.

Working composition, medium priority. Input rational z between zero inclusive and one exclusive and a trit precision, output enclosures for θ, M, t and I by TWO-212–217 in arch.py, arch.txt. Separate finite constructions in TWO-205–211 use taper.py, taper.txt, taper.json, taper.submitted.json and TWO_TAPER4096 in taper.full.json. The engine supplies native_log and TernaryBall operations. TWO-222–224 now invert θ from n,m using landen.py, landen.txt with overlap tests against arch.py. Return the large-history correction TWO-218–221 separately from finite evaluation.

Implementation issue in the reproduction workflow, low priority. Reserve the runner's expanded submission filename when logging a task. TWO-211 in taper.overlap.txt, taper_recover.py, taper.cut.txt and taper.full.json shows why a dedicated console log and a complete return export would help. This issue concerns the task wrapper.

Working design extension for proposal 11. Inputs n,m and optional chain count 2≤j≤n/2. Use TWO-225–229 archdesign.py, archdesign.txt, landen.py and sparsecuts.py to return the sampled chain lengths, the W,AW pair, its exact gap and product bound. Require actual replay when optimizing a finite history. Controls ordercheck.py, ordercheck.txt, strictorder.py, strictorder.txt, ordersearch.py, ordersearch.txt, orderdefect.py, orderdefect.txt distinguish ordering the bound from ordering the gap.

High-priority precision extension for 11. Return the leading term, correction and bounded-error scalar action as distinct fields for n,m or permutations. TWO-230–244 use refinement.py, refinement.txt, action.py, action.txt, landen.py and measured controls archdesign.py, archdesign.txt. The current integrate takes a Simpson derivative bound. A reusable additional rule could accept a callback, disk modulus majorant, radius and interval, return a certified polynomial quadrature enclosure, and expose node count and panel tree. The working example in action.py uses degree 23 with exact monomial checks. Treat inversion of the physical model separately from finite spacing guarantees.

Additional analysis for 11, TWO-245–265. A planner can distinguish the three width scales by requesting a shape estimate, relative minimum spacing, or a guarantee for every pair. Include the independently computed exact periodic base in the long regime. Report the unidentified common prefactor explicitly when returning absolute asymptotic cost. Working examples are ends.py, ends.txt, endsearch.py, endsearch.txt, endbeam.py, endbeam.txt, enddesign.py, enddesign.txt, endmodel.txt, finewidth.py, finewidth.txt, fourchains.py, fourchains.txt, sixchains.py and sixchains.txt. Preserve the zero-offset control in enddesign.txt. A unified width planner is proposed.

Extension of 11 for relative distortion, TWO-266–296. Proposed inputs n,m and either a specified pair or optimization over pairs, outputs log gap change and optional witness histories. Distinguish exact comparisons from leading asymptotic envelopes. Working examples joinwitness.py, joinwitness.txt, firstswitch.py, firstswitch.txt, augmented.py, augmented.txt and the opposite-sign cases shrink.py, shrink.txt, shrinkbest.py, shrinkbest.txt. General lower envelope still open.

# 12. Width interpolation for a monotone run

Working composition TWO-298–299. Given positive integers k,p and width m, return E_(k,p) of B^k(Bᵀ)^k and the polynomial in (m+k/2)². Build samples with transfer_recurrence and require full order at nonzero samples. Missing a reusable exact interpolation operation with a reflection parameter. See runparity.py, runparity.txt including independent widths. Proposed extension for TWO-300–305 gives log singular-ratio corrections at fixed k via residual estimates. Examples mode2.py, mode2.txt, modemid.py, modemid.txt, modeuniform.py, modeuniform9.txt, landen.py and insufficient rank in modeuniform64.txt. The Taylor remainder verifier is specialized to this kernel.

# 13. Repeated runs and sharp loss estimates

Working composition with additional analysis, TWO-306–332. Given rank count m and a chronological list of long runs of TWO-293, return L, D_i/m, and a separately labeled asymptotic maximum when optimizing over the given total. 3.1 has sqrt, native_log and native_exp. Missing a profile constructor and error report. Preserve the distinction between an interval for the limiting constants and asymptotic remainders for finite m. See lossprice.py, lossprice.txt, losscurve.py, losscurve.txt, lossends.py, lossends.txt, lossgrid.py, lossgrid256.txt, lossgrid65536.txt, lossknots.py, lossknots65536.txt, lossanchor.py, lossanchor.txt. The fixed cutoff proof does not give a least allowed K. Unrestricted optimization remains open.

Proposed general ordered optimization primitive. Input two positive ordered grids, source weights and monotone candidate scores, expose new breakpoints and winning indices on a multiplicative envelope. Require the single-crossing proof or an explicit check. The rational factor in TWO-312 is a working example, with free motion and knot-only controls TWO-313–315. A separate proposed complex disk remainder verifier would accept bounded coefficients, radius, analytic tail bound and a sequence of arithmetic operations, output enclosing values and derivatives on an inner interval. See lossdisk.py, lossdisk.txt, lossdiag.py, lossdiag.txt, lossdisk2.py, lossdisk2.txt, lossfixed.py, lossfixed.txt, lossderiv.py, lossderiv.txt, lossderiv.log, lossderiv2.py, lossderiv2.txt, losslope.py and losslope.txt. Keep the stationary residual check separate from a candidate generator such as lossseed.py, lossseed.txt, lossseed2.py, lossseed2.txt. These general interfaces are untested.

Extension to 13 for actual finite ranks, TWO-324–344. Return both the limiting cost and the finite correction with their distinct domains. Given k,m, output ψ, σ, τ and the inverse spectral ratio when available. Given m and a trit count optionally return the estimated integer maximizing loss per scaled length with distance to a half-integer. The asymptotic decision rule is proved, a finite onset test is proposed. Working compositions use lossrows.py, lossrows.txt, losssigma.py, losssigma.txt, lossshift.py, lossshift.txt, losssecond2.py, losssecond2.txt, losstau.py, losstau.txt, modecompare.py, modecompare.txt, losspeak.py and losspeak.txt. Preserve the empty-sum correction in losssecond.py, losssecond.log. A future ordered-pair kernel operator could expose the positive smaller-k decomposition of TWO-324.

# 14. Verify a worst-case pattern across all histories

Working offline composition plus proposed packaging, TWO-345–363. Given m, length budget n and a pair of turn histories, output exact gaps at finite and continuous width, their positive ratio with orientation specified, and an interval for its log. Given a repeated length or list, expose leading scalar and absolute-minor rates, projection bounds, signed overlaps and coverage limits. SAMcalc 3.1 provides _matvec, packed_product, sqrt, native_exp and native_log. Missing a run-kernel constructor and a checker for adjacent runs and strings of ones. The proposed checker should return failed joins for refinement and separate the unbounded tail proof from the finite table. At m=2 the complete proof applies to all histories. At 100 trits the mixed proof covers periodic runs ≥10⁸. Enumerating the eventual end patterns is an untested extension.

Examples and checks in nines.py, nines.txt, lossrows.py, losswinner.py, losswinner.txt, lossfive.py, lossfive.txt, mode2.py, fivewide.py, fivewide.txt, fivecert.py, fivecert.txt, fivetail.py, fivetail.txt, fivegate.py, fivegate.txt, fivegate2.py, fivegate2.txt, fivesand2.py, fivesand3.py, fivesand3.txt, ninemodes.py and ninemodes.txt. Include the sign reversal at one repeat and the failed cap and power controls in fiveband.py, fiveband.log, fiveband2.py, fiveband2.txt, fivesand.py and fivesand.txt.

Extension to 14, proposed. Given a finite list D beginning and ending away from nine at m=2, return an enclosure for the log contribution j(D) in REPORT.md TWO-367. Use leading projections, exact matrix products and two-dimensional minors with a specified precision. Expose the residue and sign of the first interaction across a variable nine-stretch. Working spectral checks are ninemodes.py, ninemodes.txt, ninemodes.log, mode2.py and the mixed controls of 14. Automatic enumeration of the maximizing lists and the first nine layers of TWO-366–368 is untested.
