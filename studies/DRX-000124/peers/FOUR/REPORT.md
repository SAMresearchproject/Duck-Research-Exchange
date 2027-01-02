# FOUR · Make discoveries reusable across SAMcalc versions

**Ship an experiment bundle first.** The recurring unit of research across Runs 115–123 is a calculation with inputs, intermediate observations and a checker. SAMcalc 4.1 already replays a command. Give researchers a way to carry that same convenience across files, calculator versions and multiple observers. Start with Run 118. Relocating the calculation to 4.1 preserved both file hashes, yet changing bit order passed every overlap check while raising the zero-action count from 0 to 211.

## Starting point

Local review build samcalc41/SAMcalc/samcalc_v4_1.py lines 8028–8037 stores engine version, command, digits, backend label and result, hashes canonical JSON and compares the whole receipt to a fresh execution. Keep that interface and its strict equality behavior. Add a separate bundle format referencing these receipts. Distinguish verifying stored bytes, repeating the original execution and independently checking a mathematical relation. A version change can affect the second while leaving the other two intact.

## Proposed upgrades in delivery order

1. **Portable input manifests and dependency replay.** Store content digests, relative names, source run and result IDs, engine source digest, backend versions, seed where applicable, and ordered transformations with explicit slices and units. Support a dry run listing missing or changed dependencies before calculation. Use registered operations for automatic replay. Carry custom scripts as inspectable attachments with their invocation and environment. Start with a directory and JSON manifest so large operands need only one copy.
2. **Independent check records.** Let each output name a second calculation or a direct invariant, with its own inputs and comparison rule. Display exact equality, enclosure membership and observed numerical error separately. Retain native task key, submitted input and full return where used, preserving control_outcome verbatim when present. Show which inputs and implementations the two checks share.
3. **Correction history and compact regression cases.** Link each replacement to the original record, the first failing input, the changed assumption or code and a retest. Track revisions to formulas independently of software versions. Allow consumers to list downstream results that read the old value. Keep prior work inspectable.
4. **Portable decision trees.** Save original candidate IDs, ordered observation fields, probe semantics, full outcome ordering, branch labels, leaf identities and cost objective. Verify a saved tree by traversing every declared input without rerunning the optimizer. Report first divergent path, maximum cost and mean under a named distribution separately.
5. **Outward scientific formatting for bounds.** Expose a TernaryBall method using the directed rational helper _scientific_bound (4.1 line 2648) and the shared-exponent convention of scientific (3332), with directed endpoint rounding, explicit precision and a machine-readable exact representation. Check containment after display and reparse, including negative values, carries across powers of ten and intervals touching zero.

## Evidence and ready-made acceptance examples

References are line numbers in GEN7/Run_N/DUCK_REPORT_*.md. These are proposed regression cases drawn from the reports.

| Run | Evidence | What to exercise |
|---|---|---|
| 115 | 111, 510 · renamed 3.0 source with engine.sha256 and a seeded simulation | Resolve the engine by digest across a rename. Preserve seed 11539 and 18,144 trials in the simulation record. |
| 115 | 1824 · angular_format.py used unavailable TernaryBall formatting and switched to outward integer endpoints | Compare the proposed formatter against the corrected endpoints. |
| 116 | 147–151 · ONE-06, SOURCE.txt and test_v31.py | Import the staged-name mapping and SHA-256 values. Verify the same inputs still resolve after relocation. |
| 117 | 161 · superseded.md describes a schedule shortened after contradiction | Charge complete blocks once. Record the stopping event and which cached answers were actually used. |
| 118 | 140–142 · ONE-169 | Rebuild quarter_input.json from FOUR's binary and count file plus THREE's spineta.log rows 2–22. Recover 2,040 overlap words and forward/backward boundary work 76/84. Change the selected rows and identify the affected output. |
| 119 | 62, 82–86 · ONE_PULSE360 and grid pricing | Bundle the native log return with its rational check. For the separate pricing route record make_mu.py before price.py and the slope grid with denominator 10,000. |
| 120 | 197–199 · ONE-014 | Keep subset.py's 226 mismatches in 455 cases alongside subset2.py's complete agreement after restoring a truthful vote on skipped columns. |
| 121 | 170 · ONE-012 | Preserve the anchor allowance correction with n=3, H=2, a=1, d=2 giving 9 in place of 10. |
| 122 | 19, 282 · ONE-014–016 and erasure trials | Pair the dyadic FFT inverse with exact integer forward evaluation. Distinguish zero-fill and mean-fill trials in their input metadata. |
| 123 | 180 · replay.py | Walk six plans over every byte, preserving global outcome order. Retain the restricted-mask tie-order failure as a regression for search reconstruction. |

Use Run 118 for portability and Run 123 for independent verification first. These cover complementary failure modes. A moved bundle may lose an input, while a perfectly intact bundle may still leave branch conventions implicit.

## Live demonstration · two different receipts, identical mathematical output

Reissued Run 117 ONE_SHARED_BIT (peers/ONE/bit.json) as Run 124 FOUR_117_REPLAY via ./native, Duck 2.3.5 core 0.11.3. Both GEN5_ENTROPY tasks used precision_bits 128 and probabilities ["1/2","1/2"]. Both returned COMPLETED with CERTIFIED_ENTROPY in NATS, two weights −1/2 at argument 1/2, hence ln 2. No control was declared. The new return records recomputed=true. This tests replay of the supplied masses. Their derivation is in Run 117.

- Historical receipt_sha256 `3106a76a010c2784dd862d3cd1407e892ace397c2bf571974492d283e9397e05`
- Fresh receipt_sha256 `d0ddf66dfa3a18d44a6c0e9a206dada2c6744405ea1b5f5e7337507a0d1fadda`
- Common SHA-256 of returned.result.output serialized by Python json.dumps with sort_keys=True and separators=(',',':') then UTF-8 encoded `4bbceb656aa99d17b1a8e859ca23fc361ab885f0b1973647649f7901a5b4c5b0`

Store both receipt identities and expose the mathematical comparison separately, after matching operation, input meaning and precision. Identical outputs alone cannot identify inputs. The first JSON parse failed because ./native show FOUR_117_REPLAY --full cut the display at 12,000 characters. Used the actual file runs/duck/gen7_20261231T102949Z/native_returns/FOUR_117_REPLAY.json under the installed engine and Run 117 ONE/bit.return.json. Provide a file export with a digest at the Duck–SAMcalc boundary so display truncation cannot enter a replay bundle. The project capabilities launcher lacked CURRENT_REVISION/capability_menu.py here. The supplied 00b menu and GEN5.md contract supplied the operation.

## Why field order belongs in the saved policy

Independent traversal using the 4.1 Python API read the three adaptive JSON files directly from Run 123 ONE. The other three plans in replay.py are fixed lists. For each original byte 0 through 255, start a fresh ReceiverState(OctahedronTile(byte), *setting) on first use of each setting. Require consecutive one-based steps per setting, retain the state from step(), use the indicated field tuple as the branch key and resolve bit j by (byte >> j) & 1. Check that the terminal integer equals the starting byte. Count each probe once for these depth histograms.

| Saved policy | Correct leaves | Depth → number of bytes |
|---|---:|---|
| both_policy.json | 256 | 1→1, 2→44, 3→161, 4→34, 5→16 |
| action_policy.json | 256 | 2→21, 3→141, 4→66, 5→28 |
| trit_policy.json | 256 | 4→16, 5→76, 6→100, 7→36, 8→28 |

Changing only the joint branch order from (action,trit) to (trit,action) left **4 of 256** correct, all 252 other inputs encountered a missing branch. This local Python check used the stored policies, independently of their construction and of native task controls. It isolates a different issue from the historical tie-order error. Store branch outcomes as typed arrays with an ordered field schema, so a reader can detect a mismatch before traversal. Explicitly keyed branches remove the need to reconstruct search tie order for execution.

Reuse 4.1 export_record (4968–4989) for lossless tagged values, verify (5790) for supported table plans and replay (5952) for reply paths. Extend these with a versioned loader and per-setting state transitions. Keep an attainable-cost check distinct from an optimality certificate.

## Two small 4.1 checks for implementation

**Receipt behavior.** Call experiment_receipt at 50 digits on `faces +--+ +---` and again with two spaces after faces. Both replay_experiment calls succeeded and both result objects compared equal. Their receipt hashes began 56f886b0 and 9ff0fdce respectively. Replacing the command in the first record with the second command while retaining the first digest returned False. Preserve literal command identity and give comparison its own view. This also makes whitespace differences diagnosable without rewriting either source.

**Bounds display.** Run 115 angular_format.py line 20 requested scientific(16). In 4.1 TernaryBall.to_sci uses the midpoint. For TernaryBall(-1,1,1) it gives 0.0, while to_decimal_bounds(4) returns (−0.3334,0.3334). Expose to_scientific_bounds with separately directed endpoints first, making a shared exponent optional. A local Python API check passed all 12,180 containment comparisons. For scale k in {0,1,8,64,512}, lower integer t in −100 through 100 plus ±999999, width w in {0,1,2,11}, and digits d in {1,4,16}, set x=t/3^k and y=(t+w)/3^k as exact Fractions. Reparse _scientific_bound(x,False,d) and _scientific_bound(y,True,d) with Fraction and compare lower ≤ x ≤ y ≤ upper. This tests the existing helper with independent endpoint formatting.

## First implementation fixture · tested relocation from 3.4 to 4.1

Copied Run 118 FOUR/bitsquare.bin, FOUR/bitsquare.json and THREE/spineta.log into a fresh relative directory tree. In a copy of ONE/quarter.py changed only the import from samcalc_v3_4 to samcalc_v4_1. With samcalc41/SAMcalc on PYTHONPATH, ran python3 -B quarter.py --prepare from the relocated ONE directory. The rebuilt input and printed output both matched the original files byte for byte.

| File | Shared SHA-256 before and after relocation |
|---|---|
| quarter_input.json | `17f2bedf96cd035ebb5e3cda76e5ec0190fad15d963c226dc0fd51ebc59b7c0e` |
| quarter.txt | `d87f9c63d46785464f853e11ae66480fe14ae56ef2f1f17b5f54c42b7e9592e7` |

**The decoder matters even with identical raw files.** The source reads 2,896 bits most significant first within each byte, mapping 0 to +1 and 1 to −1. A second local replay read least significant first. All 2,040 overlap cases still passed and the grid boundary still returned 76/84. Yet the (zero, ordinary, double) action counts changed from (0, 1736, 1158) to (211, 1463, 1220). Record the bit order, valid count, sign map, grid row selection and decoded operand digest. Surface the first changed intermediate and the affected readout. A single success flag for this script would have missed the change.

## Manifest and correction checks

- Run 116 ONE · sha256sum -c SOURCE.txt verified all six paths. The manifest maps three distinct byte strings to six names. Store each once and retain both names with their base directory. The source engine, Gaussian kernel and test file each have a staged and an importable name.
- Run 120 ONE · reran subset.py and subset2.py with python3 -B. Their 455 rows had 226 and zero mismatches respectively. The first original failure had costs (6,2), computed 18 against 20, then 20 against 20 after correction. Use this pair for quick replay and retain all 455 for regression. Label the changed component as the checker so downstream readers can distinguish a checker correction from a changed price formula.
