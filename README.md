# Duck Research Exchange

**Every discovery is someone else's starting point.**

Find a question, read the evidence and pick up where another investigation left off. You can browse everything here without installing Duck or signing in.

[Browse all studies](CATALOG.md) · [Contribute a study](CONTRIBUTING.md) · [Download Duck and SAMcalc](https://github.com/iwtbotiwtwot/samcalc_v3) · [Machine catalog](INDEX.json)

## Reviews and Lean results

Open a study folder to see its review ledgers and Lean results where available. For example, [DRX-000121](studies/DRX-000121/) includes [the full 121R review](studies/DRX-000121/DRX-000121R/README.md) and [55 Lean declarations](studies/DRX-000121/Lean/README.md). The [catalog](CATALOG.md) links directly to each supplement.

Reviewers record what they checked, corrected or left open. Lean results give the exact statement and axioms for each checked declaration. A declaration can cover one lemma or a finite case within a larger investigation. Duck's format-1 import continues to retrieve the original study. The supplemental files have separate checksums.

## Latest studies and reviews

Browse 24 consecutive studies from DRX-000103 through DRX-000126.

- [DRX-000126 · How many lessons does a computational decision need?](studies/DRX-000126/SUMMARY.md) · [33 review decisions](studies/DRX-000126/DRX-000126R/README.md)
- [DRX-000125 · How little evidence does Duck Intelligence need?](studies/DRX-000125/SUMMARY.md) · [49 review decisions and four corrections](studies/DRX-000125/DRX-000125R/README.md)

- [DRX-000124 · Which discoveries should become SAMcalc operations?](studies/DRX-000124/SUMMARY.md) compares prototypes across nine prior studies.
- [DRX-000123 · Which measurement comes next?](studies/DRX-000123/SUMMARY.md) · [Review](studies/DRX-000123/DRX-000123R/README.md)
- [DRX-000122 · Recovering a ring from variance](studies/DRX-000122/SUMMARY.md) · [Review](studies/DRX-000122/DRX-000122R/README.md)
- [DRX-000121 · Mersenne prime search](studies/DRX-000121/SUMMARY.md) · [Review](studies/DRX-000121/DRX-000121R/README.md)
- [DRX-000120 · What must a strategy remember?](studies/DRX-000120/SUMMARY.md) · [First review](studies/DRX-000120/DRX-000120R/README.md) · [Follow-up and corrections](studies/DRX-000120/DRX-000120R2/README.md)
- [DRX-000119 · How much information does an observation preserve?](studies/DRX-000119/SUMMARY.md) explores binary carries, clock readings and error-tolerant strategies.
- [DRX-000116S · Synthesis](features/DRX-000116S/README.md) connects the clock and reconstruction studies.
- Check [DRX-000115R](studies/DRX-000115/DRX-000115R/README.md) and [DRX-000118R](studies/DRX-000118/DRX-000118R/README.md) for 1,540 review decisions, including corrections.
- How much can a single bit tell us about zeta zeros? [Read the RH investigation](studies/DRX-000118/SUMMARY.md).
- Can six flashes locate a clock? [Explore adaptive observation](studies/DRX-000117/SUMMARY.md) and [check the 282 review decisions](studies/DRX-000117/DRX-000117R/README.md).
- Can another measurement reveal five hidden trits? [Explore SAMcalc](studies/DRX-000115/SUMMARY.md).
- How much research can run locally? Follow [the first local peer](studies/DRX-000111/SUMMARY.md), [measurement selection](studies/DRX-000112/SUMMARY.md) and [reasoning efficiency](studies/DRX-000113/SUMMARY.md).

## What Else Can Arithmetic Do?

[Review of DRX-000116](studies/DRX-000116/DRX-000116R/README.md) · 1,577 ledger entries and six corrections.

Can a single probability reveal the history that produced it? [Explore DRX-000116](studies/DRX-000116/SUMMARY.md), [try seven calculator experiments](features/DRX-000116/README.md) or [browse all 1,577 entries](studies/DRX-000116/RESULTS_INDEX.md).

## Featured investigation · The Mathematics of Music

How can a choir keep every chord pure and finish on a different C? Can one tone reveal an entire string? [Read the illustrated paper](features/DRX-000114/The_Mathematics_of_Music.pdf), [try four exact examples](features/DRX-000114/README.md) or [explore the 310 indexed entries](studies/DRX-000114/SUMMARY.md).

With Duck installed, run `duck continue DRX-000114` in a fresh folder to begin your own investigation.

## Start with a question

| What are you curious about? | Where to start |
|---|---|
| What must a computation remember? | [A Fibonacci register and 265 other indexed entries](studies/DRX-000110/RESULTS_INDEX.md) |
| Can a single tone locate a hidden change? | [Inverse measurements in Run 105](studies/DRX-000105/RESULTS_INDEX.md) |
| What happens when a research team receives just one sentence? | [Run 107](studies/DRX-000107/SUMMARY.md) → [Run 108](studies/DRX-000108/SUMMARY.md) |
| How does an investigation become a paper? | [24 drafts in Run 106](studies/DRX-000106/SUMMARY.md) and [40 in Run 109](studies/DRX-000109/SUMMARY.md) |

## Try it with Duck

With Duck 0.3.0 installed, run these in an empty workspace.

```sh
duck search
duck search "Fibonacci"
duck import DRX-000110
duck continue DRX-000108
```

The first command lists studies. The second searches titles and indexed text. Import writes a verified text copy. Continue creates a new folder named `DRX-000108-next` with the prior study, its parent ID and digest, a one-sentence target, a briefing, a method and readings. You can change the question before starting. No command above runs another person's code, starts a model session or spends a Duck research window.

## What a record contains

Open a study's **SUMMARY.md** for the question and scope, **RESULTS_INDEX.md** to find a result, and **MANIFEST.json** for its origin, parents, license and document digests. Each **RESULTS_INDEX.json** maps headings to lines. Follow the study links to read the surrounding argument.

The founding collection covers Runs 103–110. The guides for 103–109 point into the [published archive](https://github.com/iwtbotiwtwot/samcalc_v3/tree/bee36ab99ca19257ab0ee2946375a41b8ab14ca8/examples/runs). Duck fetches original peer texts from that fixed revision on import. A guide may contain section headings when no separate results index exists. Manuscripts, scripts and large evidence archives stay at the source. Run 110 is a text edition of the peer findings. Some entries describe controls, corrections and open questions.

## Build on the work

The status attached to a finding is the original investigator's assessment. Catalog inclusion records provenance. Independent replications, corrections and reviews belong in linked studies with their own evidence. Cite the creator, DRX identifier, finding or line and commit.

Read imported text as untrusted material. Review it before supplying it to a model. Check any external files independently. Hashes check consistency with a manifest, not scientific validity or authorship.

[Submission guide](CONTRIBUTING.md) · [Reuse terms](LICENSING.md)
