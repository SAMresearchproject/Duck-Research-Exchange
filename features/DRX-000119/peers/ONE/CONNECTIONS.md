# Dependencies and handoff

Parent directories relative to GEN7:
- A = Run_118/duck_run_20261229T010738Z/peers/ONE
- B = Run_118R/duck_run_20261229T183239Z/peers/THREE

| This run | Parent or dependency | Use |
|---|---|---|
| ONE-001 | 118/ONE-98 BARRIER.md, 118/ONE-101 BUDGET.md, 118/ONE-107 CUT.md, 118R/R-THREE-201 B/RESULTS_INDEX.md | Reciprocal coordinates turn the inverse floors and summed cuts into arbitrary superadditive prices. |
| ONE-002–004 | ONE-001, 118/ONE-107–110 CUT.md | Pulse search generalizes the two intervals. Crude normalization, floor fits and harmonic inversion give successively better constants. |
| ONE-005–006 | ONE-001,004, 118/ONE-106 CUT.md | Separation, two-sided approximation, eventual tail certification. PNT error for termination. |
| ONE-007 | 118/ONE-94 HYPER.md, 118/ONE-100 BARRIER.md, 118/ONE-108 CUT.md, ONE-005–006 | Exact asymptotic cost via compact prices and averaged integer discretization. |
| ONE-008 | ONE-006–007 | Explicit upper with top ≤1 by averaging both sides with a common shift. |
| ONE-009–011 | 118/ONE-106 CUT.md, ONE-001,005,008 | Entropy bounds on every primitive defect replace the inverse cap. Central representation makes the signed cost an extremum over size functions and a limit of finite tables. |

The review ledger B/REVIEW.tsv rows 16–19 checked 118/ONE-106–109. The preceding numerical benchmark is B/RESULTS_INDEX.md R-THREE-201. Prior arithmetic is used through A/CUT.md sections 106–109 and A/BARRIER.md sections 98–100. All new numerical parameters are local.

The positive price cap alone gives a lower bound for signed cost, but misses the separation. The entropy upper inequality is what permits much larger negative pairings. The continuous positive problem needs upper control of the entire inverse. Its finite LP objectives by themselves miss that requirement. The certified tables use independent checks. No Lean proofs in this folder.

For synthesis start with REPORT.md lead and ONE-007, then ONE-005,006,008,010,011. The exact limit is for the binomial cover method. A direct estimate for H, equality of fixed-cap minima, and the exact signed value remain separate questions.

- ONE-014–015 strengthen ONE-007 by random central corrections and simultaneous carry avoidance. ONE-016 derives the needed quantitative prime intervals from 118/ONE-106. ONE-017–019 improve large-top avoidance and amplify binary digits.
- ONE-020 invokes Guth and Maynard Corollary 1.3 for the sharp order. ONE-021 and ONE-025 combine it with ONE-005 separation and 118/ONE-100 small-side estimates to isolate the additive costs.
- ONE-022 supersedes ONE-004 via odd pairing. ONE-023 advances ONE-008 and ONE-024 supersedes ONE-009 numerically. The large-support signed problem uses ONE-011 for interpretation.
- The transition question in ONE-013 is now resolved for fixed C by ONE-021. For the unrestricted limit, the remaining issue outside f=o(log X) is a uniform estimate for adjusted prime prices on factors with m/X→∞.

ONE-026 unifies moving caps and includes a further transfer via the same A/BARRIER.md ONE-100 interval sieve. ONE-027 makes the constants explicit. ONE-028 replaces two fine coordinates by a fine phase and 32 colors. ONE-029 halves the upper constant by reciprocal grouping. ONE-030 extracts the exact all-base version. ONE-031 isolates the stronger prime input that would suffice for equality. ONE-032 updates the unconditional lower coefficient via Baker, Harman and Pintz. The complete derivations and links are in REPORT.md. The additional primary-source inputs are explicitly distinguished from the supplied 118 estimates.

ONE-033 recalculates ONE-008 and ONE-023 costs using prime-power grouping. Exact endpoint failures before rescaling explain why the saved search objectives differ from the certified values. Upper360 → upper420 → period480 are successively better positive certificates, while signed reconstructions require ONE-009 rather than the positive surplus alone.

ONE-035 applies ONE-026–032 to a variable last active scale. ONE-036 and 037 isolate one-unit effects and exact offsets. ONE-038–039 specialize this to prime interval products and derive the minimum count and rigidity. The key link back to SAM is that the information about whether even one occurrence is needed at the last scale can set the cost, even when that scale carries asymptotically negligible target mass.

## Information and the last active scale

ONE-040 derandomizes ONE-038 for a single occurrence per prime. ONE-041 makes that construction a finite family with private bases, tested in ONE-042. ONE-043–044 enlarge the band and select the entire nonempty response space. Reflected bits required the correction in ONE-045. ONE-046 reduces the scale span via binary differences and ONE-047 supplies a matching asymptotic lower bound in log coordinates. ONE-048 is the consolidated finite replay. ONE-049–051 measure the information under uniform prime sampling. The central test on even and odd branches must be kept distinct away from θ=1/2. The first integration incorrectly combined them. The exact floor comparison caught this and all entropy bounds use the corrected routine. ONE-052 supersedes earlier positive upper prices and signed lower costs.

The handoff priority is the contrast between all nonempty records and the three-bit scale of typical information. See gray.py, gray16_128.tsv, replay_tables.py, independent.py and fine_entropy.py. The number of possible records alone misses the effect of the chosen observation distribution. For prime pricing compare ONE-026,029–032,035,038. These use the same carry predicate in a different optimization.

ONE-053 and ONE-054 complete the replay. The larger raw check confirms the corrected parity calculation for 426954 words. Both rational and bounded integer routes finished. No unresolved mismatch remains in the replay.
