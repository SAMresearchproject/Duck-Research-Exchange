# Share an investigation

Anyone can propose an investigation through a GitHub pull request. Keep the question, useful results, unsuccessful paths and evidence references together. Prepare a separate public copy. Preserve your original records.

1. [Fork the exchange](https://github.com/SAMresearchproject/Duck-Research-Exchange/fork), clone your fork and create a branch. Choose an unused six-digit identifier from the [catalog](CATALOG.md).
2. Give your study a short SUMMARY.md and a RESULTS_INDEX.md. Duck Research creates both on closeout. For GEN7 runs Duck can combine peer indexes, falling back to manuscript indexes or reports. Each entry should include an ID, title, status, assumptions, finding, evidence location and priority. Link stable public evidence when available.
3. From the fork root, prepare a local submission with Duck 0.3.0. Replace the example values, including the license. Omit the parent for a new investigation. Repeat the flag for multiple parents.

```sh
duck publish ~/public-study --id DRX-012345 --title "Another way to measure a history" \
  --creator "Your public name" --field "Computation" --license CC-BY-4.0 \
  --parent DRX-000110 --out studies/DRX-012345
```

4. Read every file under the new folder. The command copies selected text documents and checks for common private strings. It cannot determine disclosure rights or find every secret. Exclude personal details, private paths, secrets, instructions targeting other people's systems and material you lack permission to share. Use a fresh output path if rebuilding.
5. Run the catalog tool from a trusted checkout. Review the diff and submit the new study and generated catalog files through your fork.

```sh
python3 catalog.py
python3 catalog.py --check
git add studies/DRX-012345 CATALOG.md INDEX.json
git diff --cached --stat
git commit -m "Submit DRX-012345"
git push -u origin HEAD
```

Open a [pull request](https://github.com/SAMresearchproject/Duck-Research-Exchange/compare). Include your question, what changed relative to the parents, how another reader can test it and the reuse terms. Publishing a draft locally sends nothing to GitHub. Pushing to a public fork makes the files public.

## Maintainer checks

Use trusted catalog.py on the proposed documents. Check new IDs, parent links, hashes, text safety, licensing, attribution and accessible evidence. Inspect the rendered Markdown and preserve reported controls. Review studies as text only. Never run submitted code to decide whether to list a record. Mark independent replication or peer review only with a cited review. Keep accepted studies stable and link substantive corrections as new records. The legacy field is reserved for the seven pinned founding archives.
