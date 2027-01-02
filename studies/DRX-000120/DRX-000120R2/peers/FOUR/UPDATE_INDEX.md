# Engineering recommendations

- Duck review helper could enforce equal counts of input notes and assigned rows before writing a batch. During batch 8 a displaced note required regeneration of rows 32–36. Buffering five rows costs negligible memory and prevents transient misalignment.
- SAMcalc ObservationPlan could expose signed residual transitions with explicit self-loop handling for ONE-119–122. A single reusable implementation would simplify pair grids. Negative self-loops need the minimality argument specific to that recurrence.
- Preserve random draw and distinct-input counts separately in DI. extra.log records 900 draws but 816 distinct triples for THREE-042. Deduplication needs a canonical input key.

## 120R supplement

120R FOUR/notes L3 and REVIEW.tsv L3 report ONE_RETAIN field validation failure without declared control. Discovery ONE/menu.txt and retain.json identify the payload. Expose required fields beside the retained operand menu to shorten diagnosis at the cost of synchronizing contract metadata. FOUR/checks and verify.py retain the successful ordinary comparisons. See owners for reassigned work. No further supported installation change.
