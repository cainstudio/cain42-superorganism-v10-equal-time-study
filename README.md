# CAIN-42 V10: do search clues help when every version gets the same time?

**No. In this engine, spending the time on more search beat spending it on clues.**

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification of this repository: open

Internal study, 15 December 2026. The plan, code and budgets were hashed at 21:34 UTC, before the 20 fresh seed batches
ran. Each version solved 1,920 synthetic tasks at each of two time levels. Clue scoring and clue selection count as time.

| Version | Short: solved | ms per task | Long: solved | ms per task |
|---|---|---|---|---|
| G3 (no clues, plain order) | 63.2% | 24.4 | 82.4% | 59.4 |
| **Best-first, no clues** | **63.2%** | 21.2 | **83.1%** | 57.2 |
| One fixed clue | 60.1% | 22.6 | 76.4% | 57.7 |
| V8's human clues | 51.5% | 22.7 | 76.4% | 63.3 |
| V9's selected clues | 45.6% | 25.6 | 74.0% | 63.2 |
| Six random clues (3 draws) | 52.2% | 25.3 | 74.2% | 62.7 |

## Primary contrasts (10, Holm-corrected)

| Contrast | Level | Points | Holm p | Time ratio | Within the 0.90-1.10 rule |
|---|---|---|---|---|---|
| Selected - no clues | short | -17.55 | < 0.001 | 1.21 | no |
| Selected - no clues | long | -9.11 | < 0.001 | 1.10 (1.104) | no |
| One clue - no clues | short | -3.12 | < 0.001 | 1.07 | yes |
| One clue - no clues | long | -6.67 | < 0.001 | 1.01 | yes |
| V8 human - no clues | short | -11.67 | < 0.001 | 1.07 | yes |
| V8 human - no clues | long | -6.67 | < 0.001 | 1.10 (1.105) | no |
| Selected - random | short | -6.55 | < 0.001 | 1.01 | yes |
| Selected - random | long | -0.26 | 1.000 | 1.01 | yes |
| No clues - G3 | short | -0.05 | 1.000 | 0.87 | no |
| No clues - G3 | long | +0.62 | 0.176 | 0.96 | yes |

Four contrasts missed the frozen time rule, so they support no equal-time claim. In the three that involve clues, the
clue version used **more** time than the no-clue version and still solved fewer tasks.

## What this means

- V9's advantage came from counting operations and leaving out the cost of scoring clues.
- The simplest engine is now the best one here: no clues, larger budget.
- Best-first order was not reliably better than G3's plain order on synthetic tasks at these budgets.
- The long level leaves little room on the textbook suite (no-clue search solved all of it), so that suite is now too easy.

## Limits

- Development runs had already suggested this result. The fresh seeds confirm it.
- Budgets were calibrated on other seeds, and actual times drifted by up to 21%.
- Times come from one Python implementation on a shared machine with other jobs running. Faster clue code could change the trade-off.
- The tasks are synthetic, from this project's own generator. The textbook suite was also written inside the project.
- This is a study of search efficiency. It is not evidence of recursive self-improvement.

## Check it

    sha256sum -c FROZEN.sha256
    python3 -I -B analyze.py                 # recompute every number from raw/
    mv raw raw-original; python3 -B run_v10.py    # full rerun, about 30 minutes

Solved counts should match exactly on a rerun. Times will differ.
[Protocol](PROTOCOL.md) · [All results](ANALYSIS.json) · Earlier: [V9](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution), [V9 control study](https://github.com/cainstudio/cain42-v9-control-study)

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.
