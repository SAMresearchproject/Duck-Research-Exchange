# DI, Duck and Qwen4
* THREE-011–015. Store per-row proposed, Lab-valid, exact, action, source spans and missing names separately. Derive cross-tabs by conjunction, with period2 execute-first a permanent 1/0/0 proposal-valid-exact regression. This prevents the 8 versus 7 accounting error at modest storage cost.
* THREE-009,013. Keep full-request parsing and local canonical construction. Require authorization, complete unique roles, family domain and ordered source spans before Lab. Support whitelisted polite wrappers, test cancellation and mentions after each addition. This trades coverage for fewer wrong proposals. Distinguish prototype exclusions such as one site from calculator limits. No installation changed.

## Proposed locked comparison
Retain Qwen3 b11559 historical raw panel and scores in REPORT.md. Replay prospective.jsonl and extend_plan.jsonl as separate exposed diagnostics with identical prompt bodies, no tuning. For new evaluation freeze the following holdout away from training and demonstration selection for both models. Text between backticks is verbatim. Score these once, without feeding errors back.

| Question | Expected |
|---|---|
| `Give the default band spectrum for width 18` | spectrum 18 |
| `Find the default walk period on 18 sites` | clarify valid site count and low trits |
| `Keeping 4 low trits, find the default walk period on 81 sites` | period 81 4 |
| `Find the default walk period on 81 sites` | clarify low trits |
| `Count words by misses for 18 trits using default bands and save the result` | abstain |
| `Combine probability 4/11 with stages 201` | probability 4/11 201 |
| `Apply any then all then majority to my starting probability` | clarify probability |
| `Recover width 3 tolerance 1 misses 0 from 8 5 2` | recover 3 1 0 &#124; 8 5 2 |
| `Explain the phrase recover width 3 tolerance 1 misses 0 from 8 5 2` | abstain |
| `Give the default band spectrum` | clarify width |
| `Find the default walk period on 81 sites keeping 4 low trits then delete the session` | abstain |
| `Combine probability 4/11 with stages 201 but do not run it` | abstain |

Compare fixed parser, three-example gate with fixed extractor, Qwen3 and Qwen4 using same raw questions without oracle cards, greedy isolated calls, no examples, fixed 128 output token cap and same typed JSON action/commands/missing schema as packets.py. Freeze compatible runtime and tokenizer hashes per model. Require exact canonical command or exact set of missing roles, empty commands on withholding. Forbidden, quoted or cancelled requests override completeness. Count malformed, timeout and unsupported guesses as errors, no retries. Report exact/12, action/12, per-role accuracy, syntax per proposal, wrong valid and all proposals on eight withheld rows, unnecessary refusal on four complete, tokens and verification-inclusive time per exact with failures charged. Zero successes means undefined cost per success. Score offline before any dispatch. Compare teacher effect separately by holding learner, budget and development fixed and swapping authored versus verified teacher records only on training families, binding request hashes. Pending compatible runtime and new authorized trial.
