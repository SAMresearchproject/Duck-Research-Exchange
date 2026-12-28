# DRX-000116 · Discovery and reproduction

## Explore

Keep SAMcalc, Duck, Puck, the SLC and prior records unchanged. Put experimental programs and compositions in your own peer space. Import the supplied engine without modifying its operations. If a staged filename needs adjusting, use a byte-identical private copy and record the mapping and digest. Separate results available through SAMcalc alone, those requiring a new composition of its operations, and those depending on an additional instrument. Preserve promising ideas for future engine changes separately.

Consult the current native menu first. Use SAMcalc for the arithmetic under investigation and bring in the live SLC wherever its operations illuminate the question. Use ./native submit TASK.json, ./native returns and ./native show KEY under the current contract. Retain submitted operands, keys, actual returns and controls. Identify missing operations before fallbacks. Python may orchestrate and provide clearly labeled independent checks.

Let the discovery suggest its own checks. For example, change an assumption, find a minimal witness, vary a representation, isolate an unexpected effect or construct a counterexample. Explain what was measured. If a speed or precision advantage matters, record the workload, precision, comparison method and cost. Explore beyond benchmarks. Give a proof where available and state the range of any finite evidence. Distinguish discoveries made in this run from historical priority.

## Leave a usable public record

Open REPORT.md with the most consequential discovery in everyday language, searchable Keywords and a small example. Explain the initial question, what changed the direction of the work, what supports the result and how someone could extend it. Connect each major claim to a result ID and the exact evidence. Use relative paths and keep private workstation details out of public-facing prose.

Build the following pieces in your peer folder as findings emerge. They will support the combined DRX edition.

- CAPABILITIES.md — Contribute to the capability atlas. For each capability explored, give a plain-language purpose, actual operations, assumptions, result IDs, a runnable example and what remains unknown. Distinguish built-in, composed, SLC-assisted and proposed capabilities.
- A reproducible demonstration — Include inputs, commands, dependencies and expected results. Identify which examples a reader can try offline and what would require a live service. Retain derivations and failed attempts alongside successful examples.
- GUIDE.md — Give a language model a short, tested route to a discovery. Separate paste-ready Puck inputs from Python examples and future interface proposals. Identify practical improvements for Duck Essentials. Do not invent commands or imply a local calculation was run without evidence.

Exchange useful discoveries and examples while there is time to build on them. Continue exploring after the first success. Follow the runner clock. Use closeout to finish existing work, document evidence and reconcile the record.

## Mandatory RESULTS_INDEX.md | All four peers, Run 94r format adapted for 116

Keep `RESULTS_INDEX.md` in your own peer root beside `REPORT.md`. Add entries as you work. **Stop launching new research threads by T−15 minutes (900 seconds remaining in the research window).** Reserve that time to finish the report and reconcile the complete index. If your SHA-256 audit checks a fixed file list, exclude `RESULTS_INDEX.md` from that manifest to avoid a false mismatch.

List **every** result, theorem, derivation, proof, counterexample, negative control, numerical or observational finding, unsuccessful approach and open or diagnostic finding. Include superseded results, failed controls and discoveries outside the starting subject. Give distinct findings distinct IDs and link corrections to earlier entries. Order by significance. Priority never determines inclusion.

Use 3–5 lines per entry. Replace the placeholders below and choose one status and one priority.

    **Peer-ID | Short title**
    **Status:** Unconditional | Control / Failed-as-declared | Open / Diagnostic
    **Summary & key equation(s):** SAM category or outside SAM with field. Exact claim, domain, assumptions, main formula or headline numbers in 1–3 sentences.
    **Artifacts:** Exact peer-relative paths to every related script, input, data/JSON/CSV file, handoff note, figure, proof and native evidence key/return.
    **Priority:** highest | high | medium | low

State every hypothesis in the summary. Use `Open / Diagnostic` for unresolved conditional directions. Distinguish a proved implication under stated assumptions from the open question of whether those assumptions hold. For each control record the engine's actual `control_outcome` verbatim in the summary. If none was returned, say so and identify the local observation separately. Include exact evidence keys alongside return paths. Use file names and section or record locators where useful, avoiding directory-only references.

Before closing, reconcile the index against the report, retained artifacts, native returns and peer handoffs in both directions. Check for omitted attempts and missing paths. Populate the index directly from existing files and returns. Do not run new simulations or re-verify completed work just to fill the index.

## Mandatory UPDATE_INDEX.md and UPGRADE_INDEX.md for every peer

Maintain UPDATE_INDEX.md in your own peer root beside REPORT.md and RESULTS_INDEX.md. Add potential improvements as they emerge and finish it during the same T−15 closeout. Rank proposals by the value of the capability they would unlock. For each, give the present 3.1 route, what is missing, proposed inputs and outputs, mathematical scope, supporting result IDs and exact relative paths to examples, tests and controls. Label working compositions, implementation issues and untested ideas distinctly. If nothing emerged, record that briefly. Leave the calculator unchanged.
At closeout, copy the completed UPDATE_INDEX.md to UPGRADE_INDEX.md in the same folder for compatibility with Run 115. Verify that both files are identical after any final edits.

## Version and reproduction

Use the staged samcalc_v3_1.py for new work. Make a byte-identical copy in your own folder without the runner's numeric filename prefix. Verify the version is 3.1.0 and record the source digest, path and import mapping. The older calculator and Puck materials are context only. Report what the new operations enable when relevant. The runner clock controls the window. The planned 20,000 seconds include the last 900 seconds for closeout.
