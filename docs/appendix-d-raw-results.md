# Appendix D: Raw experimental results

[Back to the main page](../README.md)

All timings come from one laptop: Intel Core Ultra 5 225H, 32 GB RAM, Windows 11, Python 3.14.3. Each `results/`
folder also records its environment.

| Chapter | Raw results | Random seeds |
|---|---|---|
| One | [`timing_main_raw.csv`](../chapter1_vault/results/timing_main_raw.csv), [`timing_large_raw.csv`](../chapter1_vault/results/timing_large_raw.csv) | None; the inputs are fixed |
| Two | [`raw_timings.csv`](../chapter2_surveillance/results/raw_timings.csv), [`results.csv`](../chapter2_surveillance/results/results.csv) | 35 |
| Three | [`raw_timings.csv`](../chapter3_escape_route/results/raw_timings.csv), [`summary.csv`](../chapter3_escape_route/results/summary.csv) | 7001–7005 |
| Four | [`raw_timings.csv`](../chapter4_maze/results/raw_timings.csv), [`summary.csv`](../chapter4_maze/results/summary.csv), and the [full output of each search](../chapter4_maze/results) | 11, 22 and 33 |
| Five | [`raw_results.csv`](../chapter5_financial_web/results/raw_results.csv) | 5250, 6000 and 9000 |
| Six | [`experiment_raw.csv`](../chapter6_caesar/results/experiment_raw.csv), [`experiment_summary.csv`](../chapter6_caesar/results/experiment_summary.csv), [`experiment_messages.csv`](../chapter6_caesar/results/experiment_messages.csv), [`exhibit_f_scores.csv`](../chapter6_caesar/results/exhibit_f_scores.csv), [`validation.txt`](../chapter6_caesar/results/validation.txt) | 7001 |

The medians for Chapters Two to Six are in each chapter's README.

## Chapter One

Median of 7 runs, in microseconds. Every result was correct.

| m | Approach A: recursion | Approach B: loop |
|---:|---:|---:|
| 10 | 4.236 | 0.1784 |
| 20 | 556.8 | 0.3405 |
| 30 | 67,012 | 0.4615 |

Larger runs of the six-digit version, `vault_code(13, 11, n)`:

| n | Median (µs) | Code |
|---:|---:|---|
| 10,000 | 468.6 | 886875 |
| 100,000 | 4,600.4 | 946875 |
| 1,000,000 | 46,539.2 | 546875 |
