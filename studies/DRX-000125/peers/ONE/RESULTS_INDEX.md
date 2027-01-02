# RESULTS
Start with python3 -B verify.py (read-only). The other scripts regenerate outputs, so run them on a copy at the same depth. manifest.sha256 covers generator sources and observations.
REPORT.md gives the derivation. Replay check.py with python3 -B. receipts.json, fibers.json, scores.json, sources.json and summary.txt contain results, witnesses, costs and hashes. entropy.submitted.json and entropy.return.json retain ONE_PREFIX4.
Reusable extension: python3 -B pack.py then python3 -B mask.py and python3 -B benchmark.py. packed.jsonl stores receipts and times. pack.log, mask.log and bench.log store observed outputs.
python3 -B bound.py after pack.py exercises source binding. bound.log records counts and timings.
python3 -B tokenstudy.py uses ../FOUR/tokens.py. See costs.json and costs.log. scope.tsv and scope.log are the external peer stress check.
python3 -B teach.py after pack.py and check.py. lessons.json stores synthetic examples and deletion counts. transfers.jsonl stores code, mask, intent, route, expression and expected route. teach.log contains totals.
python3 -B price.py compares 24 semantic orders and two adaptive selectors. price.log summarizes price.json.
