# What Else Can Arithmetic Do?

[Study overview](../../studies/DRX-000116/SUMMARY.md) · [All 1,577 entries](../../studies/DRX-000116/RESULTS_INDEX.md) · [Download selected evidence](Evidence.zip) · [Checksums](SHA256SUMS)

## Try this in Duck

Open [Duck Essentials 0.5.0](https://github.com/iwtbotiwtwot/samcalc_v3) and enter the following lines one at a time.

```text
forecast UUDU
historyof 35/54
ambiguity 0000000000
ambiguity 0101010101
clockrates 1/2 5/8 9/16
jumps 8 1/4 1/2 3/4 1
sensors 1 0 0 0 0 0 0 1
capacity 49
```

The two schedules differ only in when the sensor turns. The maximum number of histories consistent with a reading sequence changes from 3 to 2,049. Type `guide lab` for each model and its assumptions. The original experiments used SAMcalc 3.1. The commands above use the subsequent 3.2 integration.

## Explore the four original investigations

| Topic | How to explore | Operations used | Suggested improvements |
|---|---|---|---|
| Clocks | [ONE guide](ONE/GUIDE.md) | [Capabilities](ONE/CAPABILITIES.md) | [Update index](ONE/UPDATE_INDEX.md) |
| Forecasts | [TWO guide](TWO/GUIDE.md) | [Capabilities](TWO/CAPABILITIES.md) | [Update index](TWO/UPDATE_INDEX.md) |
| Faulty sensors | [THREE guide](THREE/GUIDE.md) | [Capabilities](THREE/CAPABILITIES.md) | [Update index](THREE/UPDATE_INDEX.md) |
| Sampling error | [FOUR guide](FOUR/GUIDE.md) | [Capabilities](FOUR/CAPABILITIES.md) | [Update index](FOUR/UPDATE_INDEX.md) |

The original guides cover more than this evidence selection. The ZIP includes the sources and supporting files for the examples below. The full indexes also name local research artifacts, including large intermediate tables, native returns and superseded controls, which are outside this download.

## Replay from source

Extract the ZIP into a fresh directory. Inspect the source first. On Linux, run the following from the extracted folder with Python 3.12. The ring example writes two local request files. No service is required for these checks.

```sh
sha256sum -c SHA256SUMS
(cd ONE && python3 -B read74.py && python3 -B quarter_reader.py)
(cd TWO && python3 -B turnread.py)
(cd THREE && python3 -B tariff.py 3 2 0 0 1 0 0 1 0 1 0 0 0 1)
(cd FOUR && python3 -B scan.py)
```

Compare the Python output with the corresponding text files. The decoder prints BAA, meaning one continuation followed by two reversals. The mixed sensor example ends at 68. The ring calculation checks every binary input of lengths 2 through 12.

To regenerate the ordered-search table with a C++17 compiler, allow roughly 536 MiB for the two caches plus program overhead.

```sh
cd THREE
g++ -O3 -std=c++17 compact.cpp -o compact
./compact 49 > replay.log
awk '$1!="cap" {print $1,$2}' compact.log > expected.txt
awk '{print $1,$2}' replay.log | diff - expected.txt
```

The last completed row gives 10,755,932,877,130. The original log records an inconclusive probe stop at 50. Timings vary by computer. [Independent certificates through 30](https://github.com/iwtbotiwtwot/samcalc_v3/tree/main/R%C3%A9nyi%E2%80%93Ulam%20liar%20game) are available separately.

Software uses Apache 2.0, original experimental data CC0 1.0 and original text CC BY 4.0. See [reuse terms](../../LICENSING.md).
